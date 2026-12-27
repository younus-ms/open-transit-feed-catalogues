import re,glob,json,html
rows=[]
for p in range(1,36):
    h=open(f'raw/omd/feeds_p{p}.html',encoding='utf-8',errors='replace').read()
    # table body rows
    for m in re.finditer(r'<tr>(.*?)</tr>',h,flags=re.S):
        r=m.group(1)
        pm=re.search(r'href="[^"]*/p/([^"]+)"[^>]*>(.*?)</a>',r,flags=re.S)
        lm=re.search(r'href="[^"]*/l/([^"]+)"[^>]*>(.*?)</a>',r,flags=re.S)
        if not pm: continue
        name=re.sub(r'<[^>]+>','',pm.group(2)); name=html.unescape(name).strip()
        loc=re.sub(r'<[^>]+>','',lm.group(2)).strip() if lm else ''
        loc=html.unescape(re.sub(r'\s+',' ',loc))
        rows.append({'provider_slug':pm.group(1),'provider':name,'location':loc,'loc_slug':lm.group(1) if lm else '','page':p})
print('rows',len(rows))
slugs=set(r['provider_slug'] for r in rows); print('unique provider slugs',len(slugs))
locs=set(r['loc_slug'] for r in rows if r['loc_slug']); print('unique locations',len(locs))
json.dump(rows,open('raw/omd_providers.json','w'),ensure_ascii=False,indent=0)
import collections
c=collections.Counter(r['location'].split(',')[-1].strip() for r in rows)
print(c.most_common(15))
print([r for r in rows if 'Egypt' in r['location'] or 'Cairo' in r['location']][:10])
