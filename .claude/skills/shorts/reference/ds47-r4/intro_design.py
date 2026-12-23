from pathlib import Path
import sys,json,os,shutil
from PIL import Image
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(R/'.claude/skills/_shared/hyperframes'));import hfbuild as H
os.environ['GATE_GROUP']='DS-47'
p=json.loads((W/'records/selected-photo-D.json').read_text());im=Image.open(p['cutout']);b=im.getbbox();scale=.34
x=540-(b[0]+b[2])/2*scale;y=360-b[1]*scale
ann={'photo':dict(x=x,y=y,w=im.width*scale,h=im.height*scale),'shoulders':[[x+a*scale,y+v*scale] for a,v in p['shoulders']],'waist':[[x+a*scale,y+v*scale] for a,v in p['waist']],'scale':scale,'visiblePhotoBottom':1580}
cfg={'id':'V04D','dur':196*1001/30000,'canvas':[1080,1920],'lines':[],'line_px':84,'rows':[],'drift':0}
js=r'''<style>
#titleBlock{position:absolute;top:35px;left:45px;width:990px;text-align:center;z-index:4}
#titleLead{font-size:49px;font-weight:400;color:#c9e3f5;letter-spacing:1.4px;line-height:1.5}
#titleMain{font-size:86px;line-height:1.25;letter-spacing:-2.4px;color:#f4faff;text-shadow:0 5px 22px #020916,0 0 45px #68c5ff22}
#titleMain em{font-style:normal;color:#9cdcff}
#titleRule{height:4px;width:590px;margin:20px auto 0;background:linear-gradient(90deg,transparent,#68c5ff,transparent);border-radius:4px;box-shadow:0 0 20px #68c5ff55}
#photoHalo{position:absolute;left:170px;top:440px;width:740px;height:1050px;background:radial-gradient(ellipse,#1c70ae45 0%,#1b69a91c 44%,transparent 70%);filter:blur(35px)}
#arcA,#arcB{position:absolute;border:2px solid #68c5ff12;border-radius:50%;width:1350px;height:1720px;left:-137px;top:255px;transform:rotate(-18deg);pointer-events:none}
#arcB{width:1490px;height:1860px;left:-209px;top:200px;border-color:#9ad9ff08}
#photoWindow{position:absolute;left:0;top:340px;width:1080px;height:1240px;overflow:hidden;filter:drop-shadow(0 12px 26px #02091666)}
.label{position:absolute;left:50%;transform:translateX(-50%);white-space:nowrap;border:1px solid #70bded65;border-radius:22px;background:linear-gradient(135deg,#123b60ef,#091c34ef);padding:8px 26px;font-size:46px;font-weight:700;line-height:1.35;color:#f4faff;box-shadow:0 8px 24px #02091666,inset 0 1px 0 #b8e9ff20}
#wideLabel{top:265px}#waistLabel{top:1568px}
#photoDisclosure{position:absolute;left:150px;top:1660px;width:780px;height:62px;border-radius:16px;border:1px solid #407099;background:#06111ef0;color:#f4faff;font-size:30px;font-weight:400;display:flex;align-items:center;justify-content:center}
</style><script>
(()=>{const c=__ANN__,root=document.getElementById('root'),tl=window.__timelines.V04D;
function div(id,html){let e=document.createElement('div');e.id=id;if(html)e.innerHTML=html;root.appendChild(e);return e}
const arcA=div('arcA'),arcB=div('arcB'),halo=div('photoHalo');
tl.fromTo(arcA,{rotation:-18,x:-25,y:0},{rotation:-10,x:25,y:-28,duration:6.54,ease:'sine.inOut'},0);
tl.fromTo(arcB,{rotation:12,x:20,y:0},{rotation:5,x:-20,y:32,duration:6.54,ease:'sine.inOut'},0);
tl.fromTo(halo,{opacity:.6,scale:.94},{opacity:1,scale:1.06,duration:3.25,yoyo:true,repeat:1,ease:'sine.inOut'},0);
const photo=div('photoWindow'),img=document.createElement('img');img.src='assets/person.png';Object.assign(img.style,{position:'absolute',left:c.photo.x+'px',top:(c.photo.y-340)+'px',width:c.photo.w+'px',height:c.photo.h+'px'});photo.appendChild(img);
const title=div('titleBlock','<div id="titleLead">How to Get a</div><div id="titleMain"><em>V-Taper</em> Physique.</div><div id="titleRule"></div>');
tl.fromTo(title,{opacity:.0,y:16},{opacity:1,y:0,duration:.42,ease:'expo.out'},0);
tl.fromTo('#titleRule',{scaleX:.65,opacity:.45},{scaleX:1,opacity:1,duration:2.1,yoyo:true,repeat:2,ease:'sine.inOut'},0);
const NS='http://www.w3.org/2000/svg';const svg=document.createElementNS(NS,'svg');svg.setAttribute('viewBox','0 0 1080 1920');Object.assign(svg.style,{position:'absolute',inset:0,width:'1080px',height:'1920px'});root.appendChild(svg);
const defs=document.createElementNS(NS,'defs');defs.innerHTML='<filter id="shadow" filterUnits="userSpaceOnUse" x="-200" y="-200" width="1480" height="2320"><feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#020916" flood-opacity=".95"/></filter>';svg.appendChild(defs);
function group(){let g=document.createElementNS(NS,'g');svg.appendChild(g);return g}
function path(g,d,col,width){let p=document.createElementNS(NS,'path');for(const [k,v] of Object.entries({d,fill:'none',stroke:col,'stroke-width':width,'stroke-linecap':'round','stroke-linejoin':'round',filter:'url(#shadow)'}))p.setAttribute(k,v);g.appendChild(p);return p}
function arrow(g,x0,y0,x1,y1){const len=Math.hypot(x1-x0,y1-y0),dx=(x1-x0)/len,dy=(y1-y0)/len,px=-dy,py=dx;const ex=x1-26*dx,ey=y1-26*dy;path(g,`M ${x0} ${y0} L ${ex} ${ey}`,'#06111e',21);path(g,`M ${x0} ${y0} L ${ex} ${ey}`,'#f4faff',12);const d=`M ${x1} ${y1} L ${x1-37*dx+20*px} ${y1-37*dy+20*py} L ${x1-37*dx-20*px} ${y1-37*dy-20*py} Z`;const a=document.createElementNS(NS,'path');a.setAttribute('d',d);a.setAttribute('fill','#f4faff');a.setAttribute('stroke','#06111e');a.setAttribute('stroke-width',4);a.setAttribute('stroke-linejoin','round');g.appendChild(a)}
const vg=group();const guides=[[112,860,278,1435],[968,860,802,1435]];
for(const q of guides){for(const [col,w] of [['#06111ed9',15],['#68c5ff',6]]){const p=path(vg,`M ${q[0]} ${q[1]} L ${q[2]} ${q[3]}`,col,w);const n=p.getTotalLength();p.style.strokeDasharray=n;tl.fromTo(p,{strokeDashoffset:n},{strokeDashoffset:0,duration:.5,ease:'power2.out'},3.992)}}
tl.fromTo(vg,{opacity:0},{opacity:1,duration:.02},3.992);
const shoulders=group();for(const p of c.shoulders)arrow(shoulders,p[0],460,p[0],p[1]-12);
tl.fromTo(shoulders,{opacity:0},{opacity:1,duration:.16},2.829);
const waist=group();c.waist.forEach((p,i)=>arrow(waist,i?1000:80,p[1],p[0]+(i?15:-15),p[1]));tl.fromTo(waist,{opacity:0},{opacity:1,duration:.16},3.992);
const wide=div('wideLabel','Wide Shoulders');wide.className='label';tl.fromTo(wide,{opacity:0},{opacity:1,duration:.16},2.528);
const small=div('waistLabel','Small Waist');small.className='label';tl.fromTo(small,{opacity:0},{opacity:1,duration:.16},3.691);
div('photoDisclosure','Real Photo Of Me, Not AI-Generated');tl.seek(0);
})();</script>'''
d=W/'hf/V04D'
if '--prepare' in sys.argv:
 H.make_scene(R/'.claude/skills/_shared/hyperframes/title-card/title-card.template.htm',cfg,W/'hf',assets=[(p['cutout'],'person.png')]);f=d/'index.html';f.write_text(f.read_text().replace('</body>',js.replace('__ANN__',json.dumps(ann))+'</body>'));H.lint_check(d)
 (W/'records/intro-layout.json').write_text(json.dumps({'config':cfg,'annotation':ann,'source':p,'enlargement':scale/p['scale'],'driven_by':{'Wide':2.528,'Shoulders':2.829,'Small':3.691,'Waist':3.992},'guides':[[112,860,278,1435],[968,860,802,1435]],'photoPolicy':'Existing real cutout scaled uniformly; no body or face reshape; lower legs cropped to enlarge approved photograph.'},indent=2)+'\n')
if '--snap' in sys.argv:
 with H._queue('DS47 R4 internal layout',d,W/'evidence/layout.png'):
  for f in H.snapshot(d,[.1,2.9,4.9,6.4]):
   if not f.name.startswith('._'):shutil.copy2(f,W/'evidence'/f.name)
if '--render' in sys.argv:H.render(d,W/'hf/renders/V04D.mov')
print('DESIGN_DONE',flush=True)
