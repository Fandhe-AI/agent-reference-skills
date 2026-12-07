---
source: https://antigravity.google/docs/learn/context-and-tokens
---

# Context windows and tokens

Every language model reads and writes text in chunks called tokens, and each model has a maximum context window. Clean context makes replies faster, more accurate, and lighter on quota.

## Signature / Usage

Run compact-and-continue right after finishing codebase exploration:

```prompt
/compact Keep the key architecture decisions, target file paths, and failing test names, and now implement the next step.
```

## Options / Props

### Active working set vs. on-demand search

| Context layer | What belongs here | How to manage it |
| --- | --- | --- |
| **Active working set** | Target files, failing test output, and specs for the current task. | Reference files with @-mentions or paste only the failing error lines. |
| **Reference codebase** | Neighboring packages, utilities, and documentation. | Let the agent search and read files on demand instead of pasting whole folders. |
| **Durable rules** | Repo conventions and repeatable workflows. | Store in Rules and Skills rather than long chat intros. |

### Choose the right context tool

| Symptom or goal | Antigravity tool | What happens to context |
| --- | --- | --- |
| Long thread after exploration or a milestone | `/compact <focus>` | Summarizes earlier turns into a checkpoint and continues with your focus. |
| Quick tangential question while the agent works | `/btw <question>` | Answers in a read-only fork without adding to main history. |
| Unexpectedly high token usage (CLI) | `/context` | Breaks down token share across messages, tools, rules, and MCP servers. |
| Dead-end debugging tangent | `/rewind` (CLI) or **Revert** (App) | Drops failed turns so stale assumptions do not linger. |
| Switching to an unrelated task | `/clear` (CLI) or **New Conversation** (App) | Starts a clean thread with empty history. |
| Multi-module task across separate files | Subagents or `/swarm` | Gives each worker a fresh context focused only on its own files. |

## Notes

- Source: https://antigravity.google/docs/learn/context-and-tokens (retrieved 2026-12-07)
- Antigravity MCP, rules, skills, and subagents are separate from Claude Code, OpenAI Codex, and OpenCode equivalents (see the anthropic-claude-code-extend, openai-codex, and opencode-usage skills).

### What is a token?

- In English prose, 1 token is roughly 4 characters or three-quarters of a word.
- In source code, indentation, brackets, and punctuation often count as separate tokens. A 100-line TypeScript file usually uses 400 to 800 tokens.
- Every turn shares one context window across system instructions, built-in tools, MCP tool schemas, and active rules. Conversation history, file contents, command outputs, and model reasoning tokens share that same window.
- Antigravity reduces background overhead automatically. Connected MCP tools are lazy-loaded by default so full parameter schemas stay on disk until needed. Always-on rules share a 20,000-token budget, automatically demoting the largest files to on-demand pointers if exceeded.
- For exact token-counting behavior on Gemini models, see https://ai.google.dev/gemini-api/docs/tokens.

### Why stuffing the context backfires

- **Diluted attention**: irrelevant logs, old stack traces, and unrelated files compete with the lines that matter.
- **Higher latency and quota use**: larger prompts take longer on every turn and consume more model quota.
- **Stale assumptions**: long threads accumulate outdated file snapshots and abandoned ideas.

### Active working set

@-mentions pass the file or folder path, not its raw contents, so the agent reads only what it needs. In the Antigravity App, use **Quote** to send exact selected lines (Cmd + L on macOS; Ctrl + L on Windows and Linux).

### Antigravity App

Antigravity compacts older turns automatically as a thread nears the context limit.

- **Mention and quote**: type `@` to reference files, folders, rules, or past conversations. Select text in a response, diff, or artifact and click **Quote** (Cmd + L or Ctrl + L).
- **Compact on demand**: run `/compact` (`v2.21.0+`) to checkpoint earlier turns. Pass `/compact <focus>` to summarize and continue in one turn.
- **Ask side questions**: run `/btw` (`v2.32.0+` with tools) to open a read-only **Side Question** tab. Its lookups stay out of your main thread.
- **Revert or fork**: click **Revert** on an earlier prompt to drop a dead end. Click **Fork** to test another approach in a new thread.

### Antigravity CLI

- **Inspect token usage**: run `/context` to open the visual **Context Usage** grid (messages, tool calls, rules, skills, MCP tools, checkpoints).
- **Mention paths**: type `@` to fuzzy-search workspace files and directories without pasting their contents.
- **Compact on demand**: run `/compact` (`v1.2.15+`) or `/compact <focus>` to shrink context and view the token savings summary.
- **Ask side questions**: run `/btw` (`v1.5.0+`) for a read-only lookup above the prompt box that never enters main history.
- **Rewind, fork, or clear**: run `/rewind` (`/undo`) to roll back a wrong turn. Run `/fork` to branch an experiment, or `/clear` (`/new`) between unrelated tasks.

### Trim noisy logs and unused MCP servers

Run targeted tests (one test file or `--bail`) so passing logs do not flood your context. Disable unused MCP servers in **Customizations** > **Installed** (App) or `/mcp` (CLI). Reserve `"eager": true` for tools you call on nearly every turn.

## Related

- [Prompting and instructions](./prompting.md)
- [How AI agents work](./how-agents-work.md)
- [Learn overview](./overview.md)
