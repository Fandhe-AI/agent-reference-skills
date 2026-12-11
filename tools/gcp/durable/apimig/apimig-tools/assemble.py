"""Usage: python3 -I assemble.py <tools dir> <gcp dir> -> apimig-selection.md を src + 生成表（apimig-lists.md・denom.md）から組み立てる"""
import sys
T, S = sys.argv[1], sys.argv[2]
s = open(f"{T}/apimig-selection.src.md", encoding="utf-8").read()
s = s.replace("@@LISTS@@", open(f"{T}/apimig-lists.md", encoding="utf-8").read().rstrip("\n")).replace("@@DENOM@@", open(f"{T}/denom.md", encoding="utf-8").read().rstrip("\n"))
assert "@@" not in s
open(f"{S}/apimig-selection.md", "w", encoding="utf-8").write(s)
