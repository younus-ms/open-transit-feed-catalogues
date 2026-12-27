import json,glob,re,collections,os,math
RAW='raw'; OUT='out'; os.makedirs(OUT,exist_ok=True)

ARAB=['DZA','BHR','COM','DJI','EGY','IRQ','JOR','KWT','LBN','LBY','MRT','MAR','OMN','PSE','QAT','SAU','SOM','SDN','SYR','TUN','ARE','YEM']

# ---------- countries ----------
ne=json.load(open(f'{RAW}/geo/ne_50m_admin_0_countries.geojson'))
countries={}; polys=[]
for f in ne['features']:
    p=f['properties']; iso=p.get('ADM0_A3') or p.get('ISO_A3')
    if not iso or iso=='-99': iso=p.get('SOV_A3')
    countries[iso]={'iso3':iso,'iso2':p.get('ISO_A2') or '','name':p.get('NAME_LONG') or p.get('ADMIN'),
                    'admin':p.get('ADMIN'),'continent':p.get('CONTINENT'),'subregion':p.get('SUBREGION'),
                    'arab':iso in ARAB}
    g=f['geometry']; geoms=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    for poly in geoms:
        ring=poly[0]
        xs=[c[0] for c in ring]; ys=[c[1] for c in ring]
        polys.append((iso,min(xs),min(ys),max(xs),max(ys),ring))
def pip(lon,lat,ring):
    inside=False; n=len(ring); j=n-1
    for i in range(n):
        xi,yi=ring[i]; xj,yj=ring[j]
        if ((yi>lat)!=(yj>lat)) and (lon < (xj-xi)*(lat-yi)/(yj-yi+1e-18)+xi): inside=not inside
        j=i
    return inside
def country_at(lon,lat):
    for iso,x0,y0,x1,y1,ring in polys:
        if x0<=lon<=x1 and y0<=lat<=y1 and pip(lon,lat,ring): return iso
    return None
GEO='0123456789bcdefghjkmnpqrstuvwxyz'
def gh_decode(s):
    lat0,lat1,lon0,lon1=-90.0,90.0,-180.0,180.0; even=True
    for c in s:
        i=GEO.find(c)
        if i<0: return None
        for mask in (16,8,4,2,1):
            if even:
                mid=(lon0+lon1)/2
                if i & mask: lon0=mid
                else: lon1=mid
            else:
                mid=(lat0+lat1)/2
                if i & mask: lat0=mid
                else: lat1=mid
            even=not even
    return ((lon0+lon1)/2,(lat0+lat1)/2)

# ---------- world bank ----------
def wb(ind):
    d=json.load(open(f'{RAW}/wb/{ind}.json'))[1]
    best={}
    for r in d:
        iso=r.get('countryiso3code'); y=r.get('date'); v=r.get('value')
        if not iso or v is None or len(iso)!=3: continue
        if iso not in best or int(y)>int(best[iso][0]): best[iso]=(int(y),v)
    return best
pop=wb('SP.POP.TOTL'); urb=wb('SP.URB.TOTL'); gdp=wb('NY.GDP.PCAP.CD'); air=wb('IS.AIR.PSGR'); ugr=wb('SP.URB.GROW'); dens=wb('EN.POP.DNST')
for iso,c in countries.items():
    c['pop']=pop.get(iso,(None,None))[1]; c['pop_year']=pop.get(iso,(None,None))[0]
    c['urban_pop']=urb.get(iso,(None,None))[1]; c['urban_year']=urb.get(iso,(None,None))[0]
    c['gdp_pc']=gdp.get(iso,(None,None))[1]; c['gdp_year']=gdp.get(iso,(None,None))[0]
    c['air_pax']=air.get(iso,(None,None))[1]; c['air_year']=air.get(iso,(None,None))[0]
    c['urban_growth']=ugr.get(iso,(None,None))[1]; c['urban_growth_year']=ugr.get(iso,(None,None))[0]
    c['density']=dens.get(iso,(None,None))[1]
GEN={'co','io','tv','fm','ai','cc','me','ly','to','gg','so','sh','ac','ws','nu','ms','vg','tk','am','nu'}
iso2={c['iso2'].lower():i for i,c in countries.items() if c['iso2'] and c['iso2'].lower() not in GEN}

# ---------- transitland ----------
feeds=[]
for p in sorted(glob.glob(f'{RAW}/atlas_feeds/*.json')):
    d=json.load(open(p))
    for fe in d.get('feeds',[]):
        urls=fe.get('urls') or {}
        lic=fe.get('license') or {}
        ops=fe.get('operators') or []
        tags=fe.get('tags') or {}
        fid=fe['id']; gh=None; lat=None; lon=None; iso=None; method=None
        m=re.match(r'^f-([0-9b-hjkmnp-z]+)-',fid)
        if m:
            gh=m.group(1)
            if len(gh)>=3:
                ll=gh_decode(gh)
                if ll:
                    lon,lat=ll; iso=country_at(lon,lat)
                    method=('geohash' if len(gh)>=4 else 'geohash-coarse') if iso else None
        if not iso:
            m2=re.search(r'~([a-z]{2})$',fid)
            if m2 and m2.group(1) in iso2 and m2.group(1)!='rt':
                iso=iso2[m2.group(1)]; method='id-suffix'
        if not iso:
            for o in ops:
                oid=o.get('onestop_id') or ''
                m3=re.search(r'~([a-z]{2})$',oid)
                if m3 and m3.group(1) in iso2 and m3.group(1)!='rt':
                    iso=iso2[m3.group(1)]; method='operator-id-suffix'; break
        if not iso:
            for o in ops:
                w=o.get('website') or ''
                m4=re.match(r'https?://[^/]*\.([a-z]{2})(?:/|$)',w)
                if m4 and m4.group(1) in iso2:
                    iso=iso2[m4.group(1)]; method='operator-ccTLD'; break
        if not iso and any('us_ntd_id' in (o.get('tags') or {}) for o in ops):
            iso='USA'; method='us-ntd-id'
        if not iso:
            u=urls.get('static_current') or urls.get('gbfs_auto_discovery') or ''
            m5=re.match(r'https?://[^/]*\.([a-z]{2})(?:/|$)',u)
            if m5 and m5.group(1) in iso2:
                iso=iso2[m5.group(1)]; method='feed-ccTLD'
        feeds.append({'id':fid,'spec':fe.get('spec'),'name':fe.get('name'),
            'url':urls.get('static_current') or urls.get('gbfs_auto_discovery'),
            'n_historic':len(urls.get('static_historic') or []),
            'rt_kinds':sum(1 for k in urls if k.startswith('realtime_')),
            'spdx':lic.get('spdx_identifier'),'lic_url':lic.get('url'),
            'no_attrib':lic.get('use_without_attribution'),'redist':lic.get('redistribution_allowed'),
            'commercial':lic.get('commercial_use_allowed'),'deriv':lic.get('create_derived_product'),
            'sharealike':lic.get('share_alike_optional'),'has_attrib_text':bool(lic.get('attribution_text')),
            'has_license':bool(lic),'n_ops':len(ops),'op_names':[o.get('name') for o in ops][:3],
            'unstable':tags.get('unstable_url')=='true','excluded':tags.get('exclude_from_global_query')=='true',
            'mdb_id':tags.get('mdb_source_id'),'gde':tags.get('gtfs_data_exchange'),
            'gh':gh,'gh_len':len(gh) if gh else None,'lat':lat,'lon':lon,'iso3':iso,'method':method})
print('transitland feeds',len(feeds))
print('by method',collections.Counter(f['method'] for f in feeds))
print('unresolved',sum(1 for f in feeds if not f['iso3']))
print('egypt',[ (f['id'],f['spec'],f['name'],f['method']) for f in feeds if f['iso3']=='EGY'])
print('arab top',collections.Counter(f['iso3'] for f in feeds if f['iso3'] and countries.get(f['iso3'],{}).get('arab')).most_common(10))

# ---------- omd ----------
omd=json.load(open(f'{RAW}/omd_providers.json'))
NAME2ISO={'USA':'USA','United States':'USA','UK':'GBR','United Kingdom':'GBR','Czechia':'CZE','The Netherlands':'NLD',
 'South America':'','Europe':'','Russia':'RUS','Taiwan':'TWN','Turkey':'TUR','Hong Kong':'HKG','South Korea':'KOR','Korea':'KOR'}
for c in countries.values():
    NAME2ISO.setdefault(c['name'],c['iso3'])
    if c['admin']: NAME2ISO.setdefault(c['admin'],c['iso3'])
for r in omd:
    parts=[p.strip() for p in r['location'].split(',')]
    r['country_raw']=parts[-1] if parts else ''
    r['iso3']=NAME2ISO.get(r['country_raw']) or ''
    r['city']=parts[0] if len(parts)>1 else ''
print('omd providers',len(omd),'unmapped countries',collections.Counter(r['country_raw'] for r in omd if not r['iso3']).most_common(10))
print('omd egypt',[r for r in omd if r['iso3']=='EGY'])

# ---------- tdc ----------
tdc=json.load(open(f'{RAW}/tdc/all_datasets.json'))
td=[]
for x in tdc:
    org=(x.get('organization') or {})
    prov=x.get('data_provider') or org.get('title') or ''
    geos=[g.lower() for g in (x.get('geographies') or []) if isinstance(g,str)]
    res=x.get('resources') or []
    fmts=sorted(set((r.get('format') or '').upper() for r in res if r.get('format')))
    td.append({'title':x.get('title'),'name':x.get('name'),'provider':prov,'org':org.get('title') or '',
      'category':x.get('tdc_category'),'isopen':x.get('isopen'),'license_id':x.get('license_id'),
      'license_title':x.get('license_title'),'license_url':x.get('license_url'),
      'frequency':x.get('frequency'),'regions':x.get('regions') or [],'geos':geos,
      'sectors':x.get('sectors') or [],'modes':x.get('modes') or [],'n_res':x.get('num_resources') or 0,
      'formats':fmts,'t_start':x.get('temporal_coverage_start'),'t_end':x.get('temporal_coverage_end'),
      'url':x.get('url'),'modified':x.get('metadata_modified'),'created':x.get('metadata_created'),
      'archived':x.get('is_archived'),'tags':[t.get('name') for t in (x.get('tags') or [])][:8],
      'topics':x.get('topics') or [],'n_geo':len(geos)})
print('tdc',len(td),'wb',sum(1 for x in td if 'world bank' in (x['provider'] or '').lower()))
print('tdc egypt',sum(1 for x in td if 'egy' in x['geos']))

json.dump({'countries':countries,'feeds':feeds,'omd':omd,'tdc':td},open(f'{OUT}/prep.json','w'),ensure_ascii=False)
print('written')
