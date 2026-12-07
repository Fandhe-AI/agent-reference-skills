---
source: https://docs.grok.com/build/agents-window/origin/mirror-github
---

# Mirror a GitHub repository

Mirroring copies a GitHub repository into Origin and keeps Origin updated as the GitHub repo changes. GitHub stays the source of truth.

## Signature / Usage

Clone URL (same HTTPS remote used for every Origin repo; pushes go to GitHub, Origin updates after GitHub accepts the push):

```text
https://origin.cursor.com/{owner}/{repo}.git
```

Sync a repo:

1. Open cursor.com/codebase
2. Select **Sync from GitHub**
3. Choose the GitHub organization and repository
4. Confirm the sync

### Prerequisites

- A Grok Build account with Origin access on Premium or higher, Teams, Enterprise, or a legacy paid Grok Build plan
- The Cursor GitHub App connected to the org or account that owns the repo
- GitHub admin access to enable the mirror: admin on the repository or its organization when syncing into a team codebase, or admin of the GitHub organization when syncing into your personal account

### What syncs

| Included | Not included |
| --- | --- |
| Git history, branches, and tags | GitHub Issues |
| Code you can browse and search on Origin | GitHub Actions workflows and secrets |
| GitHub pull requests you can review in the Agents Window | |
| Ongoing updates so Origin stays current | |

### Forge-local `origin/` branches

`origin/` branches are your workspace on the Origin copy. Use them to keep working when GitHub is unavailable. Push them with `origin push local`, not `git push origin`. Origin does not sync GitHub branches named `origin` or `origin/...`.

### If GitHub is unreachable

Keep working on the Origin copy with `origin/` branches and `origin push local`. `/local` is the supported write path while GitHub is down. Reads of an already-synced repo may still work over the same HTTPS clone URL. Git LFS batch does not fail over. A repo that has not finished its first sync still needs GitHub.

### Detach from GitHub

Open **Settings → Advanced** and select **Detach from GitHub** under **Danger Zone**. This stops the sync and converts the Origin copy into a standalone Origin-hosted repository: Origin becomes the source of truth, and pushes to the Origin remote no longer flow to GitHub. Your GitHub repository is not affected.

### Sync lag

- Confirm the GitHub app still has access
- Confirm you are a GitHub admin on the source repo
- Re-run **Sync from GitHub** from cursor.com/codebase, or check **Settings → General** for sync status

## Notes

- After you mirror, cloud agents attached to the Origin repo open GitHub pull requests; GitHub pull requests can be reviewed in the Agents Window.
- If you only want automated review comments on GitHub PRs, Bugbot does that without moving storage.
- Source: https://docs.grok.com/build/agents-window/origin/mirror-github (retrieved 2026-12-07)

## Related

- [Clone, push & pull](./git.md)
- [Pull requests](./pull-requests.md)
- [Settings](./settings.md)
