# agent-sdk

| Name | Description | Path |
| --- | --- | --- |
| Agent SDK overview | Define, test, evaluate, and deploy agents as code, using the harness that powers Bugbot and Security Review | [overview.md](./overview.md) |
| Build a PR reviewer with Agent SDK | Quickstart commands to create and run an Agent SDK project, with the official PR reviewer code omitted and guidance for building it safely | [quickstart.md](./quickstart.md) |
| Build with a coding agent | Letting a coding agent in your checkout create, run, and check an Agent SDK project | [building-with-agents.md](./building-with-agents.md) |
| Deploy an Agent SDK project | Deploying a pushed Git ref on Grok Build-managed hosting or self-hosting it | [deployment.md](./deployment.md) |
| Evals | Sending fixed inputs to the real agent and checking which tools ran and what the answer looks like | [evals.md](./evals.md) |
| Hillclimbing | Improving an agent one measured change at a time against fixed inputs | [hillclimbing.md](./hillclimbing.md) |
| Fix common agent problems | Symptom-to-fix tables for serve, turns, HTTP errors, hosted deployments, and channels | [troubleshooting.md](./troubleshooting.md) |
| Agent SDK changelog | Release history of `@grok/agent-sdk` from 0.2.29 through 0.8.7 | [changelog.md](./changelog.md) |
| Access | Viewer, Editor, and Owner access levels for deployed agents | [reference-access.md](./reference-access.md) |
| Agent config | `defineAgent(config)` in `bot/agent.ts`: the model and local-run defaults for the root agent | [reference-agent-config.md](./reference-agent-config.md) |
| Artifacts | Durable outputs such as reviewed pull requests or reports that persist across sessions | [reference-artifacts.md](./reference-artifacts.md) |
| Channels | Connecting external surfaces to agent sessions through `bot/channels/<id>.ts` and the built-in HTTP channel | [reference-channels.md](./reference-channels.md) |
| Agent SDK CLI: MCP and channel helpers | `agent-sdk` commands for MCP connections and channel helpers (Slack, Teams, GitHub, GitLab, Bitbucket, PagerDuty) | [reference-cli-channels.md](./reference-cli-channels.md) |
| Agent SDK CLI: managed hosting and environment | `agent-sdk` hosting commands (`deploy`, `deployment`, `secret`), environment variables, and exit codes | [reference-cli-hosting.md](./reference-cli-hosting.md) |
| Agent SDK CLI | Development, session, eval, project, credential, and version commands of the `agent-sdk` CLI | [reference-cli.md](./reference-cli.md) |
| MCP connections | Giving the agent tools from MCP servers via `defineConnection` files under `bot/mcp-connections/` | [reference-connections.md](./reference-connections.md) |
| Egress IPs | Public IPv4 addresses that hosted agents connect out from, for allowlists | [reference-egress-ips.md](./reference-egress-ips.md) |
| Evals reference | Fixed cases that record whether turns, tools, events, and output meet a contract | [reference-evals.md](./reference-evals.md) |
| Extensions | Packaging tools, skills, and connections into a namespace through one mount file | [reference-extensions.md](./reference-extensions.md) |
| Hooks | Side effects run after selected session events; hooks cannot change the turn, prompt, or reply | [reference-hooks.md](./reference-hooks.md) |
| Hosted route results | Reading a hosted custom channel route's session events, status, reply, and token usage with the alias token | [reference-hosted-results.md](./reference-hosted-results.md) |
| HTTP API | HTTP routes served by an Agent SDK server: sessions, streaming, tools, discovery, artifacts, and channels | [reference-http-api.md](./reference-http-api.md) |
| Instructions | The always-on prompt for every turn, required for a root agent | [reference-instructions.md](./reference-instructions.md) |
| Limits | Default caps on Agent SDK deployments for every team | [reference-limits.md](./reference-limits.md) |
| Memory | A memory hook that appends one journal record per turn for the model to read | [reference-memory.md](./reference-memory.md) |
| Playground | The web playground served by `agent-sdk serve`, including per-agent paths on multi-agent servers | [reference-playground.md](./reference-playground.md) |
| Project layout | Where agent files live under `bot/` and how their paths determine how they load | [reference-project-layout.md](./reference-project-layout.md) |
| Schedules and reminders | Letting an agent act without an inbound message through schedules and reminders | [reference-schedules.md](./reference-schedules.md) |
| Sessions, events, and streaming | Session conversation, workspace, and append-only event record, including streaming | [reference-sessions.md](./reference-sessions.md) |
| Skills | On-demand `SKILL.md` procedures that the model loads only when a task calls for them | [reference-skills.md](./reference-skills.md) |
| Subagents | Specialist child agents under `bot/subagents/<id>/` that the model can delegate to mid-turn | [reference-subagents.md](./reference-subagents.md) |
| Tools | Typed actions the model can call, one per file in `bot/tools/`, run as server or agent tools | [reference-tools.md](./reference-tools.md) |
| Peer agents | Letting one agent ask an independent specialist agent for help, reached by deployment slug | [guide-agent-to-agent.md](./guide-agent-to-agent.md) |
| Bitbucket agents | Agents that wake on Bitbucket pull request, comment, and push events and write results back | [guide-bitbucket.md](./guide-bitbucket.md) |
| Cloud Agents | Handing coding work from an Agent SDK agent to Grok Build cloud agents via the `cursor-cloud-agents` extension | [guide-cloud-agents.md](./guide-cloud-agents.md) |
| Convert a Grok Build automation | Converting a dashboard Automation into an Agent SDK project to edit, test, and deploy as code | [guide-convert-automation.md](./guide-convert-automation.md) |
| GitHub agents | Agents that wake from repo events, read PR and CI state, and write back reviews, comments, checks, or pushes | [guide-github.md](./guide-github.md) |
| GitLab agents | Agents that wake on merge request, note, and pipeline events from GitLab.com or self-managed servers | [guide-gitlab.md](./guide-gitlab.md) |
| Self-improvement | Turning an agent's request to change how it works into a pull request against its own source | [guide-improve.md](./guide-improve.md) |
| Use Jev in review tools | Using Jev to return a typed choice, score, or probability in review workflows | [guide-jev.md](./guide-jev.md) |
| Linear agents | Agents that wake when someone creates a Linear issue, one session per issue | [guide-linear.md](./guide-linear.md) |
| Connect a private MCP server with OAuth | Authorizing a remote MCP server from the machine running the agent with host MCP OAuth | [guide-mcp-oauth.md](./guide-mcp-oauth.md) |
| Origin agents | Agents that work with Grok Build Origin repositories and pull requests | [guide-origin.md](./guide-origin.md) |
| Migrate an early-alpha project to architecture v2 | Migration steps for Agent SDK projects deployed on architecture v1 during the early alpha | [guide-migrate.md](./guide-migrate.md) |
| OpenTelemetry | Sending traces, metrics, and logs to an OTLP collector through `OTEL_*` variables | [guide-opentelemetry.md](./guide-opentelemetry.md) |
| PagerDuty agents | Agents that wake on PagerDuty incidents and write investigation results back to the incident | [guide-pagerduty.md](./guide-pagerduty.md) |
| Run MCP connectors as the signed-in user | Setting `credentials: "individual"` so connectors run as the person who started the turn | [guide-per-user-connections.md](./guide-per-user-connections.md) |
| Slack agents | Agents that wake on mentions, DMs, or channel posts and keep the conversation in one thread | [guide-slack.md](./guide-slack.md) |
| Microsoft Teams agents | Agents that wake on @mentions, personal chats, or channel posts and answer in the same reply chain | [guide-teams.md](./guide-teams.md) |
| Webhook agents | Custom channels that turn events from other systems into agent conversations and reply through the source | [guide-webhooks.md](./guide-webhooks.md) |
| Authenticate deployed agents with OIDC | Minting short-lived OIDC JWTs to exchange for cloud credentials without static keys in secrets | [guide-workload-identity.md](./guide-workload-identity.md) |
| Review pull requests with owners policies | Template that risk-tiers pull requests, requests owners as reviewers, and approves what policy allows | [template-agentic-owners.md](./template-agentic-owners.md) |
| Review and triage templates | Single-turn templates for a diff review comment and a triage comment on an existing ticket | [template-reviews.md](./template-reviews.md) |
