# R018 • ممیزی رقبای صوتی در انتقال به نوع ماشین ندیده

**حکم محدود به منابع بررسی‌شده** · طرح مسئلهٔ انتقال دودویی بدون دادهٔ مقصد سابقهٔ عمومی دارد. در این دور شاهدی که هم‌زمان حذف کامل نوع، ورودی صرفاً میکروفونی، تصمیم مستقل با آستانهٔ مبدأ و سود مستقل معنا در برابر مدل صوتی هم‌بودجه را نشان دهد احراز نشد. این مشاهده اثبات فقدان مقاله نیست.

## اتصال به منبع و دادهٔ گزارش‌شده

| شناسه | مرجع و سطح دسترسی | شاهد نویسنده | محل و مقدار |
|---|---|---|---|
| P102 · EV199 | Dezheng Wang, Congyan Chen (2025). [Multilevel feature encoder for transfer learning-based fault detection on acoustic signal](https://doi.org/10.1016/j.inffus.2025.103128). Information Fusion. پیش‌نمایش ناشر | MLFE example trains on pump IDs 00/02/04, tests pump 06 | publisher introduction contribution (4) · MIMII pump 06, SNR +6/0/−6 dB · MCC % · 97.03 / 93.05 / 76.36 |
| P103 · EV200 | Ryoya Ogura, Tomoya Nishida, Yohei Kawaguchi (2024). [Retrieval-Augmented Approach for Unsupervised Anomalous Sound Detection and Captioning without Model Training](https://arxiv.org/abs/2410.22056). arXiv 2410.22056. متن منتخب | kNN on CLAP audio embeddings vs PANNs; caption generation distinct from score | pp2–3 Fig.1 Table I · DCASE2020 Task 2 dev, average by ID · AUC % PANNs / LAION-CLAP / MS-CLAP · Fan 57.97 / 60.32 / 57.16; Pump 71.17 / 80.64 / 78.98 |
| P104 · EV201 | Changheon Han, Yun Seok Kang, Yuseop Sim, Hyung Wook Park, Martin Byung-Guk Jun (2026). [LISTEN: Lightweight Industrial Sound-representable Transformer for Edge Notification](https://doi.org/10.1016/j.aei.2026.104944). Advanced Engineering Informatics, online 2026. پیش‌چاپ منتخب و نکات ناشر | Local shallow classifier retrained on a single trial; CNC sensor is stethoscopic | arXiv:2507.07879v4 pp9,13; journal highlights separately · CNC · protocol · single trial |
| P105 · EV202 | G. Wichern, A. Chakrabarty, Z.-Q. Wang, J. Le Roux (2021). [Anomalous Sound Detection Using Attentive Neural Processes](https://merl.com/publications/TR2021-129). IEEE WASPAA. چکیده و بخش‌های نمایه‌شده | Normal-spectrogram conditional prediction on unseen machine instances | MERL abstract and context-target partition · DCASE2020 Task 2 · protocol · unseen instances |
| P106 · EV203 | Abraham Itzhak Weinberg (2026). [Seeing Voices: Cross-Modal Audio-to-Image Translation for Zero-Shot Industrial Anomaly Detection](https://www.researchgate.net/publication/406886653_Seeing_Voices_Cross-Modal_Audio-to-Image_Translation_for_Zero-Shot_Industrial_Anomaly_Detection). ResearchGate author preprint, June 2026. متن منتخب پیش‌چاپ | PatchCore bank built from train normals; mel-only ties full channels | Algorithm 1; Tables I–II; Limitations · DCASE2022 fan and bearing per author · AUC-ROC · 1.000 all three variants |
| P107 · EV204 | Z. Liu, S. Michiels, D. Hughes (2025). [BReAD: Boosting Relational Knowledge Distillation with Large Language Model for Acoustic Industrial Anomaly Detection](https://doi.org/10.1145/3737901.3768364). ACM IASA 2025 pp25–30. چکیده و شناسنامه | Audio LLM teacher; pairwise relational distillation; Mahalanobis discrepancy of teacher and student outputs | bibliography KU Leuven; indexed abstract · MIMII · design · no metric accepted |
| P108 · EV205 | Nguyen-Duc Hoang (2026). [Operating Boundaries of Calibration-Free Log-Euclidean Covariance Screening for Rotating-Machinery Fault Detection: A Cross-Machine, Cross-Domain Benchmark Study](https://zenodo.org/records/21966056). Zenodo v1 16 Aug 2026, artifact. فقط شرح آرشیو | No per-machine calibration; acoustic leave-one-machine-out explicitly within type | Zenodo Description · MIMII · protocol · within-type |

اعداد بالا گزارش نویسندگان‌اند، بدون بازتولید. Q مجلات احراز نشده است. رکورد انتشار و پیش‌چاپ با هم ادغام آماری نشده‌اند.

## ماتریس نقد و تصمیم

| شاهد | چه چیزی آموخته یا استفاده می‌شود | ارزش، تهدید و سؤال باز |
|---|---|---|
| [طرح عمومی DANN](https://github.com/HaronKhalid/Zero-Shot-Fault-Detection) | README نمایه‌شده، تفکیک دودویی و حذف کامل دادهٔ نوع هدف با یادگیری خصمانهٔ دامنه | هدف کلی سابقه دارد. نویسنده آموزش و ارزیابی را در حال توسعه توصیف می‌کند. نسخهٔ کد و نتیجه تأیید نشده‌اند. برای کنترل، دامنه‌ها را فقط از مبدأ بگیرید. این پروژه مقاله یا شاهد کارایی نیست. |
| P102 | ماسک فرکانسی، آماره‌های طیف و ویژگی بی‌نظارت، تفکیک سالم و معیوب | مهم‌ترین متن در انتظار دریافت. وجود استخراج بی‌نظارت به‌تنهایی نوع نظارت طبقه‌بند را ثابت نمی‌کند. انتقال پمپ به پمپ فقط یک مثال است. تمام زوج‌ها، زیان، دسترسی هدف و تنظیم آستانه در §۳–۵ بررسی شوند. |
| P103 و P009 | بردار صوت، k-NN از سالم‌های train، سپس توصیف تفاوت با متن | در پمپ هر دو CLAP از PANNs بالاترند، در فن MS-CLAP اندکی پایین‌تر است. تفاوت پیش‌آموزش با سود متن هنگام تصمیم خلط نشود. نویسندگان تنظیم encoder را برای آینده محتمل می‌دانند، ص۳. دو نسخه را تا تعیین هم‌پوشانی آزمایش‌ها دو شاهد مستقل نشمارید. |
| P104 و [P090](https://arxiv.org/pdf/2507.06481v1#page=5) · EV208 | [پیش‌چاپ LISTEN](https://arxiv.org/pdf/2507.07879v4#page=9) تقطیر و بازآموزی سر کم‌عمق، در CNC حسگر گوشی تماسی. IMPACT شکل ۲ هر دو محل میکروفون و گوشی را نشان می‌دهد. | LISTEN ص۱۳ اعتبارسنجی در صنعت متنوع‌تر را می‌خواهد. کانال و هم‌پوشانی pretraining به تفکیک وظیفه لازم است. |
| P105، P108 | پیش‌بینی مشروط بخش‌های طیف با ANP و غربال کوواریانس در فضای Log-Euclidean | دو کنترل مستقل از زبان. استفاده از خود کلیپ برای امتیاز ثابت با ذخیرهٔ تاریخچه تفاوت دارد. هیچ‌یک به اتکای این شواهد نتیجهٔ میان‌نوعی محسوب نمی‌شود. |
| P106 | WideResNet منجمد، حافظهٔ PatchCore و بیشینهٔ فاصله. mel، مشتق و فاز | نویسنده به نویز و رقیق‌شدن رخداد کوتاه اشاره می‌کند. سقف جدول II مانع استنتاج سود یا بی‌فایدگی فاز است. فهرست فایل، هم‌پوشانی بانک با test و پیاده‌سازی سنجه پیش از نقل عملکرد لازم‌اند. |
| P107 | [شناسنامه دانشگاه](https://lirias.kuleuven.be/cv?Username=u0011336) و [چکیده نمایه‌شده](https://scispace.com/papers/bread-boosting-relational-knowledge-distillation-with-large-azhwwnp595nf) | صرف تقطیر رابطه‌ای از معلم زبانی به دانش‌آموز صوتی سابقه دارد. باید دید متن حذف شده، معلم صوتی هم‌ظرفیت داشته‌اند یا نه. در چکیده امتیاز Mahalanobis به هر دو خروجی وابسته است. هزینهٔ معلم در آزمون و split باید در متن کامل کنترل شوند. |
| [P091](https://arxiv.org/pdf/2507.16696#page=11) · EV207 | پیوست I، حافظهٔ سالم و فاصلهٔ کسینوسی | یک همسایه معادل یک فایل آموزش نیست. |
| [P072](https://dcase.community/documents/workshop2022/proceedings/DCASE2022Workshop_Dohi_62.pdf#page=2) · EV206 | پس‌زمینه‌های مشترک و اختلاط صدای Pump با Fan 00 | اگر Pump کنار گذاشته شود، Fan 00 در آموزش یا پیش‌آموزش کنترل‌شده مجاز نیست. در جهت عکس، عملکرد Fan 00 را جدا گزارش کنید. صرف تغییر نام پوشه استقلال نمی‌سازد. |

**مهم‌ترین شاهد خلاف تعمیم ادعا** · Zewail و Mokhtar، [P055، ۲۰۲۶](https://doi.org/10.1002/aisy.202501454)، ص۷ §4.2.2 جدول ۴، EV209. آموزش فراگیر بر نوعی دیگر و ساخت prototype با چند صدای سالم نوع هدف است. AUC برای Fan→Pump برابر 0.9978 و Valve→Fan برابر 0.8172 است. این اعداد اثر تعویض مبدأ را به‌تنهایی جدا نمی‌کنند زیرا مقصد هم عوض شده است. این بخش مشخصاً به چند ضبط سالم نیاز دارد و تعداد دقیق در این بخش محرز نیست. پس ادعای تازگیِ صرف انتقال بین انواع رد می‌شود.

## ردگیری استناد

از P103 در ارجاعات به MIMII DG رسیدیم و متن اصلی P072 را دوباره فقط برای اختلاط خواندیم. در جهت جلو از عنوان P105 به [Anomalous Event Detection in Traffic Audio، ص۷](https://www.scitepress.org/Papers/2025/131521/131521.pdf#page=7) رسیدیم که متن محلی ارجاع را تأیید می‌کند. این مقاله به علت موضوع ترافیک کنار گذاشته شد. مسیر پیشرو از P102 هنوز ناقص است. این یک جست‌وجوی هدفمند است و استخراج جامع از نمایه‌های اشتراکی انجام نشده است.

برای هر خانهٔ نامعلوم، مانند زیان، تعداد ضبط، منشأ labels، مجوز یا تطبیق آزمون، مقدار پیش‌فرض «نامعلوم» است. از آن صفر یا نبود سازوکار نتیجه نگیرید.
