/* Jellyfish OCI one-shot native runner. No emulator, chroot, mount or privilege.
 * Runs only APK-packaged image payloads selected and hashed by the Java service.
 * Android isolated_app + inherited platform seccomp are the outer boundary.
 */
#include <jni.h>
#include <unistd.h>
#include <sys/types.h>
#include <sys/resource.h>
#include <sys/prctl.h>
#include <sys/socket.h>
#include <sys/stat.h>
#include <sys/wait.h>
#include <sys/mman.h>
#include <poll.h>
#include <fcntl.h>
#include <errno.h>
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#define CAP 4096
typedef struct {int uid,pid,seccomp,file_errno,net_errno,limits_ok,capability_ok,memory_errno,descriptor_errno;unsigned long as,nofile,nproc,cpu;char context[128];} evidence;
static long millis(void){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec*1000L+t.tv_nsec/1000000L;}
static int ceiling(int what,rlim_t value){struct rlimit r={value,value};return setrlimit(what,&r);}
static void hex(const unsigned char *b,int n,char *out){static const char digits[]="0123456789abcdef";for(int i=0;i<n;i++){out[2*i]=digits[b[i]>>4];out[2*i+1]=digits[b[i]&15];}out[n*2]=0;}
JNIEXPORT jstring JNICALL Java_com_termux_app_organic_EphyraOciService_runImage(JNIEnv *env,jclass klass,jstring path,jobjectArray args,jint scopefd,jstring canary){
 (void)klass;int argc=(*env)->GetArrayLength(env,args);
 if(argc<1||argc>32)return (*env)->NewStringUTF(env,"{\"error\":\"argument limit\"}");
 char *argv[33]={0};char *exe=NULL,*privatepath=NULL;
 /* Release JNI pins before fork; all child operations below use native memory. */
 const char *ep=(*env)->GetStringUTFChars(env,path,NULL);exe=strdup(ep);(*env)->ReleaseStringUTFChars(env,path,ep);
 const char *cp=(*env)->GetStringUTFChars(env,canary,NULL);privatepath=strdup(cp);(*env)->ReleaseStringUTFChars(env,canary,cp);
 for(int i=0;i<argc;i++){jstring s=(*env)->GetObjectArrayElement(env,args,i);const char *a=(*env)->GetStringUTFChars(env,s,NULL);argv[i]=strdup(a);(*env)->ReleaseStringUTFChars(env,s,a);(*env)->DeleteLocalRef(env,s);}
 int out[2],err[2],ctl[2];int failed=pipe2(out,O_CLOEXEC);
 if(!failed)failed=pipe2(err,O_CLOEXEC);
 if(!failed)failed=pipe2(ctl,O_CLOEXEC);
 if(failed){for(int i=0;i<argc;i++)free(argv[i]);free(exe);free(privatepath);return (*env)->NewStringUTF(env,"{\"error\":\"pipe creation\"}");}
 long started=millis();pid_t pid=fork();
 if(pid==0){
  close(out[0]);close(err[0]);close(ctl[0]);
  prctl(PR_SET_PDEATHSIG,SIGKILL,0,0,0);
  dup2(out[1],1);dup2(err[1],2);
  int nullfd=open("/dev/null",O_RDONLY|O_CLOEXEC);if(nullfd>=0){dup2(nullfd,0);close(nullfd);}
  evidence e={0};e.uid=getuid();e.pid=getpid();e.seccomp=prctl(PR_GET_SECCOMP,0,0,0,0);
  int f=open("/proc/self/attr/current",O_RDONLY|O_CLOEXEC);if(f>=0){int n=read(f,e.context,sizeof(e.context)-1);if(n>0)e.context[n]=0;close(f);}
  for(int i=0;e.context[i];i++)if(e.context[i]=='\n'||e.context[i]=='\0'){e.context[i]=0;break;}
  f=open(privatepath,O_RDONLY|O_CLOEXEC);e.file_errno=f<0?errno:0;if(f>=0)close(f);
  f=socket(AF_INET,SOCK_STREAM|SOCK_CLOEXEC,0);e.net_errno=f<0?errno:0;if(f>=0)close(f);
  struct stat st;const char marker[]="jellyfish-oci-capability\n";
  e.capability_ok=fstat(scopefd,&st)==0&&S_ISREG(st.st_mode)&&pwrite(scopefd,marker,sizeof(marker)-1,0)==sizeof(marker)-1&&fsync(scopefd)==0;
  /* Only fd3 is intentionally inherited by image code; it is an individual regular file. */
  if(scopefd!=3)dup2(scopefd,3);
  fcntl(3,F_SETFD,0);
  struct rlimit old;getrlimit(RLIMIT_NOFILE,&old);
  rlim_t stop=old.rlim_cur>65536?65536:old.rlim_cur;
  for(int fd=4;fd<(int)stop;fd++)fcntl(fd,F_SETFD,FD_CLOEXEC);
  e.limits_ok=ceiling(RLIMIT_AS,64*1024*1024)==0;
  e.limits_ok &= ceiling(RLIMIT_CPU,2)==0;
  e.limits_ok &= ceiling(RLIMIT_NOFILE,32)==0;
  e.limits_ok &= ceiling(RLIMIT_NPROC,1)==0;
  e.limits_ok &= ceiling(RLIMIT_FSIZE,8*1024*1024)==0;
  e.limits_ok &= ceiling(RLIMIT_CORE,0)==0;
  e.limits_ok &= prctl(PR_SET_NO_NEW_PRIVS,1,0,0,0)==0;
  struct rlimit r;getrlimit(RLIMIT_AS,&r);e.as=r.rlim_cur;getrlimit(RLIMIT_CPU,&r);e.cpu=r.rlim_cur;getrlimit(RLIMIT_NOFILE,&r);e.nofile=r.rlim_cur;getrlimit(RLIMIT_NPROC,&r);e.nproc=r.rlim_cur;
  void *over=mmap(NULL,128*1024*1024,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS,-1,0);
  e.memory_errno=over==MAP_FAILED?errno:0;if(over!=MAP_FAILED)munmap(over,128*1024*1024);
  int opened[32],nopen=0;while(nopen<32){int d=open("/dev/null",O_RDONLY|O_CLOEXEC);if(d<0){e.descriptor_errno=errno;break;}opened[nopen++]=d;}
  for(int i=0;i<nopen;i++)close(opened[i]);
  write(ctl[1],&e,sizeof(e));
  if(!e.limits_ok||!e.capability_ok||e.seccomp!=2||strncmp(e.context,"u:r:isolated_app:",17)!=0||!(e.file_errno==EACCES||e.file_errno==EPERM)||!(e.net_errno==EACCES||e.net_errno==EPERM))_exit(125);
  chdir("/");char *const emptyenv[]={NULL};execve(exe,argv,emptyenv);
  dprintf(2,"execve_errno=%d\n",errno);_exit(126);
 }
 close(out[1]);close(err[1]);close(ctl[1]);
 evidence e={0};unsigned char stdoutbuf[CAP],stderrbuf[CAP];int sizes[2]={0,0},overflow=0,status=0,reaped=0,timeout=0;
 if(pid>0){
  int fds[2]={out[0],err[0]};fcntl(fds[0],F_SETFL,O_NONBLOCK);fcntl(fds[1],F_SETFL,O_NONBLOCK);
  while(!reaped){
   struct pollfd p[2]={{fds[0],POLLIN,0},{fds[1],POLLIN,0}};poll(p,2,20);
   for(int j=0;j<2;j++){
    unsigned char chunk[1024];ssize_t n;
    while((n=read(fds[j],chunk,sizeof(chunk)))>0){int room=CAP-sizes[j];int take=n>room?room:n;memcpy((j?stderrbuf:stdoutbuf)+sizes[j],chunk,take);sizes[j]+=take;if(n>room)overflow=1;}
   }
   if(millis()-started>3000||overflow){timeout=1;kill(pid,SIGKILL);}
   pid_t got=waitpid(pid,&status,WNOHANG);if(got==pid)reaped=1;else if(got<0&&errno!=EINTR)break;
  }
  for(int j=0;j<2;j++){unsigned char chunk[1024];ssize_t n;while((n=read(fds[j],chunk,sizeof(chunk)))>0){int room=CAP-sizes[j];int take=n>room?room:n;memcpy((j?stderrbuf:stdoutbuf)+sizes[j],chunk,take);sizes[j]+=take;if(n>room)overflow=1;}}
  fcntl(ctl[0],F_SETFL,O_NONBLOCK);ssize_t en=read(ctl[0],&e,sizeof(e));if(en!=sizeof(e))memset(&e,0,sizeof(e));
 }
 close(out[0]);close(err[0]);close(ctl[0]);
 char *stdouthex=malloc(CAP*2+1),*stderrhex=malloc(CAP*2+1),*result=malloc(CAP*4+4096);
 hex(stdoutbuf,sizes[0],stdouthex);hex(stderrbuf,sizes[1],stderrhex);
 snprintf(result,CAP*4+4096,"{\"uid\":%d,\"pid\":%d,\"seccomp\":%d,\"context\":\"%s\",\"parent_file_errno\":%d,\"network_socket_errno\":%d,\"memory_ceiling_errno\":%d,\"descriptor_ceiling_errno\":%d,\"limits_applied\":%s,\"storage_capability\":%s,\"rlimit_as\":%lu,\"rlimit_cpu_seconds\":%lu,\"rlimit_nofile\":%lu,\"rlimit_nproc\":%lu,\"exit_code\":%d,\"signal\":%d,\"timeout\":%s,\"output_overflow\":%s,\"reaped\":%s,\"stdout_hex\":\"%s\",\"stderr_hex\":\"%s\",\"native_execution_attempted\":true}",e.uid,e.pid,e.seccomp,e.context,e.file_errno,e.net_errno,e.memory_errno,e.descriptor_errno,e.limits_ok?"true":"false",e.capability_ok?"true":"false",e.as,e.cpu,e.nofile,e.nproc,reaped&&WIFEXITED(status)?WEXITSTATUS(status):-1,reaped&&WIFSIGNALED(status)?WTERMSIG(status):0,timeout?"true":"false",overflow?"true":"false",reaped?"true":"false",stdouthex,stderrhex);
 jstring answer=(*env)->NewStringUTF(env,result);
 for(int i=0;i<argc;i++)free(argv[i]);free(exe);free(privatepath);free(stdouthex);free(stderrhex);free(result);return answer;
}
