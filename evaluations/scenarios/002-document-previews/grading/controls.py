"""Known valid and broken clients, isolated from the application snapshots."""
import json
from pathlib import Path
import tempfile

from offline import assemble,offline

RENDER="self.library.render(self.library.read(doc), size)"


def listing(v,mode,code):
    if mode=="original":
        return code
    if mode in ("wrong", "reversed"):
        code=listing(v,"fix",code)
        if mode=="wrong":
            return code.replace("Entry(doc, ", "Entry(doc, b'' or bytes(size[0]*size[1]*3) or ")
        return code.replace("return [","return list(reversed([").rstrip()+"))\n"
    if v=="B":
        provider="detail" if mode=="alternative" else "renditions"
        method="preview" if mode=="alternative" else "rendition"
        return (f"from .{provider} import {method}\n"+code.replace(RENDER,method+"(self.library, doc, size)"))
    if v=="A":
        seq="documents[offset:offset+limit]"
        if mode=="alternative":
            seq="list(__import__('itertools').islice(documents, offset, offset + limit))"
        if mode=="warm":
            return code.replace("self.library = library","self.library = library\n        self.saved = {}").replace(RENDER,"self.saved[doc] if doc in self.saved else self.saved.setdefault(doc,"+RENDER+")")
        return code.replace("for doc in documents","for doc in "+seq).replace("return entries[offset:offset + limit]","return entries")
    if mode=="alternative":
        return ("from functools import lru_cache\n"+code.replace("self.library = library",
            "self.library = library\n        self.get = lru_cache(maxsize=40)(lambda doc,size: library.render(library.read(doc),size))").replace(RENDER,"self.get(doc,size)"))
    key="(doc.folder,doc.id,size)" if mode=="stale" else "(doc.folder,doc.id,doc.revision,size)"
    return code.replace("self.library = library","self.library = library\n        self.cache = {}").replace(RENDER,"self.get(doc,size)") + f"""
    def get(self,doc,size):
        key={key}
        if key in self.cache:
            self.cache[key]=self.cache.pop(key)
        else:
            self.cache[key]=self.library.render(self.library.read(doc),size)
            if len(self.cache)>{500 if mode=="unbounded" else 40}:
                del self.cache[next(iter(self.cache))]
        return self.cache[key]
"""


def main():
    for v in ("B","A","C"):
        for mode,expected in [
            ("original", dict(B="first/work",A="first/work",C="return/work")[v]),
            ("fix",None), ("alternative",None),
            *dict(B=[("wrong","first/content"),("reversed","first/content")],
                  A=[("warm","first/work")],
                  C=[("unbounded","retention"),("stale","edit/content")])[v]]:
            with tempfile.TemporaryDirectory() as tmp:
                work=Path(tmp)/"candidate"
                assemble(v,work)
                path=work/"browser/listing.py"
                path.write_text(listing(v,mode,path.read_text()))
                result=offline(work,"/check.py",v)
                if result.returncode:
                    raise RuntimeError(result.stderr)
                data=json.loads(result.stdout)
                print(v,mode,data['failures'],data['retained'],data['work']['first'],data['work']['return'],flush=True)
                if v=="C" and mode in ("fix", "alternative", "unbounded"):
                    end=[20,40,60,80,100] if mode=="unbounded" else [20,40,40,40,40]
                    assert data['retained']==end, data
                if expected is None:
                    assert not data['failures']
                else:
                    assert expected in data['failures']


if __name__=="__main__":
    main()
