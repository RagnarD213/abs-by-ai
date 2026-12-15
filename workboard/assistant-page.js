'use strict';
(()=>{
 let data=null,saving=false,drag=null,lastLoaded=0;
 const labels={key:'Key',high:'High',med:'Medium',low:'Low',unassigned:'Unassigned'};
 const node=(tag,cls,text)=>{const n=document.createElement(tag);n.className=cls||'';if(text!==undefined)n.textContent=text;return n;};
 const btn=(text,fn)=>{const b=node('button','btn',text);b.type='button';b.disabled=saving;b.onclick=fn;return b;};
 const today=()=>{const d=new Date();return `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`;};
 const done=t=>t.recurring?(data.log['assistant::'+t.text]||[]).includes(today()):(data.checked||[]).includes('assistant::'+t.text);
 const duration=s=>`${Math.floor(s/3600)}h ${Math.floor(s%3600/60)}m`;
 const payment=new Intl.NumberFormat('en-US',{style:'currency',currency:'USD'});
 async function request(path,body){const res=await fetch(path,{cache:'no-store',...(body?{method:'POST',headers:{'Content-Type':'application/json','X-Workboard-Action':'change'},body:JSON.stringify(body)}:{})});let d;try{d=await res.json();}catch{throw new Error('Assistant data unavailable. Retry.');}if(!res.ok)throw new Error(res.status===401?'Sign in again to load assistant tasks.':d.error||'Assistant save failed. Retry.');return d;}
 let loadId=0;
 async function load(){
  if(saving)return;
  const id=++loadId;
  try{
   const fresh=await request('/api/workboard/assistant');
   if(id!==loadId||saving)return;
   data=fresh;lastLoaded=Date.now();window.renderAssistant();
  }catch(e){
   if(id!==loadId)return;
   const n=document.getElementById('assistant-error');
   if(n)n.textContent=e.message;else notice(e.message);
  }
 }
 async function save(action,payload){if(saving||!data)return;saving=true;window.renderAssistant();try{data=await request('/api/workboard/assistant/change',{revision:data.revision,action,...payload});lastLoaded=Date.now();notice('');return true;}catch(e){notice(e.message);await request('/api/workboard/assistant').then(d=>data=d).catch(()=>{});return false;}finally{saving=false;window.renderAssistant();}}
 async function time(action){if(saving)return;if(action==='mark-paid'&&!confirm('Only confirm after you have paid the assistant. Mark all currently unpaid time as paid in the existing payment history?'))return;saving=true;try{await request('/api/workboard/assistant/time/'+action,{});notice('');}catch(e){notice(e.message);}finally{saving=false;await load();}}
 const rate=30;
 const money=seconds=>payment.format(seconds*rate/3600);
 const precise=seconds=>[Math.floor(seconds/3600),Math.floor(seconds%3600/60),seconds%60].map(v=>String(v).padStart(2,'0')).join(':');
 const metrics=seconds=>precise(seconds)+' · '+money(seconds);
 const periods={unpaid:'Unpaid',week:'7 days',month:'30 days',all:'All time'};
 let period='unpaid',cardTimes=new Map(),report=null;

 // Combine repeated visits by the same task key used by the checkboxes. The
 // running interval has an open end. Clip intervals crossing a range boundary.
 function breakdown(ts,now,range){
  const cutoff=range==='week'||range==='month'?now-(range==='week'?7:30)*86400000:0;
  const rows=new Map();
  let total=0;
  for(const span of ts.intervals||[]){
   if(range==='unpaid'&&span.paid)continue;
   const elapsed=span.seconds??Math.max(0,Math.round((now-span.start)/1000));
   const skipped=Math.max(0,Math.round((cutoff-span.start)/1000));
   const seconds=elapsed-skipped;
   if(seconds<0||(!seconds&&span.seconds!==null))continue;
   if(!rows.has(span.task))rows.set(span.task,{task:span.task,seconds:0,parts:[]});
   const row=rows.get(span.task);
   row.seconds+=seconds;total+=seconds;
   row.parts.push({start:span.start+skipped*1000,seconds,live:span.seconds===null,paid:span.paid});
  }
  return {total,rows};
 }

 function costPanel(){
  showPanel('Task costs',body=>{
   const root=node('div','task-costs'),filters=node('div','cost-filters');
   for(const [key,label] of Object.entries(periods)){
    const choice=btn(label,()=>{period=key;report.key=null;timer();});
    choice.dataset.period=key;filters.append(choice);
   }
   const total=node('div','cost-total'),list=node('div','cost-list'),note=node('p','muted');
   root.append(filters,total,list,note);body.append(root);
   report={root,filters,total,list,note,fields:[],key:null};
   timer();
  });
 }

 function refreshReport(now){
  if(!report?.root.isConnected||!document.getElementById('panel-dialog').open)return;
  const {filters,total,list,note}=report;
  const result=breakdown(data.timesheet,now,period);
  total.textContent=metrics(result.total)+' at $'+rate+'/hour';
  const sorted=[...result.rows.values()].sort((a,b)=>b.seconds-a.seconds);
  const key=JSON.stringify(sorted.map(r=>[r.task,r.parts.length,r.parts.at(-1).start,r.parts.at(-1).live]));
  if(key!==report.key){
   const open=new Set(report.fields.filter(f=>f.details.open).map(f=>f.task));
   report.fields=[];report.key=key;
   for(const choice of filters.children)choice.setAttribute('aria-pressed',String(choice.dataset.period===period));
   list.replaceChildren();
   if(!sorted.length)list.append(node('p','muted','No time recorded for this period.'));
   for(const row of sorted){
    const details=node('details',row.task===null?'cost-row gap-row':'cost-row'),summary=node('summary');
    details.open=open.has(row.task);
    const live=row.parts.at(-1).live;
    const title=node('span','cost-title',(live?'● ':'')+(row.task??'Untracked'));
    const value=node('strong','cost-value');
    summary.append(title,value);details.append(summary);list.append(details);
    const parts=row.parts.map(p=>{
     const line=node('div','cost-part');
     const stamp=new Date(p.start).toLocaleString(undefined,{month:'short',day:'numeric',year:'numeric',hour:'numeric',minute:'2-digit'});
     const amount=node('span');
     line.append(node('span','',stamp+' · '+(p.live?'Running':p.paid?'Paid':'Unpaid')),amount);
     details.insertBefore(line,summary.nextSibling);
     return amount;
    });
    report.fields.push({task:row.task,details,value,parts});
   }
   note.textContent='Tap a row for work periods. Untracked covers time on the clock without a task. Totals use exact seconds before rounding to cents. Earlier shifts without task records stay in Time history.';
  }
  report.fields.forEach(({task,value,parts})=>{
   const row=result.rows.get(task);
   value.textContent=metrics(row.seconds);
   parts.forEach((part,i)=>part.textContent=metrics(row.parts[i].seconds));
  });
 }

 function timer(){
  const n=document.getElementById('assistant-time');if(!n||!data)return;
  const ts=data.timesheet,now=Date.now(),active=ts.active?Math.max(0,Math.round((now-Date.parse(ts.active.startedAt))/1000)):0,total=ts.recordedSeconds+active;
  n.textContent=`Unpaid: ${duration(total)} · Completed: ${duration(ts.recordedSeconds)} · ${ts.active?'Clocked in: '+duration(active):'Not clocked in'}`;
  document.getElementById('assistant-payment').textContent=`Next payment: ${money(total)} at $${rate}/hour${ts.active?' (includes running time)':''}`;
  const {rows}=breakdown(ts,now,'unpaid'),last=ts.active?.segments?.at(-1);
  const current=document.getElementById('assistant-current');
  if(last)current.textContent='● '+(last.task??'Untracked')+' · '+metrics(Math.max(0,active-last.from));
  document.getElementById('assistant-gap').textContent='Untracked total · '+metrics(rows.get(null)?.seconds||0);
  for(const [task,field] of cardTimes){
   const row=rows.get(task);
   field.textContent=(last?.task===task?'● In focus · ':'')+(row?metrics(row.seconds):'No unpaid time');
  }
  refreshReport(now);
 }
 function taskPanel(t){showPanel('Assistant task',body=>{
  body.append(node('h3','',t.text));
  const all=breakdown(data.timesheet,Date.now(),'all').rows.get(t.text);
  body.append(node('p','cost-value','All time · '+metrics(all?.seconds||0)));
  const dl=node('label','','Description'),desc=node('textarea');desc.rows=5;desc.maxLength=5000;desc.value=t.why||'';desc.placeholder='Add details for this task (she sees this on her page)';desc.setAttribute('aria-label','Assistant task description');dl.append(desc);body.append(dl,btn('Save description',async()=>{if(await save('describe',{text:t.text,why:desc.value}))$('panel-dialog').close();}));
  if(t.recurring)body.append(node('p','muted','Recurring task. Existing schedule and completion history are retained.'));
  const label=node('label','','Priority'),select=node('select');select.setAttribute('aria-label','Assistant priority');Object.entries(labels).forEach(([v,l])=>select.append(new Option(l,v)));select.value=t.priority||'low';label.append(select);body.append(label,btn('Save priority',async()=>{if(await save('priority',{text:t.text,priority:select.value}))$('panel-dialog').close();}));
  const position=node('select');position.setAttribute('aria-label','Assistant position');data.tasks.forEach((x,i)=>position.append(new Option(String(i+1),String(i))));position.value=String(data.tasks.findIndex(x=>x.text===t.text));body.append(node('label','','Position'),position,btn('Move assistant task',async()=>{if(await save('move',{text:t.text,index:Number(position.value)}))$('panel-dialog').close();}));
 });}
 function quickAdd(column,value=''){
  if(column.querySelector('.quick-add'))return column.querySelector('.quick-add input').focus();
  const form=node('form','quick-add'),input=node('input');input.required=true;input.maxLength=500;input.value=value;input.placeholder='Card title';input.setAttribute('aria-label','Assistant task title');
  const pri=node('select','pri-select');pri.setAttribute('aria-label','Priority');Object.entries(labels).forEach(([v,l])=>pri.append(new Option(l,v)));pri.value='unassigned';
  const n=data.tasks.length,pos=node('select','pos-select');pos.setAttribute('aria-label','Position');for(let i=0;i<=n;i++)pos.append(new Option(i===0?'Top':i===n?'Bottom':'#'+(i+1),String(i)));pos.value=String(n);
  const opts=node('div','quick-opts');opts.append(pri,pos);
  const submit=node('button','btn primary','Add');submit.type='submit';form.append(input,opts,submit,btn('Cancel',()=>form.remove()));column.append(form);input.focus();input.onkeydown=e=>{if(e.key==='Escape')form.remove();};
  form.onsubmit=async e=>{e.preventDefault();const title=input.value;if(!await save('add',{text:title,priority:pri.value,index:Number(pos.value)}))quickAdd(document.getElementById('assistant-column'),title);};
 }
 window.renderAssistant=()=>{
  const board=document.getElementById('board');if(!board)return;document.getElementById('assistant-column')?.remove();
  const c=node('section','column assistant-column');c.id='assistant-column';c.append(node('div','phase','04 · HUMAN ASSISTANT'));
  const header=node('div','column-head');header.append(node('div','column-title','Assistant Taskboard'));const link=node('a','btn','Her page ↗');link.href='/assistant';link.target='_blank';link.rel='noopener';header.append(link);c.append(header,node('p','column-note','Card times and costs cover unpaid work.'));
  const error=node('p','muted');error.id='assistant-error';c.append(error);
  if(!data){error.textContent='Loading shared assistant tasks…';c.append(btn('Retry assistant',load));board.append(c);return;}
  cardTimes=new Map();
  const clock=node('div','assistant-clock'),text=node('p'),amount=node('p');
  const current=node('p'),gap=node('p');
  current.id='assistant-current';gap.id='assistant-gap';
  text.id='assistant-time';amount.id='assistant-payment';
  clock.append(current,amount,text,gap,btn('Task costs',costPanel),btn(data.timesheet.active?'Clock out':'Clock in',()=>time(data.timesheet.active?'stop':'start')));
  if(data.timesheet.unpaidSeconds>0||data.timesheet.active)clock.append(btn('Mark time as paid',()=>time('mark-paid')));
  clock.append(btn('Time history',()=>showPanel('Assistant time history',body=>{body.append(node('p','',`Last payment: ${data.timesheet.lastPaidAt?new Date(data.timesheet.lastPaidAt).toLocaleString():'None recorded'}`));data.timesheet.entries.forEach(e=>body.append(node('p','',`${new Date(e.start).toLocaleString()} · ${duration(e.seconds)} unpaid`)));[...data.timesheet.payments].reverse().forEach(p=>body.append(node('p','',`${new Date(p.paidAt).toLocaleString()} · ${duration(p.seconds)} paid · ${p.sessions} sessions`)));})),btn('Refresh assistant',load));c.append(clock);
  const stack=node('div','cards assistant-cards'),q=document.getElementById('search')?.value.trim().toLowerCase()||'';
  data.tasks.filter(t=>[t.text,t.why||'',labels[t.priority]||''].join(' ').toLowerCase().includes(q)).forEach(t=>{
   const row=node('article','card assistant-task'+(done(t)?' assistant-done':''));row.draggable=false;enableDrag(row,{stackSel:'.assistant-cards',itemSel:'[data-assistant-text]',disabled:()=>saving||!!q,onDrop:(st,i)=>save('move',{text:t.text,index:i})});row.dataset.assistantText=t.text;
   const cb=node('input');cb.type='checkbox';cb.checked=done(t);cb.disabled=saving;cb.setAttribute('aria-label','Complete assistant task: '+t.text);cb.onchange=async()=>{if(saving)return;saving=true;try{await request('/api/task-checks',{id:'assistant::'+t.text,checked:cb.checked,recurring:!!t.recurring,date:today(),confirmUncheck:true});}catch(e){notice(e.message);}finally{saving=false;await load();}};
   const live=data.timesheet.active?.segments?.at(-1)?.task===t.text;
   if(live)row.className+=' in-focus';
   const field=node('div','task-metrics');cardTimes.set(t.text,field);
   row.append(cb,node('span','tag assistant-priority-'+t.priority,labels[t.priority]||'Low'),node('h3','',t.text));if(t.why)row.append(node('p','',t.why));if(t.recurring)row.append(node('small','muted','Recurring'+(t.days?.length?' · '+t.days.map(i=>['Sun','Mon','Tue','Wed','Thu','Fri','Sat'][i]).join(', '):'')));row.append(field,btn('Details',e=>{e.stopPropagation();taskPanel(t);}));row.tabIndex=0;row.addEventListener('click',e=>{if(e.target.closest('input,button,a'))return;taskPanel(t);});row.addEventListener('keydown',e=>{if(e.target===row&&(e.key==='Enter'||e.key===' ')){e.preventDefault();taskPanel(t);}});stack.append(row);
   row.addEventListener('dragstart',e=>{e.stopPropagation();if(q||saving)return e.preventDefault();drag=t.text;e.dataTransfer.effectAllowed='move';e.dataTransfer.setData('text/plain',t.text);row.classList.add('dragging');});row.addEventListener('dragend',()=>{drag=null;row.classList.remove('dragging');});
  });
  stack.addEventListener('dragover',e=>{if(drag){e.preventDefault();e.stopPropagation();}});stack.addEventListener('drop',e=>{e.stopPropagation();e.preventDefault();if(!drag)return;const text=drag;drag=null;const nodes=[...stack.querySelectorAll('[data-assistant-text]')].filter(n=>n.dataset.assistantText!==text);let index=nodes.findIndex(n=>e.clientY<n.getBoundingClientRect().y+n.getBoundingClientRect().height/2);if(index<0)index=nodes.length;save('move',{text,index});});
  if(!stack.children.length)stack.append(node('p','empty',q?'No matching assistant tasks':'No assistant tasks'));c.append(stack);
  c.append(btn('＋ Add Card',()=>quickAdd(c)));board.append(c);timer();
 };
 const jump=document.getElementById('assistant-jump');if(jump)jump.onclick=()=>document.getElementById('assistant-column')?.scrollIntoView({behavior:'smooth',block:'nearest',inline:'start'});
 window.renderAssistant();load();setInterval(timer,1000);
 const canRefresh=()=>!saving&&!document.hidden&&!document.querySelector('#assistant-column .quick-add, #assistant-column .dragging')&&(!document.querySelector('dialog[open]')||report?.root.isConnected);
 setInterval(()=>{if(canRefresh()&&Date.now()-lastLoaded>=29000)load();},30000);
 window.addEventListener('focus',()=>canRefresh()&&load());
 if('EventSource' in window){
  document.getElementById('panel-refresh').addEventListener('click',()=>{if(report?.root.isConnected)load();});
  const stream=new EventSource('/api/tasks-events');
  stream.addEventListener('tasks',e=>{
   const {timesheet:update,task_checks:checks}=JSON.parse(e.data);
   if(!data||!canRefresh())return;
   const changed=update&&JSON.stringify([update.active,update.entries])!==JSON.stringify([data.timesheet.active,data.timesheet.entries]);
   if(changed||(!update&&checks))load();
  });
 }
})();
