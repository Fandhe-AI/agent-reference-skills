---
source: https://docs.cloud.google.com/dialogflow/es/docs/contexts-input-output
---

# Dialogflow ES input and output contexts

Input and output contexts are applied to intents and work together to control conversation flow: output contexts control which contexts are active, input contexts control intent matching. With contexts you can control the order of intent matching and create context-specific intents with the same training phrases.

## Signature / Usage

When an intent with an output context is matched, its collected parameter values can be read while the context remains active, with the parameter reference for active contexts (for example `Here is a picture of a #pet-chosen.pet.`). The format, from the actions and parameters guide:

```text
#context-name.parameter-name
```

### Example: contexts selecting among identical training phrases

"What do they look like?" matches `dog-show` if `dogs` is the active context, `cat-show` if `cats` is active, and `pet-init` if there is no active context.

## Options / Props

### Example intents

| Intent name | Training phrases | Parameters | Input contexts | Output contexts | Response |
|---|---|---|---|---|---|
| pet-init | "What do they look like?" | - | - | - | "What kind of pet do you like?" |
| pet-select-dogs | "I like dogs" | - | - | dogs | "What do you want to know about dogs?" |
| pet-select-cats | "I like cats" | - | - | cats | "What do you want to know about cats?" |
| dog-show | "What do they look like?" | - | dogs | - | "Here is a picture of a dog." |
| cat-show | "What do they look like?" | - | cats | - | "Here is a picture of a cat." |

## Notes

- Output contexts: multiple output contexts can be applied to an intent; when the intent is matched, all of them become active.
- Parameter references for active contexts, example from the source: `pet-select` (parameter `pet`, output context `pet-chosen`) followed by `pet-show` (input context `pet-chosen`, response "Here is a picture of a #pet-chosen.pet.").
- Lifespan: each active context has a lifespan in conversational turns. The default lifespan is five conversational turns for normal intents and two for follow-up intents; you can override the default for any context. All contexts expire after 20 minutes of becoming active. When an intent is matched with an output context that is already active, the lifespan and expiration timer are reset.
- Lifespan example from the source: with `pet-chosen (lifespan = 2)`, `pet-show` and `pet-audio` match at turns 3 and 4, and at turn 5 `pet-init` matches again because `pet-chosen` is no longer active.
- Input context rule 1: an intent's input context list must be a subset of the currently active context list in order to be matched (this also applies to intents with no input contexts). Rule 2: for intents that satisfy rule 1, those whose input context list most closely matches the active context list are more likely to be matched.
- Input context examples: intents with no input contexts can be matched at any time; when no contexts are active, only intents with no input contexts can be matched; with "A" and "B" active, an intent with "A" and "C" input contexts cannot be matched; with "A", "B" and "C" active, an intent with "A" and "B" input contexts can be matched; with "A" and "B" active, an intent with "A" and "B" input contexts is more likely to be matched than one with no input context or with just "A".
- Snippet taken from https://docs.cloud.google.com/dialogflow/es/docs/intents-actions-parameters
- Source: https://docs.cloud.google.com/dialogflow/es/docs/contexts-input-output (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [intents-actions-parameters.md](./intents-actions-parameters.md)
- [intents-overview.md](./intents-overview.md)
- [build-agent.md](./build-agent.md)
