---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/CheatSheet.html
---

# Cheat sheet for DynamoDB

## Signature / Usage

This cheat sheet provides a quick reference for working with Amazon DynamoDB and its various AWS SDKs.

### Initial setup

1. [Sign up for AWS](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/SettingUp.DynamoWebService.html#SettingUp.DynamoWebService.SignUpForAWS).

1. [Get an AWS access key](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/SettingUp.DynamoWebService.html#SettingUp.DynamoWebService.GetCredentials) to access DynamoDB programmatically.

1. [Configure your DynamoDB credentials](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/SettingUp.DynamoWebService.html#SettingUp.DynamoWebService.ConfigureCredentials).

### SDK or CLI

> [!NOTE]
> When you use the AWS CLI on Windows, an unquoted backslash (\\) is not a line continuation in CMD, which uses a caret (^) instead. Also, you must escape any quotes and braces inside other quotes. For an example, see the **Windows** tab in "Create a table" in the next section.

### Basic actions

This section provides code for basic DynamoDB tasks.

#### Create a table

##### Default

```
aws dynamodb create-table \
    --table-name Music \
    --attribute-definitions \
        AttributeName=Artist,AttributeType=S \
        AttributeName=SongTitle,AttributeType=S \
    --key-schema AttributeName=Artist,KeyType=HASH AttributeName=SongTitle,KeyType=RANGE \
    --billing-mode PAY_PER_REQUEST \
    --table-class STANDARD
```

##### Windows

```
aws dynamodb create-table ^
    --table-name Music ^
    --attribute-definitions ^
        AttributeName=Artist,AttributeType=S ^
        AttributeName=SongTitle,AttributeType=S ^
    --key-schema AttributeName=Artist,KeyType=HASH AttributeName=SongTitle,KeyType=RANGE ^
    --billing-mode PAY_PER_REQUEST ^
    --table-class STANDARD
```

#### Write item to a table

```
aws dynamodb put-item \
    --table-name Music \
    --item file://item.json
```

#### Read item from a table

```
aws dynamodb get-item \
    --table-name Music \
    --key file://key.json
```

#### Delete item from a table

```
aws dynamodb delete-item --table-name Music --key file://key.json
```

#### Query a table

```
aws dynamodb query \
    --table-name Music \
    --key-condition-expression "Artist = :artist" \
    --expression-attribute-values '{":artist":{"S":"No One You Know"}}'
```

#### Delete a table

```
aws dynamodb delete-table --table-name Music
```

#### List table names

```
aws dynamodb list-tables
```

### Naming rules

- All names must be encoded using UTF-8 and are case sensitive.
- Table names and index names must be between 3 and 255 characters long, and can contain only the following characters:
  - `a-z`
  - `A-Z`
  - `0-9`
  - `_`(underscore)
  - `-`(hyphen)
  - `.`(dot)
- Attribute names must be at least one character long, and less than 64 KB in size.

### Service quota basics

**Read and write units**
- **Read capacity unit (RCU)** – One strongly consistent read per second, or two eventually consistent reads per second, for items up to 4 KB in size.
- **Write capacity unit (WCU)** – One write per second, for items up to 1 KB in size.

**Table limits**
- **Table size** – There is no practical limit on table size. Tables are unconstrained in terms of the number of items or the number of bytes.
- **Number of tables** – For any AWS account, there is an initial quota of 2,500 tables per AWS Region. 
- **Page size limit for query and scan** – There is a limit of 1 MB per page, per query or scan. If your query parameters or scan operation on a table result in more than 1 MB of data, DynamoDB returns the initial matching items. It also returns a `LastEvaluatedKey` property that you can use in a new request to read the next page.

**Indexes**
- **Local secondary indexes (LSIs)** – You can define a maximum of five local secondary indexes. LSIs are primarily useful when an index must have strong consistency with the base table. 
- **Global secondary indexes (GSIs)** – There is a default quota of 20 global secondary indexes per table.
- **Projected secondary index attributes per table** – You can project a total of up to 100 attributes into all of a table's local and global secondary indexes. This only applies to user-specified projected attributes.

**Partition keys**
- The minimum length of a partition key value is 1 byte. The maximum length is 2048 bytes.
- There is no practical limit on the number of distinct partition key values, for tables or for secondary indexes.
- The minimum length of a sort key value is 1 byte. The maximum length is 1024 bytes.
- In general, there is no practical limit on the number of distinct sort key values per partition key value. The exception is for tables with local secondary indexes, where each item collection is limited to 10 GB.

**Limits for commonly used data types**
- **String** – The length of a string is constrained by the maximum item size of 400 KB. Strings are Unicode with UTF-8 binary encoding.
- **Number** – A number can have up to 38 digits of precision, and can be positive, negative, or zero.
- **Binary** – The length of a binary is constrained by the maximum item size of 400 KB. Applications that work with binary attributes must encode the data in base64 encoding before sending it to DynamoDB.

#### Items, attributes, and expression parameters

The maximum item size in DynamoDB is 400 KB, which includes both attribute name binary length (UTF-8 length) and attribute value binary lengths (UTF-8 length). The attribute name counts towards the size limit.

There is no limit on the number of values in a list, map, or set, as long as the item that contains the values fits within the 400-KB item size limit.

For expression parameters, the maximum length of any expression string is 4 KB.

### More information

- [Architecture Center: Database Best Practices](https://aws.amazon.com/architecture/databases/)
- [Video tutorials](https://youtu.be/Mw8wCj0gkRc)
- [DynamoDB forum](https://repost.aws/search/questions?globalSearch=dynamodb)

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/CheatSheet.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/CheatSheet.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Corrected from the official docs: (1) the source says an unquoted backslash is treated as a carriage return on Windows; CMD does not treat a backslash as a line continuation and uses `^`, matching the Windows example. (2) the 10 GB item collection limit applies only to tables with a local secondary index (see the `LocalSecondaryIndexes` description in the DynamoDB API reference).
- Corrected from the official docs: the source says "SettingUp.DynamoWebService.html#SettingUp.DynamoWebService.SignUpForAWS"; the relative link target resolves against https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/CheatSheet.html (retrieved 2026-12-02) to https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/SettingUp.DynamoWebService.html#SettingUp.DynamoWebService.SignUpForAWS.
- Corrected from the official docs: the source says "SettingUp.DynamoWebService.html#SettingUp.DynamoWebService.GetCredentials"; the relative link target resolves against https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/CheatSheet.html (retrieved 2026-12-02) to https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/SettingUp.DynamoWebService.html#SettingUp.DynamoWebService.GetCredentials.
- Corrected from the official docs: the source says "SettingUp.DynamoWebService.html#SettingUp.DynamoWebService.ConfigureCredentials"; the relative link target resolves against https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/CheatSheet.html (retrieved 2026-12-02) to https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/SettingUp.DynamoWebService.html#SettingUp.DynamoWebService.ConfigureCredentials.
- Sentences and list items of the source that only point to other pages through relative links (for example `Best practices`, `Service quotas`, `Security`) are not reproduced.
- The `aws dynamodb delete-item` and `aws dynamodb delete-table` examples delete the item or the whole table named by `--key` / `--table-name`; the target flags are kept as in the source.
- The AWS CLI in general is covered by the aws-cli skill and the AWS SDKs by aws-sdk-js, aws-sdk-python and aws-sdk-rust; this skill covers DynamoDB only.

## Related

- [how-it-works](./README.md)
- [howitworks-corecomponents](./howitworks-corecomponents.md)
- [howitworks-api](./howitworks-api.md)
