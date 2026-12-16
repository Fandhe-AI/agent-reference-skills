# 中断・失敗からの再開

本書は implement-issue-tree スキルの一部。全体は ../SKILL.md 参照。

本書は索引。本文は主題別のファイルに分けた。**全文を読まない**。下の表で必要な節のファイルを引き、そのファイルだけを開く（見出しは `grep -n '^#'` で探す）。ファイル内の「上の」「下の」「前述」などの位置を示す語は、同じファイル内の位置を指す。別のファイルの節を指すときは、ファイル名と節名で書いてある。

| 読む場面・主題 | ファイル | 節名・項目 |
|---|---|---|
| 再開の流れ・status の遷移表・StructuredOutput 未返却の fail-safe | [recovery/resume-flow.md](recovery/resume-flow.md) | 「中断・失敗からの再開」、「StructuredOutput 未返却時の fail-safe（Issue #465）」、「state 書込みエージェント自身の StructuredOutput 未返却（Issue #493）」 |
| 状態ファイル読込の内容照合・PR 照合・付け直し（Issue #731） | [recovery/state-verify.md](recovery/state-verify.md) | 「状態ファイル読込の内容照合と PR 照合」 |
| worktree の自動削除: merged 確定時・残置の上限・不採用案（nonce 案） | [recovery/worktree-delete.md](recovery/worktree-delete.md) | 「worktree の自動削除」の前半 |
| worktree の自動削除: ラン終了時のスイープ・closed 後始末・prune・孤立 worktree・Recover | [recovery/worktree-sweep-recover.md](recovery/worktree-sweep-recover.md) | 「worktree の自動削除（続き: …）」（「closed 後始末（Issue #632）」、「実体の無い登録と全体の prune（Issue #641）」、「孤立 worktree の自動検出（orphan scan）」） |
| 残置 worktree の容量予約・既存 PR の再利用・止まった PR・壊れた状態ファイル・やり直し | [recovery/residual-and-stranded.md](recovery/residual-and-stranded.md) | 「残置 worktree による容量予約の膨張と掃除（Issue #496）」、「実装エージェントによる既存 PR・リモートブランチの再利用」、「止まった PR（`strandedPrs`）の分類ごとの対処」、「状態ファイルが壊れている場合」、「最初からやり直す場合」 |
| opt-in テスト記録不足の復旧・ツリー取得で止まったときの切り分け | [recovery/optin-and-tree-fetch.md](recovery/optin-and-tree-fetch.md) | 「opt-in テスト記録不足による blocked からの復旧」、「ツリー取得で止まったときの切り分け」、「状態ファイルについて」 |
