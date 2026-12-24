"""add_runnable.py の自己テスト: 組織・フォルダーを作用先にする例に `--project=PROJECT_ID` を足さず、ほかの例には今までどおり足すか。
小さな gcloud ページを一時ディレクトリに作って add_runnable.py に通し、出力の例を確かめる。gcloud の実行も、復元した data も要らない。
使い方: python3 -I selftest_add_runnable.py [--gen <生成器のディレクトリの写し（add_runnable.py・block_modes.json・data/lifecycle.json が要る）>]
--gen に直す前の生成器を渡すと、失敗することを確かめられる。
"""
import os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
GEN = os.path.abspath(sys.argv[sys.argv.index('--gen') + 1]) if '--gen' in sys.argv else HERE
FULL = 'organizations/123/locations/global/widgets/w1'

# (説明, コマンド, 例の引数, --project=PROJECT_ID を足すか)。`gcloud selftest` のコマンド名と引数は架空（block_modes.json の表に無い名前）。最後の 1 件だけは実在のグループの規則を見る
CASES = [
    ('組織の完全名（位置引数）', 'gcloud selftest widgets delete', FULL, False),
    ('フォルダーの完全名（位置引数）', 'gcloud selftest widgets update', 'folders/456/locations/global/widgets/w1 --enable', False),
    ('引用符で囲んだ完全名', 'gcloud selftest gadgets update', '"folders/456/gadgets/g1" --enable', False),
    ('--parent に組織', 'gcloud selftest widgets create', 'w1 --parent=organizations/123', False),
    ('--folder', 'gcloud selftest gadgets create', 'g1 --folder=456', False),
    ('--organization', 'gcloud selftest gadgets delete', 'g1 --organization=123', False),
    ('--parent に組織（空白区切り）', 'gcloud selftest gears create', 'w1 --parent organizations/123', False),
    ('変更の前の確認の describe', 'gcloud selftest widgets describe', FULL, False),
    ('変数を含む describe', 'gcloud selftest gadgets describe', 'organizations/$ORG/gadgets/g1', False),
    ('完全名でない describe', 'gcloud selftest links describe', 'l1', True),
    ('-- の後ろの完全名', 'gcloud selftest shells delete', 's1 -- run organizations/123', True),
    ('ほかのフラグの値が組織の完全名', 'gcloud selftest links create', 'l1 --endpoint=organizations/123/locations/global/widgets/w1', True),
    ('ほかのフラグの、空白で区切った値が組織の完全名', 'gcloud selftest links update', 'l1 --endpoint organizations/123/locations/global/widgets/w1', True),
    ('対象の指定が無い', 'gcloud selftest links delete', 'l1', True),
    ('--project を quota のために足す resource-manager', 'gcloud resource-manager capabilities update', '"folders/456/capabilities/app-management" --enable', True)]

# 対象の完全名だけで、更新する値の無い例（_update_nofield_fix が外す）
NOFIELD = ('更新する値が無い', 'gcloud selftest gears update', 'organizations/123/gears/g1', False)


def page(cases):
    out = ['# gcloud selftest', '']
    for _, cmd, args, _ in cases:
        out += [f'### {cmd}', '', '```text', 'NAME', f'    {cmd} - test command', '', 'SYNOPSIS', f'    {cmd} NAME [GCLOUD_WIDE_FLAG ...]', '',
                'EXAMPLES', '    To run the command:', '', f'        $ {cmd} {args}', '', 'GCLOUD WIDE FLAGS', '    These flags are available to all commands.', '```', '']
    return '\n'.join(out + ['## Notes', '', '- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: ga.',
                            '- Examples are verbatim from `gcloud help`.', ''])


def main():
    with tempfile.TemporaryDirectory(prefix='add-runnable-') as tmp:
        f = os.path.join(tmp, 'selftest.md')
        open(f, 'w', encoding='utf-8').write(page(CASES + [NOFIELD]))
        r = subprocess.run([sys.executable, '-I', os.path.join(GEN, 'add_runnable.py'), f], capture_output=True, text=True,
                           env={k: v for k, v in os.environ.items() if not k.startswith('GCP_') and k != 'HELP'})
        if r.returncode: sys.exit('add_runnable.py が失敗: ' + r.stderr[-1500:])
        body, _, notes = open(f, encoding='utf-8').read().partition('\n## Notes\n')
    checks = []
    for name, cmd, args, want in CASES:
        sec = body.split(f'### {cmd}\n', 1)[1].split('\n### ', 1)[0]
        ex = re.search(r'\$ (gcloud (?:.*\\\n)*.*)', sec).group(1)
        n = ex.count('--project=PROJECT_ID') if want else sec.count('--project')  # 足さない例は、下に付く bash の実行できる形も見る
        checks.append((f'{name}: --project を{"足す" if want else "足さない"}', n == int(want)))
        if not want:  # 例の無い --project を Adapted 行が説明しない
            checks.append((f'{name}: 注記も --project に触れない', 'target project' not in sec and '--project' not in sec.split('```', 1)[0]))
    checks += [('変更系の例の Notes に、完全名の例には付けないと書く', 'examples that give an organization or a folder by its full name do not take it' in notes),
               ('確認の describe の Notes に、完全名の例は除くと書く', '(except those that give an organization or a folder by its full name; and placeholders for resource IDs)' in notes),
               ('更新する値の無い update の例は、完全名だけでも外す', f'$ {NOFIELD[1]}' not in body)]
    bad = [n for n, ok in checks if not ok]
    for n, ok in checks: print('ok  ' if ok else 'FAIL', n)
    print(f'{len(checks) - len(bad)}/{len(checks)} 件成功')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
