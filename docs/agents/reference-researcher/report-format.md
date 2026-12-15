# reference-researcher の報告書式

`.claude/agents/research/reference-researcher.md` から移した。survey の報告（Step 1）と調査結果の報告（Step 4）を書く前に Read する。

## survey の報告

`mode=survey` は Step 1 で終了し、次の形式で報告する（scope 分割の判断材料）。

```text
## サイト構造調査レポート（survey）
- base_url: {base_url}
- カテゴリ候補:
  - {カテゴリ名}: {ページ数}ページ（例ページ: {代表 URL}）
```

## 調査結果レポート

Step 4 の漏れ確認のあと、次の形式で報告する。

```text
## 調査結果レポート

- scope: {担当スコープ}
- 公式ドキュメントのページ数: {N}
- 作成したファイル数: {M}
- 未カバー: {列挙 or "なし"}
- 作成したファイル一覧: {output_dir}/{ファイル名}.md ...
```
