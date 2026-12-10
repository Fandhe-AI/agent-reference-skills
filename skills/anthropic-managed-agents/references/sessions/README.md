# Sessions

Claude Managed Agents のセッション運用ガイド。Agent SDK の sessions は anthropic-agent-sdk、Claude Code のセッションは anthropic-claude-code を参照。skills / tools / mcp-connector ページは Managed Agents からの利用方法で、API 本体は anthropic-api-tools-mcp を参照。

| Name | Description | Path |
|------|-------------|------|
| Session budgets | Optional hard spend ceiling set when creating a session, enforced at public list rates. | [budgets.md](./budgets.md) |
| Adding files | Upload files via the Files API and mount them in a session's sandbox for the agent to read and process. | [files.md](./files.md) |
| Accessing GitHub | Mount a GitHub repository into the session sandbox and connect to the GitHub MCP server for cloning, reading, and creating pull requests. | [github.md](./github.md) |
| MCP connector | Connect Model Context Protocol (MCP) servers to a Managed Agents agent, giving it access to external tools, data sources, and services. | [mcp-connector.md](./mcp-connector.md) |
| Using agent memory | Memory stores give agents persistent memory across sessions: a workspace-scoped collection of text documents, mounted as a directory in the sandbox, that the agent reads/writes with normal file tools. | [memory.md](./memory.md) |
| Permission policies | Control whether server-executed tools (built-in agent toolset and MCP toolset) run automatically or wait for approval. | [permission-policies.md](./permission-policies.md) |
| Reference | Event types, self-hosted worker CLI flags, supported MCP server types, rate limits, and branding guidelines for Claude Managed Agents. | [reference.md](./reference.md) |
| Inspect sessions and track usage | Inspect a session in the Claude Console session viewer, read its token usage and list cost, and debug unexpected agent behavior. | [session-observability.md](./session-observability.md) |
| Session operations | Retrieve, list, update, archive, and delete Claude Managed Agents sessions once they exist. | [session-operations.md](./session-operations.md) |
| Start a session | A session is an agent instance within an environment. | [sessions.md](./sessions.md) |
| Skills | Reusable, filesystem-based resources that give an agent domain-specific expertise. | [skills.md](./skills.md) |
| Restrict web search and web fetch domains | Control which sites an agent's `web_search` and `web_fetch` tools can reach, cap fetched content, and localize search results. | [tools-web-restrictions.md](./tools-web-restrictions.md) |
| Tools | Built-in tools Claude uses autonomously within a session, plus custom user-defined tools your application executes and returns results for. | [tools.md](./tools.md) |
| Errors in sessions with async tools | Errors that the API returns or reports for a session with async tools, with the fix and cause of each. | [async-tools-errors.md](./async-tools-errors.md) |
| Async tools with other session features | How other Managed Agents features work in a session with async tools, and which rules apply. | [async-tools-features.md](./async-tools-features.md) |
| Manage a session with async tools | Tasks that come up in a session with async tools while the agent's scripts and tool calls are open: sending a message, getting a report, ending a call or script early, interrupting | [async-tools-manage.md](./async-tools-manage.md) |
| Script and thread rules for async tools | Rules for scripts, their calls, and threads in a session with async tools: how scripts run, shell behavior, when a thread goes idle, how the server closes calls, and what each stop | [async-tools-rules.md](./async-tools-rules.md) |
| Run a session with async tools | Turn on async tools when you create a session, then answer each tool call when its event arrives. | [async-tools-run.md](./async-tools-run.md) |
| Use async tools safely | How to keep a risky step from running before its approval in a session with async tools, where a call that waits on you does not stop the agent's other work. | [async-tools-safety.md](./async-tools-safety.md) |
| Build a client for async tools | Tutorial that builds one complete client for a session with async tools: it runs a slow custom tool (`deploy`) in the background, messages the agent while the tool runs, and detect | [async-tools-tutorial.md](./async-tools-tutorial.md) |
| Async tools in Claude Managed Agents | Lets the agent keep working and respond to your messages while its tool calls run. | [async-tools.md](./async-tools.md) |
