# working-with-vector-indexes

| Name | Description | Path |
| --- | --- | --- |
| Using vector indexes in DynamoDB | Vector indexes are a type of index in Amazon DynamoDB that enable similarity search on vector embeddings stored in your table items. | [vectorsearch.md](./vectorsearch.md) |
| Creating and searching vector indexes | Learn how to create vector indexes, write items with vector embeddings, search for similar items, and delete vector indexes in Amazon DynamoDB. | [vectorsearchworkingwith.md](./vectorsearchworkingwith.md) |
| SearchConditionExpression reference for vector indexes | Reference for the SearchConditionExpression parameter of SearchVectors, including supported operators, vector index partition key rules, Number comparison precision, and validation errors for vector indexes in Amazon DynamoDB. | [vectorsearchfilterreference.md](./vectorsearchfilterreference.md) |
| Tutorial: Your first vector search | Create a table with a vector index, load items with vector embeddings, and run a similarity search end to end in Amazon DynamoDB. | [vectorsearchtutorial.md](./vectorsearchtutorial.md) |
| Data synchronization between tables and vector indexes | Understand how Amazon DynamoDB keeps a vector index synchronized with its base table during backfilling and ongoing writes. | [vectorsearchdatasync.md](./vectorsearchdatasync.md) |
| Best practices for vector indexes | Recommendations for choosing dimensions, distance functions, and partition keys, and for keeping embeddings accurate in Amazon DynamoDB vector indexes. | [vectorsearchbestpractices.md](./vectorsearchbestpractices.md) |
| Monitoring vector index capacity | Track the capacity consumed by vector search and vector write operations in Amazon DynamoDB using the ReturnConsumedCapacity parameter. | [vectorsearchmonitoring.md](./vectorsearchmonitoring.md) |
| Troubleshooting vector indexes | Resolve common errors when creating, writing to, and searching vector indexes in Amazon DynamoDB. | [vectorsearchtroubleshooting.md](./vectorsearchtroubleshooting.md) |
| Using vector indexes with global tables | Run similarity search in multiple AWS Regions by using vector indexes with Amazon DynamoDB global tables. | [vectorsearchglobaltables.md](./vectorsearchglobaltables.md) |
| Amazon DynamoDB Transactions: How it works | Learn how DynamoDB transactions work, including API operations, capacity management, error handling, best practices, and details for using transactional operations. | [transaction-apis.md](./transaction-apis.md) |
| Using IAM with DynamoDB transactions | Use IAM to restrict the actions that DynamoDB transactions can perform and enhance your database security and compliance. | [transaction-apis-iam.md](./transaction-apis-iam.md) |
| DynamoDB transactions example | An example Java application that demonstrates how to use DynamoDB transactions to manage a business workflow. | [transaction-example.md](./transaction-example.md) |
