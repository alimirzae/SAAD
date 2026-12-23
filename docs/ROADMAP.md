# نقشه راه فعال — Proposal-Only · R021 · 2026-12-23

## گام‌های اصلاح‌شده پس از ممیزی مقالات پایه — 2026-12-24

[پرونده ممیزی](../literature/notes/2026-12-24-sc-saad-foundation-audit.md). PR03: تکمیل ممیزی رقیب نزدیک و امکان‌سنجی ماتریس جزء–ماشین بر اساس مستندات واقعی و استقلال K، نه صرفاً نام کلاس. اگر فقط S1 موجود است ادعا محدود به prior تقریبی؛ اگر ساختار با نوع ماشین کاملاً هم‌بسته است آزمون ساختار مستقل نامعین؛ در صورت عدم امکان، بازنگری با مالک. PR04: CSML faithful و strict جدا، کنترل تضاد loss هویت/انتقال، router نرم بدون حذف خبره، baseline هم‌ظرفیت و shuffled حفظ فراوانی/ترکیب، شاخه قبل از pooling. PR05: انتخاب نوع‌های دوار و split گروهی بدون بازاستفاده نسخه‌های DCASE/MIMII، normal-only، K=1,3,5,10، کالیبراسیون مستقل و معیار pAUC/TPR@FPR و FPR عملیاتی. PR06: متن کامل و ارائه قابل دفاع با گیت‌های باز. PR07: داوری و تکمیل منابع/فراداده. اجرای رساله بعد از تصویب. هیچ آموزش یا نتیجه تجربی انجام نشده.

## اولویت جاری — 2026-12-24 — SC-SAAD

مالک مسیر SC-SAAD را برای ادامه پروپوزال تأیید کرد؛ [پیش‌نویس جامع](../proposal/drafts/SC-SAAD-2026-12-24-FA.md). این اولویت جایگزین جهت‌های نامزد قبلی است، نه حذف شواهد تاریخی یا پذیرش نهایی تازگی. PR03: ممیزی مستندات ساختاری مجموعه‌داده‌ها (ماشین–جزء، سطوح S1–S3، هم‌وقوعی، رتبه و اثر هویت ماشین) و بررسی رقبای مستقیم انتقال ساختاری آکوستیکی، با توجه به CSML، LFC-DGNet، YOTOnet و صف قبلی. PR04: تدوین فرضیه ارزش ساختار و طرح B0–B9 با کنترل‌های هم‌ظرفیت، ساختار درهم‌ریخته و هویت؛ سپس ناوردایی انتخابی و حفظ شواهد. PR05: طرح ارزیابی strict healthy-only K=1,3,5,10 و آزمون نوع ماشین دیده‌نشده، pAUC و TPR در FPR ثابت، تحلیل خوشه‌ای و منع نشت. PR06–PR08: نگارش و داوری. بازتولید CSML، آموزش، آزمایش و گانت ۱۸ ماهه پیش‌نویس متعلق به اجرای رساله پس از تصویب‌اند؛ در چرخه جاری Proposal-Only اجرا نشوند.

هدف صریح مالک: نگارش پروپوزال دکتری قابل دفاع، نه تکمیل رساله. پایان این چرخه تحویل متن و داوری علمی پروپوزال است؛ تصویب رسمی با دانشگاه. شناسه‌های تاریخی P/G/H/E/R/D و شواهد حفظ می‌شوند. مراحل PR01–PR08 جدید، فقط مراحل آماده‌سازی پروپوزال‌اند و با گزارش‌های مرور 01–08 یا P01–P08 سابق یکی نیستند.

## مراحل فعال
| ID | مرحله | وضعیت آغاز R021 | خروجی لازم برای پروپوزال |
|---|---|---|---|
| PR01 | حوزه و دامنه | کافی | صوت میکروفون، تجهیزات دوار، خروجی دودویی، داده موجود؛ مرز مسئله |
| PR02 | پیشینه هدفمند | عمدتاً آماده | سنتز پیشینه، جدول نزدیک‌ترین رقبا، بررسی محدود P102/P107/P055 و موارد واقعاً تعیین‌کننده؛ محدودیت دسترسی |
| PR03 | انتخاب و اعتبارسنجی گپ | در جریان | مقایسه G01–G04، شواهد مخالف، گزینش مسئله و تصمیم مالک درباره K=0 یا K مثبت و نظارت مبدأ |
| PR04 | طراحی سهم علمی و روش | باز | فرضیه، نوآوری محدود نسبت به رقبا، معماری مفهومی، فرمول/هدف یادگیری و استنتاج، معیار ابطال؛ CLAP اختیاری |
| PR05 | امکان‌پذیری و طرح ارزیابی | پیش‌نویس | دیتاست عمومی و مجوز/فراداده در سطح مستندات، تقسیم پیشنهادی، بودجه داده، رقبا، سنجه‌ها، منابع محاسباتی و مخاطرات |
| PR06 | نگارش پروپوزال | باز | عنوان فارسی/انگلیسی، بیان مسئله، ضرورت، پیشینه، اهداف، سؤال/فرضیه، روش، دستاورد مورد انتظار، زمان‌بندی و منابع |
| PR07 | داوری و اصلاح | باز | نقد مستقل در صورت دسترسی، پاسخ به نقد، کنترل ارجاعات، انطباق با فرم دانشگاه و تأیید مالک |
| PR08 | نسخه قابل دفاع | باز | متن نهایی آماده ارائه و خلاصه دفاع؛ عدم ادعای تصویب رسمی قبل از تأیید دانشگاه |

## گام بعد
R030: [جست‌وجوی گپ پس از رقبای مستقیم](../literature/notes/2026-12-23-gap-search-r030.md). ادعاهای کلی حفظ ویژگی/ناوردایی/جداسازی علّی/دانش معنایی به‌تنهایی کنار گذاشته شد. اکنون AGT-01 تا AGT-04 باید پروتکل strict-K normal-only، machine-type-held-out، بدون target fault و بدون batch transduction را در برابر P124/P126/P128/P002/P055 و سایر رقبا ابطال یا تأیید کنند. دانلودها طبق درخواست مالک deferred هستند و مانع جست‌وجو نیستند. PR03 باز؛ هیچ گپ یا معماری نهایی تصویب نشده.

R028: [داوری مرحله 07](../literature/notes/2026-12-23-stage07-adversarial-gap-decision.md)؛ پیشنهاد محور G03/G01 و G02/G04 معیار کاربردی، زبان اختیاری و K=0 اکتشافی. مرحله 06 کفایت پیشنهادی، PR03 باز برای تصمیم مالک و ممیزی مخالف خاص، سپس PR04/PR05. هیچ گپ یا عنوان نهایی تصویب نشده.

R027: [ممیزی سه PDF و طرح حفظ صفات مستقل از مدل](../literature/notes/2026-12-23-attribute-preservation-audit.md). مرحله 06 آماده جمع‌بندی برای مرحله 07؛ تأیید کفایت با مالک، گپ و روش همچنان باز. مقایسه سابقه خاص ناوردایی/هم‌وردایی مشروط و G01–G04، بدون اجرای مدل.

R026: مرحله 06 همه خانواده‌های بنیادین مرتبط از جمله Whisper را حفظ می‌کند؛ [مقایسه مدل‌ها و مفاهیم](../literature/notes/2026-12-23-foundation-models-and-concepts.md). انتخاب backbone پس از گپ و بر اساس شواهد، نه الزام CLAP. مرحله 02 بسته مشروط؛ 07 باز؛ Proposal-Only.

R025: مرحله مطالعاتی 02 کافی برای پروپوزال، بازگشایی مشروط؛ 06 فعال و 07 باز. PR02 هنوز در کل فعال؛ [ممیزی معنا](../literature/notes/2026-12-23-semantic-comparator-synthesis.md). پس از تعیین تکلیف ارزش فرضی معنا و رقبای تعیین‌کننده، PR03 انتخاب گپ با مالک. اجرای رساله معوق.

به‌روزرسانی R022: پنج جست‌وجو انجام شده؛ [صف منابع و موارد باز](../literature/notes/2026-12-23-scispace-handoff.md) مرجع پیگیری است. فقط پس از دریافت متن یا نیاز تصمیم‌ساز بازگشایی کنید؛ PR02 هنوز پذیرش نهایی ندارد.

PR02 و PR03 را هدفمند تکمیل کنید؛ منابع مسدود P102/P107 تنها با دسترسی تازه بازگشایی شوند؛ P009/P103 را از نظر خانواده آزمایش تطبیق دهید و P055 را فقط در حد اثر بر گپ بررسی کنید. اگر متن قابل دریافت نیست محدودیت را ثبت و ادعا را محدود کنید. از افزایش شمار منابع به عنوان شرط نگارش خودداری کنید. سپس مقایسه سه پرونده R019 و انتخاب گپ با مالک. نگارش بخش‌های مستقل از انتخاب معماری می‌تواند همزمان شروع شود.

## خارج از دامنه فعلی
دانلود انبوه داده و وزن، manifest کامل فایل‌به‌فایل، آموزش، اجرای baseline، قفل عملیاتی split، ablation، اثبات تجربی برتری، استقرار و انتشار به بعد از تصویب موکول می‌شوند. آزمایش کوچک فقط با درخواست صریح مالک یا الزام مستند دانشگاه برای امکان‌پذیری؛ پیش‌شرط عمومی نگارش نیست. run_enabled همچنان false. الزامات تاریخی P03–P07/P09 برای اجرای رساله محفوظ ولی برای PR08 شرط نیستند. هیچ نتیجه فرضی به جای نتیجه واقعی نوشته نشود.

[ارزیابی هشت گزارش مرور پیشین](PROPOSAL_REVIEW_STATUS.md) · [صف اجرایی](REVIEW_QUEUE.md) · [معیار پذیرش](ACCEPTANCE.md)

---

# تاریخچه نقشه راه قبلی (اجرای رساله؛ غیرفعال تا تصمیم جدید)

# نقشه راه و Stage Gates

## ادامه از اینجا · R020 · 2026-12-22

[حافظهٔ جاری](PROJECT_MEMORY.md) · [صف اجرایی و معیار پایان](REVIEW_QUEUE.md) · [شناسه‌های ناقص](REVIEW_COVERAGE.md). ترتیب زیر برای عامل بدون زمینهٔ گفتگوست و اجرای زمان‌بندی‌شده ایجاد نمی‌کند.

| مسیر | اولین کار باز | خروجی قابل تحویل |
|---|---|---|
| P01.2 · اکنون | P102، سپس P107. در نبود متن کامل به مورد مستقل بعدی در صف بروید | نسخه، دادهٔ هدف، loss، آستانه و رقیب مخالف با EV و محل دقیق؛ مجهول را صفر نگیرید |
| P01.2 · سپس | تطبیق نسخه‌ها، منبع پیش‌آموزش و دسترسی حسگر. ممیزی ۱۲–۱۵ رقیب طبق معیارها | یک پرونده به ازای هر خانوادهٔ آزمایش، ادعای محدود و فهرست مانع‌ها |
| P01.3 · مشروط | تطبیق فهرست مجاز محلی با دفتر عمومی به کمک DOI، عنوان، نسخه و شناسه. تعیین تکلیف ۳۹ رکورد فاقد ردیف در R020 و فیلدهای باز در سایر ردیف‌ها | برای هر فایل مرتبط یادداشت و ردیف روش، برای نسخهٔ تکراری یا نامرتبط دلیل؛ تعداد PDF معیار اتمام نیست |
| P02 و P08 · مشروط | بررسی [سه پرونده](../literature/notes/2026-12-22-decision-questions.md) با قوی‌ترین شاهد مخالف. دریافت تصمیم مالک و رعایت شروط P04 و P08 | سپس پیش‌نویس فارسی ۲۰–۳۰ صفحه‌ای در قالب دانشگاه، با نگاشت ادعاها به شواهد |

پایان هر نشست، وضعیت جاری ابتدای حافظه و همین بخش، صف، گزارش پوشش و دفتر پژوهش را با هم به‌روز کنید. در تغییر علمی، تصمیم، یافته، شکاف و شواهد متناظر را هم ثبت کنید. اگر یک منبع مسدود است آخرین دلیل، تاریخ و شرط بازگشایی آن را بنویسید.

وضعیت‌ها planned / in_progress / blocked / accepted / rejected؛ عبور با معیار پذیرش و شواهد.

| ID | مرحله | خروجی | وضعیت |
|---|---|---|---|
| P00 | طراحی زیرساخت | حافظه، قوانین، ساختار، تست | accepted — commit و tree تأیید؛ تست محلی پایه گزارش شده، CI اجرا نشده |
| P01.1 | ۵ منبع پایه | جست‌وجو، خلاصه مستند، taxonomy | accepted — ممیزی اولیه ۵ منبع و ۱۵ شاهد؛ تأیید انسانی و جزئیات نشر بعداً |
| P01.2 | ۱۲–۱۵ رقیب نزدیک | متن کامل و Novelty Matrix | in_progress — R020 · دو متن اولویت‌دار، منشأ داده و تطبیق نسخه‌ها باز است |
| P01.3 | حدود ۴۰–۵۰ منبع | screening، snowballing، رتبه مجلات | planned |
| P02 | کشف و اعتبارسنجی گپ | سه پرونده شکاف، شاهد مخالف، آزمایش ابطال | planned |
| P03 | داده و پروتکل | manifest، split، مجوز، وزن، پیش‌ثبت | planned |
| P04 | baseline منجمد | E00–E05، کنترل منفی، pilot واقعی | planned |
| P05 | تحلیل شکست | وضعیت H01 و تصمیم مسیر | planned |
| P06 | توسعه روش | H02/H03 مشروط به gate | planned |
| P07 | اعتبارسنجی | آزمون مستقل، ablation، robustness | planned |
| P08 | پروپوزال | مسئله، پیشینه، روش، زمان‌بندی | planned |
| P09 | انتشار | مقاله، کد و artifact مجاز، DCASE اختیاری | planned |

P08 می‌تواند بعد از P02 و شواهد اولیه P04 پیش‌نویس شود. P07 تکمیل رساله است نه پیش‌شرط همیشگی تصویب. زمان‌بندی پس از ممیزی داده؛ تایمر ساعتی در 2026-12-06 مجدداً فعال شد.

Review workspace added; no external reviewer run yet.

Problem-first subtask: 20–30 recent close paper conclusions; 33 audited in dedicated matrix (27 direct, 6 other). Count target surpassed; stop count-driven expansion and close direct protocol audit. No final gap or architecture selected.

## 2026-12-16 — overnight subtask progress
Manual reports 01 source inventory/repair and 02 targeted strict total-K review completed (bounded coverage, open acquisition/verification issues); see literature/overnight-2026-12-17/. Next stage 03 domain shift/nuisance preservation. P01.2 remains in_progress; P01.3/P02 not accepted. No final gap or architecture.

## 2026-12-16 — stage03 subtask progress
Targeted domain-shift and fault-preservation review completed within recorded search limits, report 03-domain-nuisance-preservation.md. Stage01–03 manual reports available; next 04 normal-only model selection and proxy validity. P01.2 remains in_progress; no final gap or architecture.

## 2026-12-17 — stage04 subtask progress
Manual reports 01–04 available; bounded normal-only selection and proxy validity audit recorded. Next 05 statistical calibration and uncertainty. P01.2 remains in_progress; no final gap or architecture.

## 2026-12-17 — stage05 subtask progress
Manual reports 01–05 available; statistical calibration/uncertainty audit recorded with assumptions and open checks. Next stage06 semantic/audio-language and citation chaining. P01.2 remains in_progress; no final gap or architecture.

## 2026-12-16 — stage06
Input 751773cd8f43c4c8034361a53e1dd0995d939300; P090–095, EV187–192, S051; report 06-semantic-foundation-deployment.md. IMPACT/FISHER and Glitza direct use constrain industrial foundation novelty; P093/P094 supervised; P095 adaptive layer prior art. Four abstract-only, FISHER HTML failed; limited citation chain, temporal full text incomplete. No experiment, architecture or gate promotion. Next 07.

## 2026-12-17 — stage07
Report 07-adversarial-gap-audit.md in literature/overnight-2026-12-17/. Reconciled prior uncommitted stage07, P041 duplicate confirmed, P055 SJR 2025 Q1 seven categories verified, original 15-family queue retained. No new paper count, supplement or full comparator closure; P01.2 open. Next 08 Persian synthesis.

## 2026-12-17 — stage08 final synthesis
Eight numbered reports complete within bounded coverage; see literature/overnight-2026-12-17/08-final-persian-synthesis.md. Registry 95, evidence 192, 16 full/56 partial/21 metadata/2 candidate; P01.2 remains open, P01.3/P02 planned. No experiments, final gap or architecture. Stop automatic continuation of this eight-stage review; remaining work requires owner decision.

## 2026-12-22 — exploratory semantic-transfer track
Six supplied papers summarized in literature/notes/2026-12-22-six-paper-semantic-audit.md; read alongside earlier zero-shot handoff. P01.2 remains open. Next: reconcile DOI registry, audit attribute provenance and target access, compare direct airborne-audio competitors and test feasibility of existing public datasets for leave-machine-type-out zero-target-shot. Original normal-only track preserved; no architecture, final gap or stage approval.

## R017 · کنترل منشأ اطلاعات
انجام شد — ثبت شش DOI و بررسی منشأ صفات. باز — مقایسهٔ حذف شناسه با حذف نوع ماشین، حافظهٔ سالم و کالیبراسیون. پیشروی خودکار به اجرای آزمایش مجاز نیست.

## R018 · 2026-12-22
مقایسهٔ صوتی اولیه ثبت شد. بازخوانی کامل ادبیات لازم نیست. دو متن اصلی، هم‌پوشانی P009 و P103 و منشأ شرطی پس‌زمینه‌ها را تعیین تکلیف کنید. گام بعد تدوین سه سؤال ابطال‌پذیر ذیل P01.2 است.
