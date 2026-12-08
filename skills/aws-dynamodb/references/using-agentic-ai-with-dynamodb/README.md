# using-agentic-ai-with-dynamodb

| Name | Description | Path |
| --- | --- | --- |
| Using DynamoDB as a storage backend for Strands Agents | Use Amazon DynamoDB as a durable storage backend for the Strands Agents SDK, carrying session state, long-term memories, and transcripts on a single table. | [ddb-strands-storage.md](./ddb-strands-storage.md) |
| Using DynamoDB with LangChain | Use Amazon DynamoDB with LangChain for durable chat message history and as a vector store for similarity search over document embeddings. | [ddb-langchain.md](./ddb-langchain.md) |
| Using DynamoDB as a checkpoint store for LangGraph agents | Use Amazon DynamoDB as a persistent checkpoint store for LangGraph agents to maintain conversation state, enable human-in-the-loop workflows, and support fault tolerance. | [ddb-langgraph-checkpoint.md](./ddb-langgraph-checkpoint.md) |
| Semantic long-term memory for LangGraph agents | Give LangGraph agents semantic long-term memory using Amazon DynamoDB vector indexes through the DynamoDBStore connector, with memory scoped per user, per agent, or per tenant. | [ddb-langgraph-memory.md](./ddb-langgraph-memory.md) |
| Requesting a quota increase in DynamoDB | You can request a quota increase for each Region using the Service Quotas console, AWS CLI or a support case. | [requestingquotaincrease.md](./requestingquotaincrease.md) |
| Quotas in Amazon DynamoDB | Examine the service, account, and table level quotas in place with DynamoDB, and learn which are default values and which can be tuned for your workloads. | [servicequotas.md](./servicequotas.md) |
| Constraints in Amazon DynamoDB | Understand the constraints when working with DynamoDB. | [constraints.md](./constraints.md) |
