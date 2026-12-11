#!/usr/bin/env python3
"""全モデルの smithy.api#documentation を HTMLParser で読み、タグとして扱われる語を数える（2026-12-02、P0-2 の調査）。
KNOWN（gen_ops._H2M が意味を持たせるタグと、AWS docs の HTML に出る書式タグ）以外は「タグの形をした本文」（<Region> 等の
プレースホルダー）とみなし、旧変換（タグを捨てる）で消えていたものとしてサービス別に数える。何も書き出さない。
使い方: python3 -I scan_doc_tags.py <api-models-aws dir> [--all-tags]"""
import sys, os, json, glob, collections
from html.parser import HTMLParser
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from doc_tags import KNOWN  # noqa: E402


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags = []

    def handle_starttag(self, tag, attrs):
        self.tags.append(('start', tag, self.get_starttag_text()))

    def handle_startendtag(self, tag, attrs):
        self.tags.append(('startend', tag, self.get_starttag_text()))

    def handle_endtag(self, tag):
        self.tags.append(('end', tag, f'</{tag}>'))


def docs(x):
    if isinstance(x, dict):
        for k, v in x.items():
            if k == 'smithy.api#documentation' and isinstance(v, str):
                yield v
            else:
                yield from docs(v)
    elif isinstance(x, list):
        for v in x:
            yield from docs(v)


def main():
    root = sys.argv[1]
    allt = collections.Counter()
    unk_by_svc = collections.Counter()
    strings_by_svc = collections.Counter()
    ex = {}
    for f in sorted(glob.glob(os.path.join(root, 'models', '*', 'service', '*', '*.json'))):
        svc = f.split(os.sep)[-4]
        for d in docs(json.load(open(f, encoding='utf-8'))):
            p = P(); p.feed(d); p.close()
            hit = False
            for kind, tag, raw in p.tags:
                allt[tag] += 1
                if tag not in KNOWN:
                    unk_by_svc[svc] += 1; hit = True
                    ex.setdefault(svc, raw)
            strings_by_svc[svc] += hit
    print('services with unknown tags', len(unk_by_svc), 'tokens', sum(unk_by_svc.values()),
          'documentation strings', sum(strings_by_svc.values()))
    for s, n in unk_by_svc.most_common():
        print(f'  {s}\t{n} tokens in {strings_by_svc[s]} strings\te.g. {ex[s]!r}')
    if '--all-tags' in sys.argv:
        print('all tag names', allt.most_common())


if __name__ == '__main__':
    main()
