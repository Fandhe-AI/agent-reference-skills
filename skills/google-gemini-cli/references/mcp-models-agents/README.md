# mcp-models-agents

| Name | Description | Path |
| --- | --- | --- |
| MCP servers overview | An MCP server exposes tools and resources to Gemini CLI through the Model Context Protocol | [mcp-overview.md](./mcp-overview.md) |
| MCP server configuration | Configuring servers through mcpServers (per-server definitions) and mcp (global discovery rules) | [mcp-server-configuration.md](./mcp-server-configuration.md) |
| MCP OAuth and authentication | OAuth 2.0 for remote MCP servers over SSE or HTTP, plus Google credentials and service account impersonation | [mcp-oauth.md](./mcp-oauth.md) |
| MCP discovery and execution | How MCP tools are discovered at startup (connection, filtering, naming, schema sanitization) and executed | [mcp-discovery-execution.md](./mcp-discovery-execution.md) |
| MCP status and troubleshooting | Using /mcp to inspect server status and connection states, and to troubleshoot problems | [mcp-status-troubleshooting.md](./mcp-status-troubleshooting.md) |
| MCP rich content and server instructions | Multi-part tool return content (text, images, audio, resources) and server instructions appended to the system instructions | [mcp-rich-content.md](./mcp-rich-content.md) |
| MCP prompts as slash commands | MCP servers exposing predefined prompts that run as slash commands | [mcp-prompts.md](./mcp-prompts.md) |
| gemini mcp commands | Managing MCP server configurations from the shell with add, list, remove, enable, and disable | [mcp-cli-commands.md](./mcp-cli-commands.md) |
| MCP resource tools | Discovering and retrieving data from MCP resources, referenced with the @ syntax | [mcp-resources.md](./mcp-resources.md) |
| Model selection (`/model`) | The /model dialog for choosing Pro, Flash, or Auto (recommended) | [model-selection.md](./model-selection.md) |
| Model routing and fallback | Automatic fallback to another model when the selected one fails, enabled by default | [model-routing.md](./model-routing.md) |
| Model steering (experimental) | Real-time guidance to the model during task execution to correct course or skip steps | [model-steering.md](./model-steering.md) |
| Plan Mode | Read-only Plan Mode for researching, designing, and planning before any code is modified | [plan-mode.md](./plan-mode.md) |
| Plan Mode customization | Customizing Plan Mode with skills, policy rules, a plans directory, hooks, and automatic model routing | [plan-mode-customization.md](./plan-mode-customization.md) |
| Gemini CLI core | The packages/core backend that talks to the Gemini API, manages tools, and processes requests | [core-overview.md](./core-overview.md) |
| Subagents | Specialized agents within the session that handle complex tasks without cluttering the main context | [subagents.md](./subagents.md) |
| Browser agent | The browser_agent subagent that automates web browser tasks using the accessibility tree | [browser-agent.md](./browser-agent.md) |
| Remote subagents (A2A) | Delegating tasks to remote subagents over the Agent-to-Agent protocol, defined as Markdown with YAML frontmatter | [remote-agents.md](./remote-agents.md) |
| Remote agent authentication | The auth block for remote subagents: API key, HTTP, Google credentials, or OAuth 2.0 | [remote-agents-auth.md](./remote-agents-auth.md) |
| gemini gemma (automated local model routing) | Local Gemma 3 1B classifier that routes simple requests to Flash and complex ones to Pro (experimental) | [gemma-setup.md](./gemma-setup.md) |
| Manual local model routing setup (experimental) | Manual steps to serve a Gemma model through the LiteRT-LM runtime and enable it for routing | [local-model-routing.md](./local-model-routing.md) |
