"""denom.py / lines.py / emit.py 共用のプロダクト（ファミリー）分類。architecture はプロダクトではなく Architecture Center の左ナビの最上位の節で分ける
（fam.tsv、mkfam.py が navtree.tsv から作る）。skill() は全件 gcp-architecture（1 スキル案。分割案ごとの担当は plans.tsv）。
PRODS は (正規表現, 表示名, スキル, 表示用の接頭辞, ファミリー)。正規表現は使わず fam.tsv で引く（denom.py などとの互換のために形だけ残す）。"""
import os
H = os.path.dirname(os.path.abspath(__file__))
X = "gcp-architecture"
NAMES = [("waf", "Well-Architected Framework（柱・perspective）", "architecture/framework/"),
 ("archetypes", "Deployment archetypes", "architecture/deployment-archetypes/ ほか"),
 ("landing-zones", "Landing zone design", "architecture/landing-zones/"),
 ("efb", "Enterprise foundations blueprint（旧 security foundations blueprint）", "architecture/blueprints/security-foundations/"),
 ("ai-ml", "AI and machine learning", "architecture/ ほか"),
 ("app-dev", "Application development", "architecture/ ほか"),
 ("data-analytics", "Big data and analytics", "architecture/ ほか"),
 ("databases", "Databases", "architecture/ ほか"),
 ("hybrid-multicloud", "Hybrid and multicloud", "architecture/hybrid-multicloud-*/ ほか"),
 ("migration", "Migration", "architecture/migration-* ほか"),
 ("monitoring", "Monitoring and logging", "architecture/ ほか"),
 ("networking", "Networking", "architecture/ ほか"),
 ("reliability-dr", "Reliability and disaster recovery", "architecture/ ほか"),
 ("security-iam", "Security and IAM", "architecture/identity/ ほか"),
 ("storage", "Storage", "architecture/ ほか"),
 ("jumpstart", "Jump Start Solutions（保守終了。削除手順のみ）", "architecture/{ai-ml,application-development,big-data-analytics,reliability}/"),
 ("index", "Architecture Center の索引（ホーム・Fundamentals の Content overview）", "architecture"),
 ("OTHER", "ナビにも sitemap にも無い旧パス（リダイレクト）・PDF", "architecture/ ほか")]
FAM = {}
for l in open(os.path.join(H, "fam.tsv"), encoding="utf-8"):
    c = l.rstrip("\n").split("\t")
    if len(c) >= 2: FAM[c[0]] = c[1]
DISP = {k: v for k, v, _ in NAMES}
PRODS = [(None, v, X, pre, k) for k, v, pre in NAMES]
def family(p): return FAM.get(p, "OTHER")
def prod(p): return DISP.get(family(p), "UNMATCHED")
def skill(p): return X if p.startswith("architecture") else "UNMATCHED"
