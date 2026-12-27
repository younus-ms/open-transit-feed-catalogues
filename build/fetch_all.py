#!/usr/bin/env python3
"""Fetch every source used by this app, from scratch, using the exact URLs below.
Run from the project root: python3 build/fetch_all.py
Requires: git, network access. Writes into raw/.
"""
import os, json, time, urllib.request, urllib.parse, subprocess, sys
UA={'User-Agent':'transit-catalogue-research/1.0'}
def get(url, dest, tries=3, delay=2.0):
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    for i in range(tries):
        try:
            req=urllib.request.Request(url,headers=UA)
            with urllib.request.urlopen(req,timeout=90) as r:
                data=r.read()
            open(dest,'wb').write(data); print('ok',dest,len(data)); time.sleep(delay); return True
        except Exception as e:
            print('retry',url,str(e)[:80]); time.sleep(3+i*4)
    print('FAILED',url); return False

# 1) Transitland Atlas (800 DMFR files) - git clone, then copy feeds/
if not os.path.isdir('raw/atlas_feeds'):
    subprocess.run(['git','clone','--depth','1','https://github.com/transitland/transitland-atlas.git','/tmp/atlas'],check=False)
    subprocess.run(['cp','-r','/tmp/atlas/feeds','raw/atlas_feeds'],check=False)
    print('atlas feeds', len(os.listdir('raw/atlas_feeds')))

# 2) OpenMobilityData / TransitFeeds archived listing, Wayback snapshot 2025-12-05, pages 1..35
BASE='http://web.archive.org/web/20251205174000/https://transitfeeds.com/feeds'
for p in range(1,36):
    dest=f'raw/omd/feeds_p{p}.html'
    if os.path.exists(dest) and os.path.getsize(dest)>20000: continue
    get(BASE if p==1 else BASE+f'?p={p}', dest, tries=3, delay=1.2)

# 3) Transport Data Commons via the portal's own tRPC search endpoint (CKAN host returns 403)
def tdc_call(obj):
    q=urllib.parse.quote(json.dumps({'0':{'json':obj}}))
    url='https://portal.transport-data.org/api/trpc/dataset.search?batch=1&input='+q
    req=urllib.request.Request(url,headers=UA)
    with urllib.request.urlopen(req,timeout=90) as r: return json.loads(r.read().decode())
rows=[]; off=0
while True:
    node=tdc_call({'offset':off,'limit':100,'groups':[],'sectors':[],'modes':[],'services':[],
        'regions':[],'countries':[],'tdc_category':'','data_provider':'','query':''})[0]['result']['data']['json']
    batch=node['datasets']; print('tdc page',off,len(batch))
    if not batch: break
    rows+=batch; off+=100
    if len(batch)<100: break
    time.sleep(0.3)
os.makedirs('raw/tdc',exist_ok=True)
json.dump(rows,open('raw/tdc/all_datasets.json','w'),ensure_ascii=False)
print('tdc datasets',len(rows))

# 4) World Bank Indicators API (series through 2025, last updated 2026-12-16 when fetched)
for ind in ['SP.POP.TOTL','SP.URB.TOTL','NY.GDP.PCAP.CD','IS.AIR.PSGR','SP.URB.GROW','EN.POP.DNST']:
    get(f'https://api.worldbank.org/v2/country/all/indicator/{ind}?format=json&per_page=20000', f'raw/wb/{ind}.json')

# 5) Natural Earth 1:50m admin-0 country polygons (public domain) - build-time only
get('https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_50m_admin_0_countries.geojson',
    'raw/geo/ne_50m_admin_0_countries.geojson')
print('done')
