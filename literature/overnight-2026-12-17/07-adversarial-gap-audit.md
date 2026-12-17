# 07 — ممیزی مخالف و تطبیق رقبا، 2026-12-17
مبنا 2f97f115b0660594c40730460984d86f695b33fd. بازیابی گزارش‌های 01–06 و مستندات؛ مرحله 07 قبلاً در پیام گزارش شده اما فایل نداشت. این گزارش ثبت و تکمیل محدود آن است، نه تکرار کل مرور.
## شواهد و اصلاح شمارش
P041 همان TD-CPA است، نه مقاله جدید. DOI 10.3390/en19153530؛ نسخه PDF ناشر 27 July 2026، HTML update 4 September 2026: https://www.mdpi.com/1996-1073/19/15/3530/notes . §2.3 equations 7–10 و Table 3 p12: PCA و استانداردسازی روی 1000 ضبط سالم (990+10)، prototype روی 10 هدف؛ طبق نویسندگان test/fault در fit و tuning استفاده نشده. استقلال جلسه و منشأ tuning بیرونی تأیید نشده. شاهد قبلی EV087–088؛ عدم شمارش مجدد.
P055 DOI 10.1002/aisy.202501454: یادداشت PDF اصلی 13 صفحه، Algorithm 1/2 و §4.2. آموزش تاریخی normal+ID، support segments، tau خارجی، K مستقل نامشخص؛ Table5 برتری زوجی فقط Team3. ضمیمه همچنان باز؛ این نوبت دانلود مجدد نشده.
## رتبه
https://www.scimagojr.com/journalsearch.php?clean=0&q=21101167511&tip=sid — SCImago 2025, SJR 1.360, Q1 در Artificial Intelligence; Computer Vision and Pattern Recognition; Control and Systems Engineering; Electrical and Electronic Engineering; Human-Computer Interaction; Materials Science (miscellaneous); Mechanical Engineering. تاریخ بررسی 2026-12-17. JCR و سایر مجلات تأیید نشده.
## صف اصلی 15 رقیب (حفظ شناسه‌های قبلی)
|ID|مانع هم‌پروتکلی یا بررسی باز|
|---|---|
|P002|K واقعی 1/5/10؛ tuning تاریخی با fault؛ provenance|
|P004|بانک مرجع غنی، K همسایه نه ضبط|
|P007|metadata و بودجه آموزش، backend|
|P012|کانال‌های near/far، checkpoint|
|P016|لایه انتخاب‌شده و بودجه low-shot|
|P032|proxy و provenance برچسب|
|P033|veto برچسب‌دار، انتقال بین سال‌ها، K1|
|P034|منشأ generator و تطبیق synthetic/real|
|P038|انتخاب باند، frozen vs tuned|
|P039|نسخه و tuning برچسب‌دار|
|P042|proxy correlation ضعیف، oracle vs normal-only|
|P054|fault مرجع، ارتباط نسخه با P013|
|P055|K مستقل و tau و ضمیمه|
|P057|TestAll transductive و سرکوب fault|
|P060|بانک غنی و حداقل همسایه|
تطبیق از صف موجود، نه 15 ممیزی متن کامل جدید. P041/P070/P071/P088/P092 رقبای مکمل، جایگزین صف نیستند.
## شکاف‌ها (crosswalk موقت، نه تغییر شناسه)
RG01: broad few-shot رد با P002/P055؛ strict K صرفاً setting. RG02: broad domain robustness رد با P004/P070/P071؛ شرایط حفظ خرابی باز. RG03: انتخاب مدل کلی رد با P032/P033/P080؛ انتقال قابل اعتماد باز. RG04: calibration کلی رد با P082–087؛ P088 شکست FPR. RG05: fault preservation باز، P070/P071/P057 شواهد مخالف تضمین عمومی. RG06: synthetic proxy کلی رد با P013/P054/P032؛ اعتبار رتبه واقعی باز. RG07: uncertainty کلی رد با P082–087؛ کفایت اطلاعات و حساسیت تحت فرضیات روشن باز. RG08: layer selection کلی رد با P008/P033/P095؛ انتقال مستقل باز. G01/G02 معنایی نیز باز؛ P093 supervised و P090/P091 پیشینه مدل بنیادین. هیچ شکاف پذیرفته نشده.
## پوشش
دو query واقعی: site.mdpi.com/1996-1073/19/15/3530 acoustic prototype anchoring PCA 990 ; site.scimagojr.com Advanced Intelligent Systems 2025 quartile. 14 نتیجه قابل مشاهده (شامل صفحات تکراری PDF/HTML و منابع ثانویه)، دو خانواده هدف بررسی شدند؛ یک مقاله موجود و یک مجله، صفر مقاله جدید. معیار: ناشر و SCImago مستقیم؛ صفحات تکراری و رتبه ثانویه کنار گذاشته شدند. شمار کل پایگاه نامعلوم. هیچ جستجوی مستقیم Scopus/WoS/Scholar یا export Crossref/OpenAlex/Semantic Scholar در این نوبت؛ پوشش ناقص. هیچ آزمایش، رتبه حدسی یا انتخاب معماری. P01.2 باز. مرحله بعد 08 گزارش جامع فارسی؛ موارد باز را حفظ کن.
