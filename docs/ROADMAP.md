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
