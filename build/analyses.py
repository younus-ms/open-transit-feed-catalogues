# -*- coding: utf-8 -*-
import json, statistics, collections, datetime, math
P=json.load(open('out/prep.json'))
C=P['countries']; TL=P['feeds']; OMD=P['omd']; TDC=P['tdc']
WBT=[d for d in TDC if 'world bank' in (d['provider'] or '').lower()]
ARAB=['DZA','BHR','COM','DJI','EGY','IRQ','JOR','KWT','LBN','LBY','MRT','MAR','OMN','PSE','QAT','SAU','SOM','SDN','SYR','TUN','ARE','YEM']
EG='EGY'

def f(n, d=0):
    if n is None: return '—'
    if isinstance(n,float): return f'{n:,.{d}f}'
    return f'{n:,}'
def pc(x, d=1): return f'{x*100:.{d}f}%'
def med(xs): 
    xs=[x for x in xs if x is not None]
    return statistics.median(xs) if xs else None
def cmpe(a,b): return 'above' if a>b else ('below' if a<b else 'equal to')
def cmpa(a,b): return 'أعلى من' if a>b else ('أقل من' if a<b else 'مساوٍ لـ')
def pctdiff(a,b): return (a-b)/b*100 if b else None

A=[]
def fmt_disp(v,dec,uen):
    if uen in ('year','سنوات') or 'year' == uen: return str(int(v))
    if dec==0 and isinstance(v,float):
        if uen.startswith('years'): dec=1
        elif 'per million' in uen: dec=3
        elif abs(v)<=1: dec=4 if abs(v)<0.1 else 3
    return f(v,dec)
def a(sec,cat,ten,tar,ien,iar,pen,par,yr,v,uen,uar,f_en,f_ar,as_en,as_ar,c_en,c_ar,dec=0):
    A.append(dict(id=f'A{len(A)+1:03d}',sec=sec,cat=cat,ten=ten,tar=tar,ien=ien,iar=iar,pen=pen,par=par,
        yr=yr,v=v,uen=uen,uar=uar,disp=fmt_disp(v,dec,uen),f_en=f_en,f_ar=f_ar,as_en=as_en,as_ar=as_ar,
        c_en=c_en,c_ar=c_ar))

# ---------- base aggregates ----------
by_spec=collections.Counter(x['spec'] for x in TL)
res=[x for x in TL if x['iso3']]
unres=len(TL)-len(res)
tl_by_country=collections.Counter(x['iso3'] for x in res)
omd_by=collections.Counter(x['iso3'] for x in OMD if x['iso3'])
tdc_by=collections.Counter(g.upper() for d in TDC for g in d['geos'])
wbt_by=collections.Counter(g.upper() for d in WBT for g in d['geos'])
omd_locs=len(set(x['loc_slug'] for x in OMD if x['loc_slug']))
tl_rt=sum(1 for x in TL if x['spec']=='gtfs' and x['rt_kinds']>0)
tl_gtfs=by_spec['gtfs']
tl_lic=sum(1 for x in TL if x['has_license'])
tl_redist=sum(1 for x in TL if x['redist']=='yes')
tdc_nospec=sum(1 for d in TDC if (d['license_title'] or '')=='License Not Specified')
tdc_ccby=sum(1 for d in TDC if (d['license_id'] or '').upper()=='CC-BY-4.0')
tdc_none=sum(1 for d in TDC if not d['license_title'])
tdc_open=sum(1 for d in TDC if (d['license_id'] or '').upper() in ('CC-BY-4.0','CC0-1.0','ODC-ODBL','ODC-BY','CC-BY-SA-4.0'))
eg_urb=C['EGY']['urban_pop']; eg_pop=C['EGY']['pop']; eg_gdp=C['EGY']['gdp_pc']
eg_tdc=tdc_by['EGY']; eg_tl=tl_by_country['EGY']; eg_omd=omd_by['EGY']
ARAB_ALL=['DZA','BHR','COM','DJI','EGY','IRQ','JOR','KWT','LBN','LBY','MRT','MAR','OMN','PSE','QAT','SAU','SOM','SDN','SYR','TUN','ARE','YEM']
eg_tdc_rank=1+sum(1 for i in ARAB_ALL if tdc_by[i]>eg_tdc)
eg_tdc_leader=max(ARAB_ALL,key=lambda i:tdc_by[i])
arab_tdc=sum(tdc_by[i] for i in ARAB); arab_tl=sum(tl_by_country[i] for i in ARAB); arab_omd=sum(omd_by[i] for i in ARAB)
world_tl_res=len(res); world_tdc=len(TDC)

# ---------- Section 1: catalogue inventory ----------
a(1,'all','Records in the four catalogues','عدد السجلات في الكتالوجات الأربعة','Total records','إجمالي السجلات','All four catalogues','الكتالوجات الأربعة',2026,len(TL)+len(OMD)+len(TDC),'records','سجل',
  f'{f(len(TL))} + {f(len(OMD))} + {f(len(TDC))} = {f(len(TL)+len(OMD)+len(TDC))}',
  f'{f(len(TL))} + {f(len(OMD))} + {f(len(TDC))} = {f(len(TL)+len(OMD)+len(TDC))}',
  'A Transitland feed record, an OpenMobilityData provider row and a TDC dataset are different units; the sum is a shelf count, not a like-for-like total.',
  'سجل Transitland، وسطر مزوّد في OpenMobilityData، ومجموعة بيانات في TDC وحدات مختلفة؛ المجموع حصر رفوف لا مقارنة متماثلة.',
  f'The four catalogues hold {f(len(TL)+len(OMD)+len(TDC))} records in total; only within a catalogue are the counts comparable.',
  f'تحتوي الكتالوجات الأربعة {f(len(TL)+len(OMD)+len(TDC))} سجلاً؛ المقارنة تصح داخل الكتالوج الواحد فقط.')
a(1,'tl','Transitland feed records','سجلات تغذية Transitland','Feed records','سجلات التغذية','Transitland Atlas','أطلس Transitland',2026,len(TL),'feeds','تغذية',
  f'count of feeds[] entries across 800 DMFR files = {f(len(TL))}',f'عدّ مدخلات feeds[] في 800 ملف DMFR = {f(len(TL))}',
  'Each DMFR entry counts once even if it lists several historic URLs.',
  'كل مدخل DMFR يُحسب مرة واحدة حتى لو أدرج عدة روابط تاريخية.',
  f'Transitland carries {f(len(TL))} feed records, the largest machine-readable feed registry of the four.',
  f'يحمل Transitland {f(len(TL))} سجل تغذية، وهو أكبر سجل تغذيات قابل للقراءة آلياً بين الأربعة.')
a(1,'tl','GTFS static feeds in Transitland','تغذيات GTFS الثابتة في Transitland','GTFS feeds','تغذيات GTFS','Transitland Atlas','أطلس Transitland',2026,by_spec['gtfs'],'feeds','تغذية',
  f'spec == "gtfs": {f(by_spec["gtfs"])} of {f(len(TL))} = {pc(by_spec["gtfs"]/len(TL))}',
  f'spec == "gtfs": {f(by_spec["gtfs"])} من {f(len(TL))} = {pc(by_spec["gtfs"]/len(TL))}',
  'Spec is taken as recorded in the Atlas; a feed listed twice under different IDs is not deduplicated.',
  'المواصفة كما هي مسجلة في الأطلس؛ لا يُزال التكرار بين معرّفين مختلفين.',
  f'GTFS static is {pc(by_spec["gtfs"]/len(TL))} of Transitland, the base layer every real-time product depends on.',
  f'GTFS الثابت يمثل {pc(by_spec["gtfs"]/len(TL))} من Transitland، وهو الأساس الذي تعتمد عليه كل منتجات الزمن الحقيقي.')
a(1,'tl','GBFS feeds in Transitland','تغذيات GBFS في Transitland','GBFS feeds','تغذيات GBFS','Transitland Atlas','أطلس Transitland',2026,by_spec['gbfs'],'feeds','تغذية',
  f'spec == "gbfs": {f(by_spec["gbfs"])}',f'spec == "gbfs": {f(by_spec["gbfs"])}',
  'GBFS records are auto-synchronised from the MobilityData systems.csv, so they track that list.',
  'سجلات GBFS تُزامَن آلياً من ملف systems.csv الخاص بـMobilityData، فتتبع تلك القائمة.',
  f'Shared bikes and scooters are {pc(by_spec["gbfs"]/len(TL))} of the Atlas: micromobility is a large share of the "transit" registry.',
  f'الدراجات والسكوترات المشتركة تمثل {pc(by_spec["gbfs"]/len(TL))} من الأطلس: التنقل الصغير حصة كبيرة من سجل «النقل العام».')
a(1,'tl','GTFS-Realtime feeds in Transitland','تغذيات GTFS-Realtime في Transitland','GTFS-RT feeds','تغذيات GTFS-RT','Transitland Atlas','أطلس Transitland',2026,by_spec['gtfs-rt'],'feeds','تغذية',
  f'spec == "gtfs-rt": {f(by_spec["gtfs-rt"])}',f'spec == "gtfs-rt": {f(by_spec["gtfs-rt"])}',
  'Only feeds declared as their own gtfs-rt record are counted; realtime URLs attached to a gtfs record are counted separately in A050.',
  'تُحسب فقط التغذيات المعلنة كسجل gtfs-rt مستقل؛ روابط الزمن الحقيقي المرفقة بسجل gtfs تُحسب منفصلة في A050.',
  f'{f(by_spec["gtfs-rt"])} real-time feed records are declared separately, which is fewer than the {f(tl_rt)} static feeds that also carry realtime URLs.',
  f'{f(by_spec["gtfs-rt"])} سجل زمن حقيقي معلن منفصلاً، وهو أقل من {f(tl_rt)} تغذية ثابتة تحمل أيضاً روابط زمن حقيقي.')
a(1,'omd','Providers listed by OpenMobilityData','المزوّدون المدرجون في OpenMobilityData','Providers','المزوّدون','OpenMobilityData (archived)','OpenMobilityData (مؤرشف)',2025,len(OMD),'providers','مزوّد',
  f'rows across 35 archived listing pages = {f(len(OMD))}',f'سطور عبر 35 صفحة مؤرشفة = {f(len(OMD))}',
  'The archived browse listing is the only surviving machine-readable view of this catalogue.',
  'قائمة التصفح المؤرشفة هي العرض الوحيد الباقي القابل للقراءة آلياً لهذا الكتالوج.',
  f'The archived listing holds {f(len(OMD))} providers, not the 1,327 its own homepage advertised: a 35.6% shortfall.',
  f'القائمة المؤرشفة تحمل {f(len(OMD))} مزوّداً، لا 1,327 كما أعلنت صفحته الأولى: عجز بنسبة 35.6%.')
a(1,'omd','Locations in the OpenMobilityData listing','المواقع في قائمة OpenMobilityData','Distinct locations','المواقع المميزة','OpenMobilityData (archived)','OpenMobilityData (مؤرشف)',2025,omd_locs,'locations','موقع',
  f'distinct location slugs = {f(omd_locs)}',f'معرّفات المواقع المميزة = {f(omd_locs)}',
  'Two providers in one city share a location slug; the count is of slugs, not of cities.',
  'مزوّدان في مدينة واحدة يتشاركان معرّف الموقع؛ العدّ للمعرّفات لا للمدن.',
  f'{f(omd_locs)} locations appear, against 677 claimed on the homepage.',
  f'تظهر {f(omd_locs)} مواقع، مقابل 677 كما ادّعت الصفحة الأولى.')
a(1,'tdc','Datasets in Transport Data Commons','مجموعات البيانات في Transport Data Commons','Datasets','مجموعات البيانات','Transport Data Commons','Transport Data Commons',2026,len(TDC),'datasets','مجموعة',
  f'package rows returned by dataset.search = {f(len(TDC))}',f'سطور الحزم التي أعادها dataset.search = {f(len(TDC))}',
  'Includes archived and private-state rows as returned by the API; is_archived is analysed in A097.',
  'يشمل السطور المؤرشفة وحالات المسودة كما يعيدها الـAPI؛ is_archived يُحلَّل في A097.',
  f'TDC indexes {f(len(TDC))} datasets, 3.3 times the 460 its own February 2026 audit described.',
  f'يفهرس TDC {f(len(TDC))} مجموعة، أي 3.3 ضعف الـ460 التي وصفها تدقيقه في فبراير 2026.')
a(1,'wb','World Bank datasets inside TDC','مجموعات البنك الدولي داخل TDC','Datasets','مجموعات البيانات','World Bank listing on TDC','قائمة البنك الدولي في TDC',2026,len(WBT),'datasets','مجموعة',
  f'datasets whose data_provider contains "World Bank" = {f(len(WBT))}',f'المجموعات التي يحتوي حقل مزوّدها على «World Bank» = {f(len(WBT))}',
  'Provider is matched case-insensitively on the data_provider field only; organisation name is not used.',
  'يُطابق المزوّد دون حساسية لحالة الأحرف في حقل data_provider فقط؛ لا يُستخدم اسم المؤسسة.',
  f'The World Bank listing is {f(len(WBT))} datasets, {pc(len(WBT)/len(TDC))} of TDC: a small, transport-only slice.',
  f'قائمة البنك الدولي {f(len(WBT))} مجموعة، أي {pc(len(WBT)/len(TDC))} من TDC: شريحة صغيرة مخصّصة للنقل.')
a(1,'all','Share of records that are transit feeds','حصة سجلات تغذية النقل من الإجمالي','Share of all records','حصة الإجمالي','All four catalogues','الكتالوجات الأربعة',2026,len(TL)/(len(TL)+len(OMD)+len(TDC)),'share','حصة',
  f'{f(len(TL))} / ({f(len(TL))}+{f(len(OMD))}+{f(len(TDC))}) = {pc(len(TL)/(len(TL)+len(OMD)+len(TDC)))}',
  f'{f(len(TL))} / ({f(len(TL))}+{f(len(OMD))}+{f(len(TDC))}) = {pc(len(TL)/(len(TL)+len(OMD)+len(TDC)))}',
  'Units differ across catalogues, so this share describes the mix of the four shelves, not of the transport-data world.',
  'الوحدات تختلف بين الكتالوجات، فهذه الحصة تصف مزيج الرفوف الأربعة لا عالم بيانات النقل.',
  f'Feed records are {pc(len(TL)/(len(TL)+len(OMD)+len(TDC)))} of everything counted here, so this app is mostly about feeds.',
  f'سجلات التغذية تشكل {pc(len(TL)/(len(TL)+len(OMD)+len(TDC)))} من كل ما يُعدّ هنا، فالتطبيق في معظمه عن التغذيات.')
a(1,'tl','Transitland DMFR files','ملفات DMFR في Transitland','Files','الملفات','Transitland Atlas','أطلس Transitland',2026,800,'files','ملف',
  'feeds/*.dmfr.json in the repository = 800','feeds/*.dmfr.json في المستودع = 800',
  'Files are grouped by feed domain, so one file can hold many feeds.',
  'الملفات مجمّعة حسب نطاق التغذية، فقد يحمل ملف واحد تغذيات كثيرة.',
  f'800 files hold {f(len(TL))} feeds, an average of {len(TL)/800:.1f} feeds per file.',
  f'800 ملف تحمل {f(len(TL))} تغذية، بمعدل {len(TL)/800:.1f} تغذية لكل ملف.')
a(1,'tdc','Distinct data providers in TDC','مزوّدو البيانات المميزون في TDC','Providers','المزوّدون','Transport Data Commons','Transport Data Commons',2026,len(set(d['provider'] for d in TDC)),'providers','مزوّد',
  f'distinct data_provider values = {f(len(set(d["provider"] for d in TDC)))}',f'قيم data_provider المميزة = {f(len(set(d["provider"] for d in TDC)))}',
  'Empty provider strings are counted as one value.',
  'السلاسل الفارغة للمزوّد تُحسب قيمة واحدة.',
  f'TDC names {f(len(set(d["provider"] for d in TDC)))} providers, but one (TUMI Data Hub) supplies {f(collections.Counter(d["provider"] for d in TDC).most_common(1)[0][1])} datasets.',
  f'يسمّي TDC {f(len(set(d["provider"] for d in TDC)))} مزوّداً، لكن واحداً (TUMI Data Hub) يوفّر {f(collections.Counter(d["provider"] for d in TDC).most_common(1)[0][1])} مجموعة.')
a(1,'tdc','Concentration of TDC supply','تركّز الإمداد في TDC','Top provider share','حصة أكبر مزوّد','Transport Data Commons','Transport Data Commons',2026,collections.Counter(d['provider'] for d in TDC).most_common(1)[0][1]/len(TDC),'share','حصة',
  f'{f(collections.Counter(d["provider"] for d in TDC).most_common(1)[0][1])} / {f(len(TDC))} = {pc(collections.Counter(d["provider"] for d in TDC).most_common(1)[0][1]/len(TDC))}',
  f'{f(collections.Counter(d["provider"] for d in TDC).most_common(1)[0][1])} / {f(len(TDC))} = {pc(collections.Counter(d["provider"] for d in TDC).most_common(1)[0][1]/len(TDC))}',
  'Measured on dataset rows, not on data volume or geographic reach.',
  'يُقاس على سطور المجموعات، لا على حجم البيانات أو الانتشار الجغرافي.',
  f'One provider holds {pc(collections.Counter(d["provider"] for d in TDC).most_common(1)[0][1]/len(TDC))} of TDC, so the catalogue\'s size says little about the breadth of its sources.',
  f'مزوّد واحد يحوز {pc(collections.Counter(d["provider"] for d in TDC).most_common(1)[0][1]/len(TDC))} من TDC، فحجم الكتالوج لا يعبّر كثيراً عن تنوّع مصادره.')

# ---------- Section 2: world geography ----------
tl_countries=len(tl_by_country)
a(2,'tl','Countries with at least one Transitland feed','الدول التي لديها تغذية واحدة على الأقل في Transitland','Countries','الدول','World','العالم',2026,tl_countries,'countries','دولة',
  f'distinct iso3 among {f(len(res))} resolved feeds = {f(tl_countries)}',f'عدد رموز ISO3 المميزة بين {f(len(res))} تغذية محدّدة الموقع = {f(tl_countries)}',
  'Only feeds whose country the open Atlas lets us place are counted; 2,696 feeds are unresolved (A110).',
  'تُحسب فقط التغذيات التي يتيح الأطلس تحديد دولتها؛ 2,696 تغذية غير محدّدة (A110).',
  f'Resolved feeds land in {f(tl_countries)} countries, so Transitland\'s geography is measurable but incomplete.',
  f'التغذيات المحدّدة تقع في {f(tl_countries)} دولة، فجغرافيا Transitland قابلة للقياس لكنها ناقصة.')
top_tl=tl_by_country.most_common(5)
a(2,'tl','United States share of resolved Transitland feeds','حصة الولايات المتحدة من تغذيات Transitland المحدّدة','Share','الحصة','United States','الولايات المتحدة',2026,tl_by_country['USA']/len(res),'share','حصة',
  f'{f(tl_by_country["USA"])} / {f(len(res))} = {pc(tl_by_country["USA"]/len(res))}',f'{f(tl_by_country["USA"])} / {f(len(res))} = {pc(tl_by_country["USA"]/len(res))}',
  'Resolved feeds only; US feeds are the easiest to place (NTD tags and state suffixes), so the true US share may be lower.',
  'التغذيات المحدّدة فقط؛ التغذيات الأمريكية أسهل تحديداً (وسوم NTD ولاحقات الولايات)، فقد تكون الحصة الحقيقية أقل.',
  f'The United States holds {pc(tl_by_country["USA"]/len(res))} of resolved feeds: Transitland is a US-first registry.',
  f'تحوز الولايات المتحدة {pc(tl_by_country["USA"]/len(res))} من التغذيات المحدّدة: Transitland سجل أمريكي أولاً.')
a(2,'tl','Japan share of resolved Transitland feeds','حصة اليابان من تغذيات Transitland المحدّدة','Share','الحصة','Japan','اليابان',2026,tl_by_country['JPN']/len(res),'share','حصة',
  f'{f(tl_by_country["JPN"])} / {f(len(res))} = {pc(tl_by_country["JPN"]/len(res))}',f'{f(tl_by_country["JPN"])} / {f(len(res))} = {pc(tl_by_country["JPN"]/len(res))}',
  'Japan resolves mainly through .jp feed hosts and jp id suffixes, both high-confidence rules.',
  'اليابان تُحدَّد أساساً عبر نطاقات .jp ولاحقات jp، وكلاهما قاعدة عالية الثقة.',
  f'Japan is second with {f(tl_by_country["JPN"])} feeds ({pc(tl_by_country["JPN"]/len(res))}), a national open-data programme visible in the registry.',
  f'اليابان ثانية بـ{f(tl_by_country["JPN"])} تغذية ({pc(tl_by_country["JPN"]/len(res))})، وهو أثر برنامج بيانات وطنية مفتوح.')
top5=sum(n for _,n in tl_by_country.most_common(5))
a(2,'tl','Top five countries\' share of feeds','حصة أكبر خمس دول من التغذيات','Top-5 share','حصة الخمسة','World','العالم',2026,top5/len(res),'share','حصة',
  f'sum of top 5 ({", ".join(f"{i} {f(n)}" for i,n in tl_by_country.most_common(5))}) / {f(len(res))} = {pc(top5/len(res))}',
  f'مجموع الخمسة ({", ".join(f"{i} {f(n)}" for i,n in tl_by_country.most_common(5))}) / {f(len(res))} = {pc(top5/len(res))}',
  'Resolved feeds only; concentration is measured on feed counts, not on network size.',
  'التغذيات المحدّدة فقط؛ التركّز يُقاس على عدد التغذيات لا على حجم الشبكة.',
  f'The top five countries hold {pc(top5/len(res))} of resolved feeds, so a handful of markets dominates the registry.',
  f'أكبر خمس دول تحوز {pc(top5/len(res))} من التغذيات المحدّدة، فأسواق قليلة تهيمن على السجل.')
a(2,'tl','Median feeds per country','وسيط التغذيات لكل دولة','Median','الوسيط','World','العالم',2026,med(list(tl_by_country.values())),'feeds','تغذية',
  f'median of the {f(tl_countries)} country counts = {f(med(list(tl_by_country.values())))}',f'وسيط {f(tl_countries)} عدّاً قُطرياً = {f(med(list(tl_by_country.values())))}',
  'Countries with zero resolved feeds are excluded because they cannot be told apart from unresolved feeds.',
  'الدول ذات الصفر مستبعدة لأنه لا يمكن تمييزها عن التغذيات غير المحدّدة.',
  f'The median country has {f(med(list(tl_by_country.values())))} feeds while the mean is {len(res)/tl_countries:.1f}: a long tail of single-feed countries.',
  f'الدولة الوسيطة لديها {f(med(list(tl_by_country.values())))} تغذية بينما المتوسط {len(res)/tl_countries:.1f}: ذيل طويل من دول بتغذية واحدة.')
afr=[i for i,c in C.items() if c['continent']=='Africa']
afr_tl=sum(tl_by_country[i] for i in afr)
a(2,'tl','Africa\'s share of resolved feeds','حصة أفريقيا من التغذيات المحدّدة','Share','الحصة','Africa','أفريقيا',2026,afr_tl/len(res),'share','حصة',
  f'{f(afr_tl)} African feeds / {f(len(res))} = {pc(afr_tl/len(res))}',f'{f(afr_tl)} تغذية أفريقية / {f(len(res))} = {pc(afr_tl/len(res))}',
  'Continent from Natural Earth; feeds unresolved to a country are excluded, which penalises Africa.',
  'القارة من Natural Earth؛ التغذيات غير المحدّدة مستبعدة، وهذا يضرّ أفريقيا.',
  f'Africa holds {f(afr_tl)} resolved feeds ({pc(afr_tl/len(res))}) across {f(sum(1 for i in afr if tl_by_country[i]))} countries.',
  f'تحمل أفريقيا {f(afr_tl)} تغذية محدّدة ({pc(afr_tl/len(res))}) في {f(sum(1 for i in afr if tl_by_country[i]))} دولة.')
a(2,'tdc','Countries covered by TDC datasets','الدول التي تغطيها مجموعات TDC','Countries','الدول','World','العالم',2026,len(tdc_by),'countries','دولة',
  f'distinct ISO3 codes in geographies[] = {f(len(tdc_by))}',f'رموز ISO3 المميزة في geographies[] = {f(len(tdc_by))}',
  'Includes non-standard codes such as xjk that are counted but flagged in A113.',
  'يشمل رموزاً غير قياسية مثل xjk تُعدّ لكن تُنبَّه في A113.',
  f'TDC names {f(len(tdc_by))} country codes, far wider than Transitland\'s {f(tl_countries)} resolved countries, because it indexes datasets, not feeds.',
  f'يسمّي TDC {f(len(tdc_by))} رمز دولة، أوسع بكثير من {f(tl_countries)} دولة محدّدة في Transitland، لأنه يفهرس مجموعات لا تغذيات.')
no_geo=sum(1 for d in TDC if d['n_geo']==0)
a(2,'tdc','Datasets with no country in their metadata','مجموعات بلا دولة في بياناتها الوصفية','Datasets','مجموعات','Transport Data Commons','Transport Data Commons',2026,no_geo,'datasets','مجموعة',
  f'count of datasets with geographies[] empty = {f(no_geo)} of {f(len(TDC))} = {pc(no_geo/len(TDC))}',
  f'عدد المجموعات ذات geographies[] الفارغة = {f(no_geo)} من {f(len(TDC))} = {pc(no_geo/len(TDC))}',
  'A dataset can be global and still carry no country list; absence of geography is not absence of coverage.',
  'قد تكون المجموعة عالمية بلا قائمة دول؛ غياب الجغرافيا ليس غياب التغطية.',
  f'{f(no_geo)} datasets ({pc(no_geo/len(TDC))}) carry no country, so any country ranking built on TDC understates coverage.',
  f'{f(no_geo)} مجموعة ({pc(no_geo/len(TDC))}) بلا دولة، فأي ترتيب قطري مبني على TDC يقلّل التغطية.')
a(2,'wb','Countries covered by the World Bank listing','الدول التي تغطيها قائمة البنك الدولي','Countries','الدول','World Bank listing on TDC','قائمة البنك الدولي في TDC',2026,len(wbt_by),'countries','دولة',
  f'distinct ISO3 in the {f(len(WBT))} World Bank datasets = {f(len(wbt_by))}',f'رموز ISO3 المميزة في {f(len(WBT))} مجموعة للبنك الدولي = {f(len(wbt_by))}',
  'World Bank datasets in TDC are mostly single-country files, so their country list is short.',
  'مجموعات البنك الدولي في TDC ملفات قطرية غالباً، فقائمتها قصيرة.',
  f'The World Bank listing reaches {f(len(wbt_by))} countries, {pc(len(wbt_by)/len(tdc_by))} of the countries TDC covers.',
  f'قائمة البنك الدولي تبلغ {f(len(wbt_by))} دولة، أي {pc(len(wbt_by)/len(tdc_by))} من دول TDC.')
big=[i for i,c in C.items() if (c['urban_pop'] or 0)>5e6]
big_zero=[i for i in big if tl_by_country[i]==0]
a(2,'tl','Large countries with no resolved feed','دول كبيرة بلا تغذية محدّدة','Countries','الدول','World','العالم',2026,len(big_zero),'countries','دولة',
  f'countries with urban population > 5,000,000 and zero resolved feeds = {f(len(big_zero))} of {f(len(big))}',
  f'دول بسكان حضر أكثر من 5,000,000 وبلا تغذية محدّدة = {f(len(big_zero))} من {f(len(big))}',
  'A zero here can mean no feed or an unplaced feed; A110 quantifies the second case.',
  'الصفر هنا قد يعني عدم وجود تغذية أو تغذية غير محدّدة؛ A110 يقيس الحالة الثانية.',
  f'{f(len(big_zero))} of {f(len(big))} countries with more than 5 million urban residents have no resolved Transitland feed.',
  f'{f(len(big_zero))} من {f(len(big))} دولة بأكثر من 5 ملايين ساكن حضري بلا تغذية Transitland محدّدة.')
a(2,'tdc','TDC datasets that are global','مجموعات TDC العالمية','Datasets','مجموعات','Transport Data Commons','Transport Data Commons',2026,sum(1 for d in TDC if d['n_geo']>=150),'datasets','مجموعة',
  f'datasets listing >= 150 countries = {f(sum(1 for d in TDC if d["n_geo"]>=150))}',f'مجموعات تدرج 150 دولة أو أكثر = {f(sum(1 for d in TDC if d["n_geo"]>=150))}',
  'Threshold of 150 chosen because TDC has 1,533 rows and the largest geography lists exceed 200 codes.',
  'الحد 150 لأن TDC فيه 1,533 سطراً وأكبر القوائم الجغرافية تتجاوز 200 رمزاً.',
  f'{f(sum(1 for d in TDC if d["n_geo"]>=150))} datasets are effectively global, so per-country counts overweight them.',
  f'{f(sum(1 for d in TDC if d["n_geo"]>=150))} مجموعة عالمية فعلياً، فالعدّ القطري يضخّمها.')
a(2,'all','Countries where at least two catalogues overlap','الدول التي تتقاطع فيها كتالوجان أو أكثر','Countries','الدول','World','العالم',2026,len([i for i in set(list(tl_by_country)+list(omd_by)+list(tdc_by)) if sum([tl_by_country[i]>0, omd_by[i]>0, tdc_by[i]>0])>=2]),'countries','دولة',
  f'count of ISO3 with >= 2 non-zero counts among Transitland, OpenMobilityData, TDC = {f(len([i for i in set(list(tl_by_country)+list(omd_by)+list(tdc_by)) if sum([tl_by_country[i]>0, omd_by[i]>0, tdc_by[i]>0])>=2]))}',
  f'عدد رموز ISO3 التي فيها عدّان غير صفريين بين Transitland وOpenMobilityData وTDC = {f(len([i for i in set(list(tl_by_country)+list(omd_by)+list(tdc_by)) if sum([tl_by_country[i]>0, omd_by[i]>0, tdc_by[i]>0])>=2]))}',
  'Overlap here means both catalogues list something for the country, not the same feed.',
  'التقاطع هنا يعني أن الكتالوجين يدرجان شيئاً للدولة، لا التغذية نفسها.',
  f'{f(len([i for i in set(list(tl_by_country)+list(omd_by)+list(tdc_by)) if sum([tl_by_country[i]>0, omd_by[i]>0, tdc_by[i]>0])>=2]))} countries appear in two or more catalogues, so cross-checking country by country is possible but thin.',
  f'{f(len([i for i in set(list(tl_by_country)+list(omd_by)+list(tdc_by)) if sum([tl_by_country[i]>0, omd_by[i]>0, tdc_by[i]>0])>=2]))} دولة تظهر في كتالوجين أو أكثر، فالمقارنة القطرية ممكنة لكنها محدودة.')

# ---------- Section 3: Arab region ----------
a(3,'tl','Transitland feeds in Arab countries','تغذيات Transitland في الدول العربية','Feeds','تغذيات','Arab region (22 states)','المنطقة العربية (22 دولة)',2026,arab_tl,'feeds','تغذية',
  f'sum of resolved feeds over the 22 Arab League states = {f(arab_tl)}',f'مجموع التغذيات المحدّدة في 22 دولة عربية = {f(arab_tl)}',
  'Arab states are the 22 League members; feeds unresolved to a country are excluded.',
  'الدول العربية هي أعضاء الجامعة الـ22؛ التغذيات غير المحدّدة مستبعدة.',
  f'The whole Arab region holds {f(arab_tl)} resolved Transitland feeds, {pc(arab_tl/len(res))} of resolved feeds worldwide.',
  f'المنطقة العربية كلها تحمل {f(arab_tl)} تغذية Transitland محدّدة، أي {pc(arab_tl/len(res))} من التغذيات المحدّدة عالمياً.')
a(3,'omd','OpenMobilityData providers in Arab countries','مزوّدو OpenMobilityData في الدول العربية','Providers','المزوّدون','Arab region (22 states)','المنطقة العربية (22 دولة)',2025,arab_omd,'providers','مزوّد',
  f'sum of provider rows whose location ends in an Arab country name = {f(arab_omd)}',f'مجموع سطور المزوّدين التي ينتهي موقعها باسم دولة عربية = {f(arab_omd)}',
  'Country comes from the trailing country name in the location string; two rows were city-only and are excluded.',
  'الدولة من اسم الدولة في نهاية سلسلة الموقع؛ سطران بمدينة فقط استُبعِدا.',
  f'The deprecated catalogue carried {f(arab_omd)} Arab providers in total: the Arab region was almost absent from it.',
  f'الكتالوج المهجور حمل {f(arab_omd)} مزوّداً عربياً فقط: المنطقة العربية كانت شبه غائبة عنه.')
a(3,'tdc','TDC datasets covering Arab countries','مجموعات TDC التي تغطي دولاً عربية','Datasets','مجموعات','Arab region (22 states)','المنطقة العربية (22 دولة)',2026,arab_tdc,'datasets','مجموعة',
  f'sum over the 22 states of datasets whose geographies[] include them = {f(arab_tdc)}',f'مجموع المجموعات التي تشملها geographies[] للدول الـ22 = {f(arab_tdc)}',
  'A dataset covering 20 Arab states is counted 20 times, once per state, so this is country-dataset pairs.',
  'المجموعة التي تغطي 20 دولة عربية تُعدّ 20 مرة، مرة لكل دولة، فهذا زوج (دولة، مجموعة).',
  f'Arab countries appear in {f(arab_tdc)} country-dataset pairs, led by Egypt with {f(eg_tdc)}.',
  f'الدول العربية تظهر في {f(arab_tdc)} زوج (دولة، مجموعة)، وتتصدّرها مصر بـ{f(eg_tdc)}.')
zero_tl=[i for i in ARAB if tl_by_country[i]==0]
a(3,'tl','Arab states with no resolved Transitland feed','دول عربية بلا تغذية Transitland محدّدة','Countries','الدول','Arab region','المنطقة العربية',2026,len(zero_tl),'countries','دولة',
  f'count of the 22 states with zero resolved feeds = {f(len(zero_tl))}',f'عدد الدول الـ22 بصفر تغذيات محدّدة = {f(len(zero_tl))}',
  'Some of these may have feeds that the Atlas rules could not place; the list is a to-check list, not a proven absence.',
  'بعضها قد يملك تغذيات لم تُحدّد بقواعد الأطلس؛ القائمة للمراجعة وليست إثباتاً للغياب.',
  f'{f(len(zero_tl))} of 22 Arab states have no resolved feed: {", ".join(zero_tl)}.',
  f'{f(len(zero_tl))} من 22 دولة عربية بلا تغذية محدّدة: {", ".join(zero_tl)}.')
zero_tdc=[i for i in ARAB if tdc_by[i]==0]
a(3,'tdc','Arab states absent from TDC','دول عربية غائبة عن TDC','Countries','الدول','Arab region','المنطقة العربية',2026,len(zero_tdc),'countries','دولة',
  f'count of the 22 states with zero TDC datasets = {f(len(zero_tdc))}',f'عدد الدول الـ22 بصفر مجموعات TDC = {f(len(zero_tdc))}',
  'Only datasets that name the country in geographies[] count; regional-only datasets do not.',
  'تُحسب فقط المجموعات التي تسمّي الدولة في geographies[]؛ المجموعات الإقليمية لا تُحسب.',
  f'{f(len(zero_tdc))} Arab states are named by no TDC dataset ({", ".join(zero_tdc) if zero_tdc else "none"}).',
  f'{f(len(zero_tdc))} دولة عربية لا تسمّيها أي مجموعة TDC ({", ".join(zero_tdc) if zero_tdc else "لا شيء"}).')
a(3,'tl','Saudi Arabia\'s share of Arab feeds','حصة السعودية من التغذيات العربية','Share','الحصة','Saudi Arabia','السعودية',2026,tl_by_country['SAU']/arab_tl if arab_tl else 0,'share','حصة',
  f'{f(tl_by_country["SAU"])} / {f(arab_tl)} = {pc(tl_by_country["SAU"]/arab_tl if arab_tl else 0)}',f'{f(tl_by_country["SAU"])} / {f(arab_tl)} = {pc(tl_by_country["SAU"]/arab_tl if arab_tl else 0)}',
  'Four of the six Saudi records are GBFS bike-share systems, not bus or rail GTFS.',
  'أربعة من ستة سجلات سعودية أنظمة GBFS لمشاركة الدراجات، لا GTFS للحافلات أو القطارات.',
  f'Saudi Arabia holds {f(tl_by_country["SAU"])} of {f(arab_tl)} Arab feeds, and most of them are micromobility.',
  f'تحوز السعودية {f(tl_by_country["SAU"])} من {f(arab_tl)} تغذية عربية، ومعظمها تنقّل صغير.')
a(3,'tl','Micromobility\'s share of Arab feeds','حصة التنقّل الصغير من التغذيات العربية','Share','الحصة','Arab region','المنطقة العربية',2026,sum(1 for x in res if x['iso3'] in ARAB and x['spec']=='gbfs')/arab_tl if arab_tl else 0,'share','حصة',
  f'{f(sum(1 for x in res if x["iso3"] in ARAB and x["spec"]=="gbfs"))} GBFS / {f(arab_tl)} = {pc(sum(1 for x in res if x["iso3"] in ARAB and x["spec"]=="gbfs")/arab_tl if arab_tl else 0)}',
  f'{f(sum(1 for x in res if x["iso3"] in ARAB and x["spec"]=="gbfs"))} GBFS / {f(arab_tl)} = {pc(sum(1 for x in res if x["iso3"] in ARAB and x["spec"]=="gbfs")/arab_tl if arab_tl else 0)}',
  'GBFS is bike/scooter share; it is not a substitute for scheduled public transport data.',
  'GBFS لبيانات الدراجات والسكوترات؛ ليست بديلاً عن بيانات النقل العام المجدول.',
  f'{pc(sum(1 for x in res if x["iso3"] in ARAB and x["spec"]=="gbfs")/arab_tl if arab_tl else 0)} of Arab feeds are bike-share feeds, so the region\'s feed count flatters its scheduled-transit coverage.',
  f'{pc(sum(1 for x in res if x["iso3"] in ARAB and x["spec"]=="gbfs")/arab_tl if arab_tl else 0)} من التغذيات العربية للدراجات المشتركة، فعدد التغذيات يجمّل تغطية النقل المجدول.')
arab_urb=sum(C.get(i,{}).get('urban_pop') or 0 for i in ARAB)
cov_urb=sum(C.get(i,{}).get('urban_pop') or 0 for i in ARAB if tl_by_country[i]>0)
a(3,'tl','Arab urban population in countries with a feed','السكان الحضريون العرب في دول لديها تغذية','Urban residents','السكان الحضريون','Arab region','المنطقة العربية',2026,cov_urb/arab_urb if arab_urb else 0,'share','حصة',
  f'sum of urban_pop over Arab states with >=1 resolved feed ({f(cov_urb)}) / sum over all 22 ({f(arab_urb)}) = {pc(cov_urb/arab_urb if arab_urb else 0)}',
  f'مجموع urban_pop للدول العربية ذات تغذية واحدة على الأقل ({f(cov_urb)}) / مجموع الـ22 ({f(arab_urb)}) = {pc(cov_urb/arab_urb if arab_urb else 0)}',
  'World Bank 2025 urban population; a country with one GBFS feed counts as covered here.',
  'سكان حضر 2025 من البنك الدولي؛ الدولة ذات تغذية GBFS واحدة تُحسب مغطاة هنا.',
  f'{pc(cov_urb/arab_urb if arab_urb else 0)} of Arab urban residents live in a country with at least one resolved feed, but "a feed" can mean a single bike-share system.',
  f'{pc(cov_urb/arab_urb if arab_urb else 0)} من السكان الحضريين العرب يعيشون في دولة لديها تغذية محدّدة واحدة على الأقل، لكن «تغذية» قد تعني نظام دراجات واحداً.')
a(3,'tdc','Arab datasets that are TDC-harmonised','المجموعات العربية المنسّقة وفق TDC','Datasets','مجموعات','Arab region','المنطقة العربية',2026,sum(1 for d in TDC if d['category']=='tdc_harmonized' and any(g in ARAB for g in d['geos'])),'datasets','مجموعة',
  f'count of tdc_harmonized datasets naming any Arab state = {f(sum(1 for d in TDC if d["category"]=="tdc_harmonized" and any(g in ARAB for g in d["geos"])))}',
  f'عدد مجموعات tdc_harmonized التي تسمّي أي دولة عربية = {f(sum(1 for d in TDC if d["category"]=="tdc_harmonized" and any(g in ARAB for g in d["geos"])))}',
  'Harmonised is the only category TDC says is comparable across countries.',
  'المنسّق هو الفئة الوحيدة التي تقول TDC إنها قابلة للمقارنة بين الدول.',
  f'Only {f(sum(1 for d in TDC if d["category"]=="tdc_harmonized" and any(g in ARAB for g in d["geos"])))} harmonised datasets touch the Arab region, so cross-country comparison there rests on very few files.',
  f'{f(sum(1 for d in TDC if d["category"]=="tdc_harmonized" and any(g in ARAB for g in d["geos"])))} مجموعة منسّقة فقط تمسّ المنطقة العربية، فالمقارنة بين دولها تقوم على ملفات قليلة جداً.')
a(3,'tl','Cairo against Riyadh and Dubai in feed count','القاهرة مقابل الرياض ودبي في عدد التغذيات','Feeds','تغذيات','Cairo / Riyadh / Dubai','القاهرة / الرياض / دبي',2026,tl_by_country['EGY'],'feeds','تغذية',
  f'Egypt {f(tl_by_country["EGY"])}; Saudi Arabia {f(tl_by_country["SAU"])}; UAE {f(tl_by_country["ARE"])}',
  f'مصر {f(tl_by_country["EGY"])}؛ السعودية {f(tl_by_country["SAU"])}؛ الإمارات {f(tl_by_country["ARE"])}',
  'Country totals stand in for city totals because feeds are catalogued per country here.',
  'إجماليات الدول تُستخدم بدل المدن لأن التغذيات مفهرسة قُطرياً هنا.',
  f'Egypt has {f(tl_by_country["EGY"])} feed against {f(tl_by_country["SAU"])} for Saudi Arabia and {f(tl_by_country["ARE"])} for the UAE, most of the latter micromobility.',
  f'مصر لديها {f(tl_by_country["EGY"])} تغذية مقابل {f(tl_by_country["SAU"])} للسعودية و{f(tl_by_country["ARE"])} للإمارات، ومعظم الأخيرة تنقّل صغير.')
ar_tdc_vals=[tdc_by[i] for i in ARAB]
a(3,'tdc','Median TDC datasets per Arab state','وسيط مجموعات TDC لكل دولة عربية','Datasets','مجموعات','Arab region','المنطقة العربية',2026,med(ar_tdc_vals),'datasets','مجموعة',
  f'median of the 22 Arab counts = {f(med(ar_tdc_vals))}',f'وسيط العدّادات العربية الـ22 = {f(med(ar_tdc_vals))}',
  'Median, not mean, because Egypt\'s count is an outlier.',
  'الوسيط لا المتوسط لأن عدّ مصر شاذ.',
  f'The median Arab state is named by {f(med(ar_tdc_vals))} TDC datasets while Egypt is named by {f(eg_tdc)}.',
  f'الدولة العربية الوسيطة تسمّيها {f(med(ar_tdc_vals))} مجموعة بينما مصر تسمّيها {f(eg_tdc)}.')
a(3,'tdc','Egypt\'s rank among Arab states by TDC datasets','ترتيب مصر بين الدول العربية بعدد مجموعات TDC','Rank','الترتيب','Arab region','المنطقة العربية',2026,sorted(ar_tdc_vals,reverse=True).index(eg_tdc)+1,'rank','ترتيب',
  f'rank of {f(eg_tdc)} among the 22 Arab counts = {sorted(ar_tdc_vals,reverse=True).index(eg_tdc)+1}',
  f'ترتيب {f(eg_tdc)} بين العدّادات العربية الـ22 = {sorted(ar_tdc_vals,reverse=True).index(eg_tdc)+1}',
  'Ties share the first rank value; the ordering is by count only.',
  'المتعادلات تتشارك أول رتبة؛ الترتيب بالعدد فقط.',
  f'Egypt ranks {eg_tdc_rank} of 22 Arab states by TDC datasets, behind {eg_tdc_leader} ({f(tdc_by[eg_tdc_leader])}): broad regional datasets name the Levant and Yemen more often than Egypt.',
  f'ترتيب مصر {eg_tdc_rank} من 22 دولة عربية بعدد مجموعات TDC، بعد {eg_tdc_leader} ({f(tdc_by[eg_tdc_leader])}): المجموعات الإقليمية الواسعة تسمّي المشرق واليمن أكثر من مصر.')
a(3,'omd','Arab providers\' share of the deprecated catalogue','حصة المزوّدين العرب من الكتالوج المهجور','Share','الحصة','Arab region','المنطقة العربية',2025,arab_omd/len(OMD),'share','حصة',
  f'{f(arab_omd)} / {f(len(OMD))} = {pc(arab_omd/len(OMD))}',f'{f(arab_omd)} / {f(len(OMD))} = {pc(arab_omd/len(OMD))}',
  'Country from the location string; providers with city-only locations cannot be placed.',
  'الدولة من سلسلة الموقع؛ المزوّدون بموقع مدينة فقط لا يمكن تحديدهم.',
  f'Arab providers were {pc(arab_omd/len(OMD))} of OpenMobilityData, while the same region accounts for {f(arab_tdc)} TDC country-dataset pairs: the two catalogues measured different things.',
  f'المزوّدون العرب كانوا {pc(arab_omd/len(OMD))} من OpenMobilityData، بينما تسجّل المنطقة نفسها {f(arab_tdc)} زوج (دولة، مجموعة) في TDC: الكتالوجان يقيسان شيئين مختلفين.')

# ---------- Section 4: Egypt ----------
a(4,'tl','Egypt\'s feeds in Transitland','تغذيات مصر في Transitland','Feeds','تغذيات','Egypt','مصر',2026,eg_tl,'feeds','تغذية',
  f'feeds with iso3 == EGY = {f(eg_tl)} (f-stq4-nationalauthorityfortunnels)',f'التغذيات ذات iso3 == EGY = {f(eg_tl)} (f-stq4-nationalauthorityfortunnels)',
  'Placed by the 4-character geohash stq4, which decodes inside Greater Cairo; no other Egyptian feed was placed by any rule.',
  'حُدِّدت بجيوهاش من 4 أحرف stq4 يقع داخل القاهرة الكبرى؛ لم تُحدَّد أي تغذية مصرية أخرى بأي قاعدة.',
  f'Transitland holds exactly {f(eg_tl)} Egyptian feed: Cairo Metro. No Egyptian bus, ferry or real-time feed is catalogued.',
  f'يحمل Transitland {f(eg_tl)} تغذية مصرية واحدة: مترو القاهرة. لا توجد تغذية حافلات أو عبّارات أو زمن حقيقي مصرية في السجل.')
a(4,'omd','Egypt\'s providers in OpenMobilityData','مزوّدو مصر في OpenMobilityData','Providers','المزوّدون','Egypt','مصر',2025,eg_omd,'providers','مزوّد',
  f'provider rows whose location ends in "Egypt" = {f(eg_omd)} of {f(len(OMD))}',f'سطور المزوّدين التي ينتهي موقعها بـ«Egypt» = {f(eg_omd)} من {f(len(OMD))}',
  'Searched the whole 854-row archived listing, including the location slugs, for Egypt and Cairo: no match.',
  'بُحث في القائمة المؤرشفة كلها (854 سطراً)، بما فيها معرّفات المواقع، عن Egypt وCairo: لا نتيجة.',
  f'OpenMobilityData listed {f(eg_omd)} Egyptian providers: the largest Arab country by population was absent from it.',
  f'أدرج OpenMobilityData {f(eg_omd)} مزوّداً مصرياً: أكبر دولة عربية سكاناً كانت غائبة عنه.')
a(4,'tdc','Egypt\'s datasets in TDC','مجموعات مصر في TDC','Datasets','مجموعات','Egypt','مصر',2026,eg_tdc,'datasets','مجموعة',
  f'datasets whose geographies[] contain "egy" = {f(eg_tdc)} of {f(len(TDC))} = {pc(eg_tdc/len(TDC))}',
  f'المجموعات التي تحتوي geographies[] فيها على "egy" = {f(eg_tdc)} من {f(len(TDC))} = {pc(eg_tdc/len(TDC))}',
  'Includes datasets that cover Egypt as one of many countries, not only Egypt-only files.',
  'يشمل مجموعات تغطي مصر ضمن دول كثيرة، لا الملفات المصرية فقط.',
  f'TDC names Egypt in {f(eg_tdc)} datasets ({pc(eg_tdc/len(TDC))} of the catalogue), rank {eg_tdc_rank} of 22 Arab states behind {eg_tdc_leader} with {f(tdc_by[eg_tdc_leader])}.',
  f'يسمّي TDC مصر في {f(eg_tdc)} مجموعة ({pc(eg_tdc/len(TDC))} من الكتالوج)، وهي المرتبة {eg_tdc_rank} من 22 دولة عربية بعد {eg_tdc_leader} بـ{f(tdc_by[eg_tdc_leader])}.')
a(4,'wb','World Bank datasets covering Egypt','مجموعات البنك الدولي التي تغطي مصر','Datasets','مجموعات','Egypt','مصر',2026,wbt_by['EGY'],'datasets','مجموعة',
  f'World Bank datasets whose geographies[] contain "egy" = {f(wbt_by["EGY"])} of {f(len(WBT))}',
  f'مجموعات البنك الدولي التي تحتوي geographies[] فيها على "egy" = {f(wbt_by["EGY"])} من {f(len(WBT))}',
  'The World Bank slice of TDC is 19 datasets, mostly African country files.',
  'شريحة البنك الدولي في TDC هي 19 مجموعة، معظمها ملفات قطرية أفريقية.',
  f'Only {f(wbt_by["EGY"])} of the {f(len(WBT))} World Bank datasets name Egypt.',
  f'{f(wbt_by["EGY"])} فقط من {f(len(WBT))} مجموعة للبنك الدولي تسمّي مصر.')
a(4,'tl','Egypt\'s feeds per million urban residents','تغذيات مصر لكل مليون ساكن حضري','Feeds per million','تغذية لكل مليون','Egypt','مصر',2026,eg_tl/(eg_urb/1e6),'feeds per million urban','تغذية لكل مليون حضري',
  f'{f(eg_tl)} / ({f(eg_urb)} / 1,000,000) = {eg_tl/(eg_urb/1e6):.3f}',f'{f(eg_tl)} / ({f(eg_urb)} / 1,000,000) = {eg_tl/(eg_urb/1e6):.3f}',
  'Urban population 2025 from the World Bank (50,784,126); the ratio treats one metro feed as covering all urban residents.',
  'سكان الحضر 2025 من البنك الدولي (50,784,126)؛ النسبة تفترض أن تغذية مترو واحدة تغطي كل سكان الحضر.',
  f'Egypt has {eg_tl/(eg_urb/1e6):.3f} feeds per million urban residents: one feed for {eg_urb/eg_tl/1e6:.1f} million people.',
  f'مصر لديها {eg_tl/(eg_urb/1e6):.3f} تغذية لكل مليون ساكن حضري: تغذية واحدة لكل {eg_urb/eg_tl/1e6:.1f} مليون نسمة.')
a(4,'tdc','Egypt\'s datasets per million urban residents','مجموعات مصر لكل مليون ساكن حضري','Datasets per million','مجموعة لكل مليون','Egypt','مصر',2026,eg_tdc/(eg_urb/1e6),'datasets per million urban','مجموعة لكل مليون حضري',
  f'{f(eg_tdc)} / ({f(eg_urb)} / 1,000,000) = {eg_tdc/(eg_urb/1e6):.3f}',f'{f(eg_tdc)} / ({f(eg_urb)} / 1,000,000) = {eg_tdc/(eg_urb/1e6):.3f}',
  'Same urban denominator as A043 so the two ratios are comparable.',
  'المقام الحضري نفسه المستخدم في A043 لتكون النسبتان قابلتين للمقارنة.',
  f'Egypt\'s TDC intensity is {eg_tdc/(eg_urb/1e6):.3f} datasets per million urban residents, {eg_tdc/eg_tl:.0f} times its feed intensity.',
  f'كثافة مصر في TDC {eg_tdc/(eg_urb/1e6):.3f} مجموعة لكل مليون ساكن حضري، أي {eg_tdc/eg_tl:.0f} ضعف كثافة تغذياتها.')
tfc=[d for d in TDC if d['provider']=='Transport for Cairo (TfC)']
tfc_eg=[d for d in tfc if 'egy' in d['geos']]
a(4,'tdc','Transport for Cairo\'s share of Egypt\'s datasets','حصة Transport for Cairo من مجموعات مصر','Datasets','مجموعات','Egypt','مصر',2026,len(tfc_eg),'datasets','مجموعة',
  f'TfC datasets naming Egypt = {f(len(tfc_eg))} of {f(eg_tdc)} = {pc(len(tfc_eg)/eg_tdc)}',
  f'مجموعات TfC التي تسمّي مصر = {f(len(tfc_eg))} من {f(eg_tdc)} = {pc(len(tfc_eg)/eg_tdc)}',
  'TfC is an Egyptian consultancy; its datasets are counted by provider name exactly as TDC records it.',
  'TfC شركة استشارات مصرية؛ تُحسب مجموعاتها باسم المزوّد كما يسجّله TDC حرفياً.',
  f'Transport for Cairo supplies {f(len(tfc_eg))} of Egypt\'s {f(eg_tdc)} datasets ({pc(len(tfc_eg)/eg_tdc)}): one NGO carries most of the country\'s transport data.',
  f'توفّر Transport for Cairo {f(len(tfc_eg))} من {f(eg_tdc)} مجموعة مصرية ({pc(len(tfc_eg)/eg_tdc)}): جهة واحدة تحمل معظم بيانات النقل في البلد.')
a(4,'tdc','Egypt\'s Cairo-specific datasets','مجموعات القاهرة تحديداً','Datasets','مجموعات','Cairo','القاهرة',2026,sum(1 for d in TDC if (d['title'] or '').startswith('[Cairo]') or 'Cairo' in (d['title'] or '')),'datasets','مجموعة',
  f'datasets whose title contains "Cairo" = {f(sum(1 for d in TDC if (d["title"] or "").startswith("[Cairo]") or "Cairo" in (d["title"] or "")))}',
  f'عدد المجموعات التي يحتوي عنوانها "Cairo" = {f(sum(1 for d in TDC if (d["title"] or "").startswith("[Cairo]") or "Cairo" in (d["title"] or "")))}',
  'Title matching is literal; a Cairo dataset without the word in its title is missed.',
  'مطابقة العنوان حرفية؛ أي مجموعة للقاهرة بلا الكلمة في عنوانها تُفوَّت.',
  f'{f(sum(1 for d in TDC if (d["title"] or "").startswith("[Cairo]") or "Cairo" in (d["title"] or "")))} TDC datasets name Cairo in the title, including GTFS, stops, routes and passenger flow.',
  f'{f(sum(1 for d in TDC if (d["title"] or "").startswith("[Cairo]") or "Cairo" in (d["title"] or "")))} مجموعة تسمّي القاهرة في العنوان، منها GTFS والمواقف والخطوط وتدفق الركاب.')
eg_titles=[d['title'] for d in TDC if 'egy' in d['geos']]
a(4,'tdc','Egypt datasets offered as GTFS','مجموعات مصر المتاحة بصيغة GTFS','Datasets','مجموعات','Egypt','مصر',2026,sum(1 for t in eg_titles if 'GTFS' in (t or '')),'datasets','مجموعة',
  f'datasets covering Egypt whose title contains "GTFS" = {f(sum(1 for t in eg_titles if "GTFS" in (t or "")))}',
  f'مجموعات تغطي مصر ويحتوي عنوانها على "GTFS" = {f(sum(1 for t in eg_titles if "GTFS" in (t or "")))}',
  'Title match only; the GTFS file may sit behind a link to another platform.',
  'مطابقة العنوان فقط؛ قد يكون ملف GTFS خلف رابط لمنصة أخرى.',
  f'{f(sum(1 for t in eg_titles if "GTFS" in (t or "")))} Egypt datasets advertise GTFS, while Transitland catalogues {f(eg_tl)}: the catalogue gap is about indexing, not data existence.',
  f'{f(sum(1 for t in eg_titles if "GTFS" in (t or "")))} مجموعة مصرية تعلن GTFS، بينما يفهرس Transitland {f(eg_tl)}: الفجوة في الفهرسة لا في وجود البيانات.')
a(4,'tdc','Egypt datasets by transport mode','مجموعات مصر حسب وسيلة النقل','Datasets','مجموعات','Egypt','مصر',2026,len(set(m for d in TDC if 'egy' in d['geos'] for m in d['modes'])),'modes','وسيلة',
  f'distinct modes[] values across Egypt datasets = {f(len(set(m for d in TDC if "egy" in d["geos"] for m in d["modes"])))}',
  f'قيم modes[] المميزة في مجموعات مصر = {f(len(set(m for d in TDC if "egy" in d["geos"] for m in d["modes"])))}',
  'Modes are as tagged by publishers; not every dataset is tagged.',
  'الوسائل كما يوسمها الناشرون؛ ليست كل مجموعة موسومة.',
  f'Egypt datasets carry {f(len(set(m for d in TDC if "egy" in d["geos"] for m in d["modes"])))} distinct mode tags: {", ".join(sorted(set(m for d in TDC if "egy" in d["geos"] for m in d["modes"]))[:8])}.',
  f'مجموعات مصر تحمل {f(len(set(m for d in TDC if "egy" in d["geos"] for m in d["modes"])))} وسم وسيلة مختلفاً: {", ".join(sorted(set(m for d in TDC if "egy" in d["geos"] for m in d["modes"]))[:8])}.')
eg_open=sum(1 for d in TDC if 'egy' in d['geos'] and (d['license_id'] or '').upper() in ('CC-BY-4.0','CC0-1.0','ODC-ODBL','ODC-BY','CC-BY-SA-4.0'))
a(4,'tdc','Egypt datasets under an open licence','مجموعات مصر بترخيص مفتوح','Datasets','مجموعات','Egypt','مصر',2026,eg_open/eg_tdc,'share','حصة',
  f'{f(eg_open)} / {f(eg_tdc)} = {pc(eg_open/eg_tdc)}',f'{f(eg_open)} / {f(eg_tdc)} = {pc(eg_open/eg_tdc)}',
  'Open means CC-BY, CC0, ODbL, ODC-BY or CC-BY-SA in license_id; "Other (Open)" is excluded as unverifiable.',
  'المفتوح يعني CC-BY أو CC0 أو ODbL أو ODC-BY أو CC-BY-SA في license_id؛ «Other (Open)» مستبعد لعدم قابليته للتحقق.',
  f'{pc(eg_open/eg_tdc)} of Egypt datasets carry a machine-readable open licence ({f(eg_open)} of {f(eg_tdc)}).',
  f'{pc(eg_open/eg_tdc)} من مجموعات مصر تحمل ترخيصاً مفتوحاً قابلاً للقراءة آلياً ({f(eg_open)} من {f(eg_tdc)}).')
eg_spans=[(datetime.date.fromisoformat(d['t_start'][:10]),datetime.date.fromisoformat(d['t_end'][:10])) for d in TDC if 'egy' in d['geos'] and d['t_start'] and d['t_end'] and d['t_start'][:10]<='2026-12-31' and d['t_end'][:10]>='1990-01-01']
a(4,'tdc','Median time span of Egypt datasets','وسيط المدى الزمني لمجموعات مصر','Years','سنوات','Egypt','مصر',2026,med([(b-a).days/365.25 for a,b in eg_spans]) if eg_spans else 0,'years','سنة',
  f'median of (t_end - t_start) over {f(len(eg_spans))} dated Egypt datasets = {med([(b-a).days/365.25 for a,b in eg_spans]) if eg_spans else 0:.1f} years',
  f'وسيط (t_end - t_start) على {f(len(eg_spans))} مجموعة مصرية مؤرخة = {med([(b-a).days/365.25 for a,b in eg_spans]) if eg_spans else 0:.1f} سنة',
  'Only datasets with both dates parseable; rows with reversed dates are excluded here and counted in A114.',
  'المجموعات ذات التاريخين القابلين للتحليل فقط؛ السطور ذات التواريخ المعكوسة مستبعدة وتُعدّ في A114.',
  f'The median Egypt dataset covers {med([(b-a).days/365.25 for a,b in eg_spans]) if eg_spans else 0:.1f} years, enough for trend work but short for long-run comparison.',
  f'المجموعة المصرية الوسيطة تغطي {med([(b-a).days/365.25 for a,b in eg_spans]) if eg_spans else 0:.1f} سنة، وهي كافية لتحليل الاتجاهات وقصيرة للمقارنات الطويلة.')
a(4,'tdc','Egypt\'s share of Africa\'s TDC datasets','حصة مصر من مجموعات أفريقيا في TDC','Share','الحصة','Africa','أفريقيا',2026,eg_tdc/sum(tdc_by[i] for i in afr) if sum(tdc_by[i] for i in afr) else 0,'share','حصة',
  f'{f(eg_tdc)} / {f(sum(tdc_by[i] for i in afr))} = {pc(eg_tdc/sum(tdc_by[i] for i in afr) if sum(tdc_by[i] for i in afr) else 0)}',
  f'{f(eg_tdc)} / {f(sum(tdc_by[i] for i in afr))} = {pc(eg_tdc/sum(tdc_by[i] for i in afr) if sum(tdc_by[i] for i in afr) else 0)}',
  'Africa here is the Natural Earth continent list; the denominator counts country-dataset pairs, not unique datasets.',
  'أفريقيا هنا قائمة قارة Natural Earth؛ المقام يعدّ أزواج (دولة، مجموعة) لا مجموعات فريدة.',
  f'Egypt accounts for {pc(eg_tdc/sum(tdc_by[i] for i in afr) if sum(tdc_by[i] for i in afr) else 0)} of Africa\'s TDC country-dataset pairs.',
  f'تستأثر مصر بـ{pc(eg_tdc/sum(tdc_by[i] for i in afr) if sum(tdc_by[i] for i in afr) else 0)} من أزواج (دولة، مجموعة) الأفريقية في TDC.')
a(4,'all','Egypt\'s total records across the four catalogues','إجمالي سجلات مصر في الكتالوجات الأربعة','Records','سجل','Egypt','مصر',2026,eg_tl+eg_omd+eg_tdc+wbt_by['EGY'],'records','سجل',
  f'{f(eg_tl)} + {f(eg_omd)} + {f(eg_tdc)} + {f(wbt_by["EGY"])} = {f(eg_tl+eg_omd+eg_tdc+wbt_by["EGY"])}',
  f'{f(eg_tl)} + {f(eg_omd)} + {f(eg_tdc)} + {f(wbt_by["EGY"])} = {f(eg_tl+eg_omd+eg_tdc+wbt_by["EGY"])}',
  'Egypt is counted in the World Bank slice twice if it also appears in the full TDC count; the two are reported separately in the table.',
  'مصر تُحسب في شريحة البنك الدولي وأيضاً في TDC الكامل؛ يُعرضان منفصلين في الجدول.',
  f'Egypt has {f(eg_tl+eg_omd+eg_tdc+wbt_by["EGY"])} records across the four catalogues, {f(eg_tdc)} of them in TDC alone.',
  f'لمصر {f(eg_tl+eg_omd+eg_tdc+wbt_by["EGY"])} سجلاً في الكتالوجات الأربعة، منها {f(eg_tdc)} في TDC وحده.')
a(4,'tl','Cairo Metro feed\'s real-time status','حالة الزمن الحقيقي لتغذية مترو القاهرة','Real-time URLs','روابط الزمن الحقيقي','Egypt','مصر',2026,[x for x in TL if x['id']=='f-stq4-nationalauthorityfortunnels'][0]['rt_kinds'],'realtime URLs','روابط زمن حقيقي',
  f'urls.realtime_* keys on the Cairo Metro record = {[x for x in TL if x["id"]=="f-stq4-nationalauthorityfortunnels"][0]["rt_kinds"]}',
  f'مفاتيح urls.realtime_* في سجل مترو القاهرة = {[x for x in TL if x["id"]=="f-stq4-nationalauthorityfortunnels"][0]["rt_kinds"]}',
  'Read from the DMFR record; a realtime URL can still be dead.',
  'مقروءة من سجل DMFR؛ قد يكون رابط الزمن الحقيقي معطلاً.',
  f'The Cairo Metro record carries {[x for x in TL if x["id"]=="f-stq4-nationalauthorityfortunnels"][0]["rt_kinds"]} real-time URLs, so Egypt\'s only catalogued feed is a static schedule.',
  f'سجل مترو القاهرة يحمل {[x for x in TL if x["id"]=="f-stq4-nationalauthorityfortunnels"][0]["rt_kinds"]} رابط زمن حقيقي، فتغذية مصر الوحيدة جدول ثابت.')

# ---------- Section 5: licences ----------
a(5,'tl','Transitland records carrying a licence block','سجلات Transitland التي تحمل كتلة ترخيص','Feeds','تغذيات','Transitland Atlas','أطلس Transitland',2026,tl_lic/len(TL),'share','حصة',
  f'feeds with a license object = {f(tl_lic)} / {f(len(TL))} = {pc(tl_lic/len(TL))}',f'التغذيات ذات كائن license = {f(tl_lic)} / {f(len(TL))} = {pc(tl_lic/len(TL))}',
  'An empty licence block means the Atlas curator recorded nothing, not that reuse is forbidden.',
  'كتلة الترخيص الفارغة تعني أن أمين الأطلس لم يسجّل شيئاً، لا أن إعادة الاستخدام ممنوعة.',
  f'{pc(tl_lic/len(TL))} of Transitland feeds carry licence terms; {f(len(TL)-tl_lic)} carry none.',
  f'{pc(tl_lic/len(TL))} من تغذيات Transitland تحمل شروط ترخيص؛ {f(len(TL)-tl_lic)} بلا أي شرط.')
a(5,'tl','Feeds that allow redistribution','التغذيات التي تسمح بإعادة التوزيع','Feeds','تغذيات','Transitland Atlas','أطلس Transitland',2026,tl_redist/len(TL),'share','حصة',
  f'license.redistribution_allowed == "yes": {f(tl_redist)} / {f(len(TL))} = {pc(tl_redist/len(TL))}',
  f'license.redistribution_allowed == "yes": {f(tl_redist)} / {f(len(TL))} = {pc(tl_redist/len(TL))}',
  'Absent flags are treated as "not stated", never as "yes".',
  'الوسوم الغائبة تُعامل كـ«غير مذكورة» ولا تُعامل كـ«نعم» أبداً.',
  f'Only {pc(tl_redist/len(TL))} of feeds state that redistribution is allowed: the registry cannot vouch for the rest.',
  f'{pc(tl_redist/len(TL))} فقط من التغذيات تنص على السماح بإعادة التوزيع: السجل لا يضمن الباقي.')
tl_comm=sum(1 for x in TL if x['commercial']=='yes')
a(5,'tl','Feeds that allow commercial use','التغذيات التي تسمح بالاستخدام التجاري','Feeds','تغذيات','Transitland Atlas','أطلس Transitland',2026,tl_comm/len(TL),'share','حصة',
  f'license.commercial_use_allowed == "yes": {f(tl_comm)} / {f(len(TL))} = {pc(tl_comm/len(TL))}',
  f'license.commercial_use_allowed == "yes": {f(tl_comm)} / {f(len(TL))} = {pc(tl_comm/len(TL))}',
  'Commercial permission is recorded per feed by the curator; it is not derived from the SPDX identifier.',
  'الإذن التجاري يسجّله أمين الأطلس لكل تغذية؛ ولا يُستنتج من معرّف SPDX.',
  f'{pc(tl_comm/len(TL))} of feeds explicitly allow commercial use, so a product built on the rest needs permission first.',
  f'{pc(tl_comm/len(TL))} من التغذيات تسمح صراحة بالاستخدام التجاري، فأي منتج مبني على الباقي يحتاج إذناً أولاً.')
tl_spdx=sum(1 for x in TL if x['spdx'])
a(5,'tl','Feeds with a declared SPDX licence','التغذيات ذات ترخيص SPDX معلن','Feeds','تغذيات','Transitland Atlas','أطلس Transitland',2026,tl_spdx/len(TL),'share','حصة',
  f'license.spdx_identifier present: {f(tl_spdx)} / {f(len(TL))} = {pc(tl_spdx/len(TL))}',
  f'license.spdx_identifier موجود: {f(tl_spdx)} / {f(len(TL))} = {pc(tl_spdx/len(TL))}',
  'SPDX is a standard identifier; its absence leaves the terms to free-text attribution text.',
  'SPDX معرّف قياسي؛ غيابه يترك الشروط لنص الإسناد الحر.',
  f'Only {pc(tl_spdx/len(TL))} of feeds carry a standard SPDX identifier, so licence comparison across feeds is partly guesswork.',
  f'{pc(tl_spdx/len(TL))} فقط من التغذيات تحمل معرّف SPDX قياسياً، فمقارنة التراخيص بين التغذيات جزئياً اجتهاد.')
tl_noatt=sum(1 for x in TL if x['no_attrib']=='yes')
a(5,'tl','Feeds usable without attribution','التغذيات القابلة للاستخدام دون إسناد','Feeds','تغذيات','Transitland Atlas','أطلس Transitland',2026,tl_noatt/len(TL),'share','حصة',
  f'license.use_without_attribution == "yes": {f(tl_noatt)} / {f(len(TL))} = {pc(tl_noatt/len(TL))}',
  f'license.use_without_attribution == "yes": {f(tl_noatt)} / {f(len(TL))} = {pc(tl_noatt/len(TL))}',
  'A feed can allow attribution-free use and still require a licence notice; the flags are independent.',
  'قد تسمح التغذية بالاستخدام بلا إسناد وتطلب إشعار ترخيص؛ الوسوم مستقلة.',
  f'{pc(tl_noatt/len(TL))} of feeds need no attribution, so most deployments must carry credit lines.',
  f'{pc(tl_noatt/len(TL))} من التغذيات لا تحتاج إسناداً، فمعظم عمليات النشر يجب أن تحمل سطر إسناد.')
a(5,'tdc','TDC datasets with no specified licence','مجموعات TDC بلا ترخيص محدّد','Datasets','مجموعات','Transport Data Commons','Transport Data Commons',2026,tdc_nospec/len(TDC),'share','حصة',
  f'"License Not Specified": {f(tdc_nospec)} / {f(len(TDC))} = {pc(tdc_nospec/len(TDC))}',
  f'"License Not Specified": {f(tdc_nospec)} / {f(len(TDC))} = {pc(tdc_nospec/len(TDC))}',
  'Counted on license_title exactly as stored, including rows with no licence field at all (reported separately in A060).',
  'يُعدّ على license_title كما هو مخزّن، بما فيه السطور بلا حقل ترخيص (تُعرض منفصلة في A060).',
  f'{pc(tdc_nospec/len(TDC))} of TDC datasets state no licence, which makes them unusable for a published product without a request.',
  f'{pc(tdc_nospec/len(TDC))} من مجموعات TDC لا تحدّد ترخيصاً، وهذا يجعلها غير قابلة للاستخدام في منتج منشور دون طلب إذن.')
a(5,'tdc','TDC datasets under CC-BY 4.0','مجموعات TDC بترخيص CC-BY 4.0','Datasets','مجموعات','Transport Data Commons','Transport Data Commons',2026,tdc_ccby/len(TDC),'share','حصة',
  f'license_id == CC-BY-4.0: {f(tdc_ccby)} / {f(len(TDC))} = {pc(tdc_ccby/len(TDC))}',
  f'license_id == CC-BY-4.0: {f(tdc_ccby)} / {f(len(TDC))} = {pc(tdc_ccby/len(TDC))}',
  'CC-BY requires attribution; it is open but not attribution-free.',
  'CC-BY يتطلب الإسناد؛ فهو مفتوح لكنه ليس بلا إسناد.',
  f'CC-BY 4.0 covers {pc(tdc_ccby/len(TDC))} of TDC, the single most common usable licence.',
  f'يغطي CC-BY 4.0 نسبة {pc(tdc_ccby/len(TDC))} من TDC، وهو الترخيص القابل للاستخدام الأكثر شيوعاً.')
a(5,'tdc','TDC datasets with an empty licence field','مجموعات TDC بحقل ترخيص فارغ','Datasets','مجموعات','Transport Data Commons','Transport Data Commons',2026,tdc_none,'datasets','مجموعة',
  f'license_title is null/empty = {f(tdc_none)} of {f(len(TDC))} = {pc(tdc_none/len(TDC))}',
  f'license_title فارغ = {f(tdc_none)} من {f(len(TDC))} = {pc(tdc_none/len(TDC))}',
  'Different from "License Not Specified", which is an explicit value chosen by the publisher.',
  'يختلف عن «License Not Specified» وهي قيمة صريحة يختارها الناشر.',
  f'{f(tdc_none)} datasets carry no licence value at all, a second and quieter kind of licence gap.',
  f'{f(tdc_none)} مجموعة بلا أي قيمة ترخيص، وهي فجوة ترخيص ثانية وأهدأ.')
a(5,'tdc','TDC datasets flagged open by the portal','مجموعات TDC الموسومة كمفتوحة','Datasets','مجموعات','Transport Data Commons','Transport Data Commons',2026,sum(1 for d in TDC if d['isopen'])/len(TDC),'share','حصة',
  f'isopen == true: {f(sum(1 for d in TDC if d["isopen"]))} / {f(len(TDC))} = {pc(sum(1 for d in TDC if d["isopen"])/len(TDC))}',
  f'isopen == true: {f(sum(1 for d in TDC if d["isopen"]))} / {f(len(TDC))} = {pc(sum(1 for d in TDC if d["isopen"])/len(TDC))}',
  'isopen is the portal\'s own flag and does not always match license_id; the mismatch is counted in A063.',
  'isopen وسم البوابة نفسها ولا يطابق license_id دائماً؛ التعارض يُعدّ في A063.',
  f'{pc(sum(1 for d in TDC if d["isopen"])/len(TDC))} of datasets are flagged open by the portal.',
  f'{pc(sum(1 for d in TDC if d["isopen"])/len(TDC))} من المجموعات موسومة كمفتوحة من البوابة.')
mism=sum(1 for d in TDC if d['isopen'] and (d['license_id'] or '').upper() not in ('CC-BY-4.0','CC0-1.0','ODC-ODBL','ODC-BY','CC-BY-SA-4.0','CC-BY-3.0','CC-BY-SA-3.0','ODC-PDDL'))
a(5,'tdc','Datasets flagged open without an open licence','مجموعات موسومة مفتوحة بلا ترخيص مفتوح','Datasets','مجموعات','Transport Data Commons','Transport Data Commons',2026,mism,'datasets','مجموعة',
  f'isopen == true AND license_id not in the open list = {f(mism)}',f'isopen == true و license_id ليس في قائمة المفتوح = {f(mism)}',
  'The open list is CC-BY/CC0/ODbL/ODC-BY/CC-BY-SA/PDDL; other licence names may also be open but are not machine-verifiable.',
  'قائمة المفتوح: CC-BY/CC0/ODbL/ODC-BY/CC-BY-SA/PDDL؛ تراخيص أخرى قد تكون مفتوحة لكنها غير قابلة للتحقق آلياً.',
  f'{f(mism)} datasets are flagged open while their licence identifier says otherwise: a metadata conflict a user must resolve before publishing.',
  f'{f(mism)} مجموعة موسومة مفتوحة بينما معرّف ترخيصها يقول غير ذلك: تعارض وصفي يجب حلّه قبل النشر.')
a(5,'wb','Open licences in the World Bank listing','التراخيص المفتوحة في قائمة البنك الدولي','Share','الحصة','World Bank listing on TDC','قائمة البنك الدولي في TDC',2026,sum(1 for d in WBT if (d['license_id'] or '').upper() in ('CC-BY-4.0','CC0-1.0','ODC-ODBL','ODC-BY','CC-BY-SA-4.0'))/len(WBT),'share','حصة',
  f'{f(sum(1 for d in WBT if (d["license_id"] or "").upper() in ("CC-BY-4.0","CC0-1.0","ODC-ODBL","ODC-BY","CC-BY-SA-4.0")))} / {f(len(WBT))} = {pc(sum(1 for d in WBT if (d["license_id"] or "").upper() in ("CC-BY-4.0","CC0-1.0","ODC-ODBL","ODC-BY","CC-BY-SA-4.0"))/len(WBT))}',
  f'{f(sum(1 for d in WBT if (d["license_id"] or "").upper() in ("CC-BY-4.0","CC0-1.0","ODC-ODBL","ODC-BY","CC-BY-SA-4.0")))} / {f(len(WBT))} = {pc(sum(1 for d in WBT if (d["license_id"] or "").upper() in ("CC-BY-4.0","CC0-1.0","ODC-ODBL","ODC-BY","CC-BY-SA-4.0"))/len(WBT))}',
  'The World Bank slice inherits the licence metadata TDC stores for each row.',
  'شريحة البنك الدولي ترث بيانات الترخيص التي يخزّنها TDC لكل سطر.',
  f'{pc(sum(1 for d in WBT if (d["license_id"] or "").upper() in ("CC-BY-4.0","CC0-1.0","ODC-ODBL","ODC-BY","CC-BY-SA-4.0"))/len(WBT))} of World Bank datasets carry an open licence, against {pc(tdc_open/len(TDC))} for TDC as a whole.',
  f'{pc(sum(1 for d in WBT if (d["license_id"] or "").upper() in ("CC-BY-4.0","CC0-1.0","ODC-ODBL","ODC-BY","CC-BY-SA-4.0"))/len(WBT))} من مجموعات البنك الدولي بترخيص مفتوح، مقابل {pc(tdc_open/len(TDC))} في TDC كله.')
a(5,'omd','Licences published by OpenMobilityData','التراخيص المنشورة في OpenMobilityData','Licence fields','حقول الترخيص','OpenMobilityData (archived)','OpenMobilityData (مؤرشف)',2025,0,'licence fields','حقل ترخيص',
  'licence fields in the archived listing = 0 (columns are provider and location only)',
  'حقول الترخيص في القائمة المؤرشفة = 0 (الأعمدة المزوّد والموقع فقط)',
  'Provider detail pages may have carried terms, but the browse listing did not, and those pages were not part of the catalogue view.',
  'قد تكون صفحات المزوّدين حملت شروطاً، لكن قائمة التصفح لم تحملها، وتلك الصفحات ليست ضمن عرض الكتالوج.',
  'The deprecated catalogue published no licence field in its listing, so no licence analysis is possible for it: this app reports zero rather than inferring.',
  'الكتالوج المهجور لم ينشر أي حقل ترخيص في قائمته، فلا يمكن تحليل تراخيصه: يُبلَّغ صفر بدل الاستنتاج.')
a(5,'all','Openness gap between the two live catalogues','فجوة الانفتاح بين الكتالوجين الحيّين','Percentage points','نقاط مئوية','Transitland vs TDC','Transitland مقابل TDC',2026,(tdc_open/len(TDC)-tl_redist/len(TL))*100,'percentage points','نقطة مئوية',
  f'TDC open share {pc(tdc_open/len(TDC))} - Transitland redistribution-allowed share {pc(tl_redist/len(TL))} = {(tdc_open/len(TDC)-tl_redist/len(TL))*100:.1f} pp',
  f'حصة TDC المفتوحة {pc(tdc_open/len(TDC))} - حصة Transitland المسموح بإعادة توزيعها {pc(tl_redist/len(TL))} = {(tdc_open/len(TDC)-tl_redist/len(TL))*100:.1f} نقطة',
  'The two measures are close but not identical: TDC records licence identifiers, Transitland records reuse flags.',
  'المقياسان متقاربان لكن غير متطابقين: TDC يسجّل معرّفات تراخيص، وTransitland يسجّل وسوم إعادة استخدام.',
  f'TDC\'s open-licence share is {(tdc_open/len(TDC)-tl_redist/len(TL))*100:.1f} percentage points {cmpe(tdc_open/len(TDC),tl_redist/len(TL))} Transitland\'s redistribution share.',
  f'حصة TDC للتراخيص المفتوحة {cmpa(tdc_open/len(TDC),tl_redist/len(TL))} حصة Transitland لإعادة التوزيع بـ{(tdc_open/len(TDC)-tl_redist/len(TL))*100:.1f} نقطة مئوية.')
ar_tdc_set=[d for d in TDC if any(g in ARAB for g in d['geos'])]
ar_nospec=sum(1 for d in ar_tdc_set if (d['license_title'] or '')=='License Not Specified')
a(5,'tdc','Arab datasets with no specified licence','مجموعات عربية بلا ترخيص محدّد','Datasets','مجموعات','Arab region','المنطقة العربية',2026,ar_nospec/max(1,len(ar_tdc_set)),'share','حصة',
  f'Arab datasets with "License Not Specified" = {f(ar_nospec)} / {f(len(ar_tdc_set))} = {pc(ar_nospec/max(1,len(ar_tdc_set)))}',
  f'المجموعات العربية بـ«License Not Specified» = {f(ar_nospec)} / {f(len(ar_tdc_set))} = {pc(ar_nospec/max(1,len(ar_tdc_set)))}',
  'Counts datasets, not country-dataset pairs.',
  'يعدّ المجموعات لا أزواج (دولة، مجموعة).',
  f'{pc(ar_nospec/max(1,len(ar_tdc_set)))} of datasets touching the Arab region state no licence.',
  f'{pc(ar_nospec/max(1,len(ar_tdc_set)))} من المجموعات التي تمسّ المنطقة العربية لا تحدّد ترخيصاً.')
a(5,'tl','Egypt\'s feed licence','ترخيص تغذية مصر','Flags','الوسوم','Egypt','مصر',2026,sum(1 for x in TL if x['iso3']=='EGY' and x['has_license']),'feeds with licence','تغذية بترخيص',
  f'Cairo Metro record has license block: {f(sum(1 for x in TL if x["iso3"]=="EGY" and x["has_license"]))} of {f(eg_tl)}',
  f'سجل مترو القاهرة يحمل كتلة ترخيص: {f(sum(1 for x in TL if x["iso3"]=="EGY" and x["has_license"]))} من {f(eg_tl)}',
  'A single feed makes this a statement about one record, not about Egypt.',
  'تغذية واحدة تجعل هذا حكماً على سجل واحد لا على مصر.',
  f'Egypt\'s only catalogued feed carries a licence block: {f(sum(1 for x in TL if x["iso3"]=="EGY" and x["has_license"]))} of {f(eg_tl)}.',
  f'تغذية مصر الوحيدة تحمل كتلة ترخيص: {f(sum(1 for x in TL if x["iso3"]=="EGY" and x["has_license"]))} من {f(eg_tl)}.')

# ---------- Section 6: formats and real-time ----------
fmt=collections.Counter(x for d in TDC for x in d['formats'])
tdc_csv=sum(1 for d in TDC if 'CSV' in d['formats'])
tdc_xlsx=sum(1 for d in TDC if 'XLSX' in d['formats'] or 'XLS' in d['formats'])
tdc_zip=sum(1 for d in TDC if 'ZIP' in d['formats'])
tdc_geo=sum(1 for d in TDC if any(x in d['formats'] for x in ('GEOJSON','SHP','GPKG','KML')))
tdc_nores=sum(1 for d in TDC if d['n_res']==0)
a(6,'tl','Spec mix of the Transitland registry','مزيج المواصفات في سجل Transitland','Share','الحصة','Transitland Atlas','أطلس Transitland',2026,by_spec['gtfs']/len(TL),'share GTFS','حصة GTFS',
  f'gtfs {f(by_spec["gtfs"])} / {f(len(TL))} = {pc(by_spec["gtfs"]/len(TL))}',f'gtfs {f(by_spec["gtfs"])} / {f(len(TL))} = {pc(by_spec["gtfs"]/len(TL))}',
  'Records, not agencies; one agency can hold several records.',
  'سجلات لا وكالات؛ قد تحمل وكالة واحدة عدة سجلات.',
  f'GTFS static is {pc(by_spec["gtfs"]/len(TL))}, GBFS {pc(by_spec["gbfs"]/len(TL))} and GTFS-RT {pc(by_spec["gtfs-rt"]/len(TL))}.',
  f'GTFS الثابت {pc(by_spec["gtfs"]/len(TL))}، وGBFS {pc(by_spec["gbfs"]/len(TL))}، وGTFS-RT {pc(by_spec["gtfs-rt"]/len(TL))}.')
a(6,'tl','Static feeds that also publish real-time','التغذيات الثابتة التي تنشر الزمن الحقيقي أيضاً','Feeds','تغذيات','Transitland Atlas','أطلس Transitland',2026,tl_rt/tl_gtfs,'share','حصة',
  f'gtfs feeds with any realtime_* URL = {f(tl_rt)} / {f(tl_gtfs)} = {pc(tl_rt/tl_gtfs)}',
  f'تغذيات gtfs ذات أي رابط realtime_* = {f(tl_rt)} / {f(tl_gtfs)} = {pc(tl_rt/tl_gtfs)}',
  'A URL in the record does not prove the endpoint is alive; reachability was not tested. Realtime URLs are counted only on records whose spec is gtfs.',
  'وجود الرابط في السجل لا يثبت أن الخدمة تعمل؛ لم يُختبر الاتصال. تُحسب روابط الزمن الحقيقي فقط في السجلات التي مواصفتها gtfs.',
  f'{pc(tl_rt/tl_gtfs)} of static GTFS records carry a realtime URL: in this Atlas real-time endpoints live in separate gtfs-rt records ({f(by_spec["gtfs-rt"])} of them), so real-time coverage has to be measured across records, not inside one.',
  f'{pc(tl_rt/tl_gtfs)} من سجلات GTFS الثابتة تحمل رابط زمن حقيقي: في هذا الأطلس تعيش نقاط الزمن الحقيقي في سجلات gtfs-rt منفصلة ({f(by_spec["gtfs-rt"])} سجلاً)، فتُقاس تغطية الزمن الحقيقي عبر السجلات لا داخل سجل واحد.')
a(6,'tl','Average real-time endpoints per real-time feed','متوسط نقاط الزمن الحقيقي لكل تغذية','Endpoints','نقاط','Transitland Atlas','أطلس Transitland',2026,sum(x['rt_kinds'] for x in TL)/max(1,sum(1 for x in TL if x['rt_kinds'])),'endpoints','نقطة',
  f'sum of realtime_* keys ({f(sum(x["rt_kinds"] for x in TL))}) / feeds with any ({f(sum(1 for x in TL if x["rt_kinds"]))}) = {sum(x["rt_kinds"] for x in TL)/max(1,sum(1 for x in TL if x["rt_kinds"])):.2f}',
  f'مجموع مفاتيح realtime_* ({f(sum(x["rt_kinds"] for x in TL))}) / التغذيات التي تحمل أياً منها ({f(sum(1 for x in TL if x["rt_kinds"]))}) = {sum(x["rt_kinds"] for x in TL)/max(1,sum(1 for x in TL if x["rt_kinds"])):.2f}',
  'Counts declared endpoint types (trip updates, vehicle positions, alerts), not streams.',
  'يعدّ أنواع النقاط المعلنة (تحديثات الرحلات، مواقع المركبات، التنبيهات) لا البثّات.',
  f'Real-time feeds declare {sum(x["rt_kinds"] for x in TL)/max(1,sum(1 for x in TL if x["rt_kinds"])):.2f} endpoint types on average, mostly trip updates and vehicle positions.',
  f'تعلن تغذيات الزمن الحقيقي {sum(x["rt_kinds"] for x in TL)/max(1,sum(1 for x in TL if x["rt_kinds"])):.2f} نوع نقطة في المتوسط، أغلبه تحديثات الرحلات ومواقع المركبات.')
a(6,'tdc','TDC resources in CSV','موارد TDC بصيغة CSV','Datasets','مجموعات','Transport Data Commons','Transport Data Commons',2026,tdc_csv/len(TDC),'share','حصة',
  f'datasets with at least one CSV resource = {f(tdc_csv)} / {f(len(TDC))} = {pc(tdc_csv/len(TDC))}',
  f'مجموعات فيها مورد CSV واحد على الأقل = {f(tdc_csv)} / {f(len(TDC))} = {pc(tdc_csv/len(TDC))}',
  'One CSV is enough to count the dataset; other resources may dominate it.',
  'مورد CSV واحد يكفي لعدّ المجموعة؛ قد تهيمن موارد أخرى عليها.',
  f'{pc(tdc_csv/len(TDC))} of TDC datasets offer CSV, the format a script can read without Excel.',
  f'{pc(tdc_csv/len(TDC))} من مجموعات TDC تتيح CSV، وهي الصيغة التي يقرأها السكربت دون Excel.')
a(6,'tdc','TDC resources in XLSX/XLS','موارد TDC بصيغة XLSX/XLS','Datasets','مجموعات','Transport Data Commons','Transport Data Commons',2026,tdc_xlsx/len(TDC),'share','حصة',
  f'datasets with XLSX or XLS = {f(tdc_xlsx)} / {f(len(TDC))} = {pc(tdc_xlsx/len(TDC))}',
  f'مجموعات فيها XLSX أو XLS = {f(tdc_xlsx)} / {f(len(TDC))} = {pc(tdc_xlsx/len(TDC))}',
  'Excel is human-friendly and machine-hostile; counts reflect declared resource formats.',
  'Excel صديق للبشر ومعادٍ للآلة؛ العدّ يعكس صيغ الموارد المعلنة.',
  f'{pc(tdc_xlsx/len(TDC))} of datasets come as Excel workbooks, which need conversion before analysis.',
  f'{pc(tdc_xlsx/len(TDC))} من المجموعات تأتي كملفات Excel تحتاج تحويلاً قبل التحليل.')
a(6,'tdc','TDC datasets that ship as archives','مجموعات TDC التي تُوزّع كأرشيفات','Datasets','مجموعات','Transport Data Commons','Transport Data Commons',2026,tdc_zip/len(TDC),'share','حصة',
  f'datasets with a ZIP resource = {f(tdc_zip)} / {f(len(TDC))} = {pc(tdc_zip/len(TDC))}',
  f'مجموعات فيها مورد ZIP = {f(tdc_zip)} / {f(len(TDC))} = {pc(tdc_zip/len(TDC))}',
  'A ZIP may hold a whole folder of files; size and content are not inspected here.',
  'قد يحتوي ZIP مجلداً كاملاً؛ لا يُفحص الحجم أو المحتوى هنا.',
  f'{pc(tdc_zip/len(TDC))} of datasets ship as archives, mostly geospatial exports.',
  f'{pc(tdc_zip/len(TDC))} من المجموعات تُوزّع كأرشيفات، وأغلبها صادرات جغرافية.')
a(6,'tdc','TDC datasets with a geospatial resource','مجموعات TDC ذات مورد جغرافي','Datasets','مجموعات','Transport Data Commons','Transport Data Commons',2026,tdc_geo/len(TDC),'share','حصة',
  f'datasets with GeoJSON/SHP/GPKG/KML = {f(tdc_geo)} / {f(len(TDC))} = {pc(tdc_geo/len(TDC))}',
  f'مجموعات فيها GeoJSON/SHP/GPKG/KML = {f(tdc_geo)} / {f(len(TDC))} = {pc(tdc_geo/len(TDC))}',
  'Format labels are as published; a mislabelled file is not detected.',
  'تسميات الصيغ كما نُشرت؛ لا يُكتشف الملف المسمّى خطأً.',
  f'{pc(tdc_geo/len(TDC))} of datasets include a geospatial file, useful for mapping stops and routes.',
  f'{pc(tdc_geo/len(TDC))} من المجموعات تتضمن ملفاً جغرافياً مفيداً لرسم المواقف والخطوط.')
a(6,'tdc','TDC datasets with no downloadable resource','مجموعات TDC بلا مورد قابل للتنزيل','Datasets','مجموعات','Transport Data Commons','Transport Data Commons',2026,tdc_nores,'datasets','مجموعة',
  f'datasets with num_resources == 0 = {f(tdc_nores)} of {f(len(TDC))} = {pc(tdc_nores/len(TDC))}',
  f'مجموعات ذات num_resources == 0 = {f(tdc_nores)} من {f(len(TDC))} = {pc(tdc_nores/len(TDC))}',
  'A dataset with zero resources is a bookmark to a report or a portal, not data.',
  'المجموعة بلا موارد هي إشارة إلى تقرير أو بوابة، لا بيانات.',
  f'{f(tdc_nores)} datasets ({pc(tdc_nores/len(TDC))}) carry no file at all.',
  f'{f(tdc_nores)} مجموعة ({pc(tdc_nores/len(TDC))}) بلا أي ملف.')
a(6,'tdc','Median resources per TDC dataset','وسيط الموارد لكل مجموعة','Resources','موارد','Transport Data Commons','Transport Data Commons',2026,med([d['n_res'] for d in TDC]),'resources','مورد',
  f'median of num_resources = {f(med([d["n_res"] for d in TDC]))}',f'وسيط num_resources = {f(med([d["n_res"] for d in TDC]))}',
  'Median, not mean, because a few datasets carry dozens of files.',
  'الوسيط لا المتوسط لأن قليلاً من المجموعات تحمل عشرات الملفات.',
  f'The median dataset carries {f(med([d["n_res"] for d in TDC]))} resource while the mean is {sum(d["n_res"] for d in TDC)/len(TDC):.2f}.',
  f'المجموعة الوسيطة تحمل {f(med([d["n_res"] for d in TDC]))} مورداً بينما المتوسط {sum(d["n_res"] for d in TDC)/len(TDC):.2f}.')
eg_fmt=collections.Counter(x for d in TDC if 'egy' in d['geos'] for x in d['formats'])
a(6,'tdc','Egypt datasets by file format','مجموعات مصر حسب صيغة الملف','Formats','صيغ','Egypt','مصر',2026,len(eg_fmt),'formats','صيغة',
  f'distinct formats across Egypt datasets = {f(len(eg_fmt))}',f'الصيغ المميزة في مجموعات مصر = {f(len(eg_fmt))}',
  'Formats are per resource; a dataset can appear under several.',
  'الصيغ لكل مورد؛ قد تظهر المجموعة بأكثر من صيغة.',
  f'Egypt datasets use {f(len(eg_fmt))} formats, led by {", ".join(f"{k} ({v})" for k,v in eg_fmt.most_common(4))}.',
  f'مجموعات مصر تستخدم {f(len(eg_fmt))} صيغة، أولاها {", ".join(f"{k} ({v})" for k,v in eg_fmt.most_common(4))}.')
eg_gtfs_titles=sum(1 for d in TDC if 'egy' in d['geos'] and 'GTFS' in (d['title'] or ''))
a(6,'tdc','Egypt GTFS datasets against Egypt feed records','مجموعات GTFS المصرية مقابل سجلات التغذية المصرية','Datasets','مجموعات','Egypt','مصر',2026,eg_gtfs_titles,'datasets','مجموعة',
  f'TDC Egypt datasets with GTFS in title = {f(eg_gtfs_titles)}; Transitland Egypt feeds = {f(eg_tl)}',
  f'مجموعات مصر في TDC بعنوان يحوي GTFS = {f(eg_gtfs_titles)}؛ تغذيات مصر في Transitland = {f(eg_tl)}',
  'The two numbers count different things: dataset rows versus feed records.',
  'العددان يقيسان شيئين مختلفين: سطور مجموعات مقابل سجلات تغذية.',
  f'TDC advertises {f(eg_gtfs_titles)} Egypt GTFS datasets but Transitland catalogues {f(eg_tl)}: Egypt\'s GTFS is documented far better than it is registered.',
  f'يعلن TDC {f(eg_gtfs_titles)} مجموعة GTFS مصرية بينما يفهرس Transitland {f(eg_tl)}: توثيق GTFS المصري أفضل بكثير من تسجيله.')
a(6,'tl','Feeds carrying historic URLs','التغذيات التي تحمل روابط تاريخية','Feeds','تغذيات','Transitland Atlas','أطلس Transitland',2026,sum(1 for x in TL if x['n_historic']>0)/len(TL),'share','حصة',
  f'feeds with static_historic[] non-empty = {f(sum(1 for x in TL if x["n_historic"]>0))} / {f(len(TL))} = {pc(sum(1 for x in TL if x["n_historic"]>0)/len(TL))}',
  f'تغذيات ذات static_historic[] غير فارغة = {f(sum(1 for x in TL if x["n_historic"]>0))} / {f(len(TL))} = {pc(sum(1 for x in TL if x["n_historic"]>0)/len(TL))}',
  'Historic URLs record churn; they are not necessarily live.',
  'الروابط التاريخية تسجّل التغيّر؛ وليست بالضرورة عاملة.',
  f'{pc(sum(1 for x in TL if x["n_historic"]>0)/len(TL))} of feeds have changed URL at least once, so hard-coded endpoints rot.',
  f'{pc(sum(1 for x in TL if x["n_historic"]>0)/len(TL))} من التغذيات غيّرت رابطها مرة على الأقل، فالروابط المثبّتة تتقادم.')
a(6,'tl','Feeds flagged as unstable','التغذيات الموسومة كغير مستقرة','Feeds','تغذيات','Transitland Atlas','أطلس Transitland',2026,sum(1 for x in TL if x['unstable']),'feeds','تغذية',
  f'tags.unstable_url == "true" = {f(sum(1 for x in TL if x["unstable"]))}',f'tags.unstable_url == "true" = {f(sum(1 for x in TL if x["unstable"]))}',
  'The flag is a curator judgement, not a measured failure rate.',
  'الوسم حكم أمين السجل لا معدل فشل مقيس.',
  f'{f(sum(1 for x in TL if x["unstable"]))} feeds are explicitly flagged unstable, a small but honest warning list.',
  f'{f(sum(1 for x in TL if x["unstable"]))} تغذية موسومة صراحة كغير مستقرة، وهي قائمة تحذير صغيرة لكن صادقة.')

# ---------- Section 7: freshness ----------
freq=collections.Counter(d['frequency'] for d in TDC)
a(7,'tdc','TDC datasets with no update frequency','مجموعات TDC بلا وتيرة تحديث','Datasets','مجموعات','Transport Data Commons','Transport Data Commons',2026,freq[None]/len(TDC),'share','حصة',
  f'frequency is null = {f(freq[None])} / {f(len(TDC))} = {pc(freq[None]/len(TDC))}',
  f'frequency فارغ = {f(freq[None])} / {f(len(TDC))} = {pc(freq[None]/len(TDC))}',
  'Null is different from "not_planned", which is a deliberate choice.',
  'الفارغ يختلف عن «not_planned» وهو خيار مقصود.',
  f'{pc(freq[None]/len(TDC))} of TDC datasets state no update frequency at all.',
  f'{pc(freq[None]/len(TDC))} من مجموعات TDC لا تحدّد وتيرة تحديث.')
a(7,'tdc','TDC datasets marked not planned for update','مجموعات TDC الموسومة بأن التحديث غير مخطط','Datasets','مجموعات','Transport Data Commons','Transport Data Commons',2026,freq['not_planned']/len(TDC),'share','حصة',
  f'frequency == not_planned = {f(freq["not_planned"])} / {f(len(TDC))} = {pc(freq["not_planned"]/len(TDC))}',
  f'frequency == not_planned = {f(freq["not_planned"])} / {f(len(TDC))} = {pc(freq["not_planned"]/len(TDC))}',
  'Not planned means the publisher does not intend to refresh the file.',
  'غير المخطط يعني أن الناشر لا ينوي تحديث الملف.',
  f'{pc(freq["not_planned"]/len(TDC))} of datasets are one-off files that will not be refreshed.',
  f'{pc(freq["not_planned"]/len(TDC))} من المجموعات ملفات لمرة واحدة لن تُحدَّث.')
a(7,'tdc','TDC datasets updated annually','مجموعات TDC التي تُحدَّث سنوياً','Datasets','مجموعات','Transport Data Commons','Transport Data Commons',2026,freq['annually']/len(TDC),'share','حصة',
  f'frequency == annually = {f(freq["annually"])} / {f(len(TDC))} = {pc(freq["annually"]/len(TDC))}',
  f'frequency == annually = {f(freq["annually"])} / {f(len(TDC))} = {pc(freq["annually"]/len(TDC))}',
  'Annual refresh is the highest cadence that most official statistics offer.',
  'التحديث السنوي أعلى وتيرة تقدّمها معظم الإحصاءات الرسمية.',
  f'Only {f(freq["annually"])} datasets ({pc(freq["annually"]/len(TDC))}) are refreshed annually.',
  f'{f(freq["annually"])} مجموعة فقط ({pc(freq["annually"]/len(TDC))}) تُحدَّث سنوياً.')
a(7,'tdc','TDC datasets updated as needed','مجموعات TDC التي تُحدَّث عند الحاجة','Datasets','مجموعات','Transport Data Commons','Transport Data Commons',2026,freq['as_needed']/len(TDC),'share','حصة',
  f'frequency == as_needed = {f(freq["as_needed"])} / {f(len(TDC))} = {pc(freq["as_needed"]/len(TDC))}',
  f'frequency == as_needed = {f(freq["as_needed"])} / {f(len(TDC))} = {pc(freq["as_needed"]/len(TDC))}',
  '"As needed" is not a schedule; it cannot be relied on for a live product.',
  '«عند الحاجة» ليست جدولاً؛ لا يمكن الاعتماد عليها لمنتج حيّ.',
  f'{pc(freq["as_needed"]/len(TDC))} of datasets update "as needed", which in practice means unpredictably.',
  f'{pc(freq["as_needed"]/len(TDC))} من المجموعات تُحدَّث «عند الحاجة»، أي بشكل غير متوقع عملياً.')
mods=[d['modified'][:10] for d in TDC if d['modified']]
from datetime import date
recent=sum(1 for m in mods if m>='2026-09-27')
a(7,'tdc','TDC datasets touched in the last 90 days','مجموعات TDC المعدّلة في آخر 90 يوماً','Datasets','مجموعات','Transport Data Commons','Transport Data Commons',2026,recent/len(TDC),'share','حصة',
  f'metadata_modified >= 2026-09-27: {f(recent)} / {f(len(TDC))} = {pc(recent/len(TDC))}',
  f'metadata_modified >= 2026-09-27: {f(recent)} / {f(len(TDC))} = {pc(recent/len(TDC))}',
  'Metadata modification can be an edit of a title, not a data refresh.',
  'تعديل البيانات الوصفية قد يكون تعديل عنوان لا تحديث بيانات.',
  f'{pc(recent/len(TDC))} of datasets had metadata changes in the last 90 days.',
  f'{pc(recent/len(TDC))} من المجموعات شهدت تعديلات وصفية في آخر 90 يوماً.')
a(7,'tdc','Median age of TDC metadata','وسيط عمر البيانات الوصفية في TDC','Days','أيام','Transport Data Commons','Transport Data Commons',2026,(date(2026,12,26)-date.fromisoformat(sorted(mods)[len(mods)//2])).days,'days','يوم',
  f'2026-12-26 minus median(metadata_modified) = {(date(2026,12,26)-date.fromisoformat(sorted(mods)[len(mods)//2])).days} days',
  f'2026-12-26 ناقص وسيط(metadata_modified) = {(date(2026,12,26)-date.fromisoformat(sorted(mods)[len(mods)//2])).days} يوماً',
  'Computed on metadata timestamps, which the portal updates for edits too.',
  'يُحسب على طوابع البيانات الوصفية التي تحدّثها البوابة عند أي تعديل.',
  f'The median TDC record was last touched {(date(2026,12,26)-date.fromisoformat(sorted(mods)[len(mods)//2])).days} days ago.',
  f'وسيط سجل TDC عُدّل قبل {(date(2026,12,26)-date.fromisoformat(sorted(mods)[len(mods)//2])).days} يوماً.')
ends=[d['t_end'][:4] for d in TDC if d['t_end'] and d['t_end'][:4].isdigit() and 1990<=int(d['t_end'][:4])<=2030]
a(7,'tdc','Median end year of TDC temporal coverage','وسيط سنة نهاية التغطية الزمنية في TDC','Year','سنة','Transport Data Commons','Transport Data Commons',2026,med([int(y) for y in ends]),'year','سنة',
  f'median of temporal_coverage_end years over {f(len(ends))} datasets = {f(med([int(y) for y in ends]))}',
  f'وسيط سنوات temporal_coverage_end على {f(len(ends))} مجموعة = {f(med([int(y) for y in ends]))}',
  'Only plausible years (1990-2030) are used; outliers are excluded and reported in A115.',
  'تُستخدم السنوات المعقولة (1990-2030) فقط؛ الشواذ مستبعدة وتُعرض في A115.',
  f'The median dataset ends in {f(med([int(y) for y in ends]))}, so half the catalogue stops before the present.',
  f'المجموعة الوسيطة تنتهي في {f(med([int(y) for y in ends]))}، فنصف الكتالوج يتوقف قبل الحاضر.')
a(7,'tdc','Egypt datasets that will never be updated','مجموعات مصر التي لن تُحدَّث','Datasets','مجموعات','Egypt','مصر',2026,sum(1 for d in TDC if 'egy' in d['geos'] and d['frequency']=='not_planned'),'datasets','مجموعة',
  f'Egypt datasets with frequency == not_planned = {f(sum(1 for d in TDC if "egy" in d["geos"] and d["frequency"]=="not_planned"))} of {f(eg_tdc)}',
  f'مجموعات مصر بـfrequency == not_planned = {f(sum(1 for d in TDC if "egy" in d["geos"] and d["frequency"]=="not_planned"))} من {f(eg_tdc)}',
  'A dataset can be refreshed in practice even if flagged not planned; the flag is the publisher\'s statement.',
  'قد تُحدَّث المجموعة عملياً رغم وسمها؛ الوسم تصريح الناشر.',
  f'{f(sum(1 for d in TDC if "egy" in d["geos"] and d["frequency"]=="not_planned"))} of {f(eg_tdc)} Egypt datasets are flagged as never to be updated.',
  f'{f(sum(1 for d in TDC if "egy" in d["geos"] and d["frequency"]=="not_planned"))} من {f(eg_tdc)} مجموعة مصرية موسومة بأنها لن تُحدَّث.')
created=sorted(d['created'][:7] for d in TDC if d['created'])
last12=[m for m in created if m>='2025-12']
a(7,'tdc','TDC datasets added in the last 12 months','مجموعات TDC المضافة في آخر 12 شهراً','Datasets','مجموعات','Transport Data Commons','Transport Data Commons',2026,len(last12),'datasets','مجموعة',
  f'metadata_created >= 2025-12: {f(len(last12))}',f'metadata_created >= 2025-12: {f(len(last12))}',
  'Creation date is the metadata record, not the data vintage.',
  'تاريخ الإنشاء للسجل الوصفي لا لعمر البيانات.',
  f'{f(len(last12))} datasets were added in the last 12 months, an average of {len(last12)/12:.1f} a month.',
  f'{f(len(last12))} مجموعة أُضيفت في آخر 12 شهراً، بمعدل {len(last12)/12:.1f} شهرياً.')
a(7,'omd','Age of the OpenMobilityData snapshot','عمر لقطة OpenMobilityData','Days','أيام','OpenMobilityData (archived)','OpenMobilityData (مؤرشف)',2025,(date(2026,12,26)-date(2025,12,5)).days,'days','يوم',
  f'2026-12-26 minus snapshot date 2025-12-05 = {(date(2026,12,26)-date(2025,12,5)).days} days',
  f'2026-12-26 ناقص تاريخ اللقطة 2025-12-05 = {(date(2026,12,26)-date(2025,12,5)).days} يوماً',
  'The catalogue stopped receiving updates in December 2025, so every count from it is a frozen 2025 view.',
  'توقف الكتالوج عن التحديث في ديسمبر 2025، فكل عدّ منه لقطة مجمّدة لعام 2025.',
  f'Its data is {(date(2026,12,26)-date(2025,12,5)).days} days old and will never improve.',
  f'بياناته عمرها {(date(2026,12,26)-date(2025,12,5)).days} يوماً ولن تتحسّن أبداً.')

# ---------- Section 8: duplication and overlap ----------
urls=collections.Counter(x['url'] for x in TL if x['url'])
dup_url=sum(1 for u,n in urls.items() if n>1)
a(8,'tl','Feeds sharing one download URL','تغذيات تتشارك رابط تنزيل واحداً','Feeds','تغذيات','Transitland Atlas','أطلس Transitland',2026,dup_url,'URLs','رابط',
  f'distinct static_current URLs with more than one feed = {f(dup_url)} of {f(len(urls))} distinct URLs',
  f'روابط static_current المميزة التي تحمل أكثر من تغذية = {f(dup_url)} من {f(len(urls))} رابطاً مميزاً',
  'Two records can legitimately point at one regional file; the count measures shared endpoints, not errors.',
  'قد يشير سجلان مشروعاً إلى ملف إقليمي واحد؛ العدّ يقيس نقاطاً مشتركة لا أخطاء.',
  f'{f(dup_url)} download URLs are shared by more than one feed record, a duplication signal worth de-duplicating before counting agencies.',
  f'{f(dup_url)} رابط تنزيل تتشاركه أكثر من تغذية، وهي إشارة تكرار تستحق التنقية قبل عدّ الوكالات.')
tl_ops=collections.Counter(n for x in TL for n in (x['op_names'] or []) if n)
a(8,'tl','Operator names attached to more than one feed','أسماء مشغّلين مرتبطة بأكثر من تغذية','Names','أسماء','Transitland Atlas','أطلس Transitland',2026,sum(1 for n,c in tl_ops.items() if c>1),'names','اسم',
  f'operator names appearing on 2+ feed records = {f(sum(1 for n,c in tl_ops.items() if c>1))} of {f(len(tl_ops))} names',
  f'أسماء المشغّلين الظاهرة على سجلين أو أكثر = {f(sum(1 for n,c in tl_ops.items() if c>1))} من {f(len(tl_ops))} اسماً',
  'Name matching is exact; spelling variants are not merged.',
  'مطابقة الأسماء حرفية؛ لا تُدمج الصيغ المختلفة.',
  f'{f(sum(1 for n,c in tl_ops.items() if c>1))} operator names appear on several records, typically a static feed plus its real-time twin.',
  f'{f(sum(1 for n,c in tl_ops.items() if c>1))} اسم مشغّل يظهر على عدة سجلات، عادةً تغذية ثابتة مع توأمها في الزمن الحقيقي.')
a(8,'tdc','Cairo GTFS datasets in TDC','مجموعات GTFS القاهرية في TDC','Datasets','مجموعات','Cairo','القاهرة',2026,sum(1 for d in TDC if 'Cairo' in (d['title'] or '') and 'GTFS' in (d['title'] or '')),'datasets','مجموعة',
  f'datasets with both "Cairo" and "GTFS" in the title = {f(sum(1 for d in TDC if "Cairo" in (d["title"] or "") and "GTFS" in (d["title"] or "")))}',
  f'عدد المجموعات التي يحوي عنوانها "Cairo" و"GTFS" = {f(sum(1 for d in TDC if "Cairo" in (d["title"] or "") and "GTFS" in (d["title"] or "")))}',
  'Several of these look like versions of the same feed (metro, road transport, combined); they are not deduplicated.',
  'يبدو أن عدة مجموعات منها نسخ من التغذية نفسها (مترو، نقل سطحي، مدمج)؛ لا تُزال التكرارات.',
  f'{f(sum(1 for d in TDC if "Cairo" in (d["title"] or "") and "GTFS" in (d["title"] or "")))} Cairo GTFS datasets exist in TDC, while Transitland catalogues one feed for the whole country.',
  f'توجد {f(sum(1 for d in TDC if "Cairo" in (d["title"] or "") and "GTFS" in (d["title"] or "")))} مجموعة GTFS قاهرية في TDC، بينما يفهرس Transitland تغذية واحدة لكل البلد.')
a(8,'tdc','Datasets claiming all Arab states','مجموعات تدّعي تغطية كل الدول العربية','Datasets','مجموعات','Arab region','المنطقة العربية',2026,sum(1 for d in TDC if sum(1 for g in d['geos'] if g in ARAB)>=22),'datasets','مجموعة',
  f'datasets whose geographies[] include all 22 Arab states = {f(sum(1 for d in TDC if sum(1 for g in d["geos"] if g in ARAB)>=22))}',
  f'عدد المجموعات التي تشمل geographies[] فيها الدول العربية الـ22 = {f(sum(1 for d in TDC if sum(1 for g in d["geos"] if g in ARAB)>=22))}',
  'Broad geography lists are often auto-generated and overstate real coverage.',
  'القوائم الجغرافية العريضة تُولَّد آلياً غالباً وتضخّم التغطية الحقيقية.',
  f'{f(sum(1 for d in TDC if sum(1 for g in d["geos"] if g in ARAB)>=22))} datasets claim all 22 Arab states at once, so country-level counts for them cannot be trusted as coverage evidence.',
  f'{f(sum(1 for d in TDC if sum(1 for g in d["geos"] if g in ARAB)>=22))} مجموعة تدّعي الدول العربية الـ22 كلها، فلا يمكن الاعتماد على العدّ القطري لها كدليل تغطية.')
titles=collections.Counter((d['title'] or '').strip().lower() for d in TDC)
dupt=[t for t,c in titles.items() if c>1 and t]
a(8,'tdc','Duplicate dataset titles in TDC','عناوين مجموعات مكررة في TDC','Titles','عناوين','Transport Data Commons','Transport Data Commons',2026,len(dupt),'titles','عنوان',
  f'distinct titles appearing 2+ times = {f(len(dupt))} of {f(len(titles))} distinct titles',
  f'عناوين مميزة تظهر مرتين أو أكثر = {f(len(dupt))} من {f(len(titles))} عنواناً مميزاً',
  'Identical titles may be different vintages or genuine duplicates; the app does not merge them.',
  'العناوين المتطابقة قد تكون إصدارات مختلفة أو تكراراً حقيقياً؛ لا يدمجها التطبيق.',
  f'{f(len(dupt))} titles appear more than once, so a naive dataset count overstates distinct data.',
  f'{f(len(dupt))} عنواناً يظهر أكثر من مرة، فالعدّ الساذج للمجموعات يضخّم البيانات المتميزة.')
mirror=sum(1 for x in TL if 'transit.land' in (x['url'] or ''))
a(8,'tl','Feeds served from Transitland\'s own mirror','تغذيات تُخدَم من مرآة Transitland نفسها','Feeds','تغذيات','Transitland Atlas','أطلس Transitland',2026,mirror,'feeds','تغذية',
  f'static_current host contains transit.land = {f(mirror)} of {f(len(TL))} = {pc(mirror/len(TL))}',
  f'نطاق static_current يحتوي transit.land = {f(mirror)} من {f(len(TL))} = {pc(mirror/len(TL))}',
  'A mirrored feed is re-hosted by Transitland; its original publisher URL may differ or be gone.',
  'التغذية المرآة يعيد Transitland استضافتها؛ رابط ناشرها الأصلي قد يختلف أو يكون مفقوداً.',
  f'{f(mirror)} feeds ({pc(mirror/len(TL))}) are served from Transitland\'s mirror, so the registry is also a distributor.',
  f'{f(mirror)} تغذية ({pc(mirror/len(TL))}) تُخدَم من مرآة Transitland، فالسجل موزّع أيضاً لا مفهرس فقط.')
tl_opset=set(n.strip().lower() for n in tl_ops)
omd_match=sum(1 for r in OMD if r['provider'].strip().lower() in tl_opset)
a(8,'omd','OpenMobilityData providers also named in Transitland','مزوّدو OpenMobilityData المذكورون أيضاً في Transitland','Providers','المزوّدون','OpenMobilityData vs Transitland','OpenMobilityData مقابل Transitland',2025,omd_match/len(OMD),'share','حصة',
  f'provider names exactly matching a Transitland operator name = {f(omd_match)} / {f(len(OMD))} = {pc(omd_match/len(OMD))}',
  f'أسماء المزوّدين المطابقة تماماً لاسم مشغّل في Transitland = {f(omd_match)} / {f(len(OMD))} = {pc(omd_match/len(OMD))}',
  'Exact name matching only; transliteration and branding differences hide real overlap, so this is a lower bound.',
  'مطابقة حرفية فقط؛ اختلاف النقل الحرفي والعلامات يخفي تقاطعاً حقيقياً، فهذا حد أدنى.',
  f'At least {pc(omd_match/len(OMD))} of deprecated-catalogue providers also appear by name in Transitland: the two catalogues overlapped substantially.',
  f'{pc(omd_match/len(OMD))} على الأقل من مزوّدي الكتالوج المهجور يظهرون بالاسم في Transitland: الكتالوجان تقاطعا كثيراً.')
a(8,'tdc','Egypt datasets that look like the same GTFS in several files','مجموعات مصر التي تبدو التغذية نفسها في ملفات عدة','Datasets','مجموعات','Egypt','مصر',2026,len([t for t in set(d['title'] for d in TDC if 'egy' in d['geos']) if 'GTFS' in (t or '')]),'datasets','مجموعة',
  f'distinct Egypt dataset titles containing GTFS = {f(len([t for t in set(d["title"] for d in TDC if "egy" in d["geos"]) if "GTFS" in (t or "")]))}',
  f'عناوين مجموعات مصرية مميزة تحوي GTFS = {f(len([t for t in set(d["title"] for d in TDC if "egy" in d["geos"]) if "GTFS" in (t or "")]))}',
  'Counted after removing identical titles; near-duplicates with different wording remain.',
  'بعد إزالة العناوين المتطابقة؛ تبقى النسخ المتقاربة بصياغات مختلفة.',
  f'{f(len([t for t in set(d["title"] for d in TDC if "egy" in d["geos"]) if "GTFS" in (t or "")]))} distinct Egypt GTFS titles suggest overlapping exports of the same network.',
  f'{f(len([t for t in set(d["title"] for d in TDC if "egy" in d["geos"]) if "GTFS" in (t or "")]))} عنواناً مميزاً لـGTFS مصري توحي بصادرات متداخلة للشبكة نفسها.')

# ---------- Section 9: coverage intensity ----------
def ratio_pairs(cat_count):
    out=[]
    for iso,n in cat_count.items():
        u=C.get(iso,{}).get('urban_pop')
        if u and u>0 and iso in C: out.append((iso,n/(u/1e6),n,u))
    return out
tl_pairs=ratio_pairs(tl_by_country)
world_med_ratio=med([r for _,r,_,_ in tl_pairs])
a(9,'tl','Median feeds per million urban residents (world)','وسيط التغذيات لكل مليون ساكن حضري (العالم)','Feeds per million','تغذية لكل مليون','World (resolved countries)','العالم (الدول المحدّدة)',2026,world_med_ratio,'feeds per million urban','تغذية لكل مليون حضري',
  f'median over {f(len(tl_pairs))} countries of (feeds / (urban_pop/1e6)) = {world_med_ratio:.3f}',
  f'وسيط {f(len(tl_pairs))} دولة لـ(التغذيات / (سكان الحضر/1,000,000)) = {world_med_ratio:.3f}',
  'Countries with no resolved feed are excluded, which raises the median; the ratio assumes one feed serves all urban residents.',
  'الدول بلا تغذية محدّدة مستبعدة، وهذا يرفع الوسيط؛ تفترض النسبة أن تغذية واحدة تخدم كل سكان الحضر.',
  f'The median resolved country has {world_med_ratio:.3f} feeds per million urban residents.',
  f'الدولة الوسيطة المحدّدة لديها {world_med_ratio:.3f} تغذية لكل مليون ساكن حضري.')
eg_ratio=eg_tl/(eg_urb/1e6)
a(9,'tl','Egypt against the world median','مصر مقابل الوسيط العالمي','Feeds per million','تغذية لكل مليون','Egypt','مصر',2026,eg_ratio,'feeds per million urban','تغذية لكل مليون حضري',
  f'{f(eg_tl)} / ({f(eg_urb)}/1,000,000) = {eg_ratio:.3f} vs world median {world_med_ratio:.3f}',
  f'{f(eg_tl)} / ({f(eg_urb)}/1,000,000) = {eg_ratio:.3f} مقابل الوسيط العالمي {world_med_ratio:.3f}',
  'Same denominator and threshold as A097.',
  'المقام والحد نفسهما المستخدمان في A097.',
  f'Egypt\'s {eg_ratio:.3f} is {abs(pctdiff(eg_ratio,world_med_ratio)):.1f}% {cmpe(eg_ratio,world_med_ratio)} the world median of {world_med_ratio:.3f}.',
  f'نسبة مصر {eg_ratio:.3f} {cmpa(eg_ratio,world_med_ratio)} الوسيط العالمي {world_med_ratio:.3f} بنسبة {abs(pctdiff(eg_ratio,world_med_ratio)):.1f}%.')
arab_pairs=[r for i,r,_,_ in tl_pairs if i in ARAB]
a(9,'tl','Median feeds per million urban residents (Arab)','وسيط التغذيات لكل مليون ساكن حضري (عربي)','Feeds per million','تغذية لكل مليون','Arab region','المنطقة العربية',2026,med(arab_pairs) if arab_pairs else 0,'feeds per million urban','تغذية لكل مليون حضري',
  f'median over {f(len(arab_pairs))} Arab countries with a resolved feed = {med(arab_pairs) if arab_pairs else 0:.3f}',
  f'وسيط {f(len(arab_pairs))} دولة عربية لديها تغذية محدّدة = {med(arab_pairs) if arab_pairs else 0:.3f}',
  'Only Arab countries with at least one resolved feed enter the median.',
  'تدخل الوسيط فقط الدول العربية ذات تغذية محدّدة واحدة على الأقل.',
  f'The Arab median is {med(arab_pairs) if arab_pairs else 0:.3f} feeds per million urban residents against {world_med_ratio:.3f} worldwide.',
  f'الوسيط العربي {med(arab_pairs) if arab_pairs else 0:.3f} تغذية لكل مليون ساكن حضري مقابل {world_med_ratio:.3f} عالمياً.')
top_ratio=sorted(tl_pairs,key=lambda t:-t[1])[:5]
a(9,'tl','Highest feed intensity countries','أعلى الدول في كثافة التغذيات','Feeds per million','تغذية لكل مليون','Top five countries','أكبر خمس دول',2026,top_ratio[0][1],'feeds per million urban','تغذية لكل مليون حضري',
  '; '.join(f'{i} {r:.2f}' for i,r,_,_ in top_ratio),
  '; '.join(f'{i} {r:.2f}' for i,r,_,_ in top_ratio),
  'Small states with one national feed top the list; the ratio is not a service-quality measure.',
  'الدول الصغيرة ذات التغذية الوطنية الواحدة تتصدّر؛ النسبة ليست مقياس جودة خدمة.',
  f'{top_ratio[0][0]} leads with {top_ratio[0][1]:.2f} feeds per million urban residents, driven by a small urban population.',
  f'تتصدّر {top_ratio[0][0]} بـ{top_ratio[0][1]:.2f} تغذية لكل مليون ساكن حضري، بسبب صغر سكان الحضر.')
def pearson(xs,ys):
    n=len(xs); mx=sum(xs)/n; my=sum(ys)/n
    num=sum((x-mx)*(y-my) for x,y in zip(xs,ys)); dx=math.sqrt(sum((x-mx)**2 for x in xs)); dy=math.sqrt(sum((y-my)**2 for y in ys))
    return num/(dx*dy) if dx and dy else 0
r=pearson([float(n) for _,_,n,_ in tl_pairs],[float(u) for _,_,_,u in tl_pairs])
a(9,'tl','Correlation between feed count and urban population','الارتباط بين عدد التغذيات وسكان الحضر','Pearson r','معامل بيرسون','World (resolved countries)','العالم (الدول المحدّدة)',2026,r,'r','r',
  f'r = Σ((feeds-mx)(urban-my)) / sqrt(Σ(feeds-mx)² · Σ(urban-my)²) over {f(len(tl_pairs))} countries = {r:.3f}',
  f'r = Σ((تغذيات-mx)(حضر-my)) / جذر(Σ(تغذيات-mx)² · Σ(حضر-my)²) على {f(len(tl_pairs))} دولة = {r:.3f}',
  'Pearson r on raw counts, dominated by the largest countries; it is not a causal claim.',
  'بيرسون على الأعداد الخام، وتهيمن عليه أكبر الدول؛ وليس ادعاء سببية.',
  f'r = {r:.3f}: feed count and urban population move together, but the relationship is far from proportional.',
  f'r = {r:.3f}: عدد التغذيات وسكان الحضر يتحركان معاً، لكن العلاقة بعيدة عن التناسب.')
tdc_pairs=ratio_pairs(tdc_by)
arab_tdc_pairs=[(i,r) for i,r,_,_ in tdc_pairs if i in ARAB]
a(9,'tdc','Median TDC datasets per million urban residents (Arab)','وسيط مجموعات TDC لكل مليون ساكن حضري (عربي)','Datasets per million','مجموعة لكل مليون','Arab region','المنطقة العربية',2026,med([r for _,r in arab_tdc_pairs]) if arab_tdc_pairs else 0,'datasets per million urban','مجموعة لكل مليون حضري',
  f'median over {f(len(arab_tdc_pairs))} Arab states of (datasets/(urban_pop/1e6)) = {med([r for _,r in arab_tdc_pairs]) if arab_tdc_pairs else 0:.3f}',
  f'وسيط {f(len(arab_tdc_pairs))} دولة عربية لـ(المجموعات/(سكان الحضر/1,000,000)) = {med([r for _,r in arab_tdc_pairs]) if arab_tdc_pairs else 0:.3f}',
  'Country-dataset pairs, so a global dataset counts once per Arab state it names.',
  'أزواج (دولة، مجموعة)، فالمجموعة العالمية تُحسب مرة لكل دولة عربية تسمّيها.',
  f'The Arab median is {med([r for _,r in arab_tdc_pairs]) if arab_tdc_pairs else 0:.3f} TDC datasets per million urban residents.',
  f'الوسيط العربي {med([r for _,r in arab_tdc_pairs]) if arab_tdc_pairs else 0:.3f} مجموعة TDC لكل مليون ساكن حضري.')
eg_tdc_ratio=eg_tdc/(eg_urb/1e6)
a(9,'tdc','Egypt against the Arab median (datasets)','مصر مقابل الوسيط العربي (المجموعات)','Datasets per million','مجموعة لكل مليون','Egypt','مصر',2026,eg_tdc_ratio,'datasets per million urban','مجموعة لكل مليون حضري',
  f'{f(eg_tdc)} / ({f(eg_urb)}/1,000,000) = {eg_tdc_ratio:.3f} vs Arab median {med([r for _,r in arab_tdc_pairs]) if arab_tdc_pairs else 0:.3f}',
  f'{f(eg_tdc)} / ({f(eg_urb)}/1,000,000) = {eg_tdc_ratio:.3f} مقابل الوسيط العربي {med([r for _,r in arab_tdc_pairs]) if arab_tdc_pairs else 0:.3f}',
  'Same denominator as A098.',
  'المقام نفسه المستخدم في A098.',
  f'Egypt\'s {eg_tdc_ratio:.3f} datasets per million urban residents is {abs(pctdiff(eg_tdc_ratio,med([r for _,r in arab_tdc_pairs]) if arab_tdc_pairs else 0)):.1f}% {cmpe(eg_tdc_ratio,med([r for _,r in arab_tdc_pairs]) if arab_tdc_pairs else 0)} the Arab median.',
  f'نسبة مصر {eg_tdc_ratio:.3f} مجموعة لكل مليون ساكن حضري {cmpa(eg_tdc_ratio,med([r for _,r in arab_tdc_pairs]) if arab_tdc_pairs else 0)} الوسيط العربي بنسبة {abs(pctdiff(eg_tdc_ratio,med([r for _,r in arab_tdc_pairs]) if arab_tdc_pairs else 0)):.1f}%.')
eg_rank=1+sum(1 for i,r,_,_ in tdc_pairs if i in ARAB and r>eg_tdc_ratio)
a(9,'tdc','Egypt\'s rank by TDC intensity in the Arab region','ترتيب مصر بكثافة TDC في المنطقة العربية','Rank','الترتيب','Arab region','المنطقة العربية',2026,eg_rank,'rank','ترتيب',
  f'count of Arab states with a higher datasets-per-million ratio than Egypt + 1 = {eg_rank} of {f(len(arab_tdc_pairs))}',
  f'عدد الدول العربية بنسبة أعلى من مصر + 1 = {eg_rank} من {f(len(arab_tdc_pairs))}',
  'Rank among Arab states that name at least one TDC dataset.',
  'الترتيب بين الدول العربية التي تسمّي مجموعة TDC واحدة على الأقل.',
  f'Egypt ranks {eg_rank} of {f(len(arab_tdc_pairs))} Arab states by datasets per million urban residents.',
  f'ترتيب مصر {eg_rank} من {f(len(arab_tdc_pairs))} دولة عربية بعدد المجموعات لكل مليون ساكن حضري.')
world_tdc_ratio=len(TDC)/(sum((c.get('urban_pop') or 0) for c in C.values())/1e6)
a(9,'tdc','TDC datasets per million urban residents (world)','مجموعات TDC لكل مليون ساكن حضري (العالم)','Datasets per million','مجموعة لكل مليون','World','العالم',2026,world_tdc_ratio,'datasets per million urban','مجموعة لكل مليون حضري',
  f'{f(len(TDC))} / ({f(sum((c.get("urban_pop") or 0) for c in C.values()))}/1,000,000) = {world_tdc_ratio:.4f}',
  f'{f(len(TDC))} / ({f(sum((c.get("urban_pop") or 0) for c in C.values()))}/1,000,000) = {world_tdc_ratio:.4f}',
  'A global average that mixes global datasets with country files; use it only as a scale reference.',
  'متوسط عالمي يخلط المجموعات العالمية بالملفات القطرية؛ يُستخدم كمرجع حجم فقط.',
  f'Worldwide the catalogue provides {world_tdc_ratio:.4f} datasets per million urban residents, so Egypt\'s {eg_tdc_ratio:.3f} is {abs(pctdiff(eg_tdc_ratio,world_tdc_ratio)):.0f}% {cmpe(eg_tdc_ratio,world_tdc_ratio)} the global average.',
  f'عالمياً يوفّر الكتالوج {world_tdc_ratio:.4f} مجموعة لكل مليون ساكن حضري، فنسبة مصر {eg_tdc_ratio:.3f} {cmpa(eg_tdc_ratio,world_tdc_ratio)} المتوسط العالمي بنسبة {abs(pctdiff(eg_tdc_ratio,world_tdc_ratio)):.0f}%.')
a(9,'all','Egypt\'s urban share of the Arab region','حصة مصر الحضرية من المنطقة العربية','Share','الحصة','Arab region','المنطقة العربية',2026,eg_urb/arab_urb,'share','حصة',
  f'{f(eg_urb)} / {f(arab_urb)} = {pc(eg_urb/arab_urb)}',f'{f(eg_urb)} / {f(arab_urb)} = {pc(eg_urb/arab_urb)}',
  'World Bank 2025 urban population for the 22 Arab states.',
  'سكان الحضر 2025 من البنك الدولي للدول العربية الـ22.',
  f'Egypt holds {pc(eg_urb/arab_urb)} of the Arab region\'s urban residents but {pc(eg_tdc/arab_tdc)} of its TDC country-dataset pairs.',
  f'تحوز مصر {pc(eg_urb/arab_urb)} من سكان الحضر العرب و{pc(eg_tdc/arab_tdc)} من أزواج (دولة، مجموعة) في TDC.')
a(9,'tl','Egypt\'s feed share against its population share','حصة مصر من التغذيات مقابل حصتها السكانية','Share','الحصة','Egypt vs Arab region','مصر مقابل المنطقة العربية',2026,eg_tl/arab_tl,'share','حصة',
  f'{f(eg_tl)} / {f(arab_tl)} = {pc(eg_tl/arab_tl)} feeds vs {pc(eg_urb/arab_urb)} of Arab urban residents',
  f'{f(eg_tl)} / {f(arab_tl)} = {pc(eg_tl/arab_tl)} تغذية مقابل {pc(eg_urb/arab_urb)} من سكان الحضر العرب',
  'Feed counts include micromobility, so the comparison flatters countries with bike-share systems.',
  'عدّ التغذيات يشمل التنقّل الصغير، فالمقارنة تجامل الدول ذات أنظمة الدراجات.',
  f'Egypt holds {pc(eg_tl/arab_tl)} of Arab feeds against {pc(eg_urb/arab_urb)} of Arab urban residents: a gap of {(eg_urb/arab_urb-eg_tl/arab_tl)*100:.1f} percentage points.',
  f'تحوز مصر {pc(eg_tl/arab_tl)} من التغذيات العربية مقابل {pc(eg_urb/arab_urb)} من سكان الحضر: فجوة {(eg_urb/arab_urb-eg_tl/arab_tl)*100:.1f} نقطة مئوية.')
no_tl=sum(1 for iso in tdc_by if iso in C and tl_by_country[iso]==0)
a(9,'all','Countries with TDC datasets but no resolved feed','دول لديها مجموعات TDC وبلا تغذية محدّدة','Countries','الدول','World','العالم',2026,no_tl,'countries','دولة',
  f'count of countries in TDC geography with zero resolved Transitland feeds = {f(no_tl)}',
  f'عدد الدول في جغرافيا TDC بصفر تغذيات Transitland محدّدة = {f(no_tl)}',
  'Unresolved feeds are counted as zero here; A110 quantifies that error.',
  'التغذيات غير المحدّدة تُعدّ صفراً هنا؛ A110 يقيس هذا الخطأ.',
  f'{f(no_tl)} countries are documented in TDC but have no resolved transit feed: data about transport without data to run it.',
  f'{f(no_tl)} دولة موثّقة في TDC وبلا تغذية نقل محدّدة: بيانات عن النقل دون بيانات لتشغيله.')

# ---------- Section 10: data problems found ----------
gh_short=sum(1 for x in TL if x['gh'] and len(x['gh'])<=2)
a(10,'tl','Feeds whose ID geohash is too coarse to place','تغذيات معرّفها الجغرافي خشن جداً للتحديد','Feeds','تغذيات','Transitland Atlas','أطلس Transitland',2026,gh_short,'feeds','تغذية',
  f'feeds whose Onestop ID geohash has 1-2 characters = {f(gh_short)}',f'تغذيات ذات جيوهاش من 1-2 حرف في معرّف Onestop = {f(gh_short)}',
  'A 1-character geohash cell is roughly 5,000 km across; its centre can fall in a different country from the feed.',
  'خلية جيوهاش بحرف واحد تمتد نحو 5,000 كم؛ وقد يقع مركزها في دولة أخرى غير دولة التغذية.',
  f'{f(gh_short)} feeds carry a geohash too coarse to place; decoding them put 16 Italian, Tunisian and Israeli feeds in Libya before this rule was added.',
  f'{f(gh_short)} تغذية تحمل جيوهاش خشن التحديد؛ فكّها وضع 16 تغذية إيطالية وتونسية وإسرائيلية في ليبيا قبل إضافة هذه القاعدة.')
a(10,'tl','Feeds whose country could not be established','تغذيات تعذّر تحديد دولتها','Feeds','تغذيات','Transitland Atlas','أطلس Transitland',2026,unres/len(TL),'share','حصة',
  f'unresolved = {f(unres)} / {f(len(TL))} = {pc(unres/len(TL))}',f'غير محدّدة = {f(unres)} / {f(len(TL))} = {pc(unres/len(TL))}',
  'Unresolved means no geohash, id suffix, ccTLD or NTD tag in the open Atlas; Transitland\'s API would know but requires a key.',
  'غير محدّدة تعني لا جيوهاش ولا لاحقة ولا نطاق ولا وسم NTD في الأطلس المفتوح؛ واجهة Transitland تعرف لكنها تتطلب مفتاحاً.',
  f'{pc(unres/len(TL))} of Transitland feeds cannot be placed from open data, so every country count from this catalogue is a lower bound.',
  f'{pc(unres/len(TL))} من تغذيات Transitland لا يمكن تحديد دولتها من البيانات المفتوحة، فكل عدّ قطري من هذا الكتالوج حد أدنى.')
a(10,'omd','OpenMobilityData\'s stated size against its listing','حجم OpenMobilityData المعلن مقابل قائمته','Percentage gap','فرق نسبي','OpenMobilityData (archived)','OpenMobilityData (مؤرشف)',2025,(1327-len(OMD))/1327,'share','حصة',
  f'(1,327 claimed - {f(len(OMD))} listed) / 1,327 = {pc((1327-len(OMD))/1327)}',
  f'(1,327 المعلنة - {f(len(OMD))} المدرجة) / 1,327 = {pc((1327-len(OMD))/1327)}',
  'The homepage figure may include providers without a public feed or deleted since the snapshot; the listing is what a user could browse.',
  'قد يشمل رقم الصفحة الأولى مزوّدين بلا تغذية عامة أو محذوفين بعد اللقطة؛ القائمة هي ما يمكن للمستخدم تصفّحه.',
  f'The site claimed 1,327 providers but its browse listing returns {f(len(OMD))}: a {pc((1327-len(OMD))/1327)} shortfall that makes any size claim about this catalogue unreliable.',
  f'أعلن الموقع 1,327 مزوّداً بينما قائمته تعيد {f(len(OMD))}: عجز {pc((1327-len(OMD))/1327)} يجعل أي ادعاء بحجم هذا الكتالوج غير موثوق.')
non_iso=[g for g in tdc_by if g not in C]
a(10,'tdc','TDC geography codes that are not countries','رموز جغرافية في TDC ليست دولاً','Codes','رموز','Transport Data Commons','Transport Data Commons',2026,len(non_iso),'codes','رمز',
  f'distinct geographies[] codes absent from the 177-country Natural Earth list = {f(len(non_iso))}: {", ".join(sorted(non_iso)[:8])}',
  f'رموز geographies[] المميزة غير الموجودة في قائمة Natural Earth (177 دولة) = {f(len(non_iso))}: {", ".join(sorted(non_iso)[:8])}',
  'Some are real territories with no ISO3 code (e.g. xjk); others are leftovers. None is mapped by this app.',
  'بعضها أقاليم حقيقية بلا رمز ISO3 (مثل xjk) وبعضها بقايا. لا يربطها هذا التطبيق بأي دولة.',
  f'{f(len(non_iso))} geography codes in TDC are not countries, so they drop out of every country ranking here rather than being guessed.',
  f'{f(len(non_iso))} رمزاً جغرافياً في TDC ليس دولة، فتسقط من كل ترتيب قطري هنا بدل تخمينها.')
rev=0; impl=0
for d in TDC:
    s,e=d['t_start'],d['t_end']
    if s and e and s[:4].isdigit() and e[:4].isdigit() and int(e[:4])<int(s[:4]): rev+=1
    if e and e[:4].isdigit() and int(e[:4])>2030: impl+=1
a(10,'tdc','TDC datasets whose coverage ends before it starts','مجموعات TDC تنتهي تغطيتها قبل أن تبدأ','Datasets','مجموعات','Transport Data Commons','Transport Data Commons',2026,rev,'datasets','مجموعة',
  f'count of datasets with temporal_coverage_end < temporal_coverage_start = {f(rev)}',f'عدد المجموعات ذات temporal_coverage_end < temporal_coverage_start = {f(rev)}',
  'Compared on the year part only; a same-year pair is not counted.',
  'المقارنة على جزء السنة فقط؛ الزوج في السنة نفسها لا يُعدّ.',
  f'{f(rev)} datasets have a coverage window that ends before it starts: a metadata error carried in the catalogue.',
  f'{f(rev)} مجموعة نافذة تغطيتها تنتهي قبل أن تبدأ: خطأ وصفي محمول في الكتالوج.')
a(10,'tdc','TDC datasets with an implausible end year','مجموعات TDC بسنة نهاية غير معقولة','Datasets','مجموعات','Transport Data Commons','Transport Data Commons',2026,impl,'datasets','مجموعة',
  f'count of datasets with temporal_coverage_end year > 2030 = {f(impl)}',f'عدد المجموعات ذات سنة نهاية > 2030 = {f(impl)}',
  'A future end year can be legitimate for projections; the threshold only flags values needing a check.',
  'سنة نهاية مستقبلية قد تكون مشروعة للتوقعات؛ الحد يوسم فقط القيم التي تحتاج تدقيقاً.',
  f'{f(impl)} datasets claim coverage beyond 2030 and were excluded from the median in A085.',
  f'{f(impl)} مجموعة تدّعي تغطية بعد 2030 واستُبعدت من الوسيط في A085.')
lic_no_url=sum(1 for d in TDC if d['license_title'] and not d['license_url'])
a(10,'tdc','Licence stated without a licence URL','ترخيص مذكور بلا رابط ترخيص','Datasets','مجموعات','Transport Data Commons','Transport Data Commons',2026,lic_no_url,'datasets','مجموعة',
  f'datasets with license_title but empty license_url = {f(lic_no_url)} of {f(len(TDC))} = {pc(lic_no_url/len(TDC))}',
  f'مجموعات ذات license_title وبلا license_url = {f(lic_no_url)} من {f(len(TDC))} = {pc(lic_no_url/len(TDC))}',
  'A named licence without a URL cannot be checked against the canonical text.',
  'الترخيص المسمّى بلا رابط لا يمكن التحقق منه مقابل النص المرجعي.',
  f'{f(lic_no_url)} datasets name a licence but give no URL, so their terms cannot be verified from the record alone.',
  f'{f(lic_no_url)} مجموعة تسمّي ترخيصاً بلا رابط، فلا يمكن التحقق من شروطه من السجل وحده.')
a(10,'tdc','TDC datasets whose provider is blank','مجموعات TDC بمزوّد فارغ','Datasets','مجموعات','Transport Data Commons','Transport Data Commons',2026,sum(1 for d in TDC if not d['provider']),'datasets','مجموعة',
  f'count of datasets with empty data_provider and empty organization = {f(sum(1 for d in TDC if not d["provider"]))}',
  f'عدد المجموعات بمزوّد ومنظمة فارغين = {f(sum(1 for d in TDC if not d["provider"]))}',
  'The app falls back to the organisation title when data_provider is missing; only rows where both are empty count here.',
  'يستخدم التطبيق اسم المؤسسة عند غياب المزوّد؛ تُعدّ هنا السطور التي غاب فيها الاثنان.',
  f'{f(sum(1 for d in TDC if not d["provider"]))} datasets name no provider at all: provenance is missing for them.',
  f'{f(sum(1 for d in TDC if not d["provider"]))} مجموعة بلا أي مزوّد: مصدرها مفقود.')
a(10,'omd','OpenMobilityData\'s own deprecation notice','إشعار إهمال OpenMobilityData نفسه','Days before snapshot','أيام قبل اللقطة','OpenMobilityData (archived)','OpenMobilityData (مؤرشف)',2025,0,'days','يوم',
  'The homepage banner at the snapshot reads: TransitFeeds is being deprecated December 2025 and no longer receives updated GTFS data.',
  'لافتة الصفحة الأولى في اللقطة تقول: TransitFeeds تُهمَل في ديسمبر 2025 ولم تعد تستقبل بيانات GTFS محدّثة.',
  'The banner is quoted from the archived page, not interpreted.',
  'اللافتة منقولة من الصفحة المؤرشفة لا من تفسيرنا.',
  'The catalogue announced its own shutdown in the same month this snapshot was taken, so its figures are final, not current.',
  'أعلن الكتالوج إغلاقه في الشهر نفسه الذي أُخذت فيه اللقطة، فأرقامه نهائية لا حالية.')
a(10,'all','Sources with no usable Egypt dimension','مصادر بلا بُعد مصري قابل للاستخدام','Sources','مصادر','Egypt','مصر',2026,1,'source','مصدر',
  'OpenMobilityData Egypt rows = 0 of 854',  'سطور مصر في OpenMobilityData = 0 من 854',
  'A zero row count is reported as a zero, not replaced by a proxy.',
  'يُبلَّغ الصفر كصفر ولا يُستبدل ببديل.',
  'OpenMobilityData has no usable Egypt dimension: this app reports zero for it rather than inventing an angle.',
  'لا يوجد في OpenMobilityData بُعد مصري قابل للاستخدام: يبلّغ التطبيق صفراً بدل اختراع زاوية.')

# ---------- Simulations ----------
def sim_specs():
    S=[]
    # SIM1 Egypt feed coverage target
    world_med_ratio_v=world_med_ratio
    target=max(0.5,round(world_med_ratio,2))
    req=target*eg_urb/1e6
    S.append(dict(id='S1',ten='Egypt: feeds needed to reach world median intensity',
      tar='مصر: عدد التغذيات اللازم للوصول إلى الوسيط العالمي للكثافة',
      inputs=[('EGY feeds (measured)',eg_tl),('EGY urban population 2025 (measured)',eg_urb),('World median feeds per million urban (measured)',round(world_med_ratio_v,3))],
      formula_en=f'required feeds = target ratio × urban population / 1,000,000 = {target} × {f(eg_urb)} / 1,000,000 = {req:.2f}',
      formula_ar=f'التغذيات المطلوبة = النسبة المستهدفة × سكان الحضر / 1,000,000 = {target} × {f(eg_urb)} / 1,000,000 = {req:.2f}',
      outputs=[('Required feeds at target (projected)',round(req,2),'projected'),('Gap to close from today (projected)',round(max(0,req-eg_tl),2),'projected'),('Current feeds (measured)',eg_tl,'measured')],
      reverse_en=f'reverse: target ratio = required / (urban/1e6) → with {int(math.ceil(req))} feeds the achieved ratio is {math.ceil(req)/(eg_urb/1e6):.3f}; to hit exactly {target} you need {math.ceil(req)} feeds',
      reverse_ar=f'عكسياً: النسبة المحققة = العدد / (الحضر/1e6) ← بـ{int(math.ceil(req))} تغذية تصبح النسبة {math.ceil(req)/(eg_urb/1e6):.3f}؛ ولتحقيق {target} بالضبط تحتاج {math.ceil(req)} تغذية',
      as_en='One feed is assumed to serve all urban residents equally, and the world median is a fair benchmark.',
      as_ar='يُفترض أن تغذية واحدة تخدم كل سكان الحضر بالتساوي، وأن الوسيط العالمي مرجع عادل.',
      inputs_ar=['تغذيات مصر (مقيس)','سكان الحضر في مصر 2025 (مقيس)','وسيط العالم للتغذيات لكل مليون حضري (مقيس)']))
    # SIM2 real-time readiness in Arab region
    arab_gtfs=sum(1 for x in res if x['iso3'] in ARAB and x['spec']=='gtfs')
    arab_rt=sum(1 for x in res if x['iso3'] in ARAB and x['spec']=='gtfs-rt')
    wshare=by_spec['gtfs-rt']/by_spec['gtfs']
    need=math.ceil(wshare*arab_gtfs)-arab_rt
    S.append(dict(id='S2',ten='Arab region: real-time feeds needed to match the world rate',
      tar='المنطقة العربية: تغذيات الزمن الحقيقي اللازمة لمجاراة المعدل العالمي',
      inputs=[('Arab GTFS feeds (measured)',arab_gtfs),('Arab GTFS-RT records (measured)',arab_rt),('World GTFS-RT records per GTFS feed (measured)',round(wshare,3))],
      formula_en=f'needed = ceil(world RT-per-GTFS × Arab GTFS) - Arab RT = ceil({wshare:.3f} × {arab_gtfs}) - {arab_rt} = {need}',
      formula_ar=f'المطلوب = تقريب لأعلى(الحصة العالمية × تغذيات GTFS العربية) - الزمن الحقيقي العربي = تقريب({wshare:.3f} × {arab_gtfs}) - {arab_rt} = {need}',
      outputs=[('Additional real-time feeds needed (projected)',max(0,need),'projected'),('Arab real-time feeds today (measured)',arab_rt,'measured'),('Arab GTFS feeds today (measured)',arab_gtfs,'measured')],
      reverse_en=f'reverse: to reach a target share t with {arab_rt} real-time feeds, t = {arab_rt} / GTFS → a share of 0.10 needs {math.ceil(arab_rt/0.10)} GTFS feeds; a share of 0.25 needs {math.ceil(arab_rt/0.25)}',
      reverse_ar=f'عكسياً: لبلوغ حصة t بـ{arab_rt} تغذية زمن حقيقي، t = {arab_rt} / عدد GTFS ← حصة 0.10 تحتاج {math.ceil(arab_rt/0.10)} تغذية، وحصة 0.25 تحتاج {math.ceil(arab_rt/0.25)}',
      as_en='Real-time URLs in the Atlas are taken as working endpoints, which was not tested.',
      as_ar='تُفترض روابط الزمن الحقيقي في الأطلس عاملة، ولم يُختبر ذلك.',
      inputs_ar=['تغذيات GTFS العربية (مقيس)','سجلات GTFS-RT العربية (مقيس)','نسبة سجلات GTFS-RT إلى GTFS عالمياً (مقيس)']))
    # SIM3 licence openness in TDC
    open_now=tdc_open
    target3=0.80
    need3=math.ceil(target3*len(TDC))-open_now
    S.append(dict(id='S3',ten='TDC: datasets to relicense to reach 80% open',
      tar='TDC: عدد المجموعات التي يجب إعادة ترخيصها للوصول إلى 80% مفتوح',
      inputs=[('TDC datasets (measured)',len(TDC)),('Datasets with a machine-readable open licence (measured)',open_now),('Target open share (chosen)',target3)],
      formula_en=f'needed = ceil(target × total) - open now = ceil({target3} × {len(TDC)}) - {open_now} = {need3}',
      formula_ar=f'المطلوب = تقريب({target3} × {len(TDC)}) - المفتوح حالياً = {need3}',
      outputs=[('Datasets needing a licence change (projected)',need3,'projected'),('Open datasets today (measured)',open_now,'measured'),('Open share today (measured)',round(open_now/len(TDC),4),'measured')],
      reverse_en=f'reverse: adding {need3} open datasets yields ({open_now}+{need3})/{len(TDC)} = {(open_now+need3)/len(TDC):.3f}; asking instead for 60% needs {math.ceil(0.6*len(TDC))-open_now}',
      reverse_ar=f'عكسياً: إضافة {need3} مجموعة مفتوحة تعطي ({open_now}+{need3})/{len(TDC)} = {(open_now+need3)/len(TDC):.3f}؛ وطلب 60% يحتاج {math.ceil(0.6*len(TDC))-open_now}',
      as_en='Relicensing assumes publishers will act; it is a planning figure, not a forecast.',
      as_ar='إعادة الترخيص تفترض تحرّك الناشرين؛ رقم تخطيطي لا توقع.',
      inputs_ar=['مجموعات TDC (مقيس)','مجموعات بترخيص مفتوح مقروء آلياً (مقيس)','الحصة المفتوحة المستهدفة (مختارة)']))
    # SIM4 TDC growth to close Egypt's gap
    grow=len(last12)/12.0
    eg_needed=max(0,math.ceil((med([r for _,r in arab_tdc_pairs]) if arab_tdc_pairs else 0)*eg_urb/1e6)-eg_tdc)
    months=eg_needed/grow if grow else 0
    S.append(dict(id='S4',ten='Egypt: months of catalogue growth to reach the Arab median',
      tar='مصر: أشهر نمو الكتالوج للوصول إلى الوسيط العربي',
      inputs=[('Egypt datasets today (measured)',eg_tdc),('Arab median datasets per million urban (measured)',round(med([r for _,r in arab_tdc_pairs]) if arab_tdc_pairs else 0,3)),('TDC datasets added per month, last 12 months (measured)',round(grow,2))],
      formula_en=f'months = gap / growth = ({round((med([r for _,r in arab_tdc_pairs]) if arab_tdc_pairs else 0)*eg_urb/1e6,2)} - {eg_tdc}) / {grow:.2f} = {months:.1f}',
      formula_ar=f'الأشهر = الفجوة / النمو = ({round((med([r for _,r in arab_tdc_pairs]) if arab_tdc_pairs else 0)*eg_urb/1e6,2)} - {eg_tdc}) / {grow:.2f} = {months:.1f}',
      outputs=[('Months to reach the median at the observed rate (projected)',round(months,1),'projected'),('Datasets needed (projected)',eg_needed,'projected'),('Growth rate used (measured)',round(grow,2),'measured')],
      reverse_en=f'reverse: to close it in 12 months you need {eg_needed/12:.2f} Egypt datasets per month, {eg_needed/12/grow:.1f} times the catalogue-wide rate',
      reverse_ar=f'عكسياً: لإغلاقها في 12 شهراً تحتاج {eg_needed/12:.2f} مجموعة مصرية شهرياً، أي {eg_needed/12/grow:.1f} ضعف معدل الكتالوج',
      as_en='Assumes the catalogue-wide growth rate applies to Egypt datasets and that the Arab median stays fixed.',
      as_ar='يفترض أن معدل نمو الكتالوج ينطبق على المجموعات المصرية وأن الوسيط العربي ثابت.',
      inputs_ar=['مجموعات مصر اليوم (مقيس)','وسيط المجموعات لكل مليون حضري عربياً (مقيس)','مجموعات TDC المضافة شهرياً آخر 12 شهراً (مقيس)']))
    return S
SIMS=sim_specs()

json.dump({'analyses':A,'sims':SIMS,'counts':{'analyses':len(A),'sims':len(SIMS)}},open('out/analyses.json','w'),ensure_ascii=False,indent=1)
print('analyses',len(A),'sims',len(SIMS))
secs=collections.Counter(x['sec'] for x in A)
print('per section',sorted(secs.items()))
print('top arab tdc', sorted(((tdc_by[i],i) for i in ARAB),reverse=True)[:5])
print('sample', json.dumps(A[0],ensure_ascii=False)[:400])
