<!-- source: https://code.claude.com/docs/en/pr-steward-troubleshooting.md / last verified: 2026-12-26 -->

# Troubleshoot PR Steward

If PR Steward posted a comment, match it; if it left nothing, check why it didn't start.

## Signature / Usage

Commands as the official page writes them inline:

```text
@claude steward
```

No 👀 reaction: confirm the comment is new (not edited) and you have write access. 👀 but no label: the command must start a top-level comment.

## Options / Props

Why it didn't start:

| Cause | Fix |
|-------|-----|
| Draft | Mark ready (see **Include your draft PRs**) |
| Fork, or author lacks write access | Fix checks and comments yourself |
| Description has `<!-- claude-pr-steward-disable -->` | Remove it, comment `@claude steward` |
| Another Claude session already watches it (e.g. auto-fix) | Turn auto-fix off, comment again |
| Repository **Manual**, or own option **Off** / **Only when tagged** | Comment `@claude steward` |
| Off for the repository or author | Owner or Claude Ship admin adds the repository or changes authors; the author's settings page shows a banner |
| Bot pull request | The bot must be in `steward:` `bot_authors` (github.com only); check **Steward** is **On**, **Runs for**, **Excluded users**; a new block can take an hour |
| Many pull requests in a short time | Comment `@claude steward`, later again |

Common comments it posts (opening words):

| Comment | Action |
|---------|--------|
| `PR Steward didn't start: only someone with write access` | A writer adds the label or comments |
| `PR Steward hasn't started: your organization has no extra usage available` | Add credits or raise the limit |
| `PR Steward hasn't started: billing for PR Steward isn't set up` | Change a repository's **Steward** setting away from **Off** (can change back) |
| `PR Steward hasn't started: your Claude organization hasn't picked where it runs yet` / `it can't use the environment` | Owner selects an environment |
| `PR Steward hasn't started: the self-hosted runners it would run on need Claude Code 2.1.317 or newer` | Update runners |
| `Claude PR Steward couldn't start on this pull request because the setup script` | Fix the environment's setup script |
| `this repository has PR Steward enabled in more than one Claude workspace` | Keep the repository in one Claude organization |
| `PR Steward can't read this repository's settings for bots` | Fix the `steward:` block: `bot:renovate` form, at most 20, no `bot:claude`, only `bot_authors`, `max_usd_per_pr`, `allow_auto_merge` |
| `PR Steward didn't start: it pushes commits to a pull request's branch` | Comment `@claude steward` to let it push anyway |
| `PR Steward is paused on this pull request` | Add credits, raise the limit, or finish billing setup; resumes at next push or comment |
| `Claude PR Steward stopped watching this pull request: this session's spend reached the repository's PR Steward budget` | Finish yourself or re-add the label |
| `... several of its requests to the model were declined` | Finish yourself or restart (billed) |
| `... settings no longer cover it` | Owner or Claude Ship admin restores settings |
| `... for <N> days no person has commented or reviewed here` | Add the label or comment `@claude steward` |

## Notes

- Auto-fix is unavailable in a repository where PR Steward works on your pull requests (at claude.ai/code: `PR Steward is already watching this PR.`). Set your PR Steward option to **Off** and stop it on the current pull request.
- Setup messages on the Claude Ship page: enable the GitHub connector; install the Claude GitHub App and include a missing repository (**Git providers**); connect an account that can push; retry if billing setup is temporarily unavailable.

## Related

- [Work with PR Steward on a pull request](./pr-steward-pull-requests.md)
- [Set up PR Steward](./pr-steward-setup.md)
- [PR Steward](./pr-steward.md)
