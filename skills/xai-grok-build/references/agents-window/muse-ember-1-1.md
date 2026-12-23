---
source: https://docs.grok.com/build/agents-window/models/muse-ember-1-1
---

# Muse Ember 1.1

Muse Ember 1.1 is Meta's fast, low-cost model for everyday coding and agentic subtasks, available alongside [Muse Wonder](https://docs.grok.com/build/agents-window/models/muse-wonder) in Grok Build. It scores 47.1% on [CursorBench](https://cursor.com/cursorbench) at max effort. Add it to the model picker from **Grok Build Settings > Models**.

## Signature / Usage

Model ID:

```text
muse-ember-1.1
```

## Options / Props

- Model ID: muse-ember-1.1
- Context window: 300k
- Max context: 1M
- Provider: Meta
- Capabilities: agent, thinking, images
- Speed: fast
- Cost: low
- Intelligence: high

> [!NOTE]
>
> Teams and Enterprise admins who configured
> [model access](../enterprise/model-and-integration-management.md#model-access-control)
> before Meta was available need to enable the Meta provider before Muse Ember
> 1.1 appears for their members.

### Strengths

- Six effort levels: minimal, low, medium, high, extra high, and max (the default). Higher efforts spend more reasoning tokens per step and score higher on CursorBench; drop to lower effort levels for faster, cheaper responses on simpler tasks.
- 300k token context window, or 1M in Max Mode at the same per-token rates, with up to 32k output tokens per response.
- Image input, including screenshots returned by tools.

### Tools

Muse Ember 1.1 has access to all agent tools in the Agents Window including:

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

Muse Ember 1.1 is a third-party model, so it isn't part of the usage included with your [plan](./models-and-pricing.md#third-party-models). On The X Subscription it's billed at the rates below from your prepaid credit. On legacy plans it draws from the **Other Models** pool. All prices are per million tokens.

- Muse Ember 1.1 (Meta): input $0.07, cache write -, cache read $0.002, output $0.35

Muse Ember 1.1 is free during Meta's promotional period through December 15, 2026 at 4:00 PM PST. After December 15, 2026 at 4:00 PM PST, it bills at $0.07 input, $0.002 cache read, and $0.35 output per million tokens. Prompts bill at the base per-token rates, including in Max Mode above 300k tokens, with no long-context multiplier and no cache-write charge.

### Data retention

Muse Ember 1.1 runs under Grok Build's standard provider terms. See Meta's [zero data retention policy](https://dev.meta.ai/help/policies-and-privacy/zero-data-retention) and Grok Build's [data use overview](https://cursor.com/data-use).

## Notes

- Corrected from the official docs: the source price list still shows the promotional free rates, although the same page says the promotion ran through December 15, 2026. The list above shows the rates the page gives for the period after that.
- Source: https://docs.grok.com/build/agents-window/models/muse-ember-1-1 (retrieved 2026-12-23)

## Related

- [agents-window index](./README.md)
