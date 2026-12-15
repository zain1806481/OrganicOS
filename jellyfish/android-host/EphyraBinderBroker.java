package com.termux.app.organic;

import android.content.*;
import android.net.*;
import android.os.*;
import android.util.AtomicFile;
import org.json.*;
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.util.*;
import java.util.concurrent.*;

/** App-owned Binder lifecycle broker. Fixed KV production preview and explicit disposable Redis lab. */
public final class EphyraBinderBroker implements AutoCloseable {
    public static final String PROFILE="organic-android-isolated-kv:1";
    public static final String REDIS="organic-android-isolated-redis:8.12.2";
    private final Context context;
    private final Handler main=new Handler(Looper.getMainLooper());
    private final Map<String,Node> nodes=new ConcurrentHashMap<>();
    private final ExecutorService clients=new ThreadPoolExecutor(2,2,0,TimeUnit.SECONDS,
        new ArrayBlockingQueue<>(4),new ThreadPoolExecutor.AbortPolicy());
    private final AtomicFile journal;
    private final String epoch=UUID.randomUUID().toString();
    private final Set<LocalSocket> connections=ConcurrentHashMap.newKeySet();
    private LocalServerSocket server;
    private volatile boolean closed;
    private int sequence;
    private final class Node {
        final String task,nativeId,name; final boolean redisLab; long created=System.currentTimeMillis()/1000; long checkpointAt=0,generation=0; boolean pendingMutation=false; volatile String state="created",checkpoint="",checkpointHash="";
        volatile int uid=-1,pid=-1,servicePid=-1,expected;
        volatile Messenger remote; volatile CountDownLatch waiting;
        volatile String line; volatile boolean bound; volatile String contextLabel="";
        Node(String task,String nativeId,String name){this(task,nativeId,name,false);}
        Node(String task,String nativeId,String name,boolean redisLab){this.task=task;this.nativeId=nativeId;this.name=name;this.redisLab=redisLab;}
        final Messenger receiver=new Messenger(new Handler(Looper.getMainLooper(),m->{
            Bundle b=m.getData(); int sender=m.sendingUid;
            if(waiting==null||m.what!=expected||sender<99000||sender>99999||sender==android.os.Process.myUid()
                ||b.getInt("service_uid",-1)!=sender||(uid!=-1&&uid!=sender))return true;
            uid=sender;servicePid=b.getInt("service_pid",-1);contextLabel=b.getString("selinux_context","");
            line=b.getString("line","ERROR");waiting.countDown();return true;
        }));
        final ServiceConnection connection=new ServiceConnection(){
            public void onServiceConnected(ComponentName n,IBinder binder){remote=new Messenger(binder);CountDownLatch w=waiting;if(w!=null)w.countDown();}
            public void onServiceDisconnected(ComponentName n){lost();}
            public void onBindingDied(ComponentName n){lost();}
            public void onNullBinding(ComponentName n){lost();}
            private void lost(){remote=null;state="uncertain";CountDownLatch w=waiting;if(w!=null)w.countDown();}
        };
        JSONObject view()throws JSONException{return new JSONObject().put("task",task).put("native",nativeId)
            .put("name",name).put("profile",redisLab?REDIS:PROFILE).put("created",created).put("state",state).put("uid",uid).put("pid",pid)
            .put("service_pid",servicePid).put("selinux_context",contextLabel).put("epoch",epoch)
            .put("checkpoint",redisLab?"":checkpoint).put("checkpoint_present",!checkpoint.isEmpty()).put("checkpoint_at",checkpointAt).put("checkpoint_generation",generation).put("mutation_pending",pendingMutation).put("identity_source","Binder Message.sendingUid")
            .put("oci_compliance",false).put("production_isolation_accepted",false);}
        String command(String command)throws Exception {
            if(remote==null||waiting!=null)throw new IOException("worker unavailable");
            CountDownLatch w=new CountDownLatch(1);waiting=w;expected=++sequence;line=null;
            try {
                Message m=Message.obtain(null,expected);Bundle b=new Bundle();b.putString("cmd",command);
                m.setData(b);m.replyTo=receiver;remote.send(m);
                if(!w.await(4,TimeUnit.SECONDS)||line==null||line.equals("ERROR"))throw new IOException("worker reply unavailable");
                return line;
            } finally {waiting=null;}
        }
        void detach()throws Exception {
            CountDownLatch w=new CountDownLatch(1);
            main.post(()->{try{if(bound){bound=false;context.unbindService(connection);}}finally{remote=null;w.countDown();}});
            if(!w.await(2,TimeUnit.SECONDS))throw new IOException("unbind not confirmed");
        }
        void start()throws Exception {
            if(!state.equals("created")&&!state.equals("stopped"))throw new IOException("bad start transition");
            state="starting";uid=-1;pid=-1;CountDownLatch w=new CountDownLatch(1);waiting=w;
            main.post(()->{try{bound=context.bindIsolatedService(new Intent(context,redisLab?EphyraRedisLabService.class:EphyraDockerWorkerService.class),
                Context.BIND_AUTO_CREATE,"docker_"+task.substring(0,16)+"_"+UUID.randomUUID().toString().replace("-","_"),context.getMainExecutor(),connection);
                if(!bound)w.countDown();}catch(Exception e){w.countDown();}});
            try {
                if(!w.await(4,TimeUnit.SECONDS)||remote==null)throw new IOException("isolated binding unavailable");
                waiting=null;String out=command(redisLab||checkpoint.isEmpty()?"INIT":"RESTORE "+checkpoint.substring(9));
                String[] parts=out.split(" ");
                int offset=redisLab?1:0;
                if(parts.length!=3+offset||!parts[0].equals("READY")||(redisLab&&!parts[1].equals("8.12.2"))||Integer.parseInt(parts[1+offset])!=uid||(pid=Integer.parseInt(parts[2+offset]))<=1||servicePid<=1||!contextLabel.startsWith("u:r:isolated_app:"))
                    throw new SecurityException("worker identity mismatch");
                for(Node peer:nodes.values())if(peer!=this&&peer.state.equals("running")&&(peer.uid==uid||peer.pid==pid))throw new SecurityException("shared worker identity");
                if(redisLab&&!checkpoint.isEmpty()){
                    if(!validRdb(checkpoint)||!checkpointHash.equals(labHash(task+"|"+nativeId+"|"+checkpoint)))throw new SecurityException("checkpoint binding");
                    labExpect(command("RESTORE "+checkpoint.substring(4)),"RESTORED");
                }
                state="running";
            } catch(Exception e){waiting=null;try{detach();}finally{state="uncertain";}throw e;}
            finally{waiting=null;}
        }
    }
    public EphyraBinderBroker(Context context)throws Exception {
        this.context=context.getApplicationContext();
        File root=new File(context.getFilesDir(),"home/.organic-jelly/state/android-isolation-v1/broker");
        if(!root.isDirectory()&&!root.mkdirs())throw new IOException("broker state unavailable");
        journal=new AtomicFile(new File(root,"lifecycle.json"));
        if(journal.getBaseFile().exists()||new File(journal.getBaseFile().getPath()+".bak").exists()){
            byte[] raw=journal.readFully();if(raw.length>65536)throw new IOException("journal too large");
            JSONObject persisted=new JSONObject(new String(raw,StandardCharsets.UTF_8));
            int schema=persisted.getInt("schema");if(schema!=1&&schema!=2)throw new IOException("unknown journal schema");
            JSONArray rows=persisted.getJSONArray("workers");
            if(rows.length()>4)throw new IOException("journal worker limit");
            for(int i=0;i<rows.length();i++){
                JSONObject row=rows.getJSONObject(i);String task=row.getString("task"),nativeId=row.getString("native");
                if(!task.matches("[a-f0-9]{64}")||!nativeId.matches("[a-f0-9]{64}"))throw new IOException("journal identity");
                String profile=row.optString("profile",PROFILE);
                if(!profile.equals(PROFILE)&&!profile.equals(REDIS))throw new IOException("unknown journal profile");
                Node n=new Node(task,nativeId,row.getString("name"),profile.equals(REDIS));n.state="uncertain";n.checkpoint=row.optString("checkpoint","");
                n.checkpointHash=row.optString("checkpoint_sha256","");
                n.created=row.optLong("created",n.created);n.checkpointAt=row.optLong("checkpoint_at",0);n.generation=row.optLong("checkpoint_generation",0);
                n.pendingMutation=row.optBoolean("mutation_pending",false);
                if(n.created<1||n.checkpointAt<0||n.generation<0||!n.name.matches("[a-zA-Z0-9][a-zA-Z0-9_.-]{0,62}"))throw new IOException("journal metadata");
                for(Node peer:nodes.values())if(peer.task.equals(task)||peer.nativeId.equals(nativeId)||peer.name.equals(n.name))throw new IOException("duplicate journal identity");
                if(!n.checkpoint.isEmpty()&&(n.redisLab?(!validRdb(n.checkpoint)||!n.checkpointHash.equals(labHash(task+"|"+nativeId+"|"+n.checkpoint))):!n.checkpoint.matches("SNAPSHOT( [0-9]{1,7}){5}")))throw new IOException("journal checkpoint");
                // Only clean, explicitly journaled quiescent v2 records survive an epoch change.
                // Never adopt or relaunch a previously running or interrupted workload.
                String savedState=row.optString("state");
                if(schema==2&&!n.pendingMutation&&row.optInt("pid",0)==-1&&row.optInt("uid",0)==-1&&row.optInt("service_pid",0)==-1){
                    if(savedState.equals("created")&&n.checkpoint.isEmpty()&&n.generation==0)n.state="created";
                    if(savedState.equals("stopped")&&!n.checkpoint.isEmpty()&&n.generation>0)n.state="stopped";
                }
                nodes.put(task,n);
            }
        }
        server=new LocalServerSocket("org.organicos.terminal.ephyra.binder."+android.os.Process.myUid());
        try{save();}catch(Exception e){server.close();throw e;}Thread accept=new Thread(this::accept,"ephyra-binder-ingress");accept.setDaemon(true);accept.start();
    }
    private void accept(){while(!closed){try{
        LocalSocket socket=server.accept();socket.setSoTimeout(6000);
        if(socket.getPeerCredentials().getUid()!=android.os.Process.myUid()){socket.close();continue;}
        connections.add(socket);
        try{clients.execute(()->serve(socket));}catch(RejectedExecutionException e){connections.remove(socket);socket.close();}
    }catch(IOException e){if(!closed)android.util.Log.e("EphyraBroker","accept failed",e);}}}
    private void serve(LocalSocket socket){try(LocalSocket client=socket){
        ByteArrayOutputStream bytes=new ByteArrayOutputStream();InputStream input=client.getInputStream();int c;
        while((c=input.read())!=-1){
            java.io.FileDescriptor[] descriptors=client.getAncillaryFileDescriptors();
            if(descriptors!=null){for(java.io.FileDescriptor fd:descriptors)try{android.system.Os.close(fd);}catch(Exception ignored){}throw new SecurityException("descriptors refused");}
            if(c=='\n')break;if(bytes.size()>=8192)throw new IOException("request too large");bytes.write(c);
        }
        if(c!='\n'||client.getAncillaryFileDescriptors()!=null)throw new SecurityException("framing or descriptor refused");
        JSONObject reply;
        try{reply=request(new JSONObject(bytes.toString("UTF-8")));}
        catch(Exception e){reply=new JSONObject().put("ok",false).put("error",e.getClass().getSimpleName()+": "+e.getMessage());}
        client.getOutputStream().write((reply.toString()+"\n").getBytes(StandardCharsets.UTF_8));
    }catch(Exception ignored){}finally{connections.remove(socket);}}

    private void labExpect(String actual,String expected)throws IOException {
        if(!expected.equals(actual))throw new IOException("unexpected Redis lab response: "+actual.substring(0,Math.min(120,actual.length())));
    }
    private JSONObject labIdentity(Node n)throws JSONException {
        return new JSONObject().put("uid",n.uid).put("pid",n.pid).put("service_pid",n.servicePid).put("selinux_context",n.contextLabel);
    }
    private JSONObject labEvidence(Node n,Node peer)throws Exception {
        String[] v=n.command("EVIDENCE "+peer.pid).split(" ");
        if(v.length!=11||!v[0].equals("EVIDENCE")||Integer.parseInt(v[1])!=n.uid||Integer.parseInt(v[2])!=n.pid||Integer.parseInt(v[3])!=peer.pid||!v[10].startsWith("u:r:isolated_app:")||!v[10].equals(n.contextLabel)||!v[9].equals("2"))throw new SecurityException("Redis evidence identity");
        for(int i=4;i<=8;i++)if(!v[i].equals("1")&&!v[i].equals("13"))throw new SecurityException("Redis denial absent: "+i+"="+v[i]);
        return new JSONObject().put("uid",n.uid).put("pid",n.pid).put("peer_pid",peer.pid)
          .put("parent_file_errno",Integer.parseInt(v[4])).put("peer_mem_errno",Integer.parseInt(v[5])).put("peer_fd_errno",Integer.parseInt(v[6])).put("peer_signal_errno",Integer.parseInt(v[7])).put("network_socket_errno",Integer.parseInt(v[8])).put("seccomp",2).put("selinux_context",v[10]);
    }
    private String labHash(String value)throws Exception {
        byte[] raw=java.security.MessageDigest.getInstance("SHA-256").digest(value.getBytes(StandardCharsets.US_ASCII));
        StringBuilder s=new StringBuilder();for(byte b:raw)s.append(String.format(Locale.ROOT,"%02x",b&255));return s.toString();
    }
    private JSONObject redisLab(String nonce)throws Exception {
        if(!nodes.isEmpty())throw new IOException("empty fixed-KV inventory required for disposable lab");
        File base=new File(context.getFilesDir(),"home/.organic-jelly/state/android-isolation-v1/redis-device-lab");
        if(!base.isDirectory()&&!base.mkdirs())throw new IOException("lab directory");
        AtomicFile checkpoint=new AtomicFile(new File(base,nonce+".json"));
        if(checkpoint.getBaseFile().exists()||new File(checkpoint.getBaseFile().getPath()+".bak").exists())throw new IOException("lab nonce already used");
        Node a=new Node(nonce,nonce,"redis-lab-a",true);
        Node b=new Node(labHash(nonce+"b"),nonce,"redis-lab-b",true);
        Node c=new Node(labHash(nonce+"c"),nonce,"redis-lab-restore",true);
        JSONObject result=new JSONObject().put("ok",true).put("nonce",nonce).put("epoch",epoch).put("profile","organic-android-isolated-redis-lab:8.12.2").put("production_isolation_accepted",false).put("oci_compliance",false);
        try {
            a.start();b.start();
            if(a.uid==b.uid||a.pid==b.pid)throw new SecurityException("shared Redis identity");
            result.put("a",labIdentity(a)).put("b",labIdentity(b));
            result.put("a_to_b",labEvidence(a,b)).put("b_to_a",labEvidence(b,a));
            labExpect(a.command("PING"),"RESP 2b504f4e470d0a");
            labExpect(b.command("PING"),"RESP 2b504f4e470d0a");
            labExpect(a.command("SET test 42"),"RESP 2b4f4b0d0a");
            labExpect(a.command("GET test"),"RESP 24320d0a34320d0a");
            labExpect(b.command("GET test"),"RESP 242d310d0a");
            String snapshot=a.command("SNAPSHOT");
            if(!snapshot.matches("RDB 5245444953[0-9a-f]{26,8182}")||snapshot.length()%2!=0)throw new IOException("RDB frame");
            String hash=labHash(nonce+"|"+snapshot);
            byte[] bytes=new JSONObject().put("nonce",nonce).put("snapshot",snapshot).put("sha256",hash).toString().getBytes(StandardCharsets.US_ASCII);
            FileOutputStream out=checkpoint.startWrite();
            try{out.write(bytes);checkpoint.finishWrite(out);}catch(Exception e){checkpoint.failWrite(out);throw e;}
            labExpect(a.command("STOP"),"STOPPED");a.detach();
            labExpect(b.command("GET test"),"RESP 242d310d0a");
            byte[] persisted=checkpoint.readFully();if(persisted.length>9000)throw new IOException("checkpoint size");
            JSONObject saved=new JSONObject(new String(persisted,StandardCharsets.US_ASCII));
            if(!nonce.equals(saved.getString("nonce"))||!hash.equals(saved.getString("sha256"))||!hash.equals(labHash(nonce+"|"+saved.getString("snapshot"))))throw new SecurityException("checkpoint binding");
            c.start();
            if(c.uid==b.uid||c.pid==a.pid||c.pid==b.pid)throw new SecurityException("restore identity");
            labExpect(c.command("RESTORE "+saved.getString("snapshot").substring(4)),"RESTORED");
            labExpect(c.command("GET test"),"RESP 24320d0a34320d0a");
            labExpect(c.command("DBSIZE"),"RESP 3a310d0a");
            labExpect(c.command("STOP"),"STOPPED");c.detach();
            labExpect(b.command("STOP"),"STOPPED");b.detach();
            result.put("restored",labIdentity(c)).put("checkpoint_sha256",hash).put("pass",true);
            return result;
        }finally {
            for(Node n:new Node[]{a,b,c})if(n.bound)try{n.detach();}catch(Exception ignored){}
        }
    }

    private static boolean validRdb(String cp){return cp.length()%2==0&&cp.matches("RDB 5245444953[0-9a-f]{26,8182}");}
    private void capture(Node n)throws Exception{
        String cp=n.command("SNAPSHOT");
        if(n.redisLab?!validRdb(cp):!cp.matches("SNAPSHOT( [0-9]{1,7}){5}"))throw new IOException("checkpoint reply");
        n.checkpoint=cp;
        if(n.redisLab)n.checkpointHash=labHash(n.task+"|"+n.nativeId+"|"+cp);
        n.checkpointAt=System.currentTimeMillis()/1000;n.generation++;
    }
    private void quarantine(Node n)throws Exception{
        n.state="uncertain";
        try{n.detach();}finally{n.state="uncertain";save();}
    }
    private synchronized JSONObject request(JSONObject q)throws Exception {
        if(closed)throw new IOException("closed");
        Set<String> allowed=new HashSet<>(Arrays.asList("op","task","native","name","profile","command","epoch","pid","uid"));
        Iterator<String> keys=q.keys();while(keys.hasNext())if(!allowed.contains(keys.next()))throw new SecurityException("unknown request field");
        String op=q.getString("op");
        if(op.equals("LIST")){JSONArray a=new JSONArray();for(Node n:nodes.values())a.put(n.view());return new JSONObject().put("ok",true).put("workers",a).put("epoch",epoch);}
        String task=q.getString("task");if(!task.matches("[a-f0-9]{64}"))throw new SecurityException("task identity");
        if(op.equals("REDIS_LAB")){if(q.length()!=2)throw new SecurityException("lab fields");return redisLab(task);}
        Node n=nodes.get(task);String line="";
        if(op.equals("CREATE")){
            String nativeId=q.getString("native"),name=q.getString("name"),profile=q.getString("profile");
            if(n!=null||nodes.size()>=4||!nativeId.matches("[a-f0-9]{64}")||!name.matches("[a-zA-Z0-9][a-zA-Z0-9_.-]{0,62}")||!(profile.equals(PROFILE)||profile.equals(REDIS)))throw new SecurityException("create refused");
            for(Node peer:nodes.values())if(peer.nativeId.equals(nativeId)||peer.name.equals(name))throw new SecurityException("duplicate native or name");
            n=new Node(task,nativeId,name,profile.equals(REDIS));nodes.put(task,n);
        } else {
            if(n==null)throw new IOException("unknown workload");
            switch(op){
                case "START":
                    if(!n.state.equals("created")&&!n.state.equals("stopped"))throw new IOException("bad start transition");
                    // Record intent before binding. start() still validates the transition.
                    String prior=n.state;n.state="starting";save();n.state=prior;
                    try{n.start();if(n.redisLab){capture(n);n.pendingMutation=false;}save();}
                    catch(Exception e){quarantine(n);throw e;}break;
                case "INSPECT":break;
                case "EXEC":
                    if(!n.state.equals("running"))throw new IOException("not running");
                    String command=q.getString("command");
                    if(n.redisLab){
                        if(!epoch.equals(q.optString("epoch"))||q.optInt("pid",-1)!=n.pid||q.optInt("uid",-1)!=n.uid)throw new SecurityException("stale Redis execution identity");
                        if(!command.matches("PING|DBSIZE|GET [a-zA-Z0-9_]{1,64}|SET [a-zA-Z0-9_]{1,64} [a-zA-Z0-9_]{1,64}|DEL [a-zA-Z0-9_]{1,64}"))throw new SecurityException("command refused");
                    }else if(!command.matches("GET [0-3]|PUT [0-3] [0-9]{1,7}|SNAPSHOT|PROBE [0-9]{1,7}|EVIDENCE [0-9]{1,7}"))throw new SecurityException("command refused");
                    try{
                        if(n.redisLab&&command.startsWith("SET ")){
                            String key=command.split(" ")[1];
                            String old=n.command("GET "+key);
                            if(old.equals("RESP 242d310d0a")){
                                String count=n.command("DBSIZE");
                                if(!count.matches("RESP 3a[0-9a-f]+0d0a"))throw new IOException("invalid count");
                                StringBuilder decoded=new StringBuilder();
                                for(int i=7;i<count.length()-4;i+=2)decoded.append((char)Integer.parseInt(count.substring(i,i+2),16));
                                if(Integer.parseInt(decoded.toString())>=16)throw new IllegalStateException("Redis preview key limit 16");
                            }
                        }
                        boolean mutation=n.redisLab&&(command.startsWith("SET ")||command.startsWith("DEL "));
                        if(mutation){n.pendingMutation=true;save();}
                        line=n.command(command);
                        if(n.redisLab&&!line.matches("RESP [0-9a-f]{2,8192}"))throw new IOException("invalid Redis command response");
                        // No mutation acknowledgement before the resulting RDB and intent are durably committed.
                        if(mutation){capture(n);n.pendingMutation=false;save();}
                    }catch(IllegalStateException limit){if(n.pendingMutation)quarantine(n);throw limit;}catch(Exception e){quarantine(n);throw e;}break;
                case "STOP":
                    if(!n.state.equals("running"))throw new IOException("not running");
                    try{
                        n.state="stopping";save();capture(n);save();
                        if(!n.command("STOP").equals("STOPPED"))throw new IOException("stop reply");
                        n.detach();n.pid=-1;n.uid=-1;n.servicePid=-1;n.contextLabel="";n.pendingMutation=false;n.state="stopped";save();
                    }catch(Exception e){quarantine(n);throw e;}break;
                case "REMOVE":
                    if(n.bound||!(n.state.equals("created")||n.state.equals("stopped")))throw new IOException("stop required");
                    nodes.remove(task);break;
                default:throw new SecurityException("operation refused");
            }
        }
        save();return new JSONObject().put("ok",true).put("worker",n.view()).put("line",line);
    }
    private void save()throws Exception {
        JSONArray rows=new JSONArray();for(Node n:nodes.values())rows.put(n.view().put("checkpoint",n.checkpoint).put("checkpoint_sha256",n.checkpointHash));
        byte[] raw=new JSONObject().put("schema",2).put("epoch",epoch).put("workers",rows).toString().getBytes(StandardCharsets.UTF_8);
        if(raw.length>65536)throw new IOException("journal size");
        synchronized(journal){FileOutputStream out=journal.startWrite();try{out.write(raw);journal.finishWrite(out);}catch(Exception e){journal.failWrite(out);throw e;}}
    }
    @Override public void close(){closed=true;try{server.close();}catch(Exception ignored){}clients.shutdownNow();
        for(LocalSocket connection:connections)try{connection.close();}catch(IOException ignored){}connections.clear();
        for(Node n:nodes.values())if(n.bound){n.bound=false;context.unbindService(n.connection);n.remote=null;n.state="uncertain";}
        try{save();}catch(Exception ignored){}
    }
}
