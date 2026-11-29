---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/fulfillment
---

# Dialogflow CX Fulfillment

Fulfillment is how a Dialogflow CX agent answers the end-user, contacts your service, or ends the session during a conversational turn. A fulfillment may contain static response messages, webhook calls for dynamic responses and/or actions, and parameter presets that set or override parameter values. During a turn several fulfillments can be called; Dialogflow CX keeps their responses in a response queue and sends the ordered responses to the end-user when the turn is over.

## Signature / Usage

Fulfillment can provide response messages in page entry fulfillment, routes, event handlers, initial prompts for forms, and reprompt handlers for forms.

### Custom payload

Parameter references can be used in custom payload JSON. Wrap them in double quotes to treat them as JSON string values.

```json
{
  "someField": "$session.params.date"
}
```

### Conditional response

The general format is:

```text
if [condition]
  [response]
elif [condition]
  [response]
elif [condition]
  [response]
else
  [response]
endif
```

Example:

```text
if $session.params.user-age >= 21
  Ok, you may enter.
else
  Sorry, you cannot enter.
endif
```

- `[condition]` uses the same format as route conditions; `[response]` is a text response; `elif` and `else` blocks are optional.
- `[condition]` is resolved from the session state at the beginning of the fulfillment. A `[response]` that relies on session state is resolved from the updated session state at the end of fulfillment.
- For multilingual agents, `[condition]` is common to all languages and `[response]` is language-specific. Changing `[condition]` for one language updates it in all languages and clears `[response]` for every language other than the one selected.

### Channel-specific responses

- Console: click **Add channel** after adding default response messages.
- API: set `Fulfillment.messages[i].channel` for each response message; if it is not set the message is a default response message.
- Runtime: to receive a channel-specific response, set the `queryParams.channel` field in the `detectIntent` method of the `Sessions` type. Dialogflow CX returns the default response message if a request defines no channel or if fulfillment finds no matching channel.

### Response message types

- Static text response: Text dialogue; used for speech synthesis (SSML) if detect intent or integration calls use it. Multiple cards are concatenated; multiple responses inside one card are selected randomly. May contain parameter references and inline system functions.
- Custom payload: JSON defined by the integration (for example Dialogflow CX Messenger). Limited to 24 levels of depth. For your own integrations it is not processed by Dialogflow CX.
- Live agent handoff: Signal to the detect intent caller; used only to measure handed-off conversations; does not alter session state.
- Conversation success metadata: Signal to the detect intent caller; used only to measure successful conversations; does not alter session state.
- Play prerecorded audio: Plays an audio file for integrations that support it. Format requirements differ per integration; partner telephony integrations need a URL accessible by the partner.
- Output audio text: Speech-synthesis-only text. If supplied for a voice session, plain text responses are ignored. A mixture of text and SSML is treated as SSML.
- Conditional response: `if` / `elif` / `else` text responses (see above).
- Telephony call transfer: Only for the Dialogflow CX Phone Gateway; a US phone number for some telephony integrations. Agent handling is suspended after the transfer.
- Data store tool response: Populated automatically when a data store tool is configured in the fulfillment.

### Data store tool response settings

- Source links: Maximum number of citations returned after the response (buttons linking to the data store source). Default is 1.
- Inline citations: Limits inline citations returned per sentence instead of listing links after the response.
- Generative fallback: Attempts an AI-generated response if the data store returns an empty result; if this fails the agent uses static responses.
- Static responses: Static text sent word-for-word.

### Parameter presets

- Parameter `now`, value `$sys.func.NOW()`: sets `now` to the current time.
- Parameter `counter`, value `$sys.func.ADD($session.params.counter, 1)`: increments an existing parameter by 1.
- Parameter `new-cost`, value `$sys.func.IDENTITY($session.params.other-cost)`: copies `other-cost`, keeping the full composite object value.

## Options / Props

### Webhook settings in fulfillment

| X | Item |
|---|---|
| Enable webhook | Enables the webhook for the fulfillment. |
| Webhook | Select the webhook resource. |
| Tag | Populated into `WebhookRequest.fulfillmentInfo.tag` of the webhook request; controls fulfillment-specific webhook behavior. |
| Return partial response | With the streaming APIs, flushes the response queue and sends the queued messages as a partial response before the webhook is called (see Notes). |

## Notes

- Presets are applied before static response messages are resolved or a webhook is called.
- Define default response messages even when using channel-specific ones; they are the fallback when no valid channel is provided. A channel name is a custom field set to any text; existing integrations require the names they recognize (for example `DF_CX_GOOGLE_CHAT`, `DF_CX_SLACK`). An integration whose documentation lists no channel names does not support channel-specific messages.
- Custom payload templates are defined in the agent general settings; selecting one inserts its contents into the payload, and later template changes do not propagate to existing payloads.
- Partial response: by default responses are sent only after the turn ends. Enabling **Return partial response** flushes the response queue as a partial response before the webhook is called when using streaming APIs. It is not supported for audio inputs in the simulator, and partner telephony integrations might not support it.
- Corrected from the official docs: the source's settings table describes **Return partial response** as "Allows cancellation of a partial response playback. For details, see Advanced speech settings." The same page's "Partial response for streaming API" section says the option returns queued responses as a partial response before the webhook is called; cancelling playback is the separate fulfillment-level setting **Allow cancellation of partial response playback**, which can be enabled only when partial response is enabled at the fulfillment level (https://docs.cloud.google.com/dialogflow/cx/docs/concept/advanced-speech, retrieved 2026-11-28).
- Advanced speech settings in fulfillment can override page, flow and agent speech settings.
- A fulfillment field can have no more than one `<speak></speak>` tag pair (SSML). The Text-to-Speech SSML syntax is covered by the `gcp-ai-apis` skill.
- The source also shows API reference tables for the Session resource (REST, RPC, C++, C#, Go, Java, Node.js, Python) for V3 and V3beta1.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/fulfillment (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [concept-webhook.md](./concept-webhook.md)
- [parameter.md](./parameter.md)
