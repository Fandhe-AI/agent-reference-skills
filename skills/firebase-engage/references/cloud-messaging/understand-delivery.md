---
source: https://firebase.google.com/docs/cloud-messaging/understand-delivery
---

# Message delivery reports and BigQuery export

Console reports, analytics labels, the FCM Data API, and BigQuery export of message events.

## Signature / Usage

Data API record (`androidDeliveryData`).

Adapted (not in the official docs): the missing closing brace is added.

```json
{
 "appId": "1:23456789:android:a93a5mb1234efe56",
 "date": {
   "year": 2021,
   "month": 1,
   "day": 1
 },
 "analyticsLabel": "foo",
 "data": {
   "countMessagesAccepted": "314159",
   "messageOutcomePercents": {
     "delivered": 71,
     "pending": 15
   },
  "deliveryPerformancePercents": {
     "deliveredNoDelay": 45,
     "delayedDeviceOffline": 11
   }
 }
}
```

Allow or deny delivery data export per app instance on web.

Adapted (not in the official docs): the web service worker API is imported from `firebase/messaging/sw`, where `getMessaging` is the public export, a comment says where `app` comes from, and the elided `userConsent` value is set to `false`.

```javascript
import { getMessaging, experimentalSetDeliveryMetricsExportedToBigQueryEnabled } from "firebase/messaging/sw";

// userConsent holds the decision of the user to give big query export consent.
// Replace false with the stored decision of the user.
const userConsent = false;

// app is the instance returned by initializeApp() in this service worker.
const messaging = getMessaging(app);

experimentalSetDeliveryMetricsExportedToBigQueryEnabled(messaging, userConsent);
```

BigQuery queries on the exported table:

```sql
SELECT app_name, COUNT(1)
FROM `project ID.firebase_messaging.data`
WHERE
  _PARTITIONTIME = TIMESTAMP('date as YYYY-MM-DD')
  AND event = 'MESSAGE_ACCEPTED'
  AND message_id != ''
GROUP BY 1;
```

```sql
SELECT
  TIMESTAMP_DIFF(
    end_timestamp, start_timestamp, MILLISECOND
  ) AS fanout_duration_ms,
  end_timestamp,
  start_timestamp
FROM (
    SELECT MAX(event_timestamp) AS end_timestamp
    FROM `project ID.firebase_messaging.data`
    WHERE
      _PARTITIONTIME = TIMESTAMP('date as YYYY-MM-DD')
      AND event = 'MESSAGE_ACCEPTED'
      AND bulk_id = your bulk id
  ) sent
  CROSS JOIN (
    SELECT event_timestamp AS start_timestamp
    FROM `project ID.firebase_messaging.data`
    WHERE
      _PARTITIONTIME = TIMESTAMP('date as YYYY-MM-DD')
      AND event = 'MESSAGE_ACCEPTED'
      AND bulk_id = your bulk id
      AND message_type = 'TOPIC'
  ) initial_message;
```

Adapted (not in the official docs): the missing closing parenthesis is added.

```sql
SELECT
  messages_sent,
  messages_delivered,
  messages_delivered / messages_sent * 100 AS percent_delivered
FROM (
    SELECT COUNT(DISTINCT CONCAT(message_id, instance_id)) AS messages_sent
    FROM `project ID.firebase_messaging.data`
    WHERE
      _PARTITIONTIME = TIMESTAMP('date as YYYY-MM-DD')
      AND event = 'MESSAGE_ACCEPTED'
  ) sent
  CROSS JOIN (
    SELECT COUNT(DISTINCT CONCAT(message_id, instance_id)) AS messages_delivered
    FROM `project ID.firebase_messaging.data`
    WHERE
      _PARTITIONTIME = TIMESTAMP('date as YYYY-MM-DD')
      AND (event = 'MESSAGE_DELIVERED'
      AND message_id
      IN (
        SELECT message_id FROM `project ID.firebase_messaging.data`
        WHERE
          _PARTITIONTIME = TIMESTAMP('date as YYYY-MM-DD')
          AND event = 'MESSAGE_ACCEPTED'
        GROUP BY 1
      ))
  ) delivered;
```

Adapted (not in the official docs): the unbalanced parenthesis before `event` is removed.

```sql
SELECT
  TIMESTAMP_DIFF(
    MAX(delivered_time), MIN(accepted_time), MILLISECOND
  ) AS latency_ms
FROM (
    SELECT event_timestamp AS accepted_time
    FROM `project ID.firebase_messaging.data`
    WHERE
      _PARTITIONTIME = TIMESTAMP('date as YYYY-MM-DD')
      AND message_id = 'your message id'
      AND instance_id = 'your instance id'
      AND event = 'MESSAGE_ACCEPTED'
  ) sent
  CROSS JOIN (
    SELECT event_timestamp AS delivered_time
    FROM `project ID.firebase_messaging.data`
    WHERE
      _PARTITIONTIME = TIMESTAMP('date as YYYY-MM-DD') AND
      message_id = 'your message id' AND instance_id = 'your instance id'
      AND event = 'MESSAGE_DELIVERED'
  ) delivered;
```

## Options / Props

| Report metric | Meaning |
| --- | --- |
| Sends | Enqueued or passed to a third-party service; may lag a couple of hours |
| Received (Android) | Received by the app (FCM SDK 18.0.1+) |
| Impressions (Android notifications) | Displayed while the app was in the background |
| Opens | Notification opened, background only |

| Export column | Description |
| --- | --- |
| `_PARTITIONTIME`, `event_timestamp`, `project_number` | Load day, server event time, sending project |
| `message_id`, `instance_id`, `bulk_id`, `topic` | Message, app instance (instance ID or FID), related-send group, topic |
| `message_type`, `sdk_platform`, `app_name` | Notification or data message (`TOPIC` marks the original topic send), platform, package or bundle id |
| `collapse_key`, `priority` (5 normal, 10 high), `ttl`, `analytics_label` | Delivery options and label |
| `event` | `MESSAGE_ACCEPTED`, `MESSAGE_DELIVERED`, `MISSING_REGISTRATIONS`, `UNAUTHORIZED_REGISTRATION`, `MISMATCH_SENDER_ID`, `QUOTA_EXCEEDED`, `INVALID_REGISTRATION`, `INVALID_PACKAGE_NAME`, `INVALID_APNS_CREDENTIAL`, `INVALID_PARAMETERS`, `PAYLOAD_TOO_LARGE`, `AUTHENTICATION_ERROR`, `INVALID_TTL`, `MESSAGE_RECEIVED_INTERNAL_ERROR` |

## Notes

- Reports and BigQuery export require Google Analytics; the Data API does not. Many statistics lag up to 24 hours. Reports cover Android and Apple FCM SDK messages with a notification payload and labeled data messages.
- Labels: `fcmOptions.analyticsLabel` (or the Android/APNs options), format `^[a-zA-Z0-9-_.~%]{1,50}$`, up to 100 unique labels per day. The Analytics SDK and data sharing must be enabled.
- Data API: Android only, aggregated by app, date, and label; percentages do not sum to 100%. 7 days of history delayed up to 5 days; rounded and thresholded. `priorityLowered` shows high messages lowered to normal. Fields include `droppedTooManyPendingMessages`, `droppedDeviceInactive`, `delayedMessageThrottled`; divide a delivery performance value by `delivered` to isolate delivered messages.
- Export setup: link BigQuery from the Integrations tab or the composer; initial propagation up to 48 hours, daily exports from 4:00 AM Pacific, backfill up to 30 days. Dataset location cannot be changed. Export is free; BigQuery pricing applies. Delivery events need Android SDK 20.1.0+, iOS 8.6.0+, or Web SDK 12.14.0+ and are off by default.
- Replace `project ID.firebase_messaging.data` and the placeholders in the queries. `MESSAGE_DELIVERED` rows exist only when export is enabled.
- Official example corrections: the delivered-percentage and latency queries have unbalanced parentheses, the Data API sample lacks a closing brace, and `getMessagingInSw` is not a public export of `firebase/messaging/sw` in `@firebase/messaging` 0.13.4.
- Omitted: the Android and iOS export code, and the other count and trace queries (by instance, message type, topic, or message id).
- Source: https://firebase.google.com/docs/cloud-messaging/understand-delivery (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Analyze with an AI agent](./fcm-bigquery-ai.md)
- [Manage registrations](./manage-tokens.md)
- [Android message priority](./android-message-priority.md)
