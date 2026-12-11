---
source: https://developers.cloudflare.com/agents/harnesses/think/context/
---

# Think context

Context is how a Think agent builds up what the model is told besides the conversation: who the agent is, what it has learned about the user, what it can look up. You declare labelled blocks in `configureContext()`, and Think renders them into the system prompt, saves what the model writes to them, and keeps the prompt the same from turn to turn so the provider's prompt cache keeps working. Experimental: only Think uses it, and its API may change between releases (the page describes `@cloudflare/think` v0.24.0).

## Signature / Usage

Return blocks from `configureContext()`, in the order they appear in the prompt:

```ts
import { Think } from "@cloudflare/think";
import { AgentSearchProvider, type ContextConfig } from "agents/context";

export class MyAgent extends Think<Env> {
	configureContext(): ContextConfig[] {
		return [
			{
				label: "soul",
				provider: { get: async () => "You are a concise coding assistant." },
			},
			{
				label: "memory",
				description: "Facts about the user worth keeping",
				maxTokens: 1_000,
			},
			{
				label: "knowledge",
				description: "Product documentation. Search before answering.",
				provider: new AgentSearchProvider(this),
			},
			{
				label: "environment",
				provider: {
					get: async () => `Today is ${new Date().toDateString()}.`,
				},
				whenChanged: "remind",
			},
		];
	}
}
```

Each block renders as its own section of the system prompt, below the instructions from your `getSystemPrompt()` override, with a header that names it and says what the model can do with it:

```txt
══════════════════════════════════════════════
MEMORY (Facts about the user worth keeping) [45% — 450/1000 tokens] [writable]
══════════════════════════════════════════════
User prefers dark mode.
User's project uses React and TypeScript.
```

Your code can change blocks through `this.context`:

```ts
await this.context.appendToBlock("memory", `Timezone: ${timezone}`);
```

## Options / Props

### Block providers

| Provider has | Block | The prompt shows | The model gets |
|--------------|-------|------------------|----------------|
| `get()` | Read-only | The full text | Nothing to change it |
| `get()` and `set(content)` | Writable | The full text and its budget | `set_context` |
| `get()`, `search(query)`, and `set` | Searchable | A summary, such as a count | `search_context`, `set_context` |
| No provider | Writable | The full text and its budget | `set_context` |

### Block fields used in the examples

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `label` | `string` | — | Block name; rendered as the section header (for example `MEMORY`). |
| `description` | `string` | — | Shown in the section header. |
| `provider` | provider object | — | Where the value lives; checked by shape, so any object with the right methods works. |
| `maxTokens` | `number` | — | Limits what the model can write to the block. |
| `whenChanged` | `"remind"` | — | While the block differs from the stored prompt, Think adds its current value to the last user message of each request. |

## Notes

- Most agents need skills (the `agent-skills` category) more than context: use skills for instructions and references that only some tasks need (loaded on demand, an open format other agents read too), and context for the few things the model should see on every turn and for memory the agent writes itself.
- Without a `getSystemPrompt()` override, the blocks are the whole system prompt; Think's default `getSystemPrompt()` text is used only when there are no blocks.
- A block with no provider is stored in the agent's SQLite database. `AgentSearchProvider` (from `agents/context`) searches with SQLite full-text search; a provider of your own can read from R2 or an API, or search Vectorize.
- Think adds `set_context` and `search_context` to the turn's tools when a block needs them.
- A block your code writes with `setBlock()` or `appendToBlock()` reaches the model once, after the next user message, and stays there. Blocks you add or remove enter or leave the prompt at the next rebuild, after a compaction or a refresh.
- Prompt caching: on the first turn Think renders every block and stores the result, and every later request starts with that same text, even after a block changes or the object restarts. When the model writes to a block, Think saves the new value at once but leaves the prompt as it was (the tool call is already in the transcript). A refresh renders every block again and stores the new prompt; Think refreshes after a compaction and when history is cleared, and `this.context.refreshSystemPrompt()` refreshes at another moment.
- Reminders: Think does not store a reminder. It adds it to the newest user message of every request until a refresh, so the previous user message changes from one request to the next and the provider's cache ends there. Declare as `whenChanged: "remind"` only the blocks the model needs to see change during a conversation, such as the date or the state of a workspace.
- Skills use a context block: the skill catalog is a block declared `whenChanged: "remind"`, so a skill added mid-conversation reaches the model as a reminder and the prompt is not rebuilt. What a skill loads comes back as a tool result in the session, not in context.
- Source: https://developers.cloudflare.com/agents/harnesses/think/context/ (cloudflare-docs production 9849621, fetched 2026-12-09)
- Distinction: the conversation side (compaction, storage, prompt caching) is think-sessions.md; the `Sessions` capability Think builds on is in the runtime category of this skill.

## Related

- [think-sessions.md](./think-sessions.md)
- [think-configuration.md](./think-configuration.md)
- [think-overview.md](./think-overview.md)
