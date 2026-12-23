# Self-hosted environments

| Name | Description | Path |
|------|-------------|------|
| Self-hosted environments | Runs Claude Code cloud sessions on infrastructure your… | [self-hosted-environments.md](./self-hosted-environments.md) |
| Customize sessions in self-hosted environments | Extension points on the runner host: wrapper scripts… | [self-hosted-environments-configuration.md](./self-hosted-environments-configuration.md) |
| Deploy self-hosted environments to production | Security hardening, network egress control, git… | [self-hosted-environments-deploy.md](./self-hosted-environments-deploy.md) |
| Verify session identity in self-hosted environments | How to cryptographically verify the CLAUDE_CODE_SESSION… | [self-hosted-environments-identity.md](./self-hosted-environments-identity.md) |
| Self-hosted environments quickstart | Sets up the smallest working self-hosted environment… | [self-hosted-environments-quickstart.md](./self-hosted-environments-quickstart.md) |
| Self-hosted environments reference | Complete flag/env-var/metric reference for the two… | [self-hosted-environments-reference.md](./self-hosted-environments-reference.md) |
| Test self-hosted environments end to end | CI smoke-test recipe: dispatch a session with the CLI… | [self-hosted-environments-testing.md](./self-hosted-environments-testing.md) |
| Self-hosted Agent Proxy | Public beta, Linux: how requests flow through the proxy, where credentials come from, and its limits. | [self-hosted-agent-proxy.md](./self-hosted-agent-proxy.md) |
| Set up the self-hosted Agent Proxy | Public beta, Linux: VM setup, CAs, Agent Proxy key, pointing runners at the proxy. | [self-hosted-agent-proxy-setup.md](./self-hosted-agent-proxy-setup.md) |
| Deploy behind the self-hosted Agent Proxy | Runner registration, traffic that skips the proxy, git and GitHub limits, Kubernetes pod. | [self-hosted-agent-proxy-deploy.md](./self-hosted-agent-proxy-deploy.md) |
| Self-hosted Agent Proxy credentials | Secret references, secrets file entries, cloud identity, blocking dangerous cloud calls. | [self-hosted-agent-proxy-credentials.md](./self-hosted-agent-proxy-credentials.md) |
| Agent Proxy request hooks and redaction | The `request` hook contract and header / query redaction. | [self-hosted-agent-proxy-hooks.md](./self-hosted-agent-proxy-hooks.md) |
| What the Agent Proxy sends to Anthropic | Data flow, request checks, API calls, relayed GitHub traffic. | [self-hosted-agent-proxy-data.md](./self-hosted-agent-proxy-data.md) |
| Self-hosted Agent Proxy reference | Environment variables, exit statuses, files, ports, default-allowed hosts. | [self-hosted-agent-proxy-reference.md](./self-hosted-agent-proxy-reference.md) |
| Update and troubleshoot the Agent Proxy | Updates, key rotation and leaks, health checks, common errors. | [self-hosted-agent-proxy-troubleshooting.md](./self-hosted-agent-proxy-troubleshooting.md) |
