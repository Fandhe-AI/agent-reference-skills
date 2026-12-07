---
source: https://docs.grok.com/build/agents-window/learn/tokens-pricing
---

# Tokens and pricing

Tokens are the units models read and generate; they determine price and speed.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/learn/tool-calling

```json
{
  "name": "read_file",
  "description": "Read the contents of a file from the codebase",
  "parameters": {
    "filepath": "The path to the file to read"
  }
}
```

## Notes

- Tokens are chunks of text, not words: "hello" might be one token, "understanding" several.
- Pricing: input tokens (prompt plus previous conversation) and output tokens (generated text); output tokens typically cost 2-4x more than input tokens.
- Speed is measured in tokens per second (TPS). Models generate tokens one at a time, so responses stream back and can be interrupted.
- AI tools reduce token use, for example by caching repeated prompt parts and managing included context.
- Source: https://docs.grok.com/build/agents-window/learn/tokens-pricing (retrieved 2026-12-07)

## Related

- [Context](./context.md)
- [How AI models work](./how-ai-models-work.md)
