# samples

| Name | Description | Path |
| --- | --- | --- |
| Headless Mode: Prompt, Pipe and Script | Run Gemini CLI once with `-p`, pipe data into it, and call it from a shell loop. | [headless-piping-and-scripts.md](./headless-piping-and-scripts.md) |
| Headless Mode: Extract Structured JSON | Get the model answer as JSON and parse the `response` field with `jq`. | [headless-json-output.md](./headless-json-output.md) |
| Smart Commit Shell Function | Wrap `git commit` in a shell function that asks Gemini CLI to write the message from the staged diff. | [smart-commit-shell-function.md](./smart-commit-shell-function.md) |
| GitHub Actions: Release an Extension | Build per-platform archives for a Gemini CLI extension and attach them to a GitHub Release on a version tag. | [github-actions-extension-release.md](./github-actions-extension-release.md) |
| MCP: GitHub Server via Docker | Connect the GitHub MCP server (Docker container) to Gemini CLI and use it in natural language. | [mcp-github-server-docker.md](./mcp-github-server-docker.md) |
| MCP: stdio, HTTP and Tool Filtering Configurations | Configure MCP servers by transport in `settings.json` or with `gemini mcp add`. | [mcp-transports-and-cli.md](./mcp-transports-and-cli.md) |
| Custom Commands (TOML) | Save reusable prompts as `/commands` with shell, file and argument injection. | [custom-command-toml.md](./custom-command-toml.md) |
| Build an Extension (MCP Server, Command, Context, Skill) | Scaffold an extension from the `mcp-server` template, link it locally, and add a custom command, `GEMINI.md` and an Agent Skill. | [extension-creation.md](./extension-creation.md) |
| Create an Agent Skill | Create a workspace Agent Skill with a bundled script and verify that Gemini CLI discovers it. | [agent-skill-creation.md](./agent-skill-creation.md) |
| Hooks: Block Secrets and Filter Tools | Register command hooks in `.gemini/settings.json` that deny writes containing secrets and narrow tool selection by intent. | [hooks-block-secrets.md](./hooks-block-secrets.md) |
| Policy Engine Rules (TOML) | Allow, ask or deny tool calls (shell commands, MCP servers, subagents) with TOML rules in `~/.gemini/policies/`. | [policy-engine-rules.md](./policy-engine-rules.md) |
| GEMINI.md Context Files | Give Gemini CLI persistent project instructions, split them with imports, and rename the context file. | [gemini-md-context.md](./gemini-md-context.md) |
| Sandbox with Docker | Run Gemini CLI tool execution inside a Docker (or Podman) container, with a custom image and extra mounts. | [sandbox-docker.md](./sandbox-docker.md) |
| Enterprise System Settings | Enforce a managed baseline with a system `settings.json`: sandbox, tool allowlist, MCP allowlist, telemetry and enforced auth. | [enterprise-system-settings.md](./enterprise-system-settings.md) |
