"""Jellyfish OCI ingestion. Data-only storage; never executes downloaded content.
Supported: OCI/Docker schema2, linux/arm64, tar/gzip, anonymous Bearer auth.
Fail closed for foreign layers, devices, special files, unsafe links, unknown compression.
"""
import argparse, contextlib, fcntl, gzip, hashlib, io, json, os, re, shutil
import stat, struct, tarfile, tempfile, time, urllib.request, urllib.error, urllib.parse
from pathlib import Path, PurePosixPath
MAX_BLOB=128*1024*1024
MAX_TAR=256*1024*1024
MAX_TREE=512*1024*1024
MAX_FILES=30000
D=re.compile(r"sha256:[0-9a-f]{64}\Z")
INDEX={"application/vnd.oci.image.index.v1+json","application/vnd.docker.distribution.manifest.list.v2+json"}
MANIFEST={"application/vnd.oci.image.manifest.v1+json","application/vnd.docker.distribution.manifest.v2+json"}
LAYERS={"application/vnd.oci.image.layer.v1.tar":"tar","application/vnd.oci.image.layer.v1.tar+gzip":"gzip","application/vnd.docker.image.rootfs.diff.tar.gzip":"gzip"}
CONFIG={"application/vnd.oci.image.config.v1+json","application/vnd.docker.container.image.v1+json"}
class Refused(ValueError): pass
def require(ok,msg):
    if not ok: raise Refused(msg)
def sha(data): return "sha256:"+hashlib.sha256(data).hexdigest()
def pairs(items):
    d={}
    for k,v in items:
        require(k not in d,"duplicate JSON key"); d[k]=v
    return d
def decode(data):
    require(len(data)<=4*1024*1024,"JSON too large")
    v=json.loads(data,object_pairs_hook=pairs)
    require(isinstance(v,dict),"JSON object required")
    return v
def atomic(path,data):
    path=Path(path); path.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
    fd,tmp=tempfile.mkstemp(prefix=".tmp-",dir=path.parent)
    try:
        with os.fdopen(fd,"wb") as f:
            f.write(data);f.flush();os.fsync(f.fileno())
        os.replace(tmp,path)
        d=os.open(path.parent,os.O_DIRECTORY);os.fsync(d);os.close(d)
    finally:
        if os.path.exists(tmp):os.unlink(tmp)
def descriptor(d,types):
    require(isinstance(d,dict) and D.fullmatch(d.get("digest","")),"sha256 descriptor required")
    require(type(d.get("size")) is int and 0<=d["size"]<=MAX_BLOB,"descriptor size limit")
    require(d.get("mediaType") in types,"unsupported descriptor media type")
    require(not d.get("urls"),"external layer URLs refused")
    return d
def relative(name,allow_root=False):
    require(isinstance(name,str) and "\0" not in name and "\\" not in name and not name.startswith("/"),"unsafe path")
    parts=name.split("/")
    require(".." not in parts,"path traversal")
    parts=[p for p in parts if p not in ("",".")]
    require(all(len(p.encode())<=255 for p in parts) and len(name.encode())<4096,"path too long")
    require(bool(parts) or allow_root,"empty path")
    return "/".join(parts)
def safe_link(name,target):
    require(target and not target.startswith("/") and "\\" not in target and "\0" not in target,"unsafe symlink")
    parts=name.split("/")[:-1]
    for p in target.split("/"):
        if p=="..":
            require(bool(parts),"symlink escapes root");parts.pop()
        elif p not in ("","."):parts.append(p)
    return "/".join(parts)
def parents(root,name):
    p=root
    for s in name.split("/")[:-1]:
        p=p/s
        require(not p.is_symlink(),"symlink parent refused")
        if p.exists():require(p.is_dir(),"non-directory parent")
        else:p.mkdir(mode=0o700)
    return root/name
def remove(path):
    if path.is_symlink() or path.is_file():path.unlink()
    elif path.exists():shutil.rmtree(path)
def extract_layer(blob,kind,root,diff_id):
    """Only called on private staging trees under the store lock; no workload access."""
    require(D.fullmatch(diff_id),"invalid diff_id")
    root=Path(root)
    with tempfile.TemporaryFile() as raw:
        h=hashlib.sha256();size=0
        with open(blob,"rb") as source:
            stream=gzip.GzipFile(fileobj=source) if kind=="gzip" else source
            while True:
                chunk=stream.read(min(1024*1024,MAX_TAR+1-size))
                if not chunk:break
                size+=len(chunk);require(size<=MAX_TAR,"uncompressed layer limit")
                h.update(chunk);raw.write(chunk)
        require("sha256:"+h.hexdigest()==diff_id,"uncompressed layer digest mismatch")
        raw.seek(0)
        with tarfile.open(fileobj=raw,mode="r:") as t:
            members=[];names=set();total=0
            for m in t:
                require(len(members)<MAX_FILES,"layer entry limit")
                name=relative(m.name,True)
                if not name:
                    require(m.isdir(),"invalid root entry");continue
                require(name not in names,"duplicate layer path");names.add(name)
                require(not m.issparse(),"sparse file refused")
                require(m.isfile() or m.isdir() or m.issym() or m.islnk(),"special/device file refused")
                require(not m.mode&0o6000,"setuid/setgid refused")
                require(not any("xattr" in k.lower() or "sparse" in k.lower() for k in m.pax_headers),"extended privileges/sparse refused")
                total+=m.size;require(total<=MAX_TREE,"layer expansion limit")
                if m.issym():safe_link(name,m.linkname)
                if m.islnk():relative(m.linkname)
                base=name.rsplit("/",1)[-1]
                if base.startswith(".wh."):
                    require(m.isfile() and m.size==0,"invalid whiteout")
                    require(base==".wh..wh..opq" or (base[4:] not in ("",".","..") and not base[4:].startswith(".wh.")),"invalid whiteout name")
                members.append((name,m))
            # OCI whiteouts apply to lower layers regardless of tar ordering.
            for name,m in members:
                base=name.rsplit("/",1)[-1]
                if not base.startswith(".wh."):continue
                parent=name.rsplit("/",1)[0] if "/" in name else ""
                if base==".wh..wh..opq":
                    p=parents(root,(parent+"/x").lstrip("/")).parent
                    if p.exists():
                        require(p.is_dir() and not p.is_symlink(),"unsafe opaque directory")
                        for child in p.iterdir():remove(child)
                else:remove(parents(root,(parent+"/"+base[4:]).lstrip("/")))
            links=[];metadata={}
            for name,m in members:
                if name.rsplit("/",1)[-1].startswith(".wh."):continue
                p=parents(root,name)
                if m.isdir():
                    if p.is_symlink() or (p.exists() and not p.is_dir()):remove(p)
                    p.mkdir(mode=0o700,exist_ok=True)
                elif m.islnk():
                    links.append((name,m));continue
                else:
                    remove(p)
                    if m.issym():os.symlink(m.linkname,p)
                    else:
                        source=t.extractfile(m);require(source is not None,"missing file data")
                        fd=os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)
                        with source,os.fdopen(fd,"wb") as dest:shutil.copyfileobj(source,dest,1024*1024)
                        p.chmod(0o400) # Original mode is metadata, not execution authority.
                metadata[name]={"mode":m.mode,"uid":m.uid,"gid":m.gid,"type":m.type.decode("ascii")}
            for name,m in links:
                target=parents(root,relative(m.linkname))
                require(target.is_file() and not target.is_symlink(),"hardlink target must be regular existing file")
                p=parents(root,name);remove(p);shutil.copyfile(target,p);p.chmod(0o400)
                metadata[name]={"mode":m.mode,"uid":m.uid,"gid":m.gid,"type":"1"}
            count=0;total=0
            for d,ds,fs in os.walk(root,followlinks=False):
                count+=len(ds)+len(fs);require(count<=MAX_FILES,"tree entry limit")
                for f in fs:
                    p=Path(d)/f
                    if not p.is_symlink():total+=p.stat().st_size
            require(total<=MAX_TREE,"tree size limit")
            return metadata
class Redirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        require(urllib.parse.urlsplit(newurl).scheme=="https","non-TLS redirect refused")
        out=super().redirect_request(req,fp,code,msg,headers,newurl)
        if out and urllib.parse.urlsplit(req.full_url).netloc!=urllib.parse.urlsplit(newurl).netloc:
            out.remove_header("Authorization")
        return out
class Registry:
    def __init__(self,host,repo):
        self.host,self.repo=host,repo;self.token=None
        self.opener=urllib.request.build_opener(Redirect())
    def get(self,path,limit,expected=None):
        url="https://"+self.host+"/v2/"+self.repo+"/"+path
        headers={"Accept":", ".join(sorted(INDEX|MANIFEST)),"User-Agent":"Jellyfish-OCI/0.1"}
        for attempt in range(2):
            if self.token:headers["Authorization"]="Bearer "+self.token
            try:
                with self.opener.open(urllib.request.Request(url,headers=headers),timeout=30) as response:
                    data=response.read(limit+1);require(len(data)<=limit,"download limit")
                    reported=response.headers.get("Docker-Content-Digest")
                    if reported:require(D.fullmatch(reported) and sha(data)==reported,"registry digest mismatch")
                    if expected:
                        require(len(data)==expected["size"] and sha(data)==expected["digest"],"descriptor integrity mismatch")
                    return data
            except urllib.error.HTTPError as e:
                if e.code!=401 or attempt:raise
                challenge=e.headers.get("WWW-Authenticate","")
                require(challenge.lower().startswith("bearer "),"only anonymous Bearer auth supported")
                opts=dict(re.findall(r'(\w+)="([^"]*)"',challenge))
                realm=urllib.parse.urlsplit(opts.get("realm",""))
                require(realm.scheme=="https" and realm.hostname in (self.host,"auth.docker.io") and not realm.username and not realm.fragment,"untrusted auth realm")
                require(not realm.query,"auth realm query refused")
                query=urllib.parse.urlencode({"service":opts.get("service",self.host),"scope":"repository:"+self.repo+":pull"})
                with self.opener.open(opts["realm"]+"?"+query,timeout=30) as res:
                    auth=decode(res.read(1024*1024+1))
                self.token=auth.get("token",auth.get("access_token"))
                require(isinstance(self.token,str) and 0<len(self.token)<16384 and "\n" not in self.token,"invalid auth token")
        raise Refused("authentication failed")
def reference(ref):
    require(len(ref)<512 and re.fullmatch(r"[A-Za-z0-9._:/@-]+",ref),"invalid image reference")
    if "@" in ref:
        image,rev=ref.rsplit("@",1);require(D.fullmatch(rev),"digest reference required")
    else:
        image=ref;rev="latest"
        if ":" in image.rsplit("/",1)[-1]:image,rev=image.rsplit(":",1)
        require(re.fullmatch(r"[\w][\w.-]{0,127}",rev),"invalid tag")
    first=image.split("/")[0]
    if "/" in image and ("." in first or ":" in first or first=="localhost"):
        host,repo=image.split("/",1)
    else:host="registry-1.docker.io";repo=image if "/" in image else "library/"+image
    if host in ("docker.io","index.docker.io"):host="registry-1.docker.io"
    require(re.fullmatch(r"[a-z0-9][a-z0-9.-]*(?::[0-9]{1,5})?",host),"invalid registry")
    require(all(re.fullmatch(r"[a-z0-9]+(?:[._-][a-z0-9]+)*",p) for p in repo.split("/")),"invalid repository")
    return host,repo,rev
def elf_info(path):
    with open(path,"rb") as f:data=f.read(1024*1024)
    require(len(data)>=64 and data[:6]==b"\x7fELF\x02\x01","not little-endian ELF64")
    e=struct.unpack_from("<16sHHIQQQIHHHHHH",data)
    require(e[2]==183 and e[1] in (2,3),"not ARM64 executable")
    require(e[9]==56 and 0<e[10]<=128 and e[5]+e[9]*e[10]<=len(data),"invalid program headers")
    ph=[struct.unpack_from("<IIQQQQQQ",data,e[5]+i*e[9]) for i in range(e[10])]
    interp=[]
    for p in ph:
        if p[0]==3:
            require(p[2]+p[5]<=len(data),"oversized interpreter")
            interp.append(data[p[2]:p[2]+p[5]].rstrip(b"\0").decode("ascii"))
    return {"machine":"aarch64","type":e[1],"entry":e[4],"interpreter":interp,"dynamic":any(p[0]==2 for p in ph),"load_alignments":[p[7] for p in ph if p[0]==1],"sha256":sha(Path(path).read_bytes()),"native_execution_verified":False}
class Store:
    def __init__(self,path=None):
        self.root=Path(path or Path.home()/".organic-jelly/images-v1")
        self.root.mkdir(mode=0o700,parents=True,exist_ok=True)
    @contextlib.contextmanager
    def lock(self):
        with (self.root/".lock").open("a") as f:fcntl.flock(f,fcntl.LOCK_EX);yield
    def blob(self,data,digest=None):
        digest=digest or sha(data);require(D.fullmatch(digest) and sha(data)==digest,"blob digest mismatch")
        p=self.root/"blobs/sha256"/digest[7:]
        if p.exists():require(sha(p.read_bytes())==digest,"corrupt CAS blob")
        else:atomic(p,data);p.chmod(0o400)
        return p
    def pull(self,ref):
        host,repo,rev=reference(ref);reg=Registry(host,repo)
        with self.lock():
            raw=reg.get("manifests/"+rev,4*1024*1024)
            if D.fullmatch(rev):require(sha(raw)==rev,"pinned manifest mismatch")
            index_digest=sha(raw);self.blob(raw)
            manifest=decode(raw)
            require(manifest.get("schemaVersion")==2,"schema2 required")
            if manifest.get("mediaType") in INDEX:
                descriptors=manifest.get("manifests");require(isinstance(descriptors,list) and len(descriptors)<=256,"index bounds")
                matches=[d for d in descriptors if d.get("platform",{}).get("os")=="linux" and d.get("platform",{}).get("architecture")=="arm64" and d.get("platform",{}).get("variant","v8")=="v8"]
                require(len(matches)==1,"unique linux/arm64/v8 manifest required")
                d=descriptor(matches[0],MANIFEST)
                raw=reg.get("manifests/"+d["digest"],4*1024*1024,d);self.blob(raw,d["digest"]);manifest=decode(raw)
            require(manifest.get("mediaType") in MANIFEST and manifest.get("schemaVersion")==2,"image manifest required")
            image_digest=sha(raw);cd=descriptor(manifest.get("config"),CONFIG)
            config_raw=reg.get("blobs/"+cd["digest"],4*1024*1024,cd);self.blob(config_raw,cd["digest"]);config=decode(config_raw)
            require(config.get("os")=="linux" and config.get("architecture")=="arm64" and config.get("variant","v8")=="v8","config platform mismatch")
            layers=manifest.get("layers");require(isinstance(layers,list) and 0<len(layers)<=64,"layer count")
            rootfs=config.get("rootfs",{});diffs=rootfs.get("diff_ids")
            require(rootfs.get("type")=="layers" and isinstance(diffs,list) and len(diffs)==len(layers),"rootfs diff_ids mismatch")
            image=self.root/"images"/image_digest[7:]
            if image.exists():
                result=decode((image/"receipt.json").read_bytes());require(result["manifest"]==image_digest,"image cache identity")
                return result
            staging=Path(tempfile.mkdtemp(prefix=".image-",dir=self.root));tree=staging/"rootfs";tree.mkdir(mode=0o700);meta={}
            try:
                for d,diff in zip(layers,diffs):
                    descriptor(d,LAYERS)
                    data=reg.get("blobs/"+d["digest"],MAX_BLOB,d);blob=self.blob(data,d["digest"])
                    meta.update(extract_layer(blob,LAYERS[d["mediaType"]],tree,diff))
                result={"schema":1,"reference":ref,"registry":host,"repository":repo,"index":index_digest,"manifest":image_digest,"config":cd["digest"],"layers":[d["digest"] for d in layers],"diff_ids":diffs,"platform":"linux/arm64/v8","image_config":config.get("config",{}),"created_at":int(time.time()),"execution_authorized":False,"oci_compliance":False,"limitations":["no ownership/xattr restoration","safe relative symlinks only","no special files","no foreign/zstd layers","anonymous Bearer authentication only","no signature/provenance verification"]}
                atomic(staging/"receipt.json",json.dumps(result,indent=2).encode())
                atomic(staging/"file-metadata.json",json.dumps(meta,sort_keys=True).encode())
                image.parent.mkdir(mode=0o700,parents=True,exist_ok=True);os.rename(staging,image)
                return result
            finally:
                if staging.exists():shutil.rmtree(staging)
    def images(self):
        return [decode(p.read_bytes()) for p in sorted((self.root/"images").glob("*/receipt.json"))]
def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("--store")
    sub=parser.add_subparsers(dest="op",required=True)
    sub.add_parser("pull").add_argument("reference");sub.add_parser("images")
    sub.add_parser("elf").add_argument("path")
    a=parser.parse_args()
    result=elf_info(a.path) if a.op=="elf" else Store(a.store).pull(a.reference) if a.op=="pull" else Store(a.store).images()
    print(json.dumps(result,indent=2))
if __name__=="__main__":
    try:main()
    except (Refused,OSError,KeyError,TypeError,json.JSONDecodeError,tarfile.TarError,EOFError) as e:
        print(json.dumps({"status":"FAIL","error":str(e)}));raise SystemExit(2)
