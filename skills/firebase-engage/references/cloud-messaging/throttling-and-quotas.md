---
source: https://firebase.google.com/docs/cloud-messaging/throttling-and-quotas
---

# Throttling and quotas

Downstream quotas, per-device limits, and how to tell apart `429 RESOURCE_EXHAUSTED` errors.

## Signature / Usage

The quota counts messages, not requests, so a multicast consumes one unit per target. Snippet taken from https://firebase.google.com/docs/cloud-messaging/send/admin-sdk

Adapted (not in the official docs): each failure is reported by input index and error code instead of printing the registrations, and a rejected call is caught.

```javascript
// These Firebase Installation IDs (FIDs) come from the client FCM SDKs.
const fids = [
  'YOUR_REGISTERED_FID_1',
  // ...
  'YOUR_REGISTERED_FID_N'
];

const message = {
  data: {score: '850', time: '2:45'},
  fids: fids,
};

getMessaging().sendEachForMulticast(message)
  .then((response) => {
    console.log(response.successCount + ' messages were sent successfully');
    if (response.failureCount > 0) {
      const failedFids = [];
      response.responses.forEach((resp, idx) => {
        if (!resp.success) {
          failedFids.push(fids[idx]);
          console.error('Send failed, input index', idx, resp.error.code);
        }
      });
      // Use failedFids to retry or clean up; do not log the values.
    }
  })
  .catch((error) => {
    console.error('Error sending messages:', error);
  });
```

## Options / Props

| Quota or limit | Value | Distinguishing response |
| --- | --- | --- |
| Downstream send quota | 600k messages per minute per project (default) | Standard `429 RESOURCE_EXHAUSTED` |
| Topic publish / fanout | 1,000 concurrent fanouts per project | `google.rpc.QuotaFailure`, subject names the topic, `Topic quota exceeded.` |
| Topic subscription rate | 3,000 QPS per project | `429` on subscription management calls |
| Single device (Android) | 240 messages per minute, 5,000 per hour | `Device quota exceeded.` |
| APNs / Web Push | Third-party limits | `Too many requests to APNs for this device token.` or `Quota exceeded.` |
| Overload / DoS protection | — | `429`; the response may omit `FcmError` details and may include a `retry-after` header |
| Collapsible messages | Burst of 20 per app per device, refill 1 every 3 minutes | Delayed delivery |

## Notes

- Client errors (4xx except 429) count against the quota; quota minutes are not aligned to the clock, so graphs can show 429s below quota.
- Monitor in the Google Cloud console: APIs & Services, Firebase Cloud Messaging API, Quota & System Limits (row Send requests per minute).
- Quota increase (up to +25%): usage regularly at least 80% for 5 consecutive minutes a day, client error ratio under 5%, and scale best practices followed.
- Temporary quota for a launch or event: ask Firebase Support at least 15 days ahead (30 days above 18M messages per minute), at most 2 events and 30 days total per year. [Troubleshooting](./troubleshooting.md) instead says events up to 1 month and filing at least 1 month ahead.
- Do not send near the per-device maximum routinely. For iOS an error is returned above APNs limits.
- The page has no code; the multicast above is borrowed.
- Source: https://firebase.google.com/docs/cloud-messaging/throttling-and-quotas (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Scaling](./scale-fcm.md)
- [Topic messaging](./topic-messaging.md)
- [Error codes](./error-codes.md)
