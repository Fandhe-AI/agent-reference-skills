# working-with-items

| Name | Description | Path |
| --- | --- | --- |
| Working with items and attributes in DynamoDB | In Amazon DynamoDB, an *item* is a collection of attributes. | [workingwithitems.md](./workingwithitems.md) |
| Using expressions in DynamoDB | In Amazon DynamoDB, you can use *expressions* to specify which attributes to read from an item, write data when a condition is met, specify how to update an item, define queries and filter the results of a query. | [expressions.md](./expressions.md) |
| Referring to item attributes when using expressions in DynamoDB | Learn the basics of specifying item attributes in an expression in Amazon DynamoDB when you need to specify a condition that must be met for an operation to complete. | [expressions-attributes.md](./expressions-attributes.md) |
| Expression attribute names (aliases) in DynamoDB | When querying or scanning in Amazon DynamoDB, use an expression attribute name, a placeholder used as an alternative to an actual attribute name in an expression. | [expressions-expressionattributenames.md](./expressions-expressionattributenames.md) |
| Using expression attribute values in DynamoDB | If you need to compare an attribute with a value in a DynamoDB that you might not know until runtime, define an expression attribute value as a placeholder for an actual value. | [expressions-expressionattributevalues.md](./expressions-expressionattributevalues.md) |
| Using projection expressions in DynamoDB | Learn how to use a projection expression in Amazon DynamoDB to indicate the attributes to retrieve. | [expressions-projectionexpressions.md](./expressions-projectionexpressions.md) |
| Using update expressions in DynamoDB | To update a DynamoDB item's attributes, use an action of an update expression in an API call. | [expressions-updateexpressions.md](./expressions-updateexpressions.md) |
| Condition and filter expressions, operators, and functions in DynamoDB | Learn about using operators and functions for filter expressions and condition expressions in DynamoDB. | [expressions-operatorsandfunctions.md](./expressions-operatorsandfunctions.md) |
| DynamoDB condition expression CLI example | Condition expressions in DynamoDB allow you to specify conditions for read and write operations, enabling conditional puts, deletes, and updates to control data access and modification. | [expressions-conditionexpressions.md](./expressions-conditionexpressions.md) |
| Enable time to live (TTL) in DynamoDB | Learn the information you need to enable Time to Live with DynamoDB tables using the DynamoDB console, AWS CLI, the AWS SDKs, or CloudFormation | [time-to-live-ttl-how-to.md](./time-to-live-ttl-how-to.md) |
| Computing time to live (TTL) in DynamoDB | Learn how to create and update TTL items in your DynamoDB table. | [time-to-live-ttl-before-you-start.md](./time-to-live-ttl-before-you-start.md) |
| Working with expired items and time to live (TTL) | Learn about working with expired items in Time to Live and how you can filter them from read and write operations. | [ttl-expired-items.md](./ttl-expired-items.md) |
| Key condition expressions for the Query operation in DynamoDB | Learn how to use a key condition expression to specify the search criteria. | [query-keyconditionexpressions.md](./query-keyconditionexpressions.md) |
| Filter expressions for the Query operation in DynamoDB | Learn how to use filter expressions to refine your query results. | [query-filterexpression.md](./query-filterexpression.md) |
| Paginating table query results in DynamoDB | Learn to use pagination when querying Amazon DynamoDB tables. | [query-pagination.md](./query-pagination.md) |
| Other aspects of working with the Query operation in DynamoDB | Learn how to limit the number of items returned, to receive a count of the number of items returned, to find out how many capacity units were consumed in the query, and how to receive strongly consistent reads if desired. | [query-other.md](./query-other.md) |
| Scanning tables in DynamoDB | If you need to search in any item's attribute in a DynamoDB table, use a scan to examine all data in the entire table. | [scan.md](./scan.md) |
| PartiQL - a SQL-compatible query language for Amazon DynamoDB | Amazon DynamoDB supports [PartiQL](https://partiql.org/), a SQL-compatible query language, to select, insert, update, and delete data in Amazon DynamoDB. | [ql-reference.md](./ql-reference.md) |
| Getting started with PartiQL for DynamoDB | Use PartiQL for DynamoDB using the console, AWS CLI, or API. | [ql-gettingstarted.md](./ql-gettingstarted.md) |
| PartiQL data types for DynamoDB | Explore the supported data types, with examples of each, for the DynamoDB implementation of the PartiQL query language. | [ql-reference-data-types.md](./ql-reference-data-types.md) |
| PartiQL select statements for DynamoDB | Learn about the SELECT statement when using PartiQL query language for DynamoDB. | [ql-reference-select.md](./ql-reference-select.md) |
| PartiQL update statements for DynamoDB | Learn about the UPDATE statement when using the PartiQL query language for DynamoDB. | [ql-reference-update.md](./ql-reference-update.md) |
| PartiQL delete statements for DynamoDB | Learn about the DELETE statement when using the PartiQL query language for DynamoDB. | [ql-reference-delete.md](./ql-reference-delete.md) |
| PartiQL insert statements for DynamoDB | Learn about the INSERT statement when using the PartiQL query language for DynamoDB. | [ql-reference-insert.md](./ql-reference-insert.md) |
| Using the EXISTS function with PartiQL for DynamoDB | Learn about the EXISTS function when using the PartiQL query language for DynamoDB. | [ql-functions-exists.md](./ql-functions-exists.md) |
| Using the BEGINS\_WITH function with PartiQL for DynamoDB | Learn about the BEGINS_WITH function when using the PartiQL query language for DynamoDB. | [ql-functions-beginswith.md](./ql-functions-beginswith.md) |
| Using the MISSING function with PartiQL for DynamoDB | Learn about the MISSING function when using the PartiQL query language for DynamoDB. | [ql-functions-missing.md](./ql-functions-missing.md) |
