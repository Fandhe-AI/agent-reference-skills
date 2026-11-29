---
source: https://docs.cloud.google.com/dialogflow/es/docs/intents-responses
---

# Dialogflow ES intent responses

Intents have a built-in response handler that returns static responses (text, image, audio, synthesized speech, some platform-specific) after the intent is matched. Parameter references make them somewhat dynamic; special characters need escaping; parameters that can be empty need extra response variants.

## Signature / Usage

Parameter references in responses, for example "Okay, I booked a room for you on $date". The basic parameter reference format (from the actions and parameters guide):

```text
$parameter-name
```

### Escaping special characters

To use `$` or `#` in a response, add braces `{}` around the content that immediately follows the sign: `${100}` resolves to `$100`; `${$number}` resolves to `$100`, where `$number` is a parameter reference with a value of 100; `#{hello}` resolves to `#hello`. To use braces, use double braces: `{{hello}}` resolves to `{hello}`.

### Empty parameter values

If a parameter can resolve to an empty value, provide at least one response variant that does not use it. For parameters `p1` and `p2`, either or both of which could be empty, provide at least four response variants:

- Got it. You said $p1 and $p2.
- Got it. You said $p1.
- Got it. You said $p2.
- Got it.

## Notes

- Response platforms: each response is defined for either the **Default** platform (`PLATFORM_UNSPECIFIED` in the API) or a specific integration platform. Without integrations all responses can use the default platform; with integrations each integration can have a unique response or be configured to use the default response (see rich response messages).
- If more than one response variation is defined for an intent, the agent selects one at random. Add several variations to make the agent more conversational.
- Built-in responses support static content only. Use fulfillment or the API when your code needs to take an action or build a more dynamic response; agents typically combine static and dynamic responses.
- When using the API or fulfillment you may not technically need response data, but provide it to use the simulator or for intents with a simple response.
- Responses should prompt the end-user to provide an expression that matches another intent and guide the user to specific data ("What city were you born in?" rather than "Where were you born?").
- Console: select **Default** or a platform; if the response type (for example **Text response**) is not listed, click **Add Responses** and select it; enter the information; **Save**.
- Snippet taken from https://docs.cloud.google.com/dialogflow/es/docs/intents-actions-parameters
- Source: https://docs.cloud.google.com/dialogflow/es/docs/intents-responses (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [intents-rich-messages.md](./intents-rich-messages.md)
- [intents-actions-parameters.md](./intents-actions-parameters.md)
- [intents-overview.md](./intents-overview.md)
