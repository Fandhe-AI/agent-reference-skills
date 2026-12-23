# agents-window

| Name | Description | Path |
| --- | --- | --- |
| Quickstart | Installing the Grok Build desktop app, signing in, making a small edit, and reviewing the diff | [quickstart.md](./quickstart.md) |
| Grok Build agent | Grok Build's assistant that completes complex coding tasks, runs terminal commands, and edits code | [agent-overview.md](./agent-overview.md) |
| Agents Window | The agent-first interface for building with agents across repos and environments (local, cloud, remote SSH) | [agents-window.md](./agents-window.md) |
| Agent review | Dedicated code review of local changes from inside Grok Build | [agent-review.md](./agent-review.md) |
| Debug mode | Finding root causes of tricky bugs by generating hypotheses, adding logs, and using runtime information | [debug-mode.md](./debug-mode.md) |
| Design mode | Directing agents by annotating the running app in the browser | [design-mode.md](./design-mode.md) |
| Agents Window plan mode | Creating a reviewable implementation plan before any code is written | [plan-mode.md](./plan-mode.md) |
| Projects | Coordinator agent that plans larger work and delegates it to agents on Cloud Agents | [projects.md](./projects.md) |
| Prompting agents | Text prompts in the chat input, with attached context, images, voice, and model switching | [prompting.md](./prompting.md) |
| Agent security | Guardrails that limit agent actions; sensitive actions require manual approval by default | [agent-security.md](./agent-security.md) |
| Run modes | Controlling when tool calls run and when Grok Build asks for approval (shell, MCP, Fetch) | [run-modes.md](./run-modes.md) |
| Browser | Agent control of a web browser to test apps, audit accessibility, and convert designs into code | [browser.md](./browser.md) |
| Canvases | Interactive artifacts rendered next to the chat that can be reopened, edited, and iterated on | [canvas.md](./canvas.md) |
| Search | Instant Grep (exact and regex matching) and the Explore subagent for broad searches | [search.md](./search.md) |
| Terminal | Shell commands run in your terminal, with run mode controlling when they run and when they are sandboxed | [terminal.md](./terminal.md) |
| Voice chat | Realtime spoken conversation with an agent across the Agents Window, IDE, web, and iOS | [voice-chat.md](./voice-chat.md) |
| Agents Window worktrees | Isolated Git checkouts for each task, with their own files, dependencies, and changes | [worktrees.md](./worktrees.md) |
| VS Code migration | Migrating existing VS Code settings by one-click import or profile export and import | [vscode-migration.md](./vscode-migration.md) |
| AWS Bedrock | Routing AI requests through your AWS Bedrock account | [aws-bedrock.md](./aws-bedrock.md) |
| Grok Build Router | Model routing behind Auto, sending each request to a model that fits the task | [grok-build-router.md](./grok-build-router.md) |
| Customize Grok Build | The Customize page for plugins, skills, and MCPs at user, team, or workspace level | [customize.md](./customize.md) |
| Rules | System-level instructions that bundle prompts and scripts for Agent, shared across a team | [rules.md](./rules.md) |
| Agent skills | The Agent Skills open standard: portable packages of domain knowledge and workflows | [skills.md](./skills.md) |
| Agents Window subagents | Specialized subagents that the agent delegates to, each with its own context window | [subagents.md](./subagents.md) |
| Agents Window hooks | Observing and extending the agent loop with `hooks.json` scripts that communicate over stdio JSON | [hooks.md](./hooks.md) |
| Hook events reference | Input and output schemas for each Agents Window hook event | [hooks-events.md](./hooks-events.md) |
| Hook examples | Worked examples: an audit log and a `stop` automation | [hooks-examples.md](./hooks-examples.md) |
| Model context protocol (MCP) | Connecting Grok Build to external tools and data sources, and installing and managing MCP servers | [mcp.md](./mcp.md) |
| MCP install links | Installing MCP servers with Grok Build deeplinks in `mcp.json` format | [mcp-install-links.md](./mcp-install-links.md) |
| Plugins | Packaging rules, skills, agents, commands, MCP servers, and hooks into distributable bundles | [plugins.md](./plugins.md) |
| Models and pricing | Frontier models from Anthropic, Google, SpaceXSI, and others, with weekly usage pools by plan | [models-and-pricing.md](./models-and-pricing.md) |
| Grok 4.5 | SpaceXSI joint model for long-running software engineering and knowledge work | [models-and-pricing.md#grok-45](./models-and-pricing.md#grok-45) |
| Grok 4.6 | SpaceXSI frontier model for complex coding and knowledge work, improving on Grok 4.5 | [models-and-pricing.md#grok-46](./models-and-pricing.md#grok-46) |
| Grok 4.7 | SpaceXSI frontier model with a larger base and stronger self-verification | [grok-4-7.md](./grok-4-7.md) |
| Composer 2.5 | Grok Build's own agentic model with stronger performance on long agentic tasks | [composer-2-5.md](./composer-2-5.md) |
| Claude Opus 5.5 | Anthropic's latest Opus model, recommended in its high thinking variant | [claude-opus-5-5.md](./claude-opus-5-5.md) |
| Claude Sonnet 5.5 | Anthropic's latest medium-tier model, the successor to Sonnet 5 | [claude-sonnet-5-5.md](./claude-sonnet-5-5.md) |
| Gemini 4 Carbon | Google's most capable Gemini model, for complex engineering and long agentic coding tasks | [models-and-pricing.md#gemini-4-carbon](./models-and-pricing.md#gemini-4-carbon) |
| GPT-6.2 Astra | OpenAI's most capable GPT-6 family model for the hardest end-to-end engineering work | [gpt-6-2-astra.md](./gpt-6-2-astra.md) |
| GPT-6.2 Sol | OpenAI GPT-6 family model for complex coding, computer use, and professional work | [gpt-6-2-sol.md](./gpt-6-2-sol.md) |
| Muse Wonder | Meta's flagship model, built for agentic coding over long tool-use chains | [models-and-pricing.md#muse-wonder](./models-and-pricing.md#muse-wonder) |
| Claude Opus 5.6 | Anthropic's latest Opus model, successor to Opus 5.5 | [claude-opus-5-6.md](./claude-opus-5-6.md) |
| Claude Sonnet 5.6 | Anthropic's Claude Sonnet 5.6 model in Grok Build | [claude-sonnet-5-6.md](./claude-sonnet-5-6.md) |
| GPT-6.3 Astra | OpenAI's GPT-6.3 Astra model in Grok Build | [gpt-6-3-astra.md](./gpt-6-3-astra.md) |
| Muse Ember 1.1 | Meta's fast, low-cost model for everyday coding and agentic subtasks | [muse-ember-1-1.md](./muse-ember-1-1.md) |
