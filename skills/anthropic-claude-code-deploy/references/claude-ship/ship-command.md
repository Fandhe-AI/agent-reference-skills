<!-- source: https://code.claude.com/docs/en/ship-command.md / last verified: 2026-12-26 -->

# Get a pull request ready with /ship and /steward

`/ship` opens a pull request (merge request) if the branch has none, reviews your change, and keeps working on feedback and failing checks from your session (a **watch**). `/steward` skips the review on an open one. Works on GitHub, GitLab, Bitbucket, and Azure DevOps; you merge it yourself. Separate from the PR Steward agent.

## Signature / Usage

Commands as the official page writes them inline:

```text
/ship
/ship low +my-lint-bot
/steward
/ship stop
```

Turn off both commands in managed settings (`ship-local` is the skill behind `/ship`), or set `CLAUDE_CODE_DISABLE_SHIP=1`:

```json
{
  "skillOverrides": {
    "ship-local": "off",
    "steward": "off"
  }
}
```

## Options / Props

| You type | Commands | What it does |
|----------|----------|--------------|
| `low`, `medium`, `high`, `xhigh`, `max` | `/ship` | Review effort (default `high`); put first |
| `41` or a pull request URL | `/ship`, `/steward` | GitHub: works on that pull request (for a watch: your own, branch checked out) |
| `+botname` | `/ship`, `/steward` | Also reads that bot's comments |
| `origin/develop` | `/ship`, `/steward` | GitLab, Bitbucket, Azure DevOps: base branch |
| Repository web address | `/ship`, `/steward` | Connects a self-hosted GitLab or Bitbucket server |
| `stop` | `/ship`, `/steward` | Ends the watch |
| `terms` | `/ship`, `/steward` | Shows what Claude may do and its limits during a watch |

## Notes

- Requirements: Claude Code v2.1.333+ (GitHub), v2.1.348+ (other hosts); git 2.38+; native Windows watch needs Git for Windows and v2.1.339+. Use auto mode for unattended work; no watch in plan mode, `bypassPermissions` mode, or a background session. GitHub needs `gh` 2.63+ (`gh auth login`).
- **Warning:** run a watch only where you trust everyone who can merge to the base branch or push to your branch; they can run programs on your computer with your credentials. `/ship` can commit all uncommitted changes (new files included) and checks only file names for secrets: stash unwanted files and check contents first.
- Commit/push: on the default branch it makes a new branch; before the commit and the push an `(esc to cancel)` line appears. It doesn't commit in public repositories, or if someone else's pull request is open for the branch, or (non-public) an uncommitted file name suggests a secret. A cancelled push leaves the commit (`git reset HEAD~1`). In VS Code and Desktop a card can ask **Allow** / **Deny** / **Allow, and don't ask again** (v2.1.347+; saves a `Ship` allow rule).
- Self-hosted GitLab/Bitbucket Data Center: `/ship https://git.example.com/team/app`; connect only servers you trust (Claude Code sends the saved token to its API; `codeHostReads` in `~/.claude.json` can be set to `no`). Not available with a Claude API key, cloud provider, Claude apps gateway, or HIPAA-ready organization; those get review plus a limited watch on non-GitHub hosts.
- Watch actions in auto mode without asking: act on review findings, post one summary comment, push, merge the base branch, fix failing checks (re-run where supported), answer comments, resolve threads, re-request reviews on GitHub. It leaves a base merge that would change settings, `.mcp.json`, or git config to you. Ask it in a message to check with you first (not enforced).
- Watch ends: merged or closed, PR Steward labels it, seven days, `Esc`/`Ctrl+C`, branch switch or git settings change, session end, another watch or `/loop`, `/clear`, `/resume`, `/branch`, plan mode, or errors. Check with `/tasks`; keep the session open and the branch checked out. Push your own commits as `git push origin <branch>`.
- Limits: when Claude acts without your message, Claude Code blocks its direct `gh`/`git` merge, approve, auto-merge, and force-push commands and unneeded tools (connectors, `WebFetch`, `WebSearch`). Code you run (tests, hooks, `.claude/skills/steward/SKILL.md` instructions) can still act with your credentials. Auto-merge or your own idle-time message can lead to a merge. Filtering by comment author isn't a security boundary.
- Permission rules: a deny rule like `Bash(git push *)` leaves commit/push to you and prevents a watch; an ask rule applies during a watch; auto mode checks and tool hooks don't run for `/ship`'s own commit and push; git hooks don't run for watch turns.
- Comment sources besides yours: GitHub writers and Claude's bot; GitLab Developer+; Bitbucket default reviewers (and pushers on Data Center); Azure DevOps individually named required reviewers.
- Watch instructions: `.claude/skills/steward/SKILL.md` (shared with PR Steward).

## Related

- [Troubleshoot /ship and /steward](./ship-command-troubleshooting.md)
- [PR Steward](./pr-steward.md)
- [Review locally with /code-review](../cicd/code-review-local.md)
