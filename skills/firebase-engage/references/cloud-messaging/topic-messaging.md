---
source: https://firebase.google.com/docs/cloud-messaging/topic-messaging
---

# Topic messaging

Send one message to all app instances that opted in to a topic, with quotas on subscriptions and fanout.

## Signature / Usage

Snippet taken from https://firebase.google.com/docs/cloud-messaging/send-topic-messages

```javascript
// The topic name can be optionally prefixed with "/topics/".
const topic = 'highScores';

const message = {
  data: {
    score: '850',
    time: '2:45'
  },
  topic: topic
};

// Send a message to devices subscribed to the provided topic.
getMessaging().send(message)
  .then((response) => {
    // Response is a message ID string.
    console.log('Successfully sent message:', response);
  })
  .catch((error) => {
    console.log('Error sending message:', error);
  });
```

## Options / Props

| Limit | Value |
| --- | --- |
| Subscribers per topic | Unlimited |
| Topics per app instance | 2000 |
| Batch subscription request | 1000 app instances |
| Subscription add/remove rate | 3,000 QPS per project (`429 RESOURCE_EXHAUSTED`; retry with exponential backoff) |
| Concurrent fanouts per project | 1,000; beyond that rejected or deferred |
| Fanout rate | Not adjustable; 10,000 QPS for a project is not uncommon but not guaranteed |

## Notes

- Suited to publicly available information such as weather alerts. Optimized for throughput rather than latency; for fast, secure delivery to single devices or small groups target registrations instead.
- Rejected topic publishes return `429 RESOURCE_EXHAUSTED` (`QUOTA_EXCEEDED`) with a `google.rpc.QuotaFailure` violation whose `subject` names the topic and `description` is `Topic quota exceeded.`
- Fanout capacity is shared per project across concurrent fanouts, so run one fanout at a time to maximize speed.
- The page has no code; the send example is borrowed.
- Source: https://firebase.google.com/docs/cloud-messaging/topic-messaging (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Manage topic subscriptions](./manage-topic-subscriptions.md)
- [Send to topics](./send-topic-messages.md)
- [Throttling and quotas](./throttling-and-quotas.md)
