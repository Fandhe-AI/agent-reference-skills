---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-reference.multiplestatements.batching.html
---

# Running batch operations with PartiQL for DynamoDB

## Signature / Usage

This section describes how to use batch statements with PartiQL for DynamoDB.

> [!NOTE]
> The entire batch must consist of either read statements or write statements; you cannot mix both in one batch.
> `BatchExecuteStatement` and `BatchWriteItem` can perform no more than 25 statements per batch.
> `BatchExecuteStatement` makes use of `BatchGetItem` which takes a list of primary keys in separate statements.

### Syntax

```json
[
  {
    "Statement": "SELECT pk FROM ProblemSet WHERE pk = 'p#9StkWHYTxm7x2AqSXcrfu7' AND sk = 'info'"
  },
  {
    "Statement": "SELECT pk FROM ProblemSet WHERE pk = 'p#isC2ChceGbxHgESc4szoTE' AND sk = 'info'"
  }
]
```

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
- The entire batch must consist of either read statements or write statements; you cannot mix both in one batch.
- `BatchExecuteStatement` and `BatchWriteItem` can perform no more than 25 statements per batch.

**{{parametertype}}**  
(Optional) A DynamoDB type, if parameters were used when specifying the PartiQL statement.

**{{parametervalue}}**  
(Optional) A parameter value if parameters were used when specifying the PartiQL statement.

### Examples

#### AWS CLI

1. Save the following json to a file called partiql.json

   Adapted (not in the official docs): the UPDATE statement repeats `SET` for each attribute instead of separating assignments with a comma.

   ```json
   [
      {
   	 "Statement": "INSERT INTO Music VALUE {'Artist':?,'SongTitle':?}",
   	  "Parameters": [{"S": "Acme Band"}, {"S": "Best Song"}]
   	},
   	{
   	 "Statement": "UPDATE Music SET AwardsWon=1 SET AwardDetail={'Grammys':[2020, 2018]} WHERE Artist='Acme Band' AND SongTitle='PartiQL Rocks'"
       }
   ]
   ```

1. Run the following command in a command prompt.

   ```
   aws dynamodb batch-execute-statement  --statements  file://partiql.json
   ```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-reference.multiplestatements.batching.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-reference.multiplestatements.batching.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Adapted (not in the official docs): the UPDATE statement in the AWS CLI input file uses `SET AwardsWon=1 SET AwardDetail=...` instead of the source's comma-separated `SET AwardsWon=1, AwardDetail=...`; the PartiQL UPDATE reference (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-reference.update.html, retrieved 2026-12-02) gives the syntax `[SET | REMOVE] path [= data] […]` and its examples repeat `SET` for each attribute (`SET AwardsWon=1` / `SET AwardDetail={'Grammys':[2020, 2018]}`).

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
- [ql-reference-multiplestatements-transactions](./ql-reference-multiplestatements-transactions.md)
