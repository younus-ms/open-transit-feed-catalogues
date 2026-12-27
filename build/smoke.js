const puppeteer=require('.');
(async()=>{
 const b=await puppeteer.launch({executablePath:'/usr/bin/google-chrome',headless:'new',args:['--no-sandbox','--disable-dev-shm-usage']});
 const p=await b.newPage();
 const errs=[];
 p.on('pageerror',e=>errs.push('pageerror: '+e.message));
 p.on('console',m=>{if(m.type()==='error')errs.push('console: '+m.text())});
 await p.goto('file://.',{waitUntil:'load'});
 await p.waitForFunction('window.__READY__===true',{timeout:15000}).catch(e=>errs.push('not ready'));
 const r=await p.evaluate(()=>({
   lang:document.documentElement.lang, dir:document.documentElement.dir,
   analyses:document.querySelectorAll('.an').length,
   figs:document.querySelectorAll('[data-fig]').length,
   sims:document.querySelectorAll('[data-testid^=sim-]').length,
   screens:[...document.querySelectorAll('section.screen')].map(s=>s.id+':'+(s.innerHTML.length>500)),
   h1:document.getElementById('h-title').textContent
 }));
 console.log(JSON.stringify(r,null,1));
 console.log('ERRORS',errs.length,errs.slice(0,8));
 await p.screenshot({path:'.',fullPage:false});
 await b.close();
})();
