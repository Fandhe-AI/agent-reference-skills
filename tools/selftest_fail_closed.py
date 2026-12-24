"""秘密情報の検査とレビュー指摘の確認が、異常終了を「検出なし」「指摘なし」として通さないことの自己テスト。
tools/ のスクリプトを一時ディレクトリに写し、git / gh / sleep と周辺のスクリプトを偽物に替えて動かす（ネットワーク・本物の git・gh は使わない）。
使い方: python3 -I selftest_fail_closed.py [--tools <tools ディレクトリ>]（直す前の tools を渡すと、失敗することを確かめられる）
"""
import glob, os, shutil, subprocess, sys, tempfile

TOOLS = os.path.abspath(sys.argv[sys.argv.index('--tools') + 1]) if '--tools' in sys.argv else os.path.dirname(os.path.abspath(__file__))
GCP = os.path.join(TOOLS, 'gcp', 'durable')
HIT = 'pass' + 'word = ' + 'abcdefgh' + '1234'  # 代入形に当たる架空の値。検査に掛からないよう分けて書く
KEYFMT = 'gh' + 'p_' + 'a1B2' * 9  # 鍵形式に当たる架空の値
SYNTAX = 'def broken(:\n'
SUMMARY = 'print("secret-pattern hits 0 non-placeholder 0")\nprint("key-format hits 0")\n'
CRASH = 'raise RuntimeError("x")\n'
FAKE_GH = '''#!/bin/bash
case "$*" in
  "pr list"*) printf '%s' "$FAKE_PR";;
  "pr create"*) touch "$FAKE/created"; echo https://example.invalid/pull/12;;
  "pr merge"*) touch "$FAKE/merged";;
  *mergeStateStatus*) echo CLEAN;;
  *"--json state "*) [ -e "$FAKE/merged" ] && echo MERGED || echo OPEN;;
  *mutation*) case "${FAKE_MUTATION:-0}" in 0) exit 0;; 1) exit 1;; *) [[ "$*" != *"t=$FAKE_MUTATION"* ]]; exit;; esac;;
  "api graphql"*) [ "${FAKE_THREADS:-0}" = 0 ] || exit 1; printf '%b' "$FAKE_OPEN";;
  *) echo x;;
esac
'''
FAKE_GIT = '#!/bin/bash\n[ "$1" = diff ] && cat "$FAKE/diff"\nexit 0\n'
PY = [sys.executable, '-B', '-I']
results = []


def write(p, s, x=False):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8') as f: f.write(s)
    if x: os.chmod(p, 0o755)


def check(name, ok): results.append((name, bool(ok)))


def run(cmd, **kw): return subprocess.run(cmd, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=60, **kw)


def chain(t, script, env=(), diff='x', gate=None, reviewed='', pr=''):
    """連鎖のスクリプト 1 本を偽の環境で動かし、(PR を作ったか, マージしたか, 出力) を返す。gate: 秘密情報ゲートの中身（None = 本物、'' = ファイル無し）"""
    ss, repo, fake = (os.path.join(t, x) for x in ('ss', 'repo', 'fake')); g = os.path.join(repo, '_/tools/gcp')
    sub = lambda p: open(p, encoding='utf-8').read().replace('<SCRATCH>', ss).replace('<REPO_ROOT>', repo)
    write(os.path.join(g, 'out/plan-all-s.json'), '[1]'); write(os.path.join(g, 'make_pr.py'), ''); write(os.path.join(ss, 'bin/mkbody_hand.py'), '')
    for n in ('prwait.sh', 'refresh_pr.sh'): write(os.path.join(ss, 'bin', n), '#!/bin/bash\n', True)
    for n, s in (('gh', FAKE_GH), ('git', FAKE_GIT), ('sleep', '#!/bin/bash\n')): write(os.path.join(fake, 'bin', n), s, True)
    write(os.path.join(ss, 'bin/resolve_split.sh'), sub(os.path.join(GCP, 'bin-scratch' if 'bin-scratch' in script else 'bin', 'resolve_split.sh')), True)
    gp = 'durable/bin-2026-12-01/secret_gate.py'
    if gate != '': write(os.path.join(g, gp), open(os.path.join(TOOLS, 'gcp', gp), encoding='utf-8').read() if gate is None else gate)
    os.makedirs(os.path.join(g, 'durable/sap'))
    if reviewed is not None: write(os.path.join(g, 'durable/sap/secret-reviewed.txt'), reviewed)
    write(os.path.join(fake, 'diff'), f'+++ b/a.md\n@@ -0,0 +1 @@\n+{diff}\n')
    write(os.path.join(t, 'chain.sh'), sub(os.path.join(GCP, script)))
    r = run(['bash', os.path.join(t, 'chain.sh'), *(['s'] if 'sap' in script else []), '1', '1'],
            env={'PATH': os.path.join(fake, 'bin') + ':' + os.environ['PATH'], 'HOME': t, 'FAKE': fake, 'FAKE_PR': pr, 'FAKE_OPEN': '', 'SKILL': 's', 'NHAND': '1', **dict(env)})
    return os.path.exists(os.path.join(fake, 'created')), os.path.exists(os.path.join(fake, 'merged')), r.stdout + r.stderr


def gate_cases(tmp):
    sap = 'sap/bin/sap_chain.sh'
    for i, (name, kw, want) in enumerate([
            ('正常（検出なし）', {}, True), ('検出あり', {'diff': HIT}, False), ('検出あり（鍵形式）', {'diff': KEYFMT}, False),
            ('検出あり、確認済みの行', {'diff': HIT, 'reviewed': 'a.md:1\n'}, True), ('検出あり、確認済みの一覧が無い', {'diff': HIT, 'reviewed': None}, False),
            ('ゲートの構文エラー', {'gate': SYNTAX}, False), ('ゲートの未捕捉の例外', {'gate': CRASH}, False), ('ゲートのファイル無し', {'gate': ''}, False),
            ('ゲートが何も出さずに 0 で終わる', {'gate': 'pass\n'}, False), ('件数の行だけを出して 1 で終わる', {'gate': SUMMARY + 'raise SystemExit(1)\n'}, False),
            ('鍵形式の件数の行が無い', {'gate': SUMMARY.split('\n')[0] + '\n'}, False)]):
        made, _, out = chain(os.path.join(tmp, f'gate{i}'), sap, **kw)
        check(f'sap_chain.sh {name}: PR を{"作る" if want else "作らずに止まる"}', made == want and ('STOP' in out) != want)


def thread_cases(tmp):
    row = 'T1\\tskills/s/SKILL.md\\tP2 SKILL.md\\n'
    for i, script in enumerate(('sap/bin/sap_chain.sh', 'bin/mkchain.sh', 'bin-scratch/mkchain.sh')):
        for j, (name, env, want) in enumerate([('未解決なし', {}, True), ('スレッドの取得に失敗', {'FAKE_THREADS': '1'}, False), ('分割の P2 を解決', {'FAKE_OPEN': row}, True),
                                                ('スレッドの解決に失敗', {'FAKE_OPEN': row, 'FAKE_MUTATION': '1'}, False),
                                                ('2 件のうち先頭だけ解決に失敗', {'FAKE_OPEN': row + row.replace('T1', 'T2'), 'FAKE_MUTATION': 'T1'}, False)]):
            _, merged, out = chain(os.path.join(tmp, f'thr{i}-{j}'), script, env=env, pr='12')
            check(f'{script} {name}: {"マージする" if want else "マージせずに止まる"}', merged == want and ('STOP' in out) != want)


def count_cases(tmp):
    ok, hit, empty = (os.path.join(tmp, 'count', x) for x in ('ok', 'hit', 'empty'))
    part = os.path.join(tmp, 'count/part'); write(os.path.join(ok, 'a.md'), 'x\n'); write(os.path.join(part, 'a.md'), 'x\n'); os.makedirs(os.path.join(part, 'closed')); os.chmod(os.path.join(part, 'closed'), 0); write(os.path.join(hit, 'a.md'), HIT + '\n'); os.makedirs(empty)
    files = sorted(glob.glob(os.path.join(GCP, '*/prepr-tools/secret_count.sh')))
    check('secret_count.sh が見つかる', files)
    for f in files:
        n = os.path.relpath(f, GCP)
        for name, d, rc, text in (('正常', ok, 0, 'hits=0'), ('検出あり', hit, 0, 'hits=1'), ('ディレクトリ無し', ok + '-none', 2, ''), ('.md が無い', empty, 2, ''), *([('読めないディレクトリがある', part, 2, '')] if os.getuid() else [])):
            r = run(['bash', f, d]); check(f'{n} {name}', r.returncode == rc and text in r.stdout)


    for f in sorted(glob.glob(os.path.join(GCP, '*/prepr-tools/secret_shapes_tree.py'))):
        n = os.path.relpath(f, GCP)
        for name, d, rc in (('正常', ok, 0), ('検出あり', hit, 3), ('ディレクトリ無し', ok + '-none', 2), ('.md が無い', empty, 2), *([('読めないディレクトリがある', part, 2)] if os.getuid() else [])):
            check(f'{n} {name}', run([*PY, f, d]).returncode == rc)
    os.chmod(os.path.join(part, 'closed'), 0o755)  # 一時ディレクトリを片付けられるように戻す


def aws_cases(tmp):
    for i, (name, page, gate, want) in enumerate([('正常', 'x\n', None, 0), ('検出あり', HIT + '\n', None, 1), ('ゲートの構文エラー', 'x\n', SYNTAX, 2),
                                                  ('ゲートのファイル無し', 'x\n', '', 2), ('生成物が無い', None, None, 2),
                                                  ('件数の行だけを出して 1 で終わる', 'x\n', 'print("secret-pattern hits 0 {} exempt 0 review 0")\nraise SystemExit(1)\n', 2),
                                                  ('ゲートが何も出さずに 0 で終わる', 'x\n', 'pass\n', 2)]):
        t = os.path.join(tmp, f'aws{i}'); a = os.path.join(t, 'aws/tools'); os.makedirs(a); os.makedirs(os.path.join(t, 'w'))
        shutil.copy(os.path.join(TOOLS, 'aws/tools/run_checks.sh'), a)
        if gate is None: shutil.copy(os.path.join(TOOLS, 'aws/tools/secret_gate.py'), a)
        elif gate: write(os.path.join(a, 'secret_gate.py'), gate)
        if page: write(os.path.join(t, 'w/gen/aws-x/a.md'), page)
        run(['bash', os.path.join(a, 'run_checks.sh'), *(os.path.join(t, 'w', x) for x in ('gen', 'checks', 'stub', 'models', 'base', 'prev'))])
        got = open(os.path.join(t, 'w/checks/exits.txt')).read().split('\n')
        check(f'aws run_checks.sh {name}: 終了コード {want}', f'secret_gate stdin exit {want}' in got)
        if not page: check(f'aws run_checks.sh {name}: check_operations も失敗', 'check_operations (all skills) exit 1' in got)
    t = os.path.join(tmp, 'aws-ops'); a = os.path.join(t, 'aws/tools'); os.makedirs(a); shutil.copy(os.path.join(TOOLS, 'aws/tools/run_checks.sh'), a)
    write(os.path.join(a, 'check_operations.py'), 'import sys\nsys.exit("aws-x" in sys.argv)\n')
    for n in ('ok/aws-y', 'ng/aws-x', 'ng/aws-y'): write(os.path.join(t, n, 'a.md'), 'x\n')
    for g, want in (('ok', 0), ('ng', 1)):
        run(['bash', os.path.join(a, 'run_checks.sh'), *(os.path.join(t, x) for x in (g, 'checks-' + g, 'stub', 'models', 'base', 'prev'))])
        check(f'aws run_checks.sh check_operations が{"全部成功" if g == "ok" else "一部失敗"}: 終了コード {want}', f'check_operations (all skills) exit {want}' in open(os.path.join(t, f'checks-{g}/exits.txt')).read())


def azure_cases(tmp):
    t = os.path.join(tmp, 'az'); p = lambda n: os.path.join(t, n); z = os.path.join(TOOLS, 'azure/tools')
    write(p('gen/azure-x/a.md'), 'x\n'); write(p('u.txt'), 'skills/azure-x/a.md\n'); write(p('plan.tsv'), f'unit\tlist\nu\t{p("u.txt")}\n'); write(p('held.tsv'), 'sha256\n')
    def gate(page):
        return run(['bash', '-c', 'printf "%s\\n" "+++ b/azure-x/a.md" "@@ -0,0 +1 @@" "+$1" | "$2" -B -I "$3"', '_', page, sys.executable, os.path.join(z, 'secret_gate.py')]).stdout
    hit = gate(HIT)
    write(p('part/azure-x/a.md'), 'x\n'); os.makedirs(p('part/azure-x/closed')); os.chmod(p('part/azure-x/closed'), 0)
    for name, d, ok in (('正常', 'gen', True), ('対象のページが無い', 'none', False), *([('読めないディレクトリがある', 'part', False)] if os.getuid() else [])): check(f'azure secret_feed.py {name}', (run([*PY, os.path.join(z, 'secret_feed.py'), p(d)]).returncode == 0) == ok)
    os.chmod(p('part/azure-x/closed'), 0o755)
    for name, text, want in (('正常', gate('x'), 0), ('保留の外に検出あり', hit, 1), ('ゲートの出力が空（異常終了）', '', 1), ('REVIEW の行が欠けている', hit.split('\n')[0] + '\n', 1)):
        write(p('gate.txt'), text)
        r = run([*PY, os.path.join(z, 'mark_held_units.py'), *map(p, ('gen', 'plan.tsv', 'held.tsv', 'out.tsv', 'out-held.txt', 'gate.txt'))])
        check(f'azure mark_held_units.py {name}: 終了コード {want}', r.returncode == want and 'Traceback' not in r.stderr)


with tempfile.TemporaryDirectory(prefix='fail-closed-') as tmp:
    for f in (gate_cases, thread_cases, count_cases, aws_cases, azure_cases): f(tmp)
bad = [n for n, ok in results if not ok]
for n, ok in results: print('ok  ' if ok else 'FAIL', n)
print(f'{len(results) - len(bad)}/{len(results)} 件成功')
sys.exit(1 if bad else 0)
