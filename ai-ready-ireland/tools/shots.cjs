const { chromium } = require('playwright');
const out = process.argv[2] || '/tmp/shots'; require('fs').mkdirSync(out,{recursive:true});
(async()=>{
  const b = await chromium.launch(); const errs=[];
  for (const [name,w,h] of [['m',390,844],['d',1440,900]]) {
    const pg = await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:1});
    pg.on('console',m=>{if(m.type()==='error')errs.push(name+': '+m.text())}); pg.on('pageerror',e=>errs.push(name+' pageerror '+e.message));
    await pg.goto('http://localhost:8080/'); await pg.waitForTimeout(800);
    await pg.screenshot({path:`${out}/home-${name}-hero.png`});
    const top = await pg.evaluate(()=>document.querySelector('.story').offsetTop);
    const th = await pg.evaluate(()=>document.querySelector('.story').offsetHeight - innerHeight);
    for (const [i,p] of [[0,0.02],[2,0.4],[4,0.9]]) { await pg.evaluate(y=>scrollTo(0,y), top+th*p); await pg.waitForTimeout(1500); await pg.screenshot({path:`${out}/home-${name}-story${i}.png`}); }
    await pg.close();
  }
  console.log(errs.join('\n')||'no console errors'); await b.close();
})();
