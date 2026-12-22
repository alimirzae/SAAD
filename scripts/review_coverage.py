"""Build the agent handoff from the checked-out registry, never from chat."""
from collections import Counter
import csv
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "REVIEW_COVERAGE.md"


def read_table(name, key):
    with (ROOT / "literature" / (name + ".csv")).open(encoding="utf-8-sig", newline="") as src:
        items = {}
        for row in csv.DictReader(src):
            ident = row[key]
            if not ident or ident in items or None in row or None in row.values():
                raise ValueError(f"{name}: duplicate, blank ID or malformed row {ident}")
            items[ident] = row
        return items


def report():
    papers = read_table("papers", "paper_id")
    evidence = read_table("evidence", "evidence_id")
    methods = read_table("method_matrix", "paper_id")
    if (set(methods) | {v["paper_id"] for v in evidence.values()}) - papers.keys():
        raise ValueError("orphan paper references")
    groups = Counter(v["status"] for v in papers.values())
    lines = ["# پوشش واقعی مرور", "",
             "خروجی خودکار از [بانک منابع](../literature/papers.csv)، [شواهد](../literature/evidence.csv) و [جدول روش‌ها](../literature/method_matrix.csv).",
             "", f"{len(papers)} رکورد، {len(evidence)} شاهد، {len(methods)} ردیف روش و {len(papers)-len(methods)} رکورد بدون ردیف روش.",
             "", "رکورد می‌تواند مقاله، مرور، گزارش، نسخه یا داده باشد. وجود ردیف به معنی استخراج کامل همهٔ فیلدها نیست. برچسب مرور کامل ارزیابی موجود در بانک است و تأیید داور یا بازتولید مستقل نیست.",
             "", "| سطح دسترسی ثبت‌شده | رکورد | دارای ردیف روش | بدون ردیف |", "|---|---:|---:|---:|"]
    for status, n in sorted(groups.items()):
        matched = sum(papers[i]["status"] == status for i in methods)
        lines.append(f"| {status} | {n} | {matched} | {n-matched} |")
    lines += ["", "## اقدام بعد به تفکیک شناسه", "",
              "اولویت علمی و ترتیب کار در [صف کار](REVIEW_QUEUE.md) است. برای جست‌وجو از DOI و شناسه استفاده کنید. در منابع غیرآزمایشی، دلیل نامرتبط بودن فیلدها را ثبت کنید.",
              "", "| رکورد | وضعیت | روش | اقدام |", "|---|---|---|---|"]
    for pid, row in sorted(papers.items()):
        status = row["status"]
        note = row["note_path"]
        if note and not (ROOT / note).is_file():
            raise ValueError(f"missing note: {pid}")
        if status == "full_text_reviewed" and not (note and row["evidence_locator"]):
            raise ValueError(f"missing review trail: {pid}")
        link = f"[{pid}](../{note})" if note else pid
        action = {"candidate":"تأیید هویت و نسخه", "metadata_verified":"تعیین دسترسی و ارتباط",
                  "abstract_reviewed":"دریافت متن و کنترل ادعا", "partial_text_reviewed":"تکمیل بخش‌های باز",
                  "full_text_reviewed":"کنترل نقص فیلدها" if pid in methods else "انتقال از یادداشت به ماتریس"}.get(status,"کنترل وضعیت")
        lines.append(f"| {link} | {status} | {'دارد' if pid in methods else 'ندارد'} | {action} |")
    return "\n".join(lines)+"\n"


if __name__ == "__main__":
    text = report()
    if sys.argv[1:] == ["--write"]:
        OUT.write_bytes(text.encode("utf-8"))
    elif sys.argv[1:]:
        raise SystemExit("usage: review_coverage.py [--write]")
    elif not OUT.is_file() or OUT.read_text(encoding="utf-8") != text:
        raise SystemExit("Refresh with python scripts/review_coverage.py --write")
    print(text.splitlines()[4])
