#!/usr/bin/env python3
"""機械生成 PR の前に、モデルの説明そのものの誤りの候補を種類別に洗い出す（2026-12-02、#1487 が Codex 5 ラウンドで収束しなかったため。
ユーザー判断: 事前監査をしてから機械生成 PR を出す）。候補を出すだけで、正誤は付けない（正誤は公式ページの verbatim の引用があるものだけ
data/errata.tsv に足す）。

使い方: python3 -I preaudit.py <api-models-aws dir> <out dir> [--models id,id,...] [--units-dir <units dir>]
  --units-dir: その下の <skill>-<n>.txt に出てくる references/api/<model>/ のモデルを対象にする（承認範囲）。--models と併用可。
  どちらも無ければ全モデル。
出力: <out>/<class>.tsv（候補の一覧）と標準出力の件数（種類別・モデル別）。

種類（brief の a〜f）:
  a_bounds      同じ構造体の下限 / 上限の組（*GreaterThan / *LessThan、Min* / Max*、Start* / End*、*After / *Before、From* / To*、
                Earliest* / Latest*、Oldest* / Newest*、Lower* / Upper*）で、説明の最初の文が逆の語（下限側に maximum / latest / upper /
                at most / newest、上限側に minimum / earliest / lower / at least / oldest）だけを使うもの
  b_xref        説明が名指しする operation 名・API Reference のページ（API_[ns_]<Name>.html）で、(1) どのモデルにも operation・シェイプとして
                無い名前、(2) <Op>Input / <Op>Request / <Op>Output / <Op>Result のシェイプ（とそのメンバー）の説明が、<Op> と前方一致で
                違う operation 名を名指しするもの（PutMultiRegionAccessPoint と PutMultiRegionAccessPointPolicy の型）
  c_copy        (1) 同じ構造体の名前の違うメンバーで説明が同一（40 字以上）、(2) メンバー名と説明の概念の食い違い（名前に Tag で説明が
                metadata だけ、Metadata で tags だけ、Source で destination だけ、Destination で source だけ）
  d_names       (1) enum を型に持つメンバーの説明が `...` で書く大文字の値で、その enum に無いもの、(2) 説明が `...` で書く CamelCase の語で、
                そのモデルのどの operation・シェイプ・メンバー・enum の値にも無いもの
  f_request_response  *Output / *Response / *Result の説明が request / input を主語にする、*Input / *Request の説明が response / output を
                主語にする（GCP の REST_ERRATA の「Response 型を Request for ... と書く」誤記の型）
e（ARN の例と pattern、数の食い違い）は scan_arn_examples.py / scan_number_conflicts.py が出す。"""
import sys, os, re, json, glob, collections, html

LOWER = re.compile(r'^(.*)(GreaterThan|After|From|Start|Min|Minimum|Earliest|Oldest|Lower)(.*)$')
PAIRS = [('GreaterThan', 'LessThan'), ('After', 'Before'), ('From', 'To'), ('Start', 'End'), ('Min', 'Max'),
         ('Minimum', 'Maximum'), ('Earliest', 'Latest'), ('Oldest', 'Newest'), ('Lower', 'Upper')]
LOW_WORDS = r'\b(minimum|earliest|lower|at least|oldest|start(?:ing)?|beginning|after)\b'
HIGH_WORDS = r'\b(maximum|latest|upper|at most|newest|end(?:ing)?|before)\b'
OPVERB = r'(?:Get|Put|List|Create|Delete|Update|Describe|Start|Stop|Batch|Associate|Disassociate|Attach|Detach|Enable|Disable|' \
         r'Add|Remove|Tag|Untag|Register|Deregister|Modify|Reset|Restore|Copy|Import|Export|Send|Submit|Cancel|Accept|Reject|Invoke|' \
         r'Publish|Subscribe|Unsubscribe|Set|Test|Validate|Search|Query|Scan|Run|Execute|Terminate|Reboot|Purge|Upload|Download|' \
         r'Abort|Complete|Initiate|Generate|Request|Retry|Rotate|Revoke|Assume|Decode|Encrypt|Decrypt|Sign|Verify|Write|Read|Select)'
OPNAME = re.compile(r'\b(' + OPVERB + r'[A-Z][A-Za-z0-9]+)\b')
APILINK = re.compile(r'API_(?:([A-Za-z0-9-]+)_)?([A-Z][A-Za-z0-9]+)\.html')


def plain(d):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', html.unescape(d or ''))).strip()


def first_sentence(t):
    m = re.match(r'(.+?[.!?])(\s|$)', t)
    return m.group(1) if m else t


def doc(x):
    return x.get('traits', {}).get('smithy.api#documentation', '')


def load_models(root, only):
    out = {}
    for f in sorted(glob.glob(os.path.join(root, 'models', '*', 'service', '*', '*.json'))):
        mid = f.split(os.sep)[-4]
        if only and mid not in only:
            continue
        out[mid] = json.load(open(f, encoding='utf-8'))['shapes']
    return out


def main():
    root, outd = sys.argv[1], sys.argv[2]
    only = set()
    if '--models' in sys.argv:
        only |= set(sys.argv[sys.argv.index('--models') + 1].split(','))
    if '--units-dir' in sys.argv:
        for f in glob.glob(os.path.join(sys.argv[sys.argv.index('--units-dir') + 1], '*.txt')):
            for l in open(f, encoding='utf-8'):
                m = re.match(r'skills/[^/]+/references/api/([^/]+)/', l)
                if m:
                    only.add(m.group(1))
    # 全モデルの operation 名・シェイプ名（b の「どこにも無い名前」の判定用）
    allm = load_models(root, set())
    every_name = set()
    for sh in allm.values():
        every_name |= {k.split('#')[1] for k in sh}
    models = {k: v for k, v in allm.items() if not only or k in only}
    os.makedirs(outd, exist_ok=True)
    C = collections.defaultdict(list)
    for mid, sh in models.items():
        ops = {k.split('#')[1] for k, v in sh.items() if v['type'] == 'operation'}
        names = {k.split('#')[1] for k in sh}
        members = {mn for v in sh.values() for mn in (v.get('members') or {})}
        enumvals = set()
        for v in sh.values():
            if v['type'] in ('enum', 'intEnum'):
                for mn, m in (v.get('members') or {}).items():
                    enumvals.add(mn)
                    ev = m.get('traits', {}).get('smithy.api#enumValue')
                    if isinstance(ev, str):
                        enumvals.add(ev)
        known = ops | names | members | enumvals
        for sid, s in sh.items():
            sn = sid.split('#')[1]
            mem = s.get('members') or {}
            docs = [('-', doc(s))] + [(mn, doc(m)) for mn, m in mem.items()]
            # a) 下限 / 上限の組
            if s['type'] in ('structure', 'union'):
                for mn in mem:
                    for lo, hi in PAIRS:
                        if lo in mn:
                            pair = mn.replace(lo, hi, 1)
                            if pair in mem:
                                dl = first_sentence(plain(doc(mem[mn]))).lower()
                                dh = first_sentence(plain(doc(mem[pair]))).lower()
                                bad_l = re.search(HIGH_WORDS, dl) and not re.search(LOW_WORDS, dl)
                                bad_h = re.search(LOW_WORDS, dh) and not re.search(HIGH_WORDS, dh)
                                if bad_l or bad_h:
                                    C['a_bounds'].append((mid, sn, f'{mn} / {pair}', dl[:160], dh[:160]))
            # b) 名指しの食い違い
            base = re.sub(r'(Input|Request|Output|Result|Response)$', '', sn)
            for mn, d in docs:
                if not d:
                    continue
                for ns, nm in APILINK.findall(d):
                    if nm not in every_name:
                        C['b_xref'].append((mid, sn, mn, f'link to API_{ns + "_" if ns else ""}{nm}.html: no operation or shape of that name in any model', plain(d)[:160]))
                if base != sn and base in ops:
                    for nm in set(OPNAME.findall(plain(d))):
                        if nm != base and (base.startswith(nm) or nm.startswith(base)):
                            C['b_xref'].append((mid, sn, mn, f'names `{nm}` in the documentation of a `{base}` shape', plain(d)[:160]))
                for nm in set(OPNAME.findall(plain(d))):
                    if nm not in every_name and any(o.startswith(nm) for o in ops):
                        C['b_xref'].append((mid, sn, mn, f'names `{nm}`, which is not an operation or shape (closest: '
                                            f'{sorted(o for o in ops if o.startswith(nm))[:2]})', plain(d)[:160]))
            # c) 写し間違い
            if s['type'] in ('structure', 'union'):
                seen = collections.defaultdict(list)
                for mn, m in mem.items():
                    t = plain(doc(m))
                    if len(t) >= 40:
                        seen[t].append(mn)
                for t, ms in seen.items():
                    if len(ms) > 1:
                        C['c_copy'].append((mid, sn, ' / '.join(ms), 'identical documentation on different members', t[:160]))
                for mn, m in mem.items():
                    t = plain(doc(m)).lower()
                    rules = [('Tag', r'\bmetadata\b', r'\btags?\b'), ('Metadata', r'\btags?\b', r'\bmetadata\b'),
                             ('Source', r'\bdestination\b', r'\bsource\b'), ('Destination', r'\bsource\b', r'\bdestination\b')]
                    for key, bad, good in rules:
                        if key in mn and re.search(bad, t) and not re.search(good, t):
                            C['c_copy'].append((mid, sn, mn, f'name has `{key}` but the documentation says {bad} only', t[:160]))
            # d) 無い名前・enum の値
            for mn, m in mem.items():
                d = doc(m)
                if not d:
                    continue
                tgt = sh.get(m.get('target', ''), {})
                if tgt.get('type') == 'enum':
                    vals = set(tgt.get('members', {})) | {x.get('traits', {}).get('smithy.api#enumValue') for x in tgt.get('members', {}).values()}
                    for v in set(re.findall(r'<code>([A-Z][A-Z0-9_]{2,})</code>', d)):
                        if v not in vals:
                            C['d_names'].append((mid, sn, mn, f'enum value `{v}` is not in `{m["target"].split("#")[1]}`', plain(d)[:160]))
                for v in set(re.findall(r'<code>([A-Z][a-z]+(?:[A-Z][a-z0-9]+)+)</code>', d)):
                    if v not in known and v not in every_name:
                        C['d_names'].append((mid, sn, mn, f'`{v}` is not an operation, shape, member or enum value of this model', plain(d)[:160]))
            # f) Request / Response の主語
            sd = first_sentence(plain(doc(s))).lower()
            if sd and s['type'] == 'structure':
                if re.search(r'(Output|Response|Result)$', sn) and re.match(r'(the )?(request|input)\b', sd):
                    C['f_request_response'].append((mid, sn, '-', 'response shape described as a request', sd[:160]))
                if re.search(r'(Input|Request)$', sn) and re.match(r'(the )?(response|output|result)\b', sd):
                    C['f_request_response'].append((mid, sn, '-', 'request shape described as a response', sd[:160]))
    print('models', len(models))
    for k in sorted(C):
        rows = sorted(set(C[k]))
        with open(os.path.join(outd, k + '.tsv'), 'w', encoding='utf-8') as w:
            w.write('model\tshape\tmember\treason\tdoc\n' if k != 'a_bounds' else 'model\tshape\tmembers\tdoc_low\tdoc_high\n')
            for r in rows:
                w.write('\t'.join(str(x).replace('\t', ' ') for x in r) + '\n')
        print(k, len(rows), dict(collections.Counter(r[0] for r in rows).most_common(12)))


if __name__ == '__main__':
    main()
