---
source: https://docs.grok.com/build/agents-window/learn/how-ai-models-work
---

# How AI models work

AI models behave like general-purpose API endpoints, but are probabilistic: you are not guaranteed the same result every time.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/learn/hallucination-limitations

```text
// AI suggests:
import { debounce } from "react";

// Reality: debounce isn't exported from React!
// You need lodash or to write your own
```

## Notes

- Deterministic software returns the same output for the same input; models predict the next chunk of text from training data and the prompt, so the same model and prompt can give a different response, and models do not always follow instructions.
- Choosing a model: models vary in intelligence, speed, cost, and expertise; fast and cheap models may fail deeper problems, slower models can think longer.
- Modalities: text, images (mockups, design feedback), voice (transcribed instructions), and others such as video generation.
- Source: https://docs.grok.com/build/agents-window/learn/how-ai-models-work (retrieved 2026-12-07)

## Related

- [Hallucinations and limitations](./hallucination-limitations.md)
- [Tokens and pricing](./tokens-pricing.md)
