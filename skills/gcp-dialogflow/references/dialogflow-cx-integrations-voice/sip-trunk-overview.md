---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/integration/sip-trunk/overview
---

# SIP Trunk Telephony Integration Overview

Send audio data to Conversational AI with a telephony-based integration by establishing telephony connectivity to Google's SIP endpoints, hosted by the Google Telephony Platform (GTP). This integrates your Session Border Control (SBC) system with GTP to make voice data available in Conversational Agents. The process has two main components: set up your Conversational AI Google Cloud project, and configure and validate your SBC.

## Signature / Usage

### Conversation ID header set by the SBC

One of the SBC steps is to configure SIP headers for Conversational AI conversations. The `Call-Info` header format:

```text
Call-Info: <http://dialogflow.googleapis.com/v2beta1/projects/$PROJECT_ID/conversations/$CONVERSATION_ID>;purpose=Goog-ContactCenter-Conversation
```

## Notes

### Conversational AI Google Cloud project setup

- Define a Conversational AI Google Cloud project.
- Complete the allowlist process for the Google Cloud project for Conversational AI SBC integration.
- Configure Dialogflow, Conversational AI conversation profile, and phone number.
- Optional: request a quota increase for the Dialogflow CX Phone Gateway call length.
- Optional: enable audit logging for the Dialogflow API.

### SBC configuration and validation

- Review supported SBC vendors and firmware versions.
- Configure supported SBC signaling and media protocols.
- Configure the SBC TLS settings.
- Create a SIP trunk on GTP.
- Review telephony connectivity network requirements.
- Configure the SBC for a SIP connection to GTP.
- Perform a SIP connectivity test with a SIP OPTIONS ping.
- Configure SIP headers for Conversational AI conversations.
- Perform test calls.
- Review the Dialogflow conversation history.
- Optional: review the Google Cloud Logs Explorer.

### Other notes

- The SBC configuration pages (`sbc-config`) are linked from the source but are not part of this category. Project setup is in [sip-trunk-cloud-setup.md](./sip-trunk-cloud-setup.md); supported vendors, protocols, network requirements and troubleshooting are in [sip-trunk-concepts-troubleshooting.md](./sip-trunk-concepts-troubleshooting.md); SIP headers are in [sip-trunk-concepts-troubleshooting-headers.md](./sip-trunk-concepts-troubleshooting-headers.md).
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/integration/sip-trunk/overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/dialogflow/cx/docs/concept/integration/sip-trunk/concepts-troubleshooting

## Related

- [sip-trunk-cloud-setup.md](./sip-trunk-cloud-setup.md)
- [sip-trunk-concepts-troubleshooting.md](./sip-trunk-concepts-troubleshooting.md)
- [sip-trunk-concepts-troubleshooting-headers.md](./sip-trunk-concepts-troubleshooting-headers.md)
- [integration.md](./integration.md)
