"""Opt-in Docker fixed-KV lifecycle adapter; broker is the sole worker owner.
The current production Redis profile is never routed here.
"""
import hashlib,json,os,re,secrets,time
from pathlib import Path
from binder_transport import BinderBrokerClient,BrokerUnavailable,PROFILE
client=BinderBrokerClient()
JOURNAL=Path.home()/'.organic-jelly/state/android-isolation-v1/broker/lifecycle.json'
def inventory():
 try:return client.request('LIST')['workers']
 except BrokerUnavailable:
  if not JOURNAL.exists():return []
  if JOURNAL.is_symlink() or JOURNAL.stat().st_size>65536:raise BrokerUnavailable('invalid broker journal')
  if JOURNAL.stat().st_uid!=os.getuid():raise BrokerUnavailable('journal owner mismatch')
  rows=json.loads(JOURNAL.read_text())['workers']
  if type(rows) is not list or len(rows)>4:raise BrokerUnavailable('invalid journal workers')
  return [dict(r,state='uncertain',uid=-1,pid=-1) for r in rows]
def find(target):
 rows=[r for r in inventory() if target in (r['task'],r['name']) or len(target)>=12 and r['task'].startswith(target)]
 if len(rows)>1:raise BrokerUnavailable('ambiguous isolated workload')
 return rows[0] if rows else None
def summary(w):
 state=w['state'];return {'Id':w['task'],'Names':['/'+w['name']],'Image':PROFILE,'ImageID':'sha256:'+hashlib.sha256(PROFILE.encode()).hexdigest(),'Command':'fixed Android isolated KV','Created':0,'State':state,'Status':state+' (Android isolated; acceptance pending)','Ports':[],'Labels':{'organic.isolation':'android-isolated-unverified'},'Mounts':[],'HostConfig':{'NetworkMode':'none'}}
def create(handler,body,q,native_name_conflict=False):
 if type(body) is not dict or body.get('Image')!=PROFILE:return False
 try:
  if set(body)-{'Image','Labels','HostConfig'} or body.get('HostConfig',{}) not in ({},{'Isolation':'android-isolated','NetworkMode':'none'}) or body.get('Labels',{}) not in ({},{'organic.isolation':'android-isolated'}):raise ValueError('only fixed profile and no network are allowed')
  if set(q)-{'name'} or len(q.get('name',['']))!=1:raise ValueError('invalid name query')
  name=q.get('name',['isolated-'+secrets.token_hex(4)])[0]
  if native_name_conflict:raise ValueError('existing native workload name')
  task=secrets.token_hex(32);native=secrets.token_hex(32)
  client.request('CREATE',dict(task=task,native=native,name=name,profile=PROFILE))
  handler.reply(201,{'Id':task,'Warnings':['Fixed isolated KV profile; production security acceptance pending; Redis migration unsupported']})
 except (BrokerUnavailable,ValueError,KeyError,TypeError) as e:handler.fail(409,str(e))
 return True
def route(handler,target,operation,q):
 try:
  w=find(target)
  if w is None:return False
  task=w['task']
  if handler.command=='GET' and operation=='json':
   handler.reply(200,{'Id':task,'Name':'/'+w['name'],'Platform':'android','Driver':'ephyra-android-binder','State':{'Status':w['state'],'Running':w['state']=='running','Pid':w['pid'],'ExitCode':0,'Error':'reconciliation required' if w['state']=='uncertain' else ''},'Config':{'Image':PROFILE,'Labels':{'organic.isolation':'android-isolated-unverified'}},'HostConfig':{'NetworkMode':'none'},'Mounts':[],'OrganicAndroidIdentity':w})
  elif handler.command=='POST' and operation in ('start','stop'):
   if not handler.empty() or set(q)-({'t'} if operation=='stop' else set()):raise ValueError('unsupported lifecycle options')
   client.request(operation.upper(),{'task':task});handler.reply(204,'',True)
  elif handler.command=='DELETE' and operation is None:
   if not handler.empty() or q:raise ValueError('force and volume removal refused')
   client.request('REMOVE',{'task':task});handler.reply(204,'',True)
  else:handler.fail(501,'isolated profile supports create/start/stop/inspect/remove; no generic exec or shell')
 except (BrokerUnavailable,ValueError,KeyError,TypeError) as e:handler.fail(409,str(e))
 return True
