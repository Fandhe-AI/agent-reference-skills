---
source: https://developers.cloudflare.com/r2/buckets/event-notifications/
---

# Event notifications

Send messages to a Cloudflare Queue when data in an R2 bucket changes. Consume with a consumer Worker or pull over HTTP.

## Signature / Usage

```sh
npx wrangler r2 bucket notification create <BUCKET_NAME> --event-type <EVENT_TYPE> --queue <QUEUE_NAME>
```

```sh
# Filter using prefix
npx wrangler r2 bucket notification create <BUCKET_NAME> --event-type <EVENT_TYPE> --queue <QUEUE_NAME> --prefix "<PREFIX_VALUE>"

# Filter using suffix
npx wrangler r2 bucket notification create <BUCKET_NAME> --event-type <EVENT_TYPE> --queue <QUEUE_NAME> --suffix "<SUFFIX_VALUE>"

# Filter using prefix and suffix. Both conditions will be used for filtering
npx wrangler r2 bucket notification create <BUCKET_NAME> --event-type <EVENT_TYPE> --queue <QUEUE_NAME> --prefix "<PREFIX_VALUE>" --suffix "<SUFFIX_VALUE>"
```

Message body:

```json
{
	"account": "3f4b7e3dcab231cbfdaa90a6a28bd548",
	"action": "CopyObject",
	"bucket": "my-bucket",
	"object": {
		"key": "my-new-object",
		"size": 65536,
		"eTag": "c846ff7a18f28c2e262116d6e8719ef0"
	},
	"eventTime": "2024-05-24T19:36:44.379Z",
	"copySource": {
		"bucket": "my-bucket",
		"object": "my-original-object"
	}
}
```

Cloudflare CLI (`cf`): find the queue ID with `cf queues list`, then add rules. For an unfiltered rule, use this command. To filter by prefix or suffix, use one of the filtered examples further below instead (choose one, do not run both):

```sh
cf auth login
cf r2 buckets event-notifications create <QUEUE_ID> \
  --bucket-name <BUCKET_NAME> \
  --rules '[{"actions":["PutObject","CopyObject","CompleteMultipartUpload"]}]'
```

The `create` command adds rules rather than replacing them. If you already added an unfiltered rule for the same queue and actions, R2 rejects a filtered rule that overlaps it. Find the unfiltered rule's ID, then delete only that rule.

**Omitting `--rule-ids` deletes all rules for that bucket and queue.**

```sh
cf r2 buckets event-notifications get <QUEUE_ID> --bucket-name <BUCKET_NAME>
cf r2 buckets event-notifications delete <QUEUE_ID> --bucket-name <BUCKET_NAME> --rule-ids <RULE_ID>
```

To filter by `prefix` or `suffix`, choose one of these examples or pass the contents of a JSON file with `--rules "$(cat rules.json)"`:

```sh
# Filter using prefix
cf r2 buckets event-notifications create <QUEUE_ID> \
  --bucket-name <BUCKET_NAME> \
  --rules '[{"actions":["PutObject","CopyObject","CompleteMultipartUpload"],"prefix":"<PREFIX_VALUE>"}]'

# Filter using suffix
cf r2 buckets event-notifications create <QUEUE_ID> \
  --bucket-name <BUCKET_NAME> \
  --rules '[{"actions":["PutObject","CopyObject","CompleteMultipartUpload"],"suffix":"<SUFFIX_VALUE>"}]'

# Filter using both prefix and suffix
cf r2 buckets event-notifications create <QUEUE_ID> \
  --bucket-name <BUCKET_NAME> \
  --rules '[{"actions":["PutObject","CopyObject","CompleteMultipartUpload"],"prefix":"<PREFIX_VALUE>","suffix":"<SUFFIX_VALUE>"}]'
```

## Options / Props

Event types:

| Event type | Description | Trigger actions |
| --- | --- | --- |
| `object-create` | Triggered when new objects are created or existing objects are overwritten. | `PutObject`, `CopyObject`, `CompleteMultipartUpload` |
| `object-delete` | Triggered when an object is explicitly removed from the bucket. | `DeleteObject`, `LifecycleDeletion` |

Message properties:

| Property | Type | Description |
| --- | --- | --- |
| `account` | String | The Cloudflare account ID that the event is associated with. |
| `action` | String | The type of action that triggered the event notification. Example actions include: `PutObject`, `CopyObject`, `CompleteMultipartUpload`, `DeleteObject`. |
| `bucket` | String | The name of the bucket where the event occurred. |
| `object` | Object | A nested object containing details about the object involved in the event. |
| `object.key` | String | The key (or name) of the object within the bucket. |
| `object.size` | Number | The size of the object in bytes. Note: not present for object-delete events. |
| `object.eTag` | String | The entity tag (eTag) of the object. Note: not present for object-delete events. |
| `eventTime` | String | The time when the action that triggered the event occurred. |
| `copySource` | Object | A nested object containing details about the source of a copied object. Note: only present for events triggered by `CopyObject`. |
| `copySource.bucket` | String | The bucket that contained the source object. |
| `copySource.object` | String | The name of the source object. |

## Notes

- Source: https://developers.cloudflare.com/r2/buckets/event-notifications/ (cloudflare-docs production `71961e3c3c7862e3c5f3cad99e20e1c41f1a3466`, retrieved 2026-12-24). Official pages now show `cf` next to Wrangler (`wrangler r2 bucket notification create ... --queue <QUEUE_NAME>`); `cf` takes the queue ID and a JSON `--rules` array (or `--rules "$(cat rules.json)"`).
- Prerequisites: an existing bucket, an existing queue, and a consumer Worker or HTTP pull enabled on the queue. Dashboard: bucket **Settings** > **Event notifications** > **Add notification**.
- Up to 100 event notification rules per bucket. Rules without prefix/suffix apply to all objects.
- Queues per-queue throughput is 5,000 messages per second; split rules across multiple queues beyond that.
- Overlapping or conflicting rules that could trigger multiple notifications for one event are not allowed (e.g. an `object-create` rule without prefix plus another `object-create` rule with prefix `images/`).
- Cloudflare Queues is covered by the cloudflare-stateful skill (https://developers.cloudflare.com/queues/).

## Related

- [Event subscriptions](./platform-event-subscriptions.md)
- [Object lifecycles](./buckets-object-lifecycles.md)
