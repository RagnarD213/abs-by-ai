'use strict';
const fs=require('fs'),path=require('path');
const {offers}=require('../../gat-offers');
const folder=path.resolve(__dirname,'../../.claude/skills/design-sales-page/reference/gat-letter/live');
const videos=JSON.parse(fs.readFileSync(path.join(folder,'upgrade-videos.json')));
const captions=['Yes! Upgrade My Order','Yes! Add Eternal Burn','Yes! Add To Cart','Accept Offer'];
const {APP,GREENS,offer:greens}=require('../../gat-greens');
const catalog={};
for(const [key,offer] of Object.entries(offers)){
  const labels={};
  for(const n of Object.keys(offer.packages)){
    labels[n]=key==='1'?n+' additional bottles':key==='2'?n+' AM + '+n+' PM bottles':key==='3'?n+(n==='1'?' tub':' tubs'):'Lifetime access';
  }
  catalog[key]={title:offer.title,packages:offer.packages,labels,video:key==='4'?videos[4][APP].video:videos[key],cta:captions[key-1]};
}
catalog[4].productId=APP;
// This staged fourth-step offer is priced separately from the downsell.
catalog[GREENS]={
  detail:"One-time $39 USD charge with no added shipping. Your original order and any monthly shipments stay unchanged.",
  accept:"Pay {total} and add 1 tub",
  decline:"No thanks, keep my order as is",
  receipt:"All American Greens (1 extra tub)",
  title:greens.title,packages:greens.packages,
  productId:GREENS,labels:{1:'1 tub'},image:videos[4][GREENS].image};
function markup(preview){
  return `${preview ? '' : '<script defer src="https://js.stripe.com/v3/"></script>'}
{{ 'gat-upgrades.css' | asset_url | stylesheet_tag }}
<section hidden class="gu" data-gat-upgrades data-preview="${preview}" aria-label="Additional offers">
<script type="application/json" data-catalog>${JSON.stringify(catalog)}</script></section>
<script src="{{ 'gat-upgrades.js' | asset_url }}" defer></script>`;
}
function upgradeScript() {
  const shared=fs.readFileSync(path.join(__dirname,'../checkout/extra-unit-ui.js'),'utf8')
    .replace('/*EXTRA_COPY*/{}',JSON.stringify(require('../checkout/extra-unit.json').gat));
  return fs.readFileSync(path.join(folder,'gat-upgrades.js'),'utf8').replace('/*EXTRA_UI*/',()=>shared);
}
module.exports={markup,catalog,upgradeScript};
if(require.main===module){
  const dir=process.argv[2];if(!dir)throw new Error('Pass the generated theme folder.');
  const tpl=path.join(dir,'templates/page.gat-thanks.liquid');
  let source=fs.readFileSync(tpl,'utf8');
  const start='<!-- gat-offers:start -->', end='<!-- gat-offers:end -->';
  if(source.includes(start))source=source.slice(0,source.indexOf(start))+source.slice(source.indexOf(end)+end.length);
  if(source.includes('data-gat-upgrades'))throw new Error('Rebuild the original thank-you template before adding offers.');
  source=source.replace('</main>',start+markup(false)+end+'</main>');
  fs.writeFileSync(tpl,source);
  fs.writeFileSync(path.join(dir,'templates/page.gat-offer-preview.liquid'),
    "{% layout 'gat' %}\n{% if theme.role != 'main' %}"+markup(true)+"{% endif %}\n");
  fs.writeFileSync(path.join(dir,'assets/gat-upgrades.js'),upgradeScript());
  fs.copyFileSync(path.join(folder,'gat-upgrades.css'),path.join(dir,'assets/gat-upgrades.css'));
}
