# harnesses

| Name | Description | Path |
| --- | --- | --- |
| Harnesses overview | What a harness is, how it sits on the Agents SDK runtime, and which harness to choose | [overview.md](./overview.md) |
| Pi harness | PiHarness: Pi Durable in a Durable Object, sessions, recovery, and Pi extensions (tools, prompt sections, skills) | [pi.md](./pi.md) |
| OpenCode harness | OpenCodeHarness: OpenCode 2.0 in a Durable Object with Workers AI, plugins, MCP, and skills | [opencode.md](./opencode.md) |
| Think overview | @cloudflare/think quick start, runTurn modes, addMessages, Think vs AIChatAgent | [think-overview.md](./think-overview.md) |
| Think getting started | Step-by-step tutorial: React chat UI, persistent memory, custom tools, hooks | [think-getting-started.md](./think-getting-started.md) |
| Think configuration | Overridable methods and properties, dynamic configuration, package exports and dependencies | [think-configuration.md](./think-configuration.md) |
| Think context | configureContext() blocks, providers, memory, search, reminders, frozen system prompt | [think-context.md](./think-context.md) |
| Think sessions | Compaction, message storage, media eviction, prompt caching, truncationStep | [think-sessions.md](./think-sessions.md) |
| Think tools | Tool merge order, workspace tools, exec, approvals, MCP, code execution, browser tools, extensions | [think-tools.md](./think-tools.md) |
| Think actions | action(): idempotency ledger, approvals, authorization, reply attachments (experimental) | [think-actions.md](./think-actions.md) |
| Think channels and messengers | Per-channel policy, out-of-band notices, and Chat SDK messenger webhooks (Telegram) | [think-channels-messengers.md](./think-channels-messengers.md) |
| Think lifecycle hooks | beforeTurn, beforeStep, beforeToolCall, afterToolCall, onStepFinish, onChatResponse, onChatError, classifyChatError | [think-lifecycle-hooks.md](./think-lifecycle-hooks.md) |
| Think client tools | Browser-side tools, onToolCall, auto-continuation, message concurrency, multi-tab broadcast | [think-client-tools.md](./think-client-tools.md) |
| Think scheduled tasks and Workflows | getScheduledTasks() DSL and ThinkWorkflow step.prompt() | [think-scheduled-tasks-workflows.md](./think-scheduled-tasks-workflows.md) |
| Think sub-agent RPC and submissions | chat() streaming, saveMessages, continueLastTurn, abort, and durable submitMessages | [think-sub-agents-submissions.md](./think-sub-agents-submissions.md) |
| Think durable recovery | chatRecovery budgets, onChatRecovery, interrupted tool repair, context-overflow recovery, stability detection | [think-recovery.md](./think-recovery.md) |
| Claude Code harness | ContainerHarness (experimental): Claude Code CLI in a Cloudflare Container driven by a Durable Object, `claudeCode()` options, setup, recovery | [claude-code.md](./claude-code.md) |
| Codex harness | ContainerHarness (experimental): OpenAI Codex CLI in a Cloudflare Container driven by a Durable Object, `codex()` options, setup, recovery | [codex.md](./codex.md) |
| Build your own harness | Experimental: write a harness as a Lifecycle capability with Sessions / Streams / Tasks or HarnessStore | [build-your-own.md](./build-your-own.md) |
| Exo | Experimental: Exo runtime Cloudflare adapter (Rust/Wasm in Workers and Durable Objects, Sandboxes), recovery boundaries | [exo.md](./exo.md) |
| Nanocode | Nanocode SDK (Codex and Claude agents) on Workers: AgentSession Durable Object, submit a turn, recovery, workspaces | [nanocode.md](./nanocode.md) |
| Self-modifying | Experimental example: an agent edits its own TypeScript loop and tools via Workspace, Worker Bundler and Dynamic Workers | [self-modifying.md](./self-modifying.md) |
