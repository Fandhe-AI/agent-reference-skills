# ai-agents

| Name | Description | Path |
| --- | --- | --- |
| Managing context | Fetch only the workspace data relevant to the goal, keep it as structured state, and pass that state to the LLM each turn | [agent-context-management.md](./agent-context-management.md) |
| Governance and trust | Controls for admins, compliance, developers and end users: auditability, human-in-the-loop and gradually earned authority | [agent-governance.md](./agent-governance.md) |
| AI on Slack overview | Entry point for choosing between Slack agents, Slackbot extensions, MCP, workflow AI and AI-assisted development | [agent-overview.md](./agent-overview.md) |
| Agent responses | Delivering an agent's output by streaming or posting, then ending the processing state and collecting feedback | [agent-responses.md](./agent-responses.md) |
| Agent sessions | Thread-scoped sessions that carry a status, a title and a stop button for an agent conversation in a channel or DM | [agent-sessions.md](./agent-sessions.md) |
| Agentforce custom Slack actions | Let an Agentforce agent call the Slack Web API through Apex invocable actions authenticated with a Named Credential | [agentforce-slack-actions.md](./agentforce-slack-actions.md) |
| Building agents for multiplayer | Rules for agents that several people trigger, steer or watch in the same conversation: entry points, identity, approvals and privacy | [building-for-multiplayer.md](./building-for-multiplayer.md) |
| Developing an agent | Setup and input side of the agent loop (receive, reason, call tools, render): features, events, prompts, loading state, context and titles | [developing-agents.md](./developing-agents.md) |
| OpenClaw Slack Plugin | Connects an OpenClaw agent to Slack through assistant threads, `/openclaw` and channel mentions | [integration-openclaw.md](./integration-openclaw.md) |
| OpenShell Slack Admin Bridge | A sample that routes OpenShell sandbox network-egress approval requests to Slack admins | [integration-openshell-bridge.md](./integration-openshell-bridge.md) |
| Vercel Slack Agent Skill | A third-party agent skill that scaffolds, tests and deploys a Slack agent on Vercel using eve and Vercel Connect | [integration-vercel-slack-agent.md](./integration-vercel-slack-agent.md) |
| Block Kit responses from MCP tools | Return native Slack UI in `_meta.slack.blocks` through the `io.slack/block-kit` extension | [mcp-client-block-kit.md](./mcp-client-block-kit.md) |
| MCP Apps in Slackbot | Tools can point to an HTML/JS UI resource that Slack renders as an interactive iframe in the conversation | [mcp-client-mcp-apps.md](./mcp-client-mcp-apps.md) |
| MCP client OAuth | Configure manual OAuth or Dynamic Client Registration (DCR) for a server Slackbot connects to | [mcp-client-oauth.md](./mcp-client-oauth.md) |
| MCP server for Slackbot | Verify Slack's request signature on your `/mcp` route and, with Slack identity auth, read the caller from `_meta.slack` | [mcp-client-server.md](./mcp-client-server.md) |
| Slackbot MCP client | Declare a remote MCP server in a Slack app so Slackbot can discover and invoke its tools | [mcp-client.md](./mcp-client.md) |
| Connect clients to the Slack MCP server | Agent harnesses connect with OAuth through a Slack app you supply; Claude Desktop, the Slack plugin for Claude Code and Cursor's published setup need no app of your own | [mcp-server-connect.md](./mcp-server-connect.md) |
| Call the Slack MCP server from an app | Pass the Slack MCP server to an LLM API call as a tool, authorized with the invoking user's token | [mcp-server-develop.md](./mcp-server-develop.md) |
| Slack MCP server | A Slack-hosted MCP server that lets AI apps search, message and manage Slack content on behalf of an authorized user | [mcp-server.md](./mcp-server.md) |
| Migrating to Agent messaging | Moving an app from the Assistant messaging experience (`assistant_view`) to Agent messaging (`agent_view`) | [migrating-to-agent-messaging.md](./migrating-to-agent-messaging.md) |
| Agent prompt library | Ready-made coding-agent prompts that build a sandbox Slack agent with Bolt, with outside systems mocked | [prompt-library.md](./prompt-library.md) |
| Code channel lifecycle | Create a channel for multi-step work, keep it updated while working, then archive it with a summary | [slack-code-lifecycle.md](./slack-code-lifecycle.md) |
| Slack Code | Agents work with people in dedicated code channels whose title, status, context bar and view tabs the app controls | [slack-code-overview.md](./slack-code-overview.md) |
| Code channel PR tabs | A `pull_request` view shows a github.com PR read live with each viewer's GitHub account | [slack-code-pr-tabs.md](./slack-code-pr-tabs.md) |
| Code channel properties | Read `channel.properties` with `conversations.info`; write with `agents.conversations.setProperties` and related methods | [slack-code-properties.md](./slack-code-properties.md) |
| Code channel slash commands | Agents register commands at runtime, scoped to one code channel | [slack-code-slash-commands.md](./slack-code-slash-commands.md) |
| Integrating AI into workflows | Put AI logic in a custom function so users can add it as a step in Workflow Builder | [workflow-ai-integration.md](./workflow-ai-integration.md) |
