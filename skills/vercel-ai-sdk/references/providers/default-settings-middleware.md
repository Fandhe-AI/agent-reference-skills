---
source: https://ai-sdk.dev/docs/reference/ai-sdk-core/default-settings-middleware
---

# defaultSettingsMiddleware

Applies default settings to language model calls to establish consistent default parameters across invocations.

## Signature / Usage

```ts
import { defaultSettingsMiddleware } from 'ai';

const middleware = defaultSettingsMiddleware({
  settings: {
    temperature: 0.7,
    maxOutputTokens: 1000,
    // other settings...
  },
});
```

Adapted (not in the official docs): the `gateway` import is added to the official example.

```ts
import { streamText, wrapLanguageModel, defaultSettingsMiddleware } from 'ai';
import { gateway } from '@ai-sdk/gateway';

// Create a model with default settings
const modelWithDefaults = wrapLanguageModel({
  model: gateway('anthropic/claude-sonnet-4.5'),
  middleware: defaultSettingsMiddleware({
    settings: {
      reasoning: 'high',
    },
  }),
});

// Use the model - default settings will be applied
const result = await streamText({
  model: modelWithDefaults,
  prompt: 'Your prompt here',
  // These parameters will override the defaults
  temperature: 0.8,
});
```

Import: `import { defaultSettingsMiddleware } from "ai"`

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| settings | object | Default parameter values to apply to language model calls. Can include any valid `LanguageModelV4CallOptions` properties and optional provider metadata. |

Returns a middleware object that merges the default settings with the parameters of each call, lets explicitly provided parameters take precedence, and merges provider metadata objects.

## Notes

- To apply default system instructions, use `defaultInstructionsMiddleware`.
- Adapted (not in the official docs): the `gateway` import is added to the second example.
- Source: https://ai-sdk.dev/docs/reference/ai-sdk-core/default-settings-middleware (ai@7.1.19, retrieved 2026-12-24)

## Related

- [defaultInstructionsMiddleware](./default-instructions-middleware.md)
- [Language Model Middleware](./middleware.md)
