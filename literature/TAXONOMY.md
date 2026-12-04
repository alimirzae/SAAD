# Taxonomy v0.1 — P01.1
سه محور مستقل: (1) label access (normal-only N / validation V / auxiliary anomaly X)؛ (2) data budget (K کل support / few target + rich source / zero target)؛ (3) shift (domain within type / unseen type / cross-dataset). مدل منجمد و trainable جدا؛ text absent / metadata proxy / text for scoring / generation / explanation. 
| خانواده | شاهد | محدودیت برای SAAD |
|---|---|---|
| Domain specialization / invariant / disentanglement / score normalization | EV001–002 | انطباق و score normalization به تنهایی جدید نیست |
| Frozen patch memory | EV003–006 | baseline مستقل قوی؛ tune labels و K شفاف |
| Foundation adapter | EV007–009 | LoRA و preservation به خودی خود جدید نیست |
| Semantic prompt (vision) | EV010–011 | auxiliary anomaly supervision و تفاوت modality |
| Benchmark | EV012–015 | strict K با first-shot رسمی یکی نیست |
## درس برای دانشجو
برای هر مقاله ابتدا اطلاعات مجاز در زمان fit و test را استخراج کن؛ سپس ادعا را با جدول و کنترل مناسب بسنج. اگر یک مقاله در همه معیارها بهتر نیست، شرایط شکست را ثبت کن. H01 بدون کنترل همسان embedding و prompt نامرتبط قابل اثبات نیست. پنج منبع صرفاً seed set است، نه اثبات نبود رقیب.
