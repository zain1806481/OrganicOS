package com.termux.app.organic;
import android.app.Service;
import android.content.Intent;
import android.os.*;
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.util.*;
import java.util.concurrent.*;
import org.json.*;
/** Bounded one-shot OCI ABI. Only signed APK grants can authorize native code.
 * PFD is a single broker-owned regular writable file, never a host directory.
 */
public final class EphyraOciService extends Service {
 private static native String runImage(String path,String[] argv,int scopeFd,String canary);
 private final ExecutorService io=Executors.newSingleThreadExecutor();
 private boolean used,closed;
 private static String digest(File file)throws Exception {
  MessageDigest md=MessageDigest.getInstance("SHA-256");
  try(InputStream in=new FileInputStream(file)){byte[] b=new byte[16384];for(int n;(n=in.read(b))!=-1;)md.update(b,0,n);}
  StringBuilder s=new StringBuilder();for(byte b:md.digest())s.append(String.format(Locale.ROOT,"%02x",b&255));return s.toString();
 }
 private JSONObject grant(String manifest)throws Exception {
  byte[] raw;
  try(InputStream in=getAssets().open("ephyra-oci-grants.json")){ByteArrayOutputStream bytes=new ByteArrayOutputStream();byte[] b=new byte[4096];for(int n;(n=in.read(b))!=-1;){if(bytes.size()+n>32768)throw new IOException("grant limit");bytes.write(b,0,n);}raw=bytes.toByteArray();}
  if(raw.length>32768)throw new IOException("grant limit");
  JSONObject grants=new JSONObject(new String(raw,StandardCharsets.UTF_8));
  if(grants.getInt("schema")!=1)throw new IOException("grant schema");
  JSONObject g=grants.getJSONObject("images").getJSONObject(manifest);
  if(!g.getString("abi").equals("static-aarch64")||!g.getString("payload_sha256").matches("[a-f0-9]{64}")||!g.getString("library").matches("libjelly_oci_[a-f0-9]{16}\\.so"))throw new SecurityException("invalid signed grant");
  return g;
 }
 private final Messenger endpoint=new Messenger(new Handler(Looper.getMainLooper(),m->{
  if(m.sendingUid!=getApplicationInfo().uid||m.sendingUid==android.os.Process.myUid()||m.replyTo==null)return true;
  Bundle q=m.getData();String manifest=q.getString("manifest","");
  ParcelFileDescriptor storage=q.getParcelable("storage");
  if(!manifest.matches("sha256:[a-f0-9]{64}")||storage==null){if(storage!=null)try{storage.close();}catch(IOException ignored){}return true;}
  final Messenger reply=m.replyTo;final int sequence=m.what;
  synchronized(this){if(used||closed){try{storage.close();}catch(IOException ignored){}return true;}used=true;}
  io.execute(()->{
   JSONObject result=new JSONObject();
   try(ParcelFileDescriptor fd=storage){
    JSONObject g=grant(manifest);File payload=new File(getApplicationInfo().nativeLibraryDir,g.getString("library"));
    if(!digest(payload).equals(g.getString("payload_sha256")))throw new SecurityException("installed image payload digest mismatch");
    JSONArray command=g.getJSONArray("argv");if(command.length()<1||command.length()>32)throw new IOException("argv limit");
    String[] argv=new String[command.length()];
    for(int i=0;i<argv.length;i++){argv[i]=command.getString(i);if(argv[i].length()>1024||argv[i].indexOf(0)>=0)throw new IOException("invalid argv");}
    System.loadLibrary("ephyra_oci");
    result=new JSONObject(runImage(payload.getAbsolutePath(),argv,fd.getFd(),getApplicationInfo().dataDir+"/files/home/.organic-jelly/state/uncontainerize-v1/parent-canary"));
    result.put("manifest",manifest).put("payload_sha256",g.getString("payload_sha256"));
    result.put("service_uid",android.os.Process.myUid()).put("service_pid",android.os.Process.myPid());
    if(result.getInt("uid")!=android.os.Process.myUid()||!result.getString("context").startsWith("u:r:isolated_app:")||result.getInt("seccomp")!=2)throw new SecurityException("native isolated identity mismatch");
   }catch(Throwable e){try{result=new JSONObject().put("error",e.getClass().getSimpleName()+": "+String.valueOf(e.getMessage()));}catch(Exception ignored){}}
   try{Message response=Message.obtain(null,sequence);Bundle b=new Bundle();b.putInt("service_uid",android.os.Process.myUid());b.putString("result",result.toString());response.setData(b);reply.send(response);}catch(RemoteException ignored){}
  });
  return true;
 }));
 @Override public IBinder onBind(Intent intent){return endpoint.getBinder();}
 @Override public void onDestroy(){synchronized(this){closed=true;}io.shutdownNow();super.onDestroy();}
}
