"""Protocol/policy tests only. These do not qualify Binder or kernel isolation."""
import errno,unittest
from unittest.mock import patch
import docker_binder_routes as routes
from binder_transport import BrokerUnavailable,PROFILE
from boundaries import evaluate
class Handler:
 def __init__(self):self.code=None;self.body=None;self.command='POST'
 def reply(self,n,b,*a):self.code=n;self.body=b
 fail=reply
 def empty(self):return True
class Tests(unittest.TestCase):
 def test_other_profile_is_not_intercepted(self):
  h=Handler();self.assertFalse(routes.create(h,{'Image':'organic-redis-native:8.12.1'},{'name':['keep']}));self.assertIsNone(h.code)
 def test_no_shared_uid_fallback(self):
  h=Handler()
  with patch.object(routes.client,'request',side_effect=BrokerUnavailable('offline')):
   self.assertTrue(routes.create(h,{'Image':PROFILE},{'name':['test']}));self.assertEqual(h.code,409)
 def test_shell_and_network_overrides_refused(self):
  for extra in [{'Cmd':['sh']},{'HostConfig':{'NetworkMode':'host'}},{'HostConfig':{'Binds':['/data:/data']}}]:
   h=Handler()
   with patch.object(routes.client,'request') as call:
    routes.create(h,dict(Image=PROFILE,**extra),{'name':['test']});self.assertEqual(h.code,409);call.assert_not_called()
 def test_missing_broker_does_not_fabricate_workers(self):
  with patch.object(routes.client,'request',side_effect=BrokerUnavailable('offline')),patch.object(routes,'JOURNAL',__import__('pathlib').Path('/path-that-does-not-exist')):self.assertEqual(routes.inventory(),[])
 def test_enoent_is_not_security_denial(self):
  w=dict(uid=99064,pid=100,selinux_context='u:r:isolated_app:s0');peer=dict(uid=99065,pid=101)
  e=dict(uid=99064,pid=100,peer_pid=101,selinux_context='u:r:isolated_app:s0',parent_canary_errno=errno.ENOENT)
  c=evaluate(e,w,peer);self.assertEqual(c['parent_private_file']['status'],'FAIL');self.assertEqual(c['ipc_negative_caller']['status'],'BLOCKED')
 def test_shared_identity_rejected(self):
  w=dict(uid=10685,pid=100);self.assertEqual(evaluate({},w,w)['distinct_uid_pid']['status'],'FAIL')
if __name__=='__main__':unittest.main()
