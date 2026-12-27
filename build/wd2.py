import json,csv,urllib.request,urllib.parse,time,os
UA={'User-Agent':'transit-catalogue-research/1.0 (data analysis; contact: local)'}
def sparql(q,tries=3):
    u='https://query.wikidata.org/sparql?format=json&query='+urllib.parse.quote(q)
    for i in range(tries):
        try:
            req=urllib.request.Request(u,headers=dict(UA,**{'Accept':'application/sparql-results+json'}))
            with urllib.request.urlopen(req,timeout=90) as r: return json.loads(r.read().decode())
        except Exception as e:
            print('sparql err',str(e)[:80],flush=True); time.sleep(62)
    return None
# 1) country QID -> ISO2
P='raw/wd_country_iso.json'
if not os.path.exists(P):
    d=sparql('SELECT ?c ?iso2 WHERE { ?c wdt:P297 ?iso2 }')
    if d:
        m={b['c']['value'].rsplit('/',1)[-1]:b['iso2']['value'].upper() for b in d['results']['bindings']}
        json.dump(m,open(P,'w')); print('iso map',len(m))
# 2) operators -> P17
rows=list(csv.DictReader(open('/tmp/atlas/crosswalks/wikidata.csv')))
qids=sorted(set(r['external_id'] for r in rows if r['external_id'].startswith('Q')))
OUT='raw/wd_country.json'; res=json.load(open(OUT)) if os.path.exists(OUT) else {}
todo=[q for q in qids if q not in res]
print('todo',len(todo),flush=True)
def wbget(ids):
    u='https://www.wikidata.org/w/api.php?action=wbgetentities&format=json&props=claims&ids='+'|'.join(ids)
    req=urllib.request.Request(u,headers=UA)
    with urllib.request.urlopen(req,timeout=60) as r: return json.loads(r.read().decode())
for i in range(0,len(todo),50):
    chunk=todo[i:i+50]
    try:
        d=wbget(chunk)
        for qid,ent in (d.get('entities') or {}).items():
            cs=[]
            for cl in (ent.get('claims',{}).get('P17') or []):
                try: cs.append(cl['mainsnak']['datavalue']['value']['id'])
                except Exception: pass
            res[qid]=cs
    except Exception as e:
        print('wb err',i,str(e)[:80],flush=True)
    json.dump(res,open(OUT,'w'))
print('done',len(res),flush=True)
