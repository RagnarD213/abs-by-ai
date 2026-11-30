const assert = require('node:assert/strict');
const install = require('./b04-player-recovery.js');
const realNow = Date.now;
let now = 100000;
Date.now = () => now;
function video(time, volume, paused = true) {
  const events = new Map();
  return {paused, volume, muted:false, currentTime:time, playbackRate:1.25, duration:15,
    autoplay:true, loads:0, plays:0,
    getAttribute:()=>'demo.mp4', removeAttribute(){},
    addEventListener(n,f){events.set(n,f);}, removeEventListener(n,f){if(events.get(n)===f)events.delete(n);},
    load(){this.loads++;this.currentTime=0;}, play(){this.plays++;},
    metadata(){if(events.has('loadedmetadata'))events.get('loadedmetadata')();}};
}
try {
  const vids=[video(2.3,0),video(5,.65),video(4,.8,false)];
  const we={},de={};let timer,mode='owner';
  const element=()=>({style:{},textContent:'',setAttribute(){},append(){},addEventListener(){}});
  const win={AbsReviewAudio:{state:()=>({mode})},addEventListener(n,f){we[n]=f;},setInterval(f){timer=f;}};
  const doc={readyState:'complete',hidden:false,body:{insertAdjacentElement(){}},
    createElement:element,querySelectorAll:()=>vids,addEventListener(n,f){de[n]=f;}};
  const api=install(win,doc);
  assert.deepEqual(vids.map(v=>v.loads),[1,1,0]);
  vids.forEach(v=>v.metadata());
  assert.equal(vids[0].currentTime,2.3);assert.equal(vids[1].currentTime,5);
  assert.deepEqual(vids.map(v=>v.volume),[0,.65,.8]);
  assert.deepEqual(vids.map(v=>v.plays),[0,0,0]);
  now+=61000;we.focus();assert.equal(vids[0].loads,2);assert.equal(vids[2].loads,0);
  de.click({target:{closest:()=>({textContent:'Finish checks for owner'})}});
  vids[0].metadata();assert.equal(vids[0].currentTime,0,'handoff cancels late seek restoration');
  mode='automation';now+=61000;we.focus();assert.equal(vids[0].loads,2);
  api.refreshPaused(true);assert.equal(vids[0].loads,3,'explicit muted check refresh works');
  vids.forEach(v=>v.metadata());mode='owner';now+=61000;timer();assert.equal(vids[0].loads,4);
  assert.deepEqual(vids.map(v=>v.plays),[0,0,0]);
  assert.deepEqual(vids.map(v=>v.volume),[0,.65,.8]);
  console.log('PASS: startup/idle/wake refresh, position, active playback, zero volume and handoff cancellation');
} finally { Date.now=realNow; }
