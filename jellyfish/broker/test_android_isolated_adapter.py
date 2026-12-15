from android_isolated_adapter import AndroidIsolatedWorkerAdapter
from lifecycle import Lifecycle,IsolationError
class MockBinder:
 def __init__(self,uid):self.uid=uid
 def request(self,op,payload):
  return {'binder_verified':True,'native':payload['native'],'operation':op,'sender_uid':self.uid,'native_pid':2345,'checkpoint':b'checkpoint','stopped':True}
def check():
 task='a'*64;native='b'*64
 d=AndroidIsolatedWorkerAdapter(MockBinder(99063),10685);m=Lifecycle(d,10685);m.create(task,native);m.start(task);cp=m.snapshot(task);m.stop(task);m.start(task,cp);m.stop(task)
 for uid in (10685,10001):
  m=Lifecycle(AndroidIsolatedWorkerAdapter(MockBinder(uid),10685),10685);m.create(task,native)
  try:m.start(task)
  except IsolationError:pass
  else:raise AssertionError('unsafe UID accepted')
 try:AndroidIsolatedWorkerAdapter(object(),10685)
 except IsolationError:pass
 else:raise AssertionError('missing Binder accepted')
 print('PASS mock Binder lifecycle and fail-closed identity tests; real Binder transport not yet implemented')
if __name__=='__main__':check()
