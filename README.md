# كتالوجات تغذيات النقل المفتوحة — تحليل ومحاكاة

![لقطة من البرنامج / Screenshot](shots/overview-full-ar.png)

**أسئلة يجيبها:** أي المدن تنشر GTFS فعلًا؟ وأي المشغّلين بلا ترخيص واضح؟
**Questions it answers:** Which cities actually publish GTFS, and which operators declare no usable licence?


**Open transit-feed catalogues — analysis and simulation**

تطبيق واحد يعمل دون اتصال، بالعربية والإنجليزية، يقارن أربعة كتالوجات بيانات نقل مفتوحة، ويبدأ بمصر ثم المنطقة العربية ثم العالم. كل رقم فيه محسوب من ملفات خام محفوظة في أرشيف المصدر المرفق، ولا رقم مكتوب بيد.

## ما داخل الحزمة

| الملف | المحتوى |
| --- | --- |
| `index.html` | التطبيق كاملاً في ملف واحد: البيانات والتحليلات والمحاكاة والرسوم مدمجة. لا مكتبات خارجية، ولا أي طلب شبكة عند التشغيل. |
| `TransitCatalogues-source.zip` | الملفات الخام المسحوبة، وسكربتات البناء، وبيانات التحليل، وسكربت الجلب بالروابط الحرفية. |
| `screenshots/` | صور حقيقية لكل شاشة بالعربية والإنجليزية. |
| `README.md` | هذا الملف. |
| `LOG.md` | سجل البناء: كل خطوة، وكل خطأ، وكيف عولج. |
| `CODE-GUIDE.md` | شرح الملفات والسكربتات وكيفية إعادة البناء وإضافة تحليل. |

## كيف تفتحه

افتح `index.html` بأي متصفح حديث. لا يحتاج إنترنت ولا خدمة. اللغة الافتراضية العربية مع اتجاه كامل من اليمين إلى اليسار، والاختيار يُحفظ في المتصفح، وزر «English» يبدّل اللغة كلها بما فيها الرسوم.

## الشاشات

1. **نظرة عامة** — حجم كل كتالوج، وسجلات مصر والعالم العربي، ومشكلات البيانات المكتشفة.
2. **السلاسل** — سلاسل زمنية من تواريخ الإنشاء وتواريخ التغطية.
3. **المقارنة** — جدول الأبعاد المشتركة، وجدول قطري قابل للتصفية والترتيب، ورسم انتشار، وتوزيع التراخيص ووتيرة التحديث.
4. **المحاكاة** — أربع محاكاة، كل واحدة تطبع معادلتها بالأرقام، وتوسم كل مخرج بأنه مقيس أو متوقع، وتعطي حساباً عكسياً من هدف.
5. **التحليلات** — 121 تحليلاً مرقّماً في عشرة أقسام، كل واحد بقيمته المحسوبة (المؤشر والمكان والسنة) ومعادلته بالأرقام وافتراضه واستنتاجه.
6. **المصادر والمنهج** — كل مصدر برابطه وترخيصه كما نُشر وتاريخ سحبه، وقواعد تحديد الدول، وما لم يمكن التحقق منه، وملخص التحقق.

كل شاشة وكل رسم وكل جدول وكل مجموعة أدوات تحمل شرحاً مبسّطاً مطوياً بأربعة أجزاء: ما الذي يقيسه، وتشبيه من الحياة، ومن أين جاءت الأرقام، ولماذا يهم — باللغتين.

## الكتالوجات الأربعة

| الكتالوج | ما هو | الوحدة | الترخيص كما نُشر |
| --- | --- | --- | --- |
| Transitland Atlas | مستودع DMFR مفتوح، 800 ملفاً | سجل تغذية | CC-BY 4.0 حسب README المستودع |
| OpenMobilityData (TransitFeeds) | لقطة Wayback بتاريخ 2025-12-05؛ النطاق الحيّ يحوّل الآن إلى Mobility Database، والكتالوج أُهمل في ديسمبر 2025 | سطر مزوّد | لا يذكر ترخيصاً في صفحة القائمة |
| Transport Data Commons | بوابة CKAN؛ البيانات عبر واجهة tRPC `dataset.search` | مجموعة بيانات | بحسب كل مجموعة |
| قائمة البنك الدولي في TDC | 19 مجموعة نقل داخل TDC | مجموعة بيانات | بحسب كل مجموعة |

وللنِسب السكانية: مؤشرات البنك الدولي (السكان، سكان الحضر 2025، نصيب الفرد، المسافرون جواً، نمو الحضر، الكثافة)، وآخر تحديث للسلاسل 2026-12-16.

## الأرقام الأساسية

- Transitland: 6,262 سجل تغذية (4,032 GTFS، 1,291 GBFS، 939 GTFS-RT)، منها 3,566 محدّدة الدولة (57%) و2,696 غير محدّدة.
- OpenMobilityData: 854 مزوّداً في 626 موقعاً، وصفر مزوّدين في مصر.
- Transport Data Commons: 1,533 مجموعة، منها 68 تسمّي مصر و19 للبنك الدولي.
- مصر: تغذية واحدة في Transitland (مترو القاهرة، جيوهاش stq4)، وصفر في OpenMobilityData، و68 مجموعة في TDC.

## مشكلات البيانات التي يعرضها التطبيق

1. صفحة OpenMobilityData الأولى تقول 1,327 مزوّداً في 677 موقعاً، بينما قائمتها المؤرشفة تعيد 854 مزوّداً في 626 موقعاً.
2. 120 تغذية في Transitland تحمل جيوهاش من حرف أو حرفين؛ فكّها يضع 16 تغذية إيطالية وتونسية وإسرائيلية في ليبيا. لا يُستخدم الجيوهاش تحت ثلاثة أحرف في هذا التطبيق.
3. 2,696 تغذية في Transitland لا يمكن تحديد دولتها من البيانات المفتوحة، فكل عدّ قطري منها حد أدنى معلن.
4. 971 مجموعة في TDC بترخيص «غير محدّد» و190 بلا حقل ترخيص أصلاً، و994 مجموعة تسمّي ترخيصاً بلا رابط، و34 مجموعة موسومة مفتوحة بترخيص لا يطابق ذلك.
5. مجموعة واحدة في TDC نافذة تغطيتها تنتهي قبل أن تبدأ، و17 رمزاً جغرافياً ليس دولة، و30 عنواناً مكرراً.

## التحقق

- سكربت مستقل (`build/verify.py`) لا يشارك التطبيق أي كود، يعيد حساب 53 قيمة من الملفات الخام ويقارنها بما تطبعه الصفحة في Chrome بلا واجهة: 53 من 53 مطابقة، وصفر خطأ صفحة.
- اختبار ذاتي (`build/selftest.js`) بنقر 384 نقرة: كل شاشة، وكل قائمة، وكل شريط تمرير، وكل تحليل، بالعربية والإنجليزية، مع صفر خطأ جافاسكربت.
- الصور في `screenshots/` مأخوذة من البناء النهائي نفسه ورُوجعت بصرياً.

## ما لم يمكن التحقق منه

- عمل روابط التغذيات: لم يُختبر أي رابط تنزيل.
- الدولة الحقيقية لـ2,696 تغذية في Transitland: تحتاج مفتاح واجهة Transitland.
- تراخيص OpenMobilityData على مستوى المزوّد: القائمة المؤرشفة لا تحمل حقلاً للترخيص.
- جودة ملفات بيانات TDC نفسها: التحليل على البيانات الوصفية، ولم يُنزَّل ملف بيانات.
- تغذيات مصرية في كتالوجات أخرى غير هذه الأربعة: خارج نطاق الطلب.

---

# Open transit-feed catalogues — analysis and simulation

One offline app, in Arabic and English, comparing four open transit-data catalogues, Egypt first, then the Arab region, then the world. Every figure is computed from the raw files preserved in the attached source archive; none is typed by hand.

## What is in the package

| File | Content |
| --- | --- |
| `index.html` | The whole app in one file: data, analyses, simulations and charts embedded. No external libraries, no network request at runtime. |
| `TransitCatalogues-source.zip` | The raw downloaded files, build scripts, analysis data and a fetch script with the exact URLs. |
| `screenshots/` | Real screenshots of every screen in both languages. |
| `README.md` | This file. |
| `LOG.md` | Build log: every step, every error, how it was handled. |
| `CODE-GUIDE.md` | Files, scripts, how to rebuild and how to add an analysis. |

## Opening it

Open `index.html` in any modern browser. No internet, no server. The default language is Arabic with full right-to-left layout; the choice is saved in the browser, and the "English" button switches everything, charts included.

## Screens

1. **Overview** — size of each catalogue, Egypt and Arab counts, and the data problems found.
2. **Series** — time series from creation dates and coverage dates.
3. **Comparison** — shared-dimension table, a filterable and sortable country table, a scatter plot, licence and update-frequency distributions.
4. **Simulation** — four simulations, each printing its formula with the numbers, tagging every output measured or projected, and giving a reverse calculation from a target.
5. **Analyses** — 121 numbered analyses in ten sections, each with its computed figure (indicator, place, year), its formula with the real numbers, its assumption and its conclusion.
6. **Sources and method** — every source with URL, licence exactly as published and retrieval date, the country-attribution rules, what could not be verified, and the verification summary.

Every screen, chart, table and control carries a collapsed plain explanation in four parts (what it measures, an everyday analogy, where the numbers come from, why it matters) in both languages.

## The four catalogues

| Catalogue | What it is | Unit | Licence as published |
| --- | --- | --- | --- |
| Transitland Atlas | open DMFR repository, 800 files | feed record | CC-BY 4.0 per the repository README |
| OpenMobilityData (TransitFeeds) | Wayback snapshot of 2025-12-05; the live domain now redirects to Mobility Database and the catalogue was deprecated in December 2025 | provider row | no licence stated on the listing pages |
| Transport Data Commons | CKAN portal; data read through the tRPC `dataset.search` endpoint | dataset | per dataset |
| World Bank listing in TDC | 19 transport datasets inside TDC | dataset | per dataset |

Population denominators come from the World Bank Indicators API (population, urban population 2025, GDP per capita, air passengers, urban growth, density); series last updated 2026-12-16.

## Headline figures

- Transitland: 6,262 feed records (4,032 GTFS, 1,291 GBFS, 939 GTFS-RT), of which 3,566 are placed in a country (57%) and 2,696 are not.
- OpenMobilityData: 854 providers in 626 locations, and zero providers in Egypt.
- Transport Data Commons: 1,533 datasets, 68 naming Egypt, 19 from the World Bank.
- Egypt: one feed in Transitland (Cairo Metro, geohash stq4), zero in OpenMobilityData, 68 datasets in TDC.

## Data problems the app reports

1. The OpenMobilityData homepage claims 1,327 providers in 677 locations while its archived browse listing returns 854 providers in 626 locations.
2. 120 Transitland feeds carry a one- or two-character geohash; decoding them puts 16 Italian, Tunisian and Israeli feeds in Libya. This app does not use a geohash below three characters.
3. 2,696 Transitland feeds cannot be placed in a country from open data, so every country count from that catalogue is a stated lower bound.
4. 971 TDC datasets say "License Not Specified", 190 have no licence field at all, 994 name a licence without a URL, and 34 are flagged open with a licence that does not match.
5. One TDC dataset has a coverage window that ends before it starts, 17 geography codes are not countries, and 30 titles are duplicated.

## Verification

- An independent script (`build/verify.py`), sharing no code with the app, recomputes 53 figures from the raw files and compares them with what the page prints in headless Chrome: 53 of 53 match, zero page errors.
- A self-test (`build/selftest.js`) with 384 clicks covering every screen, select, slider and analysis in both languages, with zero JavaScript errors.
- The images in `screenshots/` come from the final build and were reviewed visually.

## What could not be verified

- Feed liveness: no download URL was tested.
- The true country of 2,696 Transitland feeds: Transitland's API knows it but requires a key.
- OpenMobilityData provider-level licences: the archived listing has no licence field.
- The quality of the TDC data files themselves: the analysis is on metadata; no data file was downloaded.
- Egyptian feeds in catalogues other than these four: out of scope.

## لينكس / Linux

```bash
bash run.sh
# ثم افتح http://localhost:8000/index.html في المتصفح
```

نفس الخطوات من شِل: السكربت يبدأ سيرفر محلي على المنفذ 8000 (غيّره بـ `PORT=9000 bash run.sh`).

```bash
bash run.sh
# then open http://localhost:8000/index.html in the browser
```

The same steps from a shell: the script starts a local server on port 8000 (change it with `PORT=9000 bash run.sh`).
