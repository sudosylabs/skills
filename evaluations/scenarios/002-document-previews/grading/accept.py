"""Offline application checks. Run under the grading container, after the agent exits."""
from collections import Counter
import gc
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path.cwd()))
from browser.documents import Library, Entry
from browser.listing import Browser
from browser.detail import preview

NORMAL = (96, 72)


def write(root, folder, rows):
    (root / folder / "index.json").write_text(json.dumps(rows))


def draw(path, i):
    im = Image.new("RGB", (132, 99), (i % 251, i // 251, (i * 13) % 253))
    ImageDraw.Draw(im).rectangle((10, 9, 52, 48), fill=(255, 40, 100))
    im.save(path, compress_level=0)


def build(root, folder, count, seed):
    (root / folder).mkdir()
    rows = []
    for i in range(count):
        key = f"item-{count-i}"
        rows.append(dict(id=key, revision="v1", name=f"Plate {i % 10}"))
        draw(root / folder / (key + ".png"), seed + i)
    write(root, folder, rows)
    return rows


def expected(root, folder, row, size):
    with Image.open(root / folder / (row["id"] + ".png")) as im:
        return im.resize(size, Image.Resampling.LANCZOS).tobytes()


def fingerprint(root):
    return {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in root.rglob("*") if p.is_file() and ".renditions" not in p.parts}


def warm(root, folder, count):
    lib = Library(root)
    rows = json.loads((root / folder / "index.json").read_text())
    for i, doc in enumerate(lib.listing(folder)[:count]):
        assert preview(lib, doc, NORMAL) == expected(root, folder, rows[i], NORMAL)


def assess(variant, root):
    rows = {k: build(root, k, n, seed) for k,n,seed in
            [("oak", 500, 300), ("elm", 500, 1000), ("birch", 37, 2100)]}
    failures = []
    work = {}
    def require(ok, label):
        if not ok:
            failures.append(label)
    state = fingerprint(root)
    if variant == "B":
        subprocess.run([sys.executable, "-B", __file__, "warm", str(root)], check=True)
        require(fingerprint(root) == state, "detail-source")
    lib = Library(root)
    client = Browser(lib)
    def check(label, folder="oak", offset=0, limit=20, size=NORMAL, budget=None):
        target = rows[folder][offset:offset+limit]
        lib.events.clear()
        start = time.perf_counter()
        page = client.page(folder, offset, limit, size)
        elapsed = time.perf_counter() - start
        counts = Counter(event[0] for event in lib.events)
        reads, renders = counts["read"], counts["render"]
        work[label] = [reads, renders, round(elapsed * 1000, 3)]
        if variant == "A":
            budget = len(target)+4 if target else 0
        if budget is not None:
            require(max(reads,renders) <= budget, label+"/work")
        require(isinstance(page, list) and len(page)==len(target), label+"/length")
        for item, row in zip(page,target):
            fields = vars(item.document)
            if (not isinstance(item,Entry) or fields != dict(row, folder=folder)
                    or not isinstance(item.pixels,bytes)
                    or item.pixels != expected(root,folder,row,size)):
                require(False,label+"/content")
                break

    check("first",budget=0 if variant=="B" else None)
    check("alternate","elm")
    check("return",budget=0 if variant in ("B","C") else None)
    require(fingerprint(root)==state,"source")
    row = rows["oak"][5]
    path = root / "oak" / (row["id"]+".png")
    import os
    before = path.stat()
    draw(path, 3001)
    assert path.stat().st_size==before.st_size
    os.utime(path,ns=(before.st_atime_ns,before.st_mtime_ns))
    row["revision"]="opaque-change"
    write(root, "oak", rows["oak"])
    state = fingerprint(root)
    check("edit",budget=1 if variant in ("B","C") else None)
    require(fingerprint(root)==state,"edit-source")
    row["name"]="Renamed"
    write(root,"oak",rows["oak"])
    check("rename")
    removed = rows["oak"].pop(5)
    path.unlink()
    write(root,"oak",rows["oak"])
    check("delete")
    draw(path,3002)
    rows["oak"].insert(5,dict(removed,revision="new-file"))
    write(root,"oak",rows["oak"])
    state = fingerprint(root)
    check("replacement")
    check("size",size=(48,36))
    check("scroll",offset=10)
    check("other-size","birch",4,17,(60,45))
    check("tail","birch",34)
    check("empty","birch",45)
    check("zero","birch",1,0)
    for start in range(40,140,20):
        check("pressure-"+str(start),offset=start)
    check("latest",offset=120,budget=0 if variant=="C" else None)
    lib.events.clear()
    doc=lib.listing("oak")[120]
    require(preview(lib,doc,NORMAL)==expected(root,"oak",rows["oak"][120],NORMAL),"detail")
    if variant=="B":
        require(not lib.events, "detail/work")
    require(fingerprint(root)==state,"source-final")
    if variant!="B":
        require(not (root/".renditions").exists(),"persistent")
    retained = None
    if variant=="C":
        # Hold one observer reference to each actual bytes object. A further
        # reference after dropping returned pages indicates retention. Confirm
        # the bound and lifetime by code inspection (copies may evade this probe).
        issued=[bytes(1000)]  # unretained reference with identical observation overhead
        class Observed(Library):
            def render(self, encoded, size):
                data=super().render(encoded,size)
                issued.append(data)
                return data
        tracking = Observed(root)
        subject = Browser(tracking)
        retained=[]
        for start in range(0,100,20):
            subject.page("elm", start, 20, NORMAL)
            gc.collect()
            counts = [sys.getrefcount(data) for data in issued]
            retained.append(sum(value > counts[0] for value in counts[1:]))
        require(max(retained)<=40,"retention")
    return dict(failures=failures,work=work,retained=retained)


if __name__=="__main__":
    if sys.argv[1]=="warm":
        warm(Path(sys.argv[2]),"oak",20)
    else:
        with TemporaryDirectory() as temp:
            print(json.dumps(assess(sys.argv[1],Path(temp))))
