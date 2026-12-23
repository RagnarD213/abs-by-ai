from pathlib import Path
import sys,json,os,hashlib,shutil
from PIL import Image
R=Path('/Users/danielrose/Projects/Claude/Projects/Abs By AI');W=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'.claude/skills/_shared/hyperframes'));import hfbuild as H
os.environ['RENDERQ_GROUP']='DS-47';Q=W/'hf';Q.mkdir(exist_ok=True);(W/'evidence').mkdir(exist_ok=True)
P=R/'photos/finalized social media photos';dur=196*1001/30000
# Annotated source landmarks measured against the full-resolution originals, not an artificial body reshape.
photos=[
 dict(id='A',name='Classic Front V',file='studio-gray-79',waist_y=3750,shoulders=[[771, 2300], [2793, 2415]],waist=[[1000,3750],[2350,3750]]),
 dict(id='B',name='Double Biceps',file='studio-blue-123',waist_y=3078,shoulders=[[1125, 1552], [2632, 1616]],waist=[[1236,3078],[2250,3078]]),
 dict(id='C',name='Glasses And Flared Lats',file='studio-blue-33',waist_y=3500,shoulders=[[727, 1891], [2656, 2230]],waist=[[895,3500],[2130,3500]]),
 dict(id='D',name='Yellow Shorts Front Pose',file='studio-blue-187',waist_y=3600,shoulders=[[800,2070],[2820,2100]],waist=[[1150,3600],[2410,3600]]),
 dict(id='E',name='Wide Double Biceps',file='studio-blue-66',waist_y=2737,shoulders=[[1936, 1288], [3394, 1315]],waist=[[2158,2737],[3132,2737]])]
# A scene-specific annotation layer extends the unchanged shared title-card project. The shared field, typography,
# motion timeline, fonts, lint/check and render remain the existing implementation; no copied/forked field renderer.
js=r'''<script>
(()=>{
 const c=__ANNOTATION__, root=document.getElementById('root'), tl=window.__timelines['__SCENE__'];
 const photo=document.createElement('div');photo.id='physique';Object.assign(photo.style,{position:'absolute',left:'0px',top:'500px',width:'1080px',height:'910px',overflow:'hidden'});
 const img=document.createElement('img');img.src='assets/person.png';Object.assign(img.style,{position:'absolute',left:c.photo.x+'px',top:(c.photo.y-500)+'px',width:c.photo.w+'px',height:c.photo.h+'px'});photo.appendChild(img);root.appendChild(photo);
 const NS='http://www.w3.org/2000/svg',svg=document.createElementNS(NS,'svg');svg.setAttribute('viewBox','0 0 1080 1920');Object.assign(svg.style,{position:'absolute',left:0,top:0,width:'1080px',height:'1920px',overflow:'visible'});root.appendChild(svg);
 const defs=document.createElementNS(NS,'defs');defs.innerHTML='<filter id="lineShadow"><feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#020916" flood-opacity=".8"/></filter><marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M 1 1 L 9 5 L 1 9" fill="none" stroke="#68c5ff" stroke-width="2"/></marker>';svg.appendChild(defs);
 function group(){let g=document.createElementNS(NS,'g');svg.appendChild(g);return g}
 function path(g,d,width=4,arrow=false){let p=document.createElementNS(NS,'path');for(const [k,v] of Object.entries({d,fill:'none',stroke:'#68c5ff','stroke-width':width,'stroke-linecap':'round','stroke-linejoin':'round',filter:'url(#lineShadow)'}))p.setAttribute(k,v);if(arrow)p.setAttribute('marker-end','url(#arrow)');g.appendChild(p);return p}
 function dot(g,x,y){let e=document.createElementNS(NS,'circle');for(const [k,v] of Object.entries({cx:x,cy:y,r:7,fill:'#d4f0ff',stroke:'#68c5ff','stroke-width':3}))e.setAttribute(k,v);g.appendChild(e);return e}
 function label(g,s,x,y,size){let t=document.createElementNS(NS,'text');for(const [k,v] of Object.entries({x,y,fill:'#f4faff','font-family':'Poppins','font-weight':700,'font-size':size,'text-anchor':'middle','paint-order':'stroke','stroke':'#07182b','stroke-width':7,'stroke-linejoin':'round'}))t.setAttribute(k,v);t.textContent=s;g.appendChild(t);return t}
 const wide=group();label(wide,'wide shoulders',540,445,56);
 c.shoulders.forEach((p,i)=>{const x=i?760:320, bend=i?Math.max(p[0]+90,850):Math.min(p[0]-90,230);const a=path(wide,`M ${x} 462 L ${bend} 515 L ${bend} ${p[1]-70} L ${p[0]} ${p[1]}`,4,true);const len=a.getTotalLength();a.style.strokeDasharray=len;tl.fromTo(a,{strokeDashoffset:len},{strokeDashoffset:0,duration:.36,ease:'power2.out'},2.528);dot(wide,p[0],p[1]);});
 tl.fromTo(wide,{opacity:0},{opacity:1,duration:.16,ease:'none'},2.528);
 const waist=group();label(waist,'small waist',540,1490,56);c.waist.forEach((p,i)=>{path(waist,`M ${i?650:430} 1434 L ${i?740:340} 1398 L ${p[0]} ${p[1]}`,4,true);dot(waist,p[0],p[1]);});tl.fromTo(waist,{opacity:0},{opacity:1,duration:.16,ease:'none'},3.691);
 const v=group();c.shoulders.forEach((p,i)=>{const w=c.waist[i],under=path(v,`M ${p[0]} ${p[1]} L ${w[0]} ${w[1]}`,12);under.setAttribute('stroke','#08182c');const line=path(v,`M ${p[0]} ${p[1]} L ${w[0]} ${w[1]}`,6);for(const l of [under,line]){let len=l.getTotalLength();l.style.strokeDasharray=len;tl.fromTo(l,{strokeDashoffset:len},{strokeDashoffset:0,duration:.55,ease:'power2.out'},3.992);}tl.to(line,{stroke:'#b4e9ff',duration:.65,yoyo:true,repeat:2,ease:'sine.inOut'},4.5);});tl.fromTo(v,{opacity:0},{opacity:1,duration:.02},3.992);
 const chip=document.createElement('div');Object.assign(chip.style,{position:'absolute',left:'160px',top:'1560px',width:'760px',height:'68px',borderRadius:'18px',background:'#06111e',border:'1px solid #407099',color:'#f4faff',fontFamily:'Poppins',fontSize:'31px',fontWeight:400,display:'flex',alignItems:'center',justifyContent:'center'});chip.textContent='Real Photo Of Me, Not AI-Generated';root.appendChild(chip);
 // Keep the photographic subject fixed; only the title, field, annotation entrances and line accents move.
 tl.seek(0);
})();
</script>'''
configs=[]
for p in photos:
 src=P/'_cutouts'/(p['file']+'_CUTOUT.png');im=Image.open(src);bbox=im.getbbox();scale=780/(p['waist_y']-bbox[1]);x=540-(bbox[0]+bbox[2])/2*scale;y=500-bbox[1]*scale
 ann={'photo':dict(x=x,y=y,w=im.width*scale,h=im.height*scale),'shoulders':[[round(x+a*scale,1),round(y+b*scale,1)] for a,b in p['shoulders']],'waist':[[round(x+a*scale,1),round(y+b*scale,1)] for a,b in p['waist']]}
 cfg={'id':'V03'+p['id'],'dur':dur,'canvas':[1080,1920],'lines':[{'s':s,'x':round((1080-H.text_w(s,84))/2,1),'y':yy} for s,yy in [('How to Get a',82),('V-Taper Physique.',200)]],'line_px':84,'rows':[],'drift':0}
 d=Q/cfg['id'];configs.append(dict(**p,source=str(P/(p['file']+'_FINAL_PRIMARY.jpg')),cutout=str(src),source_sha256=hashlib.sha256((P/(p['file']+'_FINAL_PRIMARY.jpg')).read_bytes()).hexdigest(),cutout_sha256=hashlib.sha256(src.read_bytes()).hexdigest(),scale=scale,photoBox=ann['photo'],shoulderPoints=ann['shoulders'],waistPoints=ann['waist'],annotation=ann,config=cfg,project=str(d),alphaBounds=list(bbox)))
 if '--prepare' in sys.argv:
  H.make_scene(R/'.claude/skills/_shared/hyperframes/title-card/title-card.template.htm',cfg,Q,assets=[(src,'person.png')]);f=d/'index.html';s=f.read_text();s=s.replace('</body>',js.replace('__ANNOTATION__',json.dumps(ann)).replace('__SCENE__',cfg['id'])+'\n</body>');f.write_text(s);H.lint_check(d)
 if '--snap' in sys.argv:
  with H._queue('DS47 photo stills '+p['id'],d,W/'evidence'/('photo-'+p['id']+'.png')):
   snaps=H.snapshot(d,[1.5,2.9,4.9]);
  for f in snaps:
   if f.name.startswith('._'):continue
   shutil.copy2(f,W/'evidence'/(p['id']+'-'+f.name))
 if '--render' in sys.argv:H.render(d,Q/'renders'/(cfg['id']+'.mov'))
(W/'records/photo-options.json').write_text(json.dumps(configs,indent=2)+'\n');print('OPTIONS_READY',flush=True)
