---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-reference.multiplestatements.transactions.html
---

# Performing transactions with PartiQL for DynamoDB

## Signature / Usage

This section describes how to use transactions with PartiQL for DynamoDB. PartiQL transactions are limited to 100 total statements (actions).

For more information on DynamoDB transactions, see [Managing complex workflows with DynamoDB transactions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/transactions.html).

> [!NOTE]
> The entire transaction must consist of either read statements or write statements. You can't mix both in one transaction. The EXISTS function is an exception. You can use it to check the condition of specific attributes of the item in a similar manner to `ConditionCheck` in the [TransactWriteItems](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/transaction-apis.html#transaction-apis-txwriteitems) API operation.

### Syntax

```json
[
   {
      "Statement":"{{ statement }}",
      "Parameters":[
         {
            "{{ parametertype }}" : "{{ parametervalue }}"
         }, ...]
   } , ...
]
```

### Parameters

**{{statement}}**  
(Required) A PartiQL for DynamoDB supported statement.  
The entire transaction must consist of either read statements or write statements. You can't mix both in one transaction.

**{{parametertype}}**  
(Optional) A DynamoDB type, if parameters were used when specifying the PartiQL statement.

**{{parametervalue}}**  
(Optional) A parameter value if parameters were used when specifying the PartiQL statement.

### Return values

This statement doesn't return any values for Write operations (INSERT, UPDATE, or DELETE). However, it returns different values for Read operations (SELECT) based on the conditions specified in the WHERE clause.

> [!NOTE]
> If any of the singleton INSERT, UPDATE, or DELETE operations return an error, the transactions are canceled with the `TransactionCanceledException` exception, and the cancellation reason code includes the errors from the individual singleton operations.

### Examples

The following example runs multiple statements as a transaction.

#### AWS CLI

1. Save the following JSON code to a file called partiql.json.

   Adapted (not in the official docs): the `Parameters` entries are valid JSON (no backslash before the quotes) and the second placeholder is a bare `?` so that the two placeholders match the two parameters.

   ```
   [
       {
           "Statement": "EXISTS(SELECT * FROM \"Music\" where Artist='No One You Know' and SongTitle='Call Me Today' and Awards is  MISSING)"
       },
       {
           "Statement": "INSERT INTO Music value {'Artist':?,'SongTitle':?}",
           "Parameters": [{"S": "Acme Band"}, {"S": "Best Song"}]
       },
       {
           "Statement": "UPDATE \"Music\" SET AwardsWon=1 SET AwardDetail={'Grammys':[2020, 2018]}  where Artist='Acme Band' and SongTitle='PartiQL Rocks'"
       }
   ]
   ```

1. Run the following command in a command prompt.

   ```
   aws dynamodb execute-transaction --transact-statements  file://partiql.json
   ```

The following example shows the different return values when DynamoDB reads items with different conditions specified in the WHERE clause.

#### AWS CLI

1. Save the following JSON code to a file called partiql.json.

   Adapted (not in the official docs): the quotes around `Music` are escaped and the `//` comments are removed so that the file is valid JSON (Notes quotes the comments).

   ```json
   [
       {
           "Statement": "SELECT * FROM \"Music\" WHERE Artist='No One You Know' and SongTitle='Call Me Today'"
       },
       {
           "Statement": "SELECT non_existent_projected_attribute FROM \"Music\" WHERE Artist='No One You Know' and SongTitle='Call Me Today'"
       },
       {
           "Statement": "SELECT * FROM \"Music\" WHERE Artist='No One I Know' and SongTitle='Call You Today'"
       }
   ]
   ```

1. Run the following command in a command prompt.

   ```
   aws dynamodb execute-transaction --transact-statements  file://partiql.json
   ```

1. The following response is returned:

   ```json
   {
       "Responses": [
           // Item exists and projected attribute exists
           {
               "Item": {
                   "Artist":{
                       "S": "No One You Know"
                   },
                   "SongTitle":{
                       "S": "Call Me Today"
                   }    
               }
           },
           // Item exists but projected attributes do not exist
           {
               "Item": {}
           },
           // Item does not exist
           {}
       ]
   }
   ```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-reference.multiplestatements.transactions.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-reference.multiplestatements.transactions.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Adapted (not in the official docs): in the first AWS CLI input file, the source writes `"Parameters": [{\"S\": \"Acme Band\"}, {\"S\": \"Best Song\"}]` (backslashes outside a JSON string) and `'SongTitle':'?'` (a quoted `?`, so the statement has one placeholder for two parameters); the same INSERT in https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-reference.multiplestatements.batching.html (retrieved 2026-12-02) is written `"INSERT INTO Music VALUE {'Artist':?,'SongTitle':?}"` with `"Parameters": [{"S": "Acme Band"}, {"S": "Best Song"}]`.
- Adapted (not in the official docs): in the second AWS CLI input file, the source writes `"Music"` unescaped inside the `Statement` strings and adds `//` comments, which are not valid JSON; the quotes are escaped as `\"Music\"` (as in the first input file on this page) and the comments are removed. The comments said, in order: "Item exists and projected attribute exists", "Item exists but projected attributes do not exist", "Item does not exist".
- Corrected from the official docs: the source says "1.  following command in a command prompt."; the same page (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-reference.multiplestatements.transactions.html, retrieved 2026-12-02) states "1. Run the following command in a command prompt." in the first AWS CLI example, so the missing words "Run the" are restored.

## Related

- [working-with-items](./README.md)
- [ql-reference](./ql-reference.md)
- [ql-gettingstarted](./ql-gettingstarted.md)
- [ql-reference-select](./ql-reference-select.md)
- [ql-reference-update](./ql-reference-update.md)
- [ql-reference-delete](./ql-reference-delete.md)
- [ql-reference-insert](./ql-reference-insert.md)
- [ql-functions-exists](./ql-functions-exists.md)
- [ql-functions-beginswith](./ql-functions-beginswith.md)
- [ql-functions-missing](./ql-functions-missing.md)
- [ql-functions-attribute-type](./ql-functions-attribute-type.md)
- [ql-functions-contains](./ql-functions-contains.md)
- [ql-functions-size](./ql-functions-size.md)
- [ql-operators](./ql-operators.md)
- [ql-reference-multiplestatements-batching](./ql-reference-multiplestatements-batching.md)
