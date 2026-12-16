# 自動マージのサーバー側委譲とクライアント側自動マージの設計 / branch protection

本書は implement-issue-tree スキルの一部。全体は ../SKILL.md 参照。

本書は索引。本文は主題別のファイルに分けた。**全文を読まない**。下の表で必要な節のファイルを引き、そのファイルだけを開く（見出しは `grep -n '^#'` で探す）。ファイル内の「上の」「下の」「前述」などの位置を示す語は、同じファイル内の位置を指す。別のファイルの節を指すときは、ファイル名と節名で書いてある。

| 読む場面・主題 | ファイル | 節名・項目 |
|---|---|---|
| サーバー側委譲・クライアント側 arm を採らない理由・クライアント側自動マージの 3 層（項 1・2） | [automerge-design/delegation-and-client-design.md](automerge-design/delegation-and-client-design.md) | 「自動マージのサーバー側委譲と merge-guard hook（deny 専用・best-effort）」、「クライアント側自動マージの設計（重要）」（項 1・2） |
| G0 ゲート（(i-c)・(v-b)・(d)/(f)/(g)・R1〜R7）・残存リスクの受容記録 | [automerge-design/g0-gate.md](automerge-design/g0-gate.md) | 「クライアント側自動マージの設計（重要）」の項 3「G0 ゲート = サーバー側強制の実測」、「未信頼テキストを読まないため、注入経路は存在せず」 |
| resolve の (b) 経路・許可リストの算出 | [automerge-design/resolve-proof.md](automerge-design/resolve-proof.md) | 「resolve 前提のホスト側決定的照合（Issue #430）」 |
| サーバー側 auto-merge workflow（G1〜G7・G4/G6）・merge-guard hook の判定と導入 | [automerge-design/server-side-auto-merge.md](automerge-design/server-side-auto-merge.md) | 「auto-merge のサーバー側委譲」、「merge-guard hook」 |
| branch protection の要件・strict を G0 の要件にしない理由・CONFLICTING の検出と base 取り込みへの回送 | [automerge-design/branch-protection-strict.md](automerge-design/branch-protection-strict.md) | 「branch protection（マージ判定の本体。…）」、「strict を G0 の要件にしない理由」 |
| 補償策の成立確認（base CI プローブ）の前提・必須 workflow 集合 | [automerge-design/base-ci-probe-rationale.md](automerge-design/base-ci-probe-rationale.md) | 「補償策の成立確認（base CI プローブ）」の前半 |
| base CI プローブの手順・スクリプト・実行例 | [automerge-design/base-ci-probe-script.md](automerge-design/base-ci-probe-script.md) | 「補償策の成立確認（base CI プローブ）」の「プローブ手順」 |
| base CI プローブの判定表・不成立時の扱い（3 択） | [automerge-design/base-ci-probe-verdict.md](automerge-design/base-ci-probe-verdict.md) | 「判定は以下の表に従う」、「不成立時の扱い（3 択・順に推奨）」、「実測記録の陳腐化に関する注意」 |
| 救済ラウンドの終端分類・base 側の失敗のゲート・止まった PR の分類 | [automerge-design/rescue-and-stranded.md](automerge-design/rescue-and-stranded.md) | 「救済ラウンドの終端分類」、「PR を取り残さないための停止と分類」（「base 側の失敗のゲート（`args.baseRedGate`）」ほか） |
| opt-in テスト実行記録ゲート・`optinFixState`・latch | [automerge-design/optin-record-gate.md](automerge-design/optin-record-gate.md) | 「opt-in テスト実行記録ゲート（Issue #495）」、「opt-in 記録 latch は fail-closed で停止する」、「`mergeExecutePrompt` … はこのゲートのために変更しない」 |
