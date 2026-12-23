---
source: https://docs.grok.com/build/agents-window/models/claude-sonnet-5-6
---

# Claude Sonnet 5.6

Claude Sonnet 5.6 is Anthropic's latest medium-tier model and the successor to [Claude Sonnet 5.5](./claude-sonnet-5-5.md). It keeps Sonnet 5.5's per-token pricing and supports a 300k default context window, up to 1M tokens in Max Mode, up to 128k output tokens per response, and image inputs (including images returned by tools). For peak quality on the hardest tasks, use [Claude Opus 5.6](./claude-opus-5-6.md).

## Signature / Usage

Model ID:

```text
claude-sonnet-5-6
```

## Options / Props

- Model ID: claude-sonnet-5-6
- Context window: 300k
- Max context: 1M
- Provider: Anthropic
- Capabilities: agent, thinking, images
- Speed: medium
- Cost: medium
- Intelligence: frontier

### Effort and thinking

Claude Sonnet 5.6 uses always-on adaptive thinking, so there's no thinking toggle to turn off. It supports five effort levels: `low`, `medium` (default), `high`, `xhigh`, and `max`. Raise effort to `high`, `xhigh`, or `max` for harder debugging and multi-step planning, at the cost of more thinking tokens and slower responses.

### Tools

Claude Sonnet 5.6 has access to all agent tools in the Agents Window including:

- Search files and folders: Find files by name, read directory structures, and grep for patterns.

- Web: Generate search queries and fetch results from the web.

- Read files: Read file contents, including images for vision-capable models.

- Edit files: Suggest edits and apply them automatically.

- Run shell commands: Execute terminal commands and monitor output.

- Browser: Control a browser to take screenshots, test applications, and verify visual changes.

- Image generation: Generate images from text descriptions or reference images.

- Ask questions: Ask clarifying questions while continuing to work in the background.

- Fetch rules: Retrieve rules based on type and description.

Learn more about [how tools work](./agent-overview.md#tools) and [tool calling fundamentals](../learn/tool-calling.md).

### Pricing

Claude Sonnet 5.6 is a third-party model, so it isn't part of the usage included with your [plan](./models-and-pricing.md#third-party-models). On The X Subscription it's billed at the rates below from your prepaid credit. On legacy plans it draws from the **Other Models** pool. All prices are per million tokens.

- Claude Sonnet 5.6 (Anthropic): input $2/M, cache write $2.5/M, cache read $0.1/M, output $10/M

Claude Sonnet 5.6 bills at $2 per million input tokens, $2.50 per million cache-write tokens, $0.10 per million cache-read tokens, and $10 per million output tokens, the same rates as Sonnet 5.5.

Global endpoints use the rates above. Regional and US-only endpoints are priced 10% higher, at $2.20/M input and $11/M output tokens. See [Privacy and Data Governance](../enterprise/privacy-and-data-governance.md) for data residency details.

All Claude Sonnet 5.6 prompts bill at the base per-token rates in the table above across the full 1M context window. There is no separate long-context multiplier for Claude Sonnet 5.6.

## Notes

- Source: https://docs.grok.com/build/agents-window/models/claude-sonnet-5-6 (retrieved 2026-12-23)

## Related

- [agents-window index](./README.md)
