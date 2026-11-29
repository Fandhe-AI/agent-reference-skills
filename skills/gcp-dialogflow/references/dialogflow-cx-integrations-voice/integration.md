---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/integration
---

# Dialogflow CX Integrations Overview

Dialogflow CX provides several built-in integrations with other conversation platforms. An integration supplies the user interface to the end user and calls the API for you; you build the agent and optionally implement a webhook service. Each integration handles interactions in a platform-specific way, so see the integration's own documentation.

## Signature / Usage

### Phone Gateway webhook payload

The Dialogflow CX Phone Gateway built-in integration populates the `WebhookRequest.payload` field of a configured webhook with the caller ID of the end user:

```text
"payload": {
  "telephony": {
    "caller_id": "+18558363987"
  }
}
```

## Notes

- The GitHub link `https://github.com/GoogleCloudPlatform/dialogflow-integrations/tree/main/cx/` is the source's own link to the repository's default branch (`main`), not to a commit or tag; no commit is pinned here, so the linked files can change after the retrieval date (2026-11-28).
### Integration types

- Partner telephony integrations: created by Google partners in collaboration with Google. Google provides no support for them; contact the integration owner. You enable them from Dialogflow CX, followed by the configuration steps required by the partner. Available: AudioCodes, Avaya, Twilio, Voximplant.
- Dialogflow CX built-in integrations: fully supported by Dialogflow CX and configured with the Dialogflow CX console. Available: Dialogflow CX Phone Gateway ([phone-gateway.md](./phone-gateway.md)), Dialogflow CX Messenger ([dialogflow-messenger.md](./dialogflow-messenger.md)), Messenger from Meta, Workplace from Meta, LINE, Slack, Google Chat.
- Google-contributed open source integrations: you can fork, modify and publish your own. Available under `https://github.com/GoogleCloudPlatform/dialogflow-integrations/tree/main/cx/`: Azure Bot Service and Microsoft Teams (`azure-bot-service`), Discord (`discord`), Google Chat (`google-chat`), ServiceNow (`servicenow`), Slack (`slack`), Spark (`spark`), Telegram (`telegram`), Twilio (`twilio`), Twitter (`twitter`), Viber (`viber`).
- Avatar integrations: Soul Machines.
- Independent integrations: not built-in, created by other organizations and individuals; Google provides no support for them (contact the integration owner). You can also create a custom integration with the Dialogflow CX API.

### Other notes

- When using a third party integration, requests and end-user data are sent to both Google and the third party. The terms of service, SLA, pricing and quotas for your agent edition apply to Google's handling of these requests; the third party's apply to its handling.
- Each partner and built-in integration has its own page under `https://docs.cloud.google.com/dialogflow/cx/docs/concept/integration/` (for example `.../integration/twilio`, `.../integration/slack`).
- The source has no code block; the snippet is borrowed from the Phone Gateway page.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/integration (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/dialogflow/cx/docs/concept/integration/phone-gateway

## Related

- [phone-gateway.md](./phone-gateway.md)
- [dialogflow-messenger.md](./dialogflow-messenger.md)
- [sip-trunk-overview.md](./sip-trunk-overview.md)
- [dtmf.md](./dtmf.md)
