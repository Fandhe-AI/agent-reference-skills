<!-- source: https://code.claude.com/docs/en/pr-steward.md / last verified: 2026-12-26 -->

# PR Steward

PR Steward is an agent that works on your team's open GitHub pull requests: it pushes commits to address review feedback and attempts to fix failing checks and resolve merge conflicts. Public beta on Team and Enterprise plans.

## Signature / Usage

PR Steward picks up a problem on GitHub, works on it in a cloud session, and reports back on the pull request. Stop it on one pull request by removing the `claude-pr-steward-watching` label or commenting:

Commands as the official page writes them inline:

```text
@claude stop
```

## Options / Props

What it fixes:

| Problem | Behavior |
|---------|----------|
| Failing check | Attempts a fix when the cause is in code the pull request touches |
| Merge conflict | Attempts to merge the base branch in and resolve the conflicts |
| A person's review comment | Attempts small, specific changes and replies; can reply without pushing when the request is large or about the design |
| A review bot's finding | Works on findings Code Review marks **Important**; for other bots, lint findings and bugs |
| Claude Approvals check | Works on it where a commit can fix what it waits for (such as open Code Review findings); leaves it where it waits for people's approvals |

## Notes

- It pushes commits and replies to comments without asking first; while it watches, the pull request has the `claude-pr-steward-watching` label. Designed not to approve or merge: use branch protection to require the approvals you want.
- When it starts: in a repository set to **On**, on opening, reopening, or marking a draft ready, and at the next push to an open pull request it hasn't started on. On a listed bot's pull request, automatically only after a check fails.
- It skips drafts, fork pull requests, and pull requests from people without write access; bot pull requests unless the repository is on github.com, set to **On**, and lists the bot. An Owner or Claude Ship admin can make it include drafts or start only when asked.
- After it pushes, the Claude Approvals check can ask for approvals again.
- To turn it off or limit it on your later pull requests: **Settings > Code > PR Steward** on claude.ai.
- Compared with auto-fix and `/steward`: those run in your own sessions, act as you, and count against your usage; PR Steward acts as the Claude GitHub App and bills the organization. Asking to auto-fix a pull request that PR Steward watches fails.
- Works with github.com or a connected GitHub Enterprise Server instance on port 443. Not available with Zero Data Retention, the HIPAA configuration, or customer-managed encryption keys.
- Cost: tokens billed to the organization's usage credits; no spend limit of its own until an Owner sets one.

## Related

- [Set up PR Steward](./pr-steward-setup.md)
- [Work with PR Steward on a pull request](./pr-steward-pull-requests.md)
- [What PR Steward can access](./pr-steward-security.md)
- [Troubleshoot PR Steward](./pr-steward-troubleshooting.md)
- [Claude Ship](./claude-ship.md)
