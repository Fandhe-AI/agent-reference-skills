# 引数の詳細

本書は implement-issue-tree スキルの一部。全体は ../SKILL.md 参照。

SKILL.md「引数」表のうち説明が長い行の全文を置く。表には要約とここへのリンクだけを残している。本文は表から移したままで、`references/…` のパス・「後述」「前述」・「`repo` 行」「`maxResidualWorktrees` 行」などは SKILL.md（引数表）から見た表現である（「行」は本書の同名の節に当たる）。

本書は索引。本文は主題別のファイルに分けた。**全文を読まない**。下の表で必要な節のファイルを引き、そのファイルだけを開く（見出しは `grep -n '^#'` で探す）。ファイル内の「上の」「下の」「前述」などの位置を示す語は、同じファイル内の位置を指す。別のファイルの節を指すときは、ファイル名と節名で書いてある。

| 読む場面・主題 | ファイル | 節名・項目 |
|---|---|---|
| `maxResidualWorktrees`・`maxResidualWorktreeBytes` | [args-reference/worktree-limits.md](args-reference/worktree-limits.md) | `maxResidualWorktrees`、`maxResidualWorktreeBytes` |
| `maxBaseMerges`・`maxFixes`・`baseRedGate`・`observeRetryWaitSeconds`・`repo`・`agentCallLimit`・`rateLimitCoreMin` / `rateLimitGraphqlMin` / `rateLimitMaxWaitSeconds` | [args-reference/run-limits.md](args-reference/run-limits.md) | 各引数の節 |
| `orgWorkflows`・`aggregateChecks` | [args-reference/check-declarations.md](args-reference/check-declarations.md) | `orgWorkflows`、`aggregateChecks` |
| `coveredChecks`（R1〜R7・宣言する repo の義務）・`treeFetchEpoch` | [args-reference/covered-checks.md](args-reference/covered-checks.md) | `coveredChecks`、`treeFetchEpoch` |
