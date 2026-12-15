import io, json, os, tempfile, tarfile, unittest
from pathlib import Path
from image_engine import *
def archive(entries):
    out=io.BytesIO()
    with tarfile.open(fileobj=out,mode="w") as t:
        for name,kind,data in entries:
            m=tarfile.TarInfo(name)
            if kind=="dir":m.type=tarfile.DIRTYPE
            elif kind=="sym":m.type=tarfile.SYMTYPE;m.linkname=data
            elif kind=="hard":m.type=tarfile.LNKTYPE;m.linkname=data
            elif kind=="device":m.type=tarfile.CHRTYPE;m.devmajor=1;m.devminor=3
            else:m.size=len(data);m.mode=0o755 if kind=="exec" else 0o644
            t.addfile(m,io.BytesIO(data) if m.isfile() else None)
    return out.getvalue()
class Layers(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.base=Path(self.temp.name);self.root=self.base/"root";self.root.mkdir()
    def apply(self,entries,digest=None):
        raw=archive(entries);p=self.base/"layer";p.write_bytes(raw)
        return extract_layer(p,"tar",self.root,digest or sha(raw))
    def deny(self,entries):
        with self.assertRaises((Refused,OSError)):self.apply(entries)
    def test_regular_no_execution_authority(self):
        self.apply([("bin/app","exec",b"actual image bytes")])
        self.assertEqual((self.root/"bin/app").read_bytes(),b"actual image bytes")
        self.assertEqual((self.root/"bin/app").stat().st_mode&0o111,0)
    def test_traversal(self):self.deny([("../outside","file",b"x")])
    def test_absolute(self):self.deny([("/outside","file",b"x")])
    def test_duplicate(self):self.deny([("a","file",b"1"),("./a","file",b"2")])
    def test_device(self):self.deny([("dev/null","device",b"")])
    def test_symlink_escape(self):self.deny([("a","sym","../escape")])
    def test_symlink_absolute(self):self.deny([("a","sym","/data/data")])
    def test_symlink_parent(self):self.deny([("a","sym","safe"),("a/file","file",b"x")])
    def test_internal_symlink(self):
        self.apply([("bin/app","file",b"x"),("bin/alias","sym","app")])
        self.assertEqual(os.readlink(self.root/"bin/alias"),"app")
    def test_hardlink_escape(self):self.deny([("a","hard","../host")])
    def test_hardlink_symlink(self):self.deny([("a","sym","safe"),("b","hard","a")])
    def test_hardlink_copies(self):
        self.apply([("a","file",b"x"),("b","hard","a")])
        self.assertEqual((self.root/"b").read_bytes(),b"x")
        self.assertNotEqual((self.root/"a").stat().st_ino,(self.root/"b").stat().st_ino)
    def test_whiteout(self):
        self.apply([("keep","file",b"yes"),("gone","file",b"no")])
        self.apply([(".wh.gone","file",b"")])
        self.assertFalse((self.root/"gone").exists());self.assertTrue((self.root/"keep").exists())
    def test_opaque_preserves_new_entries_despite_tar_order(self):
        self.apply([("dir/old","file",b"old")])
        self.apply([("dir/new","file",b"new"),("dir/.wh..wh..opq","file",b"")])
        self.assertEqual([p.name for p in (self.root/"dir").iterdir()],["new"])
    def test_whiteout_same_layer_new_file(self):
        self.apply([("a","file",b"old")]);self.apply([("a","file",b"new"),(".wh.a","file",b"")])
        self.assertEqual((self.root/"a").read_bytes(),b"new")
    def test_whiteout_traversal(self):self.deny([(".wh...","file",b"")])
    def test_whiteout_payload(self):self.deny([(".wh.a","file",b"evil")])
    def test_diff_id(self):
        with self.assertRaises(Refused):self.apply([("a","file",b"x")],"sha256:"+"0"*64)
        self.assertEqual(list(self.root.iterdir()),[])
    def test_compressed_integrity(self):
        raw=archive([("a","file",b"x")]);p=self.base/"gzip";p.write_bytes(gzip.compress(raw))
        extract_layer(p,"gzip",self.root,sha(raw));self.assertEqual((self.root/"a").read_bytes(),b"x")
class Formats(unittest.TestCase):
    def test_duplicate_json(self):
        with self.assertRaises(Refused):decode(b'{"schemaVersion":2,"schemaVersion":1}')
    def test_bad_descriptor(self):
        for d in [{"digest":"sha256:../x","size":1,"mediaType":next(iter(LAYERS))},{"digest":"sha256:"+"0"*64,"size":True,"mediaType":next(iter(LAYERS))}]:
            with self.assertRaises(Refused):descriptor(d,LAYERS)
    def test_pin(self):self.assertEqual(reference("hello-world@sha256:"+"a"*64)[2],"sha256:"+"a"*64)
    def test_unsafe_ref(self):
        for r in ["https://evil/repo","a/../../x","x;id","x\n"]:
            with self.assertRaises(Refused):reference(r)
    def test_cas_corruption(self):
        with tempfile.TemporaryDirectory() as d:
            store=Store(d);p=store.blob(b"one");p.chmod(0o600);p.write_bytes(b"two")
            with self.assertRaises(Refused):store.blob(b"one")
if __name__=="__main__":unittest.main(verbosity=2)
