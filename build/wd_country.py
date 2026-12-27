import json,csv,urllib.request,urllib.parse,time,os
rows=list(csv.DictReader(open('/tmp/atlas/crosswalks/wikidata.csv')))
qids=sorted(set(r['external_id'] for r in rows if r['external_id'].startswith('Q')))
print('qids',len(qids))
OUT='raw/wd_country.json'
res=json.load(open(OUT)) if os.path.exists(OUT) else {}
todo=[q for q in qids if q not in res]
print('todo',len(todo))
def sparql(q):
    u='https://query.wikidata.org/sparql?format=json&query='+urllib.parse.quote(q)
    req=urllib.request.Request(u,headers={'User-Agent':'transit-catalogue-research/1.0 (analysis)','Accept':'application/sparql-results+json'})
    with urllib.request.urlopen(req,timeout=90) as r: return json.loads(r.read().decode())
for i in range(0,len(todo),200):
    chunk=todo[i:i+200]
    q='SELECT ?item ?country WHERE { VALUES ?item { %s } ?item wdt:P17 ?country. }'%(' '.join('wd:'+q for q in chunk))
    try:
        d=sparql(q)
        for b in d['results']['bindings']:
            qid=b['item']['value'].rsplit('/',1)[-1]; c=b['country']['value'].rsplit('/',1)[-1]
            res.setdefault(qid,[]).append(c)
        print('chunk',i,len(d['results']['bindings']),flush=True)
    except Exception as e:
        print('ERR',i,e,flush=True)
    time.sleep(1)
    json.dump(res,open(OUT,'w'))
print('done',len(res))
