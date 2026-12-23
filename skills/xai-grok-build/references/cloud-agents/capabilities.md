---
source: https://docs.grok.com/build/agents-window/cloud-agent/capabilities
---

# Cloud Agent capabilities

Computer use, demos and artifacts, remote desktop control, MCP tools, CI auto-fix, and the local OIDC / metadata socket available to Cloud Agents.

## Signature / Usage

Comment on a Cloud Agent PR to toggle automatic CI fixing:

```text
@cursor autofix off
@cursor autofix on
```

Ask a cloud agent to fix CI failures on your own PR by tagging it:

```text
@cursor please fix the CI failures
@cursor fix the CI lint check failure
```

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/capabilities (retrieved 2026-12-24)
- Grok Build Cloud Agents, not Claude Code on the web (skill `anthropic-claude-code-surfaces`) or OpenAI Codex cloud (`openai-codex`). The MCP behaviour here is Grok Build's; it differs from MCP in Claude Code (skills `anthropic-claude-code-*`), Codex (`openai-codex`), and OpenCode (`opencode-usage`).
- Event subscriptions are documented in [subscriptions.md](./subscriptions.md); the built-in Cloud MCP in [cloud-mcp.md](./cloud-mcp.md).

### Computer use

Each cloud agent runs in its own isolated VM with a full desktop environment. Agents can use a mouse and keyboard to control the desktop and browser: start dev servers, open the app in a browser, click through UI flows, and verify their changes before pushing a PR. A subagent runs on its parent's computer unless placed on a machine of its own (such as a cloud subagent on its own VM); sharing the computer means sharing the screen, mouse, and keyboard. On Self-Hosted Machines, start the worker with `--computer-use` to let the agent drive that machine's desktop (macOS and x64 Windows workers use the Cursor Computer Use helper app; Linux workers use an X11 display). See [self-hosted-computer-use.md](./self-hosted-computer-use.md).

### Demos and artifacts

Agents create artifacts such as screenshots, videos, and log references to demonstrate their work, attached to the PR. To embed artifacts directly into GitHub pull request descriptions, enable the **Post artifacts to GitHub** setting in https://grok.com/dashboard/cloud-agents/preferences. GitHub's image proxy requires public URLs, so artifacts in PR descriptions use long, unguessable URLs viewable without authentication.

### Remote desktop control

You can take control of the agent's remote desktop to interact with the software the agent is building, and hand control back at any time. This lets you test changes directly in the agent's VM without checking out the branch locally.

### MCP tools

Cloud agents can use MCP servers configured for your team. Add and enable personal MCP servers through the MCP dropdown in cursor.com/agents. Team admins configure shared servers under **Dashboard -> Plugins & MCPs**. Admins can link shared Team MCP servers to the Default team marketplace. OAuth is per-user, including for MCP servers shared at the team level.

- Custom MCP servers use **HTTP** or **stdio** transport. SSE and `mcp-remote` are not supported.
- MCP configurations are encrypted at rest. Redacted and unreadable after saving: `env` (stdio environment variables), `headers` (HTTP request headers), `CLIENT_SECRET` (OAuth client secret for HTTP servers).
- **HTTP (recommended)**: server configurations are never present in the cloud agent's VM; tool calls are proxied through the backend.
- **Stdio**: servers run inside the cloud agent's VM, so the agent has access to the server's configuration and environment variables. Grok Build can't verify a stdio server will run until a cloud agent launches.

### Fixing CI failures

Cloud Agents automatically try to fix CI failures in PRs they create (GitHub Actions only). They skip automatic CI follow-ups if:

- You've pushed a new commit to the branch (no auto-fix on human commits).
- You've sent a follow-up message to the agent.
- The same check is already failing on the base commit of the PR.
- The PR has already had 10 CI-failure follow-ups.

To disable on all your personal Cloud Agents, go to Grok Dashboard → Cloud Agents → My Settings and disable "Automatically fix CI Failures". Available on Teams and Enterprise plans; on other plans, ask the cloud agent to monitor and fix CI failures on the PR.

### OIDC identity tokens and agent metadata

Managed Cloud Agent VMs can mint short-lived OIDC JWTs from a local socket (see [identity-oidc.md](./identity-oidc.md)). The same socket serves agent metadata (see [agent-metadata.md](./agent-metadata.md)).

## Related

- [cloud-mcp.md](./cloud-mcp.md)
- [subscriptions.md](./subscriptions.md)
- [overview.md](./overview.md)
- [builds.md](./builds.md)
