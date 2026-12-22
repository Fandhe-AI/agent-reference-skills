---
description: worktree の作成・削除・棚卸しの運用規約（置き場は _/worktrees/、操作は manage-worktrees）
paths:
  - "_/worktrees/**"
  - ".claude/worktrees/**"
  - ".worktreeinclude"
---

# worktree 運用規約

worktree の作成・削除・棚卸しは `manage-worktrees` スキルで行う。未導入なら、承認済みの固定版の導入手順（`init-claude`・`update-claude` が使う skills CLI の固定版）で導入する。未固定の `npx skills add` は実行しない。

## 作成

- `manage-worktrees` の create で `<main worktree>/_/worktrees/<slug>` に作る。`git worktree add` で他の場所へ作らない。
- ツールが自分で作る worktree（`implement-issue-tree` の隔離 worktree、エージェントの隔離機能が作る `.claude/worktrees/`）は、そのツールに任せる。
- create が `_/` を無視していないと報告（exit 3）したら、提案を示して承認を得てから追記する。承認なしに書かない。

## 削除

この節は、エージェントや利用者が手で消すときの手順。`implement-issue-tree` など worktree を自分で作ったツールが、自分のスクリプトで検証ゲートを通して行う回収（merged 後の削除・Recover）は、そのツールに任せる。

- 消す前に audit で棚卸しする。safe だけを、remove の dry-run → 明示の承認 → run の順で進める。
- wip・open-pr・review・不明（`?`）は保持し、事実を示して利用者に委ねる。
- `implement-issue-tree` の状態ファイル（`_/issue-trees/*.json`）に載る worktree は消さない。
- remove が保持（exit 4）したら、理由を報告して止める。

## 禁止

手で行う操作（エージェントが自分で実行するコマンドと、利用者への提案）では、次は提案も実行もしない。例外は、worktree を作ったツールのスクリプトが、自分の検証ゲートの中で実行する場合だけ。そのツールの代わりに同じコマンドを手で実行して、ゲートを迂回しない。

- `git worktree remove --force`・`rm -rf`・`git clean`・`git worktree unlock`
- 全体の `git worktree prune`・ブランチの強制削除（`git branch -D`）

詳細は `manage-worktrees` の `references/cleanup.md`・`references/audit.md`。
