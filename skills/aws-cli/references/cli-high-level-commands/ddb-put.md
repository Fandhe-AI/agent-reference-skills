---
source: https://docs.aws.amazon.com/cli/latest/reference/ddb/put.html
---


# put

## Signature / Usage

### Description

`put` puts one or more items into a table.

### Synopsis

```
  put
<table-name>
<items>
[--condition <value> [<value>...]]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

### Examples

**Example 1: To add an item to a table**

The following `put` example adds a new item to the *MusicCollection* table.

```bash
aws ddb put MusicCollection '{Artist: "No One You Know", SongTitle: "Call Me Today", AlbumTitle: "Somewhat Famous"}'
```

This command produces no output.

For more information, see [Working with items and attributes in DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WorkingWithItems.html) in the *Amazon DynamoDB Developer Guide*.

**Example 2: To add items to a table from a file**

The following `put` example adds two new items from a file to the *MusicCollection* table.

```bash
aws ddb put MusicCollection file://items.json
```

This command produces no output.

The items to add to the table are in a JSON file, `items.json`.

Contents of `items.json`:

```json
[
    {
        "Artist": "No One You Know",
        "SongTitle": "Call Me Today",
        "AlbumTitle": "Somewhat Famous"
    },
    {
        "Artist": "No One You Know",
        "SongTitle": "Scared of My Shadow",
        "AlbumTitle": "Blue Sky Blues"
    }
]
```

For more information, see [Working with items and attributes in DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WorkingWithItems.html) in the *Amazon DynamoDB Developer Guide*.

**Example 3: To add items to a table from stdin**

The following `put` example adds a new item to the *MusicCollection* table by reading it from
stdin.

```
echo '{Artist: "No One You Know", SongTitle: "Call Me Today"}' \
    | aws ddb put MusicCollection -
```

This command produces no output.

For more information, see [Working with items and attributes in DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WorkingWithItems.html) in the *Amazon DynamoDB Developer Guide*.

**Example 4: To add an item to a table with a conditional expression**

The following `put` example performs a one-line conditional operation.
This put call to the *MusicCollection* table succeeds only if the
artist “Obscure Indie Band” does not exist in the table.

```bash
aws ddb put MusicCollection '{Artist: "Obscure Indie Band", SongTitle: "Atlas"}' \
    --condition 'attribute_not_exists(Artist)'
```

If the key already exists, you should see:

Output:

```
A client error (ConditionalCheckFailedException) occurred when calling the PutItem operation: The conditional request failed
```

For more information, see [DynamoDB condition expression CLI example](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.ConditionExpressions.html) in the *Amazon DynamoDB Developer Guide*.

## Options / Props

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `table_name` | string | yes | See below. |
| `items` | string | yes | See below. |
| `--condition` | string | no | See below. |

### `table_name`

> The name of your DynamoDB table.

### `items`

> One or more items to put into the table, in YAML format.

### `--condition`

> A condition that must be satisfied in order for a conditional `put` operation to succeed.

> For more information, see [Comparison Operator and Function Reference](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.OperatorsAndFunctions.html) in the *Amazon DynamoDB Developer Guide*

> For CLI specific syntax see [aws help ddb-expressions](https://docs.aws.amazon.com/cli/latest/topic/ddb-expressions.html)

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/ddb/put.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/ddb/put.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are listed in the Options / Props table; the source lists them as prose, not as a table.
- The DynamoDB API operations are covered by `aws-dynamodb`; Redis-style key-value stores are in `upstash`, and Google Cloud's NoSQL databases in `gcp-databases-nosql`.

## Related

- [cli-high-level-commands](./README.md)
- [ddb-select](./ddb-select.md)
