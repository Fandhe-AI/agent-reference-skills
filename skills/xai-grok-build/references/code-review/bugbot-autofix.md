---
source: https://docs.grok.com/build/agents-window/bugbot
---

# Bugbot Autofix

Bugbot Autofix automatically spawns a Cloud Agent to fix bugs found during PR reviews.

## Signature / Usage

On a stacked PR on GitHub and Origin, apply the fix delivered on a new branch by commenting on the PR:

```text
@cursor push <sha>
```

## Options / Props

### Autofix modes (individual and team)

| Mode | Behavior |
| :--- | :------- |
| **Use Installation Default** (individual only) | Follow your organization's settings. |
| **Off** | Autofix is disabled; use manual "Fix in Grok Build" or "Fix in Web" links (individual), or disabled by default (team). |
| **Create New Branch** (Recommended) | Push fixes to a new branch. |
| **Commit to Existing Branch** | Push fixes to your branch (max 3 attempts per PR to prevent loops). |

### Modes by provider

| Provider | Create New Branch | Commit to Existing Branch |
| :------- | :---------------- | :------------------------ |
| GitHub, Origin | Yes | Yes |
| GitLab, Bitbucket | No | Yes |
| Azure DevOps | No | No |

## Notes

- When Bugbot finds bugs during a PR review, it can automatically: (1) spawn a Cloud Agent to analyze and fix the reported issues; (2) push fixes to the existing branch or a new branch (depending on your settings); (3) post a comment on the original PR with the results.
- Configure autofix behavior in Bugbot Automations. Individual user settings override team defaults for your own PRs. Team admins can set a default autofix mode for all team members in a GitHub organization; individual members can override these defaults in their personal settings.
- Installation settings offer only the modes your provider supports. If your personal setting picks a mode your provider doesn't support, Bugbot skips the autofix run for that PR.
- On a stacked PR, where the base branch isn't the repository's default branch, **Commit to Existing Branch** doesn't push to your branch. On GitHub and Origin, Autofix delivers the fix on a new branch instead. On GitLab and Bitbucket, Autofix skips stacked PRs.
- Autofix uses your **Default agent model** from Settings → Models (https://grok.com/dashboard/workspace-settings). If you haven't set a personal model preference, autofix falls back to your team's default model (if you're on a team) or the system default.
- Requirements: additional usage available (prepaid credit on The X Subscription, or on-demand usage enabled on a legacy Grok Build plan); storage enabled (not in Legacy Privacy Mode).
- Billing: Autofix uses Cloud Agent credits and is billed at your plan rates. Cloud Agent billing follows your existing pricing plan.
- Snippet for the `@cursor push <sha>` line is taken from https://docs.grok.com/build/agents-window/bugbot (inline code in the source). Grok Build Autofix is distinct from Claude Code and OpenAI Codex fix features.
- Source: https://docs.grok.com/build/agents-window/bugbot (retrieved 2026-12-07; product naming re-checked against the source 2026-12-10)

## Related

- [bugbot-overview.md](./bugbot-overview.md)
- [bugbot-configuration.md](./bugbot-configuration.md)
