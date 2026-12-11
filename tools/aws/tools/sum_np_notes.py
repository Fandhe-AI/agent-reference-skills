#!/usr/bin/env python3
"""公開ページの Notes の「Not published」の件数を読み、サービスごとに 1 回だけ数えて合計する（2026-12-01）。
ユーザー決定 6 の失う分（JSON にだけある action 253、op→action 対応 277、action×リソース型 67、リソース型 13、
condition key 7。opmap_differ 3 は別掲）と一致するかを、生成器・not_published.tsv を読まずにページだけから確かめる。
使い方: python3 -I sum_np_notes.py <生成物のルート>
数え方: references/api/<id>/ のページは model id ごと、references/iam-actions/<prefix>(-N).md は prefix ごと、
「for the IAM prefix `p`」は p ごとに 1 回（分割ページ・複数モデルに同じ文があっても重ねない）。"""
import sys, os, re, glob, collections
root = sys.argv[1]
seen = {}
for p in glob.glob(os.path.join(root, '**', 'references', '**', '*.md'), recursive=True):
    rel = p.replace(os.sep, '/')
    for l in open(p, encoding='utf-8'):
        if not l.startswith('- Not published'):
            continue
        m = re.search(r'/references/api/([^/]+)/', rel)
        if m:
            for n in re.findall(r'maps (\d+) operation\(s\) of this service to IAM actions', l):
                seen[('opmap_json_only', m.group(1))] = int(n)
            for n in re.findall(r'maps (\d+) operation\(s\) to a different set', l):
                seen[('opmap_differ', m.group(1))] = int(n)
            for n, px in re.findall(r'lists (\d+) action\(s\) for the IAM prefix `([^`]+)`', l):
                seen[('json_only_actions', px)] = int(n)
            for n in re.findall(r'lists (\d+) action\(s\) under another IAM prefix related to this service', l):
                seen[('json_only_actions', 'unnamed:' + m.group(1))] = int(n)
        m = re.search(r'/references/iam-actions/([^/]+?)(-\d+)?\.md$', rel)
        if m:
            px = m.group(1)
            for n, lab in re.findall(r'(\d+) (actions|action/resource-type pairs|resource types|condition keys)', l):
                k = {'actions': 'json_only_actions', 'action/resource-type pairs': 'action_resource_pairs',
                     'resource types': 'resource_types', 'condition keys': 'condition_keys'}[lab]
                seen[(k, px)] = int(n)
tot = collections.Counter()
for (k, _), n in seen.items():
    tot[k] += n
print('sums from published Notes (each service / prefix once):', dict(sorted(tot.items())))
