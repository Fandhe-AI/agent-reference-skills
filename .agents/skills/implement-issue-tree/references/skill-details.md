# SKILL.md から移した詳細（implement-issue-tree）

このファイルは `../SKILL.md` を骨格だけにするために、元の本文を**逐語で**移した置き場である。各節の見出しは SKILL.md の要点からの参照名になっている。

- 本文は移動前の SKILL.md の行をそのまま写している。唯一の機械的な書き換えは、markdown リンクの相対先（`](references/x.md)` → `](x.md)`、`](runner/…)` → `](../runner/…)`）。
- 文中の「前掲」「後述」「下記」「本節」「上記」は、移動前の SKILL.md 内の位置関係を指す。対応する節は SKILL.md の同名の見出しか、このファイルの対応する節で探す。
- 契約の要点（承認境界・fail-closed・信頼境界・G0 の必須条件・autoMerge の opt-in 条件）は SKILL.md 側にも要約として残している。SKILL.md は書き下ろした要約で、原文はこのファイルの側にある。**食い違いを見つけたら要約側の誤りとして、原文（このファイル・`automerge-design.md`・`script-trust-model.md`）を正として SKILL.md を直す。**
- このファイルは索引で、本文は主題別の `skill-details-<主題>.md`（各 30 KB 以内）へ分けた。上の「このファイル」は、分割後のこの索引と主題別ファイル群をまとめて指す。**全文を読まない**。下の表で必要な節の置き場を引き、そのファイルを `grep -n '^## ' <絶対パス>` で見出しの行を探して、必要な節だけを開始行と行数を指定して読む（次の `## ` 見出しの手前まで）。

SKILL.md が引く節見出し（`skill-details.md「…」` と書いた名前）は次の表で移動先を引く。見出しの名前は移動前と同じで、各ファイルの `## ` 見出しにそのまま残っている。

## 索引（節見出し → ファイル）

| 主題 | ファイル | 節見出し |
|---|---|---|
| 導入・前提・skillDir・Step 2 回復 | `skill-details-prereq-recovery.md` | 「導入: push 前 review と base 取り込み」、「前提条件の詳細」、「args.skillDir の詳細」、「Step 2 回復（全文）」 |
| 引数テンプレート・externalChecks・opt-in | `skill-details-args.md` | 「引数テンプレート（プレースホルダ全文）」、「externalChecks の 5 状態と検証（全文）」、「opt-in テストの宣言（全文）」 |
| 引数表 | `skill-details-args-table.md` | 「引数表（全文）」 |
| Step 1 ツリー取得 | `skill-details-tree-fetch.md` | 「Step 1 ツリー取得と依存グラフ（全文）」 |
| Step 1 依存グラフの構築ルール | `skill-details-dep-graph.md` | 「Step 1 ツリー取得と依存グラフ（全文・続き）」（実行キューと依存グラフの構築ルール） |
| Step 4・5・5.5 | `skill-details-implement-review.md` | 「Step 4 実装の手順（全文）」、「Step 5 Review（全文）」、「Step 5.5 PR 作成（全文）」 |
| Step 6 ゲート・自動マージの契約・監視の分離 | `skill-details-merge-gates.md` | 「Step 6 追加ゲート」、「Step 6 クライアント側自動マージの契約と採らない方式」、「Step 6 監視・マージ実行・独立確認の分離」 |
| Step 6 マージ実行・コマンド例 | `skill-details-merge-exec.md` | 「Step 6 マージ実行条件と外部チェック待機」、「Step 6 コマンド例」 |
| Step 6 マージ不能・fix・baseRedGate・上限・再走査・対象外 | `skill-details-merge-fix.md` | 「Step 6 全チェックが pass に見えるのにマージが進まない場合」、「Step 6 fix と base 取り込み専用ループ」、「Step 6 base 側の失敗のゲート（baseRedGate）」、「Step 6 修正上限到達の分類と StructuredOutput 未返却の fail-safe」、「Step 6 強制スレッド再走査の救済ラウンド」、「Step 6 対象外コメントの扱い」 |
| Step 8・ビルド・失敗例・運用・モデル | `skill-details-report-ops.md` | 「Step 8 最終レポート（全文）」、「検証: 開発ファイルとビルド（全文）」、「よくある失敗（全文）」、「一斉同期・大量 PR 投入時の運用ガード（全文）」、「モデル / effort 割り当て（全文）」 |
| 注意事項・Step 7・原文 | `skill-details-notes.md` | 「注意事項（全文）」、「Step 7 コマンド例（原文）」、「frontmatter の description（移動前の原文）」、「SKILL.md で言い換えた短い段落の原文」 |
| 並列投入の概要・Codex・モデル表・よくある失敗の 1 行（SKILL.md から移動） | `skill-details-runtime-notes.md` | 「並列投入の概要（SKILL.md 冒頭から移動）」、「Codex で実行する」、「モデル / effort 割り当て（SKILL.md の表）」、「よくある失敗（SKILL.md から移した行）」 |
