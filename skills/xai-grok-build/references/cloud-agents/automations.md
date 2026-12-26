---
source: https://docs.grok.com/build/agents-window/cloud-agent/automations
---

# Automations

Grok Build Automations run cloud agents in the background, either on a schedule or in response to events from GitHub, GitLab, Slack, webhooks, Linear, and more.

## Signature / Usage

Create an automation in the Agents Window, at cursor.com/automations, with the `/automate` skill from a local agent session, or from a template in the Grok Build Marketplace (https://cursor.com/marketplace/automations).

```text
/automate
```

For any path: choose a trigger; write a prompt; choose optional tools (Send to Slack, Comment on Pull Request, MCP tools); choose whether the automation needs a repository, multiple repositories, or none; save and activate.

Mention tokens in a Slack-sending prompt (plain text, without backticks): `<@U123>` for a person and `<!subteam^S123|@handle>` for a user group (a user group's ID starts with `S`):

```text
<@U123>
<!subteam^S123|@handle>
```

## Options / Props

Run as and access (Share menu on team accounts; personal accounts do not have it):

| Setting | Behavior |
| :-- | :-- |
| **Run as: Me** | The automation runs with your auth. Usage is billed to you. Other members see this option as **Creator**. |
| **Run as: Service account** | Runs as its own dedicated service account. Usage is billed to the team's usage pool. Only team admins and members with **Manage automations** can choose this. |
| **Private** | Other team members cannot see the automation. Only you can manage it. Team admins and members with **Manage automations** can view, disable, or delete it. |
| **Members can view** | Team members can view the automation. You manage it when it runs as you. Team admins and members with **Manage automations** manage it when it runs as the service account. They can turn it on or off, or delete it, in either case. |
| **Members can edit** | Team members can view and edit the automation. |

**Manage automations** is a scope a team [custom role](../enterprise/custom-roles.md) can include; members whose role includes it get these controls in the Automations dashboard (https://cursor.com/automations). Testing a teammate's **Members can view** automation that runs as the service account stays with team admins.

Repository setting: **No repository** (no clone; cannot edit code or open PRs), **Single repository** (one repository and branch), **Multi-repo environment**.

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/automations (retrieved 2026-12-24; Manage automations access and `model_selection` 2026-12-26; product naming re-checked against the source 2026-12-10)
- Automations here are Grok Build features; they differ from Claude Code routines / hooks (skill `anthropic-claude-code-extend`), Codex automations (`openai-codex`), and OpenCode commands (`opencode-usage`). The `/automate` skill is a Grok Build skill, and its MCP / memories behavior is specific to Grok Build.
- Triggers are described in [automations-triggers.md](./automations-triggers.md).
- The Automations page also includes three managed agents under **From Grok Build** (they don't appear in **Mine** or **Team**): Bugbot (reviews pull requests for bugs and code quality), Security Review / Vulnerability Remediation, and PR Routing & Approval.
- Billing: automations create cloud agents and are billed on cloud agent usage. They use each model's maximum supported context window (no context-window toggle). Personal accounts always bill to you.

### Tools

Automations can have tools for GitHub, Slack, memory, MCP, and more, plus the same base set as other cloud agents. When someone follows up on a run from the web, Slack, or GitHub, the agent doesn't use messaging or comment tools for that reply; Grok Build delivers the reply where the follow-up was sent.

- **Pull request creation**: enabled by default. The PR is opened against the repositories specified for the source control trigger; for other triggers, the repositories specified by the environment.
- **Comment on pull request**: top-level review comments and inline code comments. If you enable approvals, the agent can also approve, request changes, and dismiss reviews.
- **Request reviewers**: requests reviewers on a target pull request.
- **Send to Slack**: a specific channel or any channel (this also includes read access to discover available public channels).
- **Read Slack channels**: read-only access to list and read messages from public Slack channels.
- **MCP server**: connecting a server gives the agent access to every tool exposed by that server; only connect trusted servers. If an MCP server rejects the automation's credentials, the run continues without that server's tools and its page shows an **MCP authentication failed** event; on Enterprise, OpenTelemetry Export also sends a `cursor.cloud_agent.mcp_auth_error` log.
- **Memories**: persistent notes across runs for the same automation, stored as a named entry (`MEMORIES.md` by default) outside the agent's working filesystem. Enabled by default; can be viewed, edited, and deleted from the tool configuration UI. Use with caution if your automation handles untrusted input, since misleading or malicious memories can affect later runs.
- **Computer use**: included by default for every automation; configure a development environment and ask for a demo (for example a short screen recording) in your instructions.

### Automation settings

- **Repositories**: for Slack or cron triggers Grok Build defaults to no repository; if the automation should make code changes, specify repositories. For source control triggers, specifying a repo or multiple repos is required (the repository is inferred from the pull request for single-repo source control triggers).
- On Self-Hosted Machines an automation uses only the environment's repositories; an any-repo pool worker started with `--clone-git-repos` checks out all of them. When a team admin turns off **Allow Personal Machines**, automation runs can't use a worker registered with a personal login; use a pool worker registered with a service account. On a restricted pool, an automation's runs are checked as its **Run as** identity, so that person or service account must be on the pool's list.

### Service accounts for automations

Each automation set to **Run as: Service account** gets its own service account, created the first time it is saved with that setting (editor, API, or Terraform provider). Some older automations still share one team service account named `automations` until they are next saved, so archiving or deleting it stops every automation that still uses it. Changing **Run as** to **Service account** stops using your auth; if the automation uses webhook triggers, generate a new webhook API key after the change; MCPs relying on personal OAuth must be configured for the team's service account. Only team admins and members with **Manage automations** can switch an automation to the service account. They can switch one set to **Members can view** or **Members can edit**; for a **Private** automation only the creator can change **Share**, so the creator picks one of those first. The Grok Build Terraform provider (https://registry.terraform.io/providers/cursor/cursor/latest/docs) manages automations as `cursor_platform_workflow` resources; a workflow's `scope` sets Share options: `team` (runs as the service account, admins manage), `team_editable` (service account, members can edit), `team_visible` (runs as its owner, members can view). Set `model_selection` when you want a specific model: `model_id` is the catalog id, such as `claude-opus-5-5` or `auto-smart` (not a legacy slug); `parameters` carries `context` (`300k` or `1m` on Claude Opus 5.5; other models use their own sizes) and `effort` (`low`, `medium`, `high`, `xhigh`, or `max`, when the model offers that level); on `auto-smart`, `optimize_for` is `cost`, `balanced`, or `intelligence`. A legacy `model` slug runs in Max Mode and uses the largest context window. Leave `max_mode` unset: the provider rejects `false`, and the `context` parameter is what picks the window. On Enterprise these accounts are listed in Dashboard → Settings → API Keys → Service Accounts with names like `automation-<id>`. An automation running as a service account stops running if that account is archived or deleted.

### Delete and audit

Deleting an automation is permanent; Grok Build revokes its automation API keys. On Enterprise, the audit log records create, edit, on/off, and delete of automations shared with the team (private ones aren't recorded).

### Identity

- GitHub comments, review approvals, and reviewer requests run as `cursor`.
- Automations that run as you open pull requests as your GitHub account.
- Automations that run as the service account open pull requests as `cursor`.
- Slack messages are sent as the Build bot.

### Writing prompts

Be specific about what to check, change, or produce; reference the enabled actions (at-mention tools or mention their names); include decision rules; set a quality bar for when to open a pull request, comment, or do nothing; describe the output format.

## Related

- [automations-triggers.md](./automations-triggers.md)
- [capabilities.md](./capabilities.md)
- [setup.md](./setup.md)
- [self-hosted-pool.md](./self-hosted-pool.md)
