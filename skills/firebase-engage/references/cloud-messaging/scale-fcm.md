---
source: https://firebase.google.com/docs/cloud-messaging/scale-fcm
---

# Scaling and retries

Smooth traffic spikes, retry safely, and roll out large changes gradually.

## Signature / Usage

Batch up to 500 messages per call. Snippet taken from https://firebase.google.com/docs/cloud-messaging/send/admin-sdk

```javascript
// Create a list containing up to 500 messages.
const messages = [
  {
    notification: { title: 'Price drop', body: '5% off all electronics' },
    fid: 'YOUR_REGISTERED_FID', // Using FID (Recommended)
  },
  {
    notification: { title: 'Price drop', body: '2% off all books' },
    token: 'YOUR_REGISTRATION_TOKEN', // Using token (Deprecated)
  },
  {
    notification: { title: 'Price drop', body: '10% off all shoes' },
    topic: 'readers-club',
  }
];

getMessaging().sendEach(messages)
  .then((response) => {
    console.log(response.successCount + ' messages were sent successfully');
  });
```

## Options / Props

| Status | Retry behavior |
| --- | --- |
| 400, 401, 403, 404 | Abort; do not retry |
| 429 | Wait for `retry-after` if present, else exponential backoff with jitter, minimum initial delay 60 seconds |
| 500 | Exponential backoff |
| Timeout | Set at least a 10 second timeout on sends before retrying |

| Practice | Detail |
| --- | --- |
| Minimum wait | At least 10 seconds before retrying a failed request |
| Maximum interval | Drop requests that are no longer timely; still failing after 60 minutes means misclassification or an outage |
| Avoid spikes | Ramp from 0 to max RPS over at least 60 seconds; avoid 2 minutes around :00, :15, :30, :45 |
| Rollouts | 1% to 5%, 10%, 25%, 50%, 75%, 100%, soak 1 day to 1 week per step, smooth each step over at least an hour, with a rollback plan |

## Notes

- Spike causes: on-the-hour traffic, retry amplification, abrupt new traffic, using all quota tokens at the start of a window, special events.
- Schedule calendar-style notifications locally in the app and use FCM to sync.
- The Admin SDK implements exponential backoff.
- Contact Firebase Support when default quotas are insufficient, or before changing send patterns within 3 months at 100,000 RPS globally or 30,000 RPS continentally.
- The page has no code; the batch send above is borrowed.
- Source: https://firebase.google.com/docs/cloud-messaging/scale-fcm (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Throttling and quotas](./throttling-and-quotas.md)
- [Send with the Admin SDK](./send-admin-sdk.md)
