---
source: https://docs.cloud.google.com/dialogflow/es/docs/intents-actions-parameters
---

# Dialogflow ES intent actions and parameters

The action field, parameter configuration, list parameters, parameter references (`$`, `#` forms), and slot filling with required parameters.

## Signature / Usage

### Parameter reference forms

Basic reference to a value extracted by the associated entity:

```text
$parameter-name
```

Value exactly as the end-user wrote or said it:

```text
$parameter-name.original
```

For `@sys.date` with a partial date, the unknown part replaced with `U`s:

```text
$parameter-name.partial
```

Nearest date in the past:

```text
$parameter-name.recent
```

Sub-entity of a composite entity:

```text
$parameter-name.sub-entity-name
```

Parameter from an active context:

```text
#context-name.parameter-name
```

Parameter of an event:

```text
#event-name.parameter-name
```

## Options / Props

### Ambiguous date references (today August 11, 2021; parameter `date`; user says "August 13")

| Parameter reference | Resolved value |
|---|---|
| $date | 2021-08-13 |
| $date.partial | UUUU-08-13 |
| $date.recent | 2020-08-13 |

### Parameter Value field ordering (end-user expression "I want to buy a small shirt")

| Parameter reference location | Configured content | Resolved content |
|---|---|---|
| Parameter **Value** field | $size | S |
| Intent response | You chose size: $size | You chose size: S |

| Parameter reference location | Configured content | Resolved content |
|---|---|---|
| Parameter **Value** field | $size.original | small |
| Intent response | You chose size: $size | You chose size: small |

| Parameter reference location | Configured content | Resolved content |
|---|---|---|
| Parameter **Value** field | $size | S |
| Intent response | You chose size: $size.original | You chose size: small |

## Notes

- Parameter configuration fields (examples for the training phrase "book a room on Tuesday" with "Tuesday" annotated): **Required** (the parameter is required for the intent to be complete; see slot filling); **Parameter Name** (for example `date`); **Entity** (the entity type, for example `@sys.date`); **Value** (in most cases a parameter reference like `$parameter-name`, but it can select alternate values; example `$date`); **Is List** (return the values as a list); **Prompts** (questions asked if the parameter was not supplied; only used if **Required** is checked); **Default value** (used when the end-user does not supply one; in the console, hover over the parameter row and click the menu on the right).
- The action field is a convenience field; set any text. Dialogflow passes it to your webhook request or API response.
- Parameter data is provided to the webhook request or API response as a mapping of parameter names to values.
- Value field processing order: extract value via the entity; resolve the Value field; set `$parameter-name` to the resolved content (this resets the value if Value is not `$parameter-name`); resolve intent responses and prompts.
- List parameters: annotating at least two words or phrases with the same parameter in one training phrase automatically enables Is List (it is re-checked on reopen even if disabled). In multilingual agents Is List is not language-specific.
- Partial `@sys.date` input matches the nearest future date by default.
- Slot filling: the intent is not complete until each required parameter is supplied. Dialogflow sends no fulfillment webhook request until all required data is collected, unless webhook for slot filling is enabled. Each slot filling step returns an API response with the same intent and action and the parameters collected so far. Prompts can have variations. Parameters can be ordered; that order sets the prompting order. Data supplied for several parameters in one expression is collected and only the missing data is asked.
- Parameter references in prompts work only for required parameters listed before the prompt (for example `How many $color t-shirts would you like to buy?` when `color` precedes `quantity`).
- Cancel slot filling: an exit phrase such as "Cancel" gets the reply "Okay, canceled" and clears slot filling contexts. With the API, `DetectIntentResponse.queryResult.cancelsSlotFilling` is `true`.
- Source: https://docs.cloud.google.com/dialogflow/es/docs/intents-actions-parameters (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [intents-training-phrases.md](./intents-training-phrases.md)
- [intents-responses.md](./intents-responses.md)
- [contexts-input-output.md](./contexts-input-output.md)
- [entities-overview.md](./entities-overview.md)
