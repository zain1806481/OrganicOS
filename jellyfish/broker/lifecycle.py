"""Docker isolated-worker lifecycle state machine, non-production reference adapter.
Android Binder implementation must supply the driver; never silently fall back to native process.
"""
from dataclasses import dataclass
import hashlib,re
class IsolationError(RuntimeError):pass
@dataclass
class Worker:
 task:str
 native:str
 state:str='created'
 uid:int=0
 pid:int=0
 checkpoint:str=''
class Lifecycle:
 def __init__(self,driver,parent_uid):self.driver=driver;self.parent_uid=parent_uid;self.workers={}
 def create(self,task,native):
  if not re.fullmatch('[a-f0-9]{64}',task) or not re.fullmatch('[a-f0-9]{64}',native) or task in self.workers:raise IsolationError('invalid or duplicate identity')
  w=Worker(task,native);self.workers[task]=w;return w
 def start(self,task,checkpoint=None):
  w=self.workers[task]
  if w.state not in ('created','stopped'):raise IsolationError('bad transition')
  if checkpoint is not None and (not isinstance(checkpoint,bytes) or hashlib.sha256(checkpoint).hexdigest()!=w.checkpoint):raise IsolationError('checkpoint mismatch')
  uid,pid=self.driver.start(w.native,checkpoint)
  if not (isinstance(uid,int) and 99000<=uid<=99999 and uid!=self.parent_uid and isinstance(pid,int) and pid>1):
   self.driver.stop(w.native);raise IsolationError('isolation identity not attested')
  w.uid=uid;w.pid=pid;w.state='running';return w
 def snapshot(self,task):
  w=self.workers[task]
  if w.state!='running':raise IsolationError('not running')
  payload=self.driver.snapshot(w.native)
  if not isinstance(payload,bytes) or len(payload)>8*1024*1024:raise IsolationError('invalid checkpoint')
  w.checkpoint=hashlib.sha256(payload).hexdigest();return payload
 def stop(self,task):
  w=self.workers[task]
  if w.state!='running':raise IsolationError('not running')
  if not self.driver.stop(w.native):raise IsolationError('worker stop unverified')
  w.state='stopped';w.pid=0;w.uid=0
class FakeDriver:
 def __init__(self,uid=99063):self.uid=uid;self.live=set()
 def start(self,native,checkpoint):self.live.add(native);return self.uid,12345
 def snapshot(self,native):return b'isolated checkpoint test'
 def stop(self,native):self.live.discard(native);return True
def test():
 t='a'*64;n='b'*64;d=FakeDriver();m=Lifecycle(d,10685);m.create(t,n);m.start(t);cp=m.snapshot(t);m.stop(t);m.start(t,cp);m.stop(t)
 assert not d.live
 d2=FakeDriver(10685);m2=Lifecycle(d2,10685);m2.create(t,n)
 try:m2.start(t)
 except IsolationError:pass
 else:raise AssertionError('shared UID accepted')
 assert not d2.live
 try:m.start(t,b'tampered')
 except IsolationError:pass
 else:raise AssertionError('bad checkpoint accepted')
 print('PASS lifecycle create/start/snapshot/stop/restart; shared UID and bad checkpoint rejected; fake driver only')
if __name__=='__main__':test()
