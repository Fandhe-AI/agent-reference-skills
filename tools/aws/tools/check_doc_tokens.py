#!/usr/bin/env python3
"""生成ページの説明が、モデルの smithy.api#documentation にある `<...>` の語（タグではない本文。<Region> 等）を失っていないかを
調べる（2026-12-02、試行 PR #1487 の P0-2）。gen_ops は import しない（タグ名の一覧 doc_tags.KNOWN だけを共有する）。

使い方: python3 -I check_doc_tokens.py <generated root> <api-models-aws dir> [--self-test]
- モデルごとに、documentation の文字列を HTMLParser で読み、KNOWN に無いタグの形（開始タグの原文 `<Region>`・`<Bucket name>`、
  終了タグ `</name>`）と、データ中の `&lt;...&gt;` を語として集める。
- 生成物の <skill>/references/api/<model>/*.md を連結した本文に、その語が `<...>` か `\\<...>` の形で 1 回以上あれば良し。
  無い語が 1 つでもあれば NG（モデル単位。どのページかは問わない。ページに載らない説明の語は除く: service シェイプの説明は
  README に 1 文しか載らないので、service シェイプの語は数えない）。
- 出力: 調べたモデル数・語の数・失われた語の数（サービス別）と例。--self-test は、語を含む最初のモデルの本文から `<` を消した
  本文（以前の変換と同じ結果）で NG になることを確かめる。"""
import sys, os, re, json, glob, collections
from html.parser import HTMLParser
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from doc_tags import KNOWN  # noqa: E402


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tok = []

    def handle_starttag(self, tag, attrs):
        if tag not in KNOWN:
            self.tok.append(self.get_starttag_text())

    def handle_startendtag(self, tag, attrs):
        if tag not in KNOWN:
            self.tok.append(self.get_starttag_text())

    def handle_data(self, data):
        self.tok += re.findall(r'<[^<>\s][^<>]*>', data)


def tokens(doc):
    p = P(); p.feed(doc); p.close()
    out = []
    for t in p.tok:
        t = re.sub(r'\s+', ' ', t.strip())
        if t not in out:
            out.append(t)
    return out


RENDERED = {'operation', 'structure', 'union', 'enum', 'intEnum'}


def docs(shapes, skip):
    """生成ページに載る説明だけ（operation、structure / union / enum / intEnum とそのメンバー）。string 等の単純型の
    シェイプ自身の説明はページに載らない（メンバーの説明だけが載る）ので数えない。"""
    for sid, sh in shapes.items():
        if sid in skip or sh['type'] not in RENDERED:
            continue
        for k, v in [('', sh)] + list(sh.get('members', {}).items()):
            d = v.get('traits', {}).get('smithy.api#documentation')
            if d:
                yield d


def present(text, t):
    # 生成器は表のセルで | を \|、強調記号 _ * と [ ] ( を \ でエスケープするので、比べる前に外す
    text = re.sub(r'\\([|_*\[\]()])', r'\1', text)
    inner = t[1:-1]
    return ('<' + inner + '>') in text or ('\\<' + inner + '>') in text or \
        (re.sub(r'\s+', ' ', '\\<' + inner + '>') in re.sub(r'\s+', ' ', text))


def main():
    gen, models = sys.argv[1], sys.argv[2]
    pages = collections.defaultdict(str)
    for f in glob.glob(os.path.join(gen, '*', 'references', 'api', '*', '*.md')):
        pages[os.path.basename(os.path.dirname(f))] += open(f, encoding='utf-8').read() + '\n'
    lost = collections.Counter()
    ex = {}
    n_tok = n_models = 0
    cases = []
    for f in sorted(glob.glob(os.path.join(models, 'models', '*', 'service', '*', '*.json'))):
        mid = f.split(os.sep)[-4]
        if mid not in pages:
            continue
        sh = json.load(open(f, encoding='utf-8'))['shapes']
        svc = {k for k, v in sh.items() if v['type'] == 'service'}
        toks = []
        for d in docs(sh, svc):
            for t in tokens(d):
                if t not in toks:
                    toks.append(t)
        if not toks:
            continue
        n_models += 1
        n_tok += len(toks)
        cases.append((mid, toks))
        for t in toks:
            if not present(pages[mid], t):
                lost[mid] += 1
                ex.setdefault(mid, t)
    print('models with <...> tokens', n_models, 'tokens', n_tok, 'lost', sum(lost.values()))
    for m, n in lost.most_common():
        print(f'  LOST {m}\t{n}\te.g. {ex[m]!r}')
    rc = 1 if lost else 0
    if '--self-test' in sys.argv and cases:
        mid, toks = cases[0]
        old = pages[mid].replace('\\<', '').replace('<', '')
        miss = sum(1 for t in toks if not present(old, t))
        print(f'self-test {mid}: tokens {len(toks)} lost after stripping "<" {miss}', 'NG as expected' if miss else 'PASSED (bad)')
        rc |= 0 if miss else 1
    sys.exit(rc)


if __name__ == '__main__':
    main()
