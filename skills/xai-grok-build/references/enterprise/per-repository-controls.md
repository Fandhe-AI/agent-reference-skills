---
source: https://docs.grok.com/build/agents-window/enterprise/per-repository-controls
---

# Per-repository controls

Some Grok Build controls live in a repository, some in a saved environment that covers a group of repositories, and some apply to the whole team. This page maps each control to its scope.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/bugbot (the repository config file listed under the Repository scope, read from the PR's base branch):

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

### Repository

| Control | Where it's set | Applies to |
| :--- | :--- | :--- |
| Project rules | `.cursor/rules/` | The agent, in that repository |
| Project hooks | `.cursor/hooks.json` | The editor in a trusted workspace, Cloud Agents, and Self-Hosted Machines |
| Sandbox settings | `.cursor/sandbox.json` | The sandbox for agent commands in that workspace |
| Auto-review instructions | `autoRun` in `.cursor/permissions.json` | Auto-review in that project |
| Environment configuration | `.cursor/environment.json` | Cloud Agents on single-repository runs with no saved environment, and saved environments that point at the file |
| Bugbot repository settings | Bugbot dashboard, per repository | Whether Bugbot reviews the repository, reviewer allow and deny lists, and run once per PR |
| Bugbot config file | `.cursor/config/bugbot.yaml`, read from the PR's base branch | Bugbot triggers, effort, PR summaries, and Autofix mode for that repository |
| Bugbot project rules | `.cursor/BUGBOT.md`, at the root and in subdirectories | Bugbot reviews of that repository |

### Repository group

| Control | Where it's set | Applies to |
| :--- | :--- | :--- |
| Environment network access | The saved environment's network access mode and allowlist | Cloud Agents that use the environment |
| Environment secrets | The saved environment's secrets | Every repository in the environment, and no other environment. They never reach Self-Hosted Machines |

### Team

| Control | Where it's set | Applies to |
| :--- | :--- | :--- |
| Repository blocklist and allowlist | **Blocklist / allowlist** on the team's **Security** page, with file patterns for each listed repository | The editor and the CLI. Not Cloud Agents, automations, or Bugbot |
| Team network policy | The team's **Network access control** lists on the **Security** page, and its Cloud Agent **Network access policy** | The sandbox, and Grok Build-hosted Cloud Agents |
| Team and personal secrets | The **Secrets** tab of the Cloud Agents dashboard, or the Cloud Agents API. A secret version can be limited to named repositories | Cloud Agents, in every repository or only the named ones |
| Team rules | Rules in the dashboard (https://grok.com/dashboard/rules). A glob pattern can limit a rule to matching files | The agent, across all the team's repositories |
| Team hooks | Hooks in the dashboard (https://grok.com/dashboard/rules/hooks), on Enterprise | Team members' desktop apps, and Cloud Agents |
| Team Auto-review configuration | The team dashboard | Auto-review for every member |
| Bugbot team rules | Bugbot Automations | Bugbot reviews of every enabled repository |

### Device and organization

| Control | Where it's set | Applies to |
| :--- | :--- | :--- |
| MDM hooks | `/etc/cursor/hooks.json` on Linux and WSL, `/Library/Application Support/Cursor/hooks.json` on macOS, `C:\ProgramData\Cursor\hooks.json` on Windows | Grok Build on that machine |
| Protected Git Scopes | The Integrations tab (https://grok.com/dashboard/integrations), for one Git organization, group, or namespace | Cloud Agents, automations, and Bugbot on that scope's repositories. Only your organization's teams can use them |

## Notes

- Source: https://docs.grok.com/build/agents-window/enterprise/per-repository-controls (retrieved 2026-12-10)
- Scopes: Repository (a committed file or a per-repository dashboard setting), Repository group (a saved environment covering one or several repositories), Team, Device (a file placed by MDM), Organization.
- How scopes combine: rules from team, project, and user all apply, and on conflict team rules win, then project rules. Hooks from every source run; `deny` beats `ask` beats `allow`. A repository's `sandbox.json` takes priority over the per-user file, team admin policies layer on top, and neither file can weaken them. Auto-review instructions from user and project files merge, and a team Auto-review configuration replaces both. Bugbot: the PR author's personal overrides come first, then `.cursor/config/bugbot.yaml`, then the dashboard; the file can lower the Autofix mode but can't raise it. Cloud Agent network access: a locked team policy applies to every member and saved environment; without a lock, the environment's mode applies, then the member's setting, then the team default. Secrets: values passed at agent start, then environment, then personal, then team secrets. The repository list is one list at a time, a blocklist or an allowlist.
- Paths such as `.cursor/` and `/etc/cursor/hooks.json` are Cursor names retained from the source and not normalized.
- Distinct from Claude Code, OpenAI Codex, and OpenCode settings scopes; this page describes Grok Build only.

## Related

- [overview.md](./overview.md)
- [security-hardening.md](./security-hardening.md)
- [model-and-integration-management.md](./model-and-integration-management.md)
