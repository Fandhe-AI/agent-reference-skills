<!-- source: https://platform.claude.com/docs/en/managed-agents/overview / last verified: 2026-11-14 (supported models updated 2026-12-23) -->

# Claude Managed Agents overview

Pre-built, configurable agent harness that runs in Anthropic-managed infrastructure. Best for long-running, asynchronous agentic tasks — Claude reads files, runs commands, browses the web, and runs code securely without you building your own agent loop, sandbox, or tool execution layer.

## Messages API vs Claude Managed Agents

| | Messages API | Claude Managed Agents |
|---|---|---|
| What it is | Direct model prompting access | Pre-built, configurable agent harness running in managed infrastructure |
| Best for | Custom agent loops and fine-grained control | Long-running tasks and asynchronous work |

## Core concepts

| Concept | Description |
|---------|-------------|
| Agent | The model, system prompt, tools, MCP servers, and skills |
| Environment | Configuration for where sessions run: an Anthropic-managed cloud sandbox, or a self-hosted sandbox on your own infrastructure |
| Session | A running agent instance within an environment, performing a specific task and generating outputs |
| Events | Messages exchanged between your application and the agent (user turns, tool results, status updates) |

## How it works

1. **Create an agent** — define model, system prompt, tools, MCP servers, and skills; reference it by ID across sessions.
2. **Create an environment** — configure where the agent runs (cloud sandbox or self-hosted sandbox); see Choosing an environment.
3. **Start a session** — launch a session that references your agent and environment configuration.
4. **Send events and stream responses** — send user messages as events; Claude autonomously runs tools and streams results back over SSE. Event history is persisted server-side and can be fetched in full.
5. **Steer or interrupt** — send additional user events to guide the agent mid-execution, or interrupt it to change direction.

## When to use Claude Managed Agents

- Long-running execution: tasks that run for minutes or hours with multiple tool calls
- Cloud infrastructure: secure sandboxes with pre-installed packages and network access
- Self-hosted execution: sandboxes on infrastructure you control for compliance or data-residency requirements
- Self-hosted service: the whole Managed Agents service on your own infrastructure (self-hosted Claude Managed Agents; access via your Anthropic account team)
- Minimal infrastructure: no need to build your own agent loop, sandbox, or tool execution layer
- Stateful sessions: persistent filesystems and conversation history across multiple interactions
- Scheduled execution: recurring agent runs on a cron schedule through scheduled deployments

## Supported tools

- Bash: run shell commands in the sandbox
- File operations: read, write, edit, glob, and grep files in the sandbox
- Web search and fetch: search the web and retrieve content from URLs, optionally restricted to an allowlist or blocklist of domains
- MCP servers: connect to external tool providers

## Beta access

Claude Managed Agents is in beta. All Managed Agents endpoints require the `managed-agents-2026-04-01` beta header (SDKs set it automatically). To get started you need a Claude API key and access to Claude Managed Agents (enabled by default for all API accounts). MCP tunnels and dreaming are in a more limited research preview and require requesting access separately.

## Notes

- Claude Managed Agents is stateful by design (persisted conversation history, sandbox state, and outputs server-side), so it is not currently eligible for Zero Data Retention (ZDR) or HIPAA BAA coverage. The ZDR exception is self-hosted Claude Managed Agents, where you store that data yourself (see the self-hosted data-and-access page).
- Also available on Claude Platform on AWS and Claude Models on Google Cloud (Anthropic managed), with some differences in feature availability and session behavior.
- Supported models listed in the page metadata (2026-12-23): `claude-fable-5-2`, `claude-mythos-5-2`, `claude-fable-5-1`, `claude-mythos-5-1`, `claude-fable-5`, `claude-mythos-5`, `claude-mythos-preview`, `claude-opus-5-6`, `claude-opus-5-5`, `claude-opus-5`, `claude-sonnet-5-6`, `claude-sonnet-5-5`, `claude-sonnet-5`, `claude-haiku-5-5`, `claude-haiku-4-5-20251001`, `claude-opus-4-8`, `claude-opus-4-7`, `claude-opus-4-6`, `claude-sonnet-4-6`, `claude-opus-4-5-20251101`.
- Self-hosted Claude Managed Agents (you host the whole service) is distinct from self-hosted sandboxes (Anthropic hosts the service; you host only the tool-execution worker). See the self-hosted category for the former.
- Source: https://platform.claude.com/docs/en/managed-agents/overview.md (fetched 2026-11-14; supported models updated 2026-12-23).
- For direct Messages API calls, see anthropic-api-core. For the self-hosted Claude Agent SDK, see anthropic-agent-sdk.

## Related

- [Get started with Claude Managed Agents](./quickstart.md)
- [Define your agent](./agent-setup.md)
- [Migration](./migration.md)
- [Choosing an environment](../environments/choosing-an-environment.md)
- [Self-hosted Claude Managed Agents](../self-hosted/overview.md)
- [Reference](../sessions/reference.md) — event types, rate limits, CLI flags, and other lookup tables
