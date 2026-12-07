---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/VectorSearchTroubleshooting.html
---

# Troubleshooting vector indexes

## Signature / Usage

The following table lists common issues when working with vector indexes and how to resolve them.

| Symptom | Cause | Resolution |
| --- | --- | --- |
| ValidationException: SearchConditionExpression must be provided when SearchSchema has a HASH key | The index defines a vector index partition key (HASH) in its SearchSchema, but the search did not supply its value. | Add the vector index partition key equality to SearchConditionExpression, for example Category = :cat, with a matching ExpressionAttributeValues entry. |
| ValidationException: One element in SearchSchema is not defined in attribute definitions | A SearchSchema attribute (vector index partition key or inline filter) is not declared in the table's AttributeDefinitions. | Add every SearchSchema attribute to AttributeDefinitions with its type, the same way key attributes are declared for a global secondary index. |
| ValidationException: SearchConditionExpression must use = on the HASH attribute, not inside OR or NOT; HASH attribute: <name> | A condition on the vector index partition key uses an operator other than =, or the partition key condition appears inside an OR or a NOT. | Use = on the vector index partition key, and place the condition at the top level of the expression, joined to the rest with AND. For the full partition key rules, see [Vector index partition key rules](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/VectorSearchFilterReference.html#VectorSearchFilterReference.PartitionKey). |
| ValidationException: SearchConditionExpression allows this operator only on Number (N) attributes; operator: <op>, attribute: <name>, attribute type: <type> | A range operator (<, <=, >, >=) or BETWEEN is applied to a String or Binary inline filter attribute. | Use =, <>, or IN on String and Binary attributes. Use the range operators and BETWEEN only on Number (N) attributes, or store the value as a Number. For the full list of validation messages, see [Validation error messages](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/VectorSearchFilterReference.html#VectorSearchFilterReference.Errors). |
| ValidationException: Provided TopK value is out of valid range | TopK was outside 1 to 100. | Set TopK to a value from 1 to 100 inclusive. |
| ValidationException: Cannot search backfilling vector index: <indexName> or ValidationException: The table does not have the specified index: <indexName> | The vector index is not yet ready for search. IndexStatus is CREATING, either while the index is provisioned or while it backfills existing data. | Use DescribeTable and wait until IndexStatus is ACTIVE and Backfilling is not true, then retry the search. Treat ValidationException as retryable during index creation. |
| ValidationException: The table does not have the specified index: <indexName> when the index exists and DescribeTable reports IndexStatus ACTIVE | The dedicated search endpoint has not yet begun serving the index. DescribeTable and SearchVectors are served by different endpoints, and the search endpoint can briefly lag after the index becomes ACTIVE. | Retry the search. Treat ValidationException as retryable immediately after an index becomes ACTIVE. If the error persists, confirm the index name and that your network permits the search endpoint hostname. |
| Write is rejected when writing an item with a vector | The vector has the wrong number of dimensions for the index. | Make sure the vector length matches the index Dimensions. See [Writing items with vector data](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/VectorSearchWorkingWith.html#VectorSearchWorkingWith.Write). |
| Write is rejected with "Invalid type for parameter" | The vector attribute has a wrong data type. DynamoDB expects a list of 32-bit floating point numbers. Common causes include sending a String (S), a Number scalar (N), a Number Set (NS), or a List containing non-numeric elements. The error message pinpoints the offending element index when a single member has the wrong type. | Send the vector attribute as a List (L) of Numbers (N). Verify that every element in the list is a valid number and that the list length matches the index Dimensions. |
| Item is no longer returned by SearchVectors after removing or omitting the vector index partition key attribute | Removing the vector index partition key attribute from an item (through REMOVE in UpdateItem) or omitting it in a PutItem does not produce an error. However, the item is silently de-indexed and no longer appears in search results, even though the base table item and its vector embedding still exist. | Make sure that every item you want to be searchable retains the vector index partition key attribute. If an item unexpectedly disappears from search results, verify that its partition key attribute is still present on the base table item. |
| Write is rejected with "cannot contain an empty string value" or type mismatch for the vector index partition key | The vector index partition key attribute was set to an empty string or written with the wrong data type. DynamoDB rejects these writes because an index key attribute cannot be empty and must match the declared type. | Use a valid, non-empty value with the correct data type for the vector index partition key attribute. Check the index definition to confirm the expected type. |
| An attribute is missing from search results | The vector index does not project this attribute. | You can only retrieve attributes projected into the index. To return additional attributes, recreate the index with a broader projection or set ProjectionType to ALL. |

### Adding a partition key to an existing vector index

A vector index's `SearchSchema` is fixed at creation time. You cannot add, remove, or change the partition key (`HASH`) after you create the index. You also cannot change inline filter attributes. To change the schema, create a new index and migrate to it.

To add a partition key or change other `SearchSchema` attributes, complete the following steps.

1. Create a new vector index with the partition key you need. Use the `UpdateTable` API with a `Create` action in the `VectorIndexUpdates` parameter. Give the new index a different name. For instructions, see [Adding a vector index to an existing table](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/VectorSearchWorkingWith.html#VectorSearchWorkingWith.Create.ExistingTable).

1. Wait for the new index to finish backfilling. Call `DescribeTable` and confirm that `IndexStatus` is `ACTIVE` and `Backfilling` is not `true`.

1. Update your application to send `SearchVectors` requests to the new index. Include the partition key value in `SearchConditionExpression`. For more information, see [Filtering with SearchConditionExpression](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/VectorSearchWorkingWith.html#VectorSearchWorkingWith.Search.Filtering).

1. After you confirm correct results, delete the old index to stop paying for its storage. Use the `UpdateTable` API with a `Delete` action in the `VectorIndexUpdates` parameter. For instructions, see [Deleting a vector index](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/VectorSearchWorkingWith.html#VectorSearchWorkingWith.Delete).

**Index operations do not affect base table data**  
Creating or deleting a vector index does not affect the base table or its items. DynamoDB re-derives vector data from the base table items during backfill.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/VectorSearchWorkingWith.html

```
aws dynamodb update-table \
    --table-name Products \
    --vector-index-updates \
        "[
            {
                \"Create\": {
                    \"IndexName\": \"ProductEmbeddingIndexV2\",
                    \"VectorAttribute\": {\"AttributeName\": \"Embedding\"},
                    \"Projection\": {\"ProjectionType\": \"ALL\"},
                    \"Dimensions\": 1536,
                    \"DistanceFunction\": \"EUCLIDEAN\"
                }
            }
        ]"
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/VectorSearchTroubleshooting.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/VectorSearchTroubleshooting.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/VectorSearchWorkingWith.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; relevant because the section "Adding a partition key to an existing vector index" creates a new vector index with an `UpdateTable` `Create` action, and the borrowed `update-table --vector-index-updates` command is that action.
- Corrected from the official docs: the source says "`Backfilling` is `false`"; https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/VectorSearchWorkingWith.html (retrieved 2026-12-02) states that when the index is ready "`IndexStatus` is `ACTIVE` and `Backfilling` is no longer reported" and to "wait until `IndexStatus` is `ACTIVE` and `Backfilling` is not `true`" (this page's error table says the same).

## Related

- [working-with-vector-indexes](./README.md)
- [vectorsearchworkingwith](./vectorsearchworkingwith.md)
- [vectorsearchfilterreference](./vectorsearchfilterreference.md)
- [vectorsearchdatasync](./vectorsearchdatasync.md)
