---
source: https://firebase.google.com/docs/firestore/real-time_queries_at_scale
---

# Real-time queries at scale

Guidance for serverless apps with high write rates or many concurrent listeners.

## Signature / Usage

Example data in a `chatroom` collection:

```
collection chatroom:
    document message1:
      from: 'Sparky'
      message: 'Welcome to Cloud Firestore!'

    document message2:
      from: 'Santa'
      message: 'Presents are coming'
```

A listener receives changes in real time:

Snippet taken from https://firebase.google.com/docs/firestore/query-data/listen

```js
import { doc, onSnapshot } from "firebase/firestore";

const unsub = onSnapshot(doc(db, "cities", "SF"), (doc) => {
    console.log("Current data: ", doc.data());
});
```

## Options / Props

| Practice | Why |
| --- | --- |
| Choose a location close to users | Lowers latency |
| Enable offline persistence | Keeps the app usable on poor connections |
| Keep documents and write operations small | Listeners are notified faster; large batches can raise notification latency |
| Spread data over smaller collections with lower write rates | A listener on a large collection may connect to many servers, even with a filter |
| Keep polling queries fast and result sets small | A new or re-polling listener loads the whole result set first |
| Favor long-lived listeners | Often cheapest: you pay for documents returned, not for the connection |
| Lower-frequency one-shot queries for very high data rates | Listeners may not suit many documents per second over a long time |

## Notes

- A listener runs a polling query first (checked against Security Rules), then switches to listen mode. All mobile and web reads follow this model.
- A listener can fall back to polling after load rebalancing, hotspots that delay writes, or server restarts.
- Committed changes go through an internal changelog that preserves order; subscription handlers match them against active queries.
- Changelogs split automatically as write traffic grows, which takes minutes. With well-distributed keys, throughput can double every few minutes; follow the [ramp-up guidance](https://firebase.google.com/docs/firestore/best-practices#ramping_up_traffic).
- Write hotspots or lock contention also slow reads and listeners.
- Backend-only databases can disable real-time updates to improve write throughput and tail latency.
- Analyze hotspots with [Key Visualizer](https://firebase.google.com/docs/firestore/key-visualizer/key-visualizer).
- Source: https://firebase.google.com/docs/firestore/real-time_queries_at_scale (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Realtime listeners](./query-data-listen.md)
- [Sharding timestamps](./solutions-shard-timestamp.md)
