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

### Built-in integration webhooks (inbound)

These are requests that an integrated messaging platform or widget sends to Dialogflow ES. They are separate from the fulfillment webhook that Dialogflow calls on your service.

- LINE: Dialogflow ES validates the `X-Line-Signature` header on every incoming webhook request with the LINE **Channel secret** (base64-encoded HMAC-SHA256 of the raw POST body) and rejects a missing, duplicate or invalid header with HTTP `400 Bad Request`. Keep the console's Channel secret in sync (update it and restart the integration after rotating). A proxy or gateway must forward the header unmodified and the exact raw body bytes. Don't send unsigned requests to the LINE webhook URL.
- Workplace from Facebook (release notes, December 3, 2026): verifies the `X-Hub-Signature-256` (or deprecated `X-Hub-Signature`) HMAC header on incoming POST requests and rejects missing, duplicate or invalid signatures with HTTP `403 Forbidden`.
- WeChat (release notes, December 7, 2026): verifies a SHA-1 signature from the `signature`, `timestamp` and `nonce` query parameters on incoming POST requests; missing parameters, timestamps outside a 5-minute window or invalid signatures fail with HTTP `400 Bad Request`. A proxy must forward these parameters unmodified.
- Dialogflow ES Dialogflow Messenger (release notes, December 14, 2026; the Dialogflow CX Messenger has its own, different field list): the webhook strips caller-supplied session fields and non-public request and response fields, and accepts only the widget's `DetectIntentRequest` fields (`queryInput.text` with `text` and `languageCode`; `queryInput.event` with `name`, `parameters` and `languageCode`; `queryParams.timeZone`, `queryParams.geoLocation`, `queryParams.payload`). Other fields such as `queryParams.contexts` are dropped, and requests without text or event input are rejected with HTTP `400 Bad Request`.
- Deprecated: "The legacy **Test In Slack** integration (`@dialogflow-bot`) is deprecated and no longer processes webhook messages or starts new test-bot sessions." Customer-owned Slack apps configured through the Slack Developer Console are unaffected (release notes, December 14, 2026).
- Source: https://docs.cloud.google.com/dialogflow/es/docs/integrations/line (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dialogflow/es/docs/integrations/slack (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/dialogflow/docs/release-notes (release notes, December 3, 7 and 14, 2026; retrieved 2026-12-24)

## Related

- [fulfillment-webhook.md](./fulfillment-webhook.md)
- [api-overview.md](./api-overview.md)
