---
source: https://docs.grok.com/build/agents-window/models/claude-opus-5-6
---

# Claude Opus 5.6

Claude Opus 5.6 is Anthropic's latest Opus model and the successor to [Claude Opus 5.5](./claude-opus-5-5.md). It keeps Opus 5.5's per-token pricing and supports a 300k default context window, up to 1M tokens in Max Mode, up to 128k output tokens per response, and image inputs (including images returned by tools). For lower per-token cost on everyday work, use [Claude Sonnet 5.6](./claude-sonnet-5-6.md).

## Signature / Usage

Model ID:

```text
claude-opus-5-6
```

Fast mode model ID (billed at a higher rate):

```text
claude-opus-5-6-fast
```

## Options / Props

- Model ID: claude-opus-5-6
- Context window: 300k
- Max context: 1M
- Provider: Anthropic
- Capabilities: agent, thinking, images
- Speed: medium
- Cost: high
- Intelligence: frontier

### Effort and thinking

Claude Opus 5.6 uses always-on adaptive thinking, so there's no thinking toggle to turn off. It supports five effort levels: `low`, `medium` (default), `high`, `xhigh`, and `max`. Raise effort to `high`, `xhigh`, or `max` for complex architecture, debugging, and long-running tasks, at the cost of more thinking tokens and slower responses.

### Tools

Claude Opus 5.6 has access to all agent tools in the Agents Window including:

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

Claude Opus 5.6 is a third-party model, so it isn't part of the usage included with your [plan](./models-and-pricing.md#third-party-models). On The X Subscription it's billed at the rates below from your prepaid credit. On legacy plans it draws from the **Other Models** pool. All prices are per million tokens.

- Claude Opus 5.6 (Anthropic): input $4/M, cache write $5/M, cache read $0.2/M, output $20/M

- Claude Opus 5.6 (Fast Mode) (Anthropic): input $8/M, cache write $10/M, cache read $0.4/M, output $40/M

Claude Opus 5.6 bills at $4 per million input tokens, $5 per million cache-write tokens, $0.20 per million cache-read tokens, and $20 per million output tokens, the same rates as Opus 5.5.

A **Fast mode** tier (`claude-opus-5-6-fast`) is available for higher-priority output at 2x the standard rates ($8/M input, $10/M cache write, $0.40/M cache read, and $40/M output). On legacy request-based plans, it requires Max Mode. Use it selectively for time-sensitive or critical work.

Global endpoints use the rates above. Regional and US-only endpoints are priced 10% higher, at $4.40/M input and $22/M output tokens. See [Privacy and Data Governance](../enterprise/privacy-and-data-governance.md) for data residency details.

All Claude Opus 5.6 prompts bill at the base per-token rates in the table above across the full 1M context window. There is no separate long-context multiplier for Claude Opus 5.6.

## Notes

- Source: https://docs.grok.com/build/agents-window/models/claude-opus-5-6 (retrieved 2026-12-23)

## Related

- [agents-window index](./README.md)
