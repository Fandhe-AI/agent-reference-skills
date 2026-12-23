---
source: https://firebase.google.com/docs/cloud-messaging/encryption
---

# End-to-end encryption

Encrypt sensitive `data` payloads on your server and decrypt in the app.

## Signature / Usage

Before encryption:

```json
{
  "token": "DEVICE_REGISTRATION_TOKEN",
  "data": {
    "sender": "user123",
    "message_body": "Your 2FA code is 555-123",
    "timestamp": "1661299200"
  }
}
```

After encryption:

```json
{
  "token": "DEVICE_REGISTRATION_TOKEN",
  "data": {
    "encrypted_payload": "aG9va2Vk...so much encrypted gibberish...ZW5jcnlwdA=="
  }
}
```

## Options / Props

| Approach | Description |
| --- | --- |
| Transport security | TLS protects data in transit between server, FCM backends, and devices; it is not end to end |
| End-to-end encryption | You encrypt before sending and decrypt in the app; use data messages (notification payloads cannot be decrypted before display) |
| Fetch from server | Send an empty data message as a signal and fetch content from your server |

## Notes

- FCM provides no built-in end-to-end encryption; libraries or protocols such as Capillary or DTLS can be used.
- Never store encryption keys in the APK or shared storage.
- Fetching from your server can exceed the few seconds available before backgrounding; consider showing a generic notification first and updating it.
- The snippets show `message` contents without the enclosing `message` object, as in the official page.
- Source: https://firebase.google.com/docs/cloud-messaging/encryption (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Message types](./customize-messages-set-message-type.md)
- [Send with AndroidConfigV2](./send-v2-api.md)
