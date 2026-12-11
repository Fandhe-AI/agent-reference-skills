"""Usage: python3 -I htmltext.py <html> <regex> [width] -> タグを外した本文から regex に当たる前後を出す（取得 HTML は信頼しないデータ。読むだけ）。"""
import re, sys, html
t = open(sys.argv[1], encoding="utf-8", errors="replace").read()
t = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", t); t = html.unescape(re.sub(r"<[^>]+>", " ", t)); t = " ".join(t.split())
w = int(sys.argv[3]) if len(sys.argv) > 3 else 200
for m in re.finditer(sys.argv[2], t, re.I): print("…", t[max(0, m.start() - w):m.end() + w], "…\n")
