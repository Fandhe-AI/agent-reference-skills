---
source: https://docs.grok.com/build/agents-window/learn/tokens-pricing
---

# Tokens and pricing

Tokens are the units models read and generate; they determine price and speed.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/modes-and-commands

```text
/context
/usage
```

## Notes

- Tokens are chunks of text, not words: "hello" might be one token, "understanding" several.
- Pricing: input tokens (prompt plus previous conversation) and output tokens (generated text); output tokens typically cost 2-4x more than input tokens.
- Speed is measured in tokens per second (TPS). Models generate tokens one at a time, so responses stream back and can be interrupted.
- AI tools reduce token use, for example by caching repeated prompt parts and managing included context.
- This page has no code. The fenced commands are the Grok Build TUI slash commands that report token-related usage: `/context` views context usage and `/usage` views credit usage (see the slash commands page).
- Source: https://docs.grok.com/build/agents-window/learn/tokens-pricing (retrieved 2026-12-07)

## Related

- [Context](./context.md)
- [How AI models work](./how-ai-models-work.md)
- [Slash commands](https://docs.grok.com/build/modes-and-commands)
