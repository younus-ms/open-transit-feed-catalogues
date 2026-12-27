const puppeteer=require('.');
const fs=require('fs');
(async()=>{
 const b=await puppeteer.launch({executablePath:'/usr/bin/google-chrome',headless:'new',args:['--no-sandbox','--disable-dev-shm-usage']});
 const p=await b.newPage();
 await p.setViewport({width:1280,height:900});
 const errs=[]; let clicks=0;
 p.on('pageerror',e=>errs.push('pageerror: '+e.message));
 p.on('console',m=>{if(m.type()==='error') errs.push('console: '+m.text())});
 await p.goto('file://.',{waitUntil:'load'});
 await p.waitForFunction('window.__READY__===true',{timeout:20000});
 const report={languages:{},errors:errs};
 for(const lang of ['ar','en']){
  await p.evaluate(l=>{ if(document.documentElement.lang!==l){document.getElementById('btn-lang').click();} },lang);
  await new Promise(r=>setTimeout(r,120));
  const L={lang:await p.evaluate(()=>document.documentElement.lang),dir:await p.evaluate(()=>document.documentElement.dir),screens:{},analysesSeen:0,controlsUsed:0,missing:[]};
  const navs=await p.$$('nav button');
  for(const nav of navs){
   await nav.click(); clicks++; await new Promise(r=>setTimeout(r,80));
   const id=await p.evaluate(()=>{const s=[...document.querySelectorAll('section.screen')].find(x=>x.classList.contains('on'));return s?s.id:null});
   const len=await p.evaluate(()=>{const s=[...document.querySelectorAll('section.screen')].find(x=>x.classList.contains('on'));return s?s.innerHTML.length:0});
   L.screens[id]=len;
   if(!len||len<400) errs.push('empty screen '+id+' in '+lang);
  }
  // comparison controls
  await p.click('[data-testid=nav-comparison]'); clicks++;
  for(const v of ['all','arab','africa','top']){ await p.select('[data-testid=sel-scope]',v); clicks++; }
  for(const v of ['tl','tdc','ratio']){ await p.select('[data-testid=sel-sort]',v); clicks++; }
  await p.click('#btn-egypt'); clicks++;
  const egyptRow=await p.evaluate(()=>!!document.querySelector('[data-iso=EGY]'));
  if(!egyptRow) errs.push('egypt row missing after jump '+lang);
  // simulations: move every slider
  await p.click('[data-testid=nav-sim]'); clicks++;
  const ranges=await p.$$('input[type=range]');
  for(const r of ranges){
   const min=await r.evaluate(el=>el.min), max=await r.evaluate(el=>el.max);
   for(const val of [min,max,String((Number(min)+Number(max))/2)]){
    await r.evaluate((el,v)=>{el.value=v; el.dispatchEvent(new Event('input',{bubbles:true}))},val); clicks++;
   }
   const ok=await r.evaluate(el=>{const id=el.dataset.sim; const f=document.querySelector('[data-formula="'+id+'"]'); const o=document.querySelector('[data-outs="'+id+'"]'); return !!f&&f.textContent.length>10&&!!o&&o.textContent.length>5});
   if(!ok) errs.push('sim output empty '+lang);
  }
  // analyses: every filter option, search, sort, then open every analysis
  await p.click('[data-testid=nav-analyses]'); clicks++;
  for(const v of ['all','1','2','3','4','5','6','7','8','9','10']){ await p.select('[data-testid=an-sec]',v); clicks++; }
  await p.select('[data-testid=an-sec]','all');
  for(const v of ['all','tl','omd','tdc','wb','all2']){ await p.select('[data-testid=an-cat]',v); clicks++; }
  await p.select('[data-testid=an-cat]','all');
  for(const v of ['id','val']){ await p.select('[data-testid=an-sort]',v); clicks++; }
  await p.select('[data-testid=an-sort]','id');
  for(const q of ['Egypt','ترخيص','GTFS','Cairo','zzzznomatch']){
    await p.click('[data-testid=an-q]',{clickCount:3}); await p.type('[data-testid=an-q]',q); clicks++;
    await p.evaluate(()=>{const el=document.querySelector('[data-testid=an-q]'); el.value=''; el.dispatchEvent(new Event('input',{bubbles:true}));}); clicks++;
  }
  const ids=await p.evaluate(()=>[...document.querySelectorAll('.an')].map(a=>a.dataset.an));
  L.analysesSeen=ids.length;
  for(const id of ids){
   const ok=await p.evaluate(i=>{const el=document.querySelector('[data-an="'+i+'"]'); if(!el) return false;
     const dds=el.querySelectorAll('dd'); return dds.length>=3 && dds[0].textContent.length>5 && dds[1].textContent.length>5 && dds[2].textContent.length>5;},id);
   if(!ok) errs.push('analysis incomplete '+id+' '+lang);
   await p.evaluate(i=>{const el=document.querySelector('[data-an="'+i+'"]'); if(el) el.scrollIntoView({block:'center'})},id); clicks++;
  }
  // open every collapsed explanation on the current screen
  const dets=await p.$$('details.explain');
  for(const d of dets.slice(0,12)){ await d.evaluate(el=>el.open=true); clicks++; }
  // sources screen
  await p.click('[data-testid=nav-src]'); clicks++;
  const srcOk=await p.evaluate(()=>document.querySelectorAll('[data-testid=tbl-sources] tbody tr').length);
  if(srcOk<5) errs.push('sources table rows '+srcOk+' '+lang);
  L.controlsUsed=clicks;
  report.languages[lang]=L;
 }
 report.clicks=clicks;
 report.errors=errs;
 report.passed=errs.length===0;
 fs.writeFileSync('.',JSON.stringify(report,null,1));
 console.log(JSON.stringify({clicks,errors:errs.length,sample:errs.slice(0,5),langs:Object.keys(report.languages).map(k=>k+':'+report.languages[k].analysesSeen+' analyses, screens '+Object.keys(report.languages[k].screens).length)},null,1));
 await b.close();
})();
