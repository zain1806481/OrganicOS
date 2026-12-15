"""Native Jellyfish OCI client. Sole authority is the Android Binder broker."""
import argparse,json,os,re,secrets,socket,struct,sys
from pathlib import Path
from image_engine import Store,Refused,require
class Unavailable(RuntimeError):pass
class Client:
    def request(self,op,**payload):
        raw=json.dumps({"op":op,**payload},separators=(",",":")).encode()+b"\n"
        require(len(raw)<=8192,"request limit")
        try:
            with socket.socket(socket.AF_UNIX,socket.SOCK_STREAM) as s:
                s.settimeout(12);s.connect("\0org.organicos.terminal.ephyra.oci."+str(os.getuid()))
                pid,uid,gid=struct.unpack("3i",s.getsockopt(socket.SOL_SOCKET,socket.SO_PEERCRED,12))
                require(uid==os.getuid() and pid>1,"broker peer identity")
                s.sendall(raw)
                with s.makefile("rb") as stream:reply=stream.readline(131073)
                require(len(reply)<=131072 and reply.endswith(b"\n"),"reply framing")
                out=json.loads(reply)
                require(out.get("ok") is True,"broker refused: "+str(out.get("error")))
                if "task" in payload:require(out.get("worker",{}).get("task")==payload["task"],"task correlation")
                return out
        except (OSError,ValueError) as e:raise Unavailable(str(e)) from e
    def resolve(self,key):
        workers=self.request("LIST")["workers"]
        found=[w for w in workers if key in (w["task"],w["name"])]
        require(len(found)==1,"unique exact OCI name or task required")
        return found[0]
    def create(self,name,manifest):
        require(re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.-]{0,62}",name),"invalid name")
        return self.request("CREATE",task=secrets.token_hex(32),name=name,manifest=manifest)
def dispatch(args):
    parser=argparse.ArgumentParser(prog="jellyfish oci")
    sub=parser.add_subparsers(dest="op",required=True)
    sub.add_parser("pull").add_argument("reference")
    sub.add_parser("images");sub.add_parser("capabilities");sub.add_parser("nodes")
    create=sub.add_parser("create");create.add_argument("name");create.add_argument("manifest")
    for op in ("start","inspect","logs","stop","remove","exec"):sub.add_parser(op).add_argument("key")
    a=parser.parse_args(args)
    if a.op=="pull":result=Store().pull(a.reference)
    elif a.op=="images":result=Store().images()
    else:
        c=Client()
        if a.op in ("capabilities","nodes"):result=c.request("CAPABILITIES" if a.op=="capabilities" else "LIST")
        elif a.op=="create":result=c.create(a.name,a.manifest)
        else:
            w=c.resolve(a.key);result=c.request(a.op.upper(),task=w["task"])
            if a.op=="logs":
                r=result["worker"].get("result",{});sys.stdout.buffer.write(bytes.fromhex(r.get("stdout_hex","")));sys.stderr.buffer.write(bytes.fromhex(r.get("stderr_hex","")));return
    print(json.dumps(result,indent=2))
if __name__=="__main__":
    try:dispatch(sys.argv[1:])
    except (Unavailable,Refused,KeyError) as e:print("Jellyfish OCI: "+str(e),file=sys.stderr);raise SystemExit(2)
