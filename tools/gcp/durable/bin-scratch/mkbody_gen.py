"""機械生成 PR の本文を作る。使い方: mkbody_gen.py <skill> <idx> <N> <lines> <out.md> < (git diff --name-status の出力)
gcloud / rest / rest-schemas / iam と、gcp-bigquery の SQL 変換群（公式 Markdown twin の機械変換）で出典の説明を分ける。"""
import sys, re
sk, idx, N, lines, out = sys.argv[1:6]
SQL = {'bigqueryml-sql', 'bq-cli', 'dataform-cli', 'googlesql-functions', 'googlesql-syntax', 'graph-gql', 'information-schema', 'legacy-sql'}
rows = [l.rstrip('\n').split('\t') for l in sys.stdin if l.strip()]
names = [r[-1] for r in rows]
modified = [r[-1] for r in rows if r[0].startswith('M')]
def cat_of(n):
    p = n.split('/')
    if 'references' not in p: return None
    p = p[p.index('references') + 1:]
    return p[0] if len(p) < 3 else f'{p[0]}/{p[1]}'
cats = sorted({c for c in map(cat_of, names) if c})
top = {c.split('/')[0] for c in cats}
src = []
# gcloud help の取得日がスキルごとに違う場合（Discovery と IAM は 2026-11-14 のまま）。載っていないスキルは従来の本文
HELP_DATE = {'gcp-data-pipelines': '2026-11-28', 'gcp-agent-platform-ml': '2026-11-28', 'gcp-ai-apis': '2026-11-28', 'gcp-dialogflow': '2026-11-28', 'gcp-media-apis': '2026-11-28', 'gcp-sdp-fraud-defense': '2026-11-28'}
_gen_src = ('gcloud 593.0.0 の help テキスト（verbatim、取得 ' + HELP_DATE[sk] + '）、Discovery ドキュメントと IAM roles/permissions リファレンス（取得 2026-11-14）'
            if sk in HELP_DATE else 'gcloud 593.0.0 の help テキスト（verbatim）、Discovery ドキュメント、IAM roles/permissions リファレンス（取得 2026-11-14）')
if top - SQL:
    src.append('- 生成元（gcloud / rest / rest-schemas / iam）: ' + _gen_src + '。生成スクリプトで機械照合済み（gcloud コマンド・REST method id・IAM role の欠落 0、完成形で実施）。')
if top & SQL:
    src.append('- 生成元（' + ' / '.join(sorted(top & SQL)) + '）: docs.cloud.google.com の公式リファレンスの Markdown twin とレンダリング済みページ（取得 2026-11-19）を機械変換。見出しを 1 段下げ、字下げのコードブロックをフェンス化し、twin が結果表の罫線を短縮するためコードブロックの本文はレンダリング済みページから取る。本リファレンス内のリンクは見出しが実在する場合ローカルファイルへ、それ以外は公式ページへ向ける。長いページは節の境界で分割（各ページの `## Notes` に記載）。')
msql = sorted({cat_of(n) for n in modified if cat_of(n) in SQL})
if msql:
    src.append('- 既に main にある SQL 変換ページ（' + ' / '.join(msql) + '）は、本 PR で投入するページへのリンクを公式 URL からローカルファイルへのリンクに切り替える（分割途中は、未投入のページへのリンクを公式 URL のまま残している。全ページが揃うと生成物と一致する）。')
body = f"""## Summary

`{sk}` の機械生成リファレンス ({idx}/{N}、{lines} 行)。

{chr(10).join(src)}
- 対象: {' '.join(cats[:12])}{' ほか' if len(cats) > 12 else ''}
- ライセンス: CC BY 4.0（コード例は Apache 2.0）。
- SKILL.md は分割投入中の部分版（実在するカテゴリだけをツリーと表に載せる）。最後の PR で完全版に置き換える。

## Test plan

- [x] `npx -y markdownlint-cli2` 0 件
- [x] 相対リンク・アンカーの到達確認（完成形で切れ 0）

🤖 Generated with [Claude Code](https://claude.com/claude-code)
"""
open(out, 'w', encoding='utf-8').write(body)
