---
source: https://docs.grok.com/build/agents-window/cloud-agent
---

# Cloud Agents overview

Cloud agents use the same agent fundamentals as local agents but run in isolated VMs in the cloud with full development environments (cloned repos, installed dependencies, secrets, startup commands, network access) instead of on your local machine.

## Signature / Usage

Files that Cloud Agents read from the repository:

```text
.cursor/environment.json
.cursor/hooks.json
```

Ways to start a cloud agent:

1. **Grok Build for iOS and Android**: start and manage agents from the Grok Build mobile app on iPhone, iPad, or Android (see [mobile.md](./mobile.md))
2. **the Grok Build web app**: start and manage agents from [cursor.com/agents](https://cursor.com/agents) on any device
3. **Grok Build Desktop**: select **Cloud** in the dropdown under the agent input
4. **Slack**: use the `@Build` command to kick off an agent
5. **GitHub or Bitbucket**: comment `@cursor` on a GitHub PR or issue, or `@build` on a Bitbucket PR, to kick off an agent
6. **Linear**: use the `@Build` command to kick off an agent
7. **API**: use the API to kick off an agent

## Notes

- Grok Build Cloud Agents are a different product from Claude Code on the web (skill `anthropic-claude-code-surfaces`) and OpenAI Codex cloud (skill `openai-codex`).
- Before anyone can start a cloud agent from a repository, a Grok Build account admin needs to connect source control for the account (GitHub Cloud and Enterprise Server, GitLab Cloud and Self-Hosted, Bitbucket Cloud, or Azure DevOps). To start without a repository, use Start from scratch (see [setup.md](./setup.md)).
- The native app is on the App Store and Google Play. On Android, you can also open cursor.com/agents in Chrome and tap **Install App** for a Progressive Web App (PWA).
- Formerly called Background Agents.
- Source text keeps the Cursor names and URLs (`@Cursor`, `cursor.com/agents`, `.cursor/*`) verbatim; no relationship to another product is stated here.

### Why use Cloud Agents

- Run as many agents as you want in parallel; they do not require your local machine to be connected to the internet.
- Built to be multiplayer: teammates can steer the same agent from Slack, Microsoft Teams, Jira, Linear, and GitHub.
- Each has its own VM, so it can build, test, and interact with the changed software, and use computers to control the desktop and browser.
- Support MCP servers for external tools and data sources.
- Multi-repo environments: one agent can inspect the full workspace, make coordinated changes, and open pull requests in the repos it changes.

### How it works

- **Repository provider connection**: agents clone your repo from GitHub, GitLab, Azure DevOps Services, or Bitbucket Cloud, work on a separate branch, then push changes to your repo for handoff. You need read-write privileges to your repo and any dependent repos or submodules.
- **Environments**: configure with agent-led setup, a saved snapshot, or a Dockerfile in `.cursor/environment.json`; Builds prepare each environment in the background. The dashboard shows which environment and Build an agent used, with environment details and version history. On the agent page, hover over the repository name at the top to inspect the environment used for that run.
- **Runtime and environment controls**: Grok Build manages VM provisioning, isolation, snapshots, startup, artifacts, and capacity. You can add secrets, restrict outbound domains, connect to private networks with Tailscale or a similar client, and use private connectivity for supported source control paths.
- **Models**: a curated selection of models; you can select the context window size for supported models.

### MCP support

Cloud agents can use MCP servers configured for your team. Add and manage MCP servers through the MCP dropdown in cursor.com/agents. Both HTTP and stdio transports are supported; OAuth is supported. Cloud Agents also include a built-in Grok Build Cloud MCP for run diagnostics (see [cloud-mcp.md](./cloud-mcp.md)). The MCP here is the Model Context Protocol as used by Grok Build; it is separate from MCP configuration in Claude Code (skills `anthropic-claude-code-*`), OpenAI Codex (`openai-codex`), and OpenCode (`opencode-usage`).

### Hooks support

Cloud agents run command-based hooks from `.cursor/hooks.json` in your repository. On Enterprise plans, they also run team hooks and enterprise-managed hooks. Supported hooks include tool and file hooks (`preToolUse`, `beforeShellExecution`, `afterFileEdit`), plus lifecycle hooks (`beforeSubmitPrompt`, `subagentStart` / `subagentStop`, `preCompact`, `afterAgentResponse` / `afterAgentThought`, and `stop`).

- Hooks do not run during early exploratory turns in a read-only environment; they start once the agent has a writable environment.
- Some hooks are IDE-specific (Tab hooks, `workspaceOpen`).
- User-level hooks from `~/.cursor/hooks.json` are not available since cloud VMs don't have access to your local home directory.
- These hooks are Grok Build hooks, not Claude Code hooks (skill `anthropic-claude-code-extend`) or Codex hooks (`openai-codex`).
- Full matrix: https://docs.grok.com/build/agents-window/hooks#cloud-agent-support

### Artifacts and remote desktop control

Cloud agents produce merge-ready PRs with artifacts to demo their changes: screenshots, videos, and logs. You can take control of the agent's remote desktop to test the software yourself without checking out the branch locally, then release control back to the agent. See [capabilities.md](./capabilities.md).

### Share agents with your team

Teammates can collaborate on Cloud Agents in multiplayer surfaces (Slack, Microsoft Teams, Jira) or open a shared agent URL to view its conversation, code changes, and artifacts.

- Agents started from multiplayer surfaces run under a team-owned service account by default, so personal secrets stay off the machine. Every message uses the sender's own MCP connections, approvals, PR and commit credit, and billing.
- Agents are visible to members of the Grok Build team they were started under. To view or follow up on a teammate's agent, connect your own source control account under https://grok.com/dashboard/integrations and make sure you have access to the repository the agent worked in. Team membership alone doesn't grant access.
- Who can send follow-up messages is controlled by team follow-ups (see [settings.md](./settings.md)).

### Billing

Cloud Agents use your plan's usage like other agent work, at the selected model's rate. On legacy request-based plans, they're priced at API rates plus the Max Mode upcharge against your included requests. A larger context window can increase token usage and costs. You'll be asked to set a spend limit when you first start using them.

### Troubleshooting

- **Agent runs are not starting**: ensure you're logged in and have connected your GitHub, GitLab, Azure DevOps, or Bitbucket account; check repository permissions; you need a plan that includes Cloud Agents (Premium and higher, Teams, Enterprise, or a legacy paid plan; Free and Plus don't include them).
- **My secrets aren't available**: add secrets in https://grok.com/dashboard/cloud-agents; secrets are workspace/team-scoped; secrets are injected when an agent starts, so start a new agent after adding them.
- **Can't find the Secrets tab**: ensure you have the necessary permissions.
- **Do snapshots copy .env.local files?** Snapshots save your base environment configuration. If you include `.env.local` files during snapshot creation, they will be saved; using the Secrets tab is the recommended approach.
- **A teammate can't open my agent**: the teammate must belong to the same Grok Build team, connect their own source control account under Integrations, and have access to the repository.
- **Slack integration not working**: verify that your workspace admin has installed the Grok Build Slack app and that you have the proper permissions.
- Source: https://docs.grok.com/build/agents-window/cloud-agent (retrieved 2026-12-24; product naming re-checked against the source 2026-12-10)

## Related

- [setup.md](./setup.md)
- [capabilities.md](./capabilities.md)
- [builds.md](./builds.md)
- [apps.md](./apps.md)
- [security-network.md](./security-network.md)
- [identity-oidc.md](./identity-oidc.md)
- [agent-metadata.md](./agent-metadata.md)
- [settings.md](./settings.md)
- [self-hosted.md](./self-hosted.md)
