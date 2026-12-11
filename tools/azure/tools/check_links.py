"""生成ページの相対リンクとアンカーの検査（gen_common の gh_anchor とは別実装）。
- フェンスとコードスパンの外の `](target)` を集め、http(s) / mailto 以外は同じスキル内に実在すること（スキルルート外は NG）
- `#fragment` があれば、リンク先（または同じページ）の見出しから GitHub の規則でアンカーを作り、存在すること
  （小文字化、英数字・`-`・`_`・空白以外を削除、空白を `-`、同じアンカーの 2 回目以降は `-1`, `-2`）

Usage: python3 -I check_links.py GEN_ROOT [GLOB=azure-*]
"""
import glob
import os
import re
import sys

_cache = {}


def anchors(path):
    if path not in _cache:
        t = open(path, encoding="utf-8").read()
        t = re.sub(r"^(```|~~~).*?^\1", "", t, flags=re.S | re.M)
        seen, out = {}, set()
        for h in re.findall(r"^#{1,6} (.+?)\s*#*\s*$", t, re.M):
            h = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", h)
            h = re.sub(r"\\(.)", r"\1", h.replace("`", ""))
            a = re.sub(r"[^\w\- ]", "", h.strip().lower()).replace(" ", "-")
            n = seen.get(a)
            seen[a] = (n or 0) + 1
            out.add(a if n is None else f"{a}-{n}")
        _cache[path] = out
    return _cache[path]


def main():
    gen = sys.argv[1]
    pat = sys.argv[2] if len(sys.argv) > 2 else "azure-*"
    bad, n = [], 0
    for skd in sorted(glob.glob(os.path.join(gen, pat))):
        if not os.path.isdir(skd):
            continue
        root = os.path.abspath(skd)
        for p in glob.glob(os.path.join(root, "**", "*.md"), recursive=True):
            t = open(p, encoding="utf-8").read()
            t = re.sub(r"^(```|~~~).*?^\1", "", t, flags=re.S | re.M)
            t = re.sub(r"``.*?``|`[^`\n]*`", "", t)
            for link in re.findall(r"\]\(([^)\s]+)\)", t):
                if re.match(r"^(https?:|mailto:)", link):
                    continue
                n += 1
                f, _, frag = link.partition("#")
                tgt = os.path.normpath(os.path.join(os.path.dirname(p), f)) if f else p
                rel = os.path.relpath(p, gen)
                if not tgt.startswith(root + os.sep):
                    bad.append((rel, link, "outside skill"))
                elif not os.path.exists(tgt):
                    bad.append((rel, link, "missing file"))
                elif frag and frag not in anchors(tgt):
                    bad.append((rel, link, "missing anchor"))
    print(f"relative links {n} broken {len(bad)}")
    for b in bad[:15]:
        print("  BROKEN", b)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
