#!/usr/bin/env python3
"""部分版 SKILL.md の検査: description が完全版と同一か、完全版と同一か（最終 idx 用）、frontmatter キー。使い方: skillmd_check.py <branch SKILL.md> <hand SKILL.md>"""
import re, sys
a, b = (open(x, encoding='utf-8').read() for x in sys.argv[1:3])
fm = lambda t: t.split('\n---', 1)[0]
desc = lambda t: re.sub(r'\s+', ' ', re.search(r'^description: >-?\n((?:  .*\n?)+)', fm(t), re.M).group(1)).strip()
keys = sorted(re.findall(r'^([a-z-]+):', fm(a), re.M))
later = a.count('後続 PR')
print(f"skill: desc_same={desc(a) == desc(b)} full_same={a == b} keys={keys == ['description', 'name', 'user-invocable']} lines={a.count(chr(10))} later_mentions={later}")
