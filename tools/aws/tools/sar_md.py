#!/usr/bin/env python3
"""Service Authorization Reference の full.md（Markdown twin の連結版）をサービス節ごとに解析する。
JSON（servicereference.us-east-1.amazonaws.com）に無い説明文（action の Description、condition key の Description、
resource type のドキュメント URL）を補うためのパーサー。

使い方:
  python3 -I sar_md.py compare <full.md> <sar json dir>   # 全 prefix で JSON と md の名前集合を突合
  python3 -I sar_md.py dump <full.md> <prefix>            # 1 prefix の解析結果を JSON で出す
節の構造（2026-12-01 取得版で確認）:
  ### Actions, resources, and condition keys for <title>
  <title> (service prefix: `<prefix>`) provides ...
  #### API operations defined by ... / #### Actions defined by ... / #### Permission-only actions for ...
  #### Resource types defined by ...（表）/ #### Condition keys for ...（表）
同じ prefix が複数の節に分かれることがある（apigateway / aws-marketplace / ses 等）。その場合は和集合をとる。
2026-12-01 改訂（ユーザー決定 6: 公開物は SAR の Markdown だけから作る）:
- 同名の action が複数の節にあるとき、後の節で上書きせずに併合する（apigateway の GET / POST 等。以前は 190 組の
  action × リソース型を落としていた）。リソース型・condition key は出現順の和集合、説明は異なるものを <br> で連結、
  access level は異なる値があれば ', ' で連結して 'access_conflict' に記録する。
- リソース型・condition key は名前のリスト（'resource_list' / 'condkey_list'、リンクのテキスト）でも持つ。
  名前に空白を含むリソース型（lambda の `durable execution`）があるため、空白区切りの文字列は使わない。
- 「API operations defined by」節の各項目を 'opitems' に (operation, [SDK client], [IAM action]) で持つ。
- 節の docs URL（list_<prefix>.html のアンカー）は 'anchors' に持つ。"""
import sys, os, re, json, glob, collections

SEC = re.compile(r'^### Actions, resources, and condition keys for (.+)$', re.M)
PFX = re.compile(r'\(service prefix: `([^`]+)`\)')
ITEM = re.compile(r'^- \*\*\s+(?:\[([^\]]+)\]\(([^)]*)\)|([^*]+?))\s+\*\*\s*$', re.M)


def cells(line):
    # 表のセルを分割（セル内の \| は無い前提。2026-12-01 版で確認）
    return [c.strip() for c in line.strip().strip('|').split('|')]


def unlink(s):
    return re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s).replace('\\*', '*').replace('\\_', '_').strip()


def names(s):
    """セルや項目の値から、リンクのテキスト（リソース型・condition key の名前）を順に取り出す。リンクが無ければ
    <br /> と空白で区切る（名前に空白を含むものはリンクで書かれている。2026-12-01 版で確認）。"""
    ls = re.findall(r'\[([^\]]+)\]\(', s)
    if ls:
        return list(dict.fromkeys(unlink(x) for x in ls))
    return [unlink(x) for x in s.replace('<br />', ' ').split() if unlink(x)]


def parse(text):
    out = collections.defaultdict(lambda: {'titles': [], 'actions': {}, 'perm_only': set(), 'resources': {},
                                           'condkeys': {}, 'operations': set(), 'opitems': [], 'anchors': [],
                                           'access_conflict': []})

    def put(svc, name, new):
        # 同名 action の併合（複数の節に同じ action がある prefix）。後の節で上書きしない
        old = svc['actions'].get(name)
        # doc_urls: 同名 action が複数の節にあるときの全リンク（ELB v1 / v2、Lex v1 / v2 等は節ごとに別の API のページへ
        # リンクする）。doc_url は従来どおり最初のリンク。md_ops.refine が全リンクで action の API を判定する（2026-12-02）
        if old is None:
            new['doc_urls'] = [new['doc_url']] if new['doc_url'] else []
            svc['actions'][name] = new
            return
        if new['doc_url'] and new['doc_url'] not in old['doc_urls']:
            old['doc_urls'].append(new['doc_url'])
        for k in ('resource_list', 'condkey_list'):
            old[k] = old[k] + [x for x in new[k] if x not in old[k]]
        old['resources'] = ' '.join(old['resource_list'])
        old['condkeys'] = ' '.join(old['condkey_list'])
        if new['description'] and new['description'] not in old['description'].split('<br>'):
            old['description'] = (old['description'] + '<br>' + new['description']) if old['description'] else new['description']
        if new['access'] and new['access'] != old['access']:
            svc['access_conflict'].append((name, old['access'], new['access']))
            old['access'] = ', '.join(dict.fromkeys([x.strip() for x in (old['access'] + ',' + new['access']).split(',') if x.strip()]))
        if not old['doc_url']:
            old['doc_url'] = new['doc_url']
        if new.get('scenarios') or old.get('scenarios'):   # gen105: SCENARIO 行（同名 action を複数の節で併合するときも 1 組にそろえる）
            for k in ('base_resource_list', 'base_condkey_list'):
                old[k] = old.get(k, []) + [x for x in new.get(k, []) if x not in old.get(k, [])]
            # gen129: base_description も description と同じく、同名 action を複数の節で併合するとき片方を黙って落とさない
            # （重複を除いて <br> でつなぐ）。pin した SAR では SCENARIO を持つ action の併合は 0 件で、出力は変わらない
            ob_, nb_ = old.get('base_description', ''), new.get('base_description', '')
            old['base_description'] = (ob_ + '<br>' + nb_) if ob_ and nb_ and nb_ not in ob_.split('<br>') else (ob_ or nb_)
            old['scenarios'] = old.get('scenarios', []) + [s for s in new.get('scenarios', []) if s not in old.get('scenarios', [])]
    starts = [m for m in SEC.finditer(text)]
    for i, m in enumerate(starts):
        body = text[m.end(): starts[i + 1].start() if i + 1 < len(starts) else len(text)]
        pm = PFX.search(body)
        if not pm:
            continue
        svc = out[pm.group(1)]
        svc['titles'].append(m.group(1).strip())
        am = re.search(r'<a name="(list_[^"]+)"></a>', body)
        svc['anchors'].append(am.group(1) if am else '')
        # 節の冒頭の「View a list of the [API operations available for this service](URL)」（2026-12-02。md_ops.refine が
        # 別 prefix の action を足すときに、同じ API Reference を指す節かを確かめる）
        svc.setdefault('api_refs', [])
        for u in re.findall(r'\[API operations available for this service\]\(([^)]+)\)', body[:3000]):
            if u not in svc['api_refs']:
                svc['api_refs'].append(u)
        subs = re.split(r'^#### ', body, flags=re.M)
        for sub in subs[1:]:
            head, _, rest = sub.partition('\n')
            if head.startswith('API operations defined'):
                for it in ITEM.finditer(rest):
                    svc['operations'].add((it.group(1) or it.group(3)).strip())
                for b in re.split(r'^(?=- \*\*\s)', rest, flags=re.M):
                    it = ITEM.match(b)
                    if not it:
                        continue
                    sdk = re.findall(r'^\s+- \*\*SDK client:\*\*\s*(\S+)', b, re.M)
                    acts = re.findall(r'\*\*IAM action:\*\*\s+\[([^\]]+)\]', b)
                    svc['opitems'].append(((it.group(1) or it.group(3)).strip(), sdk, acts))
            elif head.startswith('Actions defined') or head.startswith('Permission-only actions'):
                # 表形式（主に Permission-only actions）: | Actions | Description | Resource types | Condition keys | Access level |
                last = None
                for line in rest.splitlines():
                    if not line.startswith('|') or line.startswith('| Actions') or line.startswith('| ---'):
                        continue
                    c = cells(line)
                    if len(c) < 5:
                        continue
                    nm = unlink(c[0])
                    if not nm and last:  # 複数行にまたがる行（先頭セルが空）は直前の action に追記
                        put(svc, last, {'doc_url': '', 'description': '', 'access': '',
                                        'resource_list': names(c[2]), 'condkey_list': names(c[3])})
                        continue
                    lm = re.match(r'\[([^\]]+)\]\(([^)]*)\)', c[0])
                    rl, cl = names(c[2]), names(c[3])
                    put(svc, nm, {'doc_url': lm.group(2) if lm else '', 'description': c[1], 'resource_list': rl,
                                  'condkey_list': cl, 'resources': ' '.join(rl), 'condkeys': ' '.join(cl), 'access': c[4]})
                    last = nm
                    if head.startswith('Permission-only'):
                        svc['perm_only'].add(nm)
                blocks = re.split(r'^(?=- \*\*\s)', rest, flags=re.M)
                for b in blocks:
                    it = ITEM.match(b)
                    if not it:
                        continue
                    name = (it.group(1) or it.group(3)).strip()
                    d = collections.defaultdict(list)
                    # 1 行に「Resource types ... / **Condition keys:** ...」が並ぶ行（リソース型ごとの行）もあるので ' / **' で分ける
                    for line in re.findall(r'^[ \t]+- (.*)$', b, re.M):
                        for part in re.split(r' / (?=\*\*)', line):
                            km = re.match(r'\*\*(.+?):\*\*[ \t]*(.*)$', part.strip())
                            if km:
                                v = km.group(2).strip()
                                if v:
                                    d[km.group(1).strip()].append(v)
                    rl = [x for v in d.get('Resource types (\\*required)', []) for x in names(v)]
                    cl = [x for v in d.get('Condition keys', []) for x in names(v)]
                    ent = {'doc_url': it.group(2) or '', 'description': ' '.join(d.get('Description', [])),
                           'resource_list': list(dict.fromkeys(rl)), 'condkey_list': list(dict.fromkeys(cl)),
                           'resources': ' '.join(dict.fromkeys(rl)), 'condkeys': ' '.join(dict.fromkeys(cl)),
                           'access': ' '.join(d.get('Access level', []))}
                    # gen105（PR #3317 の P1、devicefarm:ScheduleRun）: 項目の箇条書き 1 本 = SAR の表の 1 行。Description が
                    # "**SCENARIO: **" で始まる行は、その行だけのリソース型・condition key を持つシナリオの行（原文の行の区切りを
                    # 保つ）。上の集計（description / resource_list / condkey_list）は従来どおりで、SCENARIO を持つ action にだけ
                    # base_*（SCENARIO 以外の行の集計）と scenarios（(説明, リソース型, condition key) の行ごとのリスト）を足す
                    sc, bd, brl, bcl = [], [], [], []
                    for line in re.findall(r'^[ \t]+- (.*)$', b, re.M):
                        e = collections.defaultdict(list)
                        for part in re.split(r' / (?=\*\*)', line):
                            km = re.match(r'\*\*(.+?):\*\*[ \t]*(.*)$', part.strip())
                            if km and km.group(2).strip():
                                e[km.group(1).strip()].append(km.group(2).strip())
                        dd = ' '.join(e.get('Description', []))
                        r_ = [x for v in e.get('Resource types (\\*required)', []) for x in names(v)]
                        c_ = [x for v in e.get('Condition keys', []) for x in names(v)]
                        if dd.startswith('**SCENARIO: **'):
                            sc.append((dd, list(dict.fromkeys(r_)), list(dict.fromkeys(c_))))
                        else:
                            bd.append(dd); brl += r_; bcl += c_
                    if sc:
                        ent.update({'scenarios': sc, 'base_description': ' '.join(x for x in bd if x),
                                    'base_resource_list': list(dict.fromkeys(brl)), 'base_condkey_list': list(dict.fromkeys(bcl))})
                    put(svc, name, ent)
                    if head.startswith('Permission-only'):
                        svc['perm_only'].add(name)
            elif head.startswith('Resource types defined'):
                for line in rest.splitlines():
                    if line.startswith('|') and not line.startswith('| Resource types') and not line.startswith('| ---'):
                        c = cells(line)
                        nm_ = unlink(c[0])
                        if nm_ not in svc['resources']:  # 複数の節で同名なら先の節を残す（ARN が異なれば併記）
                            svc['resources'][nm_] = {'arn': c[1] if len(c) > 1 else '',
                                                    'condkeys': unlink(c[2]) if len(c) > 2 else '',
                                                    'condkey_list': names(c[2]) if len(c) > 2 else []}
                        elif len(c) > 1 and c[1] != svc['resources'][nm_]['arn']:
                            svc['resources'][nm_]['arn'] += '<br>' + c[1]
            elif head.startswith('Condition keys for'):
                for line in rest.splitlines():
                    if line.startswith('|') and not line.startswith('| Condition keys') and not line.startswith('| ---'):
                        c = cells(line)
                        svc['condkeys'].setdefault(unlink(c[0]), {'description': c[1] if len(c) > 1 else '',
                                                                 'type': c[2] if len(c) > 2 else ''})
    return out


def parse_sections(text):
    """prefix -> [(節の題名, アンカー list_<x>, その節だけを parse した dict)]（節の出現順）。
    parse() の併合結果は変えない（gen_ops.py / md_ops.refine / gen_index.py が使う）。gen_iam.py が、複数の節に分かれる
    prefix（ELB と ELB V2 等、別サービスが同じ prefix を持つ）の表を節ごとに分けて出すために使う。"""
    out = collections.defaultdict(list)
    starts = list(SEC.finditer(text))
    for i, m in enumerate(starts):
        one = parse(text[m.start(): starts[i + 1].start() if i + 1 < len(starts) else len(text)])
        for p, s in one.items():
            out[p].append((s['titles'][0], s['anchors'][0], s))
    return out


def main():
    mode, path = sys.argv[1], sys.argv[2]
    md = parse(open(path, encoding='utf-8').read())
    if mode == 'dump':
        s = md[sys.argv[3]]
        print(json.dumps({k: (sorted(v) if isinstance(v, set) else v) for k, v in s.items()}, indent=1)[:20000])
        return
    sar_dir = sys.argv[3]
    tot = collections.Counter()
    diffs = []
    for f in sorted(glob.glob(os.path.join(sar_dir, '*.json'))):
        j = json.load(open(f, encoding='utf-8'))
        p = j['Name']
        if p not in md:
            tot['json_only_prefix'] += 1
            continue
        m = md[p]
        ja = {a['Name'] for a in j.get('Actions', [])}
        jr = {r['Name'] for r in j.get('Resources', [])}
        jc = {c['Name'] for c in j.get('ConditionKeys', [])}
        # md の operations 表は AuthorizedActions のある operation だけを載せる（acm CreateAcmeDomainValidation 等で確認）
        jo = {o['Name'] for o in j.get('Operations', []) if o.get('AuthorizedActions')}
        for k, js, ms in (('actions', ja, set(m['actions'])), ('resources', jr, set(m['resources'])),
                          ('condkeys', jc, set(m['condkeys'])), ('operations', jo, m['operations'])):
            tot[k + '_json'] += len(js)
            tot[k + '_md'] += len(ms)
            if js != ms:
                tot[k + '_diff_prefixes'] += 1
                diffs.append((p, k, sorted(js - ms)[:3], sorted(ms - js)[:3]))
        tot['actions_no_desc'] += sum(1 for a in m['actions'].values() if not a['description'])
    print('md prefixes', len(md), dict(tot))
    for d in diffs[:25]:
        print('DIFF', d)


if __name__ == '__main__':
    main()
