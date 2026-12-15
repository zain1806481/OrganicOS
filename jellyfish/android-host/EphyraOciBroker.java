package com.termux.app.organic;
import android.content.*;
import android.net.*;
import android.os.*;
import android.util.AtomicFile;
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.util.*;
import java.util.concurrent.*;
import org.json.*;
/** Independent Jellyfish OCI lifecycle. Docker is only a client.
 * Signed, content-bound, static ARM64 one-shot workloads. No shared-UID fallback.
 * Separate journal/socket leave the verified KV/Redis broker unchanged.
 */
public final class EphyraOciBroker implements AutoCloseable {
 private final Context context;
 private final Handler main=new Handler(Looper.getMainLooper());
 private final String epoch=UUID.randomUUID().toString();
 private final File root;
 private final AtomicFile journal;
 private final Map<String,JSONObject> nodes=new LinkedHashMap<>();
 private final ExecutorService clients=new ThreadPoolExecutor(2,2,0,TimeUnit.SECONDS,new ArrayBlockingQueue<>(4),new ThreadPoolExecutor.AbortPolicy());
 private final Set<LocalSocket> sockets=ConcurrentHashMap.newKeySet();
 private final LocalServerSocket server;
 private volatile boolean closed;
 private int sequence;
 public EphyraOciBroker(Context c)throws Exception{
  context=c.getApplicationContext();root=new File(context.getFilesDir(),"home/.organic-jelly/state/oci-workloads-v1");
  if(!root.isDirectory()&&!root.mkdirs())throw new IOException("OCI state unavailable");
  File evidence=new File(context.getFilesDir(),"home/.organic-jelly/state/uncontainerize-v1");if(!evidence.isDirectory()&&!evidence.mkdirs())throw new IOException("evidence directory");
  File canary=new File(evidence,"parent-canary");
  if(!canary.exists())try(FileOutputStream out=new FileOutputStream(canary)){out.write("uncontainerize-private-canary\n".getBytes(StandardCharsets.US_ASCII));out.getFD().sync();}
  journal=new AtomicFile(new File(root,"lifecycle.json"));
  if(journal.getBaseFile().exists()){
   byte[] raw=journal.readFully();if(raw.length>262144)throw new IOException("journal size");
   JSONObject saved=new JSONObject(new String(raw,StandardCharsets.UTF_8));if(saved.getInt("schema")!=1)throw new IOException("journal schema");
   JSONArray rows=saved.getJSONArray("workers");if(rows.length()>8)throw new IOException("journal node limit");
   for(int i=0;i<rows.length();i++){
    JSONObject n=rows.getJSONObject(i);if(!n.getString("task").matches("[a-f0-9]{64}")||!n.getString("manifest").matches("sha256:[a-f0-9]{64}"))throw new SecurityException("journal identity");
    if(!n.getString("state").matches("created|exited"))n.put("state","uncertain");
    nodes.put(n.getString("task"),n);
   }
  }
  server=new LocalServerSocket("org.organicos.terminal.ephyra.oci."+android.os.Process.myUid());save();
  Thread accept=new Thread(this::accept,"ephyra-oci-ingress");accept.setDaemon(true);accept.start();
 }
 private void accept(){
  while(!closed)try{
   LocalSocket s=server.accept();s.setSoTimeout(8000);
   if(s.getPeerCredentials().getUid()!=android.os.Process.myUid()){s.close();continue;}
   sockets.add(s);
   try{clients.execute(()->serve(s));}catch(RejectedExecutionException e){sockets.remove(s);s.close();}
  }catch(IOException e){if(!closed)android.util.Log.e("EphyraOCI","accept",e);}
 }
 private void serve(LocalSocket socket){
  try(LocalSocket s=socket){
   ByteArrayOutputStream bytes=new ByteArrayOutputStream();InputStream in=s.getInputStream();int b;
   while((b=in.read())!=-1){
    java.io.FileDescriptor[] fds=s.getAncillaryFileDescriptors();
    if(fds!=null){for(java.io.FileDescriptor fd:fds)try{android.system.Os.close(fd);}catch(Exception ignored){}throw new SecurityException("external descriptors refused");}
    if(b=='\n')break;if(bytes.size()>=8192)throw new IOException("request limit");bytes.write(b);
   }
   if(b!='\n'||s.getAncillaryFileDescriptors()!=null)throw new SecurityException("framing refused");
   JSONObject reply;
   try{reply=request(new JSONObject(bytes.toString("UTF-8")));}
   catch(Exception e){reply=new JSONObject().put("ok",false).put("error",e.getClass().getSimpleName()+": "+String.valueOf(e.getMessage()));}
   s.getOutputStream().write((reply.toString()+"\n").getBytes(StandardCharsets.UTF_8));
  }catch(Exception ignored){}finally{sockets.remove(socket);}
 }
 private JSONObject grants()throws Exception{
  ByteArrayOutputStream bytes=new ByteArrayOutputStream();
  try(InputStream in=context.getAssets().open("ephyra-oci-grants.json")){byte[] b=new byte[4096];for(int n;(n=in.read(b))!=-1;){if(bytes.size()+n>32768)throw new IOException("grant size");bytes.write(b,0,n);}}
  JSONObject g=new JSONObject(bytes.toString("UTF-8"));if(g.getInt("schema")!=1)throw new IOException("grant schema");return g.getJSONObject("images");
 }
 private final class Run {
  final CountDownLatch connected=new CountDownLatch(1),finished=new CountDownLatch(1);
  final int id=++sequence;
  volatile Messenger remote;volatile JSONObject result;volatile int sender=-1;volatile boolean bound,disconnected;
  final Messenger receiver=new Messenger(new Handler(Looper.getMainLooper(),m->{
   int uid=m.sendingUid;
   if(m.what!=id||uid<99000||uid>99999||uid==android.os.Process.myUid()||m.getData().getInt("service_uid",-1)!=uid)return true;
   try{result=new JSONObject(m.getData().getString("result","{}"));sender=uid;}catch(Exception ignored){}
   finished.countDown();return true;
  }));
  final ServiceConnection connection=new ServiceConnection(){
   public void onServiceConnected(ComponentName n,IBinder b){remote=new Messenger(b);connected.countDown();}
   public void onServiceDisconnected(ComponentName n){disconnected=true;finished.countDown();}
   public void onBindingDied(ComponentName n){disconnected=true;finished.countDown();}
   public void onNullBinding(ComponentName n){disconnected=true;connected.countDown();finished.countDown();}
  };
  JSONObject execute(JSONObject node)throws Exception{
   String task=node.getString("task");
   main.post(()->{try{bound=context.bindIsolatedService(new Intent(context,EphyraOciService.class),Context.BIND_AUTO_CREATE,"oci_"+task.substring(0,16)+"_"+UUID.randomUUID().toString().replace('-','_'),context.getMainExecutor(),connection);if(!bound)connected.countDown();}catch(Exception e){connected.countDown();}});
   try{
    if(!connected.await(4,TimeUnit.SECONDS)||remote==null)throw new IOException("OCI isolated bind unavailable");
    File work=new File(root,task);if(!work.isDirectory()&&!work.mkdirs())throw new IOException("workload storage");
    File data=new File(work,"data");
    try(ParcelFileDescriptor storage=ParcelFileDescriptor.open(data,ParcelFileDescriptor.MODE_CREATE|ParcelFileDescriptor.MODE_READ_WRITE)){
     Message m=Message.obtain(null,id);Bundle q=new Bundle();q.putString("manifest",node.getString("manifest"));q.putParcelable("storage",storage);m.setData(q);m.replyTo=receiver;remote.send(m);
     if(!finished.await(5,TimeUnit.SECONDS)||disconnected||result==null||result.has("error"))throw new IOException("OCI run unavailable: "+(result==null?"no result":result.optString("error")));
    }
    JSONObject g=grants().getJSONObject(node.getString("manifest"));
    if(result.getInt("uid")!=sender||result.getInt("service_uid")!=sender||result.getInt("pid")<=1||result.getInt("service_pid")<=1||!result.getString("context").startsWith("u:r:isolated_app:")||result.getInt("seccomp")!=2||!result.getBoolean("limits_applied")||result.getInt("memory_ceiling_errno")!=12||result.getInt("descriptor_ceiling_errno")!=24||!result.getBoolean("storage_capability")||!result.getBoolean("reaped")||!result.getString("manifest").equals(node.getString("manifest"))||!result.getString("payload_sha256").equals(g.getString("payload_sha256")))throw new SecurityException("OCI execution evidence mismatch");
    if(!Arrays.asList(1,13).contains(result.getInt("parent_file_errno"))||!Arrays.asList(1,13).contains(result.getInt("network_socket_errno")))throw new SecurityException("OCI boundary absent");
    return result.put("identity_source","Binder Message.sendingUid").put("epoch",epoch).put("evidence_scope","isolated child before exec plus image stdout/exit").put("oci_compliance",false).put("production_isolation_accepted",false);
   }finally{
    CountDownLatch unbound=new CountDownLatch(1);
    main.post(()->{try{if(bound){bound=false;context.unbindService(connection);}}finally{unbound.countDown();}});
    if(!unbound.await(2,TimeUnit.SECONDS))throw new IOException("OCI unbind not confirmed");
   }
  }
 }
 private synchronized JSONObject request(JSONObject q)throws Exception{
  if(closed)throw new IOException("closed");
  Set<String> fields=new HashSet<>(Arrays.asList("op","task","name","manifest"));Iterator<String> keys=q.keys();
  while(keys.hasNext())if(!fields.contains(keys.next()))throw new SecurityException("unsupported request field");
  String op=q.getString("op");
  if(op.equals("CAPABILITIES"))return new JSONObject().put("ok",true).put("epoch",epoch).put("grants",grants()).put("abi","static-aarch64-one-shot").put("wall_timeout_ms",3000).put("network","none").put("filesystem","single-file FD; no rootfs path remapping").put("cpu_limit","2 cumulative CPU seconds; no quota").put("oci_compliance",false);
  if(op.equals("LIST"))return new JSONObject().put("ok",true).put("workers",new JSONArray(nodes.values())).put("epoch",epoch);
  String task=q.getString("task");if(!task.matches("[a-f0-9]{64}"))throw new SecurityException("task identity");
  JSONObject node=nodes.get(task);
  if(op.equals("CREATE")){
   String name=q.getString("name"),manifest=q.getString("manifest");JSONObject g=grants().getJSONObject(manifest);
   if(node!=null||nodes.size()>=8||!name.matches("[a-zA-Z0-9][a-zA-Z0-9_.-]{0,62}"))throw new SecurityException("create refused");
   for(JSONObject n:nodes.values())if(n.getString("name").equals(name))throw new SecurityException("duplicate name");
   node=new JSONObject().put("task",task).put("name",name).put("manifest",manifest).put("payload_sha256",g.getString("payload_sha256")).put("state","created").put("created",System.currentTimeMillis()/1000).put("runtime","jellyfish-oci-android-binder").put("oci_compliance",false);nodes.put(task,node);save();
  }else{
   if(node==null)throw new IOException("unknown OCI workload");
   switch(op){
    case "START":
     if(!node.getString("state").matches("created|exited"))throw new IOException("start transition refused");
     node.put("state","starting");save();
     try{JSONObject result=new Run().execute(node);node.put("result",result).put("state","exited").put("finished",System.currentTimeMillis()/1000);save();}
     catch(Exception e){node.put("state","uncertain");save();throw e;}break;
    case "INSPECT":case "LOGS":break;
    case "STOP":
     if(!node.getString("state").matches("created|exited"))throw new IOException("active or uncertain workload; automatic adoption refused");
     break;
    case "REMOVE":
     if(!node.getString("state").matches("created|exited"))throw new IOException("uncertain removal refused");
     // Durable data survives remove. No implicit volume deletion.
     nodes.remove(task);save();break;
    case "EXEC":throw new IOException("one-shot workload has exited; exec unsupported");
    default:throw new SecurityException("unsupported OCI operation");
   }
  }
  return new JSONObject().put("ok",true).put("worker",node).put("epoch",epoch);
 }
 private void save()throws Exception{
  byte[] raw=new JSONObject().put("schema",1).put("epoch",epoch).put("workers",new JSONArray(nodes.values())).toString().getBytes(StandardCharsets.UTF_8);
  if(raw.length>262144)throw new IOException("journal limit");
  FileOutputStream out=journal.startWrite();try{out.write(raw);journal.finishWrite(out);}catch(Exception e){journal.failWrite(out);throw e;}
 }
 @Override public void close(){closed=true;try{server.close();}catch(Exception ignored){}clients.shutdownNow();for(LocalSocket s:sockets)try{s.close();}catch(Exception ignored){}}
}
