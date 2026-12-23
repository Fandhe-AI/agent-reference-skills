# Self-hosted Claude Managed Agents

サービス全体を自前インフラで運用する self-hosted Claude Managed Agents（サーバー + サンドボックス）。Anthropic がサービスを運用しワーカーのみ自前で動かす self-hosted sandboxes（`self_hosted` environment）は environments カテゴリを参照。

| Name | Description | Path |
|------|-------------|------|
| Agent identity and credentials | How a self-hosted server lets outside systems trust an agent (short-lived signed JWT) and where it keeps credentials. | [agent-identity.md](./agent-identity.md) |
| Call the API on a self-hosted server | Point the official SDK, cURL, or the `ant` CLI at your self-hosted server, start a session, and read the reply. | [call-the-api.md](./call-the-api.md) |
| Self-hosted configuration reference | Every server setting with its environment variable, default, and purpose (YAML file plus environment credentials). | [configuration-reference.md](./configuration-reference.md) |
| Use the console on your server | The web console served at the same address as the API: agents, sessions, environments, vaults, memory stores, skills. | [console.md](./console.md) |
| Data and access in self-hosted Claude Managed Agents | What leaves your network, where logs / traces / metrics go, data retention, access, and tenant separation. | [data-and-access.md](./data-and-access.md) |
| Differences from the hosted service | Features only self-hosted has, hosted features it lacks, behavior differences, and settings required first. | [differences.md](./differences.md) |
| Inference provider | Send model calls to Amazon Bedrock, Claude Models on Google Cloud, Microsoft Foundry, or your own model gateway. | [inference-provider.md](./inference-provider.md) |
| Deploy on Kubernetes | Install the server and its sandboxes with the two Helm charts, then run a first session in a sandbox pod. | [kubernetes.md](./kubernetes.md) |
| Self-hosted Claude Managed Agents | Run the whole Managed Agents service and its sandboxes on your own infrastructure; who hosts each part and where to start. | [overview.md](./overview.md) |
| Get started with self-hosted Claude Managed Agents | Start the server on one machine with Docker Compose and chat with an agent from your terminal. | [quickstart.md](./quickstart.md) |
| Single sign-on | Authenticate callers with OpenID Connect tokens; the server maps token groups to roles. | [single-sign-on.md](./single-sign-on.md) |
| Upgrade self-hosted Claude Managed Agents | Upgrade on Kubernetes or Docker Compose to 0.20.0 and back up the database. | [upgrade.md](./upgrade.md) |
| Set up Keycloak for workload authorization grants | Use a Keycloak realm as the authorization server for grants signed by a self-hosted Claude Managed Agents deployment. | [accept-workload-authorization-grants-keycloak.md](./accept-workload-authorization-grants-keycloak.md) |
| Accept workload authorization grants (self-hosted) | Set up your OAuth authorization server and MCP server for the workload authorization grants that a self-hosted Claude Managed Agents deployment trades for access tokens. | [accept-workload-authorization-grants.md](./accept-workload-authorization-grants.md) |
| Email | Connect your self-hosted Claude Managed Agents server to an SMTP server so that it can send risk detection alerts and tell you when it pauses an agent. | [email.md](./email.md) |
| Keep a pause through a database restore | A database restore undoes each pause, forced stop, archive, and delete that came after the backup. | [keep-a-pause-through-a-database-restore.md](./keep-a-pause-through-a-database-restore.md) |
| Pause an agent on your server | On a self-hosted Claude Managed Agents server, a pause interrupts the agent's running sessions and refuses new work until you unpause it. | [pause-an-agent.md](./pause-an-agent.md) |
| Investigate a flagged agent | When risk detection flags an agent, read the finding, check its evidence, pause the agent, and apply the recommended fix. | [risk-detection-investigate-a-flagged-agent.md](./risk-detection-investigate-a-flagged-agent.md) |
| Risk detection pricing | How risk detection is billed, which sessions a check reviews, and what limits its spend. | [risk-detection-pricing.md](./risk-detection-pricing.md) |
| Risk detection settings, results, and limits | Settings, roles, results, and limits of risk detection. | [risk-detection-settings-and-limits.md](./risk-detection-settings-and-limits.md) |
| Turn on risk detection for your agents | Choose the agents that risk detection reviews, run your first check, see the results, and turn on automatic pause. | [risk-detection-setup.md](./risk-detection-setup.md) |
| Risk detection troubleshooting | What the console, the emails, and the server log show when risk detection doesn't work, and how to fix it. | [risk-detection-troubleshooting.md](./risk-detection-troubleshooting.md) |
| Risk detection | Risk detection tells you when an agent on your self-hosted Claude Managed Agents server does something risky. | [risk-detection.md](./risk-detection.md) |
| Stop a sandbox on your server | Stop a sandbox by hand on a self-hosted server when you suspect it is compromised and its code could freeze its worker. | [stop-a-sandbox.md](./stop-a-sandbox.md) |
| Workload authorization grants (self-hosted) | Workload authorization grants (WAG) in self-hosted Managed Agents: your server signs a short-lived JWT identifying the agent, not a user. | [workload-authorization-grants.md](./workload-authorization-grants.md) |
| Dynamic workflows on your server | Limit, end, or turn off the workflow runs that your server executes. | [dynamic-workflows.md](./dynamic-workflows.md) |
| Files and sandbox files | Turn on the Files API, move files in and out of sandboxes, and the 1-hour sandbox limit. | [files.md](./files.md) |
| Git repositories | Allow Git hosts and push branches so sessions can clone and push. | [git-repositories.md](./git-repositories.md) |
| MCP servers | Allowlist MCP server hosts, private addresses, and OAuth credentials. | [mcp-servers.md](./mcp-servers.md) |
| Web tools | Turn on web_search and web_fetch and limit domains. | [web-tools.md](./web-tools.md) |
| Scheduled deployments on your server | Run agents on a cron schedule, with self-hosted limits. | [scheduled-deployments.md](./scheduled-deployments.md) |
| Restore a backup | Load a backup into a second database, swap, and clean up after a rollback. | [restore-a-backup.md](./restore-a-backup.md) |
| Roll back an upgrade | Redeploy the old release or restore the backup. | [roll-back.md](./roll-back.md) |
| Troubleshooting | Logs and fixes for upgrades, sessions, tools, and model gateways. | [troubleshooting.md](./troubleshooting.md) |
| Upgrade special cases | Extra upgrade steps for customized deployments and older releases. | [upgrade-special-cases.md](./upgrade-special-cases.md) |
