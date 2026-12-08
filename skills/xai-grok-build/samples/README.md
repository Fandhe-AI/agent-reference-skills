# samples

| Name | Description | Path |
| --- | --- | --- |
| Terminal UI headless scripting (grok -p) | Run the Grok Build Terminal UI agent non-interactively with `grok -p` for scripts, bots, and CI. | [tui-headless-scripting.md](./tui-headless-scripting.md) |
| ACP client over stdio (grok agent stdio) | Drive Grok as an ACP agent over JSON-RPC on stdin/stdout from your own Node.js code. | [acp-client.md](./acp-client.md) |
| Terminal UI MCP servers (grok mcp / config.toml) | Add stdio and remote MCP servers to the Terminal UI with `grok mcp add` or by declaring them in `~/.grok/config.toml`. | [config-toml-mcp-servers.md](./config-toml-mcp-servers.md) |
| Terminal UI sandbox profile and permission rules | Limit what an approved tool call can do with a sandbox profile, and decide which tool calls may run with permission rules. | [sandbox-permissions-config.md](./sandbox-permissions-config.md) |
| Terminal UI hooks configuration | Block or observe lifecycle events with a hook JSON file in `~/.grok/hooks/` or `<project>/.grok/hooks/`. | [tui-hooks-config.md](./tui-hooks-config.md) |
| Terminal UI project rules (AGENTS.md) | Give Grok per-directory conventions with `AGENTS.md`, add per-session rules, and verify what was loaded. | [tui-project-rules.md](./tui-project-rules.md) |
| Terminal UI worktrees and plan mode | Run parallel agents in isolated git worktrees and plan before editing. | [tui-worktrees-and-plan-mode.md](./tui-worktrees-and-plan-mode.md) |
| Agents Window worktree setup (.cursor/worktrees.json) | Customize how a new Agents Window worktree is prepared with `.cursor/worktrees.json`. | [agents-window-worktree-setup.md](./agents-window-worktree-setup.md) |
| Agents Window custom subagent file | Define a custom subagent as a markdown file with YAML frontmatter in `.cursor/agents/`. | [agents-window-custom-subagent.md](./agents-window-custom-subagent.md) |
| Agents Window skill folder and SKILL.md | Create an Agent Skills folder with a `SKILL.md` file for the Agents Window. | [agents-window-skill-folder.md](./agents-window-skill-folder.md) |
| Cloud Agents API create agent and run | Create a Cloud Agent with its first run, then read the run and stream its events (Cloud Agents API v1, public beta). | [cloud-agents-api-create-run.md](./cloud-agents-api-create-run.md) |
| Cloud Agents webhook verification (v0 API) | Verify the HMAC-SHA256 signature of a Cloud Agents `statusChange` webhook and read its payload. | [cloud-agents-webhooks.md](./cloud-agents-webhooks.md) |
| Self-hosted worker pool | Run a pool worker with a service account API key so Cloud Agents execute tools inside your infrastructure, then target the pool from the API. | [self-hosted-worker-pool.md](./self-hosted-worker-pool.md) |
| Bugbot repository config file | Configure Bugbot per repository with `.cursor/config/bugbot.yaml` and trigger a review through the API. | [bugbot-repo-config.md](./bugbot-repo-config.md) |
| Bugbot project rules (.cursor/BUGBOT.md) | Guide Bugbot reviews with nested `.cursor/BUGBOT.md` files that link to per-area rule files. | [bugbot-rules-files.md](./bugbot-rules-files.md) |
| Agent SDK GitHub channel | Wake an Agent SDK agent from GitHub pull request events and test the channel with replayed events. | [agent-sdk-github-channel.md](./agent-sdk-github-channel.md) |
| Agent SDK evals | Lock an agent's tool decisions into regression checks with `defineEval` and run them locally or in CI. | [agent-sdk-evals.md](./agent-sdk-evals.md) |
| Grok Build TypeScript SDK create agent and stream events | Create a local or cloud agent with `@cursor/sdk`, send a prompt, and stream its events. | [grok-build-sdk-create-agent-stream.md](./grok-build-sdk-create-agent-stream.md) |
| Origin CLI pull requests | Open, inspect, review, and merge pull requests in Origin from the `origin pr` commands. | [origin-cli-pull-requests.md](./origin-cli-pull-requests.md) |
| Admin API usage events query | Query team usage events with filtering and pagination from `POST /teams/filtered-usage-events`. | [admin-api-usage-events.md](./admin-api-usage-events.md) |
