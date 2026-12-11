"""Usage: python3 -I mkfam.py <navtree.tsv> <union.txt> -> fam.tsv（path\tfamily\tbreadcrumb）。family はナビの最上位の節（Architecture Center の左ナビ）で決める。
ナビに無いパスは接頭辞で決める（ai-ml/・application-development/・big-data-analytics/・reliability/ の Jump Start Solution は jumpstart、
configure-networks-fedramp-dod-google-cloud は security-iam）。ナビの最初の出現を採る（同じパスが複数の節にあるのは無い想定、mkfam が重複を報告）。"""
import re, sys
from collections import defaultdict
nt, un = sys.argv[1], sys.argv[2]
SEC = [(r"^(Pillars|Cross-pillar perspectives) > |^Fundamentals > Well-Architected Framework", "waf"),
       (r"^Fundamentals > Deployment archetypes", "archetypes"), (r"^Fundamentals > Landing zone design", "landing-zones"),
       (r"^Fundamentals > Enterprise foundations blueprint", "efb"), (r"^Fundamentals > Content overview", "index"),
       (r"^AI and machine learning", "ai-ml"), (r"^Application development", "app-dev"), (r"^Big data and analytics", "data-analytics"),
       (r"^Databases", "databases"), (r"^Hybrid and multicloud", "hybrid-multicloud"), (r"^Migration", "migration"),
       (r"^Monitoring and logging", "monitoring"), (r"^Networking", "networking"), (r"^Reliability and disaster recovery", "reliability-dr"),
       (r"^Security and IAM", "security-iam"), (r"^Storage", "storage"), (r"^< Architecture Center home|^What's new", "index")]
first, seen = {}, defaultdict(set)
for l in open(nt, encoding="utf-8"):
    p, b = l.rstrip("\n").split("\t", 1)
    if not p.startswith("architecture"): continue
    fam = next((f for rx, f in SEC if re.search(rx, b)), "UNMATCHED")
    seen[p].add(fam); first.setdefault(p, (fam, b))
for p, s in seen.items():
    if len(s) > 1: print("MULTI", p, sorted(s), file=sys.stderr)
for l in open(un):
    p = l.strip()
    if not p: continue
    if p in first: f, b = first[p]
    elif re.match(r"^architecture/(ai-ml|application-development|big-data-analytics|reliability)/[^/]+$", p): f, b = "jumpstart", "(not in nav: Jump Start Solution)"
    elif p == "architecture/configure-networks-fedramp-dod-google-cloud": f, b = "security-iam", "(not in nav)"
    else: f, b = "OTHER", "(not in nav)"
    print(p, f, b, sep="\t")
