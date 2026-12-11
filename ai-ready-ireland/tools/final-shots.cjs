const { chromium } = require('playwright'); const out=require('path').resolve(__dirname,'../screenshots'); require('fs').mkdirSync(out,{recursive:true});
(async()=>{ const b=await chromium.launch();
 for(const [n,w,h] of [['390',390,844],['1440',1440,900]]){
  const pg=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:1});
  for(const [name,url] of [['website-design','/website-design/'],['tds','/tds-and-councillors/'],['town-mullingar','/towns/mullingar/']]){
    await pg.goto('http://localhost:8080'+url); await pg.waitForTimeout(400); await pg.screenshot({path:`${out}/after-${name}-${n}.png`,fullPage:true}); }
  await pg.goto('http://localhost:8080/'); await pg.waitForTimeout(800); await pg.screenshot({path:`${out}/after-home-${n}-hero.png`});
  const top=await pg.evaluate(()=>document.querySelector('.story').offsetTop), th=await pg.evaluate(()=>document.querySelector('.story').offsetHeight-innerHeight);
  for(const [i,p] of [[1,0.02],[2,0.25],[3,0.5],[4,0.7],[5,0.95]]){ await pg.evaluate(y=>scrollTo(0,y),top+th*p); await pg.waitForTimeout(1500); await pg.screenshot({path:`${out}/after-home-${n}-street${i}.png`}); }
  await pg.evaluate(()=>scrollTo(0,document.querySelector('.story').offsetTop+document.querySelector('.story').offsetHeight)); await pg.waitForTimeout(600);
  await pg.screenshot({path:`${out}/after-home-${n}-below-street.png`});
  await pg.close(); }
 await b.close(); })();
