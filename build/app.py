# -*- coding: utf-8 -*-
import json, collections, datetime, statistics
P=json.load(open('out/prep.json')); AN=json.load(open('out/analyses.json'))
C=P['countries']; TL=P['feeds']; OMD=P['omd']; TDC=P['tdc']
WBT=[d for d in TDC if 'world bank' in (d['provider'] or '').lower()]
ARAB=['DZA','BHR','COM','DJI','EGY','IRQ','JOR','KWT','LBN','LBY','MRT','MAR','OMN','PSE','QAT','SAU','SOM','SDN','SYR','TUN','ARE','YEM']
GEN=datetime.date(2026,12,26)

AR_NAMES={
'EGY':'مصر','SAU':'السعودية','ARE':'الإمارات','QAT':'قطر','KWT':'الكويت','BHR':'البحرين','OMN':'عُمان','JOR':'الأردن','LBN':'لبنان','SYR':'سوريا','IRQ':'العراق','YEM':'اليمن','PSE':'فلسطين','LBY':'ليبيا','TUN':'تونس','DZA':'الجزائر','MAR':'المغرب','MRT':'موريتانيا','SDN':'السودان','SOM':'الصومال','DJI':'جيبوتي','COM':'جزر القمر',
'USA':'الولايات المتحدة','JPN':'اليابان','CAN':'كندا','DEU':'ألمانيا','ITA':'إيطاليا','POL':'بولندا','ESP':'إسبانيا','AUS':'أستراليا','AUT':'النمسا','FRA':'فرنسا','FIN':'فنلندا','PRT':'البرتغال','NZL':'نيوزيلندا','THA':'تايلاند','BRA':'البرازيل','HUN':'هنغاريا','BEL':'بلجيكا','LTU':'ليتوانيا','NOR':'النرويج','CZE':'التشيك','SRB':'صربيا','GBR':'المملكة المتحدة','GRC':'اليونان','COL':'كولومبيا','IDN':'إندونيسيا','IND':'الهند','IRL':'أيرلندا','TUR':'تركيا','LUX':'لوكسمبورغ','LVA':'لاتفيا','SWE':'السويد','CHL':'تشيلي','MEX':'المكسيك','ISR':'إسرائيل','NLD':'هولندا','PHL':'الفلبين','DNK':'الدنمارك','RUS':'روسيا','CHE':'سويسرا','TWN':'تايوان','HRV':'كرواتيا','KEN':'كينيا','NGA':'نيجيريا','ZAF':'جنوب أفريقيا','ETH':'إثيوبيا','GHA':'غانا','UGA':'أوغندا','TZA':'تنزانيا','SEN':'السنغال','CIV':'ساحل العاج','CMR':'الكاميرون','ZMB':'زامبيا','ZWE':'زيمبابوي','MOZ':'موزمبيق','AGO':'أنغولا','RWA':'رواندا','BWA':'بوتسوانا','NAM':'ناميبيا','MWI':'مالاوي','LSO':'ليسوتو','SWZ':'إسواتيني','MDG':'مدغشقر','MUS':'موريشيوس','SYC':'سيشل','CPV':'الرأس الأخضر','GMB':'غامبيا','GIN':'غينيا','MLI':'مالي','NER':'النيجر','TCD':'تشاد','CAF':'أفريقيا الوسطى','COD':'الكونغو الديمقراطية','COG':'الكونغو','GAB':'الغابون','BEN':'بنين','TGO':'توغو','BFA':'بوركينا فاسو','SLE':'سيراليون','LBR':'ليبيريا','GNB':'غينيا بيساو','ERI':'إريتريا','SSD':'جنوب السودان','ESH':'الصحراء الغربية','AFG':'أفغانستان','PAK':'باكستان','BGD':'بنغلاديش','LKA':'سريلانكا','NPL':'نيبال','MYS':'ماليزيا','SGP':'سنغافورة','CHN':'الصين','KOR':'كوريا الجنوبية','VNM':'فيتنام','PHI':'الفلبين','UKR':'أوكرانيا','ROU':'رومانيا','BGR':'بلغاريا','SVK':'سلوفاكيا','SVN':'سلوفينيا','EST':'إستونيا','ISL':'آيسلندا','ARG':'الأرجنتين','PER':'بيرو','URY':'أوروغواي','ECU':'الإكوادور','VEN':'فنزويلا','BOL':'بوليفيا','PRY':'باراغواي','CRI':'كوستاريكا','PAN':'بنما','JAM':'جامايكا','CUB':'كوبا','DOM':'الدومينيكان','GTM':'غواتيمالا','HND':'هندوراس','SLV':'السلفادور','NIC':'نيكاراغوا','IRN':'إيران','KAZ':'كازاخستان','UZB':'أوزبكستان','AZE':'أذربيجان','GEO':'جورجيا','ARM':'أرمينيا','MNG':'منغوليا','MMR':'ميانمار','KHM':'كمبوديا','LAO':'لاوس','BRN':'بروناي','FJI':'فيجي','PNG':'بابوا غينيا الجديدة','HKG':'هونغ كونغ','MAC':'ماكاو','MLT':'مالطا','CYP':'قبرص','ALB':'ألبانيا','MKD':'مقدونيا الشمالية','BIH':'البوسنة والهرسك','MNE':'الجبل الأسود','MDA':'مولدوفا','BLR':'بيلاروس','XKX':'كوسوفو','GIB':'جبل طارق','AND':'أندورا','MCO':'موناكو','SMR':'سان مارينو','LIE':'ليختنشتاين','FRO':'جزر فارو','GRL':'غرينلاند','BMU':'برمودا','CYM':'جزر كايمان','ABW':'أروبا','CUW':'كوراساو','SXM':'سينت مارتن','BRB':'بربادوس','TTO':'ترينيداد وتوباغو','BHS':'الباهاما','BLZ':'بليز','GUY':'غيانا','SUR':'سورينام','HTI':'هايتي','PRI':'بورتوريكو','VIR':'جزر فيرجن الأمريكية','VGB':'جزر فيرجن البريطانية','TCA':'جزر توركس وكايكوس','MSR':'مونتسرات','AIA':'أنغيلا','ATG':'أنتيغوا وبربودا','DMA':'دومينيكا','GRD':'غرينادا','KNA':'سانت كيتس ونيفيس','LCA':'سانت لوسيا','VCT':'سانت فينسنت','BRB ':'بربادوس','IOT':'إقليم المحيط الهندي البريطاني','ATF':'الأراضي الفرنسية الجنوبية','SJM':'سفالبارد','ALA':'جزر آلاند','GGY':'غيرنزي','JEY':'جيرزي','IMN':'جزيرة مان','TLS':'تيمور الشرقية','SOL':'صوماليلاند'}
for iso,c in C.items():
    c['name_ar']=AR_NAMES.get(iso, c['name'])

def cnt(field=None):
    return collections.Counter(x[field] for x in TL if field)

by_spec=collections.Counter(x['spec'] for x in TL)
tl_by=collections.Counter(x['iso3'] for x in TL if x['iso3'])
omd_by=collections.Counter(x['iso3'] for x in OMD if x['iso3'])
tdc_by=collections.Counter(g.upper() for d in TDC for g in d['geos'])
wbt_by=collections.Counter(g.upper() for d in WBT for g in d['geos'])

rows=[]
for iso in set(list(tl_by)+list(omd_by)+list(tdc_by)+list(wbt_by)):
    c=C.get(iso)
    if not c: continue
    rows.append({'iso':iso,'en':c['name'],'ar':c['name_ar'],'arab':bool(c['arab']),'cont':c['continent'],
      'urb':c['urban_pop'],'pop':c['pop'],'gdp':c['gdp_pc'],'tl':tl_by[iso],'omd':omd_by[iso],'tdc':tdc_by[iso],'wbt':wbt_by[iso]})
rows.sort(key=lambda r:(-r['tl'],-r['tdc']))

# series
created=collections.Counter(d['created'][:7] for d in TDC if d['created'])
months=sorted(created)
monthly=[[m,created[m]] for m in months]
def years(field):
    cc=collections.Counter(d[field][:4] for d in TDC if d[field] and d[field][:4].isdigit() and 1990<=int(d[field][:4])<=2030)
    return [[int(y),cc[y]] for y in sorted(cc)]
eg_geos=[d for d in TDC if 'egy' in d['geos']]
eg_start=collections.Counter(d['t_start'][:4] for d in eg_geos if d['t_start'] and d['t_start'][:4].isdigit())
series={'tdc_monthly':monthly,'tdc_start':years('t_start'),'tdc_end':years('t_end'),
 'eg_start':[[int(y),eg_start[y]] for y in sorted(eg_start)],
 'cum':None}
cum=[];tot=0
for i,(m,v) in enumerate(monthly): tot+=v; cum.append([i,tot,m])
series['cum']=cum

fmt=collections.Counter(x for d in TDC for x in d['formats']).most_common(10)
freq=collections.Counter(d['frequency'] or 'null' for d in TDC).most_common()
lic=collections.Counter(d['license_title'] or 'null' for d in TDC).most_common(8)
cats=collections.Counter(d['category'] for d in TDC).most_common()
prov=collections.Counter(d['provider'] for d in TDC).most_common(8)
tl_lic=collections.Counter(('SPDX: '+x['spdx']) if x['spdx'] else ('terms recorded' if x['has_license'] else 'no licence recorded') for x in TL).most_common(8)
omd_ctry=collections.Counter(x['country_raw'] for x in OMD).most_common(10)

DATA={
 'gen':GEN.isoformat(),
 'catalogues':[
  {'id':'tl','en':'Transitland Atlas','ar':'أطلس Transitland','unit_en':'feed records','unit_ar':'سجل تغذية','n':len(TL),'url':'https://github.com/transitland/transitland-atlas','lic_en':'CC-BY 4.0 (Atlas repository)','lic_ar':'CC-BY 4.0 (مستودع الأطلس)','got':'2026-12-26'},
  {'id':'omd','en':'OpenMobilityData (archived)','ar':'OpenMobilityData (مؤرشف)','unit_en':'provider rows','unit_ar':'سطر مزوّد','n':len(OMD),'url':'https://web.archive.org/web/20251205174000/https://transitfeeds.com/feeds','lic_en':'not stated in listing','lic_ar':'غير مذكور في القائمة','got':'2026-12-26'},
  {'id':'tdc','en':'Transport Data Commons','ar':'Transport Data Commons','unit_en':'datasets','unit_ar':'مجموعة بيانات','n':len(TDC),'url':'https://portal.transport-data.org/','lic_en':'per dataset (see licence screen)','lic_ar':'بحسب كل مجموعة (انظر شاشة التراخيص)','got':'2026-12-26'},
  {'id':'wb','en':'World Bank listing on TDC','ar':'قائمة البنك الدولي في TDC','unit_en':'datasets','unit_ar':'مجموعة بيانات','n':len(WBT),'url':'https://portal.transport-data.org/','lic_en':'per dataset','lic_ar':'بحسب كل مجموعة','got':'2026-12-26'}],
 'specs':dict(by_spec),'cats':cats,'freq':freq,'formats':fmt,'lic':lic,'prov':prov,'tl_lic':tl_lic,'omd_ctry':omd_ctry,
 'rows':rows,'series':series,'analyses':AN['analyses'],'sims':AN['sims'],
 'headline':{'tl':len(TL),'omd':len(OMD),'tdc':len(TDC),'wbt':len(WBT),'eg_tl':tl_by['EGY'],'eg_omd':omd_by['EGY'],'eg_tdc':tdc_by['EGY'],'unres':sum(1 for x in TL if not x['iso3']),
   'arab_tl':sum(tl_by[i] for i in ARAB),'arab_tdc':sum(tdc_by[i] for i in ARAB),'omd_locs':len(set(x['loc_slug'] for x in OMD if x['loc_slug']))},
 'eg_urb':C['EGY']['urban_pop'],'eg_pop':C['EGY']['pop'],
 'sources':[
  {'en':'Transitland Atlas (Distributed Mobility Feed Registry)','ar':'أطلس Transitland (سجل التغذيات الموزّع)','url':'https://github.com/transitland/transitland-atlas','lic':'CC-BY 4.0 per repository README','got':'2026-12-26','what_en':'800 DMFR JSON files, 6,262 feed records, licence flags and download URLs.','what_ar':'800 ملف DMFR و6,262 سجل تغذية ووسوم ترخيص وروابط تنزيل.'},
  {'en':'OpenMobilityData / TransitFeeds (Wayback snapshot 2025-12-05)','ar':'OpenMobilityData / TransitFeeds (لقطة Wayback بتاريخ 2025-12-05)','url':'https://web.archive.org/web/20251205174000/https://transitfeeds.com/feeds','lic':'no licence stated on the listing pages','got':'2026-12-26','what_en':'35 archived listing pages, 854 providers with location strings; the live domain now redirects to mobilitydatabase.org.','what_ar':'35 صفحة قائمة مؤرشفة و854 مزوّداً بسلاسل مواقع؛ النطاق الحيّ يحوّل الآن إلى mobilitydatabase.org.'},
  {'en':'Transport Data Commons (portal + tRPC dataset search)','ar':'Transport Data Commons (البوابة + بحث tRPC)','url':'https://portal.transport-data.org/','lic':'per dataset','got':'2026-12-26','what_en':'1,533 dataset metadata records including geographies, licences, frequencies and resource formats.','what_ar':'1,533 سجل بيانات وصفية يشمل الجغرافيا والتراخيص والوتيرة وصيغ الموارد.'},
  {'en':'World Bank Indicators API','ar':'واجهة مؤشرات البنك الدولي','url':'https://api.worldbank.org/v2/','lic':'CC-BY 4.0 (World Bank Open Data terms)','got':'2026-12-26','what_en':'Population, urban population, GDP per capita, air passengers, urban growth, density; series through 2025, last updated 2026-12-16.','what_ar':'السكان وسكان الحضر ونصيب الفرد من الناتج والمسافرون جواً ونمو الحضر والكثافة؛ السلاسل حتى 2025 وآخر تحديث 2026-12-16.'},
  {'en':'Natural Earth 1:50m admin-0 countries','ar':'Natural Earth 1:50m حدود الدول','url':'https://www.naturalearthdata.com/','lic':'public domain','got':'2026-12-26','what_en':'Country polygons used only to decode geohash prefixes into countries at build time.','what_ar':'مضلعات الدول المستخدمة فقط لفكّ جيوهاش إلى دول وقت البناء.'}]}
import os
if os.path.exists('out/verify.json'):
    V=json.load(open('out/verify.json')); ST=json.load(open('out/selftest.json')) if os.path.exists('out/selftest.json') else None
    DATA['verify_en']=(f"Independent verification: {V['passed']} of {V['checks']} figures recomputed from the raw files by a separate script (sharing no code with the app) match what this page prints in headless Chrome; {V['failed']} mismatches. "
      f"Self-test: {ST['clicks'] if ST else 0} clicks across every screen, control and analysis in both languages with {len(ST['errors']) if ST else 0} JavaScript errors. Screenshots of every screen in both languages are in the screenshots folder. Checked at {V['checked_at']}.")
    DATA['verify_ar']=(f"التحقق المستقل: {V['passed']} من {V['checks']} قيمة أعاد سكربت منفصل (لا يشارك التطبيق أي كود) حسابها من الملفات الخام، وطابقت ما تطبعه هذه الصفحة في متصفح Chrome بلا واجهة؛ والفروق {V['failed']}. "
      f"الاختبار الذاتي: {ST['clicks'] if ST else 0} نقرة على كل الشاشات والأدوات والتحليلات باللغتين مع {len(ST['errors']) if ST else 0} خطأ جافاسكربت. صور كل شاشة باللغتين في مجلد screenshots. وقت الفحص {V['checked_at']}.")
json.dump(DATA,open('out/appdata.json','w'),ensure_ascii=False)
print('rows',len(rows),'data bytes',len(json.dumps(DATA,ensure_ascii=False)))

CSS = r"""
:root{--bg:#0f1720;--panel:#16222e;--panel2:#1d2c3a;--ink:#e8eef4;--dim:#9fb0c0;--line:#2a3c4d;--acc:#3fb6a8;--acc2:#e0a13c;--bad:#d8625a;--good:#4caf7d}
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:var(--bg);color:var(--ink);font-family:"Segoe UI",Roboto,Helvetica,Arial,sans-serif;line-height:1.55}
html[dir=rtl] body{font-family:"Segoe UI","Tahoma","Cairo",Arial,sans-serif}
header{position:sticky;top:0;z-index:20;background:#0b131a;border-bottom:1px solid var(--line);padding:10px 18px;display:flex;gap:14px;align-items:center;flex-wrap:wrap}
h1{font-size:17px;margin:0;font-weight:650}
.brand{display:flex;flex-direction:column;gap:2px}
.brand small{color:var(--dim);font-size:11.5px}
nav{display:flex;gap:6px;flex-wrap:wrap;margin-inline-start:auto}
nav button{background:var(--panel);color:var(--ink);border:1px solid var(--line);padding:7px 12px;border-radius:8px;cursor:pointer;font-size:13px}
nav button[aria-current=true]{background:var(--acc);color:#06110f;border-color:var(--acc);font-weight:650}
main{max-width:1180px;margin:0 auto;padding:18px}
section.screen{display:none}
section.screen.on{display:block}
h2{font-size:20px;margin:6px 0 4px}
h3{font-size:15.5px;margin:20px 0 8px;color:#cfe0ee}
p.lead{color:var(--dim);margin:0 0 14px;max-width:80ch}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px;margin:12px 0}
.card{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:14px}
.card .n{font-size:26px;font-weight:700;color:var(--acc)}
.card .l{color:var(--dim);font-size:12.5px}
.card .u{color:#7d8f9f;font-size:11.5px;margin-top:3px}
.panel{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:14px;margin:12px 0}
details.explain{background:var(--panel2);border:1px solid var(--line);border-radius:10px;padding:8px 12px;margin:10px 0;font-size:13px}
details.explain summary{cursor:pointer;color:var(--acc);font-weight:600;outline:none}
details.explain .ex{margin-top:8px;display:grid;gap:6px}
details.explain .ex b{color:#cfe0ee;font-weight:650}
details.explain .ex p{margin:0;color:#c7d5e1}
table{width:100%;border-collapse:collapse;font-size:13px}
th,td{padding:7px 8px;border-bottom:1px solid var(--line);text-align:start;vertical-align:top}
th{color:var(--dim);font-weight:600;font-size:12px;text-transform:none}
tr:hover td{background:#182634}
.num{font-variant-numeric:tabular-nums}
.chart{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:12px;margin:12px 0}
.chart svg{width:100%;height:auto;display:block}
.chart .cap{font-size:12.5px;color:var(--dim);margin-bottom:6px}
svg{direction:ltr}
svg text{fill:#c7d5e1;font-size:11px;direction:ltr}
svg .axis{stroke:#3a4d5f;stroke-width:1}
svg .grid{stroke:#233444;stroke-width:1}
.controls{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:10px 0}
.controls label{font-size:12.5px;color:var(--dim);display:flex;gap:6px;align-items:center}
select,input[type=search],input[type=number]{background:#0e1a24;color:var(--ink);border:1px solid var(--line);border-radius:8px;padding:6px 8px;font-size:13px}
input[type=range]{accent-color:var(--acc);width:190px}
button.act{background:var(--panel2);color:var(--ink);border:1px solid var(--line);border-radius:8px;padding:6px 10px;cursor:pointer;font-size:12.5px}
button.act:hover{border-color:var(--acc)}
.an{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:12px 14px;margin:10px 0}
.an .id{color:var(--acc2);font-weight:700;font-size:12px;letter-spacing:.4px}
.an h4{margin:2px 0 6px;font-size:15px}
.an .fig{font-size:22px;font-weight:700;color:var(--acc);margin:2px 0}
.an .meta{color:var(--dim);font-size:12px}
.an dl{margin:8px 0 0;display:grid;grid-template-columns:auto 1fr;gap:4px 10px;font-size:13px}
.an dt{color:#93a7b8;font-size:12px}
.an dd{margin:0}
.tag{display:inline-block;font-size:11px;padding:1px 7px;border-radius:999px;border:1px solid var(--line);color:var(--dim)}
.tag.m{color:#9fe3c8;border-color:#2f6b55;background:#122a22}
.tag.p{color:#f0cf9a;border-color:#6b552f;background:#2a2212}
.muted{color:var(--dim)}
.warn{background:#2a1a1a;border:1px solid #5b2f2c;border-radius:10px;padding:10px 12px;font-size:13px;color:#f2c9c5}
.ok{background:#122a22;border:1px solid #2f6b55;border-radius:10px;padding:10px 12px;font-size:13px;color:#bfe9d8}
footer{color:var(--dim);font-size:12px;text-align:center;padding:26px 10px 40px}
.kv{display:grid;grid-template-columns:auto 1fr;gap:4px 12px;font-size:13px}
.kv div:nth-child(odd){color:var(--dim)}
.simout{display:flex;gap:10px;flex-wrap:wrap;margin:8px 0}
.simout .box{background:var(--panel2);border:1px solid var(--line);border-radius:10px;padding:8px 10px;min-width:170px}
.simout .box .v{font-size:18px;font-weight:700}
.formula{background:#0e1a24;border:1px solid var(--line);border-radius:8px;padding:8px 10px;font-family:ui-monospace,Menlo,Consolas,monospace;font-size:12.5px;overflow-x:auto;direction:ltr;text-align:left}
html[dir=rtl] .formula{direction:ltr;text-align:left}
.two{display:grid;grid-template-columns:1fr 1fr;gap:14px}
@media(max-width:820px){.two{grid-template-columns:1fr}main{padding:12px}}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
"""

I18N = {
 'en':{'title':'Open transit-feed catalogues: analysis and simulation','sub':'Four catalogues compared, Egypt first, then the Arab region, then the world',
  'nav_overview':'Overview','nav_series':'Series','nav_comparison':'Comparison','nav_sim':'Simulation','nav_an':'Analyses','nav_analyses':'Analyses','nav_src':'Sources and method',
  'lang':'العربية','print':'Print / save PDF','figures':'figures','records':'records','of':'of','unit':'unit','year':'Year','place':'Place','indicator':'Indicator',
  'formula':'Formula with the numbers','assumption':'Assumption','conclusion':'Conclusion','measured':'measured','projected':'projected',
  'what':'What it measures','analogy':'Everyday analogy','where':'Where the numbers come from','why':'Why it matters',
  'explain':'Plain explanation','screen_explain':'What this screen shows','chart_explain':'About this chart','table_explain':'About this table','control_explain':'About these controls',
  'all':'All','section':'Section','search':'Search analyses','sort':'Sort','sort_id':'By number','sort_val':'By value',
  'cat':'Catalogue','no_results':'No analysis matches this filter.','target':'Target','reverse':'Reverse calculation','inputs':'Inputs','outputs':'Outputs',
  'sim_note':'Change the inputs; every output is recomputed from the same formulas printed below.','sim_explain':'What this simulation does','apply':'Apply','reset':'Reset',
  'loaded':'Loaded','analyses_count':'analyses','sims_count':'simulations','screens':'screens','checks':'verification checks',
  'catalogue':'Catalogue','feeds':'Feeds','datasets':'Datasets','providers':'Providers','countries':'Countries','urban':'Urban population (2025)','egypt':'Egypt',
  'license':'Licence','got':'Retrieved','source':'Source','open':'Open in new tab','plain_lang_note':'Country names are shown in Arabic where a recorded Arabic name exists; otherwise the official English name is used.',
  'defects':'Data problems this app reports','not_verified':'Not verified','country':'Country'},
 'ar':{'title':'كتالوجات تغذيات النقل المفتوحة: تحليل ومحاكاة','sub':'أربعة كتالوجات مقارنة، مصر أولاً ثم المنطقة العربية ثم العالم',
  'nav_overview':'نظرة عامة','nav_series':'السلاسل','nav_comparison':'المقارنة','nav_sim':'المحاكاة','nav_an':'التحليلات','nav_analyses':'التحليلات','nav_src':'المصادر والمنهج',
  'lang':'English','print':'طباعة / حفظ PDF','figures':'قيمة','records':'سجل','of':'من','unit':'الوحدة','year':'السنة','place':'المكان','indicator':'المؤشر',
  'formula':'المعادلة بالأرقام','assumption':'الافتراض','conclusion':'الاستنتاج','measured':'مقيس','projected':'متوقع',
  'what':'ما الذي يقيسه','analogy':'تشبيه من الحياة','where':'من أين جاءت الأرقام','why':'لماذا يهم',
  'explain':'شرح مبسّط','screen_explain':'ماذا تعرض هذه الشاشة','chart_explain':'عن هذا الرسم','table_explain':'عن هذا الجدول','control_explain':'عن هذه الأدوات',
  'all':'الكل','section':'القسم','search':'ابحث في التحليلات','sort':'الترتيب','sort_id':'حسب الرقم','sort_val':'حسب القيمة',
  'cat':'الكتالوج','no_results':'لا يوجد تحليل يطابق هذا التصفية.','target':'الهدف','reverse':'الحساب العكسي','inputs':'المدخلات','outputs':'المخرجات',
  'sim_note':'غيّر المدخلات؛ تُعاد كل المخرجات من المعادلات المطبوعة أدناه.','sim_explain':'ماذا تفعل هذه المحاكاة','apply':'تطبيق','reset':'إعادة ضبط',
  'loaded':'تم التحميل','analyses_count':'تحليلاً','sims_count':'محاكاة','screens':'شاشات','checks':'فحص تحقق',
  'catalogue':'الكتالوج','feeds':'تغذيات','datasets':'مجموعات','providers':'مزوّدون','countries':'دول','urban':'سكان الحضر (2025)','egypt':'مصر',
  'license':'الترخيص','got':'تاريخ السحب','source':'المصدر','open':'فتح في تبويب جديد','plain_lang_note':'تُعرض أسماء الدول بالعربية حيث يوجد اسم عربي مسجّل، وإلا يُستخدم الاسم الرسمي بالإنجليزية.',
  'defects':'مشكلات البيانات التي يعرضها التطبيق','not_verified':'غير محقّق','country':'الدولة'}
}

JS_CORE = r"""
const DATA=window.__DATA__;
const I18N=window.__I18N__;
const LS='opentransit.lang';
let S={lang:'ar',screen:'overview',anSec:'all',anCat:'all',anQ:'',anSort:'id',sim:{}};
function t(k){return (I18N[S.lang]&&I18N[S.lang][k])||I18N.en[k]||k}
function nf(n,d){ if(n===null||n===undefined||isNaN(n)) return '—';
  const dec=(d===undefined)?0:d; return Number(n).toLocaleString('en-US',{minimumFractionDigits:dec,maximumFractionDigits:dec}); }
function bidi(s){ if(S.lang!=='ar') return s; return String(s).replace(/([A-Za-z0-9][A-Za-z0-9_\[\]()=×\/\.,%+\-]*)/g,'\u2066$1\u2069'); }
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))}
function L(o){return S.lang==='ar'?o.ar:o.en}
function cname(r){return S.lang==='ar'?r.ar:r.en}
function ex(title,what,analogy,where,why){
 return '<details class="explain" data-testid="explain"><summary>'+esc(t('explain'))+' · '+esc(title)+'</summary><div class="ex">'+
 '<p><b>'+esc(t('what'))+':</b> '+esc(what)+'</p>'+
 '<p><b>'+esc(t('analogy'))+':</b> '+esc(analogy)+'</p>'+
 '<p><b>'+esc(t('where'))+':</b> '+esc(where)+'</p>'+
 '<p><b>'+esc(t('why'))+':</b> '+esc(why)+'</p></div></details>';
}
function svgOpen(w,h){return '<svg viewBox="0 0 '+w+' '+h+'" role="img" preserveAspectRatio="xMidYMid meet">'}
function hbar(items,w,h,unit){
 w=w||760;h=h||Math.max(90,items.length*24+16);
 const max=Math.max.apply(null,items.map(d=>d[1]).concat([1]));
 let s=svgOpen(w,h), pad=8, lab=230, bw=w-lab-70;
 items.forEach((d,i)=>{const y=pad+i*24, len=Math.max(2,(d[1]/max)*bw);
  s+='<text x="'+(lab-8)+'" y="'+(y+15)+'" text-anchor="end">'+esc(d[0])+'</text>';
  s+='<rect x="'+lab+'" y="'+(y+3)+'" width="'+len+'" height="15" rx="3" fill="'+(d[2]||'#3fb6a8')+'"></rect>';
  s+='<text x="'+(lab+len+6)+'" y="'+(y+15)+'">'+nf(d[1])+'</text>';});
 return s+'</svg>';
}
function vbar(items,w,h,unit){
 w=w||760;h=h||260; const max=Math.max.apply(null,items.map(d=>d[1]).concat([1]));
 const pad=40, bw=(w-pad*2)/Math.max(1,items.length);
 let s=svgOpen(w,h);
 s+='<line class="axis" x1="'+pad+'" y1="'+(h-28)+'" x2="'+(w-8)+'" y2="'+(h-28)+'"></line>';
 items.forEach((d,i)=>{const bh=Math.max(1,(d[1]/max)*(h-70)); const x=pad+i*bw+2;
  s+='<rect x="'+x+'" y="'+(h-28-bh)+'" width="'+Math.max(2,bw-6)+'" height="'+bh+'" rx="2" fill="'+(d[2]||'#3fb6a8')+'"></rect>';
  if(items.length<=16||i%Math.ceil(items.length/16)===0) s+='<text x="'+(x+bw/2)+'" y="'+(h-12)+'" text-anchor="middle">'+esc(d[0])+'</text>';
  if(items.length<=16) s+='<text x="'+(x+bw/2)+'" y="'+(h-34-bh)+'" text-anchor="middle">'+nf(d[1])+'</text>';});
 return s+'</svg>';
}
function line(points,w,h,opts){
 w=w||760;h=h||260;opts=opts||{}; const pad=44;
 const xs=points.map(p=>Number(p[0])), ys=points.map(p=>Number(p[1]));
 points=points.map(p=>[Number(p[0]),Number(p[1]),p[2]]);
 const x0=Math.min.apply(null,xs), x1=Math.max.apply(null,xs), ymax=Math.max.apply(null,ys.concat([1]));
 const X=v=>pad+((v-x0)/Math.max(1,(x1-x0)))*(w-pad-16), Y=v=>h-30-((v/ymax)*(h-60));
 let s=svgOpen(w,h);
 for(let g=0;g<=3;g++){const y=h-30-(g/3)*(h-60); s+='<line class="grid" x1="'+pad+'" y1="'+y+'" x2="'+(w-16)+'" y2="'+y+'"></line>';
   s+='<text x="'+(pad-6)+'" y="'+(y+4)+'" text-anchor="end">'+nf(Math.round(ymax*g/3))+'</text>';}
 s+='<line class="axis" x1="'+pad+'" y1="'+(h-30)+'" x2="'+(w-16)+'" y2="'+(h-30)+'"></line>';
 const path=points.map((p,i)=>(i?'L':'M')+X(p[0]).toFixed(1)+' '+Y(p[1]).toFixed(1)).join(' ');
 s+='<path d="'+path+'" fill="none" stroke="#3fb6a8" stroke-width="2"></path>';
 points.forEach(p=>{s+='<circle cx="'+X(p[0]).toFixed(1)+'" cy="'+Y(p[1]).toFixed(1)+'" r="2.5" fill="#e0a13c"></circle>'});
 const step=Math.ceil(points.length/8);
 points.forEach((p,i)=>{ if(i%step===0) s+='<text x="'+X(p[0]).toFixed(1)+'" y="'+(h-14)+'" text-anchor="middle">'+esc(String(p[0]))+'</text>';});
 return s+'</svg>';
}
function scatter(points,w,h){
 w=w||760;h=h||300; const pad=52;
 const xs=points.map(p=>Math.log10(Math.max(1000,p[2]))), ys=points.map(p=>Math.log10(Math.max(0.5,p[1])));
 const x0=Math.min.apply(null,xs),x1=Math.max.apply(null,xs),y0=Math.min.apply(null,ys),y1=Math.max.apply(null,ys);
 const X=v=>pad+((v-x0)/Math.max(.01,x1-x0))*(w-pad-20), Y=v=>h-34-((v-y0)/Math.max(.01,y1-y0))*(h-64);
 let s=svgOpen(w,h);
 s+='<line class="axis" x1="'+pad+'" y1="'+(h-34)+'" x2="'+(w-20)+'" y2="'+(h-34)+'"></line>';
 s+='<line class="axis" x1="'+pad+'" y1="10" x2="'+pad+'" y2="'+(h-34)+'"></line>';
 points.forEach(p=>{const x=X(Math.log10(Math.max(1000,p[2]))),y=Y(Math.log10(Math.max(0.5,p[1])));
  s+='<circle cx="'+x.toFixed(1)+'" cy="'+y.toFixed(1)+'" r="'+(p[3]?5:3)+'" fill="'+(p[3]?'#e0a13c':'#3fb6a8')+'" opacity="0.85"><title>'+esc(p[0])+': '+nf(p[1])+' feeds, '+nf(p[2])+' urban</title></circle>';
  if(p[3]) s+='<text x="'+(x+7).toFixed(1)+'" y="'+(y+4).toFixed(1)+'">'+esc(p[0])+'</text>';});
 s+='<text x="'+(w/2)+'" y="'+(h-8)+'" text-anchor="middle">'+esc('urban population (log)')+'</text>';
 return s+'</svg>';
}
function go(screen){
 S.screen=screen;
 document.querySelectorAll('section.screen').forEach(el=>el.classList.toggle('on',el.id==='s-'+screen));
 document.querySelectorAll('nav button').forEach(b=>b.setAttribute('aria-current',b.dataset.screen===screen?'true':'false'));
 window.scrollTo(0,0);
}
function applyLang(lang,save){
 S.lang=lang; document.documentElement.lang=lang; document.documentElement.dir=(lang==='ar'?'rtl':'ltr');
 if(save) try{localStorage.setItem(LS,lang)}catch(e){}
 renderAll();
}
"""

JS_RENDER = r"""
function card(n,label,unit,figid){
 return '<div class="card"><div class="n" data-fig="'+figid+'">'+nf(n)+'</div><div class="l">'+esc(label)+'</div>'+(unit?'<div class="u">'+esc(unit)+'</div>':'')+'</div>';
}
function renderOverview(){
 const H=DATA.headline, ar=S.lang==='ar';
 let h='<h2>'+esc(t('nav_overview'))+'</h2><p class="lead">'+esc(t('sub'))+'</p>';
 h+=ex(t('screen_explain'),
  ar?'تعرض هذه الشاشة حجم كل كتالوج وعدد السجلات المصرية والعربية فيه، ثم مشكلات البيانات المكتشفة.':'This screen shows each catalogue\'s size, the Egyptian and Arab counts inside it, and the data problems found.',
  ar?'مثل أربع مكتبات: واحدة تسرد جداول الحافلات، وواحدة أُغلقت، واثنتان تسردان ملفات إحصائية. العدّ يخبرك بحجم الرف لا بجودة الكتاب.':'Like four libraries: one lists bus timetables, one has closed, two list statistics files. The count tells you the shelf size, not the quality of the book.',
  ar?'من الأطلس المفتوح لـTransitland، ولقطة Wayback لـOpenMobilityData، وواجهة TDC، ومؤشرات البنك الدولي.':'From the open Transitland Atlas, the Wayback snapshot of OpenMobilityData, the TDC API and World Bank indicators.',
  ar?'لأن أول سؤال يواجه من يريد بناء تطبيق نقل هو: أين البيانات، وكم منها، وأيها يمكن استخدامه.':'Because the first question for anyone building a transit app is where the data is, how much exists, and what may be reused.');
 h+='<div class="cards">'+card(H.tl,ar?'سجلات التغذية في Transitland':'Transitland feed records',ar?'تغذية':'feeds','H-TL')
  +card(H.omd,ar?'مزوّدو OpenMobilityData (مؤرشف)':'OpenMobilityData providers (archived)',ar?'مزوّد':'providers','H-OMD')
  +card(H.tdc,ar?'مجموعات Transport Data Commons':'Transport Data Commons datasets',ar?'مجموعة':'datasets','H-TDC')
  +card(H.wbt,ar?'مجموعات البنك الدولي داخل TDC':'World Bank datasets inside TDC',ar?'مجموعة':'datasets','H-WBT')
  +card(H.eg_tl,ar?'تغذيات مصر في Transitland':'Egypt feeds in Transitland',ar?'تغذية':'feeds','H-EG-TL')
  +card(H.eg_tdc,ar?'مجموعات TDC التي تسمّي مصر':'TDC datasets naming Egypt',ar?'مجموعة':'datasets','H-EG-TDC')
  +card(H.arab_tl,ar?'تغذيات في الدول العربية':'Feeds in Arab states',ar?'تغذية':'feeds','H-ARAB-TL')
  +card(H.unres,ar?'تغذية لم تُحدَّد دولتها':'Feeds with no established country',ar?'تغذية':'feeds','H-UNRES')+'</div>';
 h+='<div class="chart"><div class="cap">'+esc(ar?'حجم كل كتالوج بوحدته':'Size of each catalogue in its own unit')+'</div>'+
   hbar([[ar?'Transitland (تغذية)':'Transitland (feeds)',H.tl],[ar?'OpenMobilityData (مزوّد)':'OpenMobilityData (providers)',H.omd],[ar?'TDC (مجموعة)':'TDC (datasets)',H.tdc],[ar?'البنك الدولي في TDC':'World Bank in TDC',H.wbt]],760,140)+
   ex(t('chart_explain'),ar?'أعمدة تقارن أعداد السجلات، كل كتالوج بوحدته.':'Bars comparing record counts, each catalogue in its own unit.',
   ar?'كأنك تقارن عدد الكتب في مكتبة بعدد المجلدات في أرشيف: الرقم يخبرك بالحجم لا بالمحتوى.':'Like comparing books in a library with folders in an archive: the number tells you size, not content.',
   ar?'الأعداد من الملفات الخام المسحوبة في 26 ديسمبر 2026.':'The counts come from the raw files fetched on 26 December 2026.',
   ar?'لأن مقارنة الأعداد بلا وحدة مشتركة مضللة، فالتطبيق يعرضها منفصلة ثم يقارن الأبعاد المشتركة في شاشة المقارنة.':'Because comparing counts with no shared unit misleads, so they are shown separately and compared on shared dimensions instead.')+'</div>';
 h+='<div class="chart"><div class="cap">'+esc(ar?'مزيج مواصفات Transitland':'Transitland spec mix')+'</div>'+
   vbar([['GTFS',DATA.specs.gtfs||0],['GBFS',DATA.specs.gbfs||0],['GTFS-RT',DATA.specs['gtfs-rt']||0]],760,240)+
   ex(t('chart_explain'),ar?'عدد السجلات بحسب المواصفة: جداول ثابتة، ودراجات مشتركة، وزمن حقيقي.':'Record counts by specification: static schedules, shared bikes, real time.',
   ar?'مثل ثلاث علب أدوات: جدول الرحلة، وموقع الدراجة، وتحديث التأخير.':'Like three toolboxes: the timetable, the bike location, the delay update.',
   ar?'حقل spec في كل سجل DMFR.':'The spec field of each DMFR record.',ar?'لأن GBFS ليس نقلًا عامًا مجدولًا، وخلطه بعدد التغذيات يجمّل الصورة.':'Because GBFS is not scheduled public transport, and mixing it into feed counts flatters the picture.')+'</div>';
 const eg=[['EG-TL',ar?'تغذيات Transitland':'Transitland feeds',H.eg_tl],['EG-OMD',ar?'مزوّدو OpenMobilityData':'OpenMobilityData providers',H.eg_omd],['EG-TDC',ar?'مجموعات TDC':'TDC datasets',H.eg_tdc],['EG-WBT',ar?'مجموعات البنك الدولي':'World Bank datasets',DATA.rows.filter(r=>r.iso==='EGY').map(r=>r.wbt)[0]||0]];
 h+='<h3>'+esc(t('egypt'))+'</h3><div class="panel"><table data-testid="tbl-egypt"><thead><tr><th>'+esc(t('catalogue'))+'</th><th>'+esc(t('records'))+'</th></tr></thead><tbody>'+
  eg.map(r=>'<tr><td>'+esc(r[1])+'</td><td class="num" data-fig="'+r[0]+'">'+nf(r[2])+'</td></tr>').join('')+'</tbody></table>'+
  ex(t('table_explain'),ar?'سجلات مصر في كل كتالوج.':'Egypt\'s records in each catalogue.',
   ar?'مثل أربع دفاتر: واحد فيه جدول مترو، وواحد فارغ تماماً، واثنان فيهما ملفات إحصائية.':'Like four notebooks: one holds a metro timetable, one is empty, two hold statistics files.',
   ar?'عدّ السجلات التي تحمل رمز EGY أو تسمّي مصر.':'Counting records tagged EGY or naming Egypt.',
   ar?'لأن صفر OpenMobilityData عن مصر حقيقة يجب قولها لا تجميلها.':'Because OpenMobilityData\'s zero for Egypt is a fact to state, not to decorate.')+'</div>';
 const defs=[
  [ar?'لقطة OpenMobilityData تحمل 854 مزوّداً بينما صفحتها الأولى تقول 1,327، والنطاق يحوّل الآن إلى Mobility Database بعد إهماله في ديسمبر 2025.':'The OpenMobilityData snapshot lists 854 providers while its homepage claimed 1,327, and the domain now redirects to Mobility Database after being deprecated in December 2025.'],
  [ar?'تغذيات Transitland ذات معرّف جيوهاش من حرف أو حرفين (120 تغذية) تُحدَّد خطأً بمئات الكيلومترات؛ أوقفنا استخدام الجيوهاش تحت ثلاثة أحرف.':'Transitland feeds whose Onestop ID geohash has one or two characters (120 feeds) are placed hundreds of kilometres off; geohash is not used below three characters.',
   ],
  [ar?'2,696 تغذية في Transitland (43%) لا يمكن تحديد دولتها من البيانات المفتوحة، فكل عدّ قطري منها حد أدنى.':'2,696 Transitland feeds (43%) cannot be placed in a country from open data, so every country count from that catalogue is a lower bound.'],
  [ar?'971 مجموعة في TDC بترخيص «غير محدّد» و190 بلا حقل ترخيص أصلاً، فلا يمكن استخدامها في منتج منشور دون إذن.':'971 TDC datasets say "License Not Specified" and 190 have no licence field at all, so they cannot be used in a published product without permission.']];
 h+='<h3>'+esc(t('defects'))+'</h3>'+defs.map(d=>'<div class="warn" data-testid="defect">'+esc(d[0])+'</div>').join('');
 document.getElementById('s-overview').innerHTML=h;
}
function renderSeries(){
 const ar=S.lang==='ar';
 let h='<h2>'+esc(t('nav_series'))+'</h2><p class="lead">'+esc(ar?'ما تحكيه التواريخ في البيانات الوصفية عن عمر الكتالوج وتغطيته.':'What the metadata dates say about the catalogue\'s age and coverage.')+'</p>';
 h+=ex(t('screen_explain'),ar?'تعرض هذه الشاشة سلاسل زمنية مبنية على تواريخ الإنشاء وتواريخ التغطية في TDC.':'This screen shows time series built from creation dates and coverage dates in TDC.',
  ar?'مثل سجل دخول الكتب إلى المكتبة: متى وصل كل كتاب، وأي سنوات يغطيها.':'Like a library accession log: when each book arrived and which years it covers.',
  ar?'حقل metadata_created وتاريخا temporal_coverage_start/end لكل مجموعة.':'metadata_created and the temporal_coverage_start/end fields of each dataset.',
  ar?'لأن الكتالوج الذي ينمو بسرعة قد يكون أقدم في التغطية، والعكس.':'Because a fast-growing catalogue can be older in coverage, and the reverse.');
 h+='<div class="chart"><div class="cap">'+esc(ar?'العدد التراكمي لمجموعات TDC بحسب شهر الإضافة':'Cumulative TDC datasets by month added')+'</div>'+line(DATA.series.cum,760,260)+
  ex(t('chart_explain'),ar?'خط تراكمي يبدأ من أول شهر سُجّلت فيه مجموعة حتى ديسمبر 2026.':'A cumulative line from the first month a dataset was recorded to December 2026.',
  ar?'مثل عدّاد يرتفع كل شهر بعدد الواصلين.':'Like a counter that rises each month by the number of arrivals.',
  ar?'metadata_created لكل مجموعة من 1,533 مجموعة.':'metadata_created for each of the 1,533 datasets.',ar?'لأن نمو الكتالوج يفسّر لماذا تختلف أرقام التقارير القديمة عن الحالية.':'Because catalogue growth explains why older reports disagree with current numbers.')+'</div>';
 h+='<div class="chart"><div class="cap">'+esc(ar?'مجموعات TDC بحسب سنة بداية التغطية':'TDC datasets by coverage start year')+'</div>'+vbar(DATA.series.tdc_start.map(d=>[d[0],d[1]]),760,240)+
  ex(t('chart_explain'),ar?'عدد المجموعات التي تبدأ تغطيتها في كل سنة.':'How many datasets start their coverage in each year.',
  ar?'مثل خريطة زمنية تبيّن أي عقود تحظى بأكثر توثيق.':'Like a timeline map showing which decades get the most documentation.',
  ar?'temporal_coverage_start لكل مجموعة.':'temporal_coverage_start of each dataset.',ar?'لأن نقص التسعينيات مثلاً يعني أن أي مقارنة طويلة الأمد ستكون ناقصة.':'Because a thin 1990s, for instance, means any long-run comparison will be thin.')+'</div>';
 h+='<div class="chart"><div class="cap">'+esc(ar?'مجموعات TDC بحسب سنة نهاية التغطية':'TDC datasets by coverage end year')+'</div>'+vbar(DATA.series.tdc_end.map(d=>[d[0],d[1]]),760,240)+
  ex(t('chart_explain'),ar?'عدد المجموعات التي تنتهي تغطيتها في كل سنة: قياس تقادم البيانات.':'Datasets ending their coverage in each year: a measure of staleness.',
  ar?'مثل تاريخ انتهاء صلاحية على علبة: بعدها لا تعتمد على المحتوى.':'Like a best-before date on a box: after it you do not rely on the content.',
  ar?'temporal_coverage_end لكل مجموعة.':'temporal_coverage_end of each dataset.',ar?'لأن مجموعة تنتهي في 2015 لا تصلح لتخطيط 2026.':'Because a dataset ending in 2015 is no basis for 2026 planning.')+'</div>';
 h+='<div class="chart"><div class="cap">'+esc(ar?'مجموعات مصر بحسب سنة بداية التغطية':'Egypt datasets by coverage start year')+'</div>'+vbar(DATA.series.eg_start,760,220)+
  ex(t('chart_explain'),ar?'تغطية مصر الزمنية داخل TDC.':'Egypt\'s temporal coverage inside TDC.',
  ar?'مثل عدّاد يبيّن منذ أي سنة توجد بيانات مصرية.':'Like a counter showing from which year Egyptian data exists.',
  ar?'temporal_coverage_start للمجموعات التي تسمّي مصر.':'temporal_coverage_start for datasets naming Egypt.',ar?'لأنه يحدّد إلى أي مدى يمكن الرجوع بالتحليل المصري.':'Because it sets how far back Egyptian analysis can go.')+'</div>';
 document.getElementById('s-series').innerHTML=h;
}
"""

JS_CMP = r"""
function renderComparison(){
 const ar=S.lang==='ar', H=DATA.headline;
 let h='<h2>'+esc(t('nav_comparison'))+'</h2><p class="lead">'+esc(ar?'الكتالوجات على الأبعاد المشتركة نفسها: ماذا يفهرس كل منها، وكيف يغطي مصر والعالم العربي.':'The catalogues on the same shared dimensions: what each indexes, and how it covers Egypt and the Arab region.')+'</p>';
 h+=ex(t('screen_explain'),ar?'جدول مقارنة بين الكتالوجات، ثم جدول قطري قابل للتصفية، ثم رسم انتشار.':'A catalogue comparison table, then a filterable country table, then a scatter plot.',
  ar?'مثل مقارنة أربع قوائم هاتف: أيها فيه أرقام الجيران، وأيها يعرف المدينة فقط.':'Like comparing four phone books: which has the neighbours\' numbers, which knows only the city.',
  ar?'كل خلية محسوبة من الملفات الخام؛ الخلايا الفارغة تعني «لا يوجد هذا الحقل» لا «صفر».':'Every cell is computed from the raw files; an empty cell means the field does not exist, not zero.',
  ar?'لأن السؤال العملي ليس أي كتالوج أكبر، بل أيها يصلح لمصر وللمنطقة العربية.':'Because the practical question is not which catalogue is biggest, but which serves Egypt and the Arab region.');
 const mx=[['MX-TL','Transitland','feed records',H.tl,ar?'نعم: 3,566 من 6,262':'yes: 3,566 of 6,262',ar?'وسوم إعادة استخدام + SPDX':'reuse flags + SPDX',ar?'spec (GTFS/GBFS/RT)':'spec (GTFS/GBFS/RT)',ar?'روابط تاريخية فقط':'historic URLs only',H.eg_tl],
  ['MX-OMD','OpenMobilityData','provider rows',H.omd,ar?'نعم: 626 موقعاً':'yes: 626 locations',ar?'لا يوجد حقل ترخيص':'no licence field',ar?'لا يوجد حقل صيغة':'no format field',ar?'لقطة مجمّدة 2025-12-05':'frozen 2025-12-05',H.eg_omd],
  ['MX-TDC','Transport Data Commons','datasets',H.tdc,ar?'نعم: قوائم ISO3':'yes: ISO3 lists',ar?'معرّف ترخيص لكل مجموعة':'licence id per dataset',ar?'صيغ الموارد':'resource formats',ar?'وتيرة تحديث + تواريخ':'update frequency + dates',H.eg_tdc],
  ['MX-WBT','World Bank in TDC','datasets',H.wbt,ar?'نعم: قوائم ISO3':'yes: ISO3 lists',ar?'معرّف ترخيص لكل مجموعة':'licence id per dataset',ar?'صيغ الموارد':'resource formats',ar?'وتيرة تحديث + تواريخ':'update frequency + dates',DATA.rows.filter(r=>r.iso==='EGY').map(r=>r.wbt)[0]||0]];
 h+='<div class="panel"><table data-testid="tbl-matrix"><thead><tr><th>'+esc(t('catalogue'))+'</th><th>'+esc(t('records'))+'</th><th>'+esc(ar?'بُعد جغرافي':'Geography')+'</th><th>'+esc(t('license'))+'</th><th>'+esc(ar?'الصيغة':'Format')+'</th><th>'+esc(ar?'التحديث':'Freshness')+'</th><th>'+esc(ar?'سجلات مصر':'Egypt rows')+'</th></tr></thead><tbody>'+
  mx.map(r=>'<tr><td>'+esc(r[1])+'</td><td class="num" data-fig="'+r[0]+'">'+nf(r[3])+'</td><td>'+esc(r[4])+'</td><td>'+esc(r[5])+'</td><td>'+esc(r[6])+'</td><td>'+esc(r[7])+'</td><td class="num">'+nf(r[8])+'</td></tr>').join('')+'</tbody></table>'+
  ex(t('table_explain'),ar?'أربعة كتالوجات على الأبعاد نفسها: الحجم، والجغرافيا، والترخيص، والصيغة، والتحديث، ومصر.':'Four catalogues on the same dimensions: size, geography, licence, format, freshness, Egypt.',
  ar?'مثل بطاقة تعريف لكل كتالوج: ماذا يحمل، ومن يسمح له بالاستخدام، ومتى حُدِّث.':'Like an ID card for each catalogue: what it holds, who may use it, when it was refreshed.',
  ar?'الحجم من عدّ السجلات، والجغرافيا من قواعد التحديد الموضّحة في شاشة المصادر، والترخيص من حقل الترخيص.':'Size from record counts, geography from the attribution rules on the sources screen, licence from the licence field.',
  ar?'لأن الكتالوج الأكبر قد يكون الأضعف في الترخيص أو الجغرافيا.':'Because the biggest catalogue can be the weakest on licence or geography.');
 h+='<h3>'+esc(t('countries'))+'</h3><div class="controls">'+
  '<label>'+esc(ar?'النطاق':'Scope')+' <select data-testid="sel-scope"><option value="all">'+esc(t('all'))+'</option><option value="arab">'+esc(ar?'الدول العربية':'Arab states')+'</option><option value="africa">'+esc(ar?'أفريقيا':'Africa')+'</option><option value="top">'+esc(ar?'أعلى 25 تغذية':'Top 25 by feeds')+'</option></select></label>'+
  '<label>'+esc(t('sort'))+' <select data-testid="sel-sort"><option value="tl">'+esc(ar?'تغذيات':'Feeds')+'</option><option value="tdc">'+esc(ar?'مجموعات':'Datasets')+'</option><option value="ratio">'+esc(ar?'تغذية لكل مليون حضري':'Feeds per million urban')+'</option></select></label>'+
  '<button class="act" data-testid="btn-egypt" id="btn-egypt">'+esc(ar?'اقفز إلى مصر':'Jump to Egypt')+'</button>'+
  '</div>'+ex(t('control_explain'),ar?'أدوات تصفية الجدول القطري: النطاق والترتيب وزر الانتقال إلى مصر.':'Controls for the country table: scope, sort and a jump to Egypt.',
  ar?'مثل مصفاة في المطبخ: تُبقي ما تريد وتُخفي الباقي دون تغيير البيانات.':'Like a kitchen sieve: it keeps what you want and hides the rest without changing the data.',
  ar?'كل الصفوف محسوبة مسبقاً في التطبيق من الملفات الخام.':'All rows are precomputed in the app from the raw files.',
  ar?'لأن مصر والمنطقة العربية أولوية الطلب، ويجب الوصول إليهما بنقرة.':'Because Egypt and the Arab region are the stated priority and must be one click away.');
 h+='<div class="panel"><table data-testid="tbl-countries"><thead><tr><th>'+esc(t('country'))+'</th><th>TL</th><th>OMD</th><th>TDC</th><th>WB</th><th>'+esc(t('urban'))+'</th><th>'+esc(ar?'تغذية/مليون حضري':'Feeds per million urban')+'</th></tr></thead><tbody id="tb-countries"></tbody></table>'+
  ex(t('table_explain'),ar?'جدول قطري: سجلات كل كتالوج، وسكان الحضر، وكثافة التغذيات.':'Country table: records per catalogue, urban population and feed intensity.',
  ar?'مثل ميزان: كل صف دولة، وكل عمود كفة.':'Like a balance: each row a country, each column a pan.',
  ar?'السجلات من الكتالوجات، وسكان الحضر من البنك الدولي 2025.':'Records from the catalogues, urban population from the World Bank 2025.',
  ar?'لأن العدد المطلق يخفي أن دولة صغيرة قد تكون أكثف تغطية من كبيرة.':'Because absolute counts hide that a small country can be more densely covered than a large one.');
 h+='<div class="chart"><div class="cap">'+esc(ar?'التغذيات مقابل سكان الحضر (مقياس لوغاريتمي)':'Feeds against urban population (log scale)')+'</div>'+
  scatter(DATA.rows.filter(r=>r.urb&&r.urb>0&&r.tl>0).map(r=>[S.lang==='ar'?r.ar:r.en,r.tl,r.urb,r.iso==='EGY']),760,320)+
  ex(t('chart_explain'),ar?'كل نقطة دولة: الأفقي سكان الحضر (لوغاريتمي)، والرأسي عدد التغذيات، والنقطة البرتقالية مصر.':'Each dot is a country: urban population on a log x-axis, feeds on y; Egypt is orange.',
  ar?'مثل ميزان قوة بين حجم السوق وعدد الجداول المتاحة.':'Like a balance between market size and the number of timetables available.',
  ar?'عدد التغذيات المحدّدة لكل دولة وسكان الحضر 2025.':'Resolved feeds per country and 2025 urban population.',
  ar?'لأنه يبيّن فوراً أين تكون التغذية أقل من حجم السوق.':'Because it shows at a glance where feeds lag behind market size.')+'</div>';
 h+='<div class="chart"><div class="cap">'+esc(ar?'تراخيص TDC':'TDC licences')+'</div>'+hbar(DATA.lic.map(d=>[d[0],d[1]]),760,190)+
  ex(t('chart_explain'),ar?'توزيع أسماء التراخيص كما تخزّنها TDC.':'Distribution of licence names as TDC stores them.',
  ar?'مثل ملصقات على العلب: بعضها يقول «مفتوح للجميع» وبعضها لا يقول شيئاً.':'Like labels on boxes: some say open to all, some say nothing.',
  ar?'license_title لكل مجموعة.':'license_title of each dataset.',ar?'لأن «غير محدّد» تعني عملياً غير قابل للاستخدام بلا إذن.':'Because "not specified" practically means unusable without permission.')+'</div>';
 h+='<div class="chart"><div class="cap">'+esc(ar?'وتيرة التحديث في TDC':'Update frequency in TDC')+'</div>'+hbar(DATA.freq.map(d=>[d[0],d[1]]),760,190)+
  ex(t('chart_explain'),ar?'كيف تصف المجموعات وتيرة تحديثها.':'How datasets describe their refresh cadence.',
  ar?'مثل موعد صيانة: بعضه شهري، وبعضه «عند الحاجة».':'Like a service schedule: some monthly, some "when needed".',
  ar?'حقل frequency.':'The frequency field.',ar?'لأن «غير مخطط» و«عند الحاجة» لا يصلحان لمنتج حيّ.':'Because "not planned" and "as needed" cannot support a live product.')+'</div>';
 document.getElementById('s-comparison').innerHTML=h;
 fillCountries();
 document.querySelector('[data-testid=sel-scope]').addEventListener('change',fillCountries);
 document.querySelector('[data-testid=sel-sort]').addEventListener('change',fillCountries);
 document.getElementById('btn-egypt').addEventListener('click',function(){
   const sel=document.querySelector('[data-testid=sel-scope]'); sel.value='all'; fillCountries();
   const row=document.querySelector('[data-iso=EGY]'); if(row){row.scrollIntoView({block:'center'}); row.classList.add('hl');}
 });
}
function fillCountries(){
 const scope=document.querySelector('[data-testid=sel-scope]').value;
 const sort=document.querySelector('[data-testid=sel-sort]').value;
 let rows=DATA.rows.slice();
 if(scope==='arab') rows=rows.filter(r=>r.arab);
 else if(scope==='africa') rows=rows.filter(r=>r.cont==='Africa');
 else if(scope==='top') rows=rows.slice(0,25);
 const ratio=r=>(r.urb&&r.urb>0)?r.tl/(r.urb/1e6):-1;
 if(sort==='tdc') rows.sort((a,b)=>b.tdc-a.tdc||b.tl-a.tl);
 else if(sort==='ratio') rows.sort((a,b)=>ratio(b)-ratio(a));
 else rows.sort((a,b)=>b.tl-a.tl||b.tdc-a.tdc);
 const body=rows.slice(0,120).map(r=>'<tr data-iso="'+r.iso+'"><td>'+esc(cname(r))+' <span class="muted">'+r.iso+'</span></td><td class="num">'+nf(r.tl)+'</td><td class="num">'+nf(r.omd)+'</td><td class="num">'+nf(r.tdc)+'</td><td class="num">'+nf(r.wbt)+'</td><td class="num">'+(r.urb?nf(r.urb):'—')+'</td><td class="num">'+(ratio(r)>=0?nf(ratio(r),3):'—')+'</td></tr>').join('');
 document.getElementById('tb-countries').innerHTML=body;
}
"""

JS_SIM = r"""
const SECEXP={
 1:{what_en:'how many records each catalogue holds and what a record means',what_ar:'كم سجلاً يحمل كل كتالوج وما معنى السجل',ana_en:'counting shelves in four libraries',ana_ar:'عدّ رفوف في أربع مكتبات',why_en:'size sets expectations before any comparison',why_ar:'الحجم يضبط التوقعات قبل أي مقارنة'},
 2:{what_en:'where the records are in the world',what_ar:'أين تقع السجلات في العالم',ana_en:'a world map of dots, some of them missing',ana_ar:'خريطة نقاط بعضها مفقود',why_en:'coverage gaps are the first finding',why_ar:'فجوات التغطية أول نتيجة'},
 3:{what_en:'the same coverage for the 22 Arab states',what_ar:'التغطية نفسها للدول العربية الـ22',ana_en:'zooming a map into one region',ana_ar:'تقريب الخريطة إلى منطقة واحدة',why_en:'the request puts the Arab region second',why_ar:'الطلب يضع المنطقة العربية ثانياً'},
 4:{what_en:'Egypt in every catalogue and on every ratio',what_ar:'مصر في كل كتالوج وعلى كل نسبة',ana_en:'a single patient chart in a hospital file',ana_ar:'ملف مريض واحد بين ملفات المستشفى',why_en:'Egypt is the stated first priority',why_ar:'مصر هي الأولوية الأولى المعلنة'},
 5:{what_en:'what each record allows you to do with the data',what_ar:'ما يسمح به كل سجل من استخدام البيانات',ana_en:'a licence plate: it says who may drive',ana_ar:'لوحة ترخيص: تقول من يحق له القيادة',why_en:'permission decides what a product may ship',why_ar:'الإذن يحدد ما يمكن نشره'},
 6:{what_en:'which formats and real-time endpoints each catalogue offers',what_ar:'أي صيغ ونقاط زمن حقيقي يوفّرها كل كتالوج',ana_en:'different plug shapes for the same socket',ana_ar:'أشكال قوابس مختلفة لنفس المقبس',why_en:'format decides how much work the build needs',why_ar:'الصيغة تحدد حجم العمل اللازم'},
 7:{what_en:'how fresh the records are',what_ar:'مدى حداثة السجلات',ana_en:'a best-before date on a box',ana_ar:'تاريخ صلاحية على علبة',why_en:'stale data misleads quietly',why_ar:'البيانات المتقادمة تضلّل بهدوء'},
 8:{what_en:'where records duplicate or overlap',what_ar:'أين تتكرر السجلات أو تتقاطع',ana_en:'two drawers holding the same file',ana_ar:'درجان فيهما الملف نفسه',why_en:'duplicates inflate every count',why_ar:'التكرار يضخّم كل عدّ'},
 9:{what_en:'records per million urban residents',what_ar:'السجلات لكل مليون ساكن حضري',ana_en:'seats per thousand people in a stadium',ana_ar:'مقاعد لكل ألف شخص في ملعب',why_en:'normalises small and large countries',why_ar:'يعادل بين الدول الصغيرة والكبيرة'},
 10:{what_en:'defects found in the sources and how they were handled',what_ar:'العيوب المكتشفة في المصادر وكيف عولجت',ana_en:'an inspection report before signing off',ana_ar:'تقرير فحص قبل التوقيع',why_en:'a known defect is safer than a silent fix',why_ar:'العيب المعلوم أأمن من التصحيح الصامت'}};
function simCompute(id,v){
 const H=DATA.headline, sim=DATA.sims.find(s=>s.id===id);
 const urban=DATA.eg_urb;
 if(id==='S1'){ const target=v.target; const req=target*urban/1e6; return {req:req,gap:Math.max(0,req-H.eg_tl),ach:Math.ceil(req)/(urban/1e6),need:Math.ceil(req)};
 }
 if(id==='S2'){ const gtfs=sim.inputs[0][1], rt=sim.inputs[1][1]; const need=Math.ceil(v.share*gtfs)-rt; return {need:need,gtfs:gtfs,rt:rt,share:v.share,ach:(rt+Math.max(0,need))/gtfs};
 }
 if(id==='S3'){ const total=sim.inputs[0][1], open=sim.inputs[1][1]; const need=Math.ceil(v.target*total)-open; return {need:need,total:total,open:open,ach:(open+need)/total};
 }
 if(id==='S4'){ const eg=sim.inputs[0][1], arabmed=sim.inputs[1][1], grow=sim.inputs[2][1]; const need=Math.max(0,Math.ceil(arabmed*urban/1e6)-eg); return {need:need,months:need/grow,perMonth:need/v.months,mult:(need/v.months)/grow,rate:grow};
 }
}
function renderSim(){
 const ar=S.lang==='ar';
 let h='<h2>'+esc(t('nav_sim'))+'</h2><p class="lead">'+esc(ar?'أربع محاكاة: مدخلات مقيسة، مخرجات متوقعة، وحساب عكسي من هدف.':'Four simulations: measured inputs, projected outputs, and a reverse calculation from a target.')+'</p>';
 h+=ex(t('screen_explain'),ar?'كل محاكاة تطبع معادلتها بأرقامها، وتوسم كل مخرج بأنه مقيس أو متوقع، وتعطي حساباً عكسياً من هدف.':'Each simulation prints its formula with the numbers, tags every output measured or projected, and gives a reverse calculation from a target.',
  ar?'مثل آلة حاسبة للتخطيط: تُدخل هدفاً فتُخبرك بالكمية اللازمة، أو تُدخل كمية فتُخبرك بالنتيجة.':'Like a planning calculator: enter a target and it gives the quantity needed, or enter a quantity and it gives the result.',
  ar?'المدخلات المقيسة من الكتالوجات والبنك الدولي؛ المخرجات محسوبة بالمعادلة المطبوعة.':'Measured inputs come from the catalogues and the World Bank; outputs follow the printed formula.',
  ar?'لأن قراراً مثل «كم تغذية نحتاج» يجب أن يكون قابلاً للفحص لا مجرد رأي.':'Because a decision like "how many feeds do we need" must be checkable, not an opinion.');
 DATA.sims.forEach(function(s,i){
  const id=s.id, defs={S1:{target:Math.max(0.5,Math.round((s.inputs[2][1])*100)/100)},S2:{share:s.inputs[2][1]},S3:{target:0.8},S4:{months:12}}[id];
  const cur=Object.assign({},defs);
  h+='<div class="panel" data-testid="sim-'+id+'"><h3>'+esc(S.lang==='ar'?s.tar:s.ten)+'</h3>'+
   ex(t('sim_explain'),ar?'محاكاة '+id+': '+s.tar:'Simulation '+id+': '+s.ten,
    ar?'تشبه سؤال «إن أردنا بلوغ المتوسط، كم نحتاج؟» ثم عكس السؤال.':'It asks "how much do we need to reach the average?" and then reverses the question.',
    ar?'المدخلات أدناه مقيسة من الملفات الخام، والمخرجات محسوبة بالمعادلة.':'Inputs below are measured from the raw files; outputs follow the formula.',
    ar?'لأن الأرقام وحدها لا تكفي لاتخاذ قرار؛ المحاكاة تُظهر الفرق بين الوضع والهدف.':'Because numbers alone do not drive a decision; the simulation shows the distance to the target.');
  h+='<div class="controls" data-testid="sim-inputs-'+id+'">';
  if(id==='S1') h+='<label>'+esc(ar?'النسبة المستهدفة (تغذية لكل مليون حضري)':'Target ratio (feeds per million urban)')+' <input type="range" min="0.1" max="2" step="0.05" value="'+cur.target+'" data-sim="'+id+'" data-key="target" data-testid="sim-'+id+'-target"></label><span class="tag" data-out="'+id+'-target">'+cur.target.toFixed(2)+'</span>';
  if(id==='S2') h+='<label>'+esc(ar?'الحصة المستهدفة للزمن الحقيقي':'Target real-time share')+' <input type="range" min="0.05" max="0.6" step="0.01" value="'+cur.share+'" data-sim="'+id+'" data-key="share" data-testid="sim-'+id+'-share"></label><span class="tag" data-out="'+id+'-share">'+cur.share.toFixed(2)+'</span>';
  if(id==='S3') h+='<label>'+esc(ar?'الحصة المفتوحة المستهدفة':'Target open share')+' <input type="range" min="0.3" max="1" step="0.01" value="'+cur.target+'" data-sim="'+id+'" data-key="target" data-testid="sim-'+id+'-target"></label><span class="tag" data-out="'+id+'-target">'+cur.target.toFixed(2)+'</span>';
  if(id==='S4') h+='<label>'+esc(ar?'عدد الأشهر المتاحة':'Months available')+' <input type="range" min="3" max="60" step="1" value="'+cur.months+'" data-sim="'+id+'" data-key="months" data-testid="sim-'+id+'-months"></label><span class="tag" data-out="'+id+'-months">'+cur.months+'</span>';
  h+='</div>';
  h+='<div class="kv">'+s.inputs.map((x,xi)=>'<div>'+esc(ar&&s.inputs_ar?s.inputs_ar[xi]:x[0])+'</div><div class="num">'+nf(x[1],typeof x[1]==='number'&&x[1]%1!==0?3:0)+' <span class="tag m">'+esc(t('measured'))+'</span></div>').join('')+'</div>';
  h+='<div class="formula" data-formula="'+id+'"></div>';
  h+='<div class="simout" data-outs="'+id+'"></div>';
  h+='<div class="formula" data-rev="'+id+'"></div>';
  h+='</div>';
 });
 document.getElementById('s-sim').innerHTML=h;
 DATA.sims.forEach(s=>simUpdate(s.id));
 document.querySelectorAll('[data-sim]').forEach(inp=>inp.addEventListener('input',function(){
  const id=this.dataset.sim,key=this.dataset.key; const st=simState[id]||{}; st[key]=parseFloat(this.value); simState[id]=st;
  const lab=document.querySelector('[data-out="'+id+'-'+key+'"]'); if(lab) lab.textContent=(key==='months')?this.value:parseFloat(this.value).toFixed(2);
  simUpdate(id);
 }));
}
let simState={};
function simUpdate(id){
 const sim=DATA.sims.find(s=>s.id===id); const st=simState[id]||{};
 const defs={S1:{target:Math.max(0.5,Math.round(sim.inputs[2][1]*100)/100)},S2:{share:sim.inputs[2][1]},S3:{target:0.8},S4:{months:12}}[id];
 const v=Object.assign({},defs,st); const r=simCompute(id,v); const ar=S.lang==='ar';
 const urban=DATA.eg_urb;
 let f='',out='',rev='';
 if(id==='S1'){ f=(ar?'التغذيات المطلوبة = النسبة × سكان الحضر / 1,000,000 = ':'required = ratio × urban / 1,000,000 = ')+v.target.toFixed(2)+' × '+nf(urban)+' / 1,000,000 = '+r.req.toFixed(2);
  out='<div class="box"><div class="v" data-fig="SIM-S1-REQ">'+nf(r.req,2)+'</div><div>'+esc(ar?'التغذيات المطلوبة':'Required feeds')+' <span class="tag p">'+esc(t('projected'))+'</span></div></div>'+
      '<div class="box"><div class="v" data-fig="SIM-S1-GAP">'+nf(r.gap,2)+'</div><div>'+esc(ar?'الفجوة عن الوضع الحالي':'Gap to today')+' <span class="tag p">'+esc(t('projected'))+'</span></div></div>'+
      '<div class="box"><div class="v" data-fig="SIM-S1-NOW">'+nf(DATA.headline.eg_tl)+'</div><div>'+esc(ar?'التغذيات الحالية':'Feeds today')+' <span class="tag m">'+esc(t('measured'))+'</span></div></div>';
  rev=(ar?'عكسياً: النسبة المحققة = العدد / (الحضر/1e6) = ':'reverse: achieved ratio = feeds / (urban/1e6) = ')+r.need+' / '+(urban/1e6).toFixed(2)+' = '+r.ach.toFixed(3)+(ar?' (مقيس مقابل متوقع)':' (measured against projected)');
 }
 if(id==='S2'){ f=(ar?'المطلوب = تقريب(الحصة × تغذيات GTFS العربية) - الزمن الحقيقي الحالي = ':'needed = ceil(share × Arab GTFS) - current real-time = ')+'ceil('+v.share.toFixed(2)+' × '+r.gtfs+') - '+r.rt+' = '+r.need;
  out='<div class="box"><div class="v" data-fig="SIM-S2-NEED">'+nf(Math.max(0,r.need))+'</div><div>'+esc(ar?'تغذيات زمن حقيقي إضافية':'Additional real-time feeds')+' <span class="tag p">'+esc(t('projected'))+'</span></div></div>'+
      '<div class="box"><div class="v" data-fig="SIM-S2-NOW">'+nf(r.rt)+'</div><div>'+esc(ar?'الزمن الحقيقي الحالي':'Real-time today')+' <span class="tag m">'+esc(t('measured'))+'</span></div></div>'+
      '<div class="box"><div class="v" data-fig="SIM-S2-GTFS">'+nf(r.gtfs)+'</div><div>'+esc(ar?'تغذيات GTFS العربية':'Arab GTFS feeds')+' <span class="tag m">'+esc(t('measured'))+'</span></div></div>';
  rev=(ar?'عكسياً: الحصة = (الزمن الحقيقي + الإضافي) / عدد GTFS = ':'reverse: share = (real-time + added) / GTFS = ')+(r.rt+Math.max(0,r.need))+' / '+r.gtfs+' = '+r.ach.toFixed(3);
 }
 if(id==='S3'){ f=(ar?'المطلوب = تقريب(الهدف × الإجمالي) - المفتوح حالياً = ':'needed = ceil(target × total) - open now = ')+'ceil('+v.target.toFixed(2)+' × '+r.total+') - '+r.open+' = '+r.need;
  out='<div class="box"><div class="v" data-fig="SIM-S3-NEED">'+nf(Math.max(0,r.need))+'</div><div>'+esc(ar?'مجموعات تحتاج تغيير ترخيص':'Datasets needing a licence change')+' <span class="tag p">'+esc(t('projected'))+'</span></div></div>'+
      '<div class="box"><div class="v" data-fig="SIM-S3-OPEN">'+nf(r.open)+'</div><div>'+esc(ar?'مفتوحة حالياً':'Open today')+' <span class="tag m">'+esc(t('measured'))+'</span></div></div>'+
      '<div class="box"><div class="v" data-fig="SIM-S3-SHARE">'+nf(r.open/r.total*100,1)+'%</div><div>'+esc(ar?'الحصة المفتوحة اليوم':'Open share today')+' <span class="tag m">'+esc(t('measured'))+'</span></div></div>';
  rev=(ar?'عكسياً: الحصة بعد التغيير = (المفتوح + المطلوب) / الإجمالي = ':'reverse: share after the change = (open + needed) / total = ')+(r.open+Math.max(0,r.need))+' / '+r.total+' = '+r.ach.toFixed(3);
 }
 if(id==='S4'){ const need=Math.max(0,Math.ceil(sim.inputs[1][1]*urban/1e6)-sim.inputs[0][1]);
  f=(ar?'الاحتياج = تقريب(الوسيط العربي × الحضر/1e6) - مجموعات مصر = ':'need = ceil(Arab median × urban/1e6) - Egypt datasets = ')+'ceil('+sim.inputs[1][1].toFixed(3)+' × '+(urban/1e6).toFixed(2)+') - '+sim.inputs[0][1]+' = '+need;
  out='<div class="box"><div class="v" data-fig="SIM-S4-NEED">'+nf(need)+'</div><div>'+esc(ar?'مجموعات مصرية مطلوبة':'Egypt datasets needed')+' <span class="tag p">'+esc(t('projected'))+'</span></div></div>'+
      '<div class="box"><div class="v" data-fig="SIM-S4-PERMONTH">'+nf(r.perMonth,2)+'</div><div>'+esc(ar?'مطلوبة شهرياً':'Needed per month')+' <span class="tag p">'+esc(t('projected'))+'</span></div></div>'+
      '<div class="box"><div class="v" data-fig="SIM-S4-RATE">'+nf(r.rate,2)+'</div><div>'+esc(ar?'معدل الكتالوج الحالي شهرياً':'Catalogue rate per month')+' <span class="tag m">'+esc(t('measured'))+'</span></div></div>';
  rev=(ar?'عكسياً: الأشهر = الاحتياج / المعدل = ':'reverse: months = need / rate = ')+need+' / '+r.rate.toFixed(2)+' = '+(need/r.rate).toFixed(1)+(ar?' شهراً':' months');
 }
 document.querySelector('[data-formula="'+id+'"]').textContent=bidi(f);
 document.querySelector('[data-outs="'+id+'"]').innerHTML=out;
 document.querySelector('[data-rev="'+id+'"]').textContent=bidi(rev);
}
"""

JS_REST = r"""
function renderAnalyses(){
 const ar=S.lang==='ar';
 let h='<h2>'+esc(t('nav_an'))+'</h2><p class="lead">'+esc(ar?'كل تحليل مرقّم يحمل قيمته المحسوبة، ومعادلته بالأرقام، وافتراضه، واستنتاجه.':'Every numbered analysis carries its computed figure, its formula with the numbers, its assumption and its conclusion.')+'</p>';
 h+=ex(t('screen_explain'),ar?'شاشة التحليلات: '+DATA.analyses.length+' تحليلاً مرقّماً في عشرة أقسام، كل واحد محسوب من الملفات الخام.':'The analyses screen: '+DATA.analyses.length+' numbered analyses in ten sections, each computed from the raw files.',
  ar?'مثل تقرير فحص مكوّن من فقرات مرقّمة: كل فقرة تبدأ برقم وتنتهي باستنتاج.':'Like an inspection report of numbered paragraphs: each starts with a figure and ends with a conclusion.',
  ar?'كل رقم من الملفات الخام المحفوظة في أرشيف المصدر المرفق؛ لا رقم مكتوب يدوياً.':'Every figure comes from the raw files in the attached source archive; none is typed by hand.',
  ar?'لأن التحليل الذي لا يبيّن معادلته وافتراضه لا يمكن الطعن فيه ولا الاعتماد عليه.':'Because an analysis that hides its formula and assumption can neither be challenged nor relied on.');
 h+='<div class="controls" data-testid="an-controls">'+
  '<label>'+esc(t('section'))+' <select data-testid="an-sec"><option value="all">'+esc(t('all'))+'</option>'+[1,2,3,4,5,6,7,8,9,10].map(i=>'<option value="'+i+'">'+i+' · '+esc(ar?['الحصر','العالم','المنطقة العربية','مصر','التراخيص','الصيغ والزمن الحقيقي','الحداثة','التكرار','الكثافة','مشكلات البيانات'][i-1]:['Inventory','World','Arab region','Egypt','Licences','Formats and real time','Freshness','Duplication','Intensity','Data problems'][i-1])+'</option>').join('')+'</select></label>'+
  '<label>'+esc(t('cat'))+' <select data-testid="an-cat"><option value="all">'+esc(t('all'))+'</option><option value="tl">Transitland</option><option value="omd">OpenMobilityData</option><option value="tdc">TDC</option><option value="wb">World Bank</option><option value="all2">'+esc(ar?'متعدد الكتالوجات':'Multi-catalogue')+'</option></select></label>'+
  '<label>'+esc(t('search'))+' <input type="search" data-testid="an-q" placeholder="'+esc(ar?'كلمة مثل مصر أو ترخيص':'a word such as Egypt or licence')+'"></label>'+
  '<label>'+esc(t('sort'))+' <select data-testid="an-sort"><option value="id">'+esc(t('sort_id'))+'</option><option value="val">'+esc(t('sort_val'))+'</option></select></label>'+
  '<span class="muted" data-testid="an-count"></span>'+
  ex(t('control_explain'),ar?'تصفية التحليلات بالقسم والكتالوج والبحث والترتيب.':'Filter the analyses by section, catalogue, search and order.',
   ar?'مثل فهرس كتاب: تختار باباً أو تبحث بكلمة.':'Like a book index: pick a chapter or search a word.',
   ar?'كل التحليلات محسوبة مسبقاً ومحمّلة داخل الملف.':'All analyses are precomputed and embedded in the file.',
   ar?'لأن الوصول السريع إلى تحليل واحد هو الفرق بين تقرير يُقرأ وتقرير يُغلق.':'Because quick access to one analysis is the difference between a report read and a report closed.');
 h+='<div id="an-list"></div>';
 document.getElementById('s-analyses').innerHTML=h;
 document.querySelectorAll('[data-testid=an-sec],[data-testid=an-cat],[data-testid=an-sort]').forEach(el=>el.addEventListener('change',fillAnalyses));
 document.querySelector('[data-testid=an-q]').addEventListener('input',fillAnalyses);
 fillAnalyses();
}
function fillAnalyses(){
 const sec=document.querySelector('[data-testid=an-sec]').value;
 const cat=document.querySelector('[data-testid=an-cat]').value;
 const q=(document.querySelector('[data-testid=an-q]').value||'').toLowerCase();
 const sort=document.querySelector('[data-testid=an-sort]').value;
 const ar=S.lang==='ar';
 let list=DATA.analyses.filter(x=>(sec==='all'||String(x.sec)===sec)&&(cat==='all'||(cat==='all2'?x.cat==='all':x.cat===cat))&&(!q||((x.ten+' '+x.tar+' '+x.ien+' '+x.iar+' '+x.pen+' '+x.par+' '+x.c_en+' '+x.c_ar).toLowerCase().indexOf(q)>=0)));
 if(sort==='val') list=list.slice().sort((a,b)=>b.v-a.v);
 let h='',last=0;
 list.forEach(function(x){
  if(x.sec!==last){ last=x.sec; const E=SECEXP[x.sec]||{};
   h+='<h3 id="sec-'+x.sec+'">'+x.sec+' · '+esc(ar?['الحصر','العالم','المنطقة العربية','مصر','التراخيص','الصيغ والزمن الحقيقي','الحداثة','التكرار','الكثافة','مشكلات البيانات'][x.sec-1]:['Inventory','World','Arab region','Egypt','Licences','Formats and real time','Freshness','Duplication','Intensity','Data problems'][x.sec-1])+'</h3>'+
    ex((ar?'القسم ':'Section ')+x.sec, ar?E.what_ar:E.what_en, ar?E.ana_ar:E.ana_en, ar?'الملفات الخام في أرشيف المصدر المرفق.':'The raw files in the attached source archive.', ar?E.why_ar:E.why_en);
  }
  h+='<div class="an" data-testid="an-'+x.id+'" data-an="'+x.id+'"><div class="id">'+x.id+'</div><h4>'+(ar?x.tar:x.ten)+'</h4>'+
   '<div class="meta">'+esc(t('indicator'))+': '+(ar?x.iar:x.ien)+' · '+esc(t('place'))+': '+(ar?x.par:x.pen)+' · '+esc(t('year'))+': '+x.yr+'</div>'+
   '<div class="fig" data-fig="'+x.id+'" data-v="'+x.v+'">'+x.disp+' <span class="muted" style="font-size:13px">'+(ar?x.uar:x.uen)+'</span></div>'+
   '<dl><dt>'+esc(t('formula'))+'</dt><dd><span class="formula" style="display:inline-block">'+esc(ar?bidi(x.f_ar):x.f_en)+'</span></dd>'+
   '<dt>'+esc(t('assumption'))+'</dt><dd>'+esc(ar?x.as_ar:x.as_en)+'</dd>'+
   '<dt>'+esc(t('conclusion'))+'</dt><dd>'+esc(ar?x.c_ar:x.c_en)+'</dd></dl></div>';
 });
 if(!list.length) h='<p class="muted">'+esc(t('no_results'))+'</p>';
 document.getElementById('an-list').innerHTML=h;
 document.querySelector('[data-testid=an-count]').textContent=list.length+' '+t('analyses_count');
}
function renderSources(){
 const ar=S.lang==='ar';
 let h='<h2>'+esc(t('nav_src'))+'</h2><p class="lead">'+esc(ar?'كل مصدر برابطه وترخيصه كما نُشر وتاريخ سحبه، ثم المنهج والحدود وما لم يمكن التحقق منه.':'Every source with its URL, its licence exactly as published and the retrieval date, then the method, the limits and what could not be verified.')+'</p>';
 h+=ex(t('screen_explain'),ar?'شاشة المصادر والمنهج: من أين جاء كل رقم، وكيف حُدّدت الدول، وما لم نستطع التحقق منه.':'Sources and method: where every figure came from, how countries were attributed, and what we could not verify.',
  ar?'مثل صفحة المراجع في بحث: تسمح لأي قارئ بإعادة كل رقم بنفسه.':'Like a bibliography: it lets any reader reproduce every figure.',
  ar?'روابط السحب مذكورة حرفياً في سكربت الجلب داخل أرشيف المصدر.':'The fetch URLs are written verbatim in the fetch script inside the source archive.',
  ar?'لأن الثقة تُبنى على إمكانية إعادة الحساب لا على حسن النية.':'Because trust rests on reproducibility, not good intentions.');
 h+='<div class="panel"><table data-testid="tbl-sources"><thead><tr><th>'+esc(t('source'))+'</th><th>URL</th><th>'+esc(t('license'))+'</th><th>'+esc(t('got'))+'</th><th>'+esc(ar?'ما أُخذ منه':'What was taken')+'</th></tr></thead><tbody>'+
  DATA.sources.map(s=>'<tr><td>'+esc(L(s))+'</td><td><a href="'+esc(s.url)+'" target="_blank" rel="noopener" style="color:#7fd3c7">'+esc(s.url)+'</a></td><td>'+esc(s.lic)+'</td><td>'+esc(s.got)+'</td><td>'+esc(ar?s.what_ar:s.what_en)+'</td></tr>').join('')+'</tbody></table>'+
  ex(t('table_explain'),ar?'جدول المصادر: الرابط والترخيص وتاريخ السحب وما أُخذ.':'Sources table: URL, licence, retrieval date and what was taken.',
   ar?'مثل فاتورة مشتريات: كل بند بمصدره وسعره.':'Like a shopping receipt: every item with its source and price.',
   ar?'الروابط مأخوذة من السكربت الذي نُفِّذ فعلياً.':'The URLs come from the script that actually ran.',
   ar?'لأن أي رقم بلا رابط مصدر لا يمكن الدفاع عنه.':'Because a figure with no source link cannot be defended.');
 h+='<h3>'+esc(ar?'المنهج':'Method')+'</h3><div class="panel"><ul>'+
  [[ar?'الوحدات: سجل تغذية في Transitland، وسطر مزوّد في OpenMobilityData، ومجموعة بيانات في TDC. لا تُجمع بلا تصريح.':'Units: a feed record in Transitland, a provider row in OpenMobilityData, a dataset in TDC. They are never summed without saying so.'],
   [ar?'تحديد دولة تغذية Transitland: جيوهاش من 3 أحرف أو أكثر (والأربعة فأكثر بثقة أعلى)، ثم لاحقة الدولة في المعرّف، ثم لاحقة معرّف المشغّل، ثم نطاق موقع المشغّل، ثم وسم NTD الأمريكي، ثم نطاق رابط التغذية. تُستثنى النطاقات العامة (co, io, me, tv, ly وغيرها).':'Transitland country attribution: geohash of 3+ characters (4+ for higher confidence), then a country suffix in the id, then the operator id suffix, then the operator website ccTLD, then the US NTD tag, then the feed URL ccTLD. Generic TLDs (co, io, me, tv, ly and others) are excluded.'],
   [ar?'الجيوهاش تحت ثلاثة أحرف لا يُستخدم: 120 تغذية تحمله، وفكّه وضع 16 تغذية إيطالية وتونسية وإسرائيلية في ليبيا.':'Geohash below three characters is not used: 120 feeds carry one, and decoding it put 16 Italian, Tunisian and Israeli feeds in Libya.'],
   [ar?'اثنتا عشرة تغذية عربية لم تُحدَّد بقاعدة آلية فروعيت يدوياً مع تسجيل الدليل في الحقل evidence داخل out/prep.json.':'Twelve Arab feeds that no automatic rule placed were reviewed by hand, with the evidence recorded in the evidence field of out/prep.json.'],
   [ar?'الدول العربية هي أعضاء الجامعة الـ22. وسكان الحضر من البنك الدولي لعام 2025.':'Arab states are the 22 League members. Urban population is World Bank 2025.'],
   [ar?'لا يُخمَّن أي رقم: حيث لا يوجد بُعد مصري (OpenMobilityData) يُبلَّغ صفر.':'No figure is guessed: where a source has no Egypt dimension (OpenMobilityData) a zero is reported.']].map(x=>'<li>'+esc(x[0])+'</li>').join('')+'</ul>'+
  ex(t('explain'),ar?'المنهج: قواعد التحديد والعتبات والاستثناءات.':'Method: attribution rules, thresholds and exclusions.',ar?'مثل وصفة: كل خطوة مكتوبة حتى يمكن تكرارها.':'Like a recipe: every step written so it can be repeated.',ar?'الخطوات منفّذة في build/prep.py وbuild/analyses.py المرفقين.':'The steps run in the attached build/prep.py and build/analyses.py.',ar?'لأن القاعدة غير المكتوبة لا يمكن مراجعتها.':'Because an unwritten rule cannot be reviewed.')+'</div>';
 h+='<h3>'+esc(ar?'ما لم يمكن التحقق منه':'What could not be verified')+'</h3><div class="panel">'+
  [[ar?'عمل روابط التغذيات: لم يُختبر أي رابط تنزيل، فلا يُعرف أيها حيّ.':'Feed liveness: no download URL was tested, so which ones still work is unknown.'],
   [ar?'الدولة الحقيقية لـ2,696 تغذية في Transitland: واجهة Transitland تعرفها لكنها تتطلب مفتاحاً.':'The true country of 2,696 Transitland feeds: Transitland\'s API knows it but requires a key.'],
   [ar?'تراخيص OpenMobilityData على مستوى المزوّد: القائمة المؤرشفة لا تحمل حقلاً للترخيص.':'OpenMobilityData provider-level licences: the archived listing has no licence field.'],
   [ar?'جودة ملفات TDC نفسها: لم يُنزَّل أي ملف بيانات من TDC، فالتحليل على البيانات الوصفية.':'The quality of the TDC data files themselves: no data file was downloaded, so the analysis is on metadata.'],
   [ar?'وجود تغذيات مصرية في كتالوجات أخرى غير هذه الأربعة: خارج نطاق الطلب.':'Egyptian feeds in catalogues other than these four: out of scope.']].map(x=>'<li>'+esc(x[0])+'</li>').join('')+'</div>';
 h+='<h3>'+esc(ar?'التحقق':'Verification')+'</h3><div class="panel" data-testid="verify-block">'+esc(ar?(DATA.verify_ar||'يُبنى هذا القسم بعد تشغيل سكربت التحقق المستقل.'):(DATA.verify_en||'This section is filled after the independent verification script runs.'))+'</div>';
 document.getElementById('s-src').innerHTML=h;
}
function renderAll(){
 document.querySelectorAll('nav button').forEach(b=>{b.textContent=t('nav_'+b.dataset.screen)});
 document.getElementById('btn-lang').textContent=t('lang');
 document.getElementById('btn-print').textContent=t('print');
 document.getElementById('h-title').textContent=t('title');
 document.getElementById('h-sub').textContent=t('sub');
 renderOverview(); renderSeries(); renderComparison(); renderSim(); renderAnalyses(); renderSources();
 go(S.screen);
 window.__READY__=true;
}
(function boot(){
 let lang='ar';
 try{const s=localStorage.getItem(LS); if(s==='en'||s==='ar') lang=s;}catch(e){}
 S.lang=lang;
 document.getElementById('btn-lang').addEventListener('click',function(){applyLang(S.lang==='ar'?'en':'ar',true)});
 document.getElementById('btn-print').addEventListener('click',function(){window.print()});
 document.querySelectorAll('nav button').forEach(b=>b.addEventListener('click',function(){go(b.dataset.screen)}));
 applyLang(lang,false);
})();
"""

HTML = """<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Open transit-feed catalogues · كتالوجات تغذيات النقل المفتوحة</title>
<style>__CSS__</style></head>
<body>
<header>
 <div class="brand"><h1 id="h-title">__TITLE__</h1><small id="h-sub">__SUB__</small></div>
 <nav role="navigation">
  <button data-screen="overview" data-testid="nav-overview" aria-current="true"></button>
  <button data-screen="series" data-testid="nav-series"></button>
  <button data-screen="comparison" data-testid="nav-comparison"></button>
  <button data-screen="sim" data-testid="nav-sim"></button>
  <button data-screen="analyses" data-testid="nav-analyses"></button>
  <button data-screen="src" data-testid="nav-src"></button>
 </nav>
 <button class="act" id="btn-lang" data-testid="btn-lang"></button>
 <button class="act" id="btn-print" data-testid="btn-print"></button>
</header>
<main>
 <section class="screen on" id="s-overview"></section>
 <section class="screen" id="s-series"></section>
 <section class="screen" id="s-comparison"></section>
 <section class="screen" id="s-sim"></section>
 <section class="screen" id="s-analyses"></section>
 <section class="screen" id="s-src"></section>
</main>
<footer>__FOOTER__</footer>
<script>window.__DATA__=__PAYLOAD__;window.__I18N__=__I18NJSON__;</script>
<script>__JS__</script>
</body></html>
"""

def build_html():
    js=JS_CORE+JS_RENDER+JS_CMP+JS_SIM+JS_REST
    foot=('Open transit-feed catalogues · built offline on 2026-12-26 from Transitland Atlas, the archived OpenMobilityData listing, Transport Data Commons and World Bank indicators. '
          'كتالوجات تغذيات النقل المفتوحة · بُني دون اتصال في 26 ديسمبر 2026 من أطلس Transitland وقائمة OpenMobilityData المؤرشفة وTransport Data Commons ومؤشرات البنك الدولي.')
    html=(HTML.replace('__CSS__',CSS).replace('__TITLE__','Open transit-feed catalogues · كتالوجات تغذيات النقل المفتوحة')
      .replace('__SUB__','Egypt first · مصر أولاً').replace('__FOOTER__',foot)
      .replace('__PAYLOAD__',json.dumps(DATA,ensure_ascii=False))
      .replace('__I18NJSON__',json.dumps(I18N,ensure_ascii=False))
      .replace('__JS__',js))
    open('out/index.html','w',encoding='utf-8').write(html)
    print('index.html bytes',len(html))
build_html()
