# منشأ صفات و مرز تعمیم • R017

تکمیل [مرور شش مقاله](2026-12-22-six-paper-semantic-audit.md) فقط برای ابهامات پروتکل. متن در دسترس، بازبینی بخش‌های منتخب، نتایج نویسنده، بدون بازتولید. سال درج‌شده سال انتشار آنلاین است. سطح Q تأیید نشده است.

| شناسه | مرجع و نشانی | شاهد نویسنده و محل | محدودیت یا ادامه از متن |
|---|---|---|---|
| P096 · EV193 | Zhiwu Shang, Lutai Tang, Cailu Pan, Hongchuan Cheng (2024). [A hybrid semantic attribute-based zero-shot learning model for bearing fault diagnosis under unknown working conditions](https://doi.org/10.1016/j.engappai.2024.109020). Engineering Applications of Artificial Intelligence 136. | HSAZLM · DRCAE centroids computed from training features; category attributes concatenated. p8 §3.3; p15 | برچسب کلاس برای مرکز لازم است. بررسی تغییر نیروی شعاعی را پیشنهاد می‌کنند. |
| P097 · EV194 | Fengli Shen, Yuxi Gan, Lei Zhou, Xiao Chen (2026). [Large language model-guided graph semantic attribute propagation for zero-shot industrial fault diagnosis](https://doi.org/10.1016/j.aei.2026.105423). Advanced Engineering Informatics 77 (2027), online 2026. | GSAN · Reliability weighting does not improve the TPTS point estimate. p8 Table 14; p12 | انتقال قابلیت اعتماد و تفکیک کلاس دیده و ندیده را پیشنهاد می‌کنند. |
| P098 · EV195 | Chao Liu, Liang Yuan, Kai Lv, Wendong Xiao, Gui Peng, Teng Ran (2026). [ARC-GAN: An auditing and reconstructing framework for zero-shot bearing fault diagnosis](https://doi.org/10.1016/j.conengprac.2026.107089). Control Engineering Practice 175. | ARC-GAN · Attribute geometry supervises synthesis. Expert priors limit new dimensions. pp4–6 Fig.4; p11 | یادگیری خودکار صفات و meta-learning پیشنهاد شده است. |
| P099 · EV196 | Jing Wang, Ning Li, Meng Zhou, Rong Su (2026). [A generalized zero-shot bearing fault diagnosis method under unseen faults and variable operating conditions](https://doi.org/10.1016/j.eswa.2026.131634). Expert Systems with Applications 315. | TransZeroNet · Unseen samples buffered and clustered after gating. p6 Eq.26 and surrounding text; p15 Table 17A | حذف هم‌ترازی به دروازهٔ تشخیص آسیب می‌زند، ص۱۴. پیشنهاد آیندهٔ صریح اینجا ثبت نشده است. |
| P100 · EV197 | Bin Wang, Dengke Jiu, Pengfei Liang, Lijie Zhang (2026). [Zero-shot transfer learning bearing fault diagnosis based on generative adversarial network with multi-attribute vector fusion](https://doi.org/10.1016/j.eswa.2026.132641). Expert Systems with Applications 324. | MAFWGAN-GP · Training statistics restricted to seen classes; test vectors update prototypes iteratively. pp6,10 Table 3 and setup; p25 | تعمیم به حضور توأم کلاس‌ها و سبک‌سازی پیشنهاد شده است. |
| P101 · EV198 | Guorong Fan, Lijun Li, Yue Zhao, Hui Shi, Xiaoyi Zhang, Zengshou Dong (2025). [Zero-Shot Rolling Bearing Fault Diagnosis Based on Attribute Description](https://doi.org/10.3390/electronics14030452). Electronics 14 (3), 452. | DCMCA-VAE · Category statistics discretized; independent provenance of unseen attributes unresolved. pp15–16 §4.2.1 Tables 3–4; p25 | آزمودن ترکیب‌های متنوع کلاس ندیده را پیشنهاد می‌کنند. |

## برداشت نقادانه

- P096 در CWT ارتعاش، بازسازی و الحاق صفات دستی و مرکز نهفته را به کار می‌گیرد. فرض استخراج مرکز از آزمون با متن ص۸ سازگار نیست. مرکز دسته از دادهٔ آموزش با حذف کامل خانوادهٔ ماشین یکسان نیست.
- P097 در TEP و TPTS از گراف معنایی، انتشار prototype و زیان هم‌ترازی استفاده می‌کند. در TPTS دقت بدون وزن‌دهی 73.06 ± 1.25 و با آن 72.69 ± 1.18 درصد گزارش شده است. این تنها اختلاف میانگین است. از آن رد زبان یا تفاوت معنادار نتیجه نمی‌شود. استقلال encoder از نمونه‌های calibration نیاز به بررسی دارد.
- P098 از ارتعاش، قید هندسهٔ زوج‌ها، بازسازی صفت و WGAN-GP برای تولید ویژگی کلاس مشخص استفاده می‌کند. داشتن فرهنگ خرابی در مبدأ مجوز فرض ظهور همان کلاس‌ها در ماشین ندیده نیست.
- P099 پس از CWT/CNN و آستانه‌گذاری شباهت از خوشه‌بندی انباشتی استفاده می‌کند. HAcc برابر 99.25% روی HEFEI، جدول ۱۷ بخش A، سنجهٔ تشخیص کلاس است. خروجی پیش از بافر را باید جدا آزمود.
- P100 آمار آموزش را از کلاس دیده می‌گیرد، اما هنگام آزمون نمونه‌های با شباهت بالا prototype را تغییر می‌دهند. نتیجهٔ کامل این روش نمایندهٔ تصمیم مستقل برای یک query نیست.
- P101 از صفات طیفی ارتعاش، واژه‌ها و هم‌ترازی دو VAE استفاده می‌کند. مرزهای گسسته‌سازی و منبع آماره‌های کلاس ندیده باید مستقل از آزمون بازسازی شوند. نشت قطعی احراز نشد.

در این شش مطالعه هیچ آزمایش هم‌بودجهٔ متن در برابر صوت روی نوع ماشین دوار کاملاً کنارگذاشته‌شده احراز نشد. تعداد دقیق نمونه‌های مستقل، جزئیات تمام توابع هزینه و تطبیق جداول باقی‌مانده هنوز ممیزی کامل نشده‌اند. نسخه‌های قبلی را دوباره نشمارید.
