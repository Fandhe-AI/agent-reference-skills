---
source: https://developers.cloudflare.com/agents/concepts/context/
---

# Context

Context is everything the model is told on a request besides the conversation itself. The [session](https://developers.cloudflare.com/agents/concepts/sessions/) records what was said. Context is what the agent gives the model so it can answer well: its instructions, the tools it can call, the skills it can load, what it remembers about the user, and what is true right now.

## Signature / Usage

Snippet taken from https://developers.cloudflare.com/agents/concepts/sessions/ (compaction replaces a stored range with a summary when the path is read, which changes the start of the next request and so loses the provider's prompt cache from that point):

```txt
Stored:     [1] [2] [3] [4] [5] [6] [7] [8] [9]
Read:       [1] [2] [summary of 3-6]   [7] [8] [9]
```

### Kinds of context

**The system prompt.** Instructions, identity, and rules: who the agent is, what it must and must not do, how it should answer. It goes at the start of every request.

**Tool descriptions.** Each tool's name, description, and input schema. The model reads them to decide which tool to call, so they go in every request, and a long tool list costs tokens on every turn.

**Skills.** A [skill](https://developers.cloudflare.com/agents/concepts/agent-skills/) is a set of instructions and files for one kind of task. The request carries a short catalog, one line per skill, and the model loads a skill's instructions with a tool call only when a task needs them. For most agents, skills are the way to add knowledge and procedures: they cost little until they are used, and other agents can read the same skill files.

**Memory.** Facts the agent saves so they outlast the conversation that taught them, such as the user's time zone or the decision made last week. The agent writes them with a tool to storage you choose, such as SQLite in the Durable Object, and they reach the model again either in the system prompt or when the agent looks them up with a search tool. Memory is not the transcript: compaction can summarize the conversation that taught a fact, and the saved fact stays as it was.

**The environment.** What is true now and changes between turns: the date, the state of a workspace, the result of a background job. Because it changes, where you put it in the request matters for the cache (refer to Prompt caching below).

**Retrieved material.** Search results, documents, and files the agent fetches for one question. They come back as tool results, so they are part of the session from then on.

### Always present or loaded on demand

Every kind of context is either in every request or loaded when the model asks for it. Always-present context is reliable, because the model always sees it, and it costs tokens on every turn. Loaded context costs nothing until the model needs it, and the model has to know to ask for it.

| Kind of context | Where it sits in the request | How often it changes |
|-----------------|------------------------------|----------------------|
| System prompt | Start of the request | Rarely |
| Tool descriptions | With the system prompt | When you add or remove tools |
| Skill catalog | System prompt | When a skill is added or removed |
| Skill instructions | Tool result in the conversation | Loaded once, when a task needs them |
| Memory | System prompt, or a tool result | When the agent saves something |
| Environment | End of the request | Every turn |
| Retrieved material | Tool result in the conversation | Every time the agent searches |

Keep the always-present part short, and give the model a way to load the rest.

### Prompt caching

Model providers cache the start of a request. When a request begins with the same tokens as an earlier one, the provider skips the work for that prefix, and the call is faster and costs less. A request starts with the system prompt and the tool descriptions, in an order that depends on the provider, followed by the conversation from its first message. On a long conversation, nearly all of each request is the same prefix as the one before.

Any change to early tokens loses the cache from that point to the end. To keep it:

- **Put what never changes first.** Instructions and tool descriptions go at the start. What changes rarely, such as memory or the skill catalog, comes next. What changes every turn, such as the current time, goes at the end, after the latest message.
- **Do not rewrite what you already sent.** When memory or the environment changes, send the change after the latest message instead of editing the system prompt. The model reads the new value, and the prefix stays the same.
- **Refresh the system prompt on purpose.** Folding changes back into the system prompt costs one cache miss. Do it where the cache is lost anyway, such as right after compaction.
- **Expect the session to break the prefix sometimes.** Compacting a range, a [history window](https://developers.cloudflare.com/agents/concepts/sessions/#history-windows) whose start moves forward, and shortening an older message all change early tokens. Do them seldom, and make sure the same transcript always produces the same request.

To see whether you are hitting the cache, read the usage the provider returns with each response: it reports how many input tokens came from the cache. The first request of a conversation usually misses, and a prompt shorter than the provider's minimum is never cached. Each provider documents its rules and prices, for example [Workers AI](https://developers.cloudflare.com/workers-ai/features/prompt-caching/), [OpenAI](https://platform.openai.com/docs/guides/prompt-caching), and [Anthropic](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching).

### How each harness builds context

- **[Think](https://developers.cloudflare.com/agents/harnesses/think/context/)** builds its system prompt from context blocks that you declare: read-only instructions, memory the model can write, and knowledge it can search. It freezes the prompt after the first turn, refreshes it after compaction, and sends changes to the environment after the latest message. Its skill catalog is one of those blocks.
- **[Pi](https://developers.cloudflare.com/agents/harnesses/pi/extensions/)** builds its system prompt from sections that extensions add. Its [skills extension](https://developers.cloudflare.com/agents/harnesses/pi/extensions/#add-skills) adds the skill catalog as a section.
- **[OpenCode](https://developers.cloudflare.com/agents/harnesses/opencode/)** builds its prompt from its own configuration and the plugins you bundle.
- **Your own loop** builds the request itself. [`agents/skills`](https://developers.cloudflare.com/agents/skills/) returns a skill catalog to add to your system prompt, and the order rules in Prompt caching are yours to follow.

## Notes

- Source: https://developers.cloudflare.com/agents/concepts/context/ (cloudflare-docs production 9849621, fetched 2026-12-09)
- Adapted (not in the official docs): the official page has no code block; the Signature / Usage snippet is borrowed verbatim from the Sessions concept page (compaction overlays), which is the part of that page that explains what breaks the prompt cache. The official H2 sections ("Kinds of context", "Always present or loaded on demand", "Prompt caching", "How each harness builds context") are shown as H3 under Signature / Usage per the repository template, and in-page anchor links to "Prompt caching" are plain text.
- This page replaces the earlier "Conversation state and memory" concept page (removed upstream; the experimental `agents/experimental/memory/session` Session memory API is no longer documented in this skill). Think's context-block API (`https://developers.cloudflare.com/agents/harnesses/think/context/`) and the Think sessions page are not part of this skill's references.
- This is context for the Cloudflare Agents SDK request, not Claude Code's context window or the anthropic-prompt-eval prompt-engineering guidance; skills here are the open Agent Skills format loaded by the Agents SDK.

## Related

- [Sessions](./sessions.md)
- [Agent Skills](./agent-skills.md)
- [Harness](./harness.md)
