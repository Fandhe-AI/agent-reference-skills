"""Usage: python3 -I assemble.py <tools dir> <gcp dir> -> *-selection.md を src + 生成表から組み立てる"""
import sys
T, S = sys.argv[1], sys.argv[2]
den = open(f"{T}/denom.md", encoding="utf-8").read()
for pre, out in (("agent-platform", "agent-platform"), ("agent-search", "agent-search"), ("gemini-enterprise-cx", "gemini-enterprise-cx")):
    s = open(f"{T}/{pre}-selection.src.md", encoding="utf-8").read()
    s = s.replace("@@LISTS@@", open(f"{T}/{pre}-lists.md", encoding="utf-8").read()).replace("@@DENOM@@", den)
    assert "@@" not in s
    open(f"{S}/{out}-selection.md", "w", encoding="utf-8").write(s)
