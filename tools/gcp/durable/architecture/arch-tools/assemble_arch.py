"""Usage: python3 -I assemble_arch.py <S> -> arch-selection.md を arch-tools/arch-selection.src.md と arch-lists.md（gen_arch_lists.py の出力）から組み立てる"""
import sys
S = sys.argv[1]
s = open(f"{S}/arch-tools/arch-selection.src.md", encoding="utf-8").read()
s = s.replace("@@LISTS@@", open(f"{S}/arch-lists.md", encoding="utf-8").read().rstrip("\n"))
assert "@@" not in s
open(f"{S}/arch-selection.md", "w", encoding="utf-8").write(s)
