---
source:
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/adding-items-to-a-datastore
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/retrieving-items-from-a-datastore
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/deleting-items-from-a-datastore
---

# Datastore operations

Writing, reading, querying, counting, and deleting items with `client.apps.datastore.*`.

## Signature / Usage

Create or replace (excerpt; `DraftDatastore`, `DraftStatus`, `draftId`, `client`, and `inputs` are defined elsewhere):

Adapted (not in the official docs): the failure check returns a shortened error message.

```js
    const putResp = await client.apps.datastore.put<
      typeof DraftDatastore.definition
    >({
      datastore: DraftDatastore.name,
      item: {
        id: draftId,
        created_by: inputs.created_by,
        message: inputs.message,
        channels: inputs.channels,
        channel: inputs.channel,
        icon: inputs.icon,
        username: inputs.username,
        status: DraftStatus.Draft,
      },
    });

    if (!putResp.ok) {
      return { error: `Failed to store the draft: ${putResp.error}` };
    }
```

Update only some attributes (excerpt; `DraftDatastore`, `id`, `message`, and `client` are defined elsewhere):

Adapted (not in the official docs): the failure message is shortened, reads `updateResp.error`, and is returned instead of only logged.

```js
  const updateResp = await client.apps.datastore.update({
    datastore: DraftDatastore.name,
    item: {
      id: id,
      message: message, // This call will update only the message of the draft announcement
    },
  });
  if (!updateResp.ok) {
    return { error: `Failed to update the draft: ${updateResp.error}` };
  }
```

Query with a filter expression (excerpt; `client` comes from the function handler):

Adapted (not in the official docs): the result is checked.

```javascript
const result = await client.apps.datastore.query({
    datastore: "drafts",
    expression: "contains (#message_term, :message)",
    expression_attributes: { "#message_term": "message" },
    expression_values: { ":message": "timesheet" },
});
if (!result.ok) {
    return { error: `Failed to query drafts: ${result.error}` };
}
```

Paginate (excerpt of a helper function; `client`, `cursor`, `items`, `expressions`, `RunningDatastore`, `RUN_DATASTORE`, and the `DatastoreQueryResponse` type are defined elsewhere):

```javascript
    do {
        const runs: DatastoreQueryResponse<typeof RunningDatastore.definition> =
            await client.apps.datastore.query < typeof RunningDatastore.definition > ({
                datastore: RUN_DATASTORE,
                cursor,
                ...expressions,
            });

        if (!runs.ok) {
            return { ok: false, items, error: runs.error };
        }

        cursor = runs.response_metadata?.next_cursor;
        items.push(...runs.items);
    } while (cursor);
```

Delete:

```js
const response = await client.apps.datastore.delete({
  datastore: "drafts",
  id: uuid,
});

if (!response.ok) {
  const error = `Failed to delete a row in datastore: ${response.error}`;
  return { error };
}
```

## Options / Props

| Method | Argument | Behavior |
| --- | --- | --- |
| `put` / `bulkPut` | `item` / `items` | Create, or replace the whole item |
| `update` | `item` | Change given attributes only; inserts if the `id` does not exist |
| `get` / `bulkGet` | `id` / `ids` | Read by primary key |
| `query` | see below | DynamoDB scan with filter |
| `count` | `datastore`, filter fields | Sum matches across all pages |
| `delete` / `bulkDelete` | `id` / `ids` | Delete by primary key |

| `query` argument | Required | Description |
| --- | --- | --- |
| `datastore` | yes | Datastore name |
| `expression` | no | DynamoDB filter expression |
| `expression_attributes` | no | Column map; keys start with `#` |
| `expression_values` | no | Value map; keys start with `:` |
| `limit` | no | 1-1000, default `100` |
| `cursor` | no | Next page |

Operators: `=`, `<`, `<=`, `>`, `>=`, `BETWEEN ... AND`, `begins_with(str, substr)`, `contains (path, operand)`.

## Notes

- An item must be smaller than 400 KB.
- Failed calls return `ok: false`, `error` (for example `datastore_error`), and `errors` with `code`, `message`, `pointer`.
- Bulk methods can partially fail (`partial_failure`, often rate limits); resend only `failed_items`.
- A `get` miss returns `ok: true` with an empty `item` (`items: []` for bulk). Attributes may be undefined.
- Calls use the `id` key regardless of the `primary_key` name. Query expressions cannot use the primary key attribute; use `get`.
- Filters apply after each page is read (at most 1 MB per page), so a page can be empty and still have a `next_cursor`. Always paginate.
- TTL: set `time_to_live_attribute` to a `Schema.slack.types.timestamp` attribute and deploy. Expired items are only guaranteed gone 48 hours after expiry, so filter them in queries. Changing the TTL attribute means disable, deploy, wait one hour, re-enable, deploy.
- CLI equivalents: `slack datastore put`, `bulk-put`, `update`, `get`, `bulk-get`, `query`, `delete`, `bulk-delete`, `count`.
- Corrected from the official docs: the update sample's error handler reads `putResp.error`, but the response variable of that call is `updateResp` (https://docs.slack.dev/tools/deno-slack-sdk/guides/adding-items-to-a-datastore).
- Source inconsistencies: the TTL samples miss a comma and have an incomplete `const expiration =` line; the TTL query names the datastore `DraftDatastore` although it is defined as `drafts`; the operator table quotes the `begins_with` placeholders; the `datastore get` CLI link points to the query command.

## Related

- [Datastores](./datastores.md)
- [Calling Slack API methods](./slack-api-calls.md)
