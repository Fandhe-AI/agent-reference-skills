---
source: https://docs.cloud.google.com/dialogflow/es/docs/fulfillment-overview
---

# Dialogflow ES Fulfillment Overview

By default, a Dialogflow ES agent responds to a matched intent with a static response. When fulfillment is enabled for an intent, Dialogflow instead calls a webhook service that you define, so the response can be dynamic (for example, checking a database for Friday haircut availability). This applies when you use one of the integration options.

## Signature / Usage

### Processing flow

1. The end-user types or speaks an expression.
2. Dialogflow matches the end-user expression to an intent and extracts parameters.
3. Dialogflow sends a webhook request message to your webhook service. The message contains information about the matched intent, the action, the parameters, and the response defined for the intent.
4. Your service performs actions as needed, like database queries or external API calls.
5. Your service sends a webhook response message to Dialogflow. The message contains the response that should be sent to the end-user.
6. Dialogflow sends the response to the end-user.
7. The end-user sees or hears the response.

### Minimal webhook response

Text response from a webhook, from the fulfillment webhook guide:

```json
{
  "fulfillmentMessages": [
    {
      "text": {
        "text": [
          "Text response from webhook"
        ]
      }
    }
  ]
}
```

## Notes

- Each intent has a setting to enable fulfillment. Enable it when an intent requires some action by your system or a dynamic response.
- If an intent without fulfillment enabled is matched, Dialogflow uses the static response defined for the intent. When an intent with fulfillment enabled is matched, Dialogflow sends a request with information about the matched intent to your webhook service; the static response is only used if the webhook service fails.
- The webhook request / response formats, authentication, limits and error handling are in `fulfillment-webhook.md`.
- Source: https://docs.cloud.google.com/dialogflow/es/docs/fulfillment-overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/dialogflow/es/docs/fulfillment-webhook
- This page covers Dialogflow ES. Dialogflow CX is covered by the CX categories of this skill.

## Related

- [fulfillment-webhook.md](./fulfillment-webhook.md)
- [api-overview.md](./api-overview.md)
