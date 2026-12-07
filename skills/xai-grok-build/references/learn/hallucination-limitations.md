---
source: https://docs.grok.com/build/agents-window/learn/hallucination-limitations
---

# Hallucinations and limitations

Hallucination is a model confidently generating plausible but incorrect information; developers should adopt a verification mindset.

## Signature / Usage

A non-existent import:

```text
// AI suggests:
import { debounce } from "react";

// Reality: debounce isn't exported from React!
// You need lodash or to write your own
```

A fake method on a class:

```python
# AI suggests:
df.remove_outliers(threshold=3)

# Reality: pandas DataFrames don't have this method
# You need to implement outlier removal yourself
```

An almost-right configuration file:

```json
// AI suggests for package.json:
{
  "type": "module",
  "exports": "./index.js",
  "browser": true // <- This isn't valid!
}
```

## Notes

- Models predict the next token from learned patterns; for coding this can mean invented API methods, mixed-up syntax, or plausible but unreal configuration options. Models know only up to a knowledge cutoff.
- Other limitations: confidently wrong answers (for example "You're absolutely right!"), trouble with truly random numbers or counting characters.
- Editor feedback helps: in Grok Build an incorrect `import` statement shows an error that can be given back to the model.
- Source: https://docs.grok.com/build/agents-window/learn/hallucination-limitations (retrieved 2026-12-07)

## Related

- [How AI models work](./how-ai-models-work.md)
- [Tokens and pricing](./tokens-pricing.md)
