"""Strict Android isolated Binder driver boundary; no same-UID fallback.
A trusted Android-side Binder transport must implement request(command,payload) and
return signed-by-channel sender UID metadata, not a caller-supplied UID field.
"""
import hashlib
import re
from lifecycle import IsolationError

class AndroidIsolatedWorkerAdapter:
    def __init__(self, transport, terminal_uid):
        if not callable(getattr(transport,'request',None)):
            raise IsolationError('Android Binder transport unavailable')
        self.transport=transport
        self.terminal_uid=terminal_uid
        self.live={}
    def _request(self,operation,native,checkpoint=None):
        if not re.fullmatch(r'[a-f0-9]{64}',native):raise IsolationError('invalid native workload identity')
        reply=self.transport.request(operation,{'native':native,'checkpoint':checkpoint})
        if not isinstance(reply,dict) or reply.get('binder_verified') is not True:
            raise IsolationError('unattested Binder response')
        if reply.get('native') != native or reply.get('operation') != operation:
            raise IsolationError('Binder reply workload or operation mismatch')
        uid=reply.get('sender_uid')
        if type(uid) is not int or not 99000<=uid<=99999 or uid==self.terminal_uid:
            raise IsolationError('shared or invalid worker UID')
        return reply
    def start(self,native,checkpoint):
        if checkpoint is not None and not isinstance(checkpoint,bytes):raise IsolationError('invalid checkpoint')
        reply=self._request('RESTORE' if checkpoint is not None else 'INIT',native,checkpoint)
        uid,pid=reply['sender_uid'],reply.get('native_pid')
        if type(pid) is not int or pid<=1:raise IsolationError('invalid native PID')
        self.live[native]=uid
        return uid,pid
    def snapshot(self,native):
        if native not in self.live:raise IsolationError('worker not running')
        reply=self._request('SNAPSHOT',native)
        if reply['sender_uid']!=self.live[native]:raise IsolationError('worker identity changed')
        data=reply.get('checkpoint')
        if not isinstance(data,bytes) or len(data)>8*1024*1024:raise IsolationError('invalid checkpoint')
        return data
    def stop(self,native):
        if native not in self.live:return False
        reply=self._request('STOP',native)
        if reply['sender_uid']!=self.live[native] or reply.get('stopped') is not True:raise IsolationError('unverified stop')
        del self.live[native]
        return True
