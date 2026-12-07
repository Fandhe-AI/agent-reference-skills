# working-with-streams

| Name | Description | Path |
| --- | --- | --- |
| Change data capture with Amazon DynamoDB | Many applications benefit from capturing changes to items stored in a DynamoDB table, at the point in time when such changes occur. | [streamsmain.md](./streamsmain.md) |
| Using Kinesis Data Streams to capture changes to DynamoDB | You can use Amazon Kinesis Data Streams to capture changes to Amazon DynamoDB. | [kds.md](./kds.md) |
| Getting started with Kinesis Data Streams for Amazon DynamoDB | Learn how to capture data changes in DynamoDB table items using Kinesis Data Streams. | [kds-gettingstarted.md](./kds-gettingstarted.md) |
| Using shards and metrics with DynamoDB Streams and Kinesis Data Streams | Learn how to use shards and metrics in DynamoDB Streams with Kinesis Data Streams. | [kds-using-shards-and-metrics.md](./kds-using-shards-and-metrics.md) |
| Using IAM policies for Amazon Kinesis Data Streams and Amazon DynamoDB | Learn how to create custom AWS Identity and Access Management (IAM) policies to secure Amazon DynamoDB integrations with Kinesis Data Streams. | [kds-iam.md](./kds-iam.md) |
| Change data capture for DynamoDB Streams | DynamoDB Streams captures a time-ordered sequence of item-level modifications in any DynamoDB table and stores this information in a log for up to 24 hours. | [streams.md](./streams.md) |
| DynamoDB Streams and Time to Live | Learn how to use an external operation (e.g., a Lambda function) with DynamoDB Streams to capture when an item is deleted from a table and how to determine if it's a user or TTL expired system delete. | [time-to-live-ttl-streams.md](./time-to-live-ttl-streams.md) |
| Tagging DynamoDB Streams | Use the DynamoDB console or AWS CLI to add, list, or manage tags on existing Amazon DynamoDB Streams. | [tagging-streams.md](./tagging-streams.md) |
| Using the DynamoDB Streams Kinesis adapter to process stream records | Using the Amazon Kinesis Adapter is the recommended way to consume streams from Amazon DynamoDB. | [streams-kcladapter.md](./streams-kcladapter.md) |
| Migrating from KCL 1.x to KCL 3.5.x\+ | This section provides instructions for migrating your consumer application from KCL 1.x to KCL 3.5.x+. | [streams-migrating-kcl.md](./streams-migrating-kcl.md) |
| Roll back to the previous KCL version | Learn how to roll back your consumer application to the previous KCL version. | [kcl-migration-rollback.md](./kcl-migration-rollback.md) |
| Roll forward to Phase 2 KCL 3.5.x\+ after a rollback | Learn how to roll forward your consumer application to KCL 3.5.x+ after a rollback. | [kcl-migration-rollforward.md](./kcl-migration-rollforward.md) |
| Walkthrough: DynamoDB Streams Kinesis adapter | This section is a walkthrough of a Java application that uses the Amazon Kinesis Client Library and the Amazon DynamoDB Streams Kinesis Adapter. | [streams-kcladapter-walkthrough.md](./streams-kcladapter-walkthrough.md) |
| Complete program: DynamoDB Streams Kinesis adapter | View a complete program for using the DynamoDB Streams Kinesis Adapter with DynamoDB. | [streams-kcladapter-walkthrough-completeprogram.md](./streams-kcladapter-walkthrough-completeprogram.md) |
| DynamoDB Streams and AWS Lambda triggers | Amazon DynamoDB is integrated with AWS Lambda so that you can create *triggers*—pieces of code that automatically respond to events in DynamoDB Streams. | [streams-lambda.md](./streams-lambda.md) |
| Tutorial \#1: Using filters to process all events with Amazon DynamoDB and AWS Lambda using the AWS CLI | Follow this step by step tutorial to create a database trigger with Lambda and Amazon DynamoDB using node.js, IAM, AWS CLI, and JSON with a real world example. | [streams-lambda-tutorial.md](./streams-lambda-tutorial.md) |
| Tutorial \#2: Using filters to process some events with DynamoDB and Lambda | Follow this step by step tutorial to create a database trigger with Lambda and Amazon DynamoDB using node.js, IAM, AWS CLI, and JSON with a real world example. | [streams-lambda-tutorial2.md](./streams-lambda-tutorial2.md) |
