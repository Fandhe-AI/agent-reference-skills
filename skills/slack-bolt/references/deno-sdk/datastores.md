---
source: https://docs.slack.dev/tools/deno-slack-sdk/guides/using-datastores
---

# Datastores

Slack-hosted, DynamoDB-backed NoSQL storage for workflow apps.

## Signature / Usage

```js
// /datastores/drafts.ts
import { DefineDatastore, Schema } from "deno-slack-sdk/mod.ts";

export default DefineDatastore({
  name: "drafts",
  primary_key: "id",
  attributes: {
    id: {
      type: Schema.types.string,
    },
    created_by: {
      type: Schema.slack.types.user_id,
    },
    message: {
      type: Schema.types.string,
    },
  },
});
```

Add it to the manifest with both scopes (excerpts of `Manifest`; `DraftDatastore` and `AnnouncementDatastore` are imported datastore definitions):

```js
  datastores: [DraftDatastore, AnnouncementDatastore], // Add the datastore to this list
```

```js
    "datastore:read",
    "datastore:write",
```

Import and export with the CLI:

Adapted (not in the official docs): the file flags start with two hyphens.

```
slack datastore bulk-put '{"datastore": "running_datastore"}' --from-file /path/to/file.jsonl
```

Adapted (not in the official docs): the file flag starts with two hyphens.

```
slack datastore query '{"datastore": "running_datastore"}' --to-file /path/to/file.jsonl
```

## Options / Props

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `primary_key` | String | yes | A defined attribute used as the unique key |
| `name` | String | yes | Datastore identifier |
| `attributes` | Object | yes | Column definitions |
| `time_to_live_attribute` | String | no | `Schema.slack.types.timestamp` attribute that expires items |

Attribute types: custom types, Slack types, and `array`, `boolean`, `integer`, `number`, `object`, `string`.

## Notes

- Built-in Slack types are not nullable; use a string attribute if the value must be cleared.
- Local (`slack run`) and deployed (`slack deploy`) data are completely separate.
- Removing a datastore or attribute can lose data and may require `--force` on redeploy. To recreate one (for example after a primary key change): try `--force`, or remove it from the manifest, deploy, redefine, and deploy again.
- Never put untrusted data into query expressions; sanitize user strings.
- `slack datastore count` counts matching items.
- Errors: check that the primary key is a string, the datastore and both scopes are in the manifest, and field names match the definition.
- Typed calls use `typeof X.definition` as the generic type, checking `datastore` against `name` and `item` against `attributes`.
- Corrected from the official docs: the guide prints the file flags with a long dash plus a hyphen, which the CLI does not accept; the `datastore bulk-put` and `datastore query` references list `--from-file` and `--to-file`.
- Corrected from the official docs: the guide marks `name` and `attributes` as optional and lists an `int` type; the SDK types require both properties and name the type `integer` (https://github.com/slackapi/deno-slack-sdk/blob/main/src/datastore/types.ts, https://github.com/slackapi/deno-slack-sdk/blob/main/src/schema/schema_types.ts).
- Source inconsistency: the text refers to `DraftDatastore.datastore` although the code uses `DraftDatastore.name`.

## Related

- [Datastore operations](./datastore-operations.md)
- [Data types and custom types](./types.md)
