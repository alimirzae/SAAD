# معیار پذیرش فعال Proposal-Only — R021

PR01 دامنه روشن؛ PR02 پیشینه مرتبط با شواهد قابل ردیابی و رقیب مخالف (عدم دسترسی گزارش شود)؛ PR03 گپ محدود و قابل آزمون با تصمیم مالک؛ PR04 روش مفهومی متمایز، فرضیه و فرمول مناسب، معیار ابطال؛ PR05 طرح داده عمومی، پروتکل و بودجه اطلاعاتی واقع‌بینانه و ریسک؛ PR06 متن کامل با ارجاع معتبر و زمان‌بندی؛ PR07 نقد/اصلاح و کنترل فرم دانشگاه؛ PR08 نسخه قابل دفاع و تأیید مالک، نه ادعای تصویب دانشگاه. تعداد مقاله، دانلود داده، اجرای baseline و اثبات تجربی شرط عمومی این چرخه نیستند. آزمایش مقدماتی فقط در صورت ضرورت مستند و مجوز مالک. هیچ نتیجه فرضی گزارش نشود. معیارهای علمی و منع نشت حفظ می‌شوند.

## معیارهای تاریخی اجرای رساله (پس از تصویب، نه شرط PR08)

# معیار پذیرش
- P00: فایل‌های پایه، validate و unittest موفق، commit و شاخه واقعی تأیید، محتوای قبلی ناخواسته بازنویسی نشده.
- P01.1: ۵ منبع، لینک معتبر، خلاصه تألیفی، شاهد صفحه/بخش، taxonomy، تاریخ/query/پایگاه/شمارش/غربالگری.
- P01.2: ۱۲–۱۵ رقیب نزدیک، روش/داده/نقش متن/محدودیت/نتیجه مستند؛ DOI یا عدم تأیید؛ شواهد مخالف.
- P01.3: پوشش جست‌وجوی واژه‌ای و استنادی؛ dedup، معیار ورود/خروج، رتبه با پایگاه/سال/دسته؛ اگر ادعای مرور نظام‌مند داریم گزارش کامل.
- P02: سه پرونده با شاهد و رقیب نزدیک، اهمیت، امکان داده، آزمایش و معیار رد؛ تازگی محدود به پوشش جست‌وجو.
- P03: manifest، نسخه/hash، گروه‌های مستقل، عدم هم‌پوشانی test/support، evaluator و pre-registration قفل‌شده؛ tracks جدا.
- P04: frozen baselines و کنترل‌ها با support برابر؛ run/config/hash/commit، همه نتایج per-seed/machine؛ بدون ادعای SOTA هم‌پروتکل‌نشده.
- P05: اندازه اثر و عدم قطعیت در سطح ماشین، تحلیل شکست و تصمیم؛ p>0.05 به‌تنهایی رد نیست.
- P06: نوآوری مشخص و ablation؛ هیچ ماژول بدون فرضیه.
- P07: تست مستقل با config قفل‌شده، نویز/دامنه، شکست‌ها و بازتولید.
- P08: ادعاها با Evidence ID، عنوان و سؤال مصوب، داده و روش واقع‌گرایانه.
- P09: سیاست نشر، قوانین همان سال، کد و artifact مجاز، گزارش بی‌گزینش.

- Review governance: unique ID, pinned SHA, model/role/independence, evidence or stated limits, recommendation, separate opinion vs findings, preserve disagreement. Structural validation only; human scientific acceptance. No independent reviewer status must be explicit.

- Conclusion matrix: 20–30 close recent sources with source-specific conclusion/limitation locator; inaccessible sources separately labeled, not counted as reviewed conclusions. Separate author future work, reviewer gap and counterevidence; candidate gap not proof of novelty.

## افزونهٔ R019 · بررسی قبل از پذیرش
هر حکم K=0 باید نوع، واحد، جلسه، پس‌زمینه، pretraining، دسترسی هدف، تصمیم تک‌کلیپی، منشأ آستانه و نقش متن را تفکیک کند. حالت unknown به معنای صفر نیست. پذیرش یک گام مستلزم آزمون ساختار، پیوند شاهد و تصمیم مستقل است. [صف ممیزی](REVIEW_QUEUE.md).
