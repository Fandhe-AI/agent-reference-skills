---
source: https://docs.grok.com/build/agents-window/bugbot
---

# Bugbot configuration

Bugbot settings at individual, team, and enterprise level, plus an optional repo-level YAML config file.

## Signature / Usage

```yaml
# .cursor/config/bugbot.yaml
version: 1

triggers:
  drafts: false
  frequency: everyPush # everyPush | oncePerPr

review:
  effort: default # low | default | high | smart
  smartPrompt: ""
  incremental: true

prSummary:
  mode: comment # disabled | description | comment
  riskScore: true

autofix:
  mode: disabled # disabled | newBranch | existingBranch
```

## Options / Props

### Settings by plan

| Plan | Repository settings | Personal settings |
| :--- | :------------------ | :---------------- |
| Individual | Enable or disable Bugbot per repository from your installations list. Bugbot runs only on PRs you author. | Run **only when mentioned** by commenting `cursor review` or `bugbot run`; run **only once** per PR, skipping subsequent commits. |
| Team | Team users and admins can enable Bugbot per repository, configure allow/deny lists for reviewers, and set run **only once** per PR per installation, skipping subsequent commits. | Team members can override for their own PRs: run **only when mentioned**; run **only once** per PR; **Enable reviews on draft PRs** to include draft pull requests in automatic reviews. |
| Enterprise | Enterprise admins can enable Bugbot per repository, configure allow/deny lists for reviewers, and set run **only once** per PR per installation, skipping subsequent commits. | Enterprise users can override for their own PRs: run **only when mentioned**; run **only once** per PR; **Enable reviews on draft PRs**. |

## Notes

- Turn learning on or off per organization from the organization's page in Bugbot (https://cursor.com/automations/from-cursor/bugbot). Open **Organizations**, select an organization, and use the **Automatically Learn Rules** switch. **Manage learning** on the repository rules page (https://grok.com/dashboard/bugbot) opens the same switch. Azure DevOps does not have this switch.
- Bugbot runs for all contributors to enabled private repositories, regardless of team membership. On public repositories, the **Public repositories** switch in Bugbot's **Team** settings decides whether automatic reviews cover pull requests from people outside the team and from bots. If no admin has changed it, it's on for teams created before October 22, 2026 and off for teams created since. The switch doesn't affect manual reviews started with `cursor review` or `bugbot run`.
- All config-file fields are optional. If the file is missing, Bugbot uses the same behavior as before. If a field is missing or invalid, Bugbot ignores that field and falls back to the next setting in the precedence order. Bugbot ignores files larger than 64 KB.
- Bugbot reads `.cursor/config/bugbot.yaml` at the repo root from the PR's base branch, the branch the PR merges into. The file must be committed and pushed to the repo, and its settings apply only to that repo. Bugbot does not read the PR head version, so a PR cannot change how Bugbot reviews itself. Use code review and `CODEOWNERS` to control who can change this file.
- Precedence, highest to lowest: the PR author's personal overrides (for their own PRs); `.cursor/config/bugbot.yaml`; team and organization settings from the dashboard.
- `autofix.mode` can lower the Autofix mode from your dashboard settings, but it can't raise it. For example, it can change **Commit to Existing Branch** to `newBranch` or `disabled`, but it can't turn Autofix on when the dashboard has it off.
- Grok Build Bugbot only; distinct from Claude Code and OpenAI Codex review features.
- Source: https://docs.grok.com/build/agents-window/bugbot (retrieved 2026-12-07)

## Related

- [bugbot-overview.md](./bugbot-overview.md)
- [bugbot-review-options.md](./bugbot-review-options.md)
- [bugbot-autofix.md](./bugbot-autofix.md)
