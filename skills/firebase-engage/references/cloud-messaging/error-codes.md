---
source: https://firebase.google.com/docs/cloud-messaging/error-codes
---

# Error codes

HTTP v1 REST error codes and Admin SDK `messaging/*` codes with resolutions.

## Signature / Usage

Invalid value in a data message:

```json
{
  "error": {
    "code": 400,
    "message": "Invalid value at 'message.data[0].value' (TYPE_STRING), 12",
    "status": "INVALID_ARGUMENT",
    "details": [
      {
        "@type": "type.googleapis.com/google.rpc.BadRequest",
        "fieldViolations": [
          {
            "field": "message.data[0].value",
            "description": "Invalid value at 'message.data[0].value' (TYPE_STRING), 12"
          }
        ]
      }
    ]
  }
}
```

Invalid registration token:

```json
{
  "error": {
    "code": 400,
    "message": "The registration token is not a valid FCM registration token",
    "status": "INVALID_ARGUMENT",
    "details": [
      {
        "@type": "type.googleapis.com/google.firebase.fcm.v1.FcmError",
        "errorCode": "INVALID_ARGUMENT"
      }
    ]
   }
}
```

## Options / Props

| HTTP v1 code | HTTP | Meaning and resolution |
| --- | --- | --- |
| `UNSPECIFIED_ERROR` | — | No more information available |
| `INVALID_ARGUMENT` | 400 | Invalid registration, package name, data key, TTL, or message too big. Check the token is not truncated; payload limit 4096 bytes (2048 for topics); data keys must not be `from`, `message_type`, or start with `google` or `gcm`; `ttl` 0 to 2,419,200 seconds |
| `UNREGISTERED` | 404 | Instance unregistered or token no longer valid (uninstall, unregistration, expiry, app update). Remove the token and stop sending to it |
| `SENDER_ID_MISMATCH` | 403 | The sender ID differs from the one the token is tied to |
| `QUOTA_EXCEEDED` | 429 | Message, device, or topic rate exceeded (`google.rpc.QuotaFailure`). Back off exponentially, minimum initial delay 1 minute for message and topic rates; reduce device sends |
| `UNAVAILABLE` | 503 | Server overloaded. Honor `Retry-After`, use exponential backoff with jitter; abusive senders risk denylisting |
| `INTERNAL` | 500 | Retry; if persistent contact Firebase support |
| `THIRD_PARTY_AUTH_ERROR` | 401 | APNs certificate or web push auth key missing or invalid (Apple or web push targets) |
| `THIRD_PARTY_PERMISSION_DENIED` | 403 | Web push service denied permission; check web push credentials match the subscription |

| Admin SDK code (`messaging/...`) | Meaning |
| --- | --- |
| `invalid-argument`, `invalid-recipient`, `invalid-payload`, `invalid-options` | Invalid value; the message has details |
| `invalid-data-payload-key` | Reserved key in `data` |
| `payload-size-limit-exceeded` | 4096 bytes for most messages, 2048 for topic messages (keys and values) |
| `invalid-registration-token` | Token malformed or truncated (topic management; sends return `invalid-argument`) |
| `registration-token-not-registered` | Token no longer registered; delete it |
| `installation-id-not-registered` | FID no longer registered; delete it |
| `invalid-package-name` | Token package differs from `restrictedPackageName` |
| `message-rate-exceeded`, `device-message-rate-exceeded`, `topics-message-rate-exceeded` | Rate too high; reduce and do not retry immediately |
| `topics-subscription-rate-exceeded` | Too many subscription requests for a topic |
| `too-many-topics` | Token already subscribed to the maximum number of topics |
| `third-party-auth-error` | APNs certificate or web push auth key missing, invalid, or expired |
| `mismatched-credential` | On sends: the credential lacks permission or belongs to another project |
| `authentication-error` | SDK could not authenticate. Also returned when topic management is denied: it needs `cloudmessaging.topicSubscriptions.create` and `.delete` (`roles/firebasecloudmessaging.admin`) |
| `server-unavailable` | Retry honoring `Retry-After` with jittered backoff |
| `internal-error`, `unknown-error` | Server error; retry or report |

## Notes

- Both sample responses have code 400 and status `INVALID_ARGUMENT`; `details[].@type` tells them apart (`google.rpc.BadRequest` for request values, `google.firebase.fcm.v1.FcmError` for FCM errors).
- The official Admin table omits `messaging/installation-id-not-registered`, which `firebase-admin` 14.7.0 defines in `MessagingErrorCode` and returns for an unregistered `fid` target.
- Official payload limits differ between pages: [message types](./customize-messages-set-message-type.md) says 4096 bytes for both types, this page says 2048 bytes for topic messages, and [troubleshooting](./troubleshooting.md) lists notifications up to 2kb.
- Corrected against `firebase-admin` 14.7.0 (`messaging/error.js`): the official table lists `messaging/invalid-apns-credentials`, which the SDK does not define; `THIRD_PARTY_AUTH_ERROR` becomes `messaging/third-party-auth-error`. The table also puts missing topic permissions under `mismatched-credential`, but topic management maps `PERMISSION_DENIED` to `messaging/authentication-error`.
- HTTP v1 sends in 14.7.0 map `INVALID_ARGUMENT` to `messaging/invalid-argument` and both `QUOTA_EXCEEDED` and `RESOURCE_EXHAUSTED` to `messaging/message-rate-exceeded`, so do not wait for the more specific token, device, or topic codes on a send.
- Official pages describe the reserved data keys differently (`gcm` as a whole key, or the prefixes `google.` and `gcm.notification.`); avoiding every key that starts with `google` or `gcm` satisfies all of them.
- Source: https://firebase.google.com/docs/cloud-messaging/error-codes (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Manage registrations](./manage-tokens.md)
- [Throttling and quotas](./throttling-and-quotas.md)
- [Troubleshooting](./troubleshooting.md)
