# cloud-agents

| Name | Description | Path |
| --- | --- | --- |
| Cloud Agents overview | Cloud agents running in isolated VMs with full development environments, and how to access, share, and pay for them | [overview.md](./overview.md) |
| Cloud environment setup | Environment options, dependencies, Dockerfiles, and install and start scripts for Cloud Agents | [setup.md](./setup.md) |
| Configuration in code | Committing `.cursor/environment.json` to keep an environment's base image and scripts in the repository | [configuration-in-code.md](./configuration-in-code.md) |
| Environment variables, secrets, and AWS IAM roles | Secret types exposed as environment variables and AWS IAM role trust policies | [setup-secrets-iam.md](./setup-secrets-iam.md) |
| Running Docker, Tailscale, and Cloudflare Tunnel in Cloud Agents | Recipes for Docker workflows and private-network access inside Cloud Agent VMs | [setup-network-recipes.md](./setup-network-recipes.md) |
| Cloud Agent capabilities | Computer use, demos and artifacts, remote desktop control, MCP tools, and CI auto-fix | [capabilities.md](./capabilities.md) |
| Grok Build Cloud MCP | A built-in diagnostics MCP server for inspecting the current run, related runs, transcripts, and logs | [cloud-mcp.md](./cloud-mcp.md) |
| Subscriptions | Letting a cloud agent wait for events such as CI results, review comments, or timers and resume | [subscriptions.md](./subscriptions.md) |
| Cloud Agents settings | Team settings for environments, defaults, network and security, and follow-ups in the dashboard | [settings.md](./settings.md) |
| Cloud Agent best practices | Recommendations for more reliable Cloud Agent runs | [best-practices.md](./best-practices.md) |
| Apps | Building web apps (dashboards, portals, microsites) with Cloud Agents, and calling them with `x-cursor-app-token` | [apps.md](./apps.md) |
| Cloud Agent builds | Background Builds that prepare pre-built environment snapshots for each agent | [builds.md](./builds.md) |
| Access other repositories | Letting Cloud Agents and Projects reach repositories and environments beyond their own | [repo-access.md](./repo-access.md) |
| Automations | Scheduled and event-triggered Automations that run cloud agents in the background | [automations.md](./automations.md) |
| Automation triggers | Trigger types and webhooks that decide when an automation runs, and fire when any trigger matches | [automations-triggers.md](./automations-triggers.md) |
| OIDC tokens | Minting short-lived OIDC JWTs from the agent's machine to assume cloud roles without stored credentials | [identity-oidc.md](./identity-oidc.md) |
| Agent metadata | Reading key-value run metadata from inside the VM through a Unix socket | [agent-metadata.md](./agent-metadata.md) |
| Grok Build for iOS and Android | Using the native app on iPhone, iPad, and Android to start, follow, and review cloud and local agents | [mobile.md](./mobile.md) |
| Private connectivity | Reaching systems not on the public internet through AWS PrivateLink or Cloudflare Tunnel | [private-connectivity.md](./private-connectivity.md) |
| Secrets and network | Secret types, signed commits, data retention, and network access controls for Cloud Agents | [security-network.md](./security-network.md) |
| Egress IP ranges | The IP address ranges Cloud Agents connect from to external services | [egress-ip-ranges.md](./egress-ip-ranges.md) |
| Cloud Agents security overview | Run lifecycle, isolation, encryption, data handling, and the controls at each stage of a run | [security.md](./security.md) |
| Self-hosted machines | Moving Cloud Agent tool execution to machines you manage, while Grok Build runs the agent loop | [self-hosted.md](./self-hosted.md) |
| Choose where Cloud Agents run | Choosing between managed cloud VMs and Self-Hosted Machines | [self-hosted-choose-runtime.md](./self-hosted-choose-runtime.md) |
| Self-hosted integrations | Running pool workers on infrastructure partner platforms or from reference templates | [self-hosted-integrations.md](./self-hosted-integrations.md) |
| My machines | Running Cloud Agent tool calls on a personal machine with no inbound ports | [self-hosted-my-machines.md](./self-hosted-my-machines.md) |
| Worker command reference | The `cursor-agent worker` flags, environment variables, and outbound connection behavior | [self-hosted-worker-reference.md](./self-hosted-worker-reference.md) |
| Computer use and desktop sharing | Computer use on self-hosted workers and sharing a Linux agent desktop with authorized viewers | [self-hosted-computer-use.md](./self-hosted-computer-use.md) |
| Deploy pools on Kubernetes (operator, deprecated) | The deprecated Kubernetes operator that manages `WorkerDeployment` resources for pool workers | [self-hosted-kubernetes.md](./self-hosted-kubernetes.md) |
| Pools | Named routing targets that connect requests with self-hosted workers | [self-hosted-pool.md](./self-hosted-pool.md) |
| Pool worker hooks, labels, MCP servers, and home folder config | How pool workers load hooks, routing labels, MCP servers, and config from the home folder | [self-hosted-pool-config.md](./self-hosted-pool-config.md) |
| Worker controller | Starting workers with the `--spawn` and `--warm-idle` controller, plus session and identity tokens | [self-hosted-worker-controller.md](./self-hosted-worker-controller.md) |
| Pool operations: networking, monitoring, security, FAQ | Outbound hosts, artifact handling, worker metrics, the security model, and pool FAQ | [self-hosted-pool-ops.md](./self-hosted-pool-ops.md) |
| Cloud Agents API: agents, runs, and streams | The v1 API for creating agents, sending follow-ups or steers, streaming runs, and getting usage | [api-endpoints-agents-runs.md](./api-endpoints-agents-runs.md) |
| Cloud Agents API: artifacts and agent lifecycle | Listing and downloading artifacts, and archiving, unarchiving, or deleting agents | [api-endpoints-artifacts-lifecycle.md](./api-endpoints-artifacts-lifecycle.md) |
| Cloud Agents API: projects | Creating, reading, updating, and archiving Projects (beta) | [api-endpoints-projects.md](./api-endpoints-projects.md) |
| Cloud Agents API: environments and builds | Scripting saved environments, their history, and their Builds | [api-endpoints-environments.md](./api-endpoints-environments.md) |
| Cloud Agents API: secrets | Environment, team, and personal secret endpoints; responses never include values | [api-endpoints-secrets.md](./api-endpoints-secrets.md) |
| Cloud Agents API: workers, pools, and claims | Monitoring workers, registering pools, and claiming and releasing pool requests | [api-endpoints-workers-pools.md](./api-endpoints-workers-pools.md) |
| Cloud Agents API: automations and worker tokens | Listing and getting automations, changing an automation's model, and minting worker tokens | [api-endpoints-automations.md](./api-endpoints-automations.md) |
| Cloud Agents API: metadata endpoints | Endpoints for API key info, available models, and GitHub repositories | [api-endpoints-metadata.md](./api-endpoints-metadata.md) |
| Webhooks (Cloud Agents API v0) | Status-change webhooks for v0 agents and their signature verification | [api-webhooks.md](./api-webhooks.md) |
| Cloud Agents API v0 (legacy) | The legacy v0 REST surface for launching and managing cloud agents during the migration window | [api-v0.md](./api-v0.md) |
| Team and organization base configuration | A shared Base install script that a team or organization sets once for all its environments | [base-configuration.md](./base-configuration.md) |
| Incremental builds | Builds that restore from an earlier successful Build and rerun only install, with the full build interval and the rules for when a full Build runs | [builds-incremental.md](./builds-incremental.md) |
| HTTP secrets | Credentials kept off the Cloud Agent VM and injected by the egress proxy for one exact host | [http-secrets.md](./http-secrets.md) |
| Windows Cloud Agents | Cloud Agents on Windows VMs, the platform and shell settings, scripts, builds, and feature support | [windows.md](./windows.md) |
| Docker image setup | Defining a Cloud Agent environment with a Dockerfile | [docker-image.md](./docker-image.md) |
| macOS Cloud Agents | Cloud Agents on macOS VMs: setup, tools and limits | [macos.md](./macos.md) |
| Mobile development | Building and testing mobile apps in Cloud Agents | [mobile-development.md](./mobile-development.md) |
| Nested virtualization | Running nested VMs inside Cloud Agents | [nested-virtualization.md](./nested-virtualization.md) |
| VPN | Connecting Cloud Agent VMs to a VPN | [vpn.md](./vpn.md) |
