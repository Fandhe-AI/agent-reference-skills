---
source: https://docs.grok.com/build/agents-window/bugbot
---

# Bugbot overview

Bugbot reviews pull requests and identifies bugs, security issues, and code quality problems. It analyzes PR diffs and leaves comments with explanations and fix suggestions.

## Signature / Usage

Manual trigger by commenting on any PR:

```text
cursor review
bugbot run
```

## Options / Props

### Limits

| Limit | Behavior |
| :---- | :------- |
| PR size | Bugbot skips PRs larger than its default review-size limit, measured in changed lines and diff characters, and posts a comment asking you to split the change. A skipped run records no review usage. |
| Generated files | Bugbot leaves out files marked `linguist-generated` in `.gitattributes`. They don't count toward the PR size limit. |
| Bot-authored PRs | Bugbot caps how many reviews it runs on PRs opened by bot accounts, per team. Every review counts, including repeat reviews of the same PR. The cap is a default, and your team's cap can differ. |

### CI check statuses

Bugbot publishes a status for each review run.

| Provider | Appears as | Name |
| --- | --- | --- |
| GitHub | Check | `Cursor Bugbot` |
| Bitbucket | Build status (key) | `cursor-bugbot` |
| Azure DevOps | Status (context) | `cursor-bugbot/review` |

| Conclusion | Meaning |
| :--------- | :------ |
| `success` | Bugbot found no issues, and there are no unresolved Bugbot comments from earlier runs. |
| `neutral` | Bugbot found issues, the run was cancelled by a newer commit, or Bugbot hit an internal error. This is the default conclusion when Bugbot reports findings. |
| `failure` | Bugbot found issues and the check is configured to fail on unresolved issues. |

## Notes

- Runs automatic reviews on every PR update, or manually when triggered. Bugbot ignores `cursor review` / `bugbot run` commands when a bot account or GitHub App posts them.
- Uses existing PR comments as context: reads connected PR comments (top-level and inline) to avoid duplicate suggestions and build on prior feedback.
- **Fix in Grok Build** links open issues directly in Grok Build; **Fix in Web** links open issues in cursor.com/agents. Cursor names and URLs are kept as they appear in the source docs; the relationship is not stated beyond that.
- Setup: connect repositories through the Grok Dashboard. Supported: Origin, GitHub (including GitHub Enterprise Server), GitLab (including GitLab Self-Hosted), Bitbucket (including Bitbucket Data Center), Azure DevOps (Azure DevOps Services). After connecting, manage which repositories Bugbot reviews in Bugbot in Automations (https://cursor.com/automations/from-cursor/bugbot).
- On GitHub, connecting turns Bugbot on for the repositories you grant access to. Repositories stay off when someone who isn't a team admin connects an enterprise team, or a team that already has Bugbot on. On GitLab, Bitbucket, Azure DevOps, and Origin, turn Bugbot on per repository.
- On a team, members who can't change an installation's settings see **Request access** instead of the switch on a repository where Bugbot is off. Requesting emails your team admins a one-click link to turn Bugbot on for that repository, and the button changes to **Requested**. The repository stays off until an admin turns it on.
- If you use branch protection, require the Bugbot check or build status to make sure Bugbot runs before merge. Requiring the status alone does not block merges on findings because findings default to `neutral`. If fail-on-unresolved-issues behavior is available for your organization, enable it to make unresolved findings produce a failing status. Bugbot does not emit a `skipped` conclusion.
- When Bugbot Autofix is enabled, GitHub may also show a separate `Cursor Bugbot Autofix` check. That check only uses `success` or `neutral`.
- MCP support: Bugbot is integrated with your MCP servers so your AI tools can interact with Bugbot directly. Set up an MCP server per the Grok Build MCP documentation, then add the tools to Bugbot in Automations. MCP support is available on Team and Enterprise plans only.
- Analytics: open Bugbot in Automations to view review activity and outcomes.
- Bugbot is a Grok Build code-review product; it is distinct from Codex Security (openai-codex) and from Claude Code's review features (anthropic-claude-code*).
- Source: https://docs.grok.com/build/agents-window/bugbot (retrieved 2026-12-07; product naming re-checked against the source 2026-12-10)

## Related

- [bugbot-configuration.md](./bugbot-configuration.md)
- [bugbot-rules.md](./bugbot-rules.md)
- [bugbot-review-options.md](./bugbot-review-options.md)
- [bugbot-autofix.md](./bugbot-autofix.md)
- [bugbot-api.md](./bugbot-api.md)
- [bugbot-admin-api.md](./bugbot-admin-api.md)
- [bugbot-pricing.md](./bugbot-pricing.md)
- [bugbot-troubleshooting-faq.md](./bugbot-troubleshooting-faq.md)
- [security-review.md](./security-review.md)
