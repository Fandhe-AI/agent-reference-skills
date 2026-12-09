---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/API_CreateTable_v20111205.html
---

# CreateTable

## Signature / Usage

> [!IMPORTANT]
> **{{This section refers to API version 2011-12-05, which is deprecated and should not be used for new applications.}}**
> **For documentation on the current low-level API, see the [Amazon DynamoDB API Reference](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/).**

### Description

The `CreateTable` operation adds a new table to your account.

The table name must be unique among those associated with the AWS Account issuing the request, and the AWS region that receives the request (such as dynamodb.us-west-2.amazonaws.com). Each DynamoDB endpoint is entirely independent. For example, if you have two tables called "MyTable," one in dynamodb.us-west-2.amazonaws.com and one in dynamodb.us-west-1.amazonaws.com, they are completely independent and do not share any data.

The `CreateTable` operation triggers an asynchronous workflow to begin creating the table. DynamoDB immediately returns the state of the table (`CREATING`) until the table is in the `ACTIVE` state. Once the table is in the `ACTIVE` state, you can perform data plane operations.

Use the [DescribeTable](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/API_DescribeTables_v20111205.html) operation to check the status of the table.

### Requests

#### Syntax

```
// This header is abbreviated. 
// For a sample of a complete header, see DynamoDB low-level API.
POST / HTTP/1.1 
x-amz-target: DynamoDB_20111205.CreateTable 
content-type: application/x-amz-json-1.0 

{"TableName":"Table1",
    "KeySchema":
        {"HashKeyElement":{"AttributeName":"AttributeName1","AttributeType":"S"},
        "RangeKeyElement":{"AttributeName":"AttributeName2","AttributeType":"N"}},
    "ProvisionedThroughput":{"ReadCapacityUnits":5,"WriteCapacityUnits":10}
}
```

### Responses

#### Syntax

```
HTTP/1.1 200 OK
x-amzn-RequestId: CSOC7TJPLR0OOKIRLGOHVAICUFVV4KQNSO5AEMVJF66Q9ASUAAJG
content-type: application/x-amz-json-1.0
content-length: 311
Date: Tue, 12 Jul 2011 21:31:03 GMT

{"TableDescription":
    {"CreationDateTime":1.310506263362E9,
    "KeySchema":
        {"HashKeyElement":{"AttributeName":"AttributeName1","AttributeType":"S"},
        "RangeKeyElement":{"AttributeName":"AttributeName2","AttributeType":"N"}},
    "ProvisionedThroughput":{"ReadCapacityUnits":5,"WriteCapacityUnits":10},
    "TableName":"Table1",
    "TableStatus":"CREATING"
    }
}
```

### Special errors

|  Error  |  Description  |
| --- | --- |
|  ResourceInUseException  | Attempt to recreate an already existing table. |
|  LimitExceededException  | The number of simultaneous table requests (cumulative number of tables in the `CREATING`, `DELETING` or `UPDATING` state) exceeds the maximum allowed. For current maximum/minimum values, see [Quotas in Amazon DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html). .  |

### Examples

The following example creates a table with a composite primary key containing a string and a number. For examples using the AWS SDK, see [Working with tables and data in DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WorkingWithTables.html).

#### Sample request

```
// This header is abbreviated. 
// For a sample of a complete header, see DynamoDB low-level API.
POST / HTTP/1.1 
x-amz-target: DynamoDB_20111205.CreateTable 
content-type: application/x-amz-json-1.0


{"TableName":"comp-table",
    "KeySchema":
        {"HashKeyElement":{"AttributeName":"user","AttributeType":"S"},
        "RangeKeyElement":{"AttributeName":"time","AttributeType":"N"}},
    "ProvisionedThroughput":{"ReadCapacityUnits":5,"WriteCapacityUnits":10}
}
```

#### Sample response

```
HTTP/1.1 200 OK
x-amzn-RequestId: CSOC7TJPLR0OOKIRLGOHVAICUFVV4KQNSO5AEMVJF66Q9ASUAAJG
content-type: application/x-amz-json-1.0
content-length: 311
Date: Tue, 12 Jul 2011 21:31:03 GMT

{"TableDescription":
    {"CreationDateTime":1.310506263362E9,
    "KeySchema":
        {"HashKeyElement":{"AttributeName":"user","AttributeType":"S"},
        "RangeKeyElement":{"AttributeName":"time","AttributeType":"N"}},
    "ProvisionedThroughput":{"ReadCapacityUnits":5,"WriteCapacityUnits":10},
    "TableName":"comp-table",
    "TableStatus":"CREATING"
    }
}
```

### Related actions

- [DescribeTable](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/API_DescribeTables_v20111205.html)
- [DeleteTable](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/API_DeleteTable_v20111205.html)

## Options / Props

### Requests

|  Name  |  Description  |  Required |
| --- | --- | --- |
|  TableName  | The name of the table to create.<br />Allowed characters are a-z, A-Z, 0-9, '\_' (underscore), '-' (dash), and '.' (dot). Names can be between 3 and 255 characters long.<br />Type: String |  Yes  |
|  KeySchema  | The primary key (simple or composite) structure for the table. A name-value pair for the `HashKeyElement` is required, and a name-value pair for the `RangeKeyElement` is optional (only required for composite primary keys). For more information about primary keys, see [Primary key](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.CoreComponents.html#HowItWorks.CoreComponents.PrimaryKey).<br />Primary key element names can be between 1 and 255 characters long with no character restrictions.<br />Possible values for the AttributeType are "S" (string), "N" (numeric), or "B" (binary).<br />Type: Map of `HashKeyElement`, or `HashKeyElement` and `RangeKeyElement` for a composite primary key. | Yes |
|  ProvisionedThroughput  | New throughput for the specified table, consisting of values for ReadCapacityUnits and WriteCapacityUnits. For details, see [DynamoDB provisioned capacity mode](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/provisioned-capacity-mode.html).  For current maximum/minimum values, see [Quotas in Amazon DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotas.html). Type: Map  | Yes |
| ProvisionedThroughput: ReadCapacityUnits | Sets the minimum number of consistent `ReadCapacityUnits` consumed per second for the specified table before DynamoDB balances the load with other operations. <br />Eventually consistent read operations require less effort than a consistent read operation, so a setting of 50 consistent `ReadCapacityUnits` per second provides 100 eventually consistent `ReadCapacityUnits` per second. <br />Type: Number  | Yes |
| ProvisionedThroughput: WriteCapacityUnits | Sets the minimum number of WriteCapacityUnits consumed per second for the specified table before DynamoDB balances the load with other operations. Type: Number  | Yes |

### Responses

|  Name  |  Description  |
| --- | --- |
| TableDescription  | A container for the table properties. |
| CreationDateTime | Date when the table was created in [UNIX epoch time](http://www.epochconverter.com/).<br />Type: Number |
| KeySchema  | The primary key (simple or composite) structure for the table. A name-value pair for the `HashKeyElement` is required, and a name-value pair for the `RangeKeyElement` is optional (only required for composite primary keys). For more information about primary keys, see [Primary key](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.CoreComponents.html#HowItWorks.CoreComponents.PrimaryKey) .<br />Type: Map of `HashKeyElement`, or `HashKeyElement` and `RangeKeyElement` for a composite primary key. |
| ProvisionedThroughput  | Throughput for the specified table, consisting of values for `ReadCapacityUnits` and `WriteCapacityUnits`. See [DynamoDB provisioned capacity mode](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/provisioned-capacity-mode.html).<br />Type: Map  |
| ProvisionedThroughput :ReadCapacityUnits | The minimum number of `ReadCapacityUnits` consumed per second before DynamoDB. balances the load with other operations<br />Type: Number  |
| ProvisionedThroughput :WriteCapacityUnits | The minimum number of `WriteCapacityUnits` consumed per second before DynamoDB balances the load with other operations<br />Type: Number  |
|  TableName  | The name of the created table.<br />Type: String |
|  TableStatus  | The current state of the table (`CREATING`). Once the table is in the `ACTIVE` state, you can put data in it.<br />Use the [DescribeTable](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/API_DescribeTables_v20111205.html) API to check the status of the table.<br />Type: String |

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/API_CreateTable_v20111205.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/API_CreateTable_v20111205.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- This page documents the deprecated 2011-12-05 version of the DynamoDB low-level API; the current (2012-08-10) operation of the same name is documented under `references/api/dynamodb/` of this skill.
- Corrected from the official docs: the source says "The minimum number of `ReadCapacityUnits` consumed per second before `WriteCapacityUnits`."; the request parameter `ProvisionedThroughput: WriteCapacityUnits` on the same page (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/API_CreateTable_v20111205.html, retrieved 2026-12-02) reads "Sets the minimum number of WriteCapacityUnits consumed per second for the specified table before DynamoDB balances the load with other operations", so the response-side description reads "The minimum number of `WriteCapacityUnits` consumed per second before DynamoDB balances the load with other operations".
- Corrected from the official docs: the source says "Type: Array"; the request and response examples on the same page (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/API_CreateTable_v20111205.html, retrieved 2026-12-02) show `ProvisionedThroughput` as a JSON object, so its type reads `Map`. The `Type:` of the `KeySchema` entries is also aligned with the JSON shown in this page's examples.
- Corrected from the official docs: the source says "[DescribeTables]"; the DescribeTables page (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/API_DescribeTables_v20111205.html, retrieved 2026-12-02) names the operation `DescribeTable` in its `x-amz-target` header (`DynamoDB_20111205.DescribeTable`), so the link text reads `DescribeTable`.

## Related

- [Previous low-level DynamoDB API version (2011-12-05)](./appendix-apiv20111205.md)
- [GetItem](./api-getitem-v20111205.md)
- [PutItem](./api-putitem-v20111205.md)
- [legacy-features](./README.md)
