---
source: https://developers.cloudflare.com/agents/harnesses/think/sessions/
---

# Think sessions

Think stores each conversation in a session, in the agent's SQLite database, through the `Sessions` capability. Messages form a tree, so a regenerated answer is kept as a branch. This page covers the settings Think gives you over the session: compaction, storage, media eviction, and prompt caching. For the system prompt, see think-context.md.

## Signature / Usage

Compaction replaces a span of older messages with a summary, so a long conversation stays inside the model's context window. Think keeps the original messages and applies the summary when it reads the conversation. Override `configureSession()` to set a compaction function and a threshold:

```ts
import { Think, Session } from "@cloudflare/think";
import { createAI } from "agents/models/ai-sdk";
import { createCompactFunction } from "agents/sessions";
import { generateText } from "ai";

export class MyAgent extends Think<Env> {
	getModel() {
		return createAI({ binding: this.env.AI })(
			"@cf/deepseek-ai/deepseek-v4.1-flash-1214",
		);
	}

	configureSession(session: Session) {
		return session
			.onCompaction(
				createCompactFunction({
					summarize: async (prompt) => {
						const { text } = await generateText({
							model: this.getModel(),
							prompt,
						});
						return text;
					},
					keepRecentTokens: 20_000,
				}),
			)
			.compactAfter(100_000);
	}
}
```

Evicted media leaves a marker in the conversation:

```txt
[evicted image/png, 812004 bytes; preserved at /workspace/attachments/evicted/msg_01H8-0.png]
```

For a model with a small context window, cut read-time truncation more often:

```ts
import { Think } from "@cloudflare/think";

export class SmallModelAgent extends Think<Env> {
	truncationStep = 1;
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `hydrationByteBudget` | `number` | 32 MiB | Bounds the recent window of the conversation loaded at startup; counts each row's stored bytes plus the attachment bytes it loads, so it bounds memory use, not storage. |
| `mediaEviction.keepRecentMessages` | `number` | `8` | Media in messages older than this is moved to the workspace and replaced by a marker. Set `mediaEviction = false` to keep aged media in the conversation. |
| `truncationStep` | `number` | `8` | Messages per step of the read-time truncation cutoff. `Infinity` turns read-time truncation off. |

### Prompt-prefix rewriting

| Mechanism | What it rewrites | How often the prompt prefix changes |
|-----------|------------------|-------------------------------------|
| Read-time truncation | Tool outputs over 500 characters and text over 10,000 characters in older messages | Once every 8 messages (about every 4 turns) |
| Media eviction | An aged file part becomes a marker | With the read-time truncation cutoff |
| Compaction | A span of older turns becomes one summary | Once per compaction |

## Notes

- `compactAfter()` checks the size after each message is added. Set it well above the size of a summary plus the recent messages it keeps, or a compacted conversation that is still over the threshold compacts again on every message. `createCompactFunction()` comes from `agents/sessions`, which is experimental.
- Compaction runs between turns. A single long, tool-heavy turn can still overflow the context window; to recover mid-turn see think-recovery.md ("Context-window overflow recovery"). Annotate a `configureSession()` override with the `Session` type from `@cloudflare/think`.
- Message storage: Think splits a message larger than one SQLite row across several rows and reads it back whole, so it never cuts a stored message short. Your limit is the Durable Object's storage: check the size of what clients send, and keep files in the workspace with a reference to the file in the message.
- Media eviction: the bytes are written to the workspace at the path in the marker, with their real type. The workspace `read` tool can read images, so when the model needs the image again it reads the path from the marker. Eviction is visible to the model on purpose.
- Prompt caching: providers cache a prompt up to the first byte that differs from an earlier request. The system prompt is frozen (see think-context.md) and each turn's first request extends the previous one, unless a mechanism in the table rewrites the history. Read-time truncation keeps at least the four most recent messages whole and moves its cutoff in steps of `truncationStep` messages; a cutoff that moved on every turn would rewrite the end of the cached prefix on every turn, which costs more than it saves. With `Infinity`, pair it with compaction so the context stays bounded.
- Source: https://developers.cloudflare.com/agents/harnesses/think/sessions/ (cloudflare-docs production 9849621, fetched 2026-12-09); changed passages follow cloudflare-docs production f49b5fc50, fetched 2026-12-26
- Distinction: the underlying `Sessions` API is in the runtime category of this skill; this page is the Think-specific settings over it.

## Related

- [think-context.md](./think-context.md)
- [think-recovery.md](./think-recovery.md)
- [think-configuration.md](./think-configuration.md)
