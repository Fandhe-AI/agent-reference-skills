---
source: https://docs.grok.com/build/agents-window/origin/cli/reference/stacks
---

# Origin CLI stack commands

A stack is a chain of pull requests where each one builds on the one below it. Origin records each pull request's parent; `origin stack` keeps the local branches of a stack in step with each other and with Origin.

## Signature / Usage

Open a stack (bottom pull request first, then children with `--stack-on`):

```bash
origin pr create --stack-on 122 --title "Add widget colors" --body-file body.md
origin pr edit 123 --stack-on 122
origin stack view
```

Keep a stack current (Origin never rebases a branch for you):

```bash
origin stack get
origin stack restack
origin stack push
```

### Subcommands

| Subcommand | Description | Usage |
| --- | --- | --- |
| `view [target]` | Show a stack as a tree, from the branch parents saved in this clone | `origin stack view` |
| `get [target]` | Fetch every member and create or fast-forward its local branch. Same as `origin pr checkout --stack` | `origin stack get` |
| `sync` | Fast-forward trunk, delete local branches of merged and closed pull requests, and restack what was stacked on them | `origin stack sync` |
| `restack` | Rebase every member onto its parent's local tip, root to leaf | `origin stack restack` |
| `restack-remote [target]` | Have Origin rebase the stack's open pull requests and move their branches | `origin stack restack-remote` |
| `push` | Push every branch in the current stack that needs it, with a lease, root to leaf | `origin stack push` |
| `move [branch]` | Move a branch onto a new parent, then restack | `origin stack move --onto main` |
| `delete [branch]` | Remove a branch from its stack. Its children move to its parent and are restacked | `origin stack delete add-sizes` |
| `delete-branch [number]` | Delete a merged or closed pull request's head branch on Origin and in this clone | `origin stack delete-branch 122` |
| `track [branch]` | Record a branch's parent locally before it has a pull request | `origin stack track --onto add-sizes` |
| `untrack [branch]` | Stop tracking a branch's parent when it has no pull request | `origin stack untrack` |
| `freeze [branch]` | Mark a branch frozen so stack commands never rewrite it | `origin stack freeze add-sizes` |
| `unfreeze [branch]` | Let stack commands rewrite a frozen branch again | `origin stack unfreeze add-sizes` |
| `up [member]` | Check out the child of the current branch | `origin stack up` |
| `down` | Check out the parent of the current branch | `origin stack down` |
| `top [member]` | Check out the top of the stack | `origin stack top` |
| `bottom` | Check out the member directly above trunk | `origin stack bottom` |

## Options / Props

### View, get, and sync

| Command | Option | Description |
| --- | --- | --- |
| `view` | `--refresh` | Also show titles and states from Origin, and update this clone's branch parents to match. Use it after someone else changes the stack |
| `get` | `-f, --force` | Reset diverged or ahead local branches to Origin's |
| `get` | `--take-remote` | Take Origin's parent wherever this clone's differs, dropping a local parent change that `push` hasn't published |
| `get` | `--keep-local` | Where a parent changed both here and on Origin since the last `get`, keep yours for `push` to publish |
| `get` | `--remote <remote>` | Remote to fetch from (default: `origin`) |
| `sync` | `--remote <remote>` | Remote to fetch trunk from (default: `origin`) |
| `sync` | `--restack` | Restack every local stack onto its parents and the updated trunk afterward (default: `true`). `--no-restack` leaves the branches where they are |
| `sync` | `--dry-run` | Report what `sync` would delete and move. Fetches, writes, and restacks nothing |

### Restack

| Option | Description |
| --- | --- |
| `--only` | Restack the current branch alone |
| `--upstack` | Restack the current branch and every member above it. Members below are left alone |
| `--downstack` | Restack the members below the current branch and the branch itself, root first. Members above are left alone |
| `--dry-run` | Report per member whether the rebase or merge would apply cleanly. Writes and pushes nothing |
| `--merge` | Merge each parent into its child instead of rebasing, root to leaf, and push each moved member as a fast-forward after publishing any parent changed here. For clones that may not force-push |
| `--take-trunk` | With `--merge`, also merge newer trunk into the root when nothing in the stack needs it yet |
| `--remote <remote>` | Remote a `--merge` restack reads trunk from and pushes to (default: `origin`) |
| `--drop-change-ids` | Rewrite commits that carry a jj `change-id` header, which `git rebase` drops. Without it, `restack` refuses them |

### Push, move, and delete

| Command | Option | Description |
| --- | --- | --- |
| `push` | `--only` | Push the current branch alone instead of every branch in its stack |
| `push` | `--remote <remote>` | Remote to push to (default: `origin`) |
| `move` | `--onto <branch>` | The new parent: another member, or trunk. Required |
| `move` | `--only` | Move the branch alone. Its children stay on its old parent |
| `delete` | `-c, --close` | Also close its open pull request |
| `delete` | `-f, --force` | Delete even when work could be lost: an open pull request stays open, and unpushed commits are dropped |
| `delete-branch` | `--merged` | Delete every merged or closed member of the stack, not only one pull request |
| `delete-branch` | `--keep-local` | Keep the local branches. Delete the branches on Origin and their remote-tracking refs, and stop tracking the local ones |
| `delete-branch` | `--remote <remote>` | Remote whose tracking refs to remove (default: `origin`) |
| `move`, `delete` | `--drop-change-ids` | Rewrite commits that carry a jj `change-id` header |

### Track and freeze

| Command | Option | Description |
| --- | --- | --- |
| `track` | `--onto <branch>` | Parent branch (default: the branch's upstream when that's another branch, else trunk when unambiguous) |
| `track` | `--remote <remote>` | Remote whose branches and `HEAD` count as known (default: `origin`) |
| `untrack` | `-f, --force` | Also untrack every branch stacked on it |

## Notes

- `restack` rebases the bottom of the stack onto your local trunk branch, not the remote one. Run `origin stack get` or `origin stack sync` first to restack onto the latest trunk.
- A restack that conflicts stops on that member with git's conflict markers; resolve, `git add`, `git rebase --continue`, then run `origin stack restack` again. `--dry-run` previews conflicts.
- `restack-remote [target]` restacks on Origin through `target`, from the stack root (default: the open pull request at the top of the current branch's stack), when every member that needs to move has a pull request. Nothing in this clone changes, so run `origin stack get` afterward; on a conflict Origin moves nothing. It asks first when it would move pull requests you don't own (`-y, --yes` skips the confirmation); `--dry-run` previews.
- When `push` rejects a member because its lease failed, someone else moved the branch: start again from `origin stack get`.
- After a parent merges, leave its child's parent as it is: Origin moves the child's base to trunk. Don't run `origin pr edit --clear-stack` after a merge; it splits the stack.
- `track`, `untrack`, `freeze`, and `unfreeze` only change what this clone records. `get` and `push` record a branch you didn't author as frozen.
- Stack commands exit `2` when they refuse and change nothing (for example a dirty working tree). With `--json`, a refusal prints `{"refused": "<reason>"}`. Every subcommand except `up`, `down`, `top`, `bottom` takes `--json <fields>`. `--non-interactive`, or `ORIGIN_NON_INTERACTIVE=1`, lists options and exits `2` instead of asking.
- Merging a pull request in a stack lands every open pull request from the stack root through it in one commit; `origin pr merge --auto --downstack` arms every open pull request below it too.
- Source: https://docs.grok.com/build/agents-window/origin/cli/reference/stacks (retrieved 2026-12-24)

## Related

- [Pull request commands](./cli-pull-requests.md)
- [Commands](./cli-commands.md)
- [Pull requests](./pull-requests.md)
