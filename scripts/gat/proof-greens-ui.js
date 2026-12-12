// Hosted browser proof only. Intercept every checkout, payment and analytics request.
'use strict';
const {chromium}=require('playwright');
const fs=require('node:fs'), assert=require('node:assert/strict');
const {catalog,upgradeScript}=require('./build-upgrades');
const {GREENS,APP}=require('../../gat-greens');
const css=fs.readFileSync('.claude/skills/design-sales-page/reference/gat-letter/live/gat-upgrades.css','utf8');
const html=`<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>body{margin:0} ${css}</style><div id="ty-done" hidden></div>
<section hidden data-gat-upgrades data-preview="false" class="gu"><script type="application/json" data-catalog>${JSON.stringify(catalog)}</script></section>
<script src="/gat-upgrades.js" defer></script>`;
(async()=>{
  const browser=await chromium.launch({channel:'chrome',args:['--mute-audio']});
  try{
    fs.mkdirSync('preview',{recursive:true});
    fs.writeFileSync('preview/index.html',html.replace('data-preview="false"','data-preview="true" data-preview-step="4"')
      .replace('<script src="/gat-upgrades.js" defer></script>','<script src="gat-upgrades.js" defer></script>'));
    fs.writeFileSync('preview/gat-upgrades.js',upgradeScript());
    const sample=await browser.newPage({viewport:{width:390,height:844}});
    await sample.goto(require('node:url').pathToFileURL(require('node:path').resolve('preview/index.html')).href,{waitUntil:'domcontentloaded'});
    await sample.getByText('Pay $39.00 and add 1 tub').click({timeout:5000});
    await sample.getByText(/1 extra tub/).waitFor({timeout:5000});
    await sample.close();
    for(const width of [390,1440]){
      const page=await browser.newPage({viewport:{width,height:width===390?844:900}});
      page.setDefaultTimeout(6000);
      const errors=[];
      page.on('pageerror',e=>errors.push(e.message));
      let state={mode:'live',step:4,monthly:false,history:[],offer:{productId:GREENS,amount:3900}};
      const quote={base:3900,tax:312,total:4212};
      await page.addInitScript(()=>{
        sessionStorage.setItem('gat-upgrades-abc','fixture');
        window.events=[];window.posthog={capture:(...args)=>window.events.push(args)};
        let fail=true;
        window.Stripe=()=>({confirmCardPayment:async()=>{
          if(fail){fail=false;return {error:{message:'Card declined'}};}
          window.paid=true;return {};
        }});
      });
      await page.route('**/*',async r=>{
        const req=r.request(), url=new URL(req.url());
        if(req.url()===catalog[GREENS].image)return r.continue();
        if(url.hostname==='proof.invalid')return r.fulfill(url.pathname.endsWith('.js')?
          {body:upgradeScript(),contentType:'application/javascript'}:{body:html,contentType:'text/html'});
        if(url.pathname==='/api/gat/config')return r.fulfill({json:{publishableKey:'fixture'}});
        if(url.pathname.endsWith('/offers')){
          const b=req.postDataJSON();
          if(b.action==='status' && await page.evaluate(()=>!!window.paid))
            state={step:5,mode:'live',history:[{step:4,product_id:GREENS,quantity:1,state:'done',charged_cents:4212,sales_tax_cents:312}]};
          if(b.action==='decline')state={step:5,mode:'live',history:[]};
          if(b.action==='accept-greens'){
            assert.equal(b.total,4212);assert.equal(b.amount,3900);assert.equal(b.productId,GREENS);
            return r.fulfill({json:{...state,quote,method:'pm',clientSecret:'fixture'}});
          }
          return r.fulfill({json:{...state,quote}});
        }
        return r.abort();
      });
      async function open(){
        await page.goto('https://proof.invalid/?o=abc');
        await page.evaluate(()=>document.dispatchEvent(new Event('gat:order-confirmed')));
        await page.waitForSelector('.gu:visible');
      }
      await open();
      const buy=page.locator('.gu-buy');
      await page.waitForFunction(()=>document.querySelector('.gu-buy')?.textContent.includes('42.12'));
      await page.waitForFunction(()=>document.querySelector('img')?.complete);
      await page.screenshot({path:'preview/'+width+'.png',fullPage:true});
      assert.ok(await page.locator('img').evaluate(n=>n.naturalWidth>0));
      assert.equal(await page.locator('video,iframe,input').count(),0);
      assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth && document.querySelector('.gu-skip').getBoundingClientRect().bottom<innerHeight));
      await buy.click();await page.getByText('Card declined').waitFor();
      await buy.click();await page.getByText(/1 extra tub/).waitFor();
      assert.equal(await page.locator('.gu a').count(),0);
      assert.equal(await page.locator('.gu p').count(),1);
      assert.equal(await page.evaluate(()=>events.length),1);
      assert.equal(await page.evaluate(()=>events[0][1].value),42.12);
      await open();assert.equal(await page.evaluate(()=>events.length),0);
      state={step:5,mode:'live',history:[{step:4,state:'done',quantity:1,product_id:APP}]};
      await open();await page.getByText('Access Abs By AI').waitFor();
      assert.match(await page.locator('.gu').innerText(),/67.00/);
      state={mode:'live',step:4,history:[],offer:{productId:GREENS,amount:3900}};
      await open();await page.locator('.gu-skip').click();await page.getByText('No upgrades added.').waitFor();
      assert.deepEqual(errors,[]);await page.close();
      console.log('PASS',width,'phone/desktop controls, image, receipt, failed card, retry, analytics once, reload, legacy and decline');
    }
  }finally{await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
