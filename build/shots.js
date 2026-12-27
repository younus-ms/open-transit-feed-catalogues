const puppeteer=require('.');
const fs=require('fs');
(async()=>{
 const dir='.'; fs.mkdirSync(dir,{recursive:true});
 const b=await puppeteer.launch({executablePath:'/usr/bin/google-chrome',headless:'new',args:['--no-sandbox','--disable-dev-shm-usage']});
 const p=await b.newPage();
 await p.setViewport({width:1280,height:900,deviceScaleFactor:1});
 const errs=[]; p.on('pageerror',e=>errs.push(e.message));
 await p.goto('file://.',{waitUntil:'load'});
 await p.waitForFunction('window.__READY__===true',{timeout:20000});
 const screens=['overview','series','comparison','sim','analyses','src'];
 const made=[];
 for(const lang of ['ar','en']){
  await p.evaluate(l=>{ if(document.documentElement.lang!==l){document.getElementById('btn-lang').click();} },lang);
  await new Promise(r=>setTimeout(r,150));
  for(const s of screens){
   await p.click('[data-testid=nav-'+s+']');
   await new Promise(r=>setTimeout(r,180));
   const f=dir+'/'+s+'-'+lang+'.png';
   await p.screenshot({path:f});
   made.push(f);
  }
  // one full-page overview shot per language
  await p.click('[data-testid=nav-overview]'); await new Promise(r=>setTimeout(r,200));
  const f2=dir+'/overview-full-'+lang+'.png';
  await p.screenshot({path:f2,fullPage:true}); made.push(f2);
 }
 console.log(JSON.stringify({made:made.length,files:made.map(x=>x.split('/').pop()),errors:errs},null,1));
 await b.close();
})();
