---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-reference.html
---

# PartiQL - a SQL-compatible query language for Amazon DynamoDB

## Signature / Usage

Amazon DynamoDB supports [PartiQL](https://partiql.org/), a SQL-compatible query language, to select, insert, update, and delete data in Amazon DynamoDB. Using PartiQL, you can easily interact with DynamoDB tables and run ad hoc queries using the AWS Management Console, NoSQL Workbench, AWS Command Line Interface, and DynamoDB APIs for PartiQL.

PartiQL operations provide the same availability, latency, and performance as the other DynamoDB data plane operations.

The following sections describe the DynamoDB implementation of PartiQL.

### What is PartiQL?

*PartiQL* provides SQL-compatible query access across multiple data stores containing structured data, semistructured data, and nested data. It is widely used within Amazon and is now available as part of many AWS services, including DynamoDB.

For the PartiQL specification and a tutorial on the core query language, see the [PartiQL documentation](https://partiql.org/docs.html).

> [!NOTE]
> Amazon DynamoDB supports a *subset* of the [PartiQL](https://partiql.org/) query language.
> Amazon DynamoDB does not support the [Amazon ion](http://amzn.github.io/ion-docs/) data format or Amazon Ion literals.

### PartiQL in Amazon DynamoDB

To run PartiQL queries in DynamoDB, you can use:
- The DynamoDB console
- The NoSQL Workbench
- The AWS Command Line Interface (AWS CLI)
- The DynamoDB APIs

For information about using these methods to access DynamoDB, see [Accessing DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AccessingDynamoDB.html).

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-gettingstarted.html

```
aws dynamodb execute-statement \
    --statement "SELECT * FROM \"Music\" WHERE Artist=? AND SongTitle=?" \
    --parameters '[{"S": "Acme Band"}, {"S": "PartiQL Rocks"}]'
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-reference.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-reference.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ql-gettingstarted.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because it is an AWS CLI ExecuteStatement call with a PartiQL statement, matching this page's overview of PartiQL for DynamoDB.

## Related

- [working-with-items](./README.md)
- [ql-gettingstarted](./ql-gettingstarted.md)
- [ql-reference-data-types](./ql-reference-data-types.md)
- [ql-reference-select](./ql-reference-select.md)
- [ql-reference-update](./ql-reference-update.md)
- [ql-reference-delete](./ql-reference-delete.md)
- [ql-reference-insert](./ql-reference-insert.md)
- [ql-functions-exists](./ql-functions-exists.md)
- [ql-functions-beginswith](./ql-functions-beginswith.md)
- [ql-functions-missing](./ql-functions-missing.md)
