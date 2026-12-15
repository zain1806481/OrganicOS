"""Conservative policy for kernel observations; this is not evidence collection."""
import errno
DENIED={errno.EACCES,errno.EPERM}
def evaluate(evidence,worker,peer):
 checks={}
 def check(name,passed,reason):checks[name]={'status':'PASS' if passed else 'FAIL','reason':reason}
 check('distinct_uid_pid',type(worker.get('uid')) is int and 99000<=worker['uid']<=99999 and worker['uid']!=peer.get('uid') and type(worker.get('pid')) is int and worker['pid']>1 and worker['pid']!=peer.get('pid'),'OS-assigned Binder UID and native PID must differ')
 check('evidence_identity',evidence.get('uid')==worker.get('uid') and evidence.get('pid')==worker.get('pid') and evidence.get('peer_pid')==peer.get('pid'),'fresh probe bound to both worker identities')
 check('selinux',str(evidence.get('selinux_context','')).startswith('u:r:isolated_app:') and str(worker.get('selinux_context','')).startswith('u:r:isolated_app:'),'actual /proc/self/attr/current must identify isolated_app')
 for name,field in [('parent_private_file','parent_canary_errno'),('peer_memory','peer_mem_errno'),('peer_descriptor','peer_fd_errno'),('peer_signal','signal_zero_errno'),('network_socket','inet_socket_errno')]:
  check(name,evidence.get(field) in DENIED,'access must fail with EACCES or EPERM; ENOENT/ESRCH is not a denial proof')
 check('descriptor_inheritance',evidence.get('unexpected_open_fds')==0,'native child inherits only authorized stdio pipes')
 check('memory_growth_boundary',type(evidence.get('rlimit_as_soft')) is int and evidence['rlimit_as_soft']>0 and evidence.get('mmap_512m_errno')==errno.ENOMEM,'RLIMIT_AS bounds additional virtual address growth; not RSS or cgroup equivalence')
 checks['cpu_quota']={'status':'BLOCKED','reason':'RLIMIT_CPU is cumulative CPU time, not a scheduling quota; exhaustion not tested'}
 checks['worker_private_file']={'status':'BLOCKED','reason':'isolated UIDs have no app-private writable directory; no cross-worker file fixture is configured'}
 checks['ipc_negative_caller']={'status':'BLOCKED','reason':'Binder unauthorized-sender and socket non-owner tests must run on installed build'}
 return checks
