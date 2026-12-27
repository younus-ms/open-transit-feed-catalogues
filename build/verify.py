# Independent verification: recomputes figures straight from raw/ with its own parsers
# (no import of build/prep.py, build/analyses.py or build/app.py) and compares them with
# what the rendered page prints in headless Chrome (out/rendered.json from build/dump_figs.js).
import json,glob,re,html,collections,datetime,math,sys
R='raw'
def load(p): return json.load(open(p,encoding='utf-8'))
# ---------- Transitland ----------
feeds=[]
for f in glob.glob(f'{R}/atlas_feeds/*.json'):
    for fe in load(f).get('feeds',[]):
        u=fe.get('urls') or {}; lic=fe.get('license') or {}; ops=fe.get('operators') or []; tg=fe.get('tags') or {}
        feeds.append({'id':fe['id'],'spec':fe.get('spec'),'url':u.get('static_current') or u.get('gbfs_auto_discovery'),
          'nhist':len(u.get('static_historic') or []),'rt':sum(1 for k in u if k.startswith('realtime_')),
          'lic':bool(lic),'spdx':lic.get('spdx_identifier'),'redist':lic.get('redistribution_allowed'),
          'comm':lic.get('commercial_use_allowed'),'noatt':lic.get('use_without_attribution'),
          'unstable':tg.get('unstable_url')=='true','ops':[o.get('name') for o in ops if o.get('name')],
          'opids':[o.get('onestop_id') for o in ops if o.get('onestop_id')],'opweb':[o.get('website') for o in ops if o.get('website')],
          'ntd':any('us_ntd_id' in (o.get('tags') or {}) for o in ops),'gh':(re.match(r'^f-([0-9b-hjkmnp-z]+)-',fe['id']) or [None,None])[1]})
NF=len(feeds); SP=collections.Counter(x['spec'] for x in feeds)
# ---------- OMD ----------
omd=[]; locs=set()
for p in glob.glob(f'{R}/omd/feeds_p*.html'):
    h=open(p,encoding='utf-8',errors='replace').read()
    for tr in re.findall(r'<tr>(.*?)</tr>',h,flags=re.S):
        pm=re.search(r'href="[^"]*/p/([^"]+)"[^>]*>(.*?)</a>',tr,flags=re.S)
        if not pm: continue
        lm=re.search(r'href="[^"]*/l/([^"]+)"',tr)
        omd.append({'slug':pm.group(1),'name':html.unescape(re.sub(r'<[^>]+>','',pm.group(2))).strip()})
        if lm: locs.add(lm.group(1))
seen=set(); uniq=[]
for r in omd:
    if r['slug'] in seen: continue
    seen.add(r['slug']); uniq.append(r)
omd=uniq
# Egypt check on OMD: any mention
omd_eg=0
for p in glob.glob(f'{R}/omd/feeds_p*.html'):
    if re.search(r'egypt|cairo',open(p,encoding='utf-8',errors='replace').read(),re.I): omd_eg+=1
# ---------- TDC ----------
tdc=load(f'{R}/tdc/all_datasets.json')
def prov(x): return x.get('data_provider') or (x.get('organization') or {}).get('title') or ''
WB=[x for x in tdc if 'world bank' in prov(x).lower()]
geos=collections.Counter(g.upper() for x in tdc for g in (x.get('geographies') or []))
# ---------- WB ----------
def wbv(ind):
    d=load(f'{R}/wb/{ind}.json')[1]; best={}
    for r in d:
        iso=r.get('countryiso3code'); y=r.get('date'); v=r.get('value')
        if iso and v is not None and len(iso)==3 and (iso not in best or int(y)>best[iso][0]): best[iso]=(int(y),v)
    return {k:v for k,(y,v) in best.items()}
URB=wbv('SP.URB.TOTL')
# ---------- country attribution (own implementation of the documented rules) ----------
ne=load(f'{R}/geo/ne_50m_admin_0_countries.geojson')
polys=[];iso2={}
for f in ne['features']:
    p=f['properties']; iso=p.get('ADM0_A3') or p.get('ISO_A3')
    if not iso or iso=='-99': iso=p.get('SOV_A3')
    a2=(p.get('ISO_A2') or '').lower()
    if a2 and a2 not in {'co','io','tv','fm','ai','cc','me','ly','to','gg','so','sh','ac','ws','nu','ms','vg','tk','am'}: iso2[a2]=iso
    g=f['geometry']; gs=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    for poly in gs:
        ring=poly[0]; xs=[c[0] for c in ring]; ys=[c[1] for c in ring]
        polys.append((iso,min(xs),min(ys),max(xs),max(ys),ring))
def inside(lon,lat,ring):
    r=False; j=len(ring)-1
    for i in range(len(ring)):
        xi,yi=ring[i]; xj,yj=ring[j]
        if ((yi>lat)!=(yj>lat)) and (lon<(xj-xi)*(lat-yi)/(yj-yi+1e-18)+xi): r=not r
        j=i
    return r
def at(lon,lat):
    for iso,x0,y0,x1,y1,ring in polys:
        if x0<=lon<=x1 and y0<=lat<=y1 and inside(lon,lat,ring): return iso
B32='0123456789bcdefghjkmnpqrstuvwxyz'
def dec(s):
    la=[-90.0,90.0]; lo=[-180.0,180.0]; even=True
    for ch in s:
        i=B32.find(ch)
        if i<0: return None
        for m in (16,8,4,2,1):
            if even:
                mid=sum(lo)/2
                if i&m: lo[0]=mid
                else: lo[1]=mid
            else:
                mid=sum(la)/2
                if i&m: la[0]=mid
                else: la[1]=mid
            even=not even
    return (sum(lo)/2,sum(la)/2)
CUR={'f-dubai~rta':'ARE','f-careem~bike~dubai~gbfs':'ARE','f-dott~dubai~gbfs':'ARE','f-dott~dubai~hills~gbfs':'ARE','f-dott~sharjah~gbfs':'ARE',
 'f-dott~jeddah~gbfs':'SAU','f-dott~makkah~gbfs':'SAU','f-dott~riyadh~gbfs':'SAU','f-dott~sbf~riyadh~gbfs':'SAU','f-dott~stc~city~riyadh~gbfs':'SAU',
 'f-mwasalat':'OMN','f-gcoo~alexandria~va~gbfs':'USA'}
def country(x):
    if x['id'] in CUR: return CUR[x['id']]
    gh=x['gh']
    if gh and len(gh)>=3:
        ll=dec(gh)
        if ll:
            c=at(*ll)
            if c: return c
    m=re.search(r'~([a-z]{2})$',x['id'])
    if m and m.group(1) in iso2 and m.group(1)!='rt': return iso2[m.group(1)]
    for oid in x['opids']:
        m=re.search(r'~([a-z]{2})$',oid or '')
        if m and m.group(1) in iso2 and m.group(1)!='rt': return iso2[m.group(1)]
    for w in x['opweb']:
        m=re.match(r'https?://[^/]*\.([a-z]{2})(?:/|$)',w or '')
        if m and m.group(1) in iso2: return iso2[m.group(1)]
    if x['ntd']: return 'USA'
    m=re.match(r'https?://[^/]*\.([a-z]{2})(?:/|$)',x['url'] or '')
    if m and m.group(1) in iso2: return iso2[m.group(1)]
    return None
for x in feeds: x['iso']=country(x)
tl_by=collections.Counter(x['iso'] for x in feeds if x['iso'])
ARAB={'DZA','BHR','COM','DJI','EGY','IRQ','JOR','KWT','LBN','LBY','MRT','MAR','OMN','PSE','QAT','SAU','SOM','SDN','SYR','TUN','ARE','YEM'}
# ---------- expected values ----------
E={}
E['H-TL']=NF; E['A002']=NF; E['A003']=SP['gtfs']; E['A004']=SP['gbfs']; E['A005']=SP['gtfs-rt']
E['H-OMD']=len(omd); E['A006']=len(omd); E['A007']=len(locs)
E['H-TDC']=len(tdc); E['A008']=len(tdc); E['H-WBT']=len(WB); E['A009']=len(WB)
E['A011']=len(glob.glob(f'{R}/atlas_feeds/*.json'))
E['A012']=len(set(prov(x) for x in tdc))
E['A020']=len(geos); E['A021']=sum(1 for x in tdc if not (x.get('geographies') or []))
E['A022']=len(set(g.upper() for x in WB for g in (x.get('geographies') or [])))
E['A024']=sum(1 for x in tdc if len(x.get('geographies') or [])>=150)
E['A026']=sum(tl_by[i] for i in ARAB); E['H-ARAB-TL']=E['A026']
E['A027']=sum(1 for r in omd if False)  # OMD Arab providers recomputed below
arab_names={'Algeria','Tunisia','Egypt','Morocco','Libya','Sudan','Somalia','Djibouti','Comoros','Mauritania','Saudi Arabia','United Arab Emirates','Qatar','Kuwait','Bahrain','Oman','Jordan','Lebanon','Syria','Iraq','Yemen','Palestine'}
omd_arab=0
for p in glob.glob(f'{R}/omd/feeds_p*.html'):
    h=open(p,encoding='utf-8',errors='replace').read()
    for tr in re.findall(r'<tr>(.*?)</tr>',h,flags=re.S):
        m=re.search(r'/l/[^"]*">([^<]+)</a>',tr)
        if m and html.unescape(m.group(1)).strip().split(',')[-1].strip() in arab_names: omd_arab+=1
E['A027']=omd_arab
E['A028']=sum(geos[i] for i in ARAB)
E['A039']=tl_by['EGY']; E['H-EG-TL']=tl_by['EGY']; E['A040']=0
E['A041']=geos['EGY']; E['H-EG-TDC']=geos['EGY']
E['A054']=sum(1 for x in feeds if x['lic'])/NF
E['A056']=sum(1 for x in feeds if x['comm']=='yes')/NF
E['A058']=sum(1 for x in feeds if x['noatt']=='yes')/NF
E['A059']=sum(1 for x in tdc if (x.get('license_title') or '')=='License Not Specified')/len(tdc)
E['A060']=sum(1 for x in tdc if (x.get('license_id') or '').upper()=='CC-BY-4.0')/len(tdc)
E['A061']=sum(1 for x in tdc if not x.get('license_title'))
E['A069']=SP['gtfs']/NF; E['A070']=sum(1 for x in feeds if x['spec']=='gtfs' and x['rt']>0)/SP['gtfs']
def hasf(x,f): return any((r.get('format') or '').upper()==f for r in (x.get('resources') or []))
E['A072']=sum(1 for x in tdc if hasf(x,'CSV'))/len(tdc)
E['A074']=sum(1 for x in tdc if hasf(x,'ZIP'))/len(tdc)
E['A081']=sum(1 for x in feeds if x['unstable'])
E['A082']=sum(1 for x in tdc if x.get('frequency') is None)/len(tdc)
E['A083']=sum(1 for x in tdc if x.get('frequency')=='not_planned')/len(tdc)
urls=collections.Counter(x['url'] for x in feeds if x['url']); E['A092']=sum(1 for u,c in urls.items() if c>1)
E['A096']=len([t for t,c in collections.Counter((x.get('title') or '').strip().lower() for x in tdc).items() if c>1 and t])
E['A097']=sum(1 for x in feeds if 'transit.land' in (x['url'] or ''))
E['A112']=sum(1 for x in feeds if x['gh'] and len(x['gh'])<=2)
E['A113']=sum(1 for x in feeds if not x['iso'])/NF; E['H-UNRES']=sum(1 for x in feeds if not x['iso'])
noniso=[g for g in geos if g not in set(f['properties'].get('ADM0_A3') for f in ne['features'])]
E['A115']=len(noniso)
E['A118']=sum(1 for x in tdc if x.get('license_title') and not x.get('license_url'))
rev=0
for x in tdc:
    s,e=x.get('temporal_coverage_start'),x.get('temporal_coverage_end')
    if s and e and s[:4].isdigit() and e[:4].isdigit() and int(e[:4])<int(s[:4]): rev+=1
E['A116']=rev
E['A043']=tl_by['EGY']/(URB['EGY']/1e6); E['A044']=geos['EGY']/(URB['EGY']/1e6)
E['A100']=None  # median ratio: computed below
rat=sorted([n/(URB[i]/1e6) for i,n in tl_by.items() if i in URB and URB[i]])
E['A100']=rat[len(rat)//2] if rat else 0
E['A101']=tl_by['EGY']/(URB['EGY']/1e6)
# ---------- compare with the rendered page ----------
rend=load('out/rendered.json')['figs']
def parse(txt):
    t=re.sub(r'[^0-9.\-]','',txt.split(' ')[0])
    try: return float(t)
    except: return None
rows=[];ok=0;bad=[]
for k,v in sorted(E.items()):
    if k not in rend: bad.append((k,'missing on page',v,None)); continue
    got=parse(rend[k]['text'])
    exp=v
    if got is None: bad.append((k,'unparseable',exp,rend[k]['text'])); continue
    if isinstance(exp,float) and abs(exp)<10:
        good=abs(got-round(exp,3))<=1e-9 or abs(got-round(exp,4))<=1e-9
    elif isinstance(exp,float):
        good=abs(got-exp)<=max(1e-6,abs(exp)*2e-3)
    else:
        good=abs(got-exp)<=0
    if good: ok+=1; rows.append((k,exp,got,'ok'))
    else: bad.append((k,exp,got,rend[k]['text']))
print('checks',len(E),'passed',ok,'failed',len(bad))
for b in bad[:12]: print(' FAIL',b)
print('page errors during render',len(load('out/rendered.json')['errors']))
out={'checks':len(E),'passed':ok,'failed':len(bad),'failures':bad,'checked_at':datetime.datetime.now().isoformat(timespec='seconds')}
json.dump(out,open('out/verify.json','w'),ensure_ascii=False,indent=1)
sys.exit(0 if not bad else 1)
