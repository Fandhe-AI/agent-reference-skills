---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/application-auto-scaling/service/2016-02-06/application-auto-scaling-2016-02-06.json
---

# Application Auto Scaling operations (application-auto-scaling)

## Signature / Usage

Operations of `application-auto-scaling` (sdkId `Application Auto Scaling`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DeleteScalingPolicy`

- Deletes the specified scaling policy for an Application Auto Scaling scalable target.<br>Deleting a step scaling policy deletes the underlying alarm action, but does not delete the CloudWatch alarm associated with the scaling policy, even if it no longer has an associated action.<br>For more information, see [Delete a step scaling policy](https://docs.aws.amazon.com/autoscaling/application/userguide/create-step-scaling-policy-cli.html#delete-step-scaling-policy) and [Delete a target tracking scaling policy](https://docs.aws.amazon.com/autoscaling/application/userguide/create-target-tracking-policy-cli.html#delete-target-tracking-policy) in the Application Auto Scaling User Guide.
- HTTP: `POST /` with `X-Amz-Target: AnyScaleFrontendService.DeleteScalingPolicy`
- CLI: `aws application-autoscaling delete-scaling-policy`
- boto3: `delete_scaling_policy` (client `application-autoscaling`)
- IAM actions: `application-autoscaling:DeleteScalingPolicy`

Request (`DeleteScalingPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyName` | string | yes | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the scaling policy. |
| `ServiceNamespace` | [ServiceNamespace](shapes-1.md#servicenamespace) | yes |  | The namespace of the Amazon Web Services service that provides the resource. For a resource provided by your own application or service, use `custom-resource` instead. |
| `ResourceId` | string | yes | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The identifier of the resource associated with the scalable target. This string consists of the resource type and unique identifier.<br>- ECS service - The resource type is `service` and the unique identifier is the cluster name and service name. Example: `service/my-cluster/my-service`.<br>- Spot Fleet - The resource type is `spot-fleet-request` and the unique identifier is the Spot Fleet request ID. Example: `spot-fleet-request/sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE`.<br>- EMR cluster - The resource type is `instancegroup` and the unique identifier is the cluster ID and instance group ID. Example: `instancegroup/j-2EEZNYKUA1NTV/ig-1791Y4E1L8YI0`.<br>- AppStream 2.0 fleet - The resource type is `fleet` and the unique identifier is the fleet name. Example: `fleet/sample-fleet`.<br>- DynamoDB table - The resource type is `table` and the unique identifier is the table name. Example: `table/my-table`.<br>- DynamoDB global secondary index - The resource type is `index` and the unique identifier is the index name. Example: `table/my-table/index/my-table-index`.<br>- Aurora DB cluster - The resource type is `cluster` and the unique identifier is the cluster name. Example: `cluster:my-db-cluster`.<br>- SageMaker endpoint variant - The resource type is `variant` and the unique identifier is the resource ID. Example: `endpoint/my-end-point/variant/KMeansClustering`.<br>- Custom resources are not supported with a resource type. This parameter must specify the `OutputValue` from the CloudFormation template stack used to access the resources. The unique identifier is defined by the service provider. More information is available in our [GitHub repository](https://github.com/aws/aws-auto-scaling-custom-resource).<br>- Amazon Comprehend document classification endpoint - The resource type and unique identifier are specified using the endpoint ARN. Example: `arn:aws:comprehend:us-west-2:123456789012:document-classifier-endpoint/EXAMPLE`.<br>- Amazon Comprehend entity recognizer endpoint - The resource type and unique identifier are specified using the endpoint ARN. Example: `arn:aws:comprehend:us-west-2:123456789012:entity-recognizer-endpoint/EXAMPLE`.<br>- Lambda provisioned concurrency - The resource type is `function` and the unique identifier is the function name with a function version or alias name suffix that is not `$LATEST`. Example: `function:my-function:prod` or `function:my-function:1`.<br>- Amazon Keyspaces table - The resource type is `table` and the unique identifier is the table name. Example: `keyspace/mykeyspace/table/mytable`.<br>- Amazon MSK cluster - The resource type and unique identifier are specified using the cluster ARN. Example: `arn:aws:kafka:us-east-1:123456789012:cluster/demo-cluster-1/6357e0b2-0e6a-4b86-a0b4-70df934c2e31-5`.<br>- Amazon ElastiCache replication group - The resource type is `replication-group` and the unique identifier is the replication group name. Example: `replication-group/mycluster`.<br>- Amazon ElastiCache cache cluster - The resource type is `cache-cluster` and the unique identifier is the cache cluster name. Example: `cache-cluster/mycluster`.<br>- Neptune cluster - The resource type is `cluster` and the unique identifier is the cluster name. Example: `cluster:mycluster`.<br>- SageMaker serverless endpoint - The resource type is `variant` and the unique identifier is the resource ID. Example: `endpoint/my-end-point/variant/KMeansClustering`.<br>- SageMaker inference component - The resource type is `inference-component` and the unique identifier is the resource ID. Example: `inference-component/my-inference-component`.<br>- Pool of WorkSpaces - The resource type is `workspacespool` and the unique identifier is the pool ID. Example: `workspacespool/wspool-123456`. |
| `ScalableDimension` | [ScalableDimension](shapes-1.md#scalabledimension) | yes |  | The scalable dimension. This string consists of the service namespace, resource type, and scaling property.<br>- `ecs:service:DesiredCount` - The task count of an ECS service.<br>- `elasticmapreduce:instancegroup:InstanceCount` - The instance count of an EMR Instance Group.<br>- `ec2:spot-fleet-request:TargetCapacity` - The target capacity of a Spot Fleet.<br>- `appstream:fleet:DesiredCapacity` - The capacity of an AppStream 2.0 fleet.<br>- `dynamodb:table:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB table.<br>- `dynamodb:table:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB table.<br>- `dynamodb:index:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB global secondary index.<br>- `dynamodb:index:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB global secondary index.<br>- `rds:cluster:ReadReplicaCount` - The count of Aurora Replicas in an Aurora DB cluster. Available for Aurora MySQL-compatible edition and Aurora PostgreSQL-compatible edition.<br>- `sagemaker:variant:DesiredInstanceCount` - The number of EC2 instances for a SageMaker model endpoint variant.<br>- `custom-resource:ResourceType:Property` - The scalable dimension for a custom resource provided by your own application or service.<br>- `comprehend:document-classifier-endpoint:DesiredInferenceUnits` - The number of inference units for an Amazon Comprehend document classification endpoint.<br>- `comprehend:entity-recognizer-endpoint:DesiredInferenceUnits` - The number of inference units for an Amazon Comprehend entity recognizer endpoint.<br>- `lambda:function:ProvisionedConcurrency` - The provisioned concurrency for a Lambda function.<br>- `cassandra:table:ReadCapacityUnits` - The provisioned read capacity for an Amazon Keyspaces table.<br>- `cassandra:table:WriteCapacityUnits` - The provisioned write capacity for an Amazon Keyspaces table.<br>- `kafka:broker-storage:VolumeSize` - The provisioned volume size (in GiB) for brokers in an Amazon MSK cluster.<br>- `elasticache:cache-cluster:Nodes` - The number of nodes for an Amazon ElastiCache cache cluster.<br>- `elasticache:replication-group:NodeGroups` - The number of node groups for an Amazon ElastiCache replication group.<br>- `elasticache:replication-group:Replicas` - The number of replicas per node group for an Amazon ElastiCache replication group.<br>- `neptune:cluster:ReadReplicaCount` - The count of read replicas in an Amazon Neptune DB cluster.<br>- `sagemaker:variant:DesiredProvisionedConcurrency` - The provisioned concurrency for a SageMaker serverless endpoint.<br>- `sagemaker:inference-component:DesiredCopyCount` - The number of copies across an endpoint for a SageMaker inference component.<br>- `workspaces:workspacespool:DesiredUserSessions` - The number of user sessions for the WorkSpaces in the pool. |

Response (`DeleteScalingPolicyResponse`):

(no members)

Errors: [`ConcurrentUpdateException`](shapes-1.md#concurrentupdateexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`ObjectNotFoundException`](shapes-1.md#objectnotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteScalingPolicy`, lines 1414-1424 of the model file, verbatim): To delete a scaling policy

```json
          {
            "title": "To delete a scaling policy",
            "documentation": "This example deletes a scaling policy for the Amazon ECS service called web-app, which is running in the default cluster.",
            "input": {
              "PolicyName": "web-app-cpu-lt-25",
              "ServiceNamespace": "ecs",
              "ResourceId": "service/default/web-app",
              "ScalableDimension": "ecs:service:DesiredCount"
            },
            "output": {}
          }
```

### `DeleteScheduledAction`

- Deletes the specified scheduled action for an Application Auto Scaling scalable target.<br>For more information, see [Delete a scheduled action](https://docs.aws.amazon.com/autoscaling/application/userguide/scheduled-scaling-additional-cli-commands.html#delete-scheduled-action) in the Application Auto Scaling User Guide.
- HTTP: `POST /` with `X-Amz-Target: AnyScaleFrontendService.DeleteScheduledAction`
- CLI: `aws application-autoscaling delete-scheduled-action`
- boto3: `delete_scheduled_action` (client `application-autoscaling`)
- IAM actions: `application-autoscaling:DeleteScheduledAction`

Request (`DeleteScheduledActionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceNamespace` | [ServiceNamespace](shapes-1.md#servicenamespace) | yes |  | The namespace of the Amazon Web Services service that provides the resource. For a resource provided by your own application or service, use `custom-resource` instead. |
| `ScheduledActionName` | string | yes | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name of the scheduled action. |
| `ResourceId` | string | yes | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The identifier of the resource associated with the scheduled action. This string consists of the resource type and unique identifier.<br>- ECS service - The resource type is `service` and the unique identifier is the cluster name and service name. Example: `service/my-cluster/my-service`.<br>- Spot Fleet - The resource type is `spot-fleet-request` and the unique identifier is the Spot Fleet request ID. Example: `spot-fleet-request/sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE`.<br>- EMR cluster - The resource type is `instancegroup` and the unique identifier is the cluster ID and instance group ID. Example: `instancegroup/j-2EEZNYKUA1NTV/ig-1791Y4E1L8YI0`.<br>- AppStream 2.0 fleet - The resource type is `fleet` and the unique identifier is the fleet name. Example: `fleet/sample-fleet`.<br>- DynamoDB table - The resource type is `table` and the unique identifier is the table name. Example: `table/my-table`.<br>- DynamoDB global secondary index - The resource type is `index` and the unique identifier is the index name. Example: `table/my-table/index/my-table-index`.<br>- Aurora DB cluster - The resource type is `cluster` and the unique identifier is the cluster name. Example: `cluster:my-db-cluster`.<br>- SageMaker endpoint variant - The resource type is `variant` and the unique identifier is the resource ID. Example: `endpoint/my-end-point/variant/KMeansClustering`.<br>- Custom resources are not supported with a resource type. This parameter must specify the `OutputValue` from the CloudFormation template stack used to access the resources. The unique identifier is defined by the service provider. More information is available in our [GitHub repository](https://github.com/aws/aws-auto-scaling-custom-resource).<br>- Amazon Comprehend document classification endpoint - The resource type and unique identifier are specified using the endpoint ARN. Example: `arn:aws:comprehend:us-west-2:123456789012:document-classifier-endpoint/EXAMPLE`.<br>- Amazon Comprehend entity recognizer endpoint - The resource type and unique identifier are specified using the endpoint ARN. Example: `arn:aws:comprehend:us-west-2:123456789012:entity-recognizer-endpoint/EXAMPLE`.<br>- Lambda provisioned concurrency - The resource type is `function` and the unique identifier is the function name with a function version or alias name suffix that is not `$LATEST`. Example: `function:my-function:prod` or `function:my-function:1`.<br>- Amazon Keyspaces table - The resource type is `table` and the unique identifier is the table name. Example: `keyspace/mykeyspace/table/mytable`.<br>- Amazon MSK cluster - The resource type and unique identifier are specified using the cluster ARN. Example: `arn:aws:kafka:us-east-1:123456789012:cluster/demo-cluster-1/6357e0b2-0e6a-4b86-a0b4-70df934c2e31-5`.<br>- Amazon ElastiCache replication group - The resource type is `replication-group` and the unique identifier is the replication group name. Example: `replication-group/mycluster`.<br>- Amazon ElastiCache cache cluster - The resource type is `cache-cluster` and the unique identifier is the cache cluster name. Example: `cache-cluster/mycluster`.<br>- Neptune cluster - The resource type is `cluster` and the unique identifier is the cluster name. Example: `cluster:mycluster`.<br>- SageMaker serverless endpoint - The resource type is `variant` and the unique identifier is the resource ID. Example: `endpoint/my-end-point/variant/KMeansClustering`.<br>- SageMaker inference component - The resource type is `inference-component` and the unique identifier is the resource ID. Example: `inference-component/my-inference-component`.<br>- Pool of WorkSpaces - The resource type is `workspacespool` and the unique identifier is the pool ID. Example: `workspacespool/wspool-123456`. |
| `ScalableDimension` | [ScalableDimension](shapes-1.md#scalabledimension) | yes |  | The scalable dimension. This string consists of the service namespace, resource type, and scaling property.<br>- `ecs:service:DesiredCount` - The task count of an ECS service.<br>- `elasticmapreduce:instancegroup:InstanceCount` - The instance count of an EMR Instance Group.<br>- `ec2:spot-fleet-request:TargetCapacity` - The target capacity of a Spot Fleet.<br>- `appstream:fleet:DesiredCapacity` - The capacity of an AppStream 2.0 fleet.<br>- `dynamodb:table:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB table.<br>- `dynamodb:table:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB table.<br>- `dynamodb:index:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB global secondary index.<br>- `dynamodb:index:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB global secondary index.<br>- `rds:cluster:ReadReplicaCount` - The count of Aurora Replicas in an Aurora DB cluster. Available for Aurora MySQL-compatible edition and Aurora PostgreSQL-compatible edition.<br>- `sagemaker:variant:DesiredInstanceCount` - The number of EC2 instances for a SageMaker model endpoint variant.<br>- `custom-resource:ResourceType:Property` - The scalable dimension for a custom resource provided by your own application or service.<br>- `comprehend:document-classifier-endpoint:DesiredInferenceUnits` - The number of inference units for an Amazon Comprehend document classification endpoint.<br>- `comprehend:entity-recognizer-endpoint:DesiredInferenceUnits` - The number of inference units for an Amazon Comprehend entity recognizer endpoint.<br>- `lambda:function:ProvisionedConcurrency` - The provisioned concurrency for a Lambda function.<br>- `cassandra:table:ReadCapacityUnits` - The provisioned read capacity for an Amazon Keyspaces table.<br>- `cassandra:table:WriteCapacityUnits` - The provisioned write capacity for an Amazon Keyspaces table.<br>- `kafka:broker-storage:VolumeSize` - The provisioned volume size (in GiB) for brokers in an Amazon MSK cluster.<br>- `elasticache:cache-cluster:Nodes` - The number of nodes for an Amazon ElastiCache cache cluster.<br>- `elasticache:replication-group:NodeGroups` - The number of node groups for an Amazon ElastiCache replication group.<br>- `elasticache:replication-group:Replicas` - The number of replicas per node group for an Amazon ElastiCache replication group.<br>- `neptune:cluster:ReadReplicaCount` - The count of read replicas in an Amazon Neptune DB cluster.<br>- `sagemaker:variant:DesiredProvisionedConcurrency` - The provisioned concurrency for a SageMaker serverless endpoint.<br>- `sagemaker:inference-component:DesiredCopyCount` - The number of copies across an endpoint for a SageMaker inference component.<br>- `workspaces:workspacespool:DesiredUserSessions` - The number of user sessions for the WorkSpaces in the pool. |

Response (`DeleteScheduledActionResponse`):

(no members)

Errors: [`ConcurrentUpdateException`](shapes-1.md#concurrentupdateexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`ObjectNotFoundException`](shapes-1.md#objectnotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteScheduledAction`, lines 1496-1506 of the model file, verbatim): To delete a scheduled action

```json
          {
            "title": "To delete a scheduled action",
            "documentation": "This example deletes a scheduled action for the AppStream 2.0 fleet called sample-fleet.",
            "input": {
              "ServiceNamespace": "appstream",
              "ScheduledActionName": "my-recurring-action",
              "ResourceId": "fleet/sample-fleet",
              "ScalableDimension": "appstream:fleet:DesiredCapacity"
            },
            "output": {}
          }
```

### `DeregisterScalableTarget`

- Deregisters an Application Auto Scaling scalable target when you have finished using it. To see which resources have been registered, use [DescribeScalableTargets](https://docs.aws.amazon.com/autoscaling/application/APIReference/API_DescribeScalableTargets.html).<br>Note:<br>Deregistering a scalable target deletes the scaling policies and the scheduled actions that are associated with it.
- HTTP: `POST /` with `X-Amz-Target: AnyScaleFrontendService.DeregisterScalableTarget`
- CLI: `aws application-autoscaling deregister-scalable-target`
- boto3: `deregister_scalable_target` (client `application-autoscaling`)
- IAM actions: `application-autoscaling:DeregisterScalableTarget`

Request (`DeregisterScalableTargetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceNamespace` | [ServiceNamespace](shapes-1.md#servicenamespace) | yes |  | The namespace of the Amazon Web Services service that provides the resource. For a resource provided by your own application or service, use `custom-resource` instead. |
| `ResourceId` | string | yes | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The identifier of the resource associated with the scalable target. This string consists of the resource type and unique identifier.<br>- ECS service - The resource type is `service` and the unique identifier is the cluster name and service name. Example: `service/my-cluster/my-service`.<br>- Spot Fleet - The resource type is `spot-fleet-request` and the unique identifier is the Spot Fleet request ID. Example: `spot-fleet-request/sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE`.<br>- EMR cluster - The resource type is `instancegroup` and the unique identifier is the cluster ID and instance group ID. Example: `instancegroup/j-2EEZNYKUA1NTV/ig-1791Y4E1L8YI0`.<br>- AppStream 2.0 fleet - The resource type is `fleet` and the unique identifier is the fleet name. Example: `fleet/sample-fleet`.<br>- DynamoDB table - The resource type is `table` and the unique identifier is the table name. Example: `table/my-table`.<br>- DynamoDB global secondary index - The resource type is `index` and the unique identifier is the index name. Example: `table/my-table/index/my-table-index`.<br>- Aurora DB cluster - The resource type is `cluster` and the unique identifier is the cluster name. Example: `cluster:my-db-cluster`.<br>- SageMaker endpoint variant - The resource type is `variant` and the unique identifier is the resource ID. Example: `endpoint/my-end-point/variant/KMeansClustering`.<br>- Custom resources are not supported with a resource type. This parameter must specify the `OutputValue` from the CloudFormation template stack used to access the resources. The unique identifier is defined by the service provider. More information is available in our [GitHub repository](https://github.com/aws/aws-auto-scaling-custom-resource).<br>- Amazon Comprehend document classification endpoint - The resource type and unique identifier are specified using the endpoint ARN. Example: `arn:aws:comprehend:us-west-2:123456789012:document-classifier-endpoint/EXAMPLE`.<br>- Amazon Comprehend entity recognizer endpoint - The resource type and unique identifier are specified using the endpoint ARN. Example: `arn:aws:comprehend:us-west-2:123456789012:entity-recognizer-endpoint/EXAMPLE`.<br>- Lambda provisioned concurrency - The resource type is `function` and the unique identifier is the function name with a function version or alias name suffix that is not `$LATEST`. Example: `function:my-function:prod` or `function:my-function:1`.<br>- Amazon Keyspaces table - The resource type is `table` and the unique identifier is the table name. Example: `keyspace/mykeyspace/table/mytable`.<br>- Amazon MSK cluster - The resource type and unique identifier are specified using the cluster ARN. Example: `arn:aws:kafka:us-east-1:123456789012:cluster/demo-cluster-1/6357e0b2-0e6a-4b86-a0b4-70df934c2e31-5`.<br>- Amazon ElastiCache replication group - The resource type is `replication-group` and the unique identifier is the replication group name. Example: `replication-group/mycluster`.<br>- Amazon ElastiCache cache cluster - The resource type is `cache-cluster` and the unique identifier is the cache cluster name. Example: `cache-cluster/mycluster`.<br>- Neptune cluster - The resource type is `cluster` and the unique identifier is the cluster name. Example: `cluster:mycluster`.<br>- SageMaker serverless endpoint - The resource type is `variant` and the unique identifier is the resource ID. Example: `endpoint/my-end-point/variant/KMeansClustering`.<br>- SageMaker inference component - The resource type is `inference-component` and the unique identifier is the resource ID. Example: `inference-component/my-inference-component`.<br>- Pool of WorkSpaces - The resource type is `workspacespool` and the unique identifier is the pool ID. Example: `workspacespool/wspool-123456`. |
| `ScalableDimension` | [ScalableDimension](shapes-1.md#scalabledimension) | yes |  | The scalable dimension associated with the scalable target. This string consists of the service namespace, resource type, and scaling property.<br>- `ecs:service:DesiredCount` - The task count of an ECS service.<br>- `elasticmapreduce:instancegroup:InstanceCount` - The instance count of an EMR Instance Group.<br>- `ec2:spot-fleet-request:TargetCapacity` - The target capacity of a Spot Fleet.<br>- `appstream:fleet:DesiredCapacity` - The capacity of an AppStream 2.0 fleet.<br>- `dynamodb:table:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB table.<br>- `dynamodb:table:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB table.<br>- `dynamodb:index:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB global secondary index.<br>- `dynamodb:index:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB global secondary index.<br>- `rds:cluster:ReadReplicaCount` - The count of Aurora Replicas in an Aurora DB cluster. Available for Aurora MySQL-compatible edition and Aurora PostgreSQL-compatible edition.<br>- `sagemaker:variant:DesiredInstanceCount` - The number of EC2 instances for a SageMaker model endpoint variant.<br>- `custom-resource:ResourceType:Property` - The scalable dimension for a custom resource provided by your own application or service.<br>- `comprehend:document-classifier-endpoint:DesiredInferenceUnits` - The number of inference units for an Amazon Comprehend document classification endpoint.<br>- `comprehend:entity-recognizer-endpoint:DesiredInferenceUnits` - The number of inference units for an Amazon Comprehend entity recognizer endpoint.<br>- `lambda:function:ProvisionedConcurrency` - The provisioned concurrency for a Lambda function.<br>- `cassandra:table:ReadCapacityUnits` - The provisioned read capacity for an Amazon Keyspaces table.<br>- `cassandra:table:WriteCapacityUnits` - The provisioned write capacity for an Amazon Keyspaces table.<br>- `kafka:broker-storage:VolumeSize` - The provisioned volume size (in GiB) for brokers in an Amazon MSK cluster.<br>- `elasticache:cache-cluster:Nodes` - The number of nodes for an Amazon ElastiCache cache cluster.<br>- `elasticache:replication-group:NodeGroups` - The number of node groups for an Amazon ElastiCache replication group.<br>- `elasticache:replication-group:Replicas` - The number of replicas per node group for an Amazon ElastiCache replication group.<br>- `neptune:cluster:ReadReplicaCount` - The count of read replicas in an Amazon Neptune DB cluster.<br>- `sagemaker:variant:DesiredProvisionedConcurrency` - The provisioned concurrency for a SageMaker serverless endpoint.<br>- `sagemaker:inference-component:DesiredCopyCount` - The number of copies across an endpoint for a SageMaker inference component.<br>- `workspaces:workspacespool:DesiredUserSessions` - The number of user sessions for the WorkSpaces in the pool. |

Response (`DeregisterScalableTargetResponse`):

(no members)

Errors: [`ConcurrentUpdateException`](shapes-1.md#concurrentupdateexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`ObjectNotFoundException`](shapes-1.md#objectnotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DeregisterScalableTarget`, lines 1578-1587 of the model file, verbatim): To deregister a scalable target

```json
          {
            "title": "To deregister a scalable target",
            "documentation": "This example deregisters a scalable target for an Amazon ECS service called web-app that is running in the default cluster.",
            "input": {
              "ServiceNamespace": "ecs",
              "ResourceId": "service/default/web-app",
              "ScalableDimension": "ecs:service:DesiredCount"
            },
            "output": {}
          }
```

### `DescribeScalableTargets`

- Gets information about the scalable targets in the specified namespace.<br>You can filter the results using `ResourceIds` and `ScalableDimension`.
- HTTP: `POST /` with `X-Amz-Target: AnyScaleFrontendService.DescribeScalableTargets`
- CLI: `aws application-autoscaling describe-scalable-targets`
- boto3: `describe_scalable_targets` (client `application-autoscaling`)
- IAM actions: `application-autoscaling:DescribeScalableTargets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ScalableTargets`, pageSize `MaxResults`

Request (`DescribeScalableTargetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceNamespace` | [ServiceNamespace](shapes-1.md#servicenamespace) | yes |  | The namespace of the Amazon Web Services service that provides the resource. For a resource provided by your own application or service, use `custom-resource` instead. |
| `ResourceIds` | list<string> | no | length 0..50 | The identifier of the resource associated with the scalable target. This string consists of the resource type and unique identifier.<br>- ECS service - The resource type is `service` and the unique identifier is the cluster name and service name. Example: `service/my-cluster/my-service`.<br>- Spot Fleet - The resource type is `spot-fleet-request` and the unique identifier is the Spot Fleet request ID. Example: `spot-fleet-request/sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE`.<br>- EMR cluster - The resource type is `instancegroup` and the unique identifier is the cluster ID and instance group ID. Example: `instancegroup/j-2EEZNYKUA1NTV/ig-1791Y4E1L8YI0`.<br>- AppStream 2.0 fleet - The resource type is `fleet` and the unique identifier is the fleet name. Example: `fleet/sample-fleet`.<br>- DynamoDB table - The resource type is `table` and the unique identifier is the table name. Example: `table/my-table`.<br>- DynamoDB global secondary index - The resource type is `index` and the unique identifier is the index name. Example: `table/my-table/index/my-table-index`.<br>- Aurora DB cluster - The resource type is `cluster` and the unique identifier is the cluster name. Example: `cluster:my-db-cluster`.<br>- SageMaker endpoint variant - The resource type is `variant` and the unique identifier is the resource ID. Example: `endpoint/my-end-point/variant/KMeansClustering`.<br>- Custom resources are not supported with a resource type. This parameter must specify the `OutputValue` from the CloudFormation template stack used to access the resources. The unique identifier is defined by the service provider. More information is available in our [GitHub repository](https://github.com/aws/aws-auto-scaling-custom-resource).<br>- Amazon Comprehend document classification endpoint - The resource type and unique identifier are specified using the endpoint ARN. Example: `arn:aws:comprehend:us-west-2:123456789012:document-classifier-endpoint/EXAMPLE`.<br>- Amazon Comprehend entity recognizer endpoint - The resource type and unique identifier are specified using the endpoint ARN. Example: `arn:aws:comprehend:us-west-2:123456789012:entity-recognizer-endpoint/EXAMPLE`.<br>- Lambda provisioned concurrency - The resource type is `function` and the unique identifier is the function name with a function version or alias name suffix that is not `$LATEST`. Example: `function:my-function:prod` or `function:my-function:1`.<br>- Amazon Keyspaces table - The resource type is `table` and the unique identifier is the table name. Example: `keyspace/mykeyspace/table/mytable`.<br>- Amazon MSK cluster - The resource type and unique identifier are specified using the cluster ARN. Example: `arn:aws:kafka:us-east-1:123456789012:cluster/demo-cluster-1/6357e0b2-0e6a-4b86-a0b4-70df934c2e31-5`.<br>- Amazon ElastiCache replication group - The resource type is `replication-group` and the unique identifier is the replication group name. Example: `replication-group/mycluster`.<br>- Amazon ElastiCache cache cluster - The resource type is `cache-cluster` and the unique identifier is the cache cluster name. Example: `cache-cluster/mycluster`.<br>- Neptune cluster - The resource type is `cluster` and the unique identifier is the cluster name. Example: `cluster:mycluster`.<br>- SageMaker serverless endpoint - The resource type is `variant` and the unique identifier is the resource ID. Example: `endpoint/my-end-point/variant/KMeansClustering`.<br>- SageMaker inference component - The resource type is `inference-component` and the unique identifier is the resource ID. Example: `inference-component/my-inference-component`.<br>- Pool of WorkSpaces - The resource type is `workspacespool` and the unique identifier is the pool ID. Example: `workspacespool/wspool-123456`. |
| `ScalableDimension` | [ScalableDimension](shapes-1.md#scalabledimension) | no |  | The scalable dimension associated with the scalable target. This string consists of the service namespace, resource type, and scaling property. If you specify a scalable dimension, you must also specify a resource ID.<br>- `ecs:service:DesiredCount` - The task count of an ECS service.<br>- `elasticmapreduce:instancegroup:InstanceCount` - The instance count of an EMR Instance Group.<br>- `ec2:spot-fleet-request:TargetCapacity` - The target capacity of a Spot Fleet.<br>- `appstream:fleet:DesiredCapacity` - The capacity of an AppStream 2.0 fleet.<br>- `dynamodb:table:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB table.<br>- `dynamodb:table:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB table.<br>- `dynamodb:index:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB global secondary index.<br>- `dynamodb:index:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB global secondary index.<br>- `rds:cluster:ReadReplicaCount` - The count of Aurora Replicas in an Aurora DB cluster. Available for Aurora MySQL-compatible edition and Aurora PostgreSQL-compatible edition.<br>- `sagemaker:variant:DesiredInstanceCount` - The number of EC2 instances for a SageMaker model endpoint variant.<br>- `custom-resource:ResourceType:Property` - The scalable dimension for a custom resource provided by your own application or service.<br>- `comprehend:document-classifier-endpoint:DesiredInferenceUnits` - The number of inference units for an Amazon Comprehend document classification endpoint.<br>- `comprehend:entity-recognizer-endpoint:DesiredInferenceUnits` - The number of inference units for an Amazon Comprehend entity recognizer endpoint.<br>- `lambda:function:ProvisionedConcurrency` - The provisioned concurrency for a Lambda function.<br>- `cassandra:table:ReadCapacityUnits` - The provisioned read capacity for an Amazon Keyspaces table.<br>- `cassandra:table:WriteCapacityUnits` - The provisioned write capacity for an Amazon Keyspaces table.<br>- `kafka:broker-storage:VolumeSize` - The provisioned volume size (in GiB) for brokers in an Amazon MSK cluster.<br>- `elasticache:cache-cluster:Nodes` - The number of nodes for an Amazon ElastiCache cache cluster.<br>- `elasticache:replication-group:NodeGroups` - The number of node groups for an Amazon ElastiCache replication group.<br>- `elasticache:replication-group:Replicas` - The number of replicas per node group for an Amazon ElastiCache replication group.<br>- `neptune:cluster:ReadReplicaCount` - The count of read replicas in an Amazon Neptune DB cluster.<br>- `sagemaker:variant:DesiredProvisionedConcurrency` - The provisioned concurrency for a SageMaker serverless endpoint.<br>- `sagemaker:inference-component:DesiredCopyCount` - The number of copies across an endpoint for a SageMaker inference component.<br>- `workspaces:workspacespool:DesiredUserSessions` - The number of user sessions for the WorkSpaces in the pool. |
| `MaxResults` | integer | no |  | The maximum number of scalable targets. This value can be between 1 and 50. The default value is 50.<br>If this parameter is used, the operation returns up to `MaxResults` results at a time, along with a `NextToken` value. To get the next set of results, include the `NextToken` value in a subsequent call. If this parameter is not used, the operation returns up to 50 results and a `NextToken` value, if applicable. |
| `NextToken` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The token for the next set of results. |

Response (`DescribeScalableTargetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ScalableTargets` | list<[ScalableTarget](shapes-1.md#scalabletarget)> |  | The scalable targets that match the request parameters. |
| `NextToken` | string | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The token required to get the next set of results. This value is `null` if there are no more results to return. |

Errors: [`ConcurrentUpdateException`](shapes-1.md#concurrentupdateexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DescribeScalableTargets`, lines 1652-1676 of the model file, verbatim): To describe scalable targets

```json
          {
            "title": "To describe scalable targets",
            "documentation": "This example describes the scalable targets for the ECS service namespace.",
            "input": {
              "ServiceNamespace": "ecs"
            },
            "output": {
              "ScalableTargets": [
                {
                  "ScalableDimension": "ecs:service:DesiredCount",
                  "ResourceId": "service/default/web-app",
                  "RoleARN": "arn:aws:iam::012345678910:role/aws-service-role/ecs.application-autoscaling.amazonaws.com/AWSServiceRoleForApplicationAutoScaling_ECSService",
                  "CreationTime": "2019-05-06T11:21:46.199Z",
                  "MinCapacity": 1,
                  "ServiceNamespace": "ecs",
                  "MaxCapacity": 10,
                  "SuspendedState": {
                    "DynamicScalingInSuspended": false,
                    "DynamicScalingOutSuspended": false,
                    "ScheduledScalingSuspended": false
                  }
                }
              ]
            }
          }
```

### `DescribeScalingActivities`

- Provides descriptive information about the scaling activities in the specified namespace from the previous six weeks.<br>You can filter the results using `ResourceId` and `ScalableDimension`.<br>For information about viewing scaling activities using the Amazon Web Services CLI, see [Scaling activities for Application Auto Scaling](https://docs.aws.amazon.com/autoscaling/application/userguide/application-auto-scaling-scaling-activities.html).
- HTTP: `POST /` with `X-Amz-Target: AnyScaleFrontendService.DescribeScalingActivities`
- CLI: `aws application-autoscaling describe-scaling-activities`
- boto3: `describe_scaling_activities` (client `application-autoscaling`)
- IAM actions: `application-autoscaling:DescribeScalingActivities`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ScalingActivities`, pageSize `MaxResults`

Request (`DescribeScalingActivitiesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceNamespace` | [ServiceNamespace](shapes-1.md#servicenamespace) | yes |  | The namespace of the Amazon Web Services service that provides the resource. For a resource provided by your own application or service, use `custom-resource` instead. |
| `ResourceId` | string | no | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The identifier of the resource associated with the scaling activity. This string consists of the resource type and unique identifier.<br>- ECS service - The resource type is `service` and the unique identifier is the cluster name and service name. Example: `service/my-cluster/my-service`.<br>- Spot Fleet - The resource type is `spot-fleet-request` and the unique identifier is the Spot Fleet request ID. Example: `spot-fleet-request/sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE`.<br>- EMR cluster - The resource type is `instancegroup` and the unique identifier is the cluster ID and instance group ID. Example: `instancegroup/j-2EEZNYKUA1NTV/ig-1791Y4E1L8YI0`.<br>- AppStream 2.0 fleet - The resource type is `fleet` and the unique identifier is the fleet name. Example: `fleet/sample-fleet`.<br>- DynamoDB table - The resource type is `table` and the unique identifier is the table name. Example: `table/my-table`.<br>- DynamoDB global secondary index - The resource type is `index` and the unique identifier is the index name. Example: `table/my-table/index/my-table-index`.<br>- Aurora DB cluster - The resource type is `cluster` and the unique identifier is the cluster name. Example: `cluster:my-db-cluster`.<br>- SageMaker endpoint variant - The resource type is `variant` and the unique identifier is the resource ID. Example: `endpoint/my-end-point/variant/KMeansClustering`.<br>- Custom resources are not supported with a resource type. This parameter must specify the `OutputValue` from the CloudFormation template stack used to access the resources. The unique identifier is defined by the service provider. More information is available in our [GitHub repository](https://github.com/aws/aws-auto-scaling-custom-resource).<br>- Amazon Comprehend document classification endpoint - The resource type and unique identifier are specified using the endpoint ARN. Example: `arn:aws:comprehend:us-west-2:123456789012:document-classifier-endpoint/EXAMPLE`.<br>- Amazon Comprehend entity recognizer endpoint - The resource type and unique identifier are specified using the endpoint ARN. Example: `arn:aws:comprehend:us-west-2:123456789012:entity-recognizer-endpoint/EXAMPLE`.<br>- Lambda provisioned concurrency - The resource type is `function` and the unique identifier is the function name with a function version or alias name suffix that is not `$LATEST`. Example: `function:my-function:prod` or `function:my-function:1`.<br>- Amazon Keyspaces table - The resource type is `table` and the unique identifier is the table name. Example: `keyspace/mykeyspace/table/mytable`.<br>- Amazon MSK cluster - The resource type and unique identifier are specified using the cluster ARN. Example: `arn:aws:kafka:us-east-1:123456789012:cluster/demo-cluster-1/6357e0b2-0e6a-4b86-a0b4-70df934c2e31-5`.<br>- Amazon ElastiCache replication group - The resource type is `replication-group` and the unique identifier is the replication group name. Example: `replication-group/mycluster`.<br>- Amazon ElastiCache cache cluster - The resource type is `cache-cluster` and the unique identifier is the cache cluster name. Example: `cache-cluster/mycluster`.<br>- Neptune cluster - The resource type is `cluster` and the unique identifier is the cluster name. Example: `cluster:mycluster`.<br>- SageMaker serverless endpoint - The resource type is `variant` and the unique identifier is the resource ID. Example: `endpoint/my-end-point/variant/KMeansClustering`.<br>- SageMaker inference component - The resource type is `inference-component` and the unique identifier is the resource ID. Example: `inference-component/my-inference-component`.<br>- Pool of WorkSpaces - The resource type is `workspacespool` and the unique identifier is the pool ID. Example: `workspacespool/wspool-123456`. |
| `ScalableDimension` | [ScalableDimension](shapes-1.md#scalabledimension) | no |  | The scalable dimension. This string consists of the service namespace, resource type, and scaling property. If you specify a scalable dimension, you must also specify a resource ID.<br>- `ecs:service:DesiredCount` - The task count of an ECS service.<br>- `elasticmapreduce:instancegroup:InstanceCount` - The instance count of an EMR Instance Group.<br>- `ec2:spot-fleet-request:TargetCapacity` - The target capacity of a Spot Fleet.<br>- `appstream:fleet:DesiredCapacity` - The capacity of an AppStream 2.0 fleet.<br>- `dynamodb:table:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB table.<br>- `dynamodb:table:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB table.<br>- `dynamodb:index:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB global secondary index.<br>- `dynamodb:index:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB global secondary index.<br>- `rds:cluster:ReadReplicaCount` - The count of Aurora Replicas in an Aurora DB cluster. Available for Aurora MySQL-compatible edition and Aurora PostgreSQL-compatible edition.<br>- `sagemaker:variant:DesiredInstanceCount` - The number of EC2 instances for a SageMaker model endpoint variant.<br>- `custom-resource:ResourceType:Property` - The scalable dimension for a custom resource provided by your own application or service.<br>- `comprehend:document-classifier-endpoint:DesiredInferenceUnits` - The number of inference units for an Amazon Comprehend document classification endpoint.<br>- `comprehend:entity-recognizer-endpoint:DesiredInferenceUnits` - The number of inference units for an Amazon Comprehend entity recognizer endpoint.<br>- `lambda:function:ProvisionedConcurrency` - The provisioned concurrency for a Lambda function.<br>- `cassandra:table:ReadCapacityUnits` - The provisioned read capacity for an Amazon Keyspaces table.<br>- `cassandra:table:WriteCapacityUnits` - The provisioned write capacity for an Amazon Keyspaces table.<br>- `kafka:broker-storage:VolumeSize` - The provisioned volume size (in GiB) for brokers in an Amazon MSK cluster.<br>- `elasticache:cache-cluster:Nodes` - The number of nodes for an Amazon ElastiCache cache cluster.<br>- `elasticache:replication-group:NodeGroups` - The number of node groups for an Amazon ElastiCache replication group.<br>- `elasticache:replication-group:Replicas` - The number of replicas per node group for an Amazon ElastiCache replication group.<br>- `neptune:cluster:ReadReplicaCount` - The count of read replicas in an Amazon Neptune DB cluster.<br>- `sagemaker:variant:DesiredProvisionedConcurrency` - The provisioned concurrency for a SageMaker serverless endpoint.<br>- `sagemaker:inference-component:DesiredCopyCount` - The number of copies across an endpoint for a SageMaker inference component.<br>- `workspaces:workspacespool:DesiredUserSessions` - The number of user sessions for the WorkSpaces in the pool. |
| `MaxResults` | integer | no |  | The maximum number of scalable targets. This value can be between 1 and 50. The default value is 50.<br>If this parameter is used, the operation returns up to `MaxResults` results at a time, along with a `NextToken` value. To get the next set of results, include the `NextToken` value in a subsequent call. If this parameter is not used, the operation returns up to 50 results and a `NextToken` value, if applicable. |
| `NextToken` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The token for the next set of results. |
| `IncludeNotScaledActivities` | boolean | no |  | Specifies whether to include activities that aren't scaled (not scaled activities) in the response. Not scaled activities are activities that aren't completed or started for various reasons, such as preventing infinite scaling loops. For help interpreting the not scaled reason details in the response, see [Scaling activities for Application Auto Scaling](https://docs.aws.amazon.com/autoscaling/application/userguide/application-auto-scaling-scaling-activities.html). |

Response (`DescribeScalingActivitiesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ScalingActivities` | list<[ScalingActivity](shapes-1.md#scalingactivity)> |  | A list of scaling activity objects. |
| `NextToken` | string | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The token required to get the next set of results. This value is `null` if there are no more results to return. |

Errors: [`ConcurrentUpdateException`](shapes-1.md#concurrentupdateexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DescribeScalingActivities`, lines 1785-1809 of the model file, verbatim): To describe scaling activities for a scalable target

```json
          {
            "title": "To describe scaling activities for a scalable target",
            "documentation": "This example describes the scaling activities for an Amazon ECS service called web-app that is running in the default cluster.",
            "input": {
              "ServiceNamespace": "ecs",
              "ResourceId": "service/default/web-app",
              "ScalableDimension": "ecs:service:DesiredCount"
            },
            "output": {
              "ScalingActivities": [
                {
                  "ScalableDimension": "ecs:service:DesiredCount",
                  "Description": "Setting desired count to 1.",
                  "ResourceId": "service/default/web-app",
                  "ActivityId": "e6c5f7d1-dbbb-4a3f-89b2-51f33e766399",
                  "StartTime": "2019-05-06T16:03:58.171Z",
                  "ServiceNamespace": "ecs",
                  "EndTime": "2019-05-06T16:04:32.111Z",
                  "Cause": "monitor alarm web-app-cpu-lt-25 in state ALARM triggered policy web-app-cpu-lt-25",
                  "StatusMessage": "Successfully set desired count to 1. Change successfully fulfilled by ecs.",
                  "StatusCode": "Successful"
                }
              ]
            }
          }
```

### `DescribeScalingPolicies`

- Describes the Application Auto Scaling scaling policies for the specified service namespace.<br>You can filter the results using `ResourceId`, `ScalableDimension`, and `PolicyNames`.<br>For more information, see [Target tracking scaling policies](https://docs.aws.amazon.com/autoscaling/application/userguide/application-auto-scaling-target-tracking.html) and [Step scaling policies](https://docs.aws.amazon.com/autoscaling/application/userguide/application-auto-scaling-step-scaling-policies.html) in the Application Auto Scaling User Guide.
- HTTP: `POST /` with `X-Amz-Target: AnyScaleFrontendService.DescribeScalingPolicies`
- CLI: `aws application-autoscaling describe-scaling-policies`
- boto3: `describe_scaling_policies` (client `application-autoscaling`)
- IAM actions: `application-autoscaling:DescribeScalingPolicies`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ScalingPolicies`, pageSize `MaxResults`

Request (`DescribeScalingPoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyNames` | list<string> | no | length 0..50 | The names of the scaling policies to describe. |
| `ServiceNamespace` | [ServiceNamespace](shapes-1.md#servicenamespace) | yes |  | The namespace of the Amazon Web Services service that provides the resource. For a resource provided by your own application or service, use `custom-resource` instead. |
| `ResourceId` | string | no | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The identifier of the resource associated with the scaling policy. This string consists of the resource type and unique identifier.<br>- ECS service - The resource type is `service` and the unique identifier is the cluster name and service name. Example: `service/my-cluster/my-service`.<br>- Spot Fleet - The resource type is `spot-fleet-request` and the unique identifier is the Spot Fleet request ID. Example: `spot-fleet-request/sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE`.<br>- EMR cluster - The resource type is `instancegroup` and the unique identifier is the cluster ID and instance group ID. Example: `instancegroup/j-2EEZNYKUA1NTV/ig-1791Y4E1L8YI0`.<br>- AppStream 2.0 fleet - The resource type is `fleet` and the unique identifier is the fleet name. Example: `fleet/sample-fleet`.<br>- DynamoDB table - The resource type is `table` and the unique identifier is the table name. Example: `table/my-table`.<br>- DynamoDB global secondary index - The resource type is `index` and the unique identifier is the index name. Example: `table/my-table/index/my-table-index`.<br>- Aurora DB cluster - The resource type is `cluster` and the unique identifier is the cluster name. Example: `cluster:my-db-cluster`.<br>- SageMaker endpoint variant - The resource type is `variant` and the unique identifier is the resource ID. Example: `endpoint/my-end-point/variant/KMeansClustering`.<br>- Custom resources are not supported with a resource type. This parameter must specify the `OutputValue` from the CloudFormation template stack used to access the resources. The unique identifier is defined by the service provider. More information is available in our [GitHub repository](https://github.com/aws/aws-auto-scaling-custom-resource).<br>- Amazon Comprehend document classification endpoint - The resource type and unique identifier are specified using the endpoint ARN. Example: `arn:aws:comprehend:us-west-2:123456789012:document-classifier-endpoint/EXAMPLE`.<br>- Amazon Comprehend entity recognizer endpoint - The resource type and unique identifier are specified using the endpoint ARN. Example: `arn:aws:comprehend:us-west-2:123456789012:entity-recognizer-endpoint/EXAMPLE`.<br>- Lambda provisioned concurrency - The resource type is `function` and the unique identifier is the function name with a function version or alias name suffix that is not `$LATEST`. Example: `function:my-function:prod` or `function:my-function:1`.<br>- Amazon Keyspaces table - The resource type is `table` and the unique identifier is the table name. Example: `keyspace/mykeyspace/table/mytable`.<br>- Amazon MSK cluster - The resource type and unique identifier are specified using the cluster ARN. Example: `arn:aws:kafka:us-east-1:123456789012:cluster/demo-cluster-1/6357e0b2-0e6a-4b86-a0b4-70df934c2e31-5`.<br>- Amazon ElastiCache replication group - The resource type is `replication-group` and the unique identifier is the replication group name. Example: `replication-group/mycluster`.<br>- Amazon ElastiCache cache cluster - The resource type is `cache-cluster` and the unique identifier is the cache cluster name. Example: `cache-cluster/mycluster`.<br>- Neptune cluster - The resource type is `cluster` and the unique identifier is the cluster name. Example: `cluster:mycluster`.<br>- SageMaker serverless endpoint - The resource type is `variant` and the unique identifier is the resource ID. Example: `endpoint/my-end-point/variant/KMeansClustering`.<br>- SageMaker inference component - The resource type is `inference-component` and the unique identifier is the resource ID. Example: `inference-component/my-inference-component`.<br>- Pool of WorkSpaces - The resource type is `workspacespool` and the unique identifier is the pool ID. Example: `workspacespool/wspool-123456`. |
| `ScalableDimension` | [ScalableDimension](shapes-1.md#scalabledimension) | no |  | The scalable dimension. This string consists of the service namespace, resource type, and scaling property. If you specify a scalable dimension, you must also specify a resource ID.<br>- `ecs:service:DesiredCount` - The task count of an ECS service.<br>- `elasticmapreduce:instancegroup:InstanceCount` - The instance count of an EMR Instance Group.<br>- `ec2:spot-fleet-request:TargetCapacity` - The target capacity of a Spot Fleet.<br>- `appstream:fleet:DesiredCapacity` - The capacity of an AppStream 2.0 fleet.<br>- `dynamodb:table:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB table.<br>- `dynamodb:table:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB table.<br>- `dynamodb:index:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB global secondary index.<br>- `dynamodb:index:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB global secondary index.<br>- `rds:cluster:ReadReplicaCount` - The count of Aurora Replicas in an Aurora DB cluster. Available for Aurora MySQL-compatible edition and Aurora PostgreSQL-compatible edition.<br>- `sagemaker:variant:DesiredInstanceCount` - The number of EC2 instances for a SageMaker model endpoint variant.<br>- `custom-resource:ResourceType:Property` - The scalable dimension for a custom resource provided by your own application or service.<br>- `comprehend:document-classifier-endpoint:DesiredInferenceUnits` - The number of inference units for an Amazon Comprehend document classification endpoint.<br>- `comprehend:entity-recognizer-endpoint:DesiredInferenceUnits` - The number of inference units for an Amazon Comprehend entity recognizer endpoint.<br>- `lambda:function:ProvisionedConcurrency` - The provisioned concurrency for a Lambda function.<br>- `cassandra:table:ReadCapacityUnits` - The provisioned read capacity for an Amazon Keyspaces table.<br>- `cassandra:table:WriteCapacityUnits` - The provisioned write capacity for an Amazon Keyspaces table.<br>- `kafka:broker-storage:VolumeSize` - The provisioned volume size (in GiB) for brokers in an Amazon MSK cluster.<br>- `elasticache:cache-cluster:Nodes` - The number of nodes for an Amazon ElastiCache cache cluster.<br>- `elasticache:replication-group:NodeGroups` - The number of node groups for an Amazon ElastiCache replication group.<br>- `elasticache:replication-group:Replicas` - The number of replicas per node group for an Amazon ElastiCache replication group.<br>- `neptune:cluster:ReadReplicaCount` - The count of read replicas in an Amazon Neptune DB cluster.<br>- `sagemaker:variant:DesiredProvisionedConcurrency` - The provisioned concurrency for a SageMaker serverless endpoint.<br>- `sagemaker:inference-component:DesiredCopyCount` - The number of copies across an endpoint for a SageMaker inference component.<br>- `workspaces:workspacespool:DesiredUserSessions` - The number of user sessions for the WorkSpaces in the pool. |
| `MaxResults` | integer | no |  | The maximum number of scalable targets. This value can be between 1 and 10. The default value is 10.<br>If this parameter is used, the operation returns up to `MaxResults` results at a time, along with a `NextToken` value. To get the next set of results, include the `NextToken` value in a subsequent call. If this parameter is not used, the operation returns up to 10 results and a `NextToken` value, if applicable. |
| `NextToken` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The token for the next set of results. |

Response (`DescribeScalingPoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ScalingPolicies` | list<[ScalingPolicy](shapes-1.md#scalingpolicy)> |  | Information about the scaling policies. |
| `NextToken` | string | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The token required to get the next set of results. This value is `null` if there are no more results to return. |

Errors: [`ConcurrentUpdateException`](shapes-1.md#concurrentupdateexception), [`FailedResourceAccessException`](shapes-1.md#failedresourceaccessexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DescribeScalingPolicies`, lines 1912-1948 of the model file, verbatim): To describe scaling policies

```json
          {
            "title": "To describe scaling policies",
            "documentation": "This example describes the scaling policies for the ECS service namespace.",
            "input": {
              "ServiceNamespace": "ecs"
            },
            "output": {
              "ScalingPolicies": [
                {
                  "PolicyName": "web-app-cpu-gt-75",
                  "ScalableDimension": "ecs:service:DesiredCount",
                  "ResourceId": "service/default/web-app",
                  "CreationTime": "2019-05-06T12:11:39.230Z",
                  "StepScalingPolicyConfiguration": {
                    "Cooldown": 60,
                    "StepAdjustments": [
                      {
                        "ScalingAdjustment": 200,
                        "MetricIntervalLowerBound": 0
                      }
                    ],
                    "AdjustmentType": "PercentChangeInCapacity"
                  },
                  "PolicyARN": "arn:aws:autoscaling:us-west-2:012345678910:scalingPolicy:6d8972f3-efc8-437c-92d1-6270f29a66e7:resource/ecs/service/default/web-app:policyName/web-app-cpu-gt-75",
                  "PolicyType": "StepScaling",
                  "Alarms": [
                    {
                      "AlarmName": "web-app-cpu-gt-75",
                      "AlarmARN": "arn:aws:cloudwatch:us-west-2:012345678910:alarm:web-app-cpu-gt-75"
                    }
                  ],
                  "ServiceNamespace": "ecs"
                }
              ],
              "NextToken": ""
            }
          }
```

### `DescribeScheduledActions`

- Describes the Application Auto Scaling scheduled actions for the specified service namespace.<br>You can filter the results using the `ResourceId`, `ScalableDimension`, and `ScheduledActionNames` parameters.<br>For more information, see [Scheduled scaling](https://docs.aws.amazon.com/autoscaling/application/userguide/application-auto-scaling-scheduled-scaling.html) in the Application Auto Scaling User Guide.
- HTTP: `POST /` with `X-Amz-Target: AnyScaleFrontendService.DescribeScheduledActions`
- CLI: `aws application-autoscaling describe-scheduled-actions`
- boto3: `describe_scheduled_actions` (client `application-autoscaling`)
- IAM actions: `application-autoscaling:DescribeScheduledActions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ScheduledActions`, pageSize `MaxResults`

Request (`DescribeScheduledActionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScheduledActionNames` | list<string> | no | length 0..50 | The names of the scheduled actions to describe. |
| `ServiceNamespace` | [ServiceNamespace](shapes-1.md#servicenamespace) | yes |  | The namespace of the Amazon Web Services service that provides the resource. For a resource provided by your own application or service, use `custom-resource` instead. |
| `ResourceId` | string | no | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The identifier of the resource associated with the scheduled action. This string consists of the resource type and unique identifier.<br>- ECS service - The resource type is `service` and the unique identifier is the cluster name and service name. Example: `service/my-cluster/my-service`.<br>- Spot Fleet - The resource type is `spot-fleet-request` and the unique identifier is the Spot Fleet request ID. Example: `spot-fleet-request/sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE`.<br>- EMR cluster - The resource type is `instancegroup` and the unique identifier is the cluster ID and instance group ID. Example: `instancegroup/j-2EEZNYKUA1NTV/ig-1791Y4E1L8YI0`.<br>- AppStream 2.0 fleet - The resource type is `fleet` and the unique identifier is the fleet name. Example: `fleet/sample-fleet`.<br>- DynamoDB table - The resource type is `table` and the unique identifier is the table name. Example: `table/my-table`.<br>- DynamoDB global secondary index - The resource type is `index` and the unique identifier is the index name. Example: `table/my-table/index/my-table-index`.<br>- Aurora DB cluster - The resource type is `cluster` and the unique identifier is the cluster name. Example: `cluster:my-db-cluster`.<br>- SageMaker endpoint variant - The resource type is `variant` and the unique identifier is the resource ID. Example: `endpoint/my-end-point/variant/KMeansClustering`.<br>- Custom resources are not supported with a resource type. This parameter must specify the `OutputValue` from the CloudFormation template stack used to access the resources. The unique identifier is defined by the service provider. More information is available in our [GitHub repository](https://github.com/aws/aws-auto-scaling-custom-resource).<br>- Amazon Comprehend document classification endpoint - The resource type and unique identifier are specified using the endpoint ARN. Example: `arn:aws:comprehend:us-west-2:123456789012:document-classifier-endpoint/EXAMPLE`.<br>- Amazon Comprehend entity recognizer endpoint - The resource type and unique identifier are specified using the endpoint ARN. Example: `arn:aws:comprehend:us-west-2:123456789012:entity-recognizer-endpoint/EXAMPLE`.<br>- Lambda provisioned concurrency - The resource type is `function` and the unique identifier is the function name with a function version or alias name suffix that is not `$LATEST`. Example: `function:my-function:prod` or `function:my-function:1`.<br>- Amazon Keyspaces table - The resource type is `table` and the unique identifier is the table name. Example: `keyspace/mykeyspace/table/mytable`.<br>- Amazon MSK cluster - The resource type and unique identifier are specified using the cluster ARN. Example: `arn:aws:kafka:us-east-1:123456789012:cluster/demo-cluster-1/6357e0b2-0e6a-4b86-a0b4-70df934c2e31-5`.<br>- Amazon ElastiCache replication group - The resource type is `replication-group` and the unique identifier is the replication group name. Example: `replication-group/mycluster`.<br>- Amazon ElastiCache cache cluster - The resource type is `cache-cluster` and the unique identifier is the cache cluster name. Example: `cache-cluster/mycluster`.<br>- Neptune cluster - The resource type is `cluster` and the unique identifier is the cluster name. Example: `cluster:mycluster`.<br>- SageMaker serverless endpoint - The resource type is `variant` and the unique identifier is the resource ID. Example: `endpoint/my-end-point/variant/KMeansClustering`.<br>- SageMaker inference component - The resource type is `inference-component` and the unique identifier is the resource ID. Example: `inference-component/my-inference-component`.<br>- Pool of WorkSpaces - The resource type is `workspacespool` and the unique identifier is the pool ID. Example: `workspacespool/wspool-123456`. |
| `ScalableDimension` | [ScalableDimension](shapes-1.md#scalabledimension) | no |  | The scalable dimension. This string consists of the service namespace, resource type, and scaling property. If you specify a scalable dimension, you must also specify a resource ID.<br>- `ecs:service:DesiredCount` - The task count of an ECS service.<br>- `elasticmapreduce:instancegroup:InstanceCount` - The instance count of an EMR Instance Group.<br>- `ec2:spot-fleet-request:TargetCapacity` - The target capacity of a Spot Fleet.<br>- `appstream:fleet:DesiredCapacity` - The capacity of an AppStream 2.0 fleet.<br>- `dynamodb:table:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB table.<br>- `dynamodb:table:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB table.<br>- `dynamodb:index:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB global secondary index.<br>- `dynamodb:index:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB global secondary index.<br>- `rds:cluster:ReadReplicaCount` - The count of Aurora Replicas in an Aurora DB cluster. Available for Aurora MySQL-compatible edition and Aurora PostgreSQL-compatible edition.<br>- `sagemaker:variant:DesiredInstanceCount` - The number of EC2 instances for a SageMaker model endpoint variant.<br>- `custom-resource:ResourceType:Property` - The scalable dimension for a custom resource provided by your own application or service.<br>- `comprehend:document-classifier-endpoint:DesiredInferenceUnits` - The number of inference units for an Amazon Comprehend document classification endpoint.<br>- `comprehend:entity-recognizer-endpoint:DesiredInferenceUnits` - The number of inference units for an Amazon Comprehend entity recognizer endpoint.<br>- `lambda:function:ProvisionedConcurrency` - The provisioned concurrency for a Lambda function.<br>- `cassandra:table:ReadCapacityUnits` - The provisioned read capacity for an Amazon Keyspaces table.<br>- `cassandra:table:WriteCapacityUnits` - The provisioned write capacity for an Amazon Keyspaces table.<br>- `kafka:broker-storage:VolumeSize` - The provisioned volume size (in GiB) for brokers in an Amazon MSK cluster.<br>- `elasticache:cache-cluster:Nodes` - The number of nodes for an Amazon ElastiCache cache cluster.<br>- `elasticache:replication-group:NodeGroups` - The number of node groups for an Amazon ElastiCache replication group.<br>- `elasticache:replication-group:Replicas` - The number of replicas per node group for an Amazon ElastiCache replication group.<br>- `neptune:cluster:ReadReplicaCount` - The count of read replicas in an Amazon Neptune DB cluster.<br>- `sagemaker:variant:DesiredProvisionedConcurrency` - The provisioned concurrency for a SageMaker serverless endpoint.<br>- `sagemaker:inference-component:DesiredCopyCount` - The number of copies across an endpoint for a SageMaker inference component.<br>- `workspaces:workspacespool:DesiredUserSessions` - The number of user sessions for the WorkSpaces in the pool. |
| `MaxResults` | integer | no |  | The maximum number of scheduled action results. This value can be between 1 and 50. The default value is 50.<br>If this parameter is used, the operation returns up to `MaxResults` results at a time, along with a `NextToken` value. To get the next set of results, include the `NextToken` value in a subsequent call. If this parameter is not used, the operation returns up to 50 results and a `NextToken` value, if applicable. |
| `NextToken` | string | no | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The token for the next set of results. |

Response (`DescribeScheduledActionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ScheduledActions` | list<[ScheduledAction](shapes-1.md#scheduledaction)> |  | Information about the scheduled actions. |
| `NextToken` | string | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The token required to get the next set of results. This value is `null` if there are no more results to return. |

Errors: [`ConcurrentUpdateException`](shapes-1.md#concurrentupdateexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DescribeScheduledActions`, lines 2048-2084 of the model file, verbatim): To describe scheduled actions

```json
          {
            "title": "To describe scheduled actions",
            "documentation": "This example describes the scheduled actions for the dynamodb service namespace.",
            "input": {
              "ServiceNamespace": "dynamodb"
            },
            "output": {
              "ScheduledActions": [
                {
                  "ScalableDimension": "dynamodb:table:WriteCapacityUnits",
                  "Schedule": "at(2019-05-20T18:35:00)",
                  "ResourceId": "table/my-table",
                  "CreationTime": 1561571888.361,
                  "ScheduledActionARN": "arn:aws:autoscaling:us-west-2:123456789012:scheduledAction:2d36aa3b-cdf9-4565-b290-81db519b227d:resource/dynamodb/table/my-table:scheduledActionName/my-first-scheduled-action",
                  "ScalableTargetAction": {
                    "MinCapacity": 15,
                    "MaxCapacity": 20
                  },
                  "ScheduledActionName": "my-first-scheduled-action",
                  "ServiceNamespace": "dynamodb"
                },
                {
                  "ScalableDimension": "dynamodb:table:WriteCapacityUnits",
                  "Schedule": "at(2019-05-20T18:40:00)",
                  "ResourceId": "table/my-table",
                  "CreationTime": 1561571946.021,
                  "ScheduledActionARN": "arn:aws:autoscaling:us-west-2:123456789012:scheduledAction:2d36aa3b-cdf9-4565-b290-81db519b227d:resource/dynamodb/table/my-table:scheduledActionName/my-second-scheduled-action",
                  "ScalableTargetAction": {
                    "MinCapacity": 5,
                    "MaxCapacity": 10
                  },
                  "ScheduledActionName": "my-second-scheduled-action",
                  "ServiceNamespace": "dynamodb"
                }
              ]
            }
          }
```

### `GetPredictiveScalingForecast`

- Retrieves the forecast data for a predictive scaling policy.<br>Load forecasts are predictions of the hourly load values using historical load data from CloudWatch and an analysis of historical trends. Capacity forecasts are represented as predicted values for the minimum capacity that is needed on an hourly basis, based on the hourly load forecast.<br>A minimum of 24 hours of data is required to create the initial forecasts. However, having a full 14 days of historical data results in more accurate forecasts.
- HTTP: `POST /` with `X-Amz-Target: AnyScaleFrontendService.GetPredictiveScalingForecast`
- CLI: `aws application-autoscaling get-predictive-scaling-forecast`
- boto3: `get_predictive_scaling_forecast` (client `application-autoscaling`)
- IAM actions: `application-autoscaling:GetPredictiveScalingForecast`

Request (`GetPredictiveScalingForecastRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceNamespace` | [ServiceNamespace](shapes-1.md#servicenamespace) | yes |  | The namespace of the Amazon Web Services service that provides the resource. For a resource provided by your own application or service, use `custom-resource` instead. |
| `ResourceId` | string | yes | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The identifier of the resource. |
| `ScalableDimension` | [ScalableDimension](shapes-1.md#scalabledimension) | yes |  | The scalable dimension. |
| `PolicyName` | string | yes | length 1..256; pattern `^\p{Print}+$` | The name of the policy. |
| `StartTime` | timestamp | yes |  | The inclusive start time of the time range for the forecast data to get. At most, the date and time can be one year before the current date and time |
| `EndTime` | timestamp | yes |  | The exclusive end time of the time range for the forecast data to get. The maximum time duration between the start and end time is 30 days. |

Response (`GetPredictiveScalingForecastResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LoadForecast` | list<[LoadForecast](shapes-1.md#loadforecast)> |  | The load forecast. |
| `CapacityForecast` | [CapacityForecast](shapes-1.md#capacityforecast) |  | The capacity forecast. |
| `UpdateTime` | timestamp |  | The time the forecast was made. |

Errors: [`InternalServiceException`](shapes-1.md#internalserviceexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Returns all the tags on the specified Application Auto Scaling scalable target.<br>For general information about tags, including the format and syntax, see [Tagging your Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in the Amazon Web Services General Reference.
- HTTP: `POST /` with `X-Amz-Target: AnyScaleFrontendService.ListTagsForResource`
- CLI: `aws application-autoscaling list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `application-autoscaling`)
- IAM actions: `application-autoscaling:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011; pattern `^arn:.+:application-autoscaling:.+:[0-9]+:scalable-target\/[a-zA-Z0-9-]+$` | Specify the ARN of the scalable target.<br>For example: `arn:aws:application-autoscaling:us-east-1:123456789012:scalable-target/1234abcd56ab78cd901ef1234567890ab123`<br>To get the ARN for a scalable target, use DescribeScalableTargets. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | map<string, string> |  | A list of tags. Each tag consists of a tag key and a tag value. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `ListTagsForResource`, lines 2371-2382 of the model file, verbatim): To list tags for a scalable target

```json
          {
            "title": "To list tags for a scalable target",
            "documentation": "This example lists the tag key names and values that are attached to the scalable target specified by its ARN.",
            "input": {
              "ResourceARN": "arn:aws:application-autoscaling:us-west-2:123456789012:scalable-target/1234abcd56ab78cd901ef1234567890ab123"
            },
            "output": {
              "Tags": {
                "environment": "production"
              }
            }
          }
```

### `PutScalingPolicy`

- Creates or updates a scaling policy for an Application Auto Scaling scalable target.<br>Each scalable target is identified by a service namespace, resource ID, and scalable dimension. A scaling policy applies to the scalable target identified by those three attributes. You cannot create a scaling policy until you have registered the resource as a scalable target.<br>Multiple scaling policies can be in force at the same time for the same scalable target. You can have one or more target tracking scaling policies, one or more step scaling policies, or both. However, there is a chance that multiple policies could conflict, instructing the scalable target to scale out or in at the same time. Application Auto Scaling gives precedence to the policy that provides the largest capacity for both scale out and scale in. For example, if one policy increases capacity by 3, another policy increases capacity by 200 percent, and the current capacity is 10, Application Auto Scaling uses the policy with the highest calculated capacity (200% of 10 = 20) and scales out to 30.<br>We recommend caution, however, when using target tracking scaling policies with step scaling policies because conflicts between these policies can cause undesirable behavior. For example, if the step scaling policy initiates a scale-in activity before the target tracking policy is ready to scale in, the scale-in activity will not be blocked. After the scale-in activity completes, the target tracking policy could instruct the scalable target to scale out again.<br>For more information, see [Target tracking scaling policies](https://docs.aws.amazon.com/autoscaling/application/userguide/application-auto-scaling-target-tracking.html), [Step scaling policies](https://docs.aws.amazon.com/autoscaling/application/userguide/application-auto-scaling-step-scaling-policies.html), and [Predictive scaling policies](https://docs.aws.amazon.com/autoscaling/application/userguide/aas-create-predictive-scaling-policy.html) in the Application Auto Scaling User Guide.<br>Note:<br>If a scalable target is deregistered, the scalable target is no longer available to use scaling policies. Any scaling policies that were specified for the scalable target are deleted.
- HTTP: `POST /` with `X-Amz-Target: AnyScaleFrontendService.PutScalingPolicy`
- CLI: `aws application-autoscaling put-scaling-policy`
- boto3: `put_scaling_policy` (client `application-autoscaling`)
- IAM actions: `application-autoscaling:PutScalingPolicy`

Request (`PutScalingPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyName` | string | yes | length 1..256; pattern `^\p{Print}+$` | The name of the scaling policy.<br>You cannot change the name of a scaling policy, but you can delete the original scaling policy and create a new scaling policy with the same settings and a different name. |
| `ServiceNamespace` | [ServiceNamespace](shapes-1.md#servicenamespace) | yes |  | The namespace of the Amazon Web Services service that provides the resource. For a resource provided by your own application or service, use `custom-resource` instead. |
| `ResourceId` | string | yes | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The identifier of the resource associated with the scaling policy. This string consists of the resource type and unique identifier.<br>- ECS service - The resource type is `service` and the unique identifier is the cluster name and service name. Example: `service/my-cluster/my-service`.<br>- Spot Fleet - The resource type is `spot-fleet-request` and the unique identifier is the Spot Fleet request ID. Example: `spot-fleet-request/sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE`.<br>- EMR cluster - The resource type is `instancegroup` and the unique identifier is the cluster ID and instance group ID. Example: `instancegroup/j-2EEZNYKUA1NTV/ig-1791Y4E1L8YI0`.<br>- AppStream 2.0 fleet - The resource type is `fleet` and the unique identifier is the fleet name. Example: `fleet/sample-fleet`.<br>- DynamoDB table - The resource type is `table` and the unique identifier is the table name. Example: `table/my-table`.<br>- DynamoDB global secondary index - The resource type is `index` and the unique identifier is the index name. Example: `table/my-table/index/my-table-index`.<br>- Aurora DB cluster - The resource type is `cluster` and the unique identifier is the cluster name. Example: `cluster:my-db-cluster`.<br>- SageMaker endpoint variant - The resource type is `variant` and the unique identifier is the resource ID. Example: `endpoint/my-end-point/variant/KMeansClustering`.<br>- Custom resources are not supported with a resource type. This parameter must specify the `OutputValue` from the CloudFormation template stack used to access the resources. The unique identifier is defined by the service provider. More information is available in our [GitHub repository](https://github.com/aws/aws-auto-scaling-custom-resource).<br>- Amazon Comprehend document classification endpoint - The resource type and unique identifier are specified using the endpoint ARN. Example: `arn:aws:comprehend:us-west-2:123456789012:document-classifier-endpoint/EXAMPLE`.<br>- Amazon Comprehend entity recognizer endpoint - The resource type and unique identifier are specified using the endpoint ARN. Example: `arn:aws:comprehend:us-west-2:123456789012:entity-recognizer-endpoint/EXAMPLE`.<br>- Lambda provisioned concurrency - The resource type is `function` and the unique identifier is the function name with a function version or alias name suffix that is not `$LATEST`. Example: `function:my-function:prod` or `function:my-function:1`.<br>- Amazon Keyspaces table - The resource type is `table` and the unique identifier is the table name. Example: `keyspace/mykeyspace/table/mytable`.<br>- Amazon MSK cluster - The resource type and unique identifier are specified using the cluster ARN. Example: `arn:aws:kafka:us-east-1:123456789012:cluster/demo-cluster-1/6357e0b2-0e6a-4b86-a0b4-70df934c2e31-5`.<br>- Amazon ElastiCache replication group - The resource type is `replication-group` and the unique identifier is the replication group name. Example: `replication-group/mycluster`.<br>- Amazon ElastiCache cache cluster - The resource type is `cache-cluster` and the unique identifier is the cache cluster name. Example: `cache-cluster/mycluster`.<br>- Neptune cluster - The resource type is `cluster` and the unique identifier is the cluster name. Example: `cluster:mycluster`.<br>- SageMaker serverless endpoint - The resource type is `variant` and the unique identifier is the resource ID. Example: `endpoint/my-end-point/variant/KMeansClustering`.<br>- SageMaker inference component - The resource type is `inference-component` and the unique identifier is the resource ID. Example: `inference-component/my-inference-component`.<br>- Pool of WorkSpaces - The resource type is `workspacespool` and the unique identifier is the pool ID. Example: `workspacespool/wspool-123456`. |
| `ScalableDimension` | [ScalableDimension](shapes-1.md#scalabledimension) | yes |  | The scalable dimension. This string consists of the service namespace, resource type, and scaling property.<br>- `ecs:service:DesiredCount` - The task count of an ECS service.<br>- `elasticmapreduce:instancegroup:InstanceCount` - The instance count of an EMR Instance Group.<br>- `ec2:spot-fleet-request:TargetCapacity` - The target capacity of a Spot Fleet.<br>- `appstream:fleet:DesiredCapacity` - The capacity of an AppStream 2.0 fleet.<br>- `dynamodb:table:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB table.<br>- `dynamodb:table:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB table.<br>- `dynamodb:index:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB global secondary index.<br>- `dynamodb:index:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB global secondary index.<br>- `rds:cluster:ReadReplicaCount` - The count of Aurora Replicas in an Aurora DB cluster. Available for Aurora MySQL-compatible edition and Aurora PostgreSQL-compatible edition.<br>- `sagemaker:variant:DesiredInstanceCount` - The number of EC2 instances for a SageMaker model endpoint variant.<br>- `custom-resource:ResourceType:Property` - The scalable dimension for a custom resource provided by your own application or service.<br>- `comprehend:document-classifier-endpoint:DesiredInferenceUnits` - The number of inference units for an Amazon Comprehend document classification endpoint.<br>- `comprehend:entity-recognizer-endpoint:DesiredInferenceUnits` - The number of inference units for an Amazon Comprehend entity recognizer endpoint.<br>- `lambda:function:ProvisionedConcurrency` - The provisioned concurrency for a Lambda function.<br>- `cassandra:table:ReadCapacityUnits` - The provisioned read capacity for an Amazon Keyspaces table.<br>- `cassandra:table:WriteCapacityUnits` - The provisioned write capacity for an Amazon Keyspaces table.<br>- `kafka:broker-storage:VolumeSize` - The provisioned volume size (in GiB) for brokers in an Amazon MSK cluster.<br>- `elasticache:cache-cluster:Nodes` - The number of nodes for an Amazon ElastiCache cache cluster.<br>- `elasticache:replication-group:NodeGroups` - The number of node groups for an Amazon ElastiCache replication group.<br>- `elasticache:replication-group:Replicas` - The number of replicas per node group for an Amazon ElastiCache replication group.<br>- `neptune:cluster:ReadReplicaCount` - The count of read replicas in an Amazon Neptune DB cluster.<br>- `sagemaker:variant:DesiredProvisionedConcurrency` - The provisioned concurrency for a SageMaker serverless endpoint.<br>- `sagemaker:inference-component:DesiredCopyCount` - The number of copies across an endpoint for a SageMaker inference component.<br>- `workspaces:workspacespool:DesiredUserSessions` - The number of user sessions for the WorkSpaces in the pool. |
| `PolicyType` | [PolicyType](shapes-1.md#policytype) | no |  | The scaling policy type. This parameter is required if you are creating a scaling policy.<br>The following policy types are supported:<br>`TargetTrackingScaling`—Not supported for Amazon EMR.<br>`StepScaling`—Not supported for DynamoDB, Amazon Comprehend, Lambda, Amazon Keyspaces, Amazon MSK, Amazon ElastiCache, or Neptune.<br>`PredictiveScaling`—Only supported for Amazon ECS.<br>For more information, see [Target tracking scaling policies](https://docs.aws.amazon.com/autoscaling/application/userguide/application-auto-scaling-target-tracking.html), [Step scaling policies](https://docs.aws.amazon.com/autoscaling/application/userguide/application-auto-scaling-step-scaling-policies.html), and [Predictive scaling policies](https://docs.aws.amazon.com/autoscaling/application/userguide/aas-create-predictive-scaling-policy.html) in the Application Auto Scaling User Guide. |
| `StepScalingPolicyConfiguration` | [StepScalingPolicyConfiguration](shapes-1.md#stepscalingpolicyconfiguration) | no |  | A step scaling policy.<br>This parameter is required if you are creating a policy and the policy type is `StepScaling`. |
| `TargetTrackingScalingPolicyConfiguration` | [TargetTrackingScalingPolicyConfiguration](shapes-1.md#targettrackingscalingpolicyconfiguration) | no |  | A target tracking scaling policy. Includes support for predefined or customized metrics.<br>This parameter is required if you are creating a policy and the policy type is `TargetTrackingScaling`. |
| `PredictiveScalingPolicyConfiguration` | [PredictiveScalingPolicyConfiguration](shapes-1.md#predictivescalingpolicyconfiguration) | no |  | The configuration of the predictive scaling policy. |

Response (`PutScalingPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PolicyARN` | string | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The Amazon Resource Name (ARN) of the resulting scaling policy. |
| `Alarms` | list<[Alarm](shapes-1.md#alarm)> |  | The CloudWatch alarms created for the target tracking scaling policy. |

Errors: [`ConcurrentUpdateException`](shapes-1.md#concurrentupdateexception), [`FailedResourceAccessException`](shapes-1.md#failedresourceaccessexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ObjectNotFoundException`](shapes-1.md#objectnotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `PutScalingPolicy`, lines 3316-3347 of the model file, verbatim): To apply a target tracking scaling policy with a predefined metric specification

```json
          {
            "title": "To apply a target tracking scaling policy with a predefined metric specification",
            "documentation": "The following example applies a target tracking scaling policy with a predefined metric specification to an Amazon ECS service called web-app in the default cluster. The policy keeps the average CPU utilization of the service at 75 percent, with scale-out and scale-in cooldown periods of 60 seconds.",
            "input": {
              "PolicyName": "cpu75-target-tracking-scaling-policy",
              "ServiceNamespace": "ecs",
              "ResourceId": "service/default/web-app",
              "ScalableDimension": "ecs:service:DesiredCount",
              "PolicyType": "TargetTrackingScaling",
              "TargetTrackingScalingPolicyConfiguration": {
                "TargetValue": 75,
                "PredefinedMetricSpecification": {
                  "PredefinedMetricType": "ECSServiceAverageCPUUtilization"
                },
                "ScaleOutCooldown": 60,
                "ScaleInCooldown": 60
              }
            },
            "output": {
              "PolicyARN": "arn:aws:autoscaling:us-west-2:012345678910:scalingPolicy:6d8972f3-efc8-437c-92d1-6270f29a66e7:resource/ecs/service/default/web-app:policyName/cpu75-target-tracking-scaling-policy",
              "Alarms": [
                {
                  "AlarmARN": "arn:aws:cloudwatch:us-west-2:012345678910:alarm:TargetTracking-service/default/web-app-AlarmHigh-d4f0770c-b46e-434a-a60f-3b36d653feca",
                  "AlarmName": "TargetTracking-service/default/web-app-AlarmHigh-d4f0770c-b46e-434a-a60f-3b36d653feca"
                },
                {
                  "AlarmARN": "arn:aws:cloudwatch:us-west-2:012345678910:alarm:TargetTracking-service/default/web-app-AlarmLow-1b437334-d19b-4a63-a812-6c67aaf2910d",
                  "AlarmName": "TargetTracking-service/default/web-app-AlarmLow-1b437334-d19b-4a63-a812-6c67aaf2910d"
                }
              ]
            }
          }
```

### `PutScheduledAction`

- Creates or updates a scheduled action for an Application Auto Scaling scalable target.<br>Each scalable target is identified by a service namespace, resource ID, and scalable dimension. A scheduled action applies to the scalable target identified by those three attributes. You cannot create a scheduled action until you have registered the resource as a scalable target.<br>When you specify start and end times with a recurring schedule using a cron expression or rates, they form the boundaries for when the recurring action starts and stops.<br>To update a scheduled action, specify the parameters that you want to change. If you don't specify start and end times, the old values are deleted.<br>For more information, see [Scheduled scaling](https://docs.aws.amazon.com/autoscaling/application/userguide/application-auto-scaling-scheduled-scaling.html) in the Application Auto Scaling User Guide.<br>Note:<br>If a scalable target is deregistered, the scalable target is no longer available to run scheduled actions. Any scheduled actions that were specified for the scalable target are deleted.
- HTTP: `POST /` with `X-Amz-Target: AnyScaleFrontendService.PutScheduledAction`
- CLI: `aws application-autoscaling put-scheduled-action`
- boto3: `put_scheduled_action` (client `application-autoscaling`)
- IAM actions: `application-autoscaling:PutScheduledAction`

Request (`PutScheduledActionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceNamespace` | [ServiceNamespace](shapes-1.md#servicenamespace) | yes |  | The namespace of the Amazon Web Services service that provides the resource. For a resource provided by your own application or service, use `custom-resource` instead. |
| `Schedule` | string | no | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The schedule for this action. The following formats are supported:<br>- At expressions - "`at(yyyy-mm-ddThh:mm:ss)`"<br>- Rate expressions - "`rate(value unit)`"<br>- Cron expressions - "`cron(fields)`"<br>At expressions are useful for one-time schedules. Cron expressions are useful for scheduled actions that run periodically at a specified date and time, and rate expressions are useful for scheduled actions that run at a regular interval.<br>At and cron expressions use Universal Coordinated Time (UTC) by default.<br>The cron format consists of six fields separated by white spaces: [Minutes] [Hours] [Day_of_Month] [Month] [Day_of_Week] [Year].<br>For rate expressions, value is a positive integer and unit is `minute` \| `minutes` \| `hour` \| `hours` \| `day` \| `days`.<br>For more information, see [Schedule recurring scaling actions using cron expressions](https://docs.aws.amazon.com/autoscaling/application/userguide/scheduled-scaling-using-cron-expressions.html) in the Application Auto Scaling User Guide. |
| `Timezone` | string | no | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Specifies the time zone used when setting a scheduled action by using an at or cron expression. If a time zone is not provided, UTC is used by default.<br>Valid values are the canonical names of the IANA time zones supported by Joda-Time (such as `Etc/GMT+9` or `Pacific/Tahiti`). For more information, see [https://www.joda.org/joda-time/timezones.html](https://www.joda.org/joda-time/timezones.html). |
| `ScheduledActionName` | string | yes | length 1..256; pattern `^(?!((^[ ]+.*)\|(.*([\u0000-\u001f]\|[\u007f-\u009f]\|[:/\|])+.*)\|(.*[ ]+$))).+$` | The name of the scheduled action. This name must be unique among all other scheduled actions on the specified scalable target. |
| `ResourceId` | string | yes | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The identifier of the resource associated with the scheduled action. This string consists of the resource type and unique identifier.<br>- ECS service - The resource type is `service` and the unique identifier is the cluster name and service name. Example: `service/my-cluster/my-service`.<br>- Spot Fleet - The resource type is `spot-fleet-request` and the unique identifier is the Spot Fleet request ID. Example: `spot-fleet-request/sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE`.<br>- EMR cluster - The resource type is `instancegroup` and the unique identifier is the cluster ID and instance group ID. Example: `instancegroup/j-2EEZNYKUA1NTV/ig-1791Y4E1L8YI0`.<br>- AppStream 2.0 fleet - The resource type is `fleet` and the unique identifier is the fleet name. Example: `fleet/sample-fleet`.<br>- DynamoDB table - The resource type is `table` and the unique identifier is the table name. Example: `table/my-table`.<br>- DynamoDB global secondary index - The resource type is `index` and the unique identifier is the index name. Example: `table/my-table/index/my-table-index`.<br>- Aurora DB cluster - The resource type is `cluster` and the unique identifier is the cluster name. Example: `cluster:my-db-cluster`.<br>- SageMaker endpoint variant - The resource type is `variant` and the unique identifier is the resource ID. Example: `endpoint/my-end-point/variant/KMeansClustering`.<br>- Custom resources are not supported with a resource type. This parameter must specify the `OutputValue` from the CloudFormation template stack used to access the resources. The unique identifier is defined by the service provider. More information is available in our [GitHub repository](https://github.com/aws/aws-auto-scaling-custom-resource).<br>- Amazon Comprehend document classification endpoint - The resource type and unique identifier are specified using the endpoint ARN. Example: `arn:aws:comprehend:us-west-2:123456789012:document-classifier-endpoint/EXAMPLE`.<br>- Amazon Comprehend entity recognizer endpoint - The resource type and unique identifier are specified using the endpoint ARN. Example: `arn:aws:comprehend:us-west-2:123456789012:entity-recognizer-endpoint/EXAMPLE`.<br>- Lambda provisioned concurrency - The resource type is `function` and the unique identifier is the function name with a function version or alias name suffix that is not `$LATEST`. Example: `function:my-function:prod` or `function:my-function:1`.<br>- Amazon Keyspaces table - The resource type is `table` and the unique identifier is the table name. Example: `keyspace/mykeyspace/table/mytable`.<br>- Amazon MSK cluster - The resource type and unique identifier are specified using the cluster ARN. Example: `arn:aws:kafka:us-east-1:123456789012:cluster/demo-cluster-1/6357e0b2-0e6a-4b86-a0b4-70df934c2e31-5`.<br>- Amazon ElastiCache replication group - The resource type is `replication-group` and the unique identifier is the replication group name. Example: `replication-group/mycluster`.<br>- Amazon ElastiCache cache cluster - The resource type is `cache-cluster` and the unique identifier is the cache cluster name. Example: `cache-cluster/mycluster`.<br>- Neptune cluster - The resource type is `cluster` and the unique identifier is the cluster name. Example: `cluster:mycluster`.<br>- SageMaker serverless endpoint - The resource type is `variant` and the unique identifier is the resource ID. Example: `endpoint/my-end-point/variant/KMeansClustering`.<br>- SageMaker inference component - The resource type is `inference-component` and the unique identifier is the resource ID. Example: `inference-component/my-inference-component`.<br>- Pool of WorkSpaces - The resource type is `workspacespool` and the unique identifier is the pool ID. Example: `workspacespool/wspool-123456`. |
| `ScalableDimension` | [ScalableDimension](shapes-1.md#scalabledimension) | yes |  | The scalable dimension. This string consists of the service namespace, resource type, and scaling property.<br>- `ecs:service:DesiredCount` - The task count of an ECS service.<br>- `elasticmapreduce:instancegroup:InstanceCount` - The instance count of an EMR Instance Group.<br>- `ec2:spot-fleet-request:TargetCapacity` - The target capacity of a Spot Fleet.<br>- `appstream:fleet:DesiredCapacity` - The capacity of an AppStream 2.0 fleet.<br>- `dynamodb:table:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB table.<br>- `dynamodb:table:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB table.<br>- `dynamodb:index:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB global secondary index.<br>- `dynamodb:index:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB global secondary index.<br>- `rds:cluster:ReadReplicaCount` - The count of Aurora Replicas in an Aurora DB cluster. Available for Aurora MySQL-compatible edition and Aurora PostgreSQL-compatible edition.<br>- `sagemaker:variant:DesiredInstanceCount` - The number of EC2 instances for a SageMaker model endpoint variant.<br>- `custom-resource:ResourceType:Property` - The scalable dimension for a custom resource provided by your own application or service.<br>- `comprehend:document-classifier-endpoint:DesiredInferenceUnits` - The number of inference units for an Amazon Comprehend document classification endpoint.<br>- `comprehend:entity-recognizer-endpoint:DesiredInferenceUnits` - The number of inference units for an Amazon Comprehend entity recognizer endpoint.<br>- `lambda:function:ProvisionedConcurrency` - The provisioned concurrency for a Lambda function.<br>- `cassandra:table:ReadCapacityUnits` - The provisioned read capacity for an Amazon Keyspaces table.<br>- `cassandra:table:WriteCapacityUnits` - The provisioned write capacity for an Amazon Keyspaces table.<br>- `kafka:broker-storage:VolumeSize` - The provisioned volume size (in GiB) for brokers in an Amazon MSK cluster.<br>- `elasticache:cache-cluster:Nodes` - The number of nodes for an Amazon ElastiCache cache cluster.<br>- `elasticache:replication-group:NodeGroups` - The number of node groups for an Amazon ElastiCache replication group.<br>- `elasticache:replication-group:Replicas` - The number of replicas per node group for an Amazon ElastiCache replication group.<br>- `neptune:cluster:ReadReplicaCount` - The count of read replicas in an Amazon Neptune DB cluster.<br>- `sagemaker:variant:DesiredProvisionedConcurrency` - The provisioned concurrency for a SageMaker serverless endpoint.<br>- `sagemaker:inference-component:DesiredCopyCount` - The number of copies across an endpoint for a SageMaker inference component.<br>- `workspaces:workspacespool:DesiredUserSessions` - The number of user sessions for the WorkSpaces in the pool. |
| `StartTime` | timestamp | no |  | The date and time for this scheduled action to start, in UTC. |
| `EndTime` | timestamp | no |  | The date and time for the recurring schedule to end, in UTC. |
| `ScalableTargetAction` | [ScalableTargetAction](shapes-1.md#scalabletargetaction) | no |  | The new minimum and maximum capacity. You can set both values or just one. At the scheduled time, if the current capacity is below the minimum capacity, Application Auto Scaling scales out to the minimum capacity. If the current capacity is above the maximum capacity, Application Auto Scaling scales in to the maximum capacity. |

Response (`PutScheduledActionResponse`):

(no members)

Errors: [`ConcurrentUpdateException`](shapes-1.md#concurrentupdateexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ObjectNotFoundException`](shapes-1.md#objectnotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `PutScheduledAction`, lines 3460-3474 of the model file, verbatim): To create a recurring scheduled action

```json
          {
            "title": "To create a recurring scheduled action",
            "documentation": "This example adds a scheduled action to a DynamoDB table called TestTable to scale out on a recurring schedule. On the specified schedule (every day at 12:15pm UTC), if the current capacity is below the value specified for MinCapacity, Application Auto Scaling scales out to the value specified by MinCapacity.",
            "input": {
              "ServiceNamespace": "dynamodb",
              "Schedule": "cron(15 12 * * ? *)",
              "ScheduledActionName": "my-recurring-action",
              "ResourceId": "table/TestTable",
              "ScalableDimension": "dynamodb:table:WriteCapacityUnits",
              "ScalableTargetAction": {
                "MinCapacity": 6
              }
            },
            "output": {}
          }
```

### `RegisterScalableTarget`

- Registers or updates a scalable target, which is the resource that you want to scale.<br>Scalable targets are uniquely identified by the combination of resource ID, scalable dimension, and namespace, which represents some capacity dimension of the underlying service.<br>When you register a new scalable target, you must specify values for the minimum and maximum capacity. If the specified resource is not active in the target service, this operation does not change the resource's current capacity. Otherwise, it changes the resource's current capacity to a value that is inside of this range.<br>If you add a scaling policy, current capacity is adjustable within the specified range when scaling starts. Application Auto Scaling scaling policies will not scale capacity to values that are outside of the minimum and maximum range.<br>After you register a scalable target, you do not need to register it again to use other Application Auto Scaling operations. To see which resources have been registered, use [DescribeScalableTargets](https://docs.aws.amazon.com/autoscaling/application/APIReference/API_DescribeScalableTargets.html). You can also view the scaling policies for a service namespace by using [DescribeScalableTargets](https://docs.aws.amazon.com/autoscaling/application/APIReference/API_DescribeScalableTargets.html). If you no longer need a scalable target, you can deregister it by using [DeregisterScalableTarget](https://docs.aws.amazon.com/autoscaling/application/APIReference/API_DeregisterScalableTarget.html).<br>To update a scalable target, specify the parameters that you want to change. Include the parameters that identify the scalable target: resource ID, scalable dimension, and namespace. Any parameters that you don't specify are not changed by this update request.<br>Note:<br>If you call the `RegisterScalableTarget` API operation to create a scalable target, there might be a brief delay until the operation achieves [eventual consistency](https://en.wikipedia.org/wiki/Eventual_consistency). You might become aware of this brief delay if you get unexpected errors when performing sequential operations. The typical strategy is to retry the request, and some Amazon Web Services SDKs include automatic backoff and retry logic.<br>If you call the `RegisterScalableTarget` API operation to update an existing scalable target, Application Auto Scaling retrieves the current capacity of the resource. If it's below the minimum capacity or above the maximum capacity, Application Auto Scaling adjusts the capacity of the scalable target to place it within these bounds, even if you don't include the `MinCapacity` or `MaxCapacity` request parameters.
- HTTP: `POST /` with `X-Amz-Target: AnyScaleFrontendService.RegisterScalableTarget`
- CLI: `aws application-autoscaling register-scalable-target`
- boto3: `register_scalable_target` (client `application-autoscaling`)
- IAM actions: `application-autoscaling:RegisterScalableTarget`, `application-autoscaling:TagResource`, `iam:PassRole`

Request (`RegisterScalableTargetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceNamespace` | [ServiceNamespace](shapes-1.md#servicenamespace) | yes |  | The namespace of the Amazon Web Services service that provides the resource. For a resource provided by your own application or service, use `custom-resource` instead. |
| `ResourceId` | string | yes | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The identifier of the resource that is associated with the scalable target. This string consists of the resource type and unique identifier.<br>- ECS service - The resource type is `service` and the unique identifier is the cluster name and service name. Example: `service/my-cluster/my-service`.<br>- Spot Fleet - The resource type is `spot-fleet-request` and the unique identifier is the Spot Fleet request ID. Example: `spot-fleet-request/sfr-73fbd2ce-aa30-494c-8788-1cee4EXAMPLE`.<br>- EMR cluster - The resource type is `instancegroup` and the unique identifier is the cluster ID and instance group ID. Example: `instancegroup/j-2EEZNYKUA1NTV/ig-1791Y4E1L8YI0`.<br>- AppStream 2.0 fleet - The resource type is `fleet` and the unique identifier is the fleet name. Example: `fleet/sample-fleet`.<br>- DynamoDB table - The resource type is `table` and the unique identifier is the table name. Example: `table/my-table`.<br>- DynamoDB global secondary index - The resource type is `index` and the unique identifier is the index name. Example: `table/my-table/index/my-table-index`.<br>- Aurora DB cluster - The resource type is `cluster` and the unique identifier is the cluster name. Example: `cluster:my-db-cluster`.<br>- SageMaker endpoint variant - The resource type is `variant` and the unique identifier is the resource ID. Example: `endpoint/my-end-point/variant/KMeansClustering`.<br>- Custom resources are not supported with a resource type. This parameter must specify the `OutputValue` from the CloudFormation template stack used to access the resources. The unique identifier is defined by the service provider. More information is available in our [GitHub repository](https://github.com/aws/aws-auto-scaling-custom-resource).<br>- Amazon Comprehend document classification endpoint - The resource type and unique identifier are specified using the endpoint ARN. Example: `arn:aws:comprehend:us-west-2:123456789012:document-classifier-endpoint/EXAMPLE`.<br>- Amazon Comprehend entity recognizer endpoint - The resource type and unique identifier are specified using the endpoint ARN. Example: `arn:aws:comprehend:us-west-2:123456789012:entity-recognizer-endpoint/EXAMPLE`.<br>- Lambda provisioned concurrency - The resource type is `function` and the unique identifier is the function name with a function version or alias name suffix that is not `$LATEST`. Example: `function:my-function:prod` or `function:my-function:1`.<br>- Amazon Keyspaces table - The resource type is `table` and the unique identifier is the table name. Example: `keyspace/mykeyspace/table/mytable`.<br>- Amazon MSK cluster - The resource type and unique identifier are specified using the cluster ARN. Example: `arn:aws:kafka:us-east-1:123456789012:cluster/demo-cluster-1/6357e0b2-0e6a-4b86-a0b4-70df934c2e31-5`.<br>- Amazon ElastiCache replication group - The resource type is `replication-group` and the unique identifier is the replication group name. Example: `replication-group/mycluster`.<br>- Amazon ElastiCache cache cluster - The resource type is `cache-cluster` and the unique identifier is the cache cluster name. Example: `cache-cluster/mycluster`.<br>- Neptune cluster - The resource type is `cluster` and the unique identifier is the cluster name. Example: `cluster:mycluster`.<br>- SageMaker serverless endpoint - The resource type is `variant` and the unique identifier is the resource ID. Example: `endpoint/my-end-point/variant/KMeansClustering`.<br>- SageMaker inference component - The resource type is `inference-component` and the unique identifier is the resource ID. Example: `inference-component/my-inference-component`.<br>- Pool of WorkSpaces - The resource type is `workspacespool` and the unique identifier is the pool ID. Example: `workspacespool/wspool-123456`. |
| `ScalableDimension` | [ScalableDimension](shapes-1.md#scalabledimension) | yes |  | The scalable dimension associated with the scalable target. This string consists of the service namespace, resource type, and scaling property.<br>- `ecs:service:DesiredCount` - The task count of an ECS service.<br>- `elasticmapreduce:instancegroup:InstanceCount` - The instance count of an EMR Instance Group.<br>- `ec2:spot-fleet-request:TargetCapacity` - The target capacity of a Spot Fleet.<br>- `appstream:fleet:DesiredCapacity` - The capacity of an AppStream 2.0 fleet.<br>- `dynamodb:table:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB table.<br>- `dynamodb:table:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB table.<br>- `dynamodb:index:ReadCapacityUnits` - The provisioned read capacity for a DynamoDB global secondary index.<br>- `dynamodb:index:WriteCapacityUnits` - The provisioned write capacity for a DynamoDB global secondary index.<br>- `rds:cluster:ReadReplicaCount` - The count of Aurora Replicas in an Aurora DB cluster. Available for Aurora MySQL-compatible edition and Aurora PostgreSQL-compatible edition.<br>- `sagemaker:variant:DesiredInstanceCount` - The number of EC2 instances for a SageMaker model endpoint variant.<br>- `custom-resource:ResourceType:Property` - The scalable dimension for a custom resource provided by your own application or service.<br>- `comprehend:document-classifier-endpoint:DesiredInferenceUnits` - The number of inference units for an Amazon Comprehend document classification endpoint.<br>- `comprehend:entity-recognizer-endpoint:DesiredInferenceUnits` - The number of inference units for an Amazon Comprehend entity recognizer endpoint.<br>- `lambda:function:ProvisionedConcurrency` - The provisioned concurrency for a Lambda function.<br>- `cassandra:table:ReadCapacityUnits` - The provisioned read capacity for an Amazon Keyspaces table.<br>- `cassandra:table:WriteCapacityUnits` - The provisioned write capacity for an Amazon Keyspaces table.<br>- `kafka:broker-storage:VolumeSize` - The provisioned volume size (in GiB) for brokers in an Amazon MSK cluster.<br>- `elasticache:cache-cluster:Nodes` - The number of nodes for an Amazon ElastiCache cache cluster.<br>- `elasticache:replication-group:NodeGroups` - The number of node groups for an Amazon ElastiCache replication group.<br>- `elasticache:replication-group:Replicas` - The number of replicas per node group for an Amazon ElastiCache replication group.<br>- `neptune:cluster:ReadReplicaCount` - The count of read replicas in an Amazon Neptune DB cluster.<br>- `sagemaker:variant:DesiredProvisionedConcurrency` - The provisioned concurrency for a SageMaker serverless endpoint.<br>- `sagemaker:inference-component:DesiredCopyCount` - The number of copies across an endpoint for a SageMaker inference component.<br>- `workspaces:workspacespool:DesiredUserSessions` - The number of user sessions for the WorkSpaces in the pool. |
| `MinCapacity` | integer | no |  | The minimum value that you plan to scale in to. When a scaling policy is in effect, Application Auto Scaling can scale in (contract) as needed to the minimum capacity limit in response to changing demand. This property is required when registering a new scalable target.<br>For the following resources, the minimum value allowed is 0.<br>- AppStream 2.0 fleets<br>- Aurora DB clusters<br>- ECS services<br>- EMR clusters<br>- Lambda provisioned concurrency<br>- SageMaker endpoint variants<br>- SageMaker inference components<br>- SageMaker serverless endpoint provisioned concurrency<br>- Spot Fleets<br>- custom resources<br>It's strongly recommended that you specify a value greater than 0. A value greater than 0 means that data points are continuously reported to CloudWatch that scaling policies can use to scale on a metric like average CPU utilization.<br>For all other resources, the minimum allowed value depends on the type of resource that you are using. If you provide a value that is lower than what a resource can accept, an error occurs. In which case, the error message will provide the minimum value that the resource can accept. |
| `MaxCapacity` | integer | no |  | The maximum value that you plan to scale out to. When a scaling policy is in effect, Application Auto Scaling can scale out (expand) as needed to the maximum capacity limit in response to changing demand. This property is required when registering a new scalable target.<br>Although you can specify a large maximum capacity, note that service quotas might impose lower limits. Each service has its own default quotas for the maximum capacity of the resource. If you want to specify a higher limit, you can request an increase. For more information, consult the documentation for that service. For information about the default quotas for each service, see [Service endpoints and quotas](https://docs.aws.amazon.com/general/latest/gr/aws-service-information.html) in the Amazon Web Services General Reference. |
| `RoleARN` | string | no | length 1..1600; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | This parameter is required for services that do not support service-linked roles (such as Amazon EMR), and it must specify the ARN of an IAM role that allows Application Auto Scaling to modify the scalable target on your behalf.<br>If the service supports service-linked roles, Application Auto Scaling uses a service-linked role, which it creates if it does not yet exist. For more information, see [How Application Auto Scaling works with IAM](https://docs.aws.amazon.com/autoscaling/application/userguide/security_iam_service-with-iam.html). |
| `SuspendedState` | [SuspendedState](shapes-1.md#suspendedstate) | no |  | An embedded object that contains attributes and attribute values that are used to suspend and resume automatic scaling. Setting the value of an attribute to `true` suspends the specified scaling activities. Setting it to `false` (default) resumes the specified scaling activities.<br>Suspension Outcomes<br>- For `DynamicScalingInSuspended`, while a suspension is in effect, all scale-in activities that are triggered by a scaling policy are suspended.<br>- For `DynamicScalingOutSuspended`, while a suspension is in effect, all scale-out activities that are triggered by a scaling policy are suspended.<br>- For `ScheduledScalingSuspended`, while a suspension is in effect, all scaling activities that involve scheduled actions are suspended.<br>For more information, see [Suspend and resume scaling](https://docs.aws.amazon.com/autoscaling/application/userguide/application-auto-scaling-suspend-resume-scaling.html) in the Application Auto Scaling User Guide. |
| `Tags` | map<string, string> | no |  | Assigns one or more tags to the scalable target. Use this parameter to tag the scalable target when it is created. To tag an existing scalable target, use the TagResource operation.<br>Each tag consists of a tag key and a tag value. Both the tag key and the tag value are required. You cannot have more than one tag on a scalable target with the same tag key.<br>Use tags to control access to a scalable target. For more information, see [Tagging support for Application Auto Scaling](https://docs.aws.amazon.com/autoscaling/application/userguide/resource-tagging-support.html) in the Application Auto Scaling User Guide. |

Response (`RegisterScalableTargetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ScalableTargetARN` | string | pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ARN of the scalable target. |

Errors: [`ConcurrentUpdateException`](shapes-1.md#concurrentupdateexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `RegisterScalableTarget`, lines 3576-3589 of the model file, verbatim): To register an ECS service as a scalable target

```json
          {
            "title": "To register an ECS service as a scalable target",
            "documentation": "This example registers a scalable target from an Amazon ECS service called web-app that is running on the default cluster, with a minimum desired count of 1 task and a maximum desired count of 10 tasks.",
            "input": {
              "ServiceNamespace": "ecs",
              "ResourceId": "service/default/web-app",
              "ScalableDimension": "ecs:service:DesiredCount",
              "MinCapacity": 1,
              "MaxCapacity": 10
            },
            "output": {
              "ScalableTargetARN": "arn:aws:application-autoscaling:us-east-1:123456789012:scalable-target/1234abcd56ab78cd901ef1234567890ab123"
            }
          }
```

### `TagResource`

- Adds or edits tags on an Application Auto Scaling scalable target.<br>Each tag consists of a tag key and a tag value, which are both case-sensitive strings. To add a tag, specify a new tag key and a tag value. To edit a tag, specify an existing tag key and a new tag value.<br>You can use this operation to tag an Application Auto Scaling scalable target, but you cannot tag a scaling policy or scheduled action.<br>You can also add tags to an Application Auto Scaling scalable target while creating it (`RegisterScalableTarget`).<br>For general information about tags, including the format and syntax, see [Tagging your Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in the Amazon Web Services General Reference.<br>Use tags to control access to a scalable target. For more information, see [Tagging support for Application Auto Scaling](https://docs.aws.amazon.com/autoscaling/application/userguide/resource-tagging-support.html) in the Application Auto Scaling User Guide.
- HTTP: `POST /` with `X-Amz-Target: AnyScaleFrontendService.TagResource`
- CLI: `aws application-autoscaling tag-resource`
- boto3: `tag_resource` (client `application-autoscaling`)
- IAM actions: `application-autoscaling:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011; pattern `^arn:.+:application-autoscaling:.+:[0-9]+:scalable-target\/[a-zA-Z0-9-]+$` | Identifies the Application Auto Scaling scalable target that you want to apply tags to.<br>For example: `arn:aws:application-autoscaling:us-east-1:123456789012:scalable-target/1234abcd56ab78cd901ef1234567890ab123`<br>To get the ARN for a scalable target, use DescribeScalableTargets. |
| `Tags` | map<string, string> | yes |  | The tags assigned to the resource. A tag is a label that you assign to an Amazon Web Services resource.<br>Each tag consists of a tag key and a tag value.<br>You cannot have more than one tag on an Application Auto Scaling scalable target with the same tag key. If you specify an existing tag key with a different tag value, Application Auto Scaling replaces the current tag value with the specified one.<br>For information about the rules that apply to tag keys and tag values, see [User-defined tag restrictions](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/allocation-tag-restrictions.html) in the Amazon Web Services Billing User Guide. |

Response (`TagResourceResponse`):

(no members)

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `TagResource`, lines 4546-4556 of the model file, verbatim): To add a tag to a scalable target

```json
          {
            "title": "To add a tag to a scalable target",
            "documentation": "This example adds a tag with the key name \"environment\" and the value \"production\" to the scalable target specified by its ARN.",
            "input": {
              "ResourceARN": "arn:aws:application-autoscaling:us-west-2:123456789012:scalable-target/1234abcd56ab78cd901ef1234567890ab123",
              "Tags": {
                "environment": "production"
              }
            },
            "output": {}
          }
```

### `UntagResource`

- Deletes tags from an Application Auto Scaling scalable target. To delete a tag, specify the tag key and the Application Auto Scaling scalable target.
- HTTP: `POST /` with `X-Amz-Target: AnyScaleFrontendService.UntagResource`
- CLI: `aws application-autoscaling untag-resource`
- boto3: `untag_resource` (client `application-autoscaling`)
- IAM actions: `application-autoscaling:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011; pattern `^arn:.+:application-autoscaling:.+:[0-9]+:scalable-target\/[a-zA-Z0-9-]+$` | Identifies the Application Auto Scaling scalable target from which to remove tags.<br>For example: `arn:aws:application-autoscaling:us-east-1:123456789012:scalable-target/1234abcd56ab78cd901ef1234567890ab123`<br>To get the ARN for a scalable target, use DescribeScalableTargets. |
| `TagKeys` | list<string> | yes | length 0..200 | One or more tag keys. Specify only the tag keys, not the tag values. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UntagResource`, lines 4861-4871 of the model file, verbatim): To remove a tag from a scalable target

```json
          {
            "title": "To remove a tag from a scalable target",
            "documentation": "This example removes the tag pair with the key name \"environment\" from the scalable target specified by its ARN.",
            "input": {
              "ResourceARN": "arn:aws:application-autoscaling:us-west-2:123456789012:scalable-target/1234abcd56ab78cd901ef1234567890ab123",
              "TagKeys": [
                "environment"
              ]
            },
            "output": {}
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/application-auto-scaling/service/2016-02-06/application-auto-scaling-2016-02-06.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-autoscaling.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/application-autoscaling/2016-02-06/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/application-autoscaling/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
