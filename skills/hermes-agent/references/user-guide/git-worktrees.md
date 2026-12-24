# Git Worktrees

Run multiple Hermes agents safely on the same repository by giving each session its own git worktree (own branch, own working directory, own checkpoint history).

## Signature / Usage

```bash
cd /path/to/your/repo
hermes -w          # disposable worktree under .worktrees/ with its own branch
hermes -w -z "Fix issue #123"
```

In-session:

```
/worktree new my-experiment
```

Manual worktrees:

```bash
git worktree add ../repo-feature feature/hermes-experiment
cd ../repo-feature
hermes
```

## Notes

- Hermes treats the current working directory as the project root (CLI: where you run `hermes`; gateways: `terminal.cwd` in `~/.hermes/config.yaml`).
- `/worktree new [name]` creates `.worktrees/<name>/` on branch `hermes/<name>` (based on the freshly fetched remote tip unless `worktree_sync: false`) and retargets terminal and file tools into it without a restart; omitting the name gives `hermes-<id>`. `/worktree` shows the active tree, `/worktree list` lists all. On exit a clean, pushed tree is removed; a tree with uncommitted changes or unpushed commits triggers the same keep / archive / remove question as `hermes -w`. On a nearly full disk it prints a refusal instead; `/worktree new --anyway [name]` creates the tree regardless.
- Nearly full disk: Hermes does not create a worktree when the disk holding `.worktrees/` would be left with less than `worktree_min_free_gb` (default 2 GB) free plus twice the size of the checkout (measured on the branch the new tree checks out). `hermes -w` and `hermes --tui -w` on a terminal ask: **[1] Free space now** (runs `hermes worktree prune --emergency` and measures again), **[2] Create the worktree anyway** (this time only), **[3] Cancel** (also Enter, Ctrl-C); without a terminal the launch prints the refusal and exits 1. A resume that recreates a removed `-w` tree (`hermes --resume`, `-c`) gets the same check; without a terminal it prints the `git worktree add` command and the session resumes without the tree. A subagent asked for its own worktree runs in the parent's directory and a warning is logged. `hermes config set worktree_min_free_gb 0` turns the check off; a smaller number lowers the margin.
- Leaving an interactive `hermes -w` session (classic CLI or `--tui`) with uncommitted changes or unpushed commits asks: **Keep the worktree** (default; Enter/Esc), **Archive and remove it** (archived first, tree removed before exit, `hermes worktree restore` command printed; tree kept if the archive fails), or **Remove it and discard the changes** (only when picked explicitly). One-shot runs (`-q`, `-z`), cron, gateway sessions and any exit without a terminal never ask: the tree is kept for the stale-worktree sweep.
- Stale worktree sweep: every repository Hermes creates a worktree in (`hermes -w`, `/worktree new`, subagent worktree isolation, the desktop git pane) is recorded in `<HERMES_HOME>/worktree_repos.json`; at `hermes -w` startup and every 6 hours from the cron ticker each repository's `.worktrees/` is swept. Idle past its tier (`hermes-*` / `subagent-*` 24 h, named trees 72 h): clean and merged/pushed -> removed; uncommitted or unpushed -> archived, then removed. Never touched: live hermes lock owner or a live process whose cwd is inside, activity younger than the tier, Kanban task trees (`t_<hex>`). Kept: submodules (`keep-submodule-work`), embedded repositories (`keep-unarchivable`), commits held only by per-worktree refs (`keep-worktree-refs`), untracked files above `worktrees.archive_max_file_mb` (`keep-large-untracked`). Ignored files are not archived and are deleted with the tree, except that a nested git repository inside an ignored folder keeps the tree (also inside `node_modules` or `.venv`, e.g. a `pip install -e git+...` clone), as does a folder over 200,000 entries or one that cannot be read.
- An archive is a commit at `refs/hermes/archive/<tree>` holding HEAD, staged, unstaged and untracked files (gitignored files such as `node_modules/` are not captured), built with a temporary index; bytes are stored exactly (no `.gitattributes` / filter rules). A branch that exists on a remote (an open PR) is kept; otherwise the archive holds its commits and the local branch is deleted. Restore puts the branch back when it is missing or still at the archived HEAD, else the tree comes back detached. Archives older than `worktrees.archive_retention_days` are deleted by the sweep. No limit on tree count; `max_total_gb` only evicts idle trees past their tier. Subagent worktrees (`delegation.worktree_isolation: true`): a clean tree is removed; a tree with commits or edits is archived and removed with its branch kept for the parent to merge.

```bash
hermes worktree list                 # trees plus archives (name, age, branch, reason)
hermes worktree prune --dry-run      # every archive/remove/skip decision and why; changes nothing
hermes worktree restore lane-x       # recreate .worktrees/lane-x with its branch, staged and untracked files
hermes worktree restore lane-x --path ../lane-x-review
```

| Command | Options |
|---------|---------|
| `hermes worktree list` (aliases `ls`, `audit`; the default for `hermes worktree` alone) | `--repo <path>` audits another repository; `--json` prints machine-readable output; `--older-than DAYS` reports trees younger than DAYS as keep |
| `hermes worktree prune` | `--repo <path>`, `--json`; `--dry-run` shows the plan; `--older-than DAYS` only reaps trees idle for at least DAYS days (safety gates still apply); `--trees-only` leaves local branches alone; `--branches-only` deletes merged local branches and leaves worktrees alone; `--emergency` (below) |
| `hermes worktree restore <name>` | `--path <dir>` restores to another path; `--repo <path>` picks the repository |

Emergency reclaim on a full disk:

```bash
hermes worktree prune --emergency --dry-run   # what would go, with sizes; changes nothing
hermes worktree prune --emergency
```

1. In every repository Hermes has made a worktree in, it deletes the git-ignored dependency directories of each idle tree, whatever its age: `node_modules`, `.venv`, `venv`, `__pycache__`, `.pytest_cache`, `.mypy_cache`, `.ruff_cache`, `.tox`, `.next`, `.turbo`, `.cache`, `.gradle`. One that holds a git repository, or that cannot be searched fully, is kept and listed. Tracked files, untracked files and every other ignored file are left alone.
2. It then runs the regular tree prune as `--trees-only` (a merged tree's branch goes with it). There is no `--json` output.

Skipped: trees with a running session, a live process working in them (including the shell you run the command from), a resumable subagent as owner, and Kanban `t_<hex>` trees. A dependency directory that is a symlink into the main checkout is never followed. When the disk is completely full, Hermes first deletes its emergency disk reserve (`runtime.disk_reserve_mb`, see [Configuration](../configuration/configuration.md)).

```yaml
worktrees:
  archive_dirty: true          # false = never remove dirty/unpushed trees (the old behaviour)
  archive_max_file_mb: 50      # untracked files above this are not archived; their tree is kept
  archive_retention_days: 30   # 0 keeps archives forever
  max_total_gb: 0              # optional budget for idle trees; oldest are archived + removed first
  install_state_retention_days: 14  # dependency state of a missing checkout outside .worktrees/ and
                               # the data root, unused this long, is reclaimed; 0 keeps it forever.
                               # Read from the root profile's config: its profiles share installs/
```

- `hermes -w` checks the worktree out without the repository's own git configuration (hooks, `core.fsmonitor`, clean/smudge filters are off). Git LFS repos get pointer files; run `git lfs pull` inside the worktree.
- Each worktree writes checkpoints under a different shadow hash derived from its path, so `/rollback` is independent per worktree.
- Cleanup: `git worktree remove ../repo-feature` refuses with uncommitted changes unless forced; it does not delete the branch. `~/.hermes/checkpoints/` data is not pruned automatically on removal.
- Avoid running Hermes from the bare repo root when using worktrees.
- Source: https://hermesagent.com/docs/user-guide/git-worktrees (v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)

### Migration (v0.22 -> v0.23)

- Migration (v0.22 -> v0.23): on exit, v0.22.2 kept a worktree only if it had unpushed commits; v0.23.1 removes a clean, pushed tree and asks keep / archive / remove for dirty or unpushed trees, and adds the stale-worktree sweep with `hermes worktree list|prune|restore`.

## Related

- [checkpoints-and-rollback.md](./checkpoints-and-rollback.md)
