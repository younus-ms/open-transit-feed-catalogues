import json,re,collections
P=json.load(open('out/prep.json'))
feeds=P['feeds']; countries=P['countries']
CC={'eg':'EGY','sa':'SAU','ae':'ARE','qa':'QAT','kw':'KWT','bh':'BHR','om':'OMN','jo':'JOR','lb':'LBN','ma':'MAR','dz':'DZA','tn':'TUN','ly':'LBY','sd':'SDN','ye':'YEM','ps':'PSE','iq':'IRQ','sy':'SYR','mr':'MRT','so':'SOM','dj':'DJI','km':'COM'}
CITY={'cairo':'EGY','alexandria':'EGY','giza':'EGY','riyadh':'SAU','jeddah':'SAU','makkah':'SAU','mecca':'SAU','dammam':'SAU','dubai':'ARE','abu dhabi':'ARE','sharjah':'ARE','doha':'QAT','kuwait':'KWT','manama':'BHR','muscat':'OMN','amman':'JOR','irbid':'JOR','beirut':'LBN','tripoli':'LBN','casablanca':'MAR','rabat':'MAR','marrakech':'MAR','algiers':'DZA','oran':'DZA','tunis':'TUN','sfax':'TUN','tripoli':'LBY','benghazi':'LBY','khartoum':'SDN','sanaa':'YEM','aden':'YEM','baghdad':'IRQ','basra':'IRQ','damascus':'SYR','aleppo':'SYR','nouakchott':'MRT','mogadishu':'SOM','djibouti':'DJI'}
hits=collections.defaultdict(list)
for f in feeds:
    if f['iso3']: continue
    blob=' '.join(str(x) for x in [f['id'],f.get('name'),f.get('url')]+(f.get('op_names') or [])).lower()
    iso=None; how=None
    m=re.search(r'\.([a-z]{2})(?:/|:|$)',str(f.get('url') or ''))
    if m and m.group(1) in CC: iso=CC[m.group(1)]; how='url-ccTLD'
    if not iso:
        for city,i2 in CITY.items():
            if city in blob: iso=i2; how='name:'+city; break
    if iso:
        f['iso3']=iso; f['method']='sweep-'+how
        hits[iso].append((f['id'],f.get('name'),f.get('url'),how))
print('after sweep unresolved',sum(1 for f in feeds if not f['iso3']))
print('arab assigned',{k:len(v) for k,v in sorted(hits.items(),key=lambda x:-len(x[1]))})
for k,v in hits.items(): print(k,v[:6])
json.dump(P,open('out/prep.json','w'),ensure_ascii=False)
