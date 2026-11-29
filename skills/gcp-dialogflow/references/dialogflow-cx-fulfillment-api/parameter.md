---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/parameter
---

# Dialogflow CX Parameters

Parameters capture and reference values supplied by the end-user during a session. Each parameter has a name and an entity type, and is structured data rather than raw input. Parameters are defined and referenced at design time and set and read at runtime by Dialogflow CX, your API caller and your webhook. Scopes are intent, form (page), session, flow and request.

## Signature / Usage

### Reference formats

Intent parameter (original or resolved value; session references are usually recommended because intent values are short-lived):

```text
$intent.params.parameter-id.original
$intent.params.parameter-id.resolved
```

Session parameter, scalar (`$session.params.date`):

```text
$session.params.parameter-id
```

Session parameter, composite member (`$session.params.location.zip-code`):

```text
$session.params.parameter-id.member-name
```

Original value of a session parameter with a composite entity type:

```text
$session.params.parameter-id.original
```

Session parameter, list element (`$session.params.colors[0]`); the full list is `$session.params.parameter-id`:

```text
$session.params.parameter-id[i]
```

Flow-scoped parameter (defined and referenced with the `$` prefix, for example `$flow.date`):

```text
$flow.parameter-name
```

The full object of a composite parameter is accessed with the `IDENTITY` system function.

### Form status conditions

Whole form filled:

```text
$page.params.status = "FINAL"
```

A particular form parameter filled in the last turn:

```text
$page.params.parameter-id.status = "UPDATED"
```

## Options / Props

### Value types

| Type | Description |
| --- | --- |
| Scalar | A single numeric or string value. |
| Composite | JSON object from a composite entity or an intent parameter fill, with `original` and `resolved` fields. |
| List | List of scalar or composite values for a parameter configured as a list. |

### Form parameter fields

| Console option name | API field chain | Description |
| --- | --- | --- |
| Display name | `Page.form.parameters[].displayName` | Name of the parameter. |
| Entity type | `Page.form.parameters[].entityType` | Associated entity type. |
| Required | `Page.form.parameters[].required` | Required parameters must be filled before form filling concludes; the agent prompts for them. |
| Default Value (only visible when Required is unchecked) | `Page.form.parameters[].defaultValue` | The default value of an optional parameter. |
| Is list | `Page.form.parameters[].isList` | Treated as a list of values. |
| Redact in log | `Page.form.parameters[].redact` | Redacts end-user data. |
| Initial prompt fulfillment | `Page.form.parameters[].fillBehavior.initialPromptFulfillment` | Initial prompts for a required parameter. |
| Reprompt event handlers | `Page.form.parameters[].fillBehavior.repromptEventHandlers` | Used after a failed attempt; without them the initial prompts are repeated. |
| DTMF | Not available | See DTMF section. |

### Built-in request-scoped parameters

| Reference | Description |
| --- | --- |
| `$request.agent-id` | Agent identifier. |
| `$request.session-id` | Session identifier. |
| `$request.project-id` | Project identifier. |
| `$request.location-id` | Agent location identifier. |
| `$request.language` | Language code in `QueryInput.language_code`. |
| `$request.resolved-language` | Language code actually used (for example `en` when the request says `en-US` but the agent supports only `en`). |
| `$request.user-utterance` | Current user utterance. |
| `$request.last-agent-utterance` | Most recent agent utterance. |
| `$request.nlu-confidence-score` | Current NLU classification confidence score. |
| `$request.end-user-metadata` | End user metadata specified in the request. |
| `$request.webhook_status_code` | HTTP status code of the webhook call. |

### Sentiment analysis references

| Reference | Type | Description |
| --- | --- | --- |
| `$request.sentiment.score` | Number | Between -1.0 (negative) and 1.0 (positive). |
| `$request.sentiment.magnitude` | Number | Overall strength of emotion between 0.0 and +inf; not normalized. |
| `$request.sentiment.succeeded` | Boolean | True if sentiment analysis succeeded. |

## Notes

- Naming: characters `[A-Z]`, `[a-z]`, `[0-9]`, `.`, `-`, `_`. Names are case insensitive (`Apple` equals `apple`); webhook and client code should treat them so. Parameters with the same ID or display name in different intents or forms must use the same entity type and settings, otherwise use unique IDs.
- When `QueryParameters.payload` is set, the corresponding parameter is accessed with `$request.payload.param-id`.
- A string value can be set to `""` (empty string); any value can be set to `null`, meaning not set.
- Original values: all value types of intent references can reference original or resolved; only composite session references can reference the original value.
- Intent parameters are set on intent match; a fulfillment parameter preset can also set them. Get them from `detectIntent` `queryResult.parameters` or the webhook `intentInfo.parameters`.
- Form filling: the agent collects required parameters in page order and prompts with the initial prompt fulfillment. Optional parameters do not trigger prompts. Usually only one form parameter is set per turn, though if the same parameters are also intent parameters in the flow, several may be set (an NLU optimization that should not be relied on). Form values come from intent and session propagation (the only way to set optional form parameters from end-user input), fulfillment presets (override defaults) and the webhook (`pageInfo.formInfo.parameterInfo`).
- Reprompt handlers are parameter-level event handlers for `sys.no-match-*` and `sys.no-input-*` events, configured with a fulfillment (message and preset) and/or a transition target.
- Session parameters are written when a parameter of any type is set at runtime or when form filling completes. They can be set by presets, the webhook (`sessionInfo.parameters`) and `detectIntent` `queryParams.parameters`, and read from `queryResult.parameters`.
- Telephony: setting the `telephony_disable_voice_processing` session parameter to `true` makes Dialogflow CX ignore speech input and process only DTMF from the next turn until set back to `false`; use it as a fallback (for example after two consecutive no-match or no-input events), not at the start of a conversation.
- Propagation: an intent parameter set by a match sets like-named form parameters on the active page; intent and form parameters also become session parameters.
- DTMF: the normal form is the keypad input (`123#`); the recommended DTMF-specific form is `dtmf_digits_[digits]` with `*` as `star` and `#` as `pound` (`123#` becomes `dtmf_digits_123pound`). Define synonyms such as `dtmf_digits_123` on entity types. If input is unfinished the agent keeps waiting; a no-speech timeout invokes the no-input event; if speech and DTMF both arrive only DTMF is used. Console: enable **Advanced settings** in agent speech and IVR settings, create a page parameter, toggle **Enable DTMF**, set **Max digits** and **Finish digit** (commonly `#`, not added to the query).
- Flow-scoped parameters exist only while their flow is active and are not persisted into session parameters. A symbolic transition (for example END_FLOW) back to the parent discards child flow-scoped values and keeps the parent's; the flow stack can hold several instances of one flow type, each with its own values (for example A1 -> B1 -> C1 -> B2). For retained values use session parameters.
- Redaction: only text user input can be redacted. Redacted values appear as `$parameter-name_redacted` in logs (for example "My address is $address_redacted"). Set `parameters[].redact` on `Intent` or `form.parameters[].redact` on `Page`, or check **Redact in log**; all parameters of an entity type can also be redacted through entity options.
- The source also shows API reference tables (REST, RPC, C++, C#, Go, Java, Node.js, Python) for Session, Intent and Page.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/parameter (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [fulfillment.md](./fulfillment.md)
- [concept-webhook.md](./concept-webhook.md)
