'use strict';
const $=s=>document.getElementById(s), tm=t=>t?new Date(t*1000).toLocaleTimeString([], {hour:'numeric',minute:'2-digit',second:'2-digit'}):'never';
function el(tag,cls,txt){const e=document.createElement(tag);if(cls)e.className=cls;if(txt!==undefined)e.textContent=txt;return e}
let ETA={jobs:{}};
function etaLine(id){const e=ETA.jobs&&ETA.jobs[id];if(!e||e.kind==='dan')return null;
 const p=el('div','eta '+e.kind,(e.kind==='eta'?'ETA ':'')+e.text);if(e.confidence)p.append(el('span','conf',e.confidence));
 const w=el('div','etawrap');w.append(p);if(e.detail)w.append(el('div','etadetail',e.detail));return w}
function describe(a,now){
 const waiting=a.requested?Math.max(0,Math.floor(now-a.requested)):0;
 const elapsed=waiting+'s elapsed'+(waiting>120?' · Over 2 minutes, waiting for a safe opening':'');
 const peer=a.peer;
 const released=peer?peer+' is using its slot.':'Edit slot released.';
 const stages={
  review:'In AI review'+(a.models?.length?' with '+a.models.join(' and '):'')+' · '+released,
  feedback:'Checking review feedback · '+released,
  incomplete:'Review incomplete · '+released,
  checked:'Review finished · Edit slot released.',
  draining:'Review requested · Waiting for a safe stopping point.',
  borrowed:'Using the '+peer+' slot temporarily.',
  finishing:'Finishing this step, then pausing · '+elapsed,
  returning:'Next to resume · '+(peer?'Waiting for '+peer+' to finish its current step.':'Waiting for capacity.')+' · '+elapsed,
  granted:'Slot returned · Waiting for first correction step · '+elapsed,
  resumed:'Resumed for corrections'+(a.delay!=null?' · First step after '+a.delay+'s':''),
  paused:'Paused with progress saved · Waiting to resume.',
  unknown:'Slot status unconfirmed. Check the latest reading.'
 };
 return (stages[a.phase]||stages.unknown)+(a.helper?(a.held?' · Review check running':' · Review check queued'):'');
}
function job(a,stage){let r=el('div','job');r.append(el('strong','',a.title),el('div','',stage+(a.urgent?' · Priority':'')));if(a.phase)r.className+=' share '+a.phase;
 if(a.phase==='granted'||a.phase==='returning')r.append(el('div','etadetail','Timing depends on the next safe opening and available resources.'));
 if(a.external)r.append(el('div','etadetail','Waiting for external processing'));
 for(const t of a.timed||[])r.append(el('div','etadetail',(t.running?'Running':'Queued')+' · similar steps took up to '+Math.ceil(t.estimate)+'s · '+Math.max(0,Math.floor(Date.now()/1000-t.since))+'s elapsed'));
 const e=a.id&&!a.phase&&!(a.occupies&&ETA.jobs?.[a.id]?.kind==='slot')&&etaLine(a.id);if(e)r.append(e);return r}
function card(h,v,route,now,titles={}){
 const d=v.data||{};
 const unconfirmed=Boolean(v.error||(v.age||0)>120||
   (d.issues||[]).some(issue=>/scheduler version needs checking|pinned scheduler differs/i.test(issue)));
 const box=el('article'),top=el('div','cardtop'),name=el('div'),c=el('div','slots',(d.lowerBound&&!unconfirmed?'≥ ':'')+String(unconfirmed?(d.used>0?'≥ '+d.used:'?'):(d.used??'?'))+' / '+String(d.cap??'?'));c.append(el('span','','edit slots used'));name.append(el('h3','macname',h.toUpperCase()),el('div','role',h==='m6'?'Dan’s daily Mac':'Editing Mac'));top.append(name,c);box.append(top);
 if(d.cap){const bar=el('div','bar');for(let i=0;i<Math.min(d.cap,12);i++)bar.append(el('i',d.used!=null&&i<d.used?'on':''));box.append(bar)}
 box.append(el('p','muted',(v.lastSuccess?'Last full reading: '+tm(v.lastSuccess):'No full reading yet')+' · Observed '+tm(v.readAt)+(v.busy?' · Updating…':'')));
 if(v.error||(v.age||0)>120)box.append(el('p','warn',(v.error||'Reading is stale')+'. Last attempt: '+tm(v.attempt)));
 if(d.note)box.append(el('p','muted',d.note));
 if((d.alerts||[]).length){const w=el('div','warn');for(const alert of d.alerts)w.append(el('p','','Overnight queue: '+alert));
  const a=el('a','','Open the full overnight report');a.href='/batch-report';a.target='_blank';w.append(a);box.append(w)}
 for(const issue of d.issues||[])box.append(el('p','warn',issue));
 if(!v.data)return box;
 const jobs=d.jobs,active=jobs.filter(j=>j.occupies),res=(route?.reserved[h]||[]).filter(id=>!jobs.some(j=>j.id===id&&(j.occupies||j.phase)));
 box.append(el('small','label','IN PRODUCTION'));
 for(const a of active){let stage=a.held?'Render slot held'+(a.held>1?' × '+a.held:''):a.tickets?'Waiting for a render step':a.states.includes('promoted')?'Slot reserved':'In production, current step unknown';box.append(job(a,a.phase?describe(a,now)+(a.held&&!a.helper?' · Render step running':''):stage))}
 if(!active.length)box.append(el('p','muted',unconfirmed?'Production status unconfirmed. Do not assume these slots are free.':d.used==null?'Current edits unknown.':'No production edits recorded.'));
 const review=jobs.filter(a=>!a.occupies&&a.phase);
 if(review.length)box.append(el('small','label','REVIEW AND RESUMPTION'));
 for(const a of review)box.append(job(a,describe(a,now)));
 const isWaiting = a => !a.phase && !a.occupies && (a.batchStage || res.includes(a.id) ||
   ((!a.auxiliary || a.workKind!=='setup') && a.states.some(s=>s==='waiting'||s==='parked')));
 const waiting=jobs.filter(isWaiting);
 const auxiliary=jobs.filter(j=>!j.phase && j.auxiliary && !isWaiting(j));
 if(auxiliary.length){
   box.append(el('small','label','SETUP / HELPER WORK (NOT EDIT SLOTS)'));
   for(const a of auxiliary)box.append(job(a,(a.workKind==='setup'?'Setup':'Helper work')+' · '+(a.held?'Render step running':'Waiting for a render step')+(a.states.includes('stalled')?' · Edit slot released':'')));
 }
 if(waiting.length||res.length||d.dedicated){
   box.append(el('small','label','WAITING OR RESERVED'));
   for(const a of waiting){
     const status=[a.batchStage || (a.states.includes('parked')?'Parked for reserved work':'Waiting for an edit slot')];
     if(res.includes(a.id))status.push('Slot reserved');
     if(a.held)status.push('Render step running');
     if(a.tickets)status.push(a.tickets+' render steps queued');
     box.append(job(a,status.join(' · ')));
   }
   for(const id of res.filter(id=>!waiting.some(j=>j.id===id)))box.append(job({title:titles[id]||'Project name needs checking'},'Routed here, slot reserved'));
   if(d.dedicated)box.append(el('p','job','Dedicated to '+(titles[d.dedicated]||'Project name needs checking')));
 }
 box.append(el('div','health','Memory: '+(d.pressure||'unknown')+' · '+(d.renders??'?')+(d.renders===1?' render step running · ':' render steps running · ')+(d.tickets??'?')+' render steps queued'));
 const more=el('details');more.dataset.key=h+'info';more.append(el('summary','','Machine details'));
 const outside=d.outside?d.outside.count+' at '+tm(d.outside.at)+(now-d.outside.at>60?' (older reading)':''):'unknown';
 for(const text of ['Render allowance: '+(d.assigned??'?')+' assigned / '+(d.budget??'?')+' cores ('+(d.presence||'unknown')+'). This is a budget, not measured CPU use.','Work outside the render queue: '+outside+'.','Render priority setting: '+(d.priorityEnabled===true?'enabled':d.priorityEnabled===false?'off':'unknown')+'.','Last attempt: '+tm(v.attempt)+'.'])more.append(el('p','',text));
 for(const a of jobs.filter(j=>j.tickets))more.append(el('p','',a.title+': '+a.tickets+' render step(s) waiting.'));
 for(const a of jobs.filter(j=>!j.occupies&&j.held))more.append(el('p','',a.title+': '+a.held+' render step(s) observed.'));
 more.append(el('p','','Review slot sharing '+(d.sharing?'enabled':'off')+' · Pinned version '+(d.release||'unverified')+' · '+(d.oldWorkers??'?')+' older workers'));
 if(d.fairness!==undefined)more.append(el('p','','Fair ordering '+(d.fairness?'on':'off')+' · Render step borrowing '+(d.stepLoans?'on':'off')));
 for(const a of jobs)more.append(el('p','',a.title+' · '+a.id+(a.phase?' · '+describe(a,now):'')));
 box.append(more);
 const stalled=jobs.filter(j=>!j.occupies&&!j.auxiliary&&j.states.includes('stalled'));if(stalled.length){const det=el('details');det.dataset.key=h+'stalled';det.append(el('summary','','Possible stalls ('+stalled.length+')'));for(const a of stalled)det.append(job(a,'Marked stalled in the edit register'));box.append(det)}
 return box
}
function paint(s){ETA=s.eta||{jobs:{}};const open=new Set([...document.querySelectorAll('details[open]')].map(x=>x.dataset.key));const [tone,title,why]=s.advice;$('rec').className='recommend '+tone;$('advice').textContent=title;$('why').textContent=why;const rows=$('reviews');
 rows.replaceChildren();
 const partial=Object.values(s.hosts).some(v=>!v.data || v.error || (v.age??999)>120 ||
   v.data.issues.some(issue=>/register|catalog|production queue/i.test(issue)));
 for(const r of s.reviews){
   const item=job(r,r.question),link=el('a','','Open review');
   link.href=r.link;item.append(link);rows.append(item);
 }
 if(!s.reviews.length)rows.append(el('p','',partial?'No confirmed decisions in the available readings.':'No edit decisions waiting for you.'));
 if(partial)rows.append(el('p','warn','Review information is incomplete or out of date.'));
 const checks=$('checks');checks.replaceChildren();
 $('checks_section').hidden=!s.unconfirmed.length;
 for(const name of s.unconfirmed)checks.append(el('p','',name));
 for(const [key,label] of [['setup','Choose cover'],['held','Open audio context']]){
   const entries=s[key]||[], list=$(key);$(key+'_section').hidden=!entries.length;list.replaceChildren();
   for(const r of entries){const item=job(r,r.question);if(r.link){const link=el('a','',label);link.href=r.link;item.append(link)}list.append(item)}
 }
 const route=s.hosts.m6.data?.route;const boxes=['m6','m2'].map(h=>card(h,s.hosts[h],route,s.now,s.titles));$('hosts').replaceChildren(...boxes);for(const det of document.querySelectorAll('details'))det.open=open.has(det.dataset.key);$('when').textContent=(Object.values(s.hosts).some(v=>v.busy)?'Checking now…':'Updated '+tm(Math.max(...Object.values(s.hosts).map(x=>x.readAt||0))))+(ETA.checked?' · ETAs checked '+ETA.checked+' (every 10 min)':'');$('line').textContent=route?(s.shared.length?s.shared.join(' • '):'No additional edits waiting for assignment.'):'Shared list unavailable.';if(s.hosts.m6.error||(s.hosts.m6.age??0)>120)$('line').textContent+=' Last known reading.';}
let timer,seq=0,controller;
function stop(){seq++;clearTimeout(timer);controller?.abort()}
async function update(manual=false){
 stop();if(document.hidden)return;const id=seq,signal=(controller=new AbortController()).signal;
 try{let path=manual?'/manual':'/refresh',deadline=Date.now()+10000;
 for(;;){let response=await fetch(path,{method:path==='/state'?'GET':'POST',headers:{'X-Edit-View':'visible'},signal});if(!response.ok)throw Error();let s=await response.json();if(id!==seq||document.hidden)return;paint(s);if(!Object.values(s.hosts).some(v=>v.busy)||Date.now()>deadline)break;await new Promise(ok=>setTimeout(ok,300));if(id!==seq||document.hidden)return;path='/state'}
 }catch(e){if(id!==seq||document.hidden)return;$('advice').textContent='Check status before starting';$('why').textContent='The dashboard could not refresh. The readings below may be old.';$('rec').className='recommend check'}
 if(id===seq&&!document.hidden)timer=setTimeout(()=>update(),60000);
}
$('refresh').addEventListener('click',()=>update(true));document.addEventListener('visibilitychange',()=>document.hidden?stop():update());window.addEventListener('pagehide',stop);window.addEventListener('pageshow',()=>update());
