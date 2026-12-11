import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(old, new, cnt=1):
    global s
    assert s.count(old) == cnt, (old[:90], s.count(old))
    s = s.replace(old, new)

# ---- 候補 1: --clear-labels を含む必須グループを SYNOPSIS から外す
rep("""    syn = re.search(r'^SYNOPSIS\\n(.*?)(?=^[A-Z][A-Z /-]+\\n|\\Z)', body, re.S | re.M)
    info = synopsis_complete(full, syn.group(1) if syn else '', body)
    if not info:
        return None
    args = info['args']
    if info.get('update'):""", """    syn = re.search(r'^SYNOPSIS\\n(.*?)(?=^[A-Z][A-Z /-]+\\n|\\Z)', body, re.S | re.M)
    # `--clear-labels` が必須の選択グループ（`(--a | --update-labels=[...] --clear-labels | --remove-labels=[...])`）の一員なら、例の
    # `--clear-labels` がそのグループを満たすので、グループごと外してから補完する（gcp-data-pipelines の composer environments update は
    # グループの最初の選択肢 `--airflow-database-retention-days` を足して gcloud に拒否され、dataproc jobs update は補完できなかった）
    info = synopsis_complete(full, _drop_required_group(syn.group(1) if syn else '', '--clear-labels'), body)
    if not info:
        return None
    args = info['args']
    if info.get('update'):""")
rep("""def _clear_labels_left(body, full):""", """def _drop_required_group(syn, flag):
    \"\"\"SYNOPSIS から、flag を含む最も内側の必須の括弧 `( ... )` を外す。flag が任意部分（`[ ... ]`）の中にあるとき・括弧の外にあるときは
    そのまま返す。角括弧のうち値の書式（`=[KEY=VALUE,...]`）は任意部分ではない（_strip_optional と同じ判定）。\"\"\"
    t = ' '.join((syn or '').split())
    m = re.search(r'(?<![\\w-])' + re.escape(flag) + r'(?![\\w-])', t)
    if not m:
        return syn
    stack = []
    for k in range(m.start()):
        ch = t[k]
        if ch == '(':
            stack.append(('(', k))
        elif ch == '[':
            stack.append(('[' if (k == 0 or t[k - 1] in ' (|') else 'v', k))
        elif ch in ')]' and stack:
            stack.pop()
    if any(x[0] == '[' for x in stack):
        return syn
    opens = [k for x, k in stack if x == '(']
    if not opens:
        return syn
    i, depth = opens[-1], 0
    for j in range(i, len(t)):
        depth += {'(': 1, ')': -1}.get(t[j], 0)
        if depth == 0:
            return ' '.join((t[:i] + ' ' + t[j + 1:]).split())
    return syn


def _clear_labels_left(body, full):""")

# ---- 候補 2-c: 値の検証がある引数のプレースホルダーの形
rep("""def minimal_example(full, syn, helptext):""", """def _shape_value(helptext, flag, ph):
    \"\"\"help のフラグ説明が値の形を決めている引数（gcloud が引数解析で値を検証するもの）に、そのまま解析を通るプレースホルダーを返す。
    決まっていなければ None（呼び出し側は metavar のまま使う）。gcp-data-pipelines のパース検査で、`--gcs-location=GCS_LOCATION`（"Must be a URL
    beginning with 'gs://'"）、`--batch=BATCH_ID`（"must contain only lowercase"）、int のフラグの metavar（"invalid int value"）が拒否された。\"\"\"
    d = _flag_desc(helptext, flag)
    if not d:
        return None
    if re.search(r"(?:beginning|begin|start|starting) with '?gs://", d, re.I):
        return 'gs://BUCKET_NAME/PATH'
    if re.search(r'\\bonly lowercase\\b|\\bcontain only lowercase\\b', d, re.I) and re.fullmatch(r'[A-Z][A-Z0-9_]*', ph or ''):
        return ph.lower().replace('_', '-')
    if re.match(r'(?:The )?(?:new )?number of\\b', d, re.I) or re.search(r'\\b(?:an |a positive |a non-negative )?integer\\b', d, re.I):
        # help が挙げる値（Default / 下限 / 本文の最初の整数）を使う。無ければ 1
        m = (re.search(r'\\b[Dd]efault(?:s to| is|:)?\\s*(\\d+)\\b', d) or re.search(r'(?:>=|at least|minimum(?: of| is)?)\\s*(\\d+)\\b', d)
             or re.search(r'(?<![\\w.-])(\\d+)(?![\\w.])', d))
        return m.group(1) if m else '1'
    return None


def minimal_example(full, syn, helptext):""")
# minimal_example: 入れ子の必須選択を残す（候補 2-a）とプレースホルダーの形（2-c）
rep("""        alts = [a.strip() for a in m.group(1).split('|')]
        choice.append(alts[0])
        req = req[:m.start()] + alts[0] + req[m.end():]
    while True:
        # `(--a=A --b=B)`（区切りの ` : ` が無い括弧）は「少なくとも一方」のグループ。最初のフラグだけを使う
        m = re.search(r'\\((--[a-z][a-z0-9-]*(?:=\\S+)?)((?: --[a-z][a-z0-9-]*(?:=\\S+)?)+)\\)', req)
        if not m:
            break
        first.append(m.group(1))
        req = req[:m.start()] + m.group(1) + req[m.end():]
    if '|' in req or '[' in req.replace('=[', '='):
        return None
    toks = req.replace('(', ' ').replace(')', ' ').replace(' : ', ' ').split()""", """        alts = [a.strip() for a in m.group(1).split('|')]
        choice.append(alts[0])
        # 選んだ選択肢は印（\\x01）で囲み、下の「少なくとも一方」の規則で落とさない（`(--destination-name=X (--a=A | --b=B))` は
        # 外側のフラグと選択肢の両方が要る。gcp-data-pipelines の beta datastream streams create で選択肢が例から落ちていた）
        req = req[:m.start()] + '\\x01' + alts[0].replace(' ', '\\x02') + '\\x01' + req[m.end():]
    while True:
        # `(--a=A --b=B)`（区切りの ` : ` が無い括弧）は「少なくとも一方」のグループ。最初のフラグだけを使う
        m = re.search(r'\\((--[a-z][a-z0-9-]*(?:=\\S+)?)((?: --[a-z][a-z0-9-]*(?:=\\S+)?)+)\\)', req)
        if not m:
            break
        first.append(m.group(1))
        req = req[:m.start()] + m.group(1) + req[m.end():]
    req = req.replace('\\x01', ' ').replace('\\x02', ' ')
    if '|' in req or '[' in req.replace('=[', '='):
        return None
    toks = req.replace('(', ' ').replace(')', ' ').replace(' : ', ' ').split()""")
rep("""            c = _choice_first(helptext, fl, ph)
            if c:
                out.append(f'{fl}={c}')
            else:
                out.append(f'{fl}={ph}' + (f'={mf.group(3)}' if mf.group(3) else ''))""", """            c = _choice_first(helptext, fl, ph)
            sv = None if c or mf.group(3) else _shape_value(helptext, fl, ph)
            if c:
                out.append(f'{fl}={c}')
            elif sv:
                out.append(f'{fl}={sv}')
            else:
                out.append(f'{fl}={ph}' + (f'={mf.group(3)}' if mf.group(3) else ''))""")
# synopsis_complete: 足す引数のプレースホルダーの形（2-c）
rep("""    args = ' '.join(req.replace('(', ' ').replace(')', ' ').replace(' : ', ' ').split())
    apikey = False""", """    args = ' '.join(req.replace('(', ' ').replace(')', ' ').replace(' : ', ' ').split())
    # 値の検証がある引数は、解析を通る形にする（_shape_value。help の説明が無いときは metavar のまま）
    args = re.sub(r'(?<!\\S)(--[a-z][a-z0-9-]*)=([A-Z][A-Z0-9_]*)(?=\\s|$)',
                  lambda mm: f'{mm.group(1)}={_shape_value(helptext, mm.group(1), mm.group(2)) or mm.group(2)}'
                  if not _is_choice_flag(helptext, mm.group(1), mm.group(2)) else mm.group(0), args)
    apikey = False""")
# ---- 候補 2-b: `<collection> submit <kind>` は作る側
rep("""    noun = _coll_singular(full.split()[-2].replace('-', '_')) if len(full.split()) > 2 else ''""", """    noun = _coll_singular(full.split()[-2].replace('-', '_')) if len(full.split()) > 2 else ''
    # `dataproc batches submit pyspark` のように submit の後に種類が来るコマンドは、submit の前の語が作るリソース（`--batch` は新しい batch の ID）
    _fw = full.split()
    if len(_fw) > 3 and _fw[-2] == 'submit' and not _CREATES.match(verb or ''):
        verb = 'submit'
        noun = re.sub(r'(?<=CH|SH)E$', '', _coll_singular(_fw[-3].replace('-', '_')))""")
# 小文字だけを受け付ける ID のフラグ（2-c）
rep("""        if ph and creates and noun and ph.startswith(noun):
            ph = None
        if ph:
            out.append(('flag', mf.group(1), mf.group(2), ph))""", """        if ph and creates and noun and ph.startswith(noun):
            ph = None
        if ph and _shape_value(helptext, mf.group(1), ph) == ph.lower().replace('_', '-'):
            ph = ph.lower().replace('_', '-')  # help が小文字だけを受け付けると書く ID（大文字のプレースホルダーは gcloud が拒否する）
        if ph:
            out.append(('flag', mf.group(1), mf.group(2), ph))""")
# ---- 候補 2-d: set-iam-policy の代わりの読み取り例の位置引数を SYNOPSIS から決める
rep("""    c = _readonly_get(cmd)
    gfull = full.replace(' set-iam-policy', ' get-iam-policy')""", """    c = _readonly_get(cmd)
    gfull = full.replace(' set-iam-policy', ' get-iam-policy')
    c2 = _syn_positionals(c, gfull, (syn or '').replace(full, gfull))
    if c2 != c:
        c = c2
        kinds.add('readonly-syn')""")
rep("""def _readonly_get(cmd):""", """def _syn_positionals(cmd, full, syn):
    \"\"\"get-iam-policy の例の位置引数を、SYNOPSIS が取る数（POLICY_FILE を除く）にそろえる。help の set-iam-policy の例に余分な語がある
    （`set-iam-policy autoscaling-policies set-iam-policy example-autoscaling-policy policy.json`）と、置き換えた例にもその語が残っていた。
    位置引数はポリシーファイルの直前にあるので、後ろから数える。フラグの値が空白区切りで判別できないときは変えない。\"\"\"
    if not cmd.startswith(full + ' '):
        return cmd
    t = ' '.join((syn or '').split())
    t = t[len(full):] if t.startswith(full) else ''
    need = [x for x in re.findall(r'(?:(?<=\\s)|(?<=\\())([A-Z][A-Z0-9_]*)(?=[\\s)]|$)', _strip_optional(t))
            if x not in ('POLICY_FILE', 'GCLOUD_WIDE_FLAG') and not x.startswith('POLICY')]
    toks = cmd[len(full) + 1:].split(' ')
    pos = [k for k, x in enumerate(toks) if x and not x.startswith('-')]
    if any(x.startswith('--') and '=' not in x for x in toks) or not need or len(pos) <= len(need):
        return cmd
    drop = set(pos[:len(pos) - len(need)])
    return full + ' ' + ' '.join(x for k, x in enumerate(toks) if k not in drop)


def _readonly_get(cmd):""")
rep("""                 + (' The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.' if 'readonly' in kinds else '')
                 + '\\n')""", """                 + (' The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.' if 'readonly' in kinds else '')
                 + (' It passes only the positional arguments that the SYNOPSIS takes (the last ones before the policy file); the help example repeats '
                    'other words before them, which are not part of the command.' if 'readonly-syn' in kinds else '')
                 + '\\n')""")
# ---- _prevhelp: 環境変数 GCP_PREVHELP（: 区切り）のキャッシュも見る
rep("""    here = _os.path.dirname(_os.path.abspath(__file__))
    for f in _g.glob(_os.path.join(here, 'durable', 'prevhelp-*', f'{w[1]}_{"_".join(w[2:])}.txt')):""", """    here = _os.path.dirname(_os.path.abspath(__file__))
    # スキルごとのキャッシュ（`durable/<skill>/prevhelp/` など）は環境変数 GCP_PREVHELP で渡す（未設定なら従来の durable/prevhelp-* のみ）
    _env = [x for x in _os.environ.get('GCP_PREVHELP', '').split(':') if x]
    for f in [_os.path.join(x, f'{w[1]}_{"_".join(w[2:])}.txt') for x in _env if _os.path.exists(_os.path.join(x, f'{w[1]}_{"_".join(w[2:])}.txt'))] + \\
            _g.glob(_os.path.join(here, 'durable', 'prevhelp-*', f'{w[1]}_{"_".join(w[2:])}.txt')):""")
# ---- 候補 3: deprecated なコマンドに最小例を作らない
rep("""    ins, added, mut = [], [], []
    for base, tr in bycmd.items():
        if any('\\nEXAMPLES\\n' in '\\n' + mm.group(2) for mm in tr.values()):
            continue""", """    ins, added, mut = [], [], []
    deps = _deprecated_cmds(s)
    for base, tr in bycmd.items():
        if any('\\nEXAMPLES\\n' in '\\n' + mm.group(2) for mm in tr.values()):
            continue
        # 非推奨のコマンド（gen_machine.py の Notes 行に挙がる alpha / beta、DESCRIPTION が (DEPRECATED) の GA）には例を作らない
        if any(mm.group(1) in deps for mm in tr.values()) and all(mm.group(1) in deps for mm in tr.values()):
            continue""")
rep("""def minex(path, check=False):""", """def _deprecated_cmds(s):
    \"\"\"ページの非推奨のコマンド: gen_machine.py の「Deprecated alpha / beta commands」の行に挙がるものと、GA の help の DESCRIPTION が
    (DEPRECATED) で始まるもの。\"\"\"
    out = set()
    for ln in re.findall(r'^- Deprecated alpha / beta commands \\([^\\n]*$', s, re.M):
        out |= set(re.findall(r'`(gcloud [a-z0-9 -]+)`: "', ln))
    for m in GA_BLOCK.finditer(s):
        if re.search(r'^DESCRIPTION\\n +(?:\\([A-Z]+\\) )*\\(DEPRECATED\\) ', m.group(2), re.M):
            out.add(m.group(1).strip())
    return out


def minex(path, check=False):""")
open(p, 'w', encoding='utf-8').write(s)
print('ok')
