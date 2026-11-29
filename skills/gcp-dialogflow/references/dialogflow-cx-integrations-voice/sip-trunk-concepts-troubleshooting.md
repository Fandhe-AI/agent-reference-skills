---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/integration/sip-trunk/concepts-troubleshooting
---

# SIP Trunk: Configuration Concepts and Troubleshooting

Integration-specific configuration for the SBC to Google Telephony Platform (GTP) SIP trunk: telephony network requirements, supported SBCs and protocols, setting parameters on a conversation, hang-up handling, allowing calls from the SBC only, and the troubleshooting artifacts Google may ask for. SIP headers and call transfer are in [sip-trunk-concepts-troubleshooting-headers.md](./sip-trunk-concepts-troubleshooting-headers.md).

## Signature / Usage

### `Call-Info` header expected in the SIP debug trace

The SIP debug trace should show the customer `Call-Info` SIP header inserted in this format:

```text
Call-Info: <http://dialogflow.googleapis.com/v2beta1/projects/$PROJECT_ID/conversations/$CONVERSATION_ID>;purpose=Goog-ContactCenter-Conversation
```

Example:

```text
Call-Info: <http://dialogflow.googleapis.com/v2beta1/projects/gcp-project-id-12345/conversations/CID-297363723_79131759_799783510>;purpose=Goog-ContactCenter-Conversation
```

## Options / Props

### Supported SBC vendors or models

| Vendors and Models | Firmware Versions (SIPREC, SIP) |
|---|---|
| AudioCodes VE SBC | v7.60A.100.022 ([SIPREC](https://docs.cloud.google.com/static/dialogflow/cx/docs/data/audiocodes_siprec.pdf), [SIP](https://docs.cloud.google.com/static/dialogflow/cx/docs/data/audiocodes_sip_agent_handoff.pdf)) |
| Avaya Session Border Controller for Enterprise | v10.2.1.1-104-25336 ([SIPREC](https://docs.cloud.google.com/static/dialogflow/cx/docs/data/avaya_siprec.pdf), [SIP](https://docs.cloud.google.com/static/dialogflow/cx/docs/data/avaya_sip_agent_handoff.pdf)) |
| Oracle E-SBC Acme Packet 4600 | SCZ9.3.0 GA (Build 46) ([SIPREC](https://docs.cloud.google.com/static/dialogflow/cx/docs/data/oracle_siprec.pdf), [SIP](https://docs.cloud.google.com/static/dialogflow/cx/docs/data/oracle_sip_agent_handoff.pdf)) |
| Ribbon Swe Core SBC | v12.01.07R000 ([SIPREC](https://docs.cloud.google.com/static/dialogflow/cx/docs/data/ribbon_siprec.pdf), [SIP](https://docs.cloud.google.com/static/dialogflow/cx/docs/data/ribbon_sip_agent_handoff.pdf)) |
| Cisco Unified Border Element (CUBE) | v17.15.4 ([SIPREC](https://docs.cloud.google.com/static/dialogflow/cx/docs/data/cisco_siprec.pdf), [SIP](https://docs.cloud.google.com/static/dialogflow/cx/docs/data/cisco_sip_agent_handoff.pdf)) |

### Supported SBC signaling and media protocols

| Protocol | Value |
|---|---|
| Signaling Protocol | SIP over TLS (SRTP) |
| Media | SRTP (Secure Real-time Transport Protocol) |
| Media Encryption | SDES (Security Descriptions for SDP) |
| Media Cipher Suite Supported | AES_CM_128_HMAC_SHA1_80, AEAD_AES_256_GCM |
| Media Codecs Supported | G.711 µ-law (PCMU), G.711 A-law (PCMA), Opus |

## Notes

### Telephony network requirements

- If your network filters outbound traffic, allow outbound traffic for SIP signaling and media streaming.
- SIP signaling: allow the whole IP range `74.125.88.128/25` (TCP) over port 5672. For a more restrictive rule set, restrict SIP signaling to one regionalized GTP SIP server: US region `us.telephony.goog` (74.125.88.132), EU region `eu.telephony.goog` (74.125.88.133), APAC region `ap.telephony.goog` (74.125.88.134), South America region `sa.telephony.goog` (74.125.88.135).
- RTP media: allow traffic destined to the CIDR IP range `74.125.39.0/24`. The ports required for media are usually only 16384-32767 (TCP+UDP), but this port range can be expanded in the future.

### Other configuration

- The SBC table lists the minimum supported firmware versions certified to work with SIP integration; later firmware versions in the same major firmware patch series are also certified. The firmware column links a SIPREC and a SIP integration PDF per vendor.
- Set additional parameters on a conversation with the `MatchIntentRequest` RPC: set `query_params.parameters` to the key-value pairs and `query_input.text` to `Setting parameters`. Make the call after the 200 OK response for the initial SIP INVITE (the conversation then exists); the session ID is the conversation ID from the `Call-Info` header in the INVITE.
- Hang-up: the BiDi API (`use_bidi_streaming=True` in the conversation profile) supports triggering a tool call within a playbook or a webhook call within a flow when the remote caller hangs up. When Dialogflow CX receives a SIP BYE, `sys.remote-call-disconnected` is triggered; create a handler with this event name.
- Allow calls from SBC only: to decline calls from the PSTN, update the `PhoneNumber` object to specify the `allowedSipTrunks` message (a list of specific SIP trunk IDs; created with an empty list, any SIP trunk is allowed). For a private interconnect, provide the carrier ID provisioned by the Google Telephony team.

### Troubleshooting

- Artifacts Google may ask for (SIP OPTIONS ping and test calls): a network packet capture, and a SIP debug trace showing the full header and SIP SDP (Call-ID value, `Call-Info` value if it exists).
- The packet capture must show a complete 3-way TCP handshake (SYN, SYN-ACK, ACK) between the SBC and GTP SIP servers over TCP port 5672. If TCP fails: your network blocks outbound traffic, traffic isn't sent to a regionalized GTP SIP server, or it isn't sent over TCP port 5672.
- It must also show a complete TLS handshake: the SBC initiates TLS v1.2 or later and a "Client Hello", GTP responds with "Server Hello", mutual TLS authentication occurs (GTP presents its server certificate, which the SBC authenticates; the SBC sends its client certificate, which GTP authenticates), an encrypted channel is established ("Encrypted Handshake Message") and "Application Data" is transmitted. If TLS fails: the SIP trunk hasn't been created on the GTP side, the trunk's configured FQDN doesn't match the FQDN in the SBC's TLS certificate (CN or SAN), the TLS version isn't supported (only 1.2 or later), the requested cipher suite isn't supported, or the TLS certificate provider is untrusted.
- The SIP debug trace should show the phone number in E.164 format (+16501234567), public IP addresses in the request URI and other SIP header fields such as To, From and Via, and in the SDP connection information (`c=`); private IP addresses are rejected. Send the end user stream first, then the human agent's media stream, because GTP treats the first media stream as the end user by default.
- SIP error responses: a 400-class error (for example 488 Not Acceptable Here) indicates that GTP rejected a SIP header or SIP media SDP configuration; a 600-class error (such as SIP 603 Declined Error) indicates a quota-related issue (see the Dialogflow quotas and limits page to request an increase).

### Other notes

- The `Call-Info` URL is written with `http://` exactly as in the source.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/integration/sip-trunk/concepts-troubleshooting (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [sip-trunk-concepts-troubleshooting-headers.md](./sip-trunk-concepts-troubleshooting-headers.md)
- [sip-trunk-overview.md](./sip-trunk-overview.md)
- [sip-trunk-cloud-setup.md](./sip-trunk-cloud-setup.md)
- [phone-gateway.md](./phone-gateway.md)
