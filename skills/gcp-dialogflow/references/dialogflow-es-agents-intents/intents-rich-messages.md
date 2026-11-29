---
source: https://docs.cloud.google.com/dialogflow/es/docs/intents-rich-messages
---

# Dialogflow ES rich response messages

Platform-specific response types (text, image, card, quick reply, synthesize speech, play audio, transfer call, custom payload) that integration platforms can render, with their fields and limits.

## Signature / Usage

### Custom payload for multiple platforms

Configure it on the default platform with JSON similar to the following. Dialogflow does not process payloads sent to integrations you develop; handle them in your own business logic.

```json
{
  "facebook": {
    "attachment": {
      "type": "",
      "payload": {}
    }
  },
  "slack": {
    "text": "",
    "attachments": []
  }
}
```

## Notes

- Text: list of text or SSML entries; max of 300 text entries per text response. If text-to-speech is enabled for the agent or requested by detect intent requests, the text is used to synthesize speech and can optionally use SSML. In the console, **Shift** + **Enter** inputs a newline and **Enter** another text response.
- Image: publicly accessible URL for the image.
- Card: publicly accessible image URL, card title, card subtitle, list of buttons (button title; text to send as end-user expression or URL to open); some fields are optional depending on the platform. Max of 10 cards per platform and per language for an intent (English, French, platform X and platform Y give at most 40 cards).
- Quick reply: button title and list of text entries to send as end-user expression. Max of one quick reply response per platform and per language for an intent (at most 4 in the same setup); max of 10 text entries per quick reply response; max of 20 characters per text entry.
- Synthesize speech: text or SSML. Only supported by the Dialogflow phone gateway integration; max of 20 synthesize speech responses per intent.
- Play audio: Cloud Storage object URI in `gs://bucket-name/object-name` format. Only supported by the Dialogflow phone gateway integration; audio file specifications: a single channel (mono) of linear PCM audio (2 bytes / sample) at 8kHz; max of 20 play audio responses per intent.
- Transfer call: the telephone number to transfer to. Only supported by the Dialogflow phone gateway integration; only US telephone numbers are supported.
- Custom payload: JSON format defined in the platform's documentation; custom payload JSON must be limited to 24 levels of depth.
- You can add up to 10 ordered messages in each platform tab. Platform tabs can reuse default responses to avoid duplicates. Each platform supports a subset of response types.
- Parameter references can be used in responses to reference parameters from the end-user or from events.
- The source still has a Google Assistant response types section ("The Google Assistant integration provides many response message types.") that links the Google Assistant responses reference (https://developers.google.com/assistant/conversational/responses); that integration has since been removed (see the Deprecated line below). The complete message list is in the response message REST reference (https://docs.cloud.google.com/dialogflow/docs/reference/rest/v2/projects.agent.intents#Message).
- The source's custom payload sample is an indented block, shown here as `json`.
- Deprecated: the Dialogflow ES Google Assistant integration page says "Google Assistant Conversational Actions was sunsetted on June 13, 2023. At that time, this Dialogflow Google Assistant integration was removed." Source: https://docs.cloud.google.com/dialogflow/es/docs/integrations/aog (retrieved 2026-11-28). The Google Assistant / Actions on Google mentions on this page describe that removed integration and are historical.
- Source: https://docs.cloud.google.com/dialogflow/es/docs/intents-rich-messages (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [intents-responses.md](./intents-responses.md)
- [intents-actions-parameters.md](./intents-actions-parameters.md)
