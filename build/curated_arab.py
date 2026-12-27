import json
P=json.load(open('out/prep.json'))
CUR={
 'f-dubai~rta':('ARE','feed URL gtfs-source-feeds.transit.land/dubai-rta.zip; slug names Dubai RTA'),
 'f-careem~bike~dubai~gbfs':('ARE','GBFS discovery host careem.publicbikesystem.net path /dubai/'),
 'f-dott~dubai~gbfs':('ARE','GBFS path /v2/dubai/ on ridedott'),
 'f-dott~dubai~hills~gbfs':('ARE','GBFS path /v2/dubai-hills/ on ridedott'),
 'f-dott~sharjah~gbfs':('ARE','GBFS path /v2/sharjah/ on ridedott'),
 'f-dott~jeddah~gbfs':('SAU','GBFS path /v2/jeddah/ on ridedott'),
 'f-dott~makkah~gbfs':('SAU','GBFS path /v2/makkah/ on ridedott'),
 'f-dott~riyadh~gbfs':('SAU','GBFS path /v2/riyadh/ on ridedott'),
 'f-dott~sbf~riyadh~gbfs':('SAU','id slug says riyadh; GBFS path /v2/sbf/ (unclear system code)'),
 'f-dott~stc~city~riyadh~gbfs':('SAU','id slug says riyadh; GBFS path /v2/stc-city/'),
 'f-mwasalat':('OMN','feed host avl.mwasalat.om (.om); Mwasalat is Muscat operator'),
 'f-gcoo~alexandria~va~gbfs':('USA','GBFS host us.gbfs.gbike.io, slug alexandria~va = Alexandria, Virginia'),
}
n=0
for f in P['feeds']:
    if f['id'] in CUR:
        iso,ev=CUR[f['id']]; f['iso3']=iso; f['method']='curated-review'; f['evidence']=ev; n+=1
print('curated applied',n)
json.dump(P,open('out/prep.json','w'),ensure_ascii=False)
import collections
print('methods',collections.Counter(f['method'] for f in P['feeds']))
print('unresolved',sum(1 for f in P['feeds'] if not f['iso3']))
ar=collections.Counter(f['iso3'] for f in P['feeds'] if f['iso3'] and P['countries'].get(f['iso3'],{}).get('arab'))
print('arab',ar.most_common())
print('egypt',[(f['id'],f['spec'],f['method']) for f in P['feeds'] if f['iso3']=='EGY'])
