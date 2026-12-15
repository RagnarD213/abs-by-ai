"""Exact operations for calibrated float32 export recipes. No change of grade or colour space."""
import os
def far_mask(a):
    import numpy as np,cv2
    from scipy import ndimage as ndi
    solid=(a>=.25)
    if not solid.any() or not np.isfinite(a).all() or os.getenv('EDIT_FULL_DISTANCE'):
        return ndi.distance_transform_edt(a<.25)>3
    # Distance >3 iff no solid pixel lies inside the closed radius-3 disk.
    y,x=np.ogrid[-3:4,-3:4]
    return cv2.dilate(solid.view(np.uint8),((x*x+y*y)<=9).astype(np.uint8),
                      borderType=cv2.BORDER_CONSTANT,borderValue=0)==0

def checks(F,a,backgrounds,sigma=10,wrap=.12):
    """Yield one full-size check at a time, keeping only shared alpha work."""
    import numpy as np
    from scipy import ndimage as ndi
    if set(backgrounds)!={'pale','navy','pink'}:raise ValueError('all three checks required')
    A=a[...,None];inv=1-a
    cover=ndi.gaussian_filter(inv,sigma)[...,None]
    wrapm=wrap*cover*A
    product=F*A
    for name,bg in backgrounds.items():
        c=product+bg*(1-A)
        bb=np.stack([ndi.gaussian_filter(bg[...,k]*inv,sigma) for k in range(3)],-1)
        yield name,np.clip(c*(1-wrapm)+bb/np.maximum(cover,1e-3)*wrapm,0,1)

def prepare(source,dest):
    """Install in a NEW calibrated recipe directory only. Never modify source or references."""
    import hashlib,shutil
    from pathlib import Path
    src=Path(source);dest=Path(dest)
    allowed={'4a4f32b34a9efc0858bcdd311ae9f21b46ac25eb54743910a1e3d28a7ff42cb0',
             'b6d5b8b294c006b6e05f72fd5fabcb95192ed86e4f2b10fc9dafd18d56caf9ae'}
    if os.getenv('EDIT_LEGACY_EXPORT') or hashlib.sha256(src.read_bytes()).hexdigest() not in allowed:
        return False
    text=src.read_text().replace('far = ndi.distance_transform_edt(a < 0.25) > 3',
                                 'import native_exact\n    far = native_exact.far_mask(a)')
    if src.name=='export16.py':
        old='for k, bg in (("pale", bgs["pale"]), ("navy", navy), ("pink", bgs["pink"])):'
        if text.count(old)!=1:return False
        text=text.replace(old,'import native_exact\n        for k, view in native_exact.checks(Fr, ar, dict(bgs, navy=navy), WRAP_SIG, WRAP):').replace('comp(Fr, ar, bg) * 255','view * 255')
    compile(text,str(src),'exec')
    dest.mkdir(parents=True,exist_ok=True)
    with (dest/'native_exact.py').open('xb') as f:f.write(Path(__file__).read_bytes())
    with (dest/src.name).open('x') as f:f.write(text)
    return True
