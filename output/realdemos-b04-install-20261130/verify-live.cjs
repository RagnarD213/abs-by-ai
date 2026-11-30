const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const path=require('node:path');
const dir=__dirname,base='https://absbyai.com';
const copies=JSON.parse(fs.readFileSync(path.join(dir,'approved-copy.json')));
const assets=JSON.parse(fs.readFileSync(path.join(dir,'installed-local-assets.json')));
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
(async()=>{
 const jsRes=await fetch(base+'/exercises.js?verify=REALDEMOS-B04-20261130');assert.equal(jsRes.status,200);const js=await jsRes.text();
 const htmlRes=await fetch(base+'/?verify=REALDEMOS-B04-20261130');assert.equal(htmlRes.status,200);const html=await htmlRes.text();
 const ctx={module:{exports:{}}};vm.createContext(ctx);vm.runInContext(js,ctx);const lib=ctx.module.exports;
 const sets={};for(const key of ['EXERCISE_DEMO_IDS','EXERCISE_DEMO_REAL']){const found=html.match(new RegExp('const '+key+' = new Set\\(\\[([^\\n]*)'));assert(found,key);sets[key]=new Set([...found[1].matchAll(/'([^']+)'/g)].map(m=>m[1]));}
 const result={checked_at_utc:new Date().toISOString(),base,live_exercise_count:lib.EXERCISES.length,files:{},rendered_sheets:{},limitations:['Signed-in workout creation and native iOS/Android playback were not exercised. No production generation or account changes. No audible listening claimed.']};
 const oldPage=require('node:child_process').execFileSync('git',['show','e3e5958a^:public/index.html'],{encoding:'utf8',cwd:path.join(dir,'../..')});
 for(const key of Object.keys(sets)){const before=oldPage.match(new RegExp('const '+key+' = new Set\\(\\[([^\\n]*)'))[1];for(const m of before.matchAll(/'([^']+)'/g))assert(sets[key].has(m[1]),'Missing prior '+key+' '+m[1]);}
 for(const e of copies){
  assert.equal(JSON.stringify(lib.EXERCISE_BY_ID[e.id]),JSON.stringify(e),'approved copy '+e.id);
  assert(lib.exercisesForEquipment('full').some(x=>x.id===e.id));assert(!lib.exercisesForEquipment('min').some(x=>x.id===e.id));assert(lib.EXERCISE_BY_ID[e.swap]);
  for(const key of Object.keys(sets))assert(sets[key].has(e.id));
  const elements={};const el=id=>elements[id]||(elements[id]={style:{},addEventListener(){}});
  const render={EXERCISE_BY_ID:lib.EXERCISE_BY_ID,...sets,$:el,closeExerciseSheet(){},escapeHtml:s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;'),window:{}};
  vm.createContext(render);const body=html.slice(html.indexOf('function openExerciseSheet('),html.indexOf('function closeExerciseSheet('));assert(body);vm.runInContext(body,render);render.openExerciseSheet(e.id);
  const sheet=elements.exSheet.innerHTML;assert(sheet.includes('/exercise-demos/'+e.id+'.mp4'));assert(sheet.includes('/exercise-demos/'+e.id+'.jpg'));assert(!sheet.includes('AI-GENERATED'));assert(sheet.includes(e.setup));assert(sheet.includes(e.execution));assert(sheet.includes('controls playsinline'));assert.equal(elements.exSheetOverlay.style.display,'flex');
  result.rendered_sheets[e.id]={approved_copy:true,real_demo_without_ai_chip:true,native_controls:true,full_gym_selection:true};
  for(const ext of ['mp4','jpg']){
   const url=base+'/exercise-demos/'+e.id+'.'+ext;const res=await fetch(url);assert.equal(res.status,200);const mime=res.headers.get('content-type');assert(mime.includes(ext==='mp4'?'video/mp4':'image/jpeg'));
   const bytes=Buffer.from(await res.arrayBuffer());assert.equal(hash(bytes),assets[e.id][ext].sha256);assert.equal(bytes.length,assets[e.id][ext].bytes);
   const row={url,status:res.status,mime,sha256:hash(bytes),bytes:bytes.length};
   if(ext==='mp4'){const range=await fetch(url,{headers:{Range:'bytes=0-1023'}});assert.equal(range.status,206);const partial=Buffer.from(await range.arrayBuffer());assert(partial.equals(bytes.subarray(0,1024)));row.range={status:206,content_range:range.headers.get('content-range'),exact_bytes:true};}
   result.files[e.id+'.'+ext]=row;
  }
 }
 assert.equal(new Set(lib.EXERCISES.map(e=>e.id)).size,lib.EXERCISES.length);
 fs.writeFileSync(path.join(dir,'live-verification.json'),JSON.stringify(result,null,2)+'\n');
 console.log('PASS live: five approved entries, ten exact video/poster hashes, correct MIME, five byte ranges, five rendered exercise sheets, all prior demo memberships retained.');
})().catch(e=>{console.error(e);process.exit(1)});
