---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cost-optimization-hub/service/2022-07-26/cost-optimization-hub-2022-07-26.json
---

# Cost Optimization Hub data types (cost-optimization-hub)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cost-optimization-hub`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cost-optimization-hub/service/2022-07-26/cost-optimization-hub-2022-07-26.json#L4355-L4365 (shape `SummaryMetrics`, lines 4355-4365 of the model file, verbatim):

```json
    "com.amazonaws.costoptimizationhub#SummaryMetrics": {
      "type": "enum",
      "members": {
        "SAVINGS_PERCENTAGE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "SavingsPercentage"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You are not authorized to use this operation with the given parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### AccountEnrollmentStatus

- Kind: structure
- Describes the enrollment status of an organization's member accounts in Cost Optimization Hub.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no | pattern `^[0-9]{12}$` | The Amazon Web Services account ID. |
| `status` | [EnrollmentStatus](shapes-1.md#enrollmentstatus) | no |  | The account enrollment status. |
| `lastUpdatedTimestamp` | timestamp | no |  | The time when the account enrollment status was last updated. |
| `createdTimestamp` | timestamp | no |  | The time when the account enrollment status was created. |

### ActionType

- Kind: enum

| Value | Description |
|---|---|
| `Rightsize` |  |
| `Stop` |  |
| `Upgrade` |  |
| `PurchaseSavingsPlans` |  |
| `PurchaseReservedInstances` |  |
| `MigrateToGraviton` |  |
| `Delete` |  |
| `ScaleIn` |  |

### AllocationStrategy

- Kind: enum

| Value | Description |
|---|---|
| `Prioritized` |  |
| `LowestPrice` |  |

### AuroraDbClusterStorage

- Kind: structure
- Contains the details of an Aurora DB cluster storage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [AuroraDbClusterStorageConfiguration](shapes-1.md#auroradbclusterstorageconfiguration) | no |  | The Aurora DB cluster storage configuration used for recommendations. |
| `costCalculation` | [ResourceCostCalculation](shapes-1.md#resourcecostcalculation) | no |  |  |

### AuroraDbClusterStorageConfiguration

- Kind: structure
- The Aurora DB cluster storage configuration used for recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `storageType` | string | no |  | The storage type to associate with the Aurora DB cluster. |

### BlockStoragePerformanceConfiguration

- Kind: structure
- Describes the Amazon Elastic Block Store performance configuration of the current and recommended resource configuration for a recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `iops` | double | no |  | The number of I/O operations per second. |
| `throughput` | double | no |  | The throughput that the volume supports. |

### ComputeConfiguration

- Kind: structure
- Describes the performance configuration for compute services such as Amazon EC2, Lambda, and ECS.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vCpu` | double | no |  | The number of vCPU cores in the resource. |
| `memorySizeInMB` | integer | no |  | The memory size of the resource. |
| `architecture` | string | no |  | The architecture of the resource. |
| `platform` | string | no |  | The platform of the resource. The platform is the specific combination of operating system, license model, and software on an instance. |

### ComputeSavingsPlans

- Kind: structure
- The Compute Savings Plans recommendation details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [ComputeSavingsPlansConfiguration](shapes-1.md#computesavingsplansconfiguration) | no |  | Configuration details of the Compute Savings Plans to purchase. |
| `costCalculation` | [SavingsPlansCostCalculation](shapes-1.md#savingsplanscostcalculation) | no |  | Cost impact of the Savings Plans purchase recommendation. |

### ComputeSavingsPlansConfiguration

- Kind: structure
- The Compute Savings Plans configuration used for recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountScope` | string | no |  | The account scope for which you want recommendations. Amazon Web Services calculates recommendations including the management account and member accounts if the value is set to `PAYER`. If the value is `LINKED`, recommendations are calculated for individual member accounts only. |
| `term` | string | no |  | The Savings Plans recommendation term in years. |
| `paymentOption` | string | no |  | The payment option for the commitment. |
| `hourlyCommitment` | string | no |  | The hourly commitment for the Savings Plans type. |

### DbInstanceConfiguration

- Kind: structure
- The DB instance configuration used for recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dbInstanceClass` | string | no |  | The DB instance class of the DB instance. |

### DocumentDbCluster

- Kind: structure
- The Amazon DocumentDB cluster recommendation details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `costCalculation` | [ResourceCostCalculation](shapes-1.md#resourcecostcalculation) | no |  |  |

### DynamoDbReservedCapacity

- Kind: structure
- The DynamoDB reserved capacity recommendation details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [DynamoDbReservedCapacityConfiguration](shapes-1.md#dynamodbreservedcapacityconfiguration) | no |  | The DynamoDB reserved capacity configuration used for recommendations. |
| `costCalculation` | [ReservedInstancesCostCalculation](shapes-1.md#reservedinstancescostcalculation) | no |  |  |

### DynamoDbReservedCapacityConfiguration

- Kind: structure
- The DynamoDB reserved capacity configuration used for recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountScope` | string | no |  | The account scope for which you want recommendations. |
| `service` | string | no |  | The service for which you want recommendations. |
| `term` | string | no |  | The reserved capacity recommendation term in years. |
| `paymentOption` | string | no |  | The payment option for the commitment. |
| `reservedInstancesRegion` | string | no |  | The Amazon Web Services Region of the commitment. |
| `upfrontCost` | string | no |  | How much purchasing this reserved capacity costs you upfront. |
| `monthlyRecurringCost` | string | no |  | How much purchasing this reserved capacity costs you on a monthly basis. |
| `numberOfCapacityUnitsToPurchase` | string | no |  | The number of reserved capacity units that Amazon Web Services recommends that you purchase. |
| `capacityUnits` | string | no |  | The capacity unit of the recommended reservation. |

### DynamoDbTable

- Kind: structure
- The DynamoDB table recommendation details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `costCalculation` | [ResourceCostCalculation](shapes-1.md#resourcecostcalculation) | no |  |  |

### EbsVolume

- Kind: structure
- Describes the Amazon Elastic Block Store volume configuration of the current and recommended resource configuration for a recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [EbsVolumeConfiguration](shapes-1.md#ebsvolumeconfiguration) | no |  | The Amazon Elastic Block Store volume configuration used for recommendations. |
| `costCalculation` | [ResourceCostCalculation](shapes-1.md#resourcecostcalculation) | no |  | Cost impact of the recommendation. |

### EbsVolumeConfiguration

- Kind: structure
- The Amazon Elastic Block Store volume configuration used for recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `storage` | [StorageConfiguration](shapes-1.md#storageconfiguration) | no |  | The disk storage of the Amazon Elastic Block Store volume. |
| `performance` | [BlockStoragePerformanceConfiguration](shapes-1.md#blockstorageperformanceconfiguration) | no |  | The Amazon Elastic Block Store performance configuration. |
| `attachmentState` | string | no |  | The Amazon Elastic Block Store attachment state. |

### Ec2AutoScalingGroup

- Kind: structure
- The EC2 Auto Scaling group recommendation details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [Ec2AutoScalingGroupConfiguration](shapes-1.md#ec2autoscalinggroupconfiguration) | no |  | The EC2 Auto Scaling group configuration used for recommendations. |
| `costCalculation` | [ResourceCostCalculation](shapes-1.md#resourcecostcalculation) | no |  | Cost impact of the recommendation. |

### Ec2AutoScalingGroupConfiguration

- Kind: structure
- The EC2 Auto Scaling group configuration used for recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instance` | [InstanceConfiguration](shapes-1.md#instanceconfiguration) | no |  | Details about the instance for the EC2 Auto Scaling group with a single instance type. |
| `mixedInstances` | list<[MixedInstanceConfiguration](shapes-1.md#mixedinstanceconfiguration)> | no |  | A list of instance types for an EC2 Auto Scaling group with mixed instance types. |
| `type` | [Ec2AutoScalingGroupType](shapes-1.md#ec2autoscalinggrouptype) | no |  | The type of EC2 Auto Scaling group, showing whether it consists of a single instance type or mixed instance types. |
| `allocationStrategy` | [AllocationStrategy](shapes-1.md#allocationstrategy) | no |  | The strategy used for allocating instances, based on a predefined priority order or based on the lowest available price. |

### Ec2AutoScalingGroupType

- Kind: enum

| Value | Description |
|---|---|
| `SingleInstanceType` |  |
| `MixedInstanceTypes` |  |

### Ec2Instance

- Kind: structure
- Describes the EC2 instance configuration of the current and recommended resource configuration for a recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [Ec2InstanceConfiguration](shapes-1.md#ec2instanceconfiguration) | no |  | The EC2 instance configuration used for recommendations. |
| `costCalculation` | [ResourceCostCalculation](shapes-1.md#resourcecostcalculation) | no |  | Cost impact of the recommendation. |

### Ec2InstanceConfiguration

- Kind: structure
- The EC2 instance configuration used for recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instance` | [InstanceConfiguration](shapes-1.md#instanceconfiguration) | no |  | Details about the instance. |

### Ec2InstanceSavingsPlans

- Kind: structure
- The EC2 instance Savings Plans recommendation details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [Ec2InstanceSavingsPlansConfiguration](shapes-1.md#ec2instancesavingsplansconfiguration) | no |  | The EC2 instance Savings Plans configuration used for recommendations. |
| `costCalculation` | [SavingsPlansCostCalculation](shapes-1.md#savingsplanscostcalculation) | no |  | Cost impact of the Savings Plans purchase recommendation. |

### Ec2InstanceSavingsPlansConfiguration

- Kind: structure
- The EC2 instance Savings Plans configuration used for recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountScope` | string | no |  | The account scope for which you want recommendations. |
| `term` | string | no |  | The Savings Plans recommendation term in years. |
| `paymentOption` | string | no |  | The payment option for the commitment. |
| `hourlyCommitment` | string | no |  | The hourly commitment for the Savings Plans type. |
| `instanceFamily` | string | no |  | The instance family of the recommended Savings Plans. |
| `savingsPlansRegion` | string | no |  | The Amazon Web Services Region of the commitment. |

### Ec2ReservedInstances

- Kind: structure
- The EC2 reserved instances recommendation details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [Ec2ReservedInstancesConfiguration](shapes-1.md#ec2reservedinstancesconfiguration) | no |  | The EC2 reserved instances configuration used for recommendations. |
| `costCalculation` | [ReservedInstancesCostCalculation](shapes-1.md#reservedinstancescostcalculation) | no |  | Cost impact of the purchase recommendation. |

### Ec2ReservedInstancesConfiguration

- Kind: structure
- The EC2 reserved instances configuration used for recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountScope` | string | no |  | The account scope for which you want recommendations. |
| `service` | string | no |  | The service for which you want recommendations. |
| `term` | string | no |  | The reserved instances recommendation term in years. |
| `paymentOption` | string | no |  | The payment option for the commitment. |
| `reservedInstancesRegion` | string | no |  | The Amazon Web Services Region of the commitment. |
| `upfrontCost` | string | no |  | How much purchasing this instance costs you upfront. |
| `monthlyRecurringCost` | string | no |  | How much purchasing these reserved instances costs you on a monthly basis. |
| `normalizedUnitsToPurchase` | string | no |  | The number of normalized units that Amazon Web Services recommends that you purchase. |
| `numberOfInstancesToPurchase` | string | no |  | The number of instances that Amazon Web Services recommends that you purchase. |
| `offeringClass` | string | no |  | Indicates whether the recommendation is for standard or convertible reservations. |
| `instanceFamily` | string | no |  | The instance family of the recommended reservation. |
| `instanceType` | string | no |  | The type of instance that Amazon Web Services recommends. |
| `currentGeneration` | string | no |  | Determines whether the recommendation is for a current generation instance. |
| `platform` | string | no |  | The platform of the recommended reservation. The platform is the specific combination of operating system, license model, and software on an instance. |
| `tenancy` | string | no |  | Determines whether the recommended reservation is dedicated or shared. |
| `sizeFlexEligible` | boolean | no |  | Determines whether the recommendation is size flexible. |

### EcsService

- Kind: structure
- The ECS service recommendation details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [EcsServiceConfiguration](shapes-1.md#ecsserviceconfiguration) | no |  | The ECS service configuration used for recommendations. |
| `costCalculation` | [ResourceCostCalculation](shapes-1.md#resourcecostcalculation) | no |  | Cost impact of the recommendation. |

### EcsServiceConfiguration

- Kind: structure
- The ECS service configuration used for recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `compute` | [ComputeConfiguration](shapes-1.md#computeconfiguration) | no |  | Details about the compute configuration. |

### EfficiencyMetricsByGroup

- Kind: structure
- Contains cost efficiency metrics for a specific group over time. The group is defined by the grouping dimension specified in the request, such as account ID, Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metricsByTime` | list<[MetricsByTime](shapes-1.md#metricsbytime)> | no |  | A list of time-series data points containing efficiency metrics for this group. Each data point includes an efficiency score, estimated savings, spending, and a timestamp corresponding to the specified granularity. This field is null when efficiency metrics cannot be calculated for the group, in which case the message field provides an explanation. |
| `group` | string | no |  | The value of the grouping dimension for this set of metrics. For example, if grouped by account ID, this field contains the account ID. If no grouping is specified, this field is empty. |
| `message` | string | no |  | An explanation of why efficiency metrics could not be calculated for this group when the metricsByTime field is null. Common reasons include insufficient or inconclusive cost and usage data during the specified time period. This field is null or empty when metrics are successfully calculated. |

### ElastiCacheCluster

- Kind: structure
- The ElastiCache cluster recommendation details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `costCalculation` | [ResourceCostCalculation](shapes-1.md#resourcecostcalculation) | no |  |  |

### ElastiCacheReservedInstances

- Kind: structure
- The ElastiCache reserved instances recommendation details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [ElastiCacheReservedInstancesConfiguration](shapes-1.md#elasticachereservedinstancesconfiguration) | no |  | The ElastiCache reserved instances configuration used for recommendations. |
| `costCalculation` | [ReservedInstancesCostCalculation](shapes-1.md#reservedinstancescostcalculation) | no |  | Cost impact of the purchase recommendation. |

### ElastiCacheReservedInstancesConfiguration

- Kind: structure
- The ElastiCache reserved instances configuration used for recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountScope` | string | no |  | The account scope for which you want recommendations. |
| `service` | string | no |  | The service for which you want recommendations. |
| `term` | string | no |  | The reserved instances recommendation term in years. |
| `paymentOption` | string | no |  | The payment option for the commitment. |
| `reservedInstancesRegion` | string | no |  | The Amazon Web Services Region of the commitment. |
| `upfrontCost` | string | no |  | How much purchasing this instance costs you upfront. |
| `monthlyRecurringCost` | string | no |  | How much purchasing these reserved instances costs you on a monthly basis. |
| `normalizedUnitsToPurchase` | string | no |  | The number of normalized units that Amazon Web Services recommends that you purchase. |
| `numberOfInstancesToPurchase` | string | no |  | The number of instances that Amazon Web Services recommends that you purchase. |
| `instanceFamily` | string | no |  | The instance family of the recommended reservation. |
| `instanceType` | string | no |  | The type of instance that Amazon Web Services recommends. |
| `currentGeneration` | string | no |  | Determines whether the recommendation is for a current generation instance. |
| `sizeFlexEligible` | boolean | no |  | Determines whether the recommendation is size flexible. |

### EnrollmentStatus

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `Inactive` |  |

### EstimatedDiscounts

- Kind: structure
- Estimated discount details of the current and recommended resource configuration for a recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `savingsPlansDiscount` | double | no |  | Estimated Savings Plans discounts. |
| `reservedInstancesDiscount` | double | no |  | Estimated reserved instance discounts. |
| `otherDiscount` | double | no |  | Estimated other discounts include all discounts that are not itemized. Itemized discounts include `reservedInstanceDiscount` and `savingsPlansDiscount`. |

### Filter

- Kind: structure
- Describes a filter that returns a more specific list of recommendations. Filters recommendations by different dimensions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `restartNeeded` | boolean | no |  | Whether or not implementing the recommendation requires a restart. |
| `rollbackPossible` | boolean | no |  | Whether or not implementing the recommendation can be rolled back. |
| `implementationEfforts` | list<[ImplementationEffort](shapes-1.md#implementationeffort)> | no | length 1..100 | The effort required to implement the recommendation. |
| `accountIds` | list<string> | no | length 1..100 | The account to which the recommendation applies. |
| `regions` | list<string> | no | length 1..100 | The Amazon Web Services Region of the resource. |
| `resourceTypes` | list<[ResourceType](shapes-1.md#resourcetype)> | no | length 1..100 | The resource type of the recommendation. |
| `actionTypes` | list<[ActionType](shapes-1.md#actiontype)> | no | length 1..100 | The type of action you can take by adopting the recommendation. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..100 | A list of tags assigned to the recommendation. |
| `resourceIds` | list<string> | no | length 1..100 | The resource ID of the recommendation. |
| `resourceArns` | list<string> | no | length 1..100 | The Amazon Resource Name (ARN) of the recommendation. |
| `recommendationIds` | list<string> | no | length 1..100 | The IDs for the recommendations. |

### GranularityType

- Kind: enum
- The time granularity for aggregating the cost efficiency metrics.

| Value | Description |
|---|---|
| `Daily` | Metrics are aggregated daily, with each data point representing a single day's worth of efficiency data. Timestamps are formatted as YYYY-MM-DD. |
| `Monthly` | Metrics are aggregated monthly, with each data point representing a full month's worth of efficiency data. Timestamps are formatted as YYYY-MM. |

### ImplementationEffort

- Kind: enum

| Value | Description |
|---|---|
| `VeryLow` |  |
| `Low` |  |
| `Medium` |  |
| `High` |  |
| `VeryHigh` |  |

### InstanceConfiguration

- Kind: structure
- The instance configuration used for recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no |  | The instance type of the configuration. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An error on the server occurred during the processing of your request. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### LambdaFunction

- Kind: structure
- The Lambda function recommendation details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [LambdaFunctionConfiguration](shapes-1.md#lambdafunctionconfiguration) | no |  | The Lambda function configuration used for recommendations. |
| `costCalculation` | [ResourceCostCalculation](shapes-1.md#resourcecostcalculation) | no |  | Cost impact of the recommendation. |

### LambdaFunctionConfiguration

- Kind: structure
- The Lambda function configuration used for recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `compute` | [ComputeConfiguration](shapes-1.md#computeconfiguration) | no |  | Details about the compute configuration. |

### MemberAccountDiscountVisibility

- Kind: enum

| Value | Description |
|---|---|
| `All` |  |
| `None` |  |

### MemoryDbCluster

- Kind: structure
- The MemoryDB cluster recommendation details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `costCalculation` | [ResourceCostCalculation](shapes-1.md#resourcecostcalculation) | no |  |  |

### MemoryDbReservedInstances

- Kind: structure
- The MemoryDB reserved instances recommendation details.<br>Note:<br>While the API reference uses "MemoryDB reserved instances", the user guide and other documentation refer to them as "MemoryDB reserved nodes", as the terms are used interchangeably.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [MemoryDbReservedInstancesConfiguration](shapes-1.md#memorydbreservedinstancesconfiguration) | no |  | The MemoryDB reserved instances configuration used for recommendations. |
| `costCalculation` | [ReservedInstancesCostCalculation](shapes-1.md#reservedinstancescostcalculation) | no |  |  |

### MemoryDbReservedInstancesConfiguration

- Kind: structure
- The MemoryDB reserved instances configuration used for recommendations.<br>Note:<br>While the API reference uses "MemoryDB reserved instances", the user guide and other documentation refer to them as "MemoryDB reserved nodes", as the terms are used interchangeably.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountScope` | string | no |  | The account scope for which you want recommendations. |
| `service` | string | no |  | The service for which you want recommendations. |
| `term` | string | no |  | The reserved instances recommendation term in years. |
| `paymentOption` | string | no |  | The payment option for the commitment. |
| `reservedInstancesRegion` | string | no |  | The Amazon Web Services Region of the commitment. |
| `upfrontCost` | string | no |  | How much purchasing these reserved instances costs you upfront. |
| `monthlyRecurringCost` | string | no |  | How much purchasing these reserved instances costs you on a monthly basis. |
| `normalizedUnitsToPurchase` | string | no |  | The number of normalized units that Amazon Web Services recommends that you purchase. |
| `numberOfInstancesToPurchase` | string | no |  | The number of instances that Amazon Web Services recommends that you purchase. |
| `instanceType` | string | no |  | The type of instance that Amazon Web Services recommends. |
| `instanceFamily` | string | no |  | The instance family of the recommended reservation. |
| `sizeFlexEligible` | boolean | no |  | Determines whether the recommendation is size flexible. |
| `currentGeneration` | string | no |  | Determines whether the recommendation is for a current generation instance. |

### MetricsByTime

- Kind: structure
- Contains efficiency metrics for a specific point in time, including an efficiency score, potential savings, optimizable spend, and timestamp.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `score` | double | no |  | The efficiency score for this time period. The score represents a measure of how effectively the cloud resources are being optimized, with higher scores indicating better optimization performance. |
| `savings` | double | no |  | The estimated savings amount for this time period, representing the potential cost reduction achieved through optimization recommendations. |
| `spend` | double | no |  | The total spending amount for this time period. |
| `timestamp` | string | no |  | The timestamp for this data point. The format depends on the granularity: YYYY-MM-DD for daily metrics, or YYYY-MM for monthly metrics. |

### MixedInstanceConfiguration

- Kind: structure
- The configuration for the EC2 Auto Scaling group with mixed instance types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no |  | The instance type of the configuration. |

### NatGateway

- Kind: structure
- The NAT Gateway recommendation details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [NatGatewayConfiguration](shapes-1.md#natgatewayconfiguration) | no |  | The NAT Gateway configuration used for recommendations. |
| `costCalculation` | [ResourceCostCalculation](shapes-1.md#resourcecostcalculation) | no |  |  |

### NatGatewayConfiguration

- Kind: structure
- The NAT Gateway configuration used for recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `activeConnectionCount` | long | no |  | The number of active connections through the NAT Gateway. |
| `packetsInFromSource` | long | no |  | The number of packets received from the source through the NAT Gateway. |
| `packetsInFromDestination` | long | no |  | The number of packets received from the destination through the NAT Gateway. |

### OpenSearchReservedInstances

- Kind: structure
- The OpenSearch reserved instances recommendation details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [OpenSearchReservedInstancesConfiguration](shapes-1.md#opensearchreservedinstancesconfiguration) | no |  | The OpenSearch reserved instances configuration used for recommendations. |
| `costCalculation` | [ReservedInstancesCostCalculation](shapes-1.md#reservedinstancescostcalculation) | no |  | Cost impact of the purchase recommendation. |

### OpenSearchReservedInstancesConfiguration

- Kind: structure
- The OpenSearch reserved instances configuration used for recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountScope` | string | no |  | The account scope for which you want recommendations. |
| `service` | string | no |  | The service for which you want recommendations. |
| `term` | string | no |  | The reserved instances recommendation term in years. |
| `paymentOption` | string | no |  | The payment option for the commitment. |
| `reservedInstancesRegion` | string | no |  | The Amazon Web Services Region of the commitment. |
| `upfrontCost` | string | no |  | How much purchasing this instance costs you upfront. |
| `monthlyRecurringCost` | string | no |  | How much purchasing these reserved instances costs you on a monthly basis. |
| `normalizedUnitsToPurchase` | string | no |  | The number of normalized units that Amazon Web Services recommends that you purchase. |
| `numberOfInstancesToPurchase` | string | no |  | The number of instances that Amazon Web Services recommends that you purchase. |
| `instanceType` | string | no |  | The type of instance that Amazon Web Services recommends. |
| `currentGeneration` | string | no |  | Determines whether the recommendation is for a current generation instance. |
| `sizeFlexEligible` | boolean | no |  | Determines whether the recommendation is size flexible. |

### Order

- Kind: enum

| Value | Description |
|---|---|
| `Asc` |  |
| `Desc` |  |

### OrderBy

- Kind: structure
- Defines how rows will be sorted in the response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dimension` | string | no |  | Sorts by dimension values. |
| `order` | [Order](shapes-1.md#order) | no |  | The order that's used to sort the data. |

### PaymentOption

- Kind: enum

| Value | Description |
|---|---|
| `AllUpfront` |  |
| `PartialUpfront` |  |
| `NoUpfront` |  |

### PreferredCommitment

- Kind: structure
- The preferred configuration for Reserved Instances and Savings Plans commitment-based discounts, consisting of a payment option and a commitment duration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `term` | [Term](shapes-1.md#term) | no |  | The preferred length of the commitment period. If the value is null, it will default to `ThreeYears` (highest savings) where applicable. |
| `paymentOption` | [PaymentOption](shapes-1.md#paymentoption) | no |  | The preferred upfront payment structure for commitments. If the value is null, it will default to `AllUpfront` (highest savings) where applicable. |

### RdsDbInstance

- Kind: structure
- Contains the details of an Amazon RDS DB instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [RdsDbInstanceConfiguration](shapes-1.md#rdsdbinstanceconfiguration) | no |  | The Amazon RDS DB instance configuration used for recommendations. |
| `costCalculation` | [ResourceCostCalculation](shapes-1.md#resourcecostcalculation) | no |  |  |

### RdsDbInstanceConfiguration

- Kind: structure
- The Amazon RDS DB instance configuration used for recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instance` | [DbInstanceConfiguration](shapes-1.md#dbinstanceconfiguration) | no |  | Details about the instance configuration. |

### RdsDbInstanceStorage

- Kind: structure
- Contains the details of an Amazon RDS DB instance storage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [RdsDbInstanceStorageConfiguration](shapes-1.md#rdsdbinstancestorageconfiguration) | no |  | The Amazon RDS DB instance storage configuration used for recommendations. |
| `costCalculation` | [ResourceCostCalculation](shapes-1.md#resourcecostcalculation) | no |  |  |

### RdsDbInstanceStorageConfiguration

- Kind: structure
- The Amazon RDS DB instance storage configuration used for recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `storageType` | string | no |  | The storage type to associate with the DB instance. |
| `allocatedStorageInGb` | double | no |  | The new amount of storage in GB to allocate for the DB instance. |
| `iops` | double | no |  | The amount of Provisioned IOPS (input/output operations per second) to be initially allocated for the DB instance. |
| `storageThroughput` | double | no |  | The storage throughput for the DB instance. |

### RdsReservedInstances

- Kind: structure
- The RDS reserved instances recommendation details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [RdsReservedInstancesConfiguration](shapes-1.md#rdsreservedinstancesconfiguration) | no |  | The RDS reserved instances configuration used for recommendations. |
| `costCalculation` | [ReservedInstancesCostCalculation](shapes-1.md#reservedinstancescostcalculation) | no |  | Cost impact of the purchase recommendation. |

### RdsReservedInstancesConfiguration

- Kind: structure
- The RDS reserved instances configuration used for recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountScope` | string | no |  | The account scope for which you want recommendations. |
| `service` | string | no |  | The service for which you want recommendations. |
| `term` | string | no |  | The reserved instances recommendation term in years. |
| `paymentOption` | string | no |  | The payment option for the commitment. |
| `reservedInstancesRegion` | string | no |  | The Amazon Web Services Region of the commitment. |
| `upfrontCost` | string | no |  | How much purchasing this instance costs you upfront. |
| `monthlyRecurringCost` | string | no |  | How much purchasing this instance costs you on a monthly basis. |
| `normalizedUnitsToPurchase` | string | no |  | The number of normalized units that Amazon Web Services recommends that you purchase. |
| `numberOfInstancesToPurchase` | string | no |  | The number of instances that Amazon Web Services recommends that you purchase. |
| `instanceFamily` | string | no |  | The instance family of the recommended reservation. |
| `instanceType` | string | no |  | The type of instance that Amazon Web Services recommends. |
| `sizeFlexEligible` | boolean | no |  | Determines whether the recommendation is size flexible. |
| `currentGeneration` | string | no |  | Determines whether the recommendation is for a current generation instance. |
| `licenseModel` | string | no |  | The license model that the recommended reservation supports. |
| `databaseEdition` | string | no |  | The database edition that the recommended reservation supports. |
| `databaseEngine` | string | no |  | The database engine that the recommended reservation supports. |
| `deploymentOption` | string | no |  | Determines whether the recommendation is for a reservation in a single Availability Zone or a reservation with a backup in a second Availability Zone. |

### Recommendation

- Kind: structure
- Describes a recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recommendationId` | string | no |  | The ID for the recommendation. |
| `accountId` | string | no |  | The account to which the recommendation applies. |
| `region` | string | no |  | The Amazon Web Services Region of the resource. |
| `resourceId` | string | no |  | The resource ID for the recommendation. |
| `resourceArn` | string | no |  | The Amazon Resource Name (ARN) for the recommendation. |
| `currentResourceType` | string | no |  | The current resource type. |
| `recommendedResourceType` | string | no |  | The recommended resource type. |
| `estimatedMonthlySavings` | double | no |  | The estimated monthly savings amount for the recommendation. |
| `estimatedSavingsPercentage` | double | no |  | The estimated savings percentage relative to the total cost over the cost calculation lookback period. |
| `estimatedMonthlyCost` | double | no |  | The estimated monthly cost of the current resource. For Reserved Instances and Savings Plans, it refers to the cost for eligible usage. |
| `currencyCode` | string | no |  | The currency code used for the recommendation. |
| `implementationEffort` | string | no |  | The effort required to implement the recommendation. |
| `restartNeeded` | boolean | no |  | Whether or not implementing the recommendation requires a restart. |
| `actionType` | string | no |  | The type of tasks that can be carried out by this action. |
| `rollbackPossible` | boolean | no |  | Whether or not implementing the recommendation can be rolled back. |
| `currentResourceSummary` | string | no |  | Describes the current resource. |
| `recommendedResourceSummary` | string | no |  | Describes the recommended resource. |
| `lastRefreshTimestamp` | timestamp | no |  | The time when the recommendation was last generated. |
| `recommendationLookbackPeriodInDays` | integer | no |  | The lookback period that's used to generate the recommendation. |
| `source` | [Source](shapes-1.md#source) | no |  | The source of the recommendation. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 1..100 | A list of tags assigned to the recommendation. |

### RecommendationSummary

- Kind: structure
- The summary of rightsizing recommendations, including de-duped savings from all types of recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `group` | string | no |  | The grouping of recommendations. |
| `estimatedMonthlySavings` | double | no |  | The estimated total savings resulting from modifications, on a monthly basis. |
| `recommendationCount` | integer | no |  | The total number of instance recommendations. |

### RedshiftReservedInstances

- Kind: structure
- The Redshift reserved instances recommendation details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [RedshiftReservedInstancesConfiguration](shapes-1.md#redshiftreservedinstancesconfiguration) | no |  | The Redshift reserved instances configuration used for recommendations. |
| `costCalculation` | [ReservedInstancesCostCalculation](shapes-1.md#reservedinstancescostcalculation) | no |  | Cost impact of the purchase recommendation. |

### RedshiftReservedInstancesConfiguration

- Kind: structure
- The Redshift reserved instances configuration used for recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountScope` | string | no |  | The account scope for which you want recommendations. |
| `service` | string | no |  | The service for which you want recommendations. |
| `term` | string | no |  | The reserved instances recommendation term in years. |
| `paymentOption` | string | no |  | The payment option for the commitment. |
| `reservedInstancesRegion` | string | no |  | The Amazon Web Services Region of the commitment. |
| `upfrontCost` | string | no |  | How much purchasing this instance costs you upfront. |
| `monthlyRecurringCost` | string | no |  | How much purchasing these reserved instances costs you on a monthly basis. |
| `normalizedUnitsToPurchase` | string | no |  | The number of normalized units that Amazon Web Services recommends that you purchase. |
| `numberOfInstancesToPurchase` | string | no |  | The number of instances that Amazon Web Services recommends that you purchase. |
| `instanceFamily` | string | no |  | The instance family of the recommended reservation. |
| `instanceType` | string | no |  | The type of instance that Amazon Web Services recommends. |
| `sizeFlexEligible` | boolean | no |  | Determines whether the recommendation is size flexible. |
| `currentGeneration` | string | no |  | Determines whether the recommendation is for a current generation instance. |

### ReservedInstancesCostCalculation

- Kind: structure
- Cost impact of the purchase recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pricing` | [ReservedInstancesPricing](shapes-1.md#reservedinstancespricing) | no |  | Pricing details of the purchase recommendation. |

### ReservedInstancesPricing

- Kind: structure
- Pricing details for your recommended reserved instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `estimatedOnDemandCost` | double | no |  | The remaining On-Demand cost estimated to not be covered by the recommended reserved instance, over the length of the lookback period. |
| `monthlyReservationEligibleCost` | double | no |  | The cost of paying for the recommended reserved instance monthly. |
| `savingsPercentage` | double | no |  | The savings percentage relative to the total On-Demand costs that are associated with this instance. |
| `estimatedMonthlyAmortizedReservationCost` | double | no |  | The estimated cost of your recurring monthly fees for the recommended reserved instance across the month. |

### ResourceCostCalculation

- Kind: structure
- Cost impact of the resource recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `usages` | list<[Usage](shapes-1.md#usage)> | no |  | Usage details of the resource recommendation. |
| `pricing` | [ResourcePricing](shapes-1.md#resourcepricing) | no |  | Pricing details of the resource recommendation. |

### ResourceDetails

- Kind: union
- Contains detailed information about the specified resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lambdaFunction` | [LambdaFunction](shapes-1.md#lambdafunction) | no |  | The Lambda function recommendation details. |
| `ecsService` | [EcsService](shapes-1.md#ecsservice) | no |  | The ECS service recommendation details. |
| `ec2Instance` | [Ec2Instance](shapes-1.md#ec2instance) | no |  | The EC2 instance recommendation details. |
| `ebsVolume` | [EbsVolume](shapes-1.md#ebsvolume) | no |  | The Amazon Elastic Block Store volume recommendation details. |
| `ec2AutoScalingGroup` | [Ec2AutoScalingGroup](shapes-1.md#ec2autoscalinggroup) | no |  | The EC2 Auto Scaling group recommendation details. |
| `ec2ReservedInstances` | [Ec2ReservedInstances](shapes-1.md#ec2reservedinstances) | no |  | The EC2 reserved instances recommendation details. |
| `rdsReservedInstances` | [RdsReservedInstances](shapes-1.md#rdsreservedinstances) | no |  | The RDS reserved instances recommendation details. |
| `elastiCacheReservedInstances` | [ElastiCacheReservedInstances](shapes-1.md#elasticachereservedinstances) | no |  | The ElastiCache reserved instances recommendation details. |
| `openSearchReservedInstances` | [OpenSearchReservedInstances](shapes-1.md#opensearchreservedinstances) | no |  | The OpenSearch reserved instances recommendation details. |
| `redshiftReservedInstances` | [RedshiftReservedInstances](shapes-1.md#redshiftreservedinstances) | no |  | The Redshift reserved instances recommendation details. |
| `ec2InstanceSavingsPlans` | [Ec2InstanceSavingsPlans](shapes-1.md#ec2instancesavingsplans) | no |  | The EC2 instance Savings Plans recommendation details. |
| `computeSavingsPlans` | [ComputeSavingsPlans](shapes-1.md#computesavingsplans) | no |  | The Compute Savings Plans recommendation details. |
| `sageMakerSavingsPlans` | [SageMakerSavingsPlans](shapes-1.md#sagemakersavingsplans) | no |  | The SageMaker AI Savings Plans recommendation details. |
| `rdsDbInstance` | [RdsDbInstance](shapes-1.md#rdsdbinstance) | no |  | The DB instance recommendation details. |
| `rdsDbInstanceStorage` | [RdsDbInstanceStorage](shapes-1.md#rdsdbinstancestorage) | no |  | The DB instance storage recommendation details. |
| `auroraDbClusterStorage` | [AuroraDbClusterStorage](shapes-1.md#auroradbclusterstorage) | no |  | The Aurora DB cluster storage recommendation details. |
| `dynamoDbReservedCapacity` | [DynamoDbReservedCapacity](shapes-1.md#dynamodbreservedcapacity) | no |  | The DynamoDB reserved capacity recommendation details. |
| `memoryDbReservedInstances` | [MemoryDbReservedInstances](shapes-1.md#memorydbreservedinstances) | no |  | The MemoryDB reserved instances recommendation details. |
| `natGateway` | [NatGateway](shapes-1.md#natgateway) | no |  | The NAT Gateway recommendation details. |
| `dynamoDbTable` | [DynamoDbTable](shapes-1.md#dynamodbtable) | no |  | The DynamoDB table recommendation details. |
| `elastiCacheCluster` | [ElastiCacheCluster](shapes-1.md#elasticachecluster) | no |  | The ElastiCache cluster recommendation details. |
| `memoryDbCluster` | [MemoryDbCluster](shapes-1.md#memorydbcluster) | no |  | The MemoryDB cluster recommendation details. |
| `documentDbCluster` | [DocumentDbCluster](shapes-1.md#documentdbcluster) | no |  | The Amazon DocumentDB cluster recommendation details. |
| `workSpaces` | [WorkSpaces](shapes-1.md#workspaces) | no |  | The WorkSpaces recommendation details. |
| `sageMakerEndpoint` | [SageMakerEndpoint](shapes-1.md#sagemakerendpoint) | no |  | The SageMaker endpoint recommendation details. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified Amazon Resource Name (ARN) in the request doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The identifier of the resource that was not found. |

### ResourcePricing

- Kind: structure
- Contains pricing information about the specified resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `estimatedCostBeforeDiscounts` | double | no |  | The savings estimate using Amazon Web Services public pricing without incorporating any discounts. |
| `estimatedNetUnusedAmortizedCommitments` | double | no |  | The estimated net unused amortized commitment for the recommendation. |
| `estimatedDiscounts` | [EstimatedDiscounts](shapes-1.md#estimateddiscounts) | no |  | The estimated discounts for a recommendation. |
| `estimatedCostAfterDiscounts` | double | no |  | The savings estimate incorporating all discounts with Amazon Web Services, such as Reserved Instances and Savings Plans. |

### ResourceType

- Kind: enum

| Value | Description |
|---|---|
| `Ec2Instance` |  |
| `LambdaFunction` |  |
| `EbsVolume` |  |
| `EcsService` |  |
| `Ec2AutoScalingGroup` |  |
| `Ec2InstanceSavingsPlans` |  |
| `ComputeSavingsPlans` |  |
| `SageMakerSavingsPlans` |  |
| `Ec2ReservedInstances` |  |
| `RdsReservedInstances` |  |
| `OpenSearchReservedInstances` |  |
| `RedshiftReservedInstances` |  |
| `ElastiCacheReservedInstances` |  |
| `RdsDbInstanceStorage` |  |
| `RdsDbInstance` |  |
| `AuroraDbClusterStorage` |  |
| `DynamoDbReservedCapacity` |  |
| `MemoryDbReservedInstances` |  |
| `NatGateway` |  |
| `DynamoDBTable` |  |
| `ElastiCacheCluster` |  |
| `MemoryDBCluster` |  |
| `DocumentDBCluster` |  |
| `WorkSpaces` |  |
| `SageMakerEndpoint` |  |

### SageMakerEndpoint

- Kind: structure
- The SageMaker endpoint recommendation details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `costCalculation` | [ResourceCostCalculation](shapes-1.md#resourcecostcalculation) | no |  |  |

### SageMakerSavingsPlans

- Kind: structure
- The SageMaker Savings Plans recommendation details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [SageMakerSavingsPlansConfiguration](shapes-1.md#sagemakersavingsplansconfiguration) | no |  | The SageMaker Savings Plans configuration used for recommendations. |
| `costCalculation` | [SavingsPlansCostCalculation](shapes-1.md#savingsplanscostcalculation) | no |  | Cost impact of the Savings Plans purchase recommendation. |

### SageMakerSavingsPlansConfiguration

- Kind: structure
- The SageMaker Savings Plans configuration used for recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountScope` | string | no |  | The account scope for which you want recommendations. |
| `term` | string | no |  | The Savings Plans recommendation term in years. |
| `paymentOption` | string | no |  | The payment option for the commitment. |
| `hourlyCommitment` | string | no |  | The hourly commitment for the Savings Plans type. |

### SavingsEstimationMode

- Kind: enum

| Value | Description |
|---|---|
| `BeforeDiscounts` |  |
| `AfterDiscounts` |  |

### SavingsPlansCostCalculation

- Kind: structure
- Cost impact of the purchase recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pricing` | [SavingsPlansPricing](shapes-1.md#savingsplanspricing) | no |  | Pricing details of the purchase recommendation. |

### SavingsPlansPricing

- Kind: structure
- Pricing information about a Savings Plans.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `monthlySavingsPlansEligibleCost` | double | no |  | The cost of paying for the recommended Savings Plans monthly. |
| `estimatedMonthlyCommitment` | double | no |  | Estimated monthly commitment for the Savings Plans. |
| `savingsPercentage` | double | no |  | Estimated savings as a percentage of your overall costs after buying the Savings Plans. |
| `estimatedOnDemandCost` | double | no |  | Estimated On-Demand cost you will pay after buying the Savings Plans. |

### Source

- Kind: enum

| Value | Description |
|---|---|
| `ComputeOptimizer` |  |
| `CostExplorer` |  |

### StorageConfiguration

- Kind: structure
- The storage configuration used for recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no |  | The storage type. |
| `sizeInGb` | double | no |  | The storage volume. |

### SummaryMetrics

- Kind: enum

| Value | Description |
|---|---|
| `SavingsPercentage` |  |

### SummaryMetricsResult

- Kind: structure
- The results or descriptions for the additional metrics, based on whether the metrics were or were not requested.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `savingsPercentage` | string | no |  | The savings percentage based on your Amazon Web Services spend over the past 30 days.<br>Note:<br>Savings percentage is only supported when filtering by Region, account ID, or tags. |

### Tag

- Kind: structure
- The tag structure that contains a tag key and value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | no |  | The key that's associated with the tag. |
| `value` | string | no |  | The value that's associated with the tag. |

### Term

- Kind: enum

| Value | Description |
|---|---|
| `OneYear` |  |
| `ThreeYears` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TimePeriod

- Kind: structure
- Specifies a date range for retrieving efficiency metrics. The start date is inclusive and the end date is exclusive.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `start` | string | yes |  | The beginning of the time period (inclusive). Specify the date in ISO 8601 format, such as 2024-01-01. |
| `end` | string | yes |  | The end of the time period (exclusive). Specify the date in ISO 8601 format, such as 2024-12-31. |

### Usage

- Kind: structure
- Details about the usage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `usageType` | string | no |  | The usage type. |
| `usageAmount` | double | no |  | The usage amount. |
| `operation` | string | no |  | The operation value. |
| `productCode` | string | no |  | The product code. |
| `unit` | string | no |  | The usage unit. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by an Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | no |  | The reason for the validation exception. |
| `fields` | list<[ValidationExceptionDetail](shapes-1.md#validationexceptiondetail)> | no |  | The list of fields that are invalid. |

### ValidationExceptionDetail

- Kind: structure
- The input failed to meet the constraints specified by the Amazon Web Services service in a specified field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fieldName` | string | yes |  | The field name where the invalid entry was detected. |
| `message` | string | yes |  | A message with the reason for the validation exception error. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `FieldValidationFailed` |  |
| `Other` |  |

### WorkSpaces

- Kind: structure
- The WorkSpaces recommendation details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `costCalculation` | [ResourceCostCalculation](shapes-1.md#resourcecostcalculation) | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cost-optimization-hub/service/2022-07-26/cost-optimization-hub-2022-07-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
