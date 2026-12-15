"""Fail-closed adapter contract for future Android isolated Docker workloads.
Does not claim that a Docker native process is isolated. No production mutations.
"""
import dataclasses,os,pathlib,json,hashlib
@dataclasses.dataclass(frozen=True)
class Binding:
    docker_task:str
    native_id:str
    worker_uid:int
    terminal_uid:int
    checkpoint_sha256:str
    android_isolated:bool
    kernel_namespace_equivalent:bool=False

def validate(b):
    if not isinstance(b,Binding):raise TypeError('binding required')
    if not b.docker_task or not b.native_id:raise ValueError('missing workload identity')
    if len(b.checkpoint_sha256)!=64 or any(c not in '0123456789abcdef' for c in b.checkpoint_sha256):raise ValueError('invalid checkpoint digest')
    if not b.android_isolated or b.worker_uid==b.terminal_uid or not 99000<=b.worker_uid<=99999:raise PermissionError('Android isolated worker UID not verified')
    return {'workload':b.docker_task,'native':b.native_id,'android_uid_isolated':True,'kernel_namespace_equivalent':b.kernel_namespace_equivalent,'production_ready':False,'missing':'trusted binder lifecycle, checkpoint attestation and Docker start/stop/exec adapter'}

def selftest():
    b=Binding('test','test',10685,10685,'a'*64,False)
    try:validate(b)
    except PermissionError:pass
    else:raise AssertionError('shared UID was accepted')
    b=dataclasses.replace(b,worker_uid=99063,android_isolated=True)
    assert validate(b)['android_uid_isolated']
    b=dataclasses.replace(b,worker_uid=10685)
    try:validate(b)
    except PermissionError:pass
    else:raise AssertionError('forged isolated flag accepted')
    print(json.dumps({'contract':'docker-bridge-v1','shared_uid_rejected':True,'isolated_uid_shape_accepted':True,'forged_flag_rejected':True,'production_integration':False}))
if __name__=='__main__':selftest()
