import time, urllib.request, os, sys
OUT='.'
UA={'User-Agent':'Mozilla/5.0 (research archive read)'}
def get(url, tries=2):
    for i in range(tries):
        try:
            req=urllib.request.Request(url,headers=UA)
            with urllib.request.urlopen(req,timeout=45) as r: return r.read().decode('utf-8','replace')
        except Exception as e:
            print('ERR',url,str(e)[:60],flush=True); time.sleep(8)
    return None
base='http://web.archive.org/web/20251205174000/https://transitfeeds.com/feeds?p='
for p in range(36,56):
    path=f'{OUT}/feeds_p{p}.html'
    if os.path.exists(path) and os.path.getsize(path)>20000: continue
    h=get(base+str(p))
    if not h: print('FAIL',p,flush=True); continue
    if 'transitfeeds.com/p/' not in h: print('EMPTY',p,flush=True); time.sleep(4); continue
    open(path,'w').write(h); print('ok',p,len(h),flush=True); time.sleep(4)
