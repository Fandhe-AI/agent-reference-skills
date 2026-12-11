"""Usage: python3 -I assemble.py <tools dir> <gcp dir> -> agent-platform-ml-selection.md を src + 生成表（agent-platform-ml-lists.md・denom.md）から組み立てる"""
import sys
T, S = sys.argv[1], sys.argv[2]
s = open(f"{T}/agent-platform-ml-selection.src.md", encoding="utf-8").read()
s = s.replace("@@LISTS@@", open(f"{T}/agent-platform-ml-lists.md", encoding="utf-8").read().rstrip("\n")).replace("@@DENOM@@", open(f"{T}/denom.md", encoding="utf-8").read().rstrip("\n"))
assert "@@" not in s
open(f"{S}/agent-platform-ml-selection.md", "w", encoding="utf-8").write(s)
