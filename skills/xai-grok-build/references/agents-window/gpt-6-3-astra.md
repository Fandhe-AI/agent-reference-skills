---
source: https://docs.grok.com/build/agents-window/models/gpt-6-3-astra
---

# GPT-6.3 Astra

GPT-6.3 Astra is OpenAI's flagship model in the GPT-6 family. It replaces [GPT-6.2 Astra](./gpt-6-2-astra.md) as the default Astra model, with stronger results in coding, finance, law, and tax. It supports a 272k standard context window, up to 1M tokens in long context, image inputs (including images returned by tools), and configurable reasoning effort.

## Signature / Usage

Model ID:

```text
gpt-6.3-astra
```

Fast mode model ID (billed at a higher rate):

```text
gpt-6.3-astra-fast
```

## Options / Props

- Model ID: gpt-6.3-astra
- Context window: 272k
- Max context: 1M
- Provider: OpenAI
- Capabilities: agent, thinking, images
- Speed: medium
- Cost: high
- Intelligence: frontier

### Reasoning effort

GPT-6.3 Astra supports five reasoning effort levels: `low`, `medium`, `high` (default), `xhigh`, and `max`.

### Tools

GPT-6.3 Astra has access to all agent tools in the Agents Window including:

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

GPT-6.3 Astra is a third-party model, so it isn't part of the usage included with your [plan](./models-and-pricing.md#third-party-models). On The X Subscription it's billed at the rates below from your prepaid credit. On legacy plans it draws from the **Other Models** pool. All prices are per million tokens.

- GPT-6.3 Astra (OpenAI): input $8/M, cache write $10/M, cache read $0.4/M, output $40/M

- GPT-6.3 Astra (Fast Mode, Long Context (>272k)) (OpenAI): input $32/M, cache write $40/M, cache read $1.6/M, output $120/M

- GPT-6.3 Astra (Fast Mode) (OpenAI): input $16/M, cache write $20/M, cache read $0.8/M, output $80/M

- GPT-6.3 Astra (Long Context (>272k)) (OpenAI): input $16/M, cache write $20/M, cache read $0.8/M, output $60/M

A **Fast mode** tier (`gpt-6.3-astra-fast`) is available for priority processing at 2x the standard rates in both 272k standard context and 1M long context.

Requests over 272k input tokens use long-context pricing (up to 1M tokens) for the full request at 2x standard input, cache-write, and cache-read rates and 1.5x output rates. The same multipliers apply in Fast mode: long-context requests bill at 2x the Fast input, cache-write, and cache-read rates, and 1.5x the Fast output rate. Cache writes use a 30-minute TTL and are billed at 1.25x the uncached input rate. Global endpoints use the rates above; regional and US-only endpoints are priced 10% higher. See [Privacy and Data Governance](../enterprise/privacy-and-data-governance.md) for data residency details.

## Notes

- Source: https://docs.grok.com/build/agents-window/models/gpt-6-3-astra (retrieved 2026-12-23)

## Related

- [agents-window index](./README.md)
