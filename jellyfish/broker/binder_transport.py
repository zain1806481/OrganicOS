"""Native Unix-to-app Binder ingress. SO_PEERCRED authenticates the app UID.
No Binder attestation is invented from JSON: the Android broker checks sendingUid.
No process launcher, daemon, or shared-UID fallback exists in this client.
"""
import json,os,socket,struct,re
PROFILE='organic-android-isolated-kv:1'
class BrokerUnavailable(RuntimeError):pass
class BinderBrokerClient:
 def __init__(self,uid=None):self.uid=os.getuid() if uid is None else uid
 def request(self,operation,payload=None):
  q={'op':operation,**(payload or {})}
  raw=json.dumps(q,separators=(',',':')).encode()+b'\n'
  if len(raw)>8192:raise ValueError('oversized broker request')
  try:
   with socket.socket(socket.AF_UNIX,socket.SOCK_STREAM) as s:
    s.settimeout(6);s.connect('\0org.organicos.terminal.ephyra.binder.'+str(self.uid))
    pid,uid,gid=struct.unpack('3i',s.getsockopt(socket.SOL_SOCKET,socket.SO_PEERCRED,12))
    if uid!=self.uid or pid<=1:raise BrokerUnavailable('broker UID not authenticated')
    s.sendall(raw)
    with s.makefile('rb') as f:reply=f.readline(65537)
    if len(reply)>65536 or not reply.endswith(b'\n'):raise BrokerUnavailable('invalid broker framing')
    out=json.loads(reply)
    if type(out) is not dict:raise BrokerUnavailable('broker reply is not an object')
    if out.get('ok') is not True:raise BrokerUnavailable('broker refused: '+str(out.get('error'))[:160])
    if operation!='LIST':
     w=out.get('worker',{})
     if w.get('task')!=q.get('task'):raise BrokerUnavailable('workload correlation mismatch')
     if operation=='CREATE' and (w.get('native')!=q.get('native') or w.get('profile')!=PROFILE):raise BrokerUnavailable('create identity mismatch')
     if operation in ('START','EXEC'):
      if type(w.get('uid')) is not int or not 99000<=w['uid']<=99999 or w['uid']==self.uid or type(w.get('pid')) is not int or w['pid']<=1 or w.get('identity_source')!='Binder Message.sendingUid' or w.get('state')!='running':raise BrokerUnavailable('worker identity not channel verified')
    return out
  except (OSError,ValueError,KeyError) as e:raise BrokerUnavailable(str(e)) from e
