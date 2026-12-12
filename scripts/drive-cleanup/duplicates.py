"""Verify complete redundant review staging trees against durable copies."""
from reclaim import *
from collections import defaultdict

def files(d):
    require(d.is_dir() and d.resolve()==d,d)
    found={}
    def fail(e):raise e
    for base,dirs,names in os.walk(d,onerror=fail):
        for sub in dirs:require(not (Path(base)/sub).is_symlink(),sub)
        for name in names:
            p=Path(base)/name
            found[str(p.relative_to(d))]=stamp(p)
    return found

def same(s,t):
    a=files(s)
    b=files(t)
    require(a and a.keys()==b.keys() and all(a[k][2]==b[k][2] for k in a),'file set')
    hashes={k:digest(s/k) for k in a}
    require(all(digest(t/k)==v for k,v in hashes.items()),'hash mismatch')
    require(files(s)==a and files(t)==b,'changed')
    return a,b,hashes

def staged(apply=False):
    base=HOME/'Library/Application Support/AbsByAI Reviews'
    index=defaultdict(list)
    for root in base.glob('[0-9]*/page'):
        if root.parent.name.isdecimal() and (root/'index.html').is_file():
            index[(root/'index.html').stat().st_size].append(root)
    for p in Path('/private/tmp').glob('abs-review-stage-*'):
        if not re.fullmatch('abs-review-stage-[a-f0-9]{32}',p.name) or p.is_symlink() or not (p/'index.html').is_file():continue
        for t in index[(p/'index.html').stat().st_size]:
            try:a,b,h=same(p,t)
            except (ValueError,OSError):continue
            print(p,t,len(a),sum(v[2] for v in a.values()),flush=True)
            if apply:
                try:guard(p.name,p)
                except (ValueError,OSError):continue
                require(files(p)==a and files(t)==b,'changed')
                record(action='redundant stage verified',path=str(p),retained=str(t),hashes=h)
                for k in a:
                    require(stamp(t/k)==b[k] and stamp(p/k)==a[k],'changed')
                    (p/k).unlink()
                record(action='redundant stage removed',path=str(p),bytes=sum(v[2] for v in a.values()),retained=str(t))
            break
