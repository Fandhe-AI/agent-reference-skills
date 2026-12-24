---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/integration/phone-gateway
---

# Dialogflow CX Phone Gateway

The Dialogflow CX Phone Gateway provides a telephone interface to your agent. It is used to build conversational IVR (interactive voice response) solutions that integrate with the rest of your call center network: you select a telephone number hosted by Google and connect it to your agent.

## Signature / Usage

### Set up a phone gateway

1. In the Dialogflow CX console, select your project and agent, then **Manage** > **Integrations** and click **Try it** under **CX Phone Gateway**.
2. Click **+ Create**, select the country code (optionally area codes), and click **Request**.
3. Select a telephony number, enter a display name for the conversation profile associated with the number, optionally update **Show more settings**, and click **Save**.
4. The gateway is active; select the number on the **Phone Numbers** page to check and update settings. Call the number and follow the voice prompts; if the agent reaches the end session state, the call ends.

### Webhook request payload

If you have configured a webhook, the integration populates `WebhookRequest.payload` with the caller ID of the end user. Retrieve the caller phone number from the `caller_id` value of this payload field.

```text
"payload": {
  "telephony": {
    "caller_id": "+18558363987"
  }
}
```

## Notes

- Limitations: works only with agents created in the `global` region or in US regions (`us`, `us-central1`, `us-east1` or `us-west1`) (for a local telephone number hosted in a specific region, contact your Google account team); support is limited to US phone numbers; quotas and limits apply, and a busy signal or dropped call might mean you exceeded your quota; partial response is supported for all routes except the Default welcome intent route on the Default start flow's start page; for `en-US` and `es-US` calls the integration uses the `phone_call` speech model by default when the conversation profile doesn't specify `stt_config.model`; to use another model, update `ConversationProfile.stt_config.model` or select a model in the console with **Override request-level speech model** enabled (precedence: [speech-models.md](./speech-models.md)).
- Supported languages: all languages that provide both STT and TTS.
- Prerecorded audio (fulfillment option): single channel (mono), μ-law encoded, 8kHz, hosted on Cloud Storage.
- Play prerecorded audio and transfer a call by using the corresponding fulfillment options.
- Delete a number with the **Delete** icon of the phone number. You can delete agents by deleting your Google Cloud project; to keep the project, delete all phone numbers associated with your phone gateway agent before deleting the agent. Try deletions in a disposable project first.
- The source links the call companion page for more information.
- Deprecated: the Dialogflow CX console "will be deprecated on **October 31, 2025** . After that date all users will be automatically routed to the [Conversational Agents console](https://conversational-agents.cloud.google.com/projects)." (https://docs.cloud.google.com/dialogflow/docs/release-notes, retrieved 2026-11-28)
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/integration/phone-gateway (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [integration.md](./integration.md)
- [speech-models.md](./speech-models.md)
- [advanced-speech.md](./advanced-speech.md)
