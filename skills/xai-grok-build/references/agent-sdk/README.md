# agent-sdk

| Name | Description | Path |
| --- | --- | --- |
| Agent SDK overview | Define, test, evaluate, and deploy agents as code, using the harness that powers Bugbot and Security Review | [overview.md](./overview.md) |
| Build with a coding agent | Letting a coding agent in your checkout create, run, and check an Agent SDK project | [building-with-agents.md](./building-with-agents.md) |
| Deploy an Agent SDK project | Deploying a pushed Git ref on Grok Build-managed hosting or self-hosting it | [deployment.md](./deployment.md) |
| Evals | Sending fixed inputs to the real agent and checking which tools ran and what the answer looks like | [evals.md](./evals.md) |
| Hillclimbing | Improving an agent one measured change at a time against fixed inputs | [hillclimbing.md](./hillclimbing.md) |
| Agent SDK changelog | Release history of `@grok/agent-sdk` from 0.2.29 through 0.7.2 | [changelog.md](./changelog.md) |
| Peer agents | Letting one agent ask an independent specialist agent for help, reached by deployment slug | [guide-agent-to-agent.md](./guide-agent-to-agent.md) |
| Bitbucket agents | Agents that wake on Bitbucket pull request, comment, and push events and write results back | [guide-bitbucket.md](./guide-bitbucket.md) |
| Cloud Agents | Handing coding work from an Agent SDK agent to Grok Build cloud agents via the `cursor-cloud-agents` extension | [guide-cloud-agents.md](./guide-cloud-agents.md) |
| Convert a Grok Build automation | Converting a dashboard Automation into an Agent SDK project to edit, test, and deploy as code | [guide-convert-automation.md](./guide-convert-automation.md) |
| GitHub agents | Agents that wake from repo events, read PR and CI state, and write back reviews, comments, checks, or pushes | [guide-github.md](./guide-github.md) |
| GitLab agents | Agents that wake on merge request, note, and pipeline events from GitLab.com or self-managed servers | [guide-gitlab.md](./guide-gitlab.md) |
| Self-improvement | Turning an agent's request to change how it works into a pull request against its own source | [guide-improve.md](./guide-improve.md) |
| Use Jev in review tools | Using Jev to return a typed choice, score, or probability in review workflows | [guide-jev.md](./guide-jev.md) |
| Connect a private MCP server with OAuth | Authorizing a remote MCP server from the machine running the agent with host MCP OAuth | [guide-mcp-oauth.md](./guide-mcp-oauth.md) |
| Migrate an early-alpha project to architecture v2 | Migration steps for Agent SDK projects deployed on architecture v1 during the early alpha | [guide-migrate.md](./guide-migrate.md) |
| OpenTelemetry | Sending traces, metrics, and logs to an OTLP collector through `OTEL_*` variables | [guide-opentelemetry.md](./guide-opentelemetry.md) |
| PagerDuty agents | Agents that wake on PagerDuty incidents and write investigation results back to the incident | [guide-pagerduty.md](./guide-pagerduty.md) |
| Run MCP connectors as the signed-in user | Setting `credentials: "individual"` so connectors run as the person who started the turn | [guide-per-user-connections.md](./guide-per-user-connections.md) |
| Slack agents | Agents that wake on mentions, DMs, or channel posts and keep the conversation in one thread | [guide-slack.md](./guide-slack.md) |
| Microsoft Teams agents | Agents that wake on @mentions, personal chats, or channel posts and answer in the same reply chain | [guide-teams.md](./guide-teams.md) |
| Webhook agents | Custom channels that turn events from other systems into agent conversations and reply through the source | [guide-webhooks.md](./guide-webhooks.md) |
| Authenticate deployed agents with OIDC | Minting short-lived OIDC JWTs to exchange for cloud credentials without static keys in secrets | [guide-workload-identity.md](./guide-workload-identity.md) |
