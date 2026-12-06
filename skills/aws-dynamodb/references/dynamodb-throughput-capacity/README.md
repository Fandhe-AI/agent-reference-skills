# dynamodb-throughput-capacity

| Name | Description | Path |
| --- | --- | --- |
| DynamoDB read consistency | Explore the differences between eventually consistent reads and strongly consistent reads for tables and indexes in DynamoDB. | [howitworks-readconsistency.md](./howitworks-readconsistency.md) |
| DynamoDB read and write operations | Learn how DynamoDB read and write operations consume capacity units. | [read-write-operations.md](./read-write-operations.md) |
| DynamoDB on-demand capacity mode | Amazon DynamoDB on-demand offers a truly serverless database experience that automatically scales to accommodate the most demanding workloads without capacity planning. | [on-demand-capacity-mode.md](./on-demand-capacity-mode.md) |
| DynamoDB maximum throughput for on-demand tables | Learn how to set maximum throughput for DynamoDB on-demand tables to optimize costs and protect against excessive usage, and safeguard downstream services. | [on-demand-capacity-mode-max-throughput.md](./on-demand-capacity-mode-max-throughput.md) |
| DynamoDB provisioned capacity mode | When you create a new provisioned table in DynamoDB, you must specify its *provisioned throughput capacity*. | [provisioned-capacity-mode.md](./provisioned-capacity-mode.md) |
| Managing throughput capacity automatically with DynamoDB auto scaling | Many database workloads are cyclical in nature, while others are difficult to predict in advance. | [autoscaling.md](./autoscaling.md) |
| Using the AWS Management Console with DynamoDB auto scaling | This section provides a comprehensive guide on using the AWS Console to manage DynamoDB auto scaling, including creating new tables with auto scaling enabled, enabling auto scaling on existing tables, viewing auto scaling activities, and modifying or disabling auto scaling settings. | [autoscaling-console.md](./autoscaling-console.md) |
| Using the AWS CLI to manage DynamoDB auto scaling | This tutorial demonstrates how to use the AWS CLI to manage DynamoDB auto scaling. | [autoscaling-cli.md](./autoscaling-cli.md) |
| Using the AWS SDK to configure auto scaling on Amazon DynamoDB tables | Learn how to add, change, and delete auto scaling values when in provisioned capacity mode for Amazon DynamoDB tables when using Python, Java, Node.js, Go, and other AWS SDKs. | [autoscaling-howto-sdk.md](./autoscaling-howto-sdk.md) |
| Check your DynamoDB table's current warm throughput | Use the following AWS CLI and AWS Console instructions to check your table or index's current warm throughput value. | [check-warm-throughput.md](./check-warm-throughput.md) |
| Increase your existing DynamoDB table's warm throughput | After you've checked your DynamoDB table's current warm throughput value, you can update it with the following steps: | [update-warm-throughput.md](./update-warm-throughput.md) |
| Create a new DynamoDB table with higher warm throughput | You can adjust the warm throughput values when you create your DynamoDB table by following the steps below. | [create-table-warm-throughput.md](./create-table-warm-throughput.md) |
| Understanding DynamoDB warm throughput in different scenarios | Here are some different scenarios you might encounter when working with DynamoDB warm throughput. | [warm-throughput-scenarios.md](./warm-throughput-scenarios.md) |
| DynamoDB burst and adaptive capacity | Use burst capacity to temporarily exceed your provisioned throughput for brief periods of time. | [burst-adaptive-capacity.md](./burst-adaptive-capacity.md) |
| Considerations when switching capacity modes in DynamoDB | Learn the best practices for switching between on-demand and provisioned capacity modes for your existing Amazon DynamoDB tables. | [bp-switching-capacity-modes.md](./bp-switching-capacity-modes.md) |
