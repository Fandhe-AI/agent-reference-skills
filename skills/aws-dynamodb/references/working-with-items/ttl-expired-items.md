---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ttl-expired-items.html
---

# Working with expired items and time to live (TTL)

## Signature / Usage

Expired items that are pending deletion can be filtered from read and write operations. This is useful in scenarios when expired data is no longer valid and should not be used. If they are not filtered, they’ll continue to show in read and write operations until they are deleted by the background process.

> [!NOTE]
> These items still count towards storage and read costs until they are deleted.

TTL deletions can be identified in DynamoDB Streams, but only in the Region where the deletion occurred. TTL deletions that are replicated to global table regions are not identifiable in DynamoDB streams in the regions the deletion is replicated to.

### Filter expired items from read operations

For read operations such as [Scan](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_Scan.html) and [Query](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_Query.html), a filter expression can filter out expired items that are pending deletion. As shown in the following code snippet, the filter expression can filter out items where the TTL time is equal to or less than the current time. For example, the Python SDK code includes an assignment statement that obtains the current time as a variable (`now`), and converts it into `int` for epoch time format.

The following code examples show how to query for TTL items.

#### JavaScript

**SDK for JavaScript (v3)**
Query Filtered Expression to gather TTL items in a DynamoDB table using AWS SDK for JavaScript.

```javascript
import { DynamoDBClient, QueryCommand } from "@aws-sdk/client-dynamodb";
import { marshall, unmarshall } from "@aws-sdk/util-dynamodb";

export const queryFiltered = async (tableName, primaryKey, region = 'us-east-1') => {
    const client = new DynamoDBClient({
        region: region,
        endpoint: `https://dynamodb.${region}.amazonaws.com`
    });

    const currentTime = Math.floor(Date.now() / 1000);

    const params = {
        TableName: tableName,
        KeyConditionExpression: "#pk = :pk",
        FilterExpression: "#ea > :ea",
        ExpressionAttributeNames: {
            "#pk": "primaryKey",
            "#ea": "expireAt"
        },
        ExpressionAttributeValues: marshall({
            ":pk": primaryKey,
            ":ea": currentTime
        })
    };

    try {
        const { Items } = await client.send(new QueryCommand(params));
        Items.forEach(item => {
            console.log(unmarshall(item))
        });
        return Items;
    } catch (err) {
        console.error(`Error querying items: ${err}`);
        throw err;
    }
}

// Example usage (commented out for testing)
// queryFiltered('your-table-name', 'your-partition-key-value');
```
- For API details, see [Query](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/client/dynamodb/command/QueryCommand) in *AWS SDK for JavaScript API Reference*.

#### Python

**SDK for Python (Boto3)**
Query Filtered Expression to gather TTL items in a DynamoDB table using AWS SDK for Python (Boto3).

Adapted (not in the official docs): imported `Key` and `Attr` from `boto3.dynamodb.conditions` and used them in place of `dynamodb.conditions`, because a boto3 resource object has no `conditions` attribute.

```python
from datetime import datetime

import boto3
from boto3.dynamodb.conditions import Attr, Key


def query_dynamodb_items(table_name, partition_key):
    """

    :param table_name: Name of the DynamoDB table
    :param partition_key:
    :return:
    """
    try:
        # Initialize a DynamoDB resource
        dynamodb = boto3.resource("dynamodb", region_name="us-east-1")

        # Specify your table
        table = dynamodb.Table(table_name)

        # Get the current time in epoch format
        current_time = int(datetime.now().timestamp())

        # Perform the query operation with a filter expression to exclude expired items
        # response = table.query(
        #    KeyConditionExpression=boto3.dynamodb.conditions.Key('partitionKey').eq(partition_key),
        #    FilterExpression=boto3.dynamodb.conditions.Attr('expireAt').gt(current_time)
        # )
        response = table.query(
            KeyConditionExpression=Key("partitionKey").eq(partition_key),
            FilterExpression=Attr("expireAt").gt(current_time),
        )

        # Print the items that are not expired
        for item in response["Items"]:
            print(item)

    except Exception as e:
        print(f"Error querying items: {e}")


# Call the function with your values
query_dynamodb_items("Music", "your-partition-key-value")
```
- For API details, see [Query](https://docs.aws.amazon.com/goto/boto3/dynamodb-2012-08-10/Query) in *AWS SDK for Python (Boto3) API Reference*.

### Conditionally write to expired items

A condition expression can be used to avoid writes against expired items. The code snippet below is a conditional update that checks whether the expiration time is greater than the current time. If true, the write operation will continue.

The following code example shows how to conditionally update an item.

#### JavaScript

**SDK for JavaScript (v3)**
Update an attribute on an existing DynamoDB Item in a table, with a condition.

```javascript
import { DynamoDBClient, UpdateItemCommand } from "@aws-sdk/client-dynamodb";
import { marshall, unmarshall } from "@aws-sdk/util-dynamodb";

export const updateItemConditional = async (tableName, partitionKey, sortKey, region = 'us-east-1', newAttribute = 'default-value') => {
    const client = new DynamoDBClient({
        region: region,
        endpoint: `https://dynamodb.${region}.amazonaws.com`
    });

    const currentTime = Math.floor(Date.now() / 1000);

    const params = {
        TableName: tableName,
        Key: marshall({
            artist: partitionKey,
            album: sortKey
        }),
        UpdateExpression: "SET newAttribute = :newAttribute",
        ConditionExpression: "expireAt > :expiration",
        ExpressionAttributeValues: marshall({
            ':newAttribute': newAttribute,
            ':expiration': currentTime
        }),
        ReturnValues: "ALL_NEW"
    };

    try {
        const response = await client.send(new UpdateItemCommand(params));
        const responseData = unmarshall(response.Attributes);
        console.log("Item updated successfully: ", responseData);
        return responseData;
    } catch (error) {
        if (error.name === "ConditionalCheckFailedException") {
            console.log("Condition check failed: Item's 'expireAt' is expired.");
        } else {
            console.error("Error updating item: ", error);
        }
        throw error;
    }
};

// Example usage (commented out for testing)
// updateItemConditional('your-table-name', 'your-partition-key-value', 'your-sort-key-value');
```
- For API details, see [UpdateItem](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/client/dynamodb/command/UpdateItemCommand) in *AWS SDK for JavaScript API Reference*.

### Identifying deleted items in DynamoDB Streams

The streams record contains a user identity field `Records[<index>].userIdentity`. Items that are deleted by the TTL process have the following fields:

```
Records[<index>].userIdentity.type
"Service"

Records[<index>].userIdentity.principalId
"dynamodb.amazonaws.com"
```

The following JSON shows the relevant portion of a single streams record:

```json
"Records": [ 
  { 
	... 
		"userIdentity": {
		"type": "Service", 
      	"principalId": "dynamodb.amazonaws.com" 
   	} 
   ... 
	} 
]
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ttl-expired-items.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ttl-expired-items.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Adapted (not in the official docs): the Python query example imports `Key` and `Attr` from `boto3.dynamodb.conditions` (source: `dynamodb.conditions.Key` / `dynamodb.conditions.Attr` on the resource object, which has no `conditions` attribute).
- Caution: the JavaScript and Python query examples send one `Query` request and print only the items of the first page; they do not read `LastEvaluatedKey`. https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Query.Pagination.html (retrieved 2026-12-02) states that a single `Query` only returns a result set that fits within the 1 MB size limit, that the `LastEvaluatedKey` from a `Query` response should be used as the `ExclusiveStartKey` for the next `Query` request, and that with a `FilterExpression` a page can return zero matching items and still include a `LastEvaluatedKey`. See [query-pagination](./query-pagination.md).
- Corrected from the official docs: the source says "examples show how to conditionally update an item's TTL"; the JavaScript example on the same page (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ttl-expired-items.html, retrieved 2026-12-02) sets only `newAttribute` (`UpdateExpression: "SET newAttribute = :newAttribute"`) and uses `expireAt` only in `ConditionExpression`, so the text now says the example conditionally updates an item.
- Corrected from the official docs: the source says "TTL on on"; the same JavaScript example updates the attribute `newAttribute`, not the TTL attribute, so the text now says "an attribute on".
- Omitted: the Python (Boto3) conditional update example and its description, because its function name, docstring and parameter description say that it updates the TTL attribute while it only sets `newAttribute`, and its condition compared `expireAt` with a time 90 days from now instead of the current time.

## Related

- [working-with-items](./README.md)
- [time-to-live-ttl-how-to](./time-to-live-ttl-how-to.md)
- [time-to-live-ttl-before-you-start](./time-to-live-ttl-before-you-start.md)
