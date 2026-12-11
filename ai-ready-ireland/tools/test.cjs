// Form + console check across every page at phone and desktop widths.
const { chromium } = require('playwright'); const fs=require('fs'), path=require('path');
const pages=[]; (function walk(d,rel){for(const f of fs.readdirSync(d,{withFileTypes:true})){ if(f.isDirectory()) walk(path.join(d,f.name),rel+f.name+'/'); else if(f.name==='index.html') pages.push('/'+rel);}})(path.resolve(__dirname,'../dist'),'');
(async()=>{
  const b=await chromium.launch(); const errs=[]; let overflow=[];
  for(const [w,h] of [[390,844],[1440,900]]){
    const pg=await b.newPage({viewport:{width:w,height:h}});
    pg.on('console',m=>{if(['error','warning'].includes(m.type()))errs.push(`${w} ${m.type()} ${m.text()}`)}); pg.on('pageerror',e=>errs.push(w+' pageerror '+e.message));
    pg.on('requestfailed',r=>errs.push(w+' reqfail '+r.url()));
    for(const p of pages){ await pg.goto('http://localhost:8080'+p); await pg.waitForTimeout(150);
      const ov=await pg.evaluate(()=>document.documentElement.scrollWidth>innerWidth+1); if(ov) overflow.push(w+' '+p); }
    await pg.close();
  }
  // form walkthrough on a service page (phone)
  const pg=await b.newPage({viewport:{width:390,height:844}});
  await pg.goto('http://localhost:8080/digital-receptionist/');
  await pg.click('[data-next]'); // preset ticked: should advance
  await pg.fill('[name=business]','Test Plumbing'); await pg.fill('[name=town]','Mullingar');
  await pg.click('[data-next]'); const blocked=await pg.isVisible('.step[data-step="2"].on .err');
  await pg.fill('[name=what]','plumber'); await pg.click('[data-next]');
  await pg.click('[data-next]'); const blocked3=await pg.isVisible('.step[data-step="3"].on .err');
  await pg.fill('[name=name]','Pat'); await pg.fill('[name=phone]','0851234567'); await pg.fill('[name=email]','bad'); await pg.click('[data-next]');
  const badEmail=await pg.isVisible('.step[data-step="3"].on .err');
  await pg.fill('[name=email]','pat@example.ie'); await pg.click('[data-next]');
  const msg=await pg.textContent('.done');
  console.log(JSON.stringify({pages:pages.length,step2Blocks:blocked,step3Blocks:blocked3,badEmailBlocks:badEmail,done:msg.slice(0,40)}));
  // menu + dropdown
  await pg.goto('http://localhost:8080/'); await pg.click('.menu-btn'); console.log('mobile menu open', await pg.isVisible('#site-nav a[href="digital-receptionist/"]'));
  console.log('horizontal overflow:', overflow.join(', ')||'none'); console.log('console/network issues:', errs.join('\n')||'none');
  await b.close();
})();
