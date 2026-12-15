package com.termux.app.organic;
import android.app.Service;
import android.content.Intent;
import android.os.*;
import java.io.*;
import java.util.concurrent.*;
/** Docker bridge v1: bounded native KV worker only. No arbitrary process or shell launch. */
public final class EphyraDockerWorkerService extends Service {
 private final ExecutorService executor=Executors.newSingleThreadExecutor();
 private java.lang.Process process;private BufferedReader input;private PrintWriter output;
 private volatile boolean closed=false;
 private final Messenger endpoint=new Messenger(new Handler(Looper.getMainLooper(),m->{
  if(m.sendingUid!=getApplicationInfo().uid||m.sendingUid==android.os.Process.myUid()||m.replyTo==null)return true;
  final Messenger reply=m.replyTo;final int id=m.what;
  final String command=m.getData().getString("cmd","");
  if(!command.matches("INIT|RESTORE( [0-9]{1,7}){5}|PUT [0-3] [0-9]{1,7}|GET [0-3]|PROBE [0-9]{1,7}|EVIDENCE [0-9]{1,7}|SNAPSHOT|STOP"))return true;
  executor.execute(()->{
   String result="ERROR";
   try{
    synchronized(EphyraDockerWorkerService.this){
    if(closed)throw new IOException("closed");
    if(process==null){
     if(!command.equals("INIT")&&!command.startsWith("RESTORE "))throw new IOException("not initialized");
     File binary=new File(getApplicationInfo().nativeLibraryDir,"libephyra_kv.so");
     ProcessBuilder builder=new ProcessBuilder(binary.getAbsolutePath());
     builder.directory(new File("/"));builder.environment().clear();builder.redirectError(new File("/dev/null"));
     process=builder.start();input=new BufferedReader(new InputStreamReader(process.getInputStream()));output=new PrintWriter(process.getOutputStream(),true);
    }
    }
    output.println(command);String line=input.readLine();
    if(line!=null&&line.length()<8192&&line.matches("READY [0-9]+ [0-9]+|OK|MISSING|VALUE [0-9]+|SNAPSHOT( [0-9]+){5}|PROBE( [0-9]+){3}|EVIDENCE .*|STOPPED")){
     result=line;
     if(command.equals("STOP")){if(!process.waitFor(2,TimeUnit.SECONDS)||process.exitValue()!=0)throw new IOException("stop failed");process=null;}
    }else throw new IOException("invalid reply");
   }catch(Exception e){result="ERROR";stopChild();}
   try{Message response=Message.obtain(null,id);Bundle data=new Bundle();data.putString("line",result);data.putInt("service_uid",android.os.Process.myUid());data.putInt("service_pid",android.os.Process.myPid());try{data.putString("selinux_context",new String(java.nio.file.Files.readAllBytes(java.nio.file.Paths.get("/proc/self/attr/current")),java.nio.charset.StandardCharsets.UTF_8).trim());}catch(Exception ignored){}response.setData(data);reply.send(response);}catch(RemoteException ignored){}
  });return true;
 }));
 @Override public IBinder onBind(Intent intent){return endpoint.getBinder();}
 private synchronized void stopChild(){if(process!=null){process.destroyForcibly();process=null;}}
 @Override public void onDestroy(){closed=true;stopChild();executor.shutdownNow();super.onDestroy();}
}
