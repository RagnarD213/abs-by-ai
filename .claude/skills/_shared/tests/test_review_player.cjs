/* Fake-media regression tests. No browser, sound device or real media is opened. */
const fs=require('fs'),vm=require('vm'),assert=require('node:assert/strict');
const code=fs.readFileSync(process.argv[2],'utf8');
function setup({automation=true,tag='VIDEO',deferInit=false}={}) {
 let now=100000,timers=new Map(),serial=0,tick,observe;
 class Element {
  constructor(){this.events={};this.children=[];this.style={};this.attrs={};this.isConnected=true;}
  addEventListener(n,fn){(this.events[n]||=[]).push(fn);}
  emit(n,e={}){for(const fn of this.events[n]||[])fn(e);}
  setAttribute(n,v){this.attrs[n]=v;}getAttribute(n){return this.attrs[n]||null;}removeAttribute(n){delete this.attrs[n];}
  append(...xs){this.children.push(...xs);}insertAdjacentElement(_,x){this.box=x;}
 }
 const actions=[];
 class Media extends Element {
  constructor(kind='VIDEO'){
   super();Object.assign(this,{tagName:kind,id:'sample',currentTime:5,playbackRate:.5,defaultMuted:false,_muted:false,volume:.6,paused:true,ended:false,seeking:false,readyState:4,duration:10,loads:0,playMutes:[],autoplay:true,pauseFails:false});
   this.setAttribute('src','media/sample.mp4');this.setAttribute('autoplay','');
  }
  get muted(){return this._muted;}set muted(value){if(value===false)assert.equal(this.paused,true,'NEVER unmute playing media');this._muted=value;actions.push(['mute',value,this.paused]);}
  load(){this.loads++;this.currentTime=0;this.readyState=0;this.paused=true;this.emit('loadstart');}
  play(){this.playMutes.push(this.muted);actions.push(['play',this.muted]);this.paused=false;this.emit('play');return Promise.resolve();}
  pause(){actions.push(['pause']);if(!this.pauseFails){this.paused=true;this.emit('pause');}}
 }
 const nativePlay=Media.prototype.play,v=new Media(tag),media=[v],document=new Element(),window=new Element();
 document.hidden=false;document.readyState='loading';document.documentElement=new Element();document.body=new Element();
 document.querySelectorAll=selector=>{assert.equal(selector,'video, audio');return media;};document.createElement=()=>new Element();
 window.location={href:'http://localhost:9999/?x=1'+(automation?'&review_mode=automation':'')};window.location.search=new URL(window.location.href).search;
 window.history={replaceState:(_,__,href)=>{window.location.href=href;window.location.search=new URL(href).search;}};
 const context={document,window,HTMLMediaElement:Media,URL,URLSearchParams,Promise,Date:{now:()=>now},setInterval:fn=>{tick=fn;},setTimeout:(fn,ms)=>{const id=++serial;timers.set(id,{fn,ms});return id;},clearTimeout:id=>timers.delete(id),MutationObserver:class{constructor(fn){observe=fn;}observe(){}},Map,Number,Math};
 vm.runInNewContext(code,context);if(!deferInit)document.emit('DOMContentLoaded');
 function flushZero(){for(const[id,t]of[...timers])if(t.ms===0){timers.delete(id);t.fn();}}
 function settle(){v.readyState=4;v.emit('loadedmetadata');flushZero();v.emit('loadeddata');v.emit('canplay');}
 return {v,media,document,window,actions,api:window.AbsReviewAudio,settle,flushZero,advance:n=>now+=n,tick:()=>tick(),expire:()=>{for(const[id,t]of[...timers]){timers.delete(id);t.fn();}},add:kind=>{const m=new Media(kind);media.push(m);return m;},scan:()=>observe(),nativePlay:()=>nativePlay.call(v),gesture:(trusted=true,target)=>document.emit('click',{isTrusted:trusted,target}),rerun:()=>vm.runInNewContext(code,context)};
}
let groups=0;
{
 const t=setup();assert.equal(t.api.state().mode,'automation');assert.equal(t.v.muted,true);t.v.play();assert.deepEqual(t.v.playMutes,[true]);
 t.v.box.children[0].emit('click');t.settle();assert.equal(t.v.currentTime,5);assert.equal(t.v.playbackRate,.5);assert.equal(t.v.volume,.6);assert.equal(t.v.muted,true);assert.deepEqual(t.v.playMutes,[true,true]);groups++;
}
{
 const t=setup({tag:'AUDIO'});assert.equal(t.v.box.children[0].textContent,'Reload audio');const other=t.add('AUDIO');other.play();assert.deepEqual(other.playMutes,[true]);t.scan();
 t.gesture();t.v.play();assert.equal(t.v.muted,true,'trusted task clicks remain silent in automation mode');t.flushZero();groups++;
}
{
 const t=setup();t.v.play();t.v.volume=.37;const n=t.v.playMutes.length;t.gesture();const result=t.api.handoff();assert.equal(result.ok,true);assert.equal(t.v.paused,true);assert.equal(t.v.muted,false);assert.equal(t.v.defaultMuted,false);assert.equal(t.v.autoplay,false);assert.equal(t.v.volume,.37);assert.equal(t.v.playMutes.length,n,'handoff never starts playback');assert.equal(t.window.location.search,'?x=1');
 t.v.play();assert.equal(t.v.muted,false,'late background callbacks preserve owner audio readiness');assert.equal(t.v.paused,true,'handoff click cannot autoplay');t.v.pause();t.api.handoff();t.gesture();t.v.play();assert.equal(t.v.playMutes.at(-1),false,'owner context Play includes audio');t.flushZero();t.v.pause();t.gesture();t.v.play();assert.equal(t.v.playMutes.at(-1),false);groups++;
}
{
 const t=setup({automation:false});assert.equal(t.api.state().mode,'owner');assert.equal(t.v.paused,true);assert.equal(t.v.muted,false);assert.deepEqual(t.v.playMutes,[]);
 t.nativePlay();assert.equal(t.v.muted,false,'native owner Play is not re-muted');t.v.pause();t.v.muted=true;t.gesture();t.v.play();assert.equal(t.v.muted,true,'owner chosen mute is preserved');groups++;
}
{
 const t=setup();t.v.play();t.v.box.children[0].emit('click');assert.equal(t.api.handoff().ok,true);const n=t.v.playMutes.length;t.settle();assert.equal(t.v.playMutes.length,n,'cancelled recovery cannot autoplay after handoff');assert.equal(t.v.paused,true);assert.equal(t.v.muted,false);groups++;
}
{
 const t=setup();t.v.play();t.v.pauseFails=true;const result=t.api.handoff();assert.equal(result.ok,false);assert.equal(t.api.state().mode,'automation');assert.equal(t.v.muted,true);assert.equal(t.api.state().players[0].ownerReady,false);t.v.pauseFails=false;assert.equal(t.api.handoff().ok,true);groups++;
}
{
 const t=setup();for(let i=0;i<3;i++){assert.equal(t.api.handoff().ok,true);assert.equal(t.v.muted,false);assert.equal(t.api.beginChecks().ok,true);assert.equal(t.v.muted,true);t.gesture();t.v.play();assert.equal(t.v.playMutes.at(-1),true);t.flushZero();}groups++;
}
{
 const t=setup();t.api.handoff();t.v.setAttribute('src','media/next.mp4');t.gesture();t.v.play();assert.equal(t.v.muted,false);t.v.emit('loadstart');assert.equal(t.v.muted,false,'owner source Play remains audible');assert.equal(t.v.paused,false);t.flushZero();
 t.v.box.children[0].emit('click');t.settle();assert.equal(t.v.paused,true,'owner recovery never autoplays');assert.equal(t.v.muted,false,'recovered owner player is sound-ready while paused');groups++;
}
{
 const t=setup();t.v.play();t.v.setAttribute('src','media/next.mp4');t.v.emit('loadstart');assert.equal(t.v.muted,true);t.advance(11000);t.tick();t.settle();assert.equal(t.v.muted,true);assert.equal(t.v.paused,false,'automation recovery resumes muted checks');groups++;
}
{
 const t=setup();t.v.emit('error');t.expire();t.v.emit('error');t.expire();t.v.emit('error');assert.equal(t.v.loads,2);assert.equal(t.v.muted,true);t.v.box.children[0].emit('click');t.settle();assert.equal(t.v.loads,3);groups++;
}
{
 const t=setup();t.v.volume=0;t.api.handoff();assert.equal(t.v.volume,0,'zero chosen volume is not raised');const a=t.add('AUDIO');t.scan();assert.equal(a.muted,false);assert.equal(a.paused,true);assert.equal(a.autoplay,false);a.play();assert.equal(a.paused,true,'background scripts cannot autoplay in owner mode');assert.equal(a.muted,false,'background scripts do not reset owner readiness');groups++;
}
{
 const t=setup({automation:false});t.gesture(false);t.v.play();assert.deepEqual(t.v.playMutes,[],'synthetic click cannot start background playback');assert.equal(t.v.paused,true);const play=t.v.play;t.rerun();assert.equal(t.v.play,play);assert.equal(t.document.body.box.children.length,3);groups++;
}
{
 const t=setup();const other=t.add('AUDIO');t.scan();other.play();other.pauseFails=true;
 assert.equal(t.api.handoff().ok,false);assert.equal(t.v.muted,true);assert.equal(other.muted,true,'one failing player keeps the whole handoff silent');groups++;
}
{
 const t=setup();t.v.emit('error');t.expire();assert.equal(t.api.handoff().ok,false,'timed-out recovery is not a completed handoff');assert.equal(t.v.muted,true);assert.equal(t.v.paused,true);
 t.v.box.children[0].emit('click');t.settle();assert.equal(t.api.handoff().ok,true,'successful reload clears the failure');groups++;
}
{
 const t=setup({automation:false});t.v.setAttribute('src','media/lazy.mp4');t.gesture(true,t.v);t.v.paused=false;t.v.emit('loadstart');t.v.emit('play');assert.equal(t.v.muted,false,'lazy native owner Play is not cancelled by loadstart');assert.equal(t.v.paused,false);groups++;
}
{
 const t=setup({automation:false});const bar=t.document.body.box;bar.children[0].emit('click');assert.equal(t.api.state().mode,'automation');t.v.play();bar.children[1].emit('click');assert.equal(t.v.paused,true);assert.equal(t.v.muted,false);assert.equal(t.v.playMutes.length,1,'workflow button handoff does not play');groups++;
}
{
 const t=setup({deferInit:true});t.api.beginChecks();assert.equal(t.api.handoff().ok,true);t.document.emit('DOMContentLoaded');assert.equal(t.api.state().mode,'owner','late DOM initialization must not re-mute a completed handoff');assert.equal(t.v.muted,false);assert.equal(t.v.paused,true);groups++;
}
{
 const t=setup();t.advance(61000);t.v.setAttribute('src','media/fresh-after-idle.mp4');
 t.v.play();t.settle();assert.equal(t.v.paused,false,'fresh source must not be cancelled by stale idle recovery before loadstart');
 assert.equal(t.v.loads,0,'fresh source does not need an extra idle reload');assert.equal(t.v.muted,true);groups++;
}
console.log(`PASS: ${groups} fake-media groups; silence during checks; pause-verified owner audio; no autoplay/unmute while playing; repeated/failing handoffs; late recovery cancellation; source/rate/volume/native controls.`);
