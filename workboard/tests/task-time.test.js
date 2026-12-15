'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const express = require('express');
const {fixture, env, token} = require('./api.test');
const {createRouter} = require('../router');
const {createAssistant} = require('../assistant');
const taskTime = require('../task-time');

// Exercise the actual routes and file serialization with disposable storage.
async function sandbox(Clock = Date) {
  const f = await fixture();
  const app = express();
  const files = {
    'todos.json': {assistant: [{text:'Review invoices', priority:'key', recurring:true},
      {text:'Organize customer files', priority:'high'}, {text:'Update weekly calendar', priority:'med'}]},
    'task-checks.json': {checked:[], log:{}, checkedAt:{}},
    'timesheet.json': {active:null, entries:[], payments:[]}
  };
  const assistant = createAssistant({read:async name=>({data:structuredClone(files[name])})});
  app.use((req,res,next)=>{req.headers.cookie='__Host-absbyai_brief='+token;next();});
  app.use(createRouter({...f,env,assistant,origin:'http://127.0.0.1:8842',
    timesheetAction:(action,req,res)=>ctx.withTaskDataLock(()=>ctx[{start:'startTimesheet',stop:'stopTimesheet','mark-paid':'markTimesheetPaid'}[action]](req,res))}));
  app.use(express.json());
  app.get('/assistant',(req,res)=>res.sendFile(require.resolve('../../assistant.html')));
  const source=fs.readFileSync(require.resolve('../../server'),'utf8');
  const part=(from,to)=>{
    const start=source.indexOf(from),end=source.indexOf(to,start);
    assert(start>=0&&end>start,from);
    return source.slice(start,end);
  };
  let version=1;
  const ctx=vm.createContext({app,console,Date:Clock,taskTime,Buffer,setInterval,clearInterval,
    GITHUB_TOKEN:'fixture',GITHUB_REPO:'fixture',CACHE_TTL_MS:5000,CACHE_TRUST_MS:20000,
    dashAuthed:()=>false,loadTodos:async()=>files['todos.json'],serverToday:()=>'2026-12-15',
    fetch:async(url,options)=>{
      const name=url.split('/').pop();
      assert(Object.hasOwn(files,name));
      if(options.method==='PUT'){
        const body=JSON.parse(options.body);
        files[name]=JSON.parse(Buffer.from(body.content,'base64').toString());
        return Response.json({content:{sha:String(++version)}});
      }
      return Response.json({sha:String(version),content:Buffer.from(JSON.stringify(files[name])).toString('base64')});
    }});
  vm.runInContext([
    part('const isAssistantId =','const dashLoginLimiter'),
    part('let checksCache =','const TODOS_FILE ='),
    part("app.get('/api/assistant-tasks'","app.post('/api/assistant-tasks'"),
    part('const TIMESHEET_FILE =',"app.post('/api/timesheet/mark-paid'"),
    part('const TASK_CHECKS_FILE =',"app.get('/api/task-checks'"),
    part("app.get('/api/tasks-events'","// ── Web Push")
  ].join('\n'),ctx);
  const server=app.listen(0,'127.0.0.1');
  await new Promise(resolve=>server.once('listening',resolve));
  return {files,app,ctx,base:'http://127.0.0.1:'+server.address().port,
    close:async()=>{server.closeAllConnections();server.close();await f.pool.end();}};
}

async function check(){
  let now=Date.parse('2026-12-15T10:00:00Z');
  const s=await sandbox(class extends Date{constructor(...args){super(...(args.length?args:[now]));}static now(){return now;}});
  const call=async (path,body,status=200)=>{
    const response=await fetch(s.base+'/api/'+path,body?{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)}:{});
    const data=await response.json();assert.equal(response.status,status,JSON.stringify(data));return data;
  };
  const tick=seconds=>{now+=seconds*1000;};
  const a='Review invoices',b='Organize customer files',date='2026-12-15';
  const focus=(task,status,expected)=>call('timesheet/focus',{task,date,expected},status);
  const complete=(task,recurring=false)=>call('task-checks',{id:'assistant::'+task,date,checked:true,recurring});
  try{
    await focus('Private task',409);
    await focus(undefined,400);
    assert.equal((await call('timesheet')).active,null);
    const started=(await focus(a)).active.startedAt;
    tick(120);await focus(a);
    tick(480);await focus(b);
    await focus(a,409,{startedAt:started,task:a,from:0});
    tick(300);await complete(a,true);
    assert.equal((await call('timesheet')).active.segments.at(-1).task,b);
    tick(300);await complete(b);
    const gap=await call('timesheet');
    assert.equal(gap.active.startedAt,started);
    assert.equal(gap.active.segments.at(-1).task,null);
    await focus(b,409);
    tick(300);await focus('Update weekly calendar');
    tick(300);
    let paid;
    await s.ctx.markTimesheetPaid({},{json:value=>{paid=value;}});
    assert.equal(paid.seconds,1800);assert.equal(paid.sessions,1);
    assert.equal(paid.active.segments[0].task,'Update weekly calendar');
    tick(120);await focus(null);tick(60);
    const stopped=await call('timesheet/stop',{});
    assert.equal(stopped.entry.seconds,180);
    const sheet=(await call('workboard/assistant')).timesheet;
    assert.deepEqual(sheet.intervals.map(i=>[i.task,i.seconds,i.paid]),[
      [a,600,true],[b,600,true],[null,300,true],['Update weekly calendar',300,true],
      ['Update weekly calendar',120,false],[null,60,false]]);
    assert.equal(sheet.recordedSeconds,180);
    assert.equal((await call('timesheet')).payments,undefined);
    const legacy={start:'2026-10-12T10:00:00Z',seconds:100};
    assert.deepEqual(taskTime.intervals({payments:[],entries:[legacy]}),[]);
    let active=taskTime.clockIn(now);
    for(let i=1;i<501;i++)active=taskTime.focus(active,i%2?a:b,now+i*321);
    const entry=taskTime.closeSession(active,now+161000);
    assert.equal(taskTime.intervals({payments:[],entries:[entry]}).reduce((sum,i)=>sum+i.seconds,0),161);
    console.log('PASS: phone focus, validation, refresh, stale tab, completion, untracked, payment continuity, history, rounding');
  }finally{await s.close();}
}
if(require.main===module)check().catch(e=>{console.error(e);process.exitCode=1;});
module.exports={sandbox};
