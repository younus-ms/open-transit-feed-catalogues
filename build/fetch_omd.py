import re, time, urllib.request, json, os, sys
from concurrent.futures import ThreadPoolExecutor
OUT='.'
os.makedirs(OUT,exist_ok=True)
UA={'User-Agent':'Mozilla/5.0 (research archive read)'}
def get(url, tries=3):
    for i in range(tries):
        try:
            req=urllib.request.Request(url,headers=UA)
            with urllib.request.urlopen(req,timeout=60) as r:
                return r.read().decode('utf-8','replace')
        except Exception as e:
            print('ERR',url,e,file=sys.stderr); time.sleep(2+i*2)
    return None
base='http://web.archive.org/web/20251205174000/https://transitfeeds.com/feeds'
def one(p):
    path=f'{OUT}/feeds_p{p}.html'
    if os.path.exists(path) and os.path.getsize(path)>20000: return f'skip {p}'
    url=base if p==1 else base+f'?p={p}'
    h=get(url)
    if not h: return f'FAIL {p}'
    open(path,'w').write(h); time.sleep(0.8)
    return f'ok {p} {len(h)}'
with ThreadPoolExecutor(max_workers=4) as ex:
    for r in ex.map(one, range(1,36)): print(r,flush=True)
