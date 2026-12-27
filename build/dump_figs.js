const puppeteer=require('.');
(async()=>{
 const b=await puppeteer.launch({executablePath:'/usr/bin/google-chrome',headless:'new',args:['--no-sandbox','--disable-dev-shm-usage']});
 const p=await b.newPage();
 const errs=[];
 p.on('pageerror',e=>errs.push(String(e.message)));
 await p.goto('file://.',{waitUntil:'load'});
 await p.waitForFunction('window.__READY__===true',{timeout:20000});
 const figs=await p.evaluate(()=>{
   const out={};
   document.querySelectorAll('[data-fig]').forEach(el=>{
     let lab='';
     const an=el.closest('.an'); if(an){const h=an.querySelector('h4'); if(h) lab=h.textContent.trim();}
     if(!lab){const c=el.closest('.card'); if(c){const l=c.querySelector('.l'); if(l) lab=l.textContent.trim();}}
     if(!lab){const r=el.closest('tr'); if(r){const t=r.querySelector('td'); if(t) lab='row:'+t.textContent.trim();}}
     out[el.dataset.fig]={v:el.dataset.v!==undefined?Number(el.dataset.v):null,text:el.textContent.trim(),label:lab};});
   return out;
 });
 require('fs').writeFileSync('.',JSON.stringify({figs:figs,errors:errs},null,1));
 console.log('figs',Object.keys(figs).length,'errors',errs.length);
 await b.close();
})();
