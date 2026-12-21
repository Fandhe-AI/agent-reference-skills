#!/usr/bin/env python3
"""data/errata.tsv の各行を確かめる（2026-12-02、#1487 round 3）。生成器は import しない。
使い方: python3 -I check_errata.py <generated root> <api-models-aws dir> [--self-test]
各行について:
- E1 モデル: そのモデルの <shape>.<member> の documentation（タグを外し空白を畳んだもの）に match がある（無ければ誤りが直ったか match が古い）。
- E2 出典: guide_quote が、手元に保存した公式ページ（data/errata-src/ の Markdown twin。URL の .html を .md にし、
  docs.aws.amazon.com/ の後の / を __ にしたファイル名。Service Authorization Reference の list_*.html は data/sar_full.md）に
  verbatim である（twin の {{...}} の書き方の違いは比べる前に外す）。
- kind adapted の行は E2 を見ず、E3 は Notes の `- Adapted from the official docs: <comment>` の行で見る（2026-12-13）。
- E3 ページ: そのモデルの生成ページのどれかの Notes に `<shape>.<member>` と url を含む正誤の行がある。
- E4 セル（gen96）: kind adapted の `pattern:` 行は、そのシェイプの表の `<member>` の行の Constraints に table_text があり、
  match（`pattern:` の後ろ）が無い（表のセルの '|' は '\\|' にして比べる）。
--partial: 一部のページだけの木では、シェイプ（または operation）の見出しが木にある行だけ E3 を見る。
--self-test: match を壊した行・guide_quote を壊した行・ページに無い行で E1・E2・E3 がそれぞれ NG になることを確かめる。
  kind adapted の `pattern:` 行があれば、table_text を壊した行で E4 が NG になることも確かめる（gen96）。"""
import sys, os, re, csv, json, glob, html

PARTIAL = '--partial' in sys.argv

A = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def plain(d):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', html.unescape(d or ''))).strip()


def norm(t):
    return re.sub(r'\s+', ' ', t.replace('{{', '').replace('}}', '')).strip()


def local_source(url):
    if '/service-authorization/latest/reference/list_' in url:
        return os.path.join(A, 'data', 'sar_full.md')
    # 2026-12-14: Docker のドキュメント（docs.docker.com の Markdown twin = URL の末尾の / を .md にしたもの）。ファイル名は
    # ホストから始めて / を __ にしたもの（ECS の DockerVolumeConfiguration の docker volume create のオプション）
    if url.startswith('https://docs.docker.com/'):
        rel = url.split('https://', 1)[1].split('#')[0].rstrip('/') + '.md'
        return os.path.join(A, 'data', 'errata-src', rel.replace('/', '__'))
    rel = url.split('https://docs.aws.amazon.com/', 1)[-1].split('#')[0]
    rel = re.sub(r'\.html$', '.md', rel)
    return os.path.join(A, 'data', 'errata-src', rel.replace('/', '__'))


def check(e, models, gen):
    probs = []
    files = glob.glob(os.path.join(models, 'models', e['model'], 'service', '*', '*.json'))
    if not files:
        return [f'E1 no model {e["model"]}']
    sh = json.load(open(files[0], encoding='utf-8'))['shapes']
    key = next((k for k in sh if k.endswith('#' + e['shape'])), None)
    if e['shape'] == '*':    # 全シェイプのそのメンバー（どれか 1 つに match があれば良し）
        doc = ' '.join(v.get('members', {}).get(e['member'], {}).get('traits', {}).get('smithy.api#documentation', '')
                       for v in sh.values())
    elif e['member'] == '-':   # シェイプ自身の説明
        doc = sh.get(key, {}).get('traits', {}).get('smithy.api#documentation', '') if key else ''
    else:
        doc = sh.get(key, {}).get('members', {}).get(e['member'], {}).get('traits', {}).get('smithy.api#documentation', '') if key else ''
    if e['match'].startswith('pattern:'):   # 2026-12-14: メンバーに効く smithy.api#pattern（メンバー自身か target の trait）
        m = sh.get(key, {}).get('members', {}).get(e['member'], {}) if key else {}
        pat = m.get('traits', {}).get('smithy.api#pattern') or \
            sh.get(m.get('target', ''), {}).get('traits', {}).get('smithy.api#pattern') or ''
        if not e['match'][len('pattern:'):].strip():   # gen127: 空の文字列は常に含まれるので、含むかの検査だけでは素通りする
            probs.append(f'E1 `{e["shape"]}.{e["member"]}`: match is empty after pattern:')
        elif e['shape'] == '*' or e['member'] in ('-', '*') or e['match'][len('pattern:'):] not in pat:
            probs.append(f'E1 `{e["shape"]}.{e["member"]}`: match not in the smithy.api#pattern of the member')
    elif e['match'] not in plain(doc):
        probs.append(f'E1 `{e["shape"]}.{e["member"]}`: match not in the model documentation')
    # kind adapted（2026-12-13）: 安全性のために例を直した行で、出典の列は空。E2 は見ず、E3 は Notes の
    # `- Adapted from the official docs: <comment>` の行で見る
    adapted = e['kind'] == 'adapted'
    src = local_source(e['url']) if not adapted else None
    if adapted:
        pass
    elif not os.path.exists(src):
        probs.append(f'E2 no saved copy of {e["url"]} ({os.path.basename(src)})')
    elif norm(e['guide_quote']) not in norm(open(src, encoding='utf-8').read()):
        probs.append(f'E2 guide_quote not verbatim in {os.path.basename(src)}')
    pages = glob.glob(os.path.join(gen, '*', 'references', 'api', e['model'], '*.md'))
    tgt = e['shape'] if e['member'] == '-' else f'{e["shape"]}.{e["member"]}'
    # --partial（試行 PR の木など一部のページだけの木）: そのシェイプか operation の見出しがある木だけで E3 を見る。operation ページの
    # 入出力の構造体（<Op>Request 等）は見出しが無いので、その operation の見出しで代える
    if PARTIAL:
        base = re.sub(r'(Input|Request|Output|Result|Response)$', '', e['shape'])
        heads = {f'### {e["shape"]}', f'### `{e["shape"]}`', f'### `{base}`'}
        if not any(l.rstrip() in heads for p in pages for l in open(p, encoding='utf-8')):
            return probs
    if adapted:
        if not any(re.search(r'^' + re.escape('- Adapted from the official docs: ' + e['comment']) + r'$',
                             open(p, encoding='utf-8').read(), re.M) for p in pages):
            probs.append(f'E3 no Adapted Notes line for `{e["shape"]}.{e["member"]}` on the pages of {e["model"]}')
        if e['match'].startswith('pattern:'):
            probs += cell_check(e, pages)
        return probs
    tre = (r'[A-Za-z0-9]+\.' + re.escape(e['member'])) if e['shape'] == '*' else re.escape(tgt)
    if not any(re.search(r'^- (Source inconsistency|Corrected from the official docs): .*`' + tre
                         + r'`.*' + re.escape(e['url']), open(p, encoding='utf-8').read(), re.M) for p in pages):
        probs.append(f'E3 no Notes line for `{e["shape"]}.{e["member"]}` on the pages of {e["model"]}')
    return probs


RT_LINE = re.compile(r'^(?:Request|Response) \(`([^`]+)`\):\s*$')


def member_rows(pages, shape, member):
    """`### <shape>` の節（次の `## ` / `### ` まで）の表と、operation の節の `Request (`<shape>`):` / `Response (`<shape>`):`
    の表（gen125: 入出力の構造体は operations ページにこの形で出る）の `<member>` の行。"""
    out = []
    for p in pages:
        sec = False
        for l in open(p, encoding='utf-8'):
            if l.startswith('### ') or l.startswith('## '):
                sec = l.rstrip() in (f'### {shape}', f'### `{shape}`')
            elif RT_LINE.match(l):
                sec = RT_LINE.match(l).group(1) == shape
            elif sec and l.startswith(f'| `{member}` |'):
                out.append(l)
    return out


def cell_check(e, pages):
    """E4（gen96）: kind adapted の `pattern:` 行の表のセル。"""
    if not e['table_text'].strip():   # gen128: 空の table_text は常にどの行にも含まれるので、含むかの検査だけでは素通りする
        return [f'E4 adapted pattern row of `{e["shape"]}.{e["member"]}` has an empty table_text']
    rows = member_rows(pages, e['shape'], e['member'])
    new = e['table_text'].replace('|', '\\|')
    old = e['match'][len('pattern:'):].replace('|', '\\|')
    if not rows:
        return [f'E4 no table row for `{e["shape"]}.{e["member"]}` on the pages of {e["model"]}']
    if not all(new in r and old not in r for r in rows):
        return [f'E4 table row of `{e["shape"]}.{e["member"]}` does not show the adapted pattern (or still shows the match)']
    return []


def main():
    gen, models = sys.argv[1], sys.argv[2]
    rows = list(csv.DictReader(open(os.path.join(A, 'data', 'errata.tsv'), encoding='utf-8'), delimiter='\t'))
    bad = 0
    for i, e in enumerate(rows, 2):
        for x in check(e, models, gen):
            bad += 1
            print(f'NG errata.tsv:{i} {x}')
    print('errata rows', len(rows), 'findings', bad)
    rc = 1 if bad else 0
    if '--self-test' in sys.argv and rows:
        e = rows[0]
        for lab, k, v, rule in (('broken match', 'match', 'NO SUCH TEXT IN THE MODEL', 'E1'),
                                ('broken guide_quote', 'guide_quote', 'NO SUCH TEXT ON THE PAGE', 'E2'),
                                ('member not on any page', 'member', 'NoSuchMemberForSelfTest', 'E3'),
                                ('empty pattern: match', 'match', 'pattern:', 'E1'),
                                ('blank pattern: match', 'match', 'pattern:   ', 'E1')):
            got = [x for x in check(dict(e, **{k: v}), models, gen) if x.startswith(rule)]
            print(f'self-test {lab}: {rule}', 'NG as expected' if got else 'PASSED (bad)')
            rc |= 0 if got else 1
        ap = next((r for r in rows if r['kind'] == 'adapted' and r['match'].startswith('pattern:')), None)
        if ap:
            got = [x for x in check(dict(ap, table_text='NO SUCH PATTERN ON THE PAGE'), models, gen) if x.startswith('E4')]
            print('self-test broken adapted pattern table_text: E4', 'NG as expected' if got else 'PASSED (bad)')
            rc |= 0 if got else 1
            for lab, v in (('empty', ''), ('blank', '   ')):   # gen128: table_text が空・空白だけの行は E4 の NG
                got = [x for x in check(dict(ap, table_text=v), models, gen) if x.startswith('E4')]
                print(f'self-test {lab} adapted pattern table_text: E4', 'NG as expected' if got else 'PASSED (bad)')
                rc |= 0 if got else 1
    if '--self-test' in sys.argv:
        # gen125: operation ページの `Request (`<入力構造体>`):` / `Response (`<出力構造体>`):` の表も member_rows が見つけること
        import tempfile
        td = tempfile.mkdtemp(prefix='check_errata_selftest_')
        tf = os.path.join(td, 'operations-1.md')
        try:
            open(tf, 'w', encoding='utf-8').write('\n'.join([
                '## Options / Props', '', '### `DoThing`', '', 'Request (`DoThingInput`):', '', '| Name | Type |', '|---|---|',
                '| `mark` | string |', '', 'Response (`DoThingOutput`):', '', '| Name | Type |', '|---|---|', '| `mark` | string |', '',
                'Errors: none', '', '### `Other`', '', 'Request (`OtherInput`):', '', '| Name | Type |', '|---|---|', '| `mark` | string |', '']))
            for lab, shp, exp in (('input structure table', 'DoThingInput', 1), ('output structure table', 'DoThingOutput', 1),
                                  ('the operation section itself', 'DoThing', 0), ('a structure that is on no page', 'NoSuchInput', 0)):
                n = len(member_rows([tf], shp, 'mark'))
                print(f'self-test member_rows ({lab}): {n} row(s)', 'as expected' if n == exp else 'UNEXPECTED (bad)')
                rc |= 0 if n == exp else 1
        finally:
            os.remove(tf)
            os.rmdir(td)
    sys.exit(rc)


if __name__ == '__main__':
    main()
