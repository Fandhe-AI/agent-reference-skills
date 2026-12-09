---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/API_UpdateTable_v20111205.html
---

# UpdateTable

## Signature / Usage

> [!IMPORTANT]
> **{{This section refers to API version 2011-12-05, which is deprecated and should not be used for new applications.}}**
> **For documentation on the current low-level API, see the [Amazon DynamoDB API Reference](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/).**

### Description

Updates the provisioned throughput for the given table. Setting the throughput for a table helps you manage performance and is part of the provisioned throughput feature of DynamoDB. For more information, see [DynamoDB provisioned capacity mode](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/provisioned-capacity-mode.html).

The provisioned throughput values can be upgraded or downgraded based on the maximums and minimums listed in [Quotas in Amazon DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html).

The table must be in the `ACTIVE` state for this operation to succeed. UpdateTable is an asynchronous operation; while executing the operation, the table is in the `UPDATING` state. While the table is in the `UPDATING` state, the table still has the provisioned throughput from before the call. The new provisioned throughput setting is in effect only when the table returns to the `ACTIVE` state after the UpdateTable operation.

### Requests

#### Syntax

```
// This header is abbreviated. 
// For a sample of a complete header, see DynamoDB low-level API.
POST / HTTP/1.1 
x-amz-target: DynamoDB_20111205.UpdateTable
content-type: application/x-amz-json-1.0

{"TableName":"Table1",
    "ProvisionedThroughput":{"ReadCapacityUnits":5,"WriteCapacityUnits":15}
}
```

### Responses

#### Syntax

```
HTTP/1.1 200 OK
x-amzn-RequestId: CSOC7TJPLR0OOKIRLGOHVAICUFVV4KQNSO5AEMVJF66Q9ASUAAJG
Content-Type: application/json
Content-Length: 311
Date: Tue, 12 Jul 2011 21:31:03 GMT

{"TableDescription":
    {"CreationDateTime":1.321657838135E9,
    "KeySchema":
        {"HashKeyElement":{"AttributeName":"AttributeValue1","AttributeType":"S"},
        "RangeKeyElement":{"AttributeName":"AttributeValue2","AttributeType":"N"}},
    "ProvisionedThroughput":
        {"LastDecreaseDateTime":1.321661704489E9,
        "LastIncreaseDateTime":1.321663607695E9,
        "ReadCapacityUnits":5,
        "WriteCapacityUnits":10},
    "TableName":"Table1",
    "TableStatus":"UPDATING"}}
```

### Special errors

|  Error  |  Description  |
| --- | --- |
| ResourceNotFoundException  | The specified table was not found.  |
| ResourceInUseException | The table is not in the ACTIVE state. |

### Examples

#### Sample request

```
// This header is abbreviated. 
// For a sample of a complete header, see DynamoDB low-level API.
POST / HTTP/1.1 
x-amz-target: DynamoDB_20111205.UpdateTable
content-type: application/x-amz-json-1.0

{"TableName":"comp1",
    "ProvisionedThroughput":{"ReadCapacityUnits":5,"WriteCapacityUnits":15}
}
```

#### Sample response

```
HTTP/1.1 200 OK
content-type: application/x-amz-json-1.0
content-length: 390
Date: Sat, 19 Nov 2011 00:46:47 GMT

{"TableDescription":
    {"CreationDateTime":1.321657838135E9,
    "KeySchema":
        {"HashKeyElement":{"AttributeName":"user","AttributeType":"S"},
        "RangeKeyElement":{"AttributeName":"time","AttributeType":"N"}},
    "ProvisionedThroughput":
        {"LastDecreaseDateTime":1.321661704489E9,
        "LastIncreaseDateTime":1.321663607695E9,
        "ReadCapacityUnits":5,
        "WriteCapacityUnits":10},
    "TableName":"comp1",
    "TableStatus":"UPDATING"}
}
```

### Related actions

- [CreateTable](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/API_CreateTable_v20111205.html)
- [DescribeTable](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/API_DescribeTables_v20111205.html)
- [DeleteTable](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/API_DeleteTable_v20111205.html)

## Options / Props

### Requests

|  Name  |  Description  |  Required |
| --- | --- | --- |
|  TableName  | The name of the table to update. <br />Type: String  |  Yes  |
|  ProvisionedThroughput  | New throughput for the specified table, consisting of values for `ReadCapacityUnits` and `WriteCapacityUnits`. See [DynamoDB provisioned capacity mode](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/provisioned-capacity-mode.html).<br />Type: Map  | Yes |
| ProvisionedThroughput :ReadCapacityUnits | Sets the minimum number of consistent `ReadCapacityUnits` consumed per second for the specified table before DynamoDB balances the load with other operations. <br />Eventually consistent read operations require less effort than a consistent read operation, so a setting of 50 consistent `ReadCapacityUnits` per second provides 100 eventually consistent `ReadCapacityUnits` per second. <br />Type: Number  | Yes |
| ProvisionedThroughput :WriteCapacityUnits | Sets the minimum number of `WriteCapacityUnits` consumed per second for the specified table before DynamoDB balances the load with other operations. <br />Type: Number  | Yes |

### Responses

|  Name  |  Description  |
| --- | --- |
| CreationDateTime | Date when the table was created.<br />Type: Number |
|  KeySchema  | The primary key (simple or composite) structure for the table. A name-value pair for the `HashKeyElement` is required, and a name-value pair for the `RangeKeyElement` is optional (only required for composite primary keys). The maximum hash key size is 2048 bytes. The maximum range key size is 1024 bytes. Both limits are enforced separately (i.e. you can have a combined hash \+ range 2048 \+ 1024 key). For more information about primary keys, see [Primary key](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.CoreComponents.html#HowItWorks.CoreComponents.PrimaryKey).<br />Type: Map of `HashKeyElement`, or `HashKeyElement` and `RangeKeyElement` for a composite primary key. |
| ProvisionedThroughput | Current throughput settings for the specified table, including values for `LastIncreaseDateTime` (if applicable), `LastDecreaseDateTime` (if applicable), <br />Type: Map  |
|  TableName  | The name of the updated table.<br />Type: String |
|  TableStatus  | The current state of the table (CREATING, ACTIVE, DELETING or UPDATING), which should be UPDATING. Use the [DescribeTable](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/API_DescribeTables_v20111205.html) operationto check the status of the table. <br />Type: String |

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/API_UpdateTable_v20111205.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/API_UpdateTable_v20111205.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- This page documents the deprecated 2011-12-05 version of the DynamoDB low-level API; the current (2012-08-10) operation of the same name is documented under `references/api/dynamodb/` of this skill.
- Corrected from the official docs: the `Type:` of the `ProvisionedThroughput` and `KeySchema` entries is aligned with the JSON shown in this page's examples.
- Corrected from the official docs: the source says "[DescribeTables]"; the DescribeTables page (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/API_DescribeTables_v20111205.html, retrieved 2026-12-02) names the operation `DescribeTable` in its `x-amz-target` header (`DynamoDB_20111205.DescribeTable`), so the link text reads `DescribeTable`.

## Related

- [Previous low-level DynamoDB API version (2011-12-05)](./appendix-apiv20111205.md)
- [GetItem](./api-getitem-v20111205.md)
- [PutItem](./api-putitem-v20111205.md)
- [legacy-features](./README.md)
