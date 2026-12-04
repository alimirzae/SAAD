"""Validate review structure, not scientific correctness or independence."""
import csv,json,re
from datetime import date
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def ids(path,key):
    with (root/path).open(encoding="utf-8",newline="") as fh:
        return {r[key] for r in csv.DictReader(fh)}
evidence=ids("literature/evidence.csv","evidence_id")
known=ids("literature/papers.csv","paper_id")|evidence
for p in ["docs/GAP_REGISTER.md","experiments/PROTOCOL.md"]:
    known.update(re.findall(r"\b(?:G|H|E)\d{2}\b",(root/p).read_text(encoding="utf-8")))
reviews={}
for p in sorted((root/"reviews/submissions").glob("*.json")):
    r=json.loads(p.read_text(encoding="utf-8")); rid=r["review_id"]
    assert re.fullmatch(r"RV-[0-9]{8}-[A-Za-z0-9_-]+",rid) and p.stem==rid and rid not in reviews
    date.fromisoformat(r["date"])
    assert re.fullmatch(r"[0-9a-f]{40}",r["base_commit"])
    assert all(r["reviewer"].get(k) for k in ["name","model_version","role"])
    assert r["independence"] in {"independent","seen_prior_reviews","not_independent","unknown"}
    assert r["targets"] and all(t in known or re.fullmatch(r"P\d{2}(?:\.\d+)?",t) for t in r["targets"])
    assert r["summary"] and r["claims"] and r["status"]=="submitted"
    assert r["recommendation"] in {"accept","revise","reject","investigate","uncertain"}
    assert r["confidence"] in {"low","medium","high"}
    for c in r["claims"]:
        assert c["claim"] and c["reasoning"] and c["assessment"] in {"agree","disagree","partial","uncertain"}
        assert all(e in evidence for e in c["evidence_ids"])
        assert all(s.get("url","").startswith("https://") and s.get("locator") for s in c["sources"])
        assert c["evidence_ids"] or c["sources"] or r["limitations"]
    reviews[rid]=r
for rid,r in reviews.items():
    links=r["references"]+([r["supersedes"]] if r["supersedes"] else [])
    assert all(x in reviews and x!=rid for x in links)
print(f"PASS: {len(reviews)} review records (structure only)")
