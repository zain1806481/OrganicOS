"""OCI execution preparation. Explicit owner engineering operation, not pull authority.
Reconstructs a private tree from verified CAS blobs; emits a signed-APK grant input.
No execution, subprocess, mounts, policy changes, network, or Docker dependency.
"""
import json, hashlib, tempfile, shutil
from pathlib import Path
from image_engine import *
def prepare(store,manifest,destination):
    require(D.fullmatch(manifest),"manifest digest required")
    destination=Path(destination);destination.mkdir(mode=0o700,parents=True,exist_ok=True)
    def blob(digest):
        require(D.fullmatch(digest),"CAS identity")
        p=store.root/"blobs/sha256"/digest[7:]
        data=p.read_bytes();require(sha(data)==digest,"CAS integrity mismatch")
        return p,data
    _,raw=blob(manifest);image=decode(raw)
    require(image.get("schemaVersion")==2 and image.get("mediaType") in MANIFEST,"manifest format")
    cd=descriptor(image.get("config"),CONFIG);_,configraw=blob(cd["digest"])
    require(len(configraw)==cd["size"],"config size mismatch");config=decode(configraw)
    require(config.get("architecture")=="arm64" and config.get("os")=="linux","platform mismatch")
    layers=image.get("layers");diffs=config.get("rootfs",{}).get("diff_ids")
    require(config.get("rootfs",{}).get("type")=="layers" and isinstance(layers,list) and isinstance(diffs,list) and 0<len(layers)<=64 and len(layers)==len(diffs),"layer shape")
    cfg=config.get("config",{});argv=(cfg.get("Entrypoint") or [])+(cfg.get("Cmd") or [])
    require(isinstance(argv,list) and 1<=len(argv)<=32 and all(isinstance(a,str) and len(a)<=1024 and "\0" not in a for a in argv),"argv contract")
    require(argv[0].startswith("/") and cfg.get("WorkingDir","") in ("","/") and not cfg.get("User") and not cfg.get("Volumes"),"one-shot ABI requires absolute entrypoint, default UID and cwd /, no volumes")
    # Initial ABI deliberately passes no inherited or image environment. Static no-libc hello qualifies.
    with store.lock(), tempfile.TemporaryDirectory(prefix=".grant-",dir=store.root) as tmp:
        root=Path(tmp);metadata={}
        for d,diff in zip(layers,diffs):
            descriptor(d,LAYERS);p,data=blob(d["digest"]);require(len(data)==d["size"],"layer size mismatch")
            metadata.update(extract_layer(p,LAYERS[d["mediaType"]],root,diff))
        name=relative(argv[0][1:]);p=root/name
        require(not p.is_symlink() and p.is_file() and p.resolve().is_relative_to(root.resolve()),"entrypoint must be a regular image file")
        require(metadata.get(name,{}).get("mode",0)&0o111,"image entrypoint not executable")
        info=elf_info(p)
        require(not info["interpreter"] and not info["dynamic"] and info["type"]==2,"only static ET_EXEC ARM64 ABI qualified for candidate")
        require(all(a>=16384 for a in info["load_alignments"]),"Android 16KiB page alignment required")
        payload=p.read_bytes();digest=sha(payload)[7:];library="libjelly_oci_"+digest[:16]+".so"
        target=destination/library
        if target.exists():require(sha(target.read_bytes())=="sha256:"+digest,"payload namespace collision")
        else:atomic(target,payload);target.chmod(0o400)
        grant={"abi":"static-aarch64","library":library,"payload_sha256":digest,"manifest":manifest,"config":cd["digest"],"layers":[d["digest"] for d in layers],"diff_ids":diffs,"image_path":argv[0],"argv":argv,"environment_policy":"empty; config Env unsupported","filesystem_policy":"no root path mapping; one broker-scoped regular FD","resource_policy":{"address_space_bytes":67108864,"cpu_seconds":2,"descriptors":32,"processes":1,"wall_ms":3000},"elf":info,"authorization":"inactive until approved, signed and installed APK"}
        atomic(destination/"ephyra-oci-grants.json",json.dumps({"schema":1,"images":{manifest:grant}},indent=2).encode())
        return grant
if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("manifest");p.add_argument("destination");a=p.parse_args()
    print(json.dumps(prepare(Store(),a.manifest,a.destination),indent=2))
