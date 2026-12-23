---
source: https://docs.grok.com/build/agents-window/origin/gt-cli
---

# Use gt with Origin

`gt` stacks branches and pull requests on GitHub repositories that are mirrored to Origin. Your branches and pull requests stay on GitHub, and Origin shows them in your inbox. For repositories hosted on Origin, use the [Origin CLI](./cli-install.md) instead.

## Signature / Usage

### Choose a CLI

A repository's `mirrorStatus` says which side is its source of truth, where pushes and pull requests belong:

| `mirrorStatus` | Source of truth | Use |
| --- | --- | --- |
| `inbound` | GitHub, [mirrored](./mirror-github.md) into Origin | `gt` |
| `no-mirror` | Origin, with no GitHub copy | `origin` |

Check a repository with the Origin CLI, or ask your Origin admin:

```bash
origin repo view <owner>/<repo> --json mirrorStatus
```

## Options / Props

### Requirements

- A Grok Build account on your team, with your GitHub account linked
- Origin connected to the repository's GitHub organization
- Write access on GitHub to submit, or read access to get and sync
- The latest `gt` release

### Install gt

| Package manager | Install | Upgrade |
| --- | --- | --- |
| Homebrew | `brew install withgraphite/tap/graphite` | `brew update && brew upgrade withgraphite/tap/graphite` |
| npm | `npm install -g @withgraphite/graphite-cli@stable` | Same command |

Check your version with `gt --version`.

### Sign in

1. **Start sign-in**

   Run `gt auth --origin`:

   ```bash
   gt auth --origin
   ```

   Pass `--team <id>` if more than one of your teams has `gt` enabled.

2. **Approve in your browser**

   Approve the sign-in in your browser. On a remote SSH machine or devcontainer, open the printed approval link in your local browser and confirm the 6-digit code.

Sign-in is per device: sign in once on each machine, because copying config files across machines doesn't carry sign-in. Your sign-in refreshes automatically, covers both `github.com` and GHES repositories, and doesn't trigger OS Keychain or password prompts.

Run `gt auth --sign-out` to sign out.

### Commands

`<parent>` is the branch or pull request a branch is stacked on. `<PR>` is a pull request number or branch name.

| Task | GitHub repositories (`gt`) | Origin repositories (`origin`) |
| --- | --- | --- |
| Sign in | `gt auth --origin` (`gt auth --sign-out` to sign out) | `origin auth login`, then `origin auth setup-git` |
| Create a branch | `gt create` | `git checkout -b <name>`, commit, then `origin stack track --onto <parent>` |
| Amend a branch | `gt modify` | `git commit --amend`, then `origin stack restack` |
| Submit a stack | `gt submit`, including `--stack`, `--no-interactive`, `--publish`, and reviewers (people and `org/team`) | `origin stack push`, then `origin pr create --stack-on <parent>` for each new branch (the bottom one without `--stack-on`); later updates need only `origin stack push` |
| Merge when ready | `gt submit --merge-when-ready` reminds you to merge each pull request; it doesn't turn on auto-merge | `origin pr merge <PR> --auto` |
| Merge | `gt merge` merges the stack bottom up, using the first method the repository allows (squash, then merge, then rebase). It stops at the first pull request GitHub won't merge yet. | `origin pr merge <PR>`, which also merges the pull requests below it |
| Sync | `gt sync`, including deleting merged and closed branches | `origin stack sync` (`--dry-run` to preview) |
| Get a teammate's stack | `gt get`, including the pull requests below and above the one you name | `origin stack get <PR>` |
| Check out | `gt checkout` | `origin pr checkout <PR>` or `git checkout <branch>` |
| Restack | `gt restack` | `origin stack restack` (`--upstack`, `--downstack`, `--only`); `origin stack restack-remote` runs it on the server |
| Navigate | `gt up` / `down` / `top` / `bottom` | `origin stack up` / `down` / `top` / `bottom` |
| View the stack | `gt log`, with pull request state | `origin stack view --refresh` |
| Track or untrack | `gt track` / `untrack` | `origin stack track --onto <parent>` / `origin stack untrack` |
| Move | `gt move` | `origin stack move --onto <parent>`, then `origin stack push` |
| Delete | `gt delete` | `origin stack delete` (children move onto its parent) |
| Freeze | `gt freeze` / `unfreeze` | `origin stack freeze` / `unfreeze` |
| Continue after a conflict | `gt continue` | `git add`, `git rebase --continue`, then `origin stack restack` |
| Open a pull request in the browser | Open it on GitHub | `origin pr view --web` |

Pull requests you open with `gt` appear in your Origin inbox, and merges on GitHub sync to Origin automatically.

### Limitations

- `gt merge` doesn't wait for checks; run it again once they pass.
- `gt merge` doesn't support repositories that merge through a merge queue; add the stack to the queue on GitHub.
- `gt submit --merge-when-ready` doesn't turn on auto-merge.
- `gt submit` doesn't add a stack comment to pull requests.
- `gt` doesn't support repositories hosted on Origin.
- On GitHub repositories, `origin` runs only local stack commands. It can't open, fetch, or merge pull requests, or delete merged branches.

### Troubleshooting

**gt says the repository is hosted on Origin**

`gt` refuses repositories whose source of truth is Origin:

```text
gt works only with GitHub repositories. <owner>/<name> is hosted on Grok Origin, so use the origin CLI instead.
```

Use the [Origin CLI](./cli-install.md) for this repository.

**gt says your GitHub account isn't linked**

Link your GitHub account to your Grok Build account.

**gt says you don't have access**

Check that you can open the repository on GitHub, with write access to submit. Otherwise, ask your admin to confirm Origin can see the repository; `gt` gives the same answer for both causes.

**gt rejects your Origin sign-in**

Your Origin sign-in expired or was revoked. Run `gt auth --origin` to sign in again.

**gt can't find the GitHub repository for an Origin checkout**

Use a GitHub checkout, or run `gt config`, open **Repository-level settings** > **Remote repository**, and set the GitHub owner and name. If `gt` picks the wrong repository, run `gt config refresh origin-mirror`.

### FAQ

**Do I have to switch from gt to origin?**

Only for repositories hosted on Origin.

**Can I use both on one machine?**

Yes. Their sign-ins are separate.

**Can origin open pull requests on GitHub?**

No. Use `gt` or GitHub.

**Do my gt scripts keep working on GitHub repositories?**

Yes, on any machine where you've run `gt auth --origin`, with no environment variable needed. Non-interactive CI runners can't authenticate `gt` to Origin with a static token.

### Next steps

- [Install the Origin CLI](./cli-install.md)
- [Stack commands](./cli-stacks.md)
- [Mirror a GitHub repository](./mirror-github.md)
- [Pull requests](./pull-requests.md)

## Notes

- Source: https://docs.grok.com/build/agents-window/origin/gt-cli (retrieved 2026-12-23)

## Related

- [origin index](./README.md)
