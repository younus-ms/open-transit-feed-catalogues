import json, urllib.parse, urllib.request, os, time
OUT='raw/tdc'; os.makedirs(OUT,exist_ok=True)
def q(o): return urllib.parse.quote(json.dumps({'0':{'json':o}}))
base='https://portal.transport-data.org/api/trpc/dataset.search?batch=1&input='
def call(o):
    req=urllib.request.Request(base+q(o),headers={'User-Agent':'Mozilla/5.0'})
    with urllib.request.urlopen(req,timeout=90) as r: return json.loads(r.read().decode())
o={'offset':0,'limit':1,'groups':[],'sectors':[],'modes':[],'services':[],'regions':[],'countries':[],'tdc_category':'','data_provider':'','query':''}
d=call(o); node=d[0]['result']['data']['json']
print('top keys',list(node.keys()))
for k,v in node.items():
    if k!='datasets': print(' ',k,json.dumps(v)[:300])
ds=node['datasets'][0]
print('dataset fields',sorted(ds.keys()))
allrows=[]; off=0; LIM=100
while True:
    o['offset']=off; o['limit']=LIM
    d=call(o); node=d[0]['result']['data']['json']
    rows=node['datasets']
    print('page',off,len(rows))
    if not rows: break
    allrows+=rows; off+=LIM
    if len(rows)<LIM: break
    time.sleep(0.3)
json.dump(allrows,open(f'{OUT}/all_datasets.json','w'),ensure_ascii=False)
print('total',len(allrows))
