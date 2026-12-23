---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/compute-optimizer/service/2019-11-01/compute-optimizer-2019-11-01.json
---

# AWS Compute Optimizer data types (compute-optimizer) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `compute-optimizer`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/compute-optimizer/service/2019-11-01/compute-optimizer-2019-11-01.json#L2091-L2101 (shape `EBSFilterName`, lines 2091-2101 of the model file, verbatim):

```json
    "com.amazonaws.computeoptimizer#EBSFilterName": {
      "type": "enum",
      "members": {
        "FINDING": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "Finding"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### AllocationStrategy

- Kind: enum

| Value | Description |
|---|---|
| `Prioritized` |  |
| `LowestPrice` |  |

### AsgType

- Kind: enum

| Value | Description |
|---|---|
| `SingleInstanceType` |  |
| `MixedInstanceTypes` |  |

### AutoScalingConfiguration

- Kind: enum

| Value | Description |
|---|---|
| `TargetTrackingScalingCpu` |  |
| `TargetTrackingScalingMemory` |  |

### AutoScalingGroupConfiguration

- Kind: structure
- Describes the configuration of an EC2 Auto Scaling group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `desiredCapacity` | integer | no | model default `0` | The desired capacity, or number of instances, for the EC2 Auto Scaling group. |
| `minSize` | integer | no | model default `0` | The minimum size, or minimum number of instances, for the EC2 Auto Scaling group. |
| `maxSize` | integer | no | model default `0` | The maximum size, or maximum number of instances, for the EC2 Auto Scaling group. |
| `instanceType` | string | no |  | The instance type for the EC2 Auto Scaling group. |
| `allocationStrategy` | [AllocationStrategy](shapes-1.md#allocationstrategy) | no |  | Describes the allocation strategy that the EC2 Auto Scaling group uses. This field is only available for EC2 Auto Scaling groups with mixed instance types. |
| `estimatedInstanceHourReductionPercentage` | double | no |  | Describes the projected percentage reduction in instance hours after adopting the recommended configuration. This field is only available for EC2 Auto Scaling groups with scaling policies. |
| `type` | [AsgType](shapes-1.md#asgtype) | no |  | Describes whether the EC2 Auto Scaling group has a single instance type or a mixed instance type configuration. |
| `mixedInstanceTypes` | list<string> | no |  | List the instance types within an EC2 Auto Scaling group that has mixed instance types. |

### AutoScalingGroupEstimatedMonthlySavings

- Kind: structure
- An object that describes the estimated monthly savings possible by adopting Compute Optimizer’s Auto Scaling group recommendations. This is based on the Savings Plans and Reserved Instances discounts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `currency` | [Currency](shapes-1.md#currency) | no |  | The currency of the estimated monthly savings. |
| `value` | double | no | model default `0` | The value of the estimated monthly savings. |

### AutoScalingGroupSavingsOpportunityAfterDiscounts

- Kind: structure
- Describes the savings opportunity for Auto Scaling group recommendations after applying the Savings Plans and Reserved Instances discounts.<br>Savings opportunity represents the estimated monthly savings you can achieve by implementing Compute Optimizer recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `savingsOpportunityPercentage` | double | no | model default `0` | The estimated monthly savings possible as a percentage of monthly cost after applying the Savings Plans and Reserved Instances discounts. This saving can be achieved by adopting Compute Optimizer’s Auto Scaling group recommendations. |
| `estimatedMonthlySavings` | [AutoScalingGroupEstimatedMonthlySavings](shapes-1.md#autoscalinggroupestimatedmonthlysavings) | no |  | An object that describes the estimated monthly savings possible by adopting Compute Optimizer’s Auto Scaling group recommendations. This is based on the Savings Plans and Reserved Instances pricing discounts. |

### CpuVendorArchitecture

- Kind: enum

| Value | Description |
|---|---|
| `AWS_ARM64` |  |
| `CURRENT` |  |

### Currency

- Kind: enum

| Value | Description |
|---|---|
| `USD` |  |
| `CNY` |  |

### CurrentPerformanceRisk

- Kind: enum

| Value | Description |
|---|---|
| `VeryLow` |  |
| `Low` |  |
| `Medium` |  |
| `High` |  |

### CurrentPerformanceRiskRatings

- Kind: structure
- Describes the performance risk ratings for a given resource type.<br>Resources with a `high` or `medium` rating are at risk of not meeting the performance needs of their workloads, while resources with a `low` rating are performing well in their workloads.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `high` | long | no | model default `0` | A count of the applicable resource types with a high performance risk rating. |
| `medium` | long | no | model default `0` | A count of the applicable resource types with a medium performance risk rating. |
| `low` | long | no | model default `0` | A count of the applicable resource types with a low performance risk rating. |
| `veryLow` | long | no | model default `0` | A count of the applicable resource types with a very low performance risk rating. |

### CustomizableMetricHeadroom

- Kind: enum

| Value | Description |
|---|---|
| `PERCENT_30` |  |
| `PERCENT_20` |  |
| `PERCENT_10` |  |
| `PERCENT_0` |  |

### CustomizableMetricName

- Kind: enum

| Value | Description |
|---|---|
| `CpuUtilization` |  |
| `MemoryUtilization` |  |

### CustomizableMetricParameters

- Kind: structure
- Defines the various metric parameters that can be customized, such as threshold and headroom.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `threshold` | [CustomizableMetricThreshold](shapes-1.md#customizablemetricthreshold) | no |  | The threshold value used for the specified metric parameter.<br>Note:<br>You can only specify the threshold value for CPU utilization. |
| `headroom` | [CustomizableMetricHeadroom](shapes-1.md#customizablemetricheadroom) | no |  | The headroom value in percentage used for the specified metric parameter.<br>The following lists the valid values for CPU and memory utilization.<br>- CPU utilization: `PERCENT_30 \| PERCENT_20 \| PERCENT_0`<br>- Memory utilization: `PERCENT_30 \| PERCENT_20 \| PERCENT_10` |

### CustomizableMetricThreshold

- Kind: enum

| Value | Description |
|---|---|
| `P90` |  |
| `P95` |  |
| `P99_5` |  |

### DBStorageConfiguration

- Kind: structure
- The configuration of the recommended RDS storage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `storageType` | string | no |  | The type of DB storage. |
| `allocatedStorage` | integer | no | model default `0` | The size of the DB storage in gigabytes (GB). |
| `iops` | integer | no |  | The provisioned IOPs of the DB storage. |
| `maxAllocatedStorage` | integer | no |  | The maximum limit in gibibytes (GiB) to which Amazon RDS can automatically scale the storage of the DB instance. |
| `storageThroughput` | integer | no |  | The storage throughput of the DB storage. |

### Dimension

- Kind: enum

| Value | Description |
|---|---|
| `SavingsValue` |  |
| `SavingsValueAfterDiscount` |  |

### EBSEstimatedMonthlySavings

- Kind: structure
- An object that describes the estimated monthly savings possible by adopting Compute Optimizer’s Amazon EBS volume recommendations. This includes any applicable discounts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `currency` | [Currency](shapes-1.md#currency) | no |  | The currency of the estimated monthly savings. |
| `value` | double | no | model default `0` | The value of the estimated monthly savings. |

### EBSFilter

- Kind: structure
- Describes a filter that returns a more specific list of Amazon Elastic Block Store (Amazon EBS) volume recommendations. Use this filter with the GetEBSVolumeRecommendations action.<br>You can use `LambdaFunctionRecommendationFilter` with the GetLambdaFunctionRecommendations action, `JobFilter` with the DescribeRecommendationExportJobs action, and `Filter` with the GetAutoScalingGroupRecommendations and GetEC2InstanceRecommendations actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [EBSFilterName](shapes-1.md#ebsfiltername) | no |  | The name of the filter.<br>Specify `Finding` to return recommendations with a specific finding classification (for example, `NotOptimized`).<br>You can filter your Amazon EBS volume recommendations by `tag:key` and `tag-key` tags.<br>A `tag:key` is a key and value combination of a tag assigned to your Amazon EBS volume recommendations. Use the tag key in the filter name and the tag value as the filter value. For example, to find all Amazon EBS volume recommendations that have a tag with the key of `Owner` and the value of `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>A `tag-key` is the key of a tag assigned to your Amazon EBS volume recommendations. Use this filter to find all of your Amazon EBS volume recommendations that have a tag with a specific key. This doesn’t consider the tag value. For example, you can find your Amazon EBS volume recommendations with a tag key value of `Owner` or without any tag keys assigned. |
| `values` | list<string> | no |  | The value of the filter.<br>The valid values are `Optimized`, or `NotOptimized`. |

### EBSFilterName

- Kind: enum

| Value | Description |
|---|---|
| `Finding` |  |

### EBSFinding

- Kind: enum

| Value | Description |
|---|---|
| `Optimized` |  |
| `NotOptimized` |  |

### EBSMetricName

- Kind: enum

| Value | Description |
|---|---|
| `VolumeReadOpsPerSecond` |  |
| `VolumeWriteOpsPerSecond` |  |
| `VolumeReadBytesPerSecond` |  |
| `VolumeWriteBytesPerSecond` |  |
| `VolumeIOPSExceeded` |  |
| `VolumeThroughputExceeded` |  |
| `VolumeConsumedBytes` |  |

### EBSSavingsEstimationMode

- Kind: structure
- Describes the savings estimation mode used for calculating savings opportunity for Amazon EBS volumes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | [EBSSavingsEstimationModeSource](shapes-1.md#ebssavingsestimationmodesource) | no |  | Describes the source for calculating the savings opportunity for Amazon EBS volumes. |

### EBSSavingsEstimationModeSource

- Kind: enum

| Value | Description |
|---|---|
| `PublicPricing` |  |
| `CostExplorerRightsizing` |  |
| `CostOptimizationHub` |  |

### EBSSavingsOpportunityAfterDiscounts

- Kind: structure
- Describes the savings opportunity for Amazon EBS volume recommendations after applying specific discounts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `savingsOpportunityPercentage` | double | no | model default `0` | The estimated monthly savings possible as a percentage of monthly cost after applying the specific discounts. This saving can be achieved by adopting Compute Optimizer’s Amazon EBS volume recommendations. |
| `estimatedMonthlySavings` | [EBSEstimatedMonthlySavings](shapes-1.md#ebsestimatedmonthlysavings) | no |  | The estimated monthly savings possible as a percentage of monthly cost by adopting Compute Optimizer’s Amazon EBS volume recommendations. This saving includes any applicable discounts. |

### ECSEstimatedMonthlySavings

- Kind: structure
- Describes the estimated monthly savings possible for Amazon ECS services by adopting Compute Optimizer recommendations. This is based on Amazon ECS service pricing after applying Savings Plans discounts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `currency` | [Currency](shapes-1.md#currency) | no |  | The currency of the estimated monthly savings. |
| `value` | double | no | model default `0` | The value of the estimated monthly savings for Amazon ECS services. |

### ECSSavingsEstimationMode

- Kind: structure
- Describes the savings estimation mode used for calculating savings opportunity for Amazon ECS services.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | [ECSSavingsEstimationModeSource](shapes-1.md#ecssavingsestimationmodesource) | no |  | Describes the source for calculating the savings opportunity for Amazon ECS services. |

### ECSSavingsEstimationModeSource

- Kind: enum

| Value | Description |
|---|---|
| `PublicPricing` |  |
| `CostExplorerRightsizing` |  |
| `CostOptimizationHub` |  |

### ECSSavingsOpportunityAfterDiscounts

- Kind: structure
- Describes the savings opportunity for Amazon ECS service recommendations after applying Savings Plans discounts.<br>Savings opportunity represents the estimated monthly savings after applying Savings Plans discounts. You can achieve this by implementing a given Compute Optimizer recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `savingsOpportunityPercentage` | double | no | model default `0` | The estimated monthly savings possible as a percentage of monthly cost by adopting Compute Optimizer’s Amazon ECS service recommendations. This includes any applicable Savings Plans discounts. |
| `estimatedMonthlySavings` | [ECSEstimatedMonthlySavings](shapes-1.md#ecsestimatedmonthlysavings) | no |  | The estimated monthly savings possible by adopting Compute Optimizer’s Amazon ECS service recommendations. This includes any applicable Savings Plans discounts. |

### ECSServiceLaunchType

- Kind: enum

| Value | Description |
|---|---|
| `EC2` |  |
| `Fargate` |  |

### ECSServiceMetricName

- Kind: enum

| Value | Description |
|---|---|
| `Cpu` |  |
| `Memory` |  |

### ECSServiceMetricStatistic

- Kind: enum

| Value | Description |
|---|---|
| `Maximum` |  |
| `Average` |  |

### ECSServiceProjectedMetric

- Kind: structure
- Describes the projected metrics of an Amazon ECS service recommendation option.<br>To determine the performance difference between your current Amazon ECS service and the recommended option, compare the metric data of your service against its projected metric data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [ECSServiceMetricName](shapes-1.md#ecsservicemetricname) | no |  | The name of the projected metric.<br>The following metrics are available:<br>- `Cpu` — The percentage of allocated compute units that are currently in use on the service tasks.<br>- `Memory` — The percentage of memory that's currently in use on the service tasks. |
| `timestamps` | list<timestamp> | no |  | The timestamps of the projected metric. |
| `upperBoundValues` | list<double> | no |  | The upper bound values for the projected metric. |
| `lowerBoundValues` | list<double> | no |  | The lower bound values for the projected metric. |

### ECSServiceProjectedUtilizationMetric

- Kind: structure
- Describes the projected utilization metrics of an Amazon ECS service recommendation option.<br>To determine the performance difference between your current Amazon ECS service and the recommended option, compare the utilization metric data of your service against its projected utilization metric data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [ECSServiceMetricName](shapes-1.md#ecsservicemetricname) | no |  | The name of the projected utilization metric.<br>The following utilization metrics are available:<br>- `Cpu` — The percentage of allocated compute units that are currently in use on the service tasks.<br>- `Memory` — The percentage of memory that's currently in use on the service tasks. |
| `statistic` | [ECSServiceMetricStatistic](shapes-1.md#ecsservicemetricstatistic) | no |  | The statistic of the projected utilization metric.<br>The Compute Optimizer API, Command Line Interface (CLI), and SDKs return utilization metrics using only the `Maximum` statistic, which is the highest value observed during the specified period.<br>The Compute Optimizer console displays graphs for some utilization metrics using the `Average` statistic, which is the value of `Sum` / `SampleCount` during the specified period. For more information, see [Viewing resource recommendations](https://docs.aws.amazon.com/compute-optimizer/latest/ug/viewing-recommendations.html) in the Compute Optimizer User Guide. You can also get averaged utilization metric data for your resources using Amazon CloudWatch. For more information, see the [Amazon CloudWatch User Guide](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html). |
| `lowerBoundValue` | double | no | model default `0` | The lower bound values for the projected utilization metrics. |
| `upperBoundValue` | double | no | model default `0` | The upper bound values for the projected utilization metrics. |

### ECSServiceRecommendationFilter

- Kind: structure
- Describes a filter that returns a more specific list of Amazon ECS service recommendations. Use this filter with the GetECSServiceRecommendations action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [ECSServiceRecommendationFilterName](shapes-1.md#ecsservicerecommendationfiltername) | no |  | The name of the filter.<br>Specify `Finding` to return recommendations with a specific finding classification.<br>Specify `FindingReasonCode` to return recommendations with a specific finding reason code.<br>You can filter your Amazon ECS service recommendations by `tag:key` and `tag-key` tags.<br>A `tag:key` is a key and value combination of a tag assigned to your Amazon ECS service recommendations. Use the tag key in the filter name and the tag value as the filter value. For example, to find all Amazon ECS service recommendations that have a tag with the key of `Owner` and the value of `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>A `tag-key` is the key of a tag assigned to your Amazon ECS service recommendations. Use this filter to find all of your Amazon ECS service recommendations that have a tag with a specific key. This doesn’t consider the tag value. For example, you can find your Amazon ECS service recommendations with a tag key value of `Owner` or without any tag keys assigned. |
| `values` | list<string> | no |  | The value of the filter.<br>The valid values for this parameter are as follows:<br>- If you specify the `name` parameter as `Finding`, specify `Optimized`, `Underprovisioned`, or `Overprovisioned`.<br>- If you specify the `name` parameter as `FindingReasonCode`, specify `CPUUnderprovisioned`, `CPUOverprovisioned`, `MemoryUnderprovisioned`, or `MemoryOverprovisioned`. |

### ECSServiceRecommendationFilterName

- Kind: enum

| Value | Description |
|---|---|
| `Finding` |  |
| `FindingReasonCode` |  |

### ECSServiceRecommendationFinding

- Kind: enum

| Value | Description |
|---|---|
| `Optimized` |  |
| `Underprovisioned` |  |
| `Overprovisioned` |  |

### ECSServiceRecommendationFindingReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `MemoryOverprovisioned` |  |
| `MemoryUnderprovisioned` |  |
| `CPUOverprovisioned` |  |
| `CPUUnderprovisioned` |  |

### ECSServiceRecommendedOptionProjectedMetric

- Kind: structure
- Describes the projected metrics of an Amazon ECS service recommendation option.<br>To determine the performance difference between your current Amazon ECS service and the recommended option, compare the metric data of your service against its projected metric data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recommendedCpuUnits` | integer | no | model default `0` | The recommended CPU size for the Amazon ECS service. |
| `recommendedMemorySize` | integer | no | model default `0` | The recommended memory size for the Amazon ECS service. |
| `projectedMetrics` | list<[ECSServiceProjectedMetric](shapes-1.md#ecsserviceprojectedmetric)> | no |  | An array of objects that describe the projected metric. |

### ECSServiceUtilizationMetric

- Kind: structure
- Describes the utilization metric of an Amazon ECS service.<br>To determine the performance difference between your current Amazon ECS service and the recommended option, compare the utilization metric data of your service against its projected utilization metric data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [ECSServiceMetricName](shapes-1.md#ecsservicemetricname) | no |  | The name of the utilization metric.<br>The following utilization metrics are available:<br>- `Cpu` — The amount of CPU capacity that's used in the service.<br>- `Memory` — The amount of memory that's used in the service. |
| `statistic` | [ECSServiceMetricStatistic](shapes-1.md#ecsservicemetricstatistic) | no |  | The statistic of the utilization metric.<br>The Compute Optimizer API, Command Line Interface (CLI), and SDKs return utilization metrics using only the `Maximum` statistic, which is the highest value observed during the specified period.<br>The Compute Optimizer console displays graphs for some utilization metrics using the `Average` statistic, which is the value of `Sum` / `SampleCount` during the specified period. For more information, see [Viewing resource recommendations](https://docs.aws.amazon.com/compute-optimizer/latest/ug/viewing-recommendations.html) in the Compute Optimizer User Guide. You can also get averaged utilization metric data for your resources using Amazon CloudWatch. For more information, see the [Amazon CloudWatch User Guide](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html). |
| `value` | double | no | model default `0` | The value of the utilization metric. |

### EnhancedInfrastructureMetrics

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `Inactive` |  |

### EnrollmentFilter

- Kind: structure
- Describes a filter that returns a more specific list of account enrollment statuses. Use this filter with the GetEnrollmentStatusesForOrganization action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [EnrollmentFilterName](shapes-1.md#enrollmentfiltername) | no |  | The name of the filter.<br>Specify `Status` to return accounts with a specific enrollment status (for example, `Active`). |
| `values` | list<string> | no |  | The value of the filter.<br>The valid values are `Active`, `Inactive`, `Pending`, and `Failed`. |

### EnrollmentFilterName

- Kind: enum

| Value | Description |
|---|---|
| `Status` |  |

### EstimatedMonthlySavings

- Kind: structure
- Describes the estimated monthly savings amount possible, based on On-Demand instance pricing, by adopting Compute Optimizer recommendations for a given resource.<br>For more information, see [Estimated monthly savings and savings opportunities](https://docs.aws.amazon.com/compute-optimizer/latest/ug/view-ec2-recommendations.html#ec2-savings-calculation) in the Compute Optimizer User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `currency` | [Currency](shapes-1.md#currency) | no |  | The currency of the estimated monthly savings. |
| `value` | double | no | model default `0` | The value of the estimated monthly savings. |

### ExportableAutoScalingGroupField

- Kind: enum

| Value | Description |
|---|---|
| `AccountId` |  |
| `AutoScalingGroupArn` |  |
| `AutoScalingGroupName` |  |
| `Finding` |  |
| `UtilizationMetricsCpuMaximum` |  |
| `UtilizationMetricsMemoryMaximum` |  |
| `UtilizationMetricsEbsReadOpsPerSecondMaximum` |  |
| `UtilizationMetricsEbsWriteOpsPerSecondMaximum` |  |
| `UtilizationMetricsEbsReadBytesPerSecondMaximum` |  |
| `UtilizationMetricsEbsWriteBytesPerSecondMaximum` |  |
| `UtilizationMetricsDiskReadOpsPerSecondMaximum` |  |
| `UtilizationMetricsDiskWriteOpsPerSecondMaximum` |  |
| `UtilizationMetricsDiskReadBytesPerSecondMaximum` |  |
| `UtilizationMetricsDiskWriteBytesPerSecondMaximum` |  |
| `UtilizationMetricsNetworkInBytesPerSecondMaximum` |  |
| `UtilizationMetricsNetworkOutBytesPerSecondMaximum` |  |
| `UtilizationMetricsNetworkPacketsInPerSecondMaximum` |  |
| `UtilizationMetricsNetworkPacketsOutPerSecondMaximum` |  |
| `LookbackPeriodInDays` |  |
| `CurrentConfigurationInstanceType` |  |
| `CurrentConfigurationDesiredCapacity` |  |
| `CurrentConfigurationMinSize` |  |
| `CurrentConfigurationMaxSize` |  |
| `CurrentConfigurationAllocationStrategy` |  |
| `CurrentConfigurationMixedInstanceTypes` |  |
| `CurrentConfigurationType` |  |
| `CurrentOnDemandPrice` |  |
| `CurrentStandardOneYearNoUpfrontReservedPrice` |  |
| `CurrentStandardThreeYearNoUpfrontReservedPrice` |  |
| `CurrentVCpus` |  |
| `CurrentMemory` |  |
| `CurrentStorage` |  |
| `CurrentNetwork` |  |
| `RecommendationOptionsConfigurationInstanceType` |  |
| `RecommendationOptionsConfigurationDesiredCapacity` |  |
| `RecommendationOptionsConfigurationMinSize` |  |
| `RecommendationOptionsConfigurationMaxSize` |  |
| `RecommendationOptionsConfigurationEstimatedInstanceHourReductionPercentage` |  |
| `RecommendationOptionsConfigurationAllocationStrategy` |  |
| `RecommendationOptionsConfigurationMixedInstanceTypes` |  |
| `RecommendationOptionsConfigurationType` |  |
| `RecommendationOptionsProjectedUtilizationMetricsCpuMaximum` |  |
| `RecommendationOptionsProjectedUtilizationMetricsMemoryMaximum` |  |
| `RecommendationOptionsPerformanceRisk` |  |
| `RecommendationOptionsOnDemandPrice` |  |
| `RecommendationOptionsStandardOneYearNoUpfrontReservedPrice` |  |
| `RecommendationOptionsStandardThreeYearNoUpfrontReservedPrice` |  |
| `RecommendationOptionsVcpus` |  |
| `RecommendationOptionsMemory` |  |
| `RecommendationOptionsStorage` |  |
| `RecommendationOptionsNetwork` |  |
| `LastRefreshTimestamp` |  |
| `CurrentPerformanceRisk` |  |
| `RecommendationOptionsSavingsOpportunityPercentage` |  |
| `RecommendationOptionsEstimatedMonthlySavingsCurrency` |  |
| `RecommendationOptionsEstimatedMonthlySavingsValue` |  |
| `EffectiveRecommendationPreferencesCpuVendorArchitectures` |  |
| `EffectiveRecommendationPreferencesEnhancedInfrastructureMetrics` |  |
| `EffectiveRecommendationPreferencesInferredWorkloadTypes` |  |
| `EffectiveRecommendationPreferencesPreferredResources` |  |
| `EffectiveRecommendationPreferencesLookBackPeriod` |  |
| `InferredWorkloadTypes` |  |
| `RecommendationOptionsMigrationEffort` |  |
| `CurrentInstanceGpuInfo` |  |
| `RecommendationOptionsInstanceGpuInfo` |  |
| `UtilizationMetricsGpuPercentageMaximum` |  |
| `UtilizationMetricsGpuMemoryPercentageMaximum` |  |
| `RecommendationOptionsProjectedUtilizationMetricsGpuPercentageMaximum` |  |
| `RecommendationOptionsProjectedUtilizationMetricsGpuMemoryPercentageMaximum` |  |
| `EffectiveRecommendationPreferencesSavingsEstimationMode` |  |
| `RecommendationOptionsSavingsOpportunityAfterDiscountsPercentage` |  |
| `RecommendationOptionsEstimatedMonthlySavingsCurrencyAfterDiscounts` |  |
| `RecommendationOptionsEstimatedMonthlySavingsValueAfterDiscounts` |  |

### ExportableECSServiceField

- Kind: enum

| Value | Description |
|---|---|
| `AccountId` |  |
| `ServiceArn` |  |
| `LookbackPeriodInDays` |  |
| `LastRefreshTimestamp` |  |
| `LaunchType` |  |
| `CurrentPerformanceRisk` |  |
| `CurrentServiceConfigurationMemory` |  |
| `CurrentServiceConfigurationCpu` |  |
| `CurrentServiceConfigurationTaskDefinitionArn` |  |
| `CurrentServiceConfigurationAutoScalingConfiguration` |  |
| `CurrentServiceContainerConfigurations` |  |
| `UtilizationMetricsCpuMaximum` |  |
| `UtilizationMetricsMemoryMaximum` |  |
| `Finding` |  |
| `FindingReasonCodes` |  |
| `RecommendationOptionsMemory` |  |
| `RecommendationOptionsCpu` |  |
| `RecommendationOptionsSavingsOpportunityPercentage` |  |
| `RecommendationOptionsEstimatedMonthlySavingsCurrency` |  |
| `RecommendationOptionsEstimatedMonthlySavingsValue` |  |
| `RecommendationOptionsContainerRecommendations` |  |
| `RecommendationOptionsProjectedUtilizationMetricsCpuMaximum` |  |
| `RecommendationOptionsProjectedUtilizationMetricsMemoryMaximum` |  |
| `Tags` |  |
| `EffectiveRecommendationPreferencesSavingsEstimationMode` |  |
| `RecommendationOptionsSavingsOpportunityAfterDiscountsPercentage` |  |
| `RecommendationOptionsEstimatedMonthlySavingsCurrencyAfterDiscounts` |  |
| `RecommendationOptionsEstimatedMonthlySavingsValueAfterDiscounts` |  |
| `EffectiveRecommendationPreferencesLookBackPeriod` |  |

### ExportableIdleField

- Kind: enum

| Value | Description |
|---|---|
| `AccountId` |  |
| `ResourceArn` |  |
| `ResourceId` |  |
| `ResourceType` |  |
| `LastRefreshTimestamp` |  |
| `LookbackPeriodInDays` |  |
| `SavingsOpportunity` |  |
| `SavingsOpportunityAfterDiscount` |  |
| `UtilizationMetricsCpuMaximum` |  |
| `UtilizationMetricsMemoryMaximum` |  |
| `UtilizationMetricsNetworkOutBytesPerSecondMaximum` |  |
| `UtilizationMetricsNetworkInBytesPerSecondMaximum` |  |
| `UtilizationMetricsDatabaseConnectionsMaximum` |  |
| `UtilizationMetricsEBSVolumeReadIOPSMaximum` |  |
| `UtilizationMetricsEBSVolumeWriteIOPSMaximum` |  |
| `UtilizationMetricsVolumeReadOpsPerSecondMaximum` |  |
| `UtilizationMetricsVolumeWriteOpsPerSecondMaximum` |  |
| `UtilizationMetricsActiveConnectionCountMaximum` |  |
| `UtilizationMetricsPacketsInFromSourceMaximum` |  |
| `UtilizationMetricsPacketsInFromDestinationMaximum` |  |
| `UtilizationMetricsConsumedReadCapacityUnitsSum` |  |
| `UtilizationMetricsConsumedWriteCapacityUnitsSum` |  |
| `UtilizationMetricsNewConnectionsSum` |  |
| `UtilizationMetricsEngineCPUUtilizationMaximum` |  |
| `UtilizationMetricsCacheHitsSum` |  |
| `UtilizationMetricsCacheMissesSum` |  |
| `UtilizationMetricsKeyspaceHitsSum` |  |
| `UtilizationMetricsKeyspaceMissesSum` |  |
| `UtilizationMetricsIsIdleMinimum` |  |
| `UtilizationMetricsUserConnectedSum` |  |
| `UtilizationMetricsInvocationsSum` |  |
| `UtilizationMetricsGetTypeCmdsSum` |  |
| `UtilizationMetricsSetTypeCmdsSum` |  |
| `UtilizationMetricsElastiCacheProcessingUnitsSum` |  |
| `UtilizationMetricsCurrConnectionsSum` |  |
| `UtilizationMetricsDatabaseConnectionsSum` |  |
| `Finding` |  |
| `FindingDescription` |  |
| `Tags` |  |
| `UtilizationMetricsVolumeConsumedBytesMaximum` |  |

### ExportableInstanceField

- Kind: enum

| Value | Description |
|---|---|
| `AccountId` |  |
| `InstanceArn` |  |
| `InstanceName` |  |
| `Finding` |  |
| `FindingReasonCodes` |  |
| `LookbackPeriodInDays` |  |
| `CurrentInstanceType` |  |
| `UtilizationMetricsCpuMaximum` |  |
| `UtilizationMetricsMemoryMaximum` |  |
| `UtilizationMetricsEbsReadOpsPerSecondMaximum` |  |
| `UtilizationMetricsEbsWriteOpsPerSecondMaximum` |  |
| `UtilizationMetricsEbsReadBytesPerSecondMaximum` |  |
| `UtilizationMetricsEbsWriteBytesPerSecondMaximum` |  |
| `UtilizationMetricsDiskReadOpsPerSecondMaximum` |  |
| `UtilizationMetricsDiskWriteOpsPerSecondMaximum` |  |
| `UtilizationMetricsDiskReadBytesPerSecondMaximum` |  |
| `UtilizationMetricsDiskWriteBytesPerSecondMaximum` |  |
| `UtilizationMetricsNetworkInBytesPerSecondMaximum` |  |
| `UtilizationMetricsNetworkOutBytesPerSecondMaximum` |  |
| `UtilizationMetricsNetworkPacketsInPerSecondMaximum` |  |
| `UtilizationMetricsNetworkPacketsOutPerSecondMaximum` |  |
| `CurrentOnDemandPrice` |  |
| `CurrentStandardOneYearNoUpfrontReservedPrice` |  |
| `CurrentStandardThreeYearNoUpfrontReservedPrice` |  |
| `CurrentVCpus` |  |
| `CurrentMemory` |  |
| `CurrentStorage` |  |
| `CurrentNetwork` |  |
| `RecommendationOptionsInstanceType` |  |
| `RecommendationOptionsProjectedUtilizationMetricsCpuMaximum` |  |
| `RecommendationOptionsProjectedUtilizationMetricsMemoryMaximum` |  |
| `RecommendationOptionsPlatformDifferences` |  |
| `RecommendationOptionsPerformanceRisk` |  |
| `RecommendationOptionsVcpus` |  |
| `RecommendationOptionsMemory` |  |
| `RecommendationOptionsStorage` |  |
| `RecommendationOptionsNetwork` |  |
| `RecommendationOptionsOnDemandPrice` |  |
| `RecommendationOptionsStandardOneYearNoUpfrontReservedPrice` |  |
| `RecommendationOptionsStandardThreeYearNoUpfrontReservedPrice` |  |
| `RecommendationsSourcesRecommendationSourceArn` |  |
| `RecommendationsSourcesRecommendationSourceType` |  |
| `LastRefreshTimestamp` |  |
| `CurrentPerformanceRisk` |  |
| `RecommendationOptionsSavingsOpportunityPercentage` |  |
| `RecommendationOptionsEstimatedMonthlySavingsCurrency` |  |
| `RecommendationOptionsEstimatedMonthlySavingsValue` |  |
| `EffectiveRecommendationPreferencesCpuVendorArchitectures` |  |
| `EffectiveRecommendationPreferencesEnhancedInfrastructureMetrics` |  |
| `EffectiveRecommendationPreferencesInferredWorkloadTypes` |  |
| `InferredWorkloadTypes` |  |
| `RecommendationOptionsMigrationEffort` |  |
| `EffectiveRecommendationPreferencesExternalMetricsSource` |  |
| `Tags` |  |
| `InstanceState` |  |
| `ExternalMetricStatusCode` |  |
| `ExternalMetricStatusReason` |  |
| `CurrentInstanceGpuInfo` |  |
| `RecommendationOptionsInstanceGpuInfo` |  |
| `UtilizationMetricsGpuPercentageMaximum` |  |
| `UtilizationMetricsGpuMemoryPercentageMaximum` |  |
| `RecommendationOptionsProjectedUtilizationMetricsGpuPercentageMaximum` |  |
| `RecommendationOptionsProjectedUtilizationMetricsGpuMemoryPercentageMaximum` |  |
| `Idle` |  |
| `EffectiveRecommendationPreferencesPreferredResources` |  |
| `EffectiveRecommendationPreferencesLookBackPeriod` |  |
| `EffectiveRecommendationPreferencesUtilizationPreferences` |  |
| `EffectiveRecommendationPreferencesSavingsEstimationMode` |  |
| `RecommendationOptionsSavingsOpportunityAfterDiscountsPercentage` |  |
| `RecommendationOptionsEstimatedMonthlySavingsCurrencyAfterDiscounts` |  |
| `RecommendationOptionsEstimatedMonthlySavingsValueAfterDiscounts` |  |

### ExportableLambdaFunctionField

- Kind: enum

| Value | Description |
|---|---|
| `AccountId` |  |
| `FunctionArn` |  |
| `FunctionVersion` |  |
| `Finding` |  |
| `FindingReasonCodes` |  |
| `NumberOfInvocations` |  |
| `UtilizationMetricsDurationMaximum` |  |
| `UtilizationMetricsDurationAverage` |  |
| `UtilizationMetricsMemoryMaximum` |  |
| `UtilizationMetricsMemoryAverage` |  |
| `LookbackPeriodInDays` |  |
| `CurrentConfigurationMemorySize` |  |
| `CurrentConfigurationTimeout` |  |
| `CurrentCostTotal` |  |
| `CurrentCostAverage` |  |
| `RecommendationOptionsConfigurationMemorySize` |  |
| `RecommendationOptionsCostLow` |  |
| `RecommendationOptionsCostHigh` |  |
| `RecommendationOptionsProjectedUtilizationMetricsDurationLowerBound` |  |
| `RecommendationOptionsProjectedUtilizationMetricsDurationUpperBound` |  |
| `RecommendationOptionsProjectedUtilizationMetricsDurationExpected` |  |
| `LastRefreshTimestamp` |  |
| `CurrentPerformanceRisk` |  |
| `RecommendationOptionsSavingsOpportunityPercentage` |  |
| `RecommendationOptionsEstimatedMonthlySavingsCurrency` |  |
| `RecommendationOptionsEstimatedMonthlySavingsValue` |  |
| `Tags` |  |
| `EffectiveRecommendationPreferencesSavingsEstimationMode` |  |
| `RecommendationOptionsSavingsOpportunityAfterDiscountsPercentage` |  |
| `RecommendationOptionsEstimatedMonthlySavingsCurrencyAfterDiscounts` |  |
| `RecommendationOptionsEstimatedMonthlySavingsValueAfterDiscounts` |  |

### ExportableLicenseField

- Kind: enum

| Value | Description |
|---|---|
| `AccountId` |  |
| `ResourceArn` |  |
| `LookbackPeriodInDays` |  |
| `LastRefreshTimestamp` |  |
| `Finding` |  |
| `FindingReasonCodes` |  |
| `CurrentLicenseConfigurationNumberOfCores` |  |
| `CurrentLicenseConfigurationInstanceType` |  |
| `CurrentLicenseConfigurationOperatingSystem` |  |
| `CurrentLicenseConfigurationLicenseName` |  |
| `CurrentLicenseConfigurationLicenseEdition` |  |
| `CurrentLicenseConfigurationLicenseModel` |  |
| `CurrentLicenseConfigurationLicenseVersion` |  |
| `CurrentLicenseConfigurationMetricsSource` |  |
| `RecommendationOptionsOperatingSystem` |  |
| `RecommendationOptionsLicenseEdition` |  |
| `RecommendationOptionsLicenseModel` |  |
| `RecommendationOptionsSavingsOpportunityPercentage` |  |
| `RecommendationOptionsEstimatedMonthlySavingsCurrency` |  |
| `RecommendationOptionsEstimatedMonthlySavingsValue` |  |
| `Tags` |  |

### ExportableRDSDBField

- Kind: enum

| Value | Description |
|---|---|
| `ResourceArn` |  |
| `AccountId` |  |
| `Engine` |  |
| `EngineVersion` |  |
| `Idle` |  |
| `MultiAZDBInstance` |  |
| `ClusterWriter` |  |
| `CurrentDBInstanceClass` |  |
| `CurrentStorageConfigurationStorageType` |  |
| `CurrentStorageConfigurationAllocatedStorage` |  |
| `CurrentStorageConfigurationMaxAllocatedStorage` |  |
| `CurrentStorageConfigurationIOPS` |  |
| `CurrentStorageConfigurationStorageThroughput` |  |
| `CurrentStorageEstimatedMonthlyVolumeIOPsCostVariation` |  |
| `CurrentInstanceOnDemandHourlyPrice` |  |
| `CurrentStorageOnDemandMonthlyPrice` |  |
| `LookbackPeriodInDays` |  |
| `CurrentStorageEstimatedClusterInstanceOnDemandMonthlyCost` |  |
| `CurrentStorageEstimatedClusterStorageOnDemandMonthlyCost` |  |
| `CurrentStorageEstimatedClusterStorageIOOnDemandMonthlyCost` |  |
| `CurrentInstancePerformanceRisk` |  |
| `UtilizationMetricsCpuMaximum` |  |
| `UtilizationMetricsMemoryMaximum` |  |
| `UtilizationMetricsEBSVolumeStorageSpaceUtilizationMaximum` |  |
| `UtilizationMetricsNetworkReceiveThroughputMaximum` |  |
| `UtilizationMetricsNetworkTransmitThroughputMaximum` |  |
| `UtilizationMetricsEBSVolumeReadIOPSMaximum` |  |
| `UtilizationMetricsEBSVolumeWriteIOPSMaximum` |  |
| `UtilizationMetricsEBSVolumeReadThroughputMaximum` |  |
| `UtilizationMetricsEBSVolumeWriteThroughputMaximum` |  |
| `UtilizationMetricsDatabaseConnectionsMaximum` |  |
| `UtilizationMetricsStorageNetworkReceiveThroughputMaximum` |  |
| `UtilizationMetricsStorageNetworkTransmitThroughputMaximum` |  |
| `UtilizationMetricsAuroraMemoryHealthStateMaximum` |  |
| `UtilizationMetricsAuroraMemoryNumDeclinedSqlTotalMaximum` |  |
| `UtilizationMetricsAuroraMemoryNumKillConnTotalMaximum` |  |
| `UtilizationMetricsAuroraMemoryNumKillQueryTotalMaximum` |  |
| `UtilizationMetricsReadIOPSEphemeralStorageMaximum` |  |
| `UtilizationMetricsWriteIOPSEphemeralStorageMaximum` |  |
| `UtilizationMetricsVolumeBytesUsedAverage` |  |
| `UtilizationMetricsVolumeReadIOPsAverage` |  |
| `UtilizationMetricsVolumeWriteIOPsAverage` |  |
| `InstanceFinding` |  |
| `InstanceFindingReasonCodes` |  |
| `StorageFinding` |  |
| `StorageFindingReasonCodes` |  |
| `InstanceRecommendationOptionsDBInstanceClass` |  |
| `InstanceRecommendationOptionsRank` |  |
| `InstanceRecommendationOptionsPerformanceRisk` |  |
| `InstanceRecommendationOptionsProjectedUtilizationMetricsCpuMaximum` |  |
| `StorageRecommendationOptionsStorageType` |  |
| `StorageRecommendationOptionsAllocatedStorage` |  |
| `StorageRecommendationOptionsMaxAllocatedStorage` |  |
| `StorageRecommendationOptionsIOPS` |  |
| `StorageRecommendationOptionsStorageThroughput` |  |
| `StorageRecommendationOptionsRank` |  |
| `StorageRecommendationOptionsEstimatedMonthlyVolumeIOPsCostVariation` |  |
| `InstanceRecommendationOptionsInstanceOnDemandHourlyPrice` |  |
| `InstanceRecommendationOptionsSavingsOpportunityPercentage` |  |
| `InstanceRecommendationOptionsEstimatedMonthlySavingsCurrency` |  |
| `InstanceRecommendationOptionsEstimatedMonthlySavingsValue` |  |
| `InstanceRecommendationOptionsSavingsOpportunityAfterDiscountsPercentage` |  |
| `InstanceRecommendationOptionsEstimatedMonthlySavingsCurrencyAfterDiscounts` |  |
| `InstanceRecommendationOptionsEstimatedMonthlySavingsValueAfterDiscounts` |  |
| `StorageRecommendationOptionsOnDemandMonthlyPrice` |  |
| `StorageRecommendationOptionsEstimatedClusterInstanceOnDemandMonthlyCost` |  |
| `StorageRecommendationOptionsEstimatedClusterStorageOnDemandMonthlyCost` |  |
| `StorageRecommendationOptionsEstimatedClusterStorageIOOnDemandMonthlyCost` |  |
| `StorageRecommendationOptionsSavingsOpportunityPercentage` |  |
| `StorageRecommendationOptionsEstimatedMonthlySavingsCurrency` |  |
| `StorageRecommendationOptionsEstimatedMonthlySavingsValue` |  |
| `StorageRecommendationOptionsSavingsOpportunityAfterDiscountsPercentage` |  |
| `StorageRecommendationOptionsEstimatedMonthlySavingsCurrencyAfterDiscounts` |  |
| `StorageRecommendationOptionsEstimatedMonthlySavingsValueAfterDiscounts` |  |
| `EffectiveRecommendationPreferencesCpuVendorArchitectures` |  |
| `EffectiveRecommendationPreferencesEnhancedInfrastructureMetrics` |  |
| `EffectiveRecommendationPreferencesLookBackPeriod` |  |
| `EffectiveRecommendationPreferencesSavingsEstimationMode` |  |
| `LastRefreshTimestamp` |  |
| `Tags` |  |
| `DBClusterIdentifier` |  |
| `PromotionTier` |  |

### ExportableVolumeField

- Kind: enum

| Value | Description |
|---|---|
| `AccountId` |  |
| `VolumeArn` |  |
| `Finding` |  |
| `UtilizationMetricsVolumeReadOpsPerSecondMaximum` |  |
| `UtilizationMetricsVolumeWriteOpsPerSecondMaximum` |  |
| `UtilizationMetricsVolumeReadBytesPerSecondMaximum` |  |
| `UtilizationMetricsVolumeWriteBytesPerSecondMaximum` |  |
| `UtilizationMetricsVolumeIOPSExceededMaximum` |  |
| `UtilizationMetricsVolumeThroughputExceededMaximum` |  |
| `LookbackPeriodInDays` |  |
| `CurrentConfigurationVolumeType` |  |
| `CurrentConfigurationVolumeBaselineIOPS` |  |
| `CurrentConfigurationVolumeBaselineThroughput` |  |
| `CurrentConfigurationVolumeBurstIOPS` |  |
| `CurrentConfigurationVolumeBurstThroughput` |  |
| `CurrentConfigurationVolumeSize` |  |
| `CurrentMonthlyPrice` |  |
| `RecommendationOptionsConfigurationVolumeType` |  |
| `RecommendationOptionsConfigurationVolumeBaselineIOPS` |  |
| `RecommendationOptionsConfigurationVolumeBaselineThroughput` |  |
| `RecommendationOptionsConfigurationVolumeBurstIOPS` |  |
| `RecommendationOptionsConfigurationVolumeBurstThroughput` |  |
| `RecommendationOptionsConfigurationVolumeSize` |  |
| `RecommendationOptionsMonthlyPrice` |  |
| `RecommendationOptionsPerformanceRisk` |  |
| `LastRefreshTimestamp` |  |
| `CurrentPerformanceRisk` |  |
| `RecommendationOptionsSavingsOpportunityPercentage` |  |
| `RecommendationOptionsEstimatedMonthlySavingsCurrency` |  |
| `RecommendationOptionsEstimatedMonthlySavingsValue` |  |
| `Tags` |  |
| `RootVolume` |  |
| `CurrentConfigurationRootVolume` |  |
| `EffectiveRecommendationPreferencesSavingsEstimationMode` |  |
| `RecommendationOptionsSavingsOpportunityAfterDiscountsPercentage` |  |
| `RecommendationOptionsEstimatedMonthlySavingsCurrencyAfterDiscounts` |  |
| `RecommendationOptionsEstimatedMonthlySavingsValueAfterDiscounts` |  |
| `EffectiveRecommendationPreferencesLookBackPeriod` |  |
| `UtilizationMetricsVolumeConsumedBytesMaximum` |  |

### ExternalMetricStatus

- Kind: structure
- Describes Compute Optimizer's integration status with your chosen external metric provider. For example, Datadog.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `statusCode` | [ExternalMetricStatusCode](shapes-1.md#externalmetricstatuscode) | no |  | The status code for Compute Optimizer's integration with an external metrics provider. |
| `statusReason` | string | no |  | The reason for Compute Optimizer's integration status with your external metric provider. |

### ExternalMetricStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `NO_EXTERNAL_METRIC_SET` |  |
| `INTEGRATION_SUCCESS` |  |
| `DATADOG_INTEGRATION_ERROR` |  |
| `DYNATRACE_INTEGRATION_ERROR` |  |
| `NEWRELIC_INTEGRATION_ERROR` |  |
| `INSTANA_INTEGRATION_ERROR` |  |
| `INSUFFICIENT_DATADOG_METRICS` |  |
| `INSUFFICIENT_DYNATRACE_METRICS` |  |
| `INSUFFICIENT_NEWRELIC_METRICS` |  |
| `INSUFFICIENT_INSTANA_METRICS` |  |

### ExternalMetricsPreference

- Kind: structure
- Describes the external metrics preferences for EC2 rightsizing recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | [ExternalMetricsSource](shapes-1.md#externalmetricssource) | no |  | Contains the source options for external metrics preferences. |

### ExternalMetricsSource

- Kind: enum

| Value | Description |
|---|---|
| `Datadog` |  |
| `Dynatrace` |  |
| `NewRelic` |  |
| `Instana` |  |

### FileFormat

- Kind: enum

| Value | Description |
|---|---|
| `Csv` |  |

### Filter

- Kind: structure
- Describes a filter that returns a more specific list of recommendations. Use this filter with the GetAutoScalingGroupRecommendations and GetEC2InstanceRecommendations actions.<br>You can use `EBSFilter` with the GetEBSVolumeRecommendations action, `LambdaFunctionRecommendationFilter` with the GetLambdaFunctionRecommendations action, and `JobFilter` with the DescribeRecommendationExportJobs action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [FilterName](shapes-1.md#filtername) | no |  | The name of the filter.<br>Specify `Finding` to return recommendations with a specific finding classification. For example, `Underprovisioned`.<br>Specify `RecommendationSourceType` to return recommendations of a specific resource type. For example, `Ec2Instance`.<br>Specify `FindingReasonCodes` to return recommendations with a specific finding reason code. For example, `CPUUnderprovisioned`.<br>Specify `InferredWorkloadTypes` to return recommendations of a specific inferred workload. For example, `Redis`.<br>You can filter your EC2 instance recommendations by `tag:key` and `tag-key` tags.<br>A `tag:key` is a key and value combination of a tag assigned to your recommendations. Use the tag key in the filter name and the tag value as the filter value. For example, to find all recommendations that have a tag with the key of `Owner` and the value of `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>A `tag-key` is the key of a tag assigned to your recommendations. Use this filter to find all of your recommendations that have a tag with a specific key. This doesn’t consider the tag value. For example, you can find your recommendations with a tag key value of `Owner` or without any tag keys assigned. |
| `values` | list<string> | no |  | The value of the filter.<br>The valid values for this parameter are as follows, depending on what you specify for the `name` parameter and the resource type that you wish to filter results for:<br>- Specify `Optimized` or `NotOptimized` if you specify the `name` parameter as `Finding` and you want to filter results for Auto Scaling groups.<br>- Specify `Underprovisioned`, `Overprovisioned`, or `Optimized` if you specify the `name` parameter as `Finding` and you want to filter results for EC2 instances.<br>- Specify `Ec2Instance` or `AutoScalingGroup` if you specify the `name` parameter as `RecommendationSourceType`.<br>- Specify one of the following options if you specify the `name` parameter as `FindingReasonCodes`:<br>- `CPUOverprovisioned` — The instance’s CPU configuration can be sized down while still meeting the performance requirements of your workload.<br>- `CPUUnderprovisioned` — The instance’s CPU configuration doesn't meet the performance requirements of your workload and there is an alternative instance type that provides better CPU performance.<br>- `MemoryOverprovisioned` — The instance’s memory configuration can be sized down while still meeting the performance requirements of your workload.<br>- `MemoryUnderprovisioned` — The instance’s memory configuration doesn't meet the performance requirements of your workload and there is an alternative instance type that provides better memory performance.<br>- `EBSThroughputOverprovisioned` — The instance’s EBS throughput configuration can be sized down while still meeting the performance requirements of your workload.<br>- `EBSThroughputUnderprovisioned` — The instance’s EBS throughput configuration doesn't meet the performance requirements of your workload and there is an alternative instance type that provides better EBS throughput performance.<br>- `EBSIOPSOverprovisioned` — The instance’s EBS IOPS configuration can be sized down while still meeting the performance requirements of your workload.<br>- `EBSIOPSUnderprovisioned` — The instance’s EBS IOPS configuration doesn't meet the performance requirements of your workload and there is an alternative instance type that provides better EBS IOPS performance.<br>- `NetworkBandwidthOverprovisioned` — The instance’s network bandwidth configuration can be sized down while still meeting the performance requirements of your workload.<br>- `NetworkBandwidthUnderprovisioned` — The instance’s network bandwidth configuration doesn't meet the performance requirements of your workload and there is an alternative instance type that provides better network bandwidth performance. This finding reason happens when the `NetworkIn` or `NetworkOut` performance of an instance is impacted.<br>- `NetworkPPSOverprovisioned` — The instance’s network PPS (packets per second) configuration can be sized down while still meeting the performance requirements of your workload.<br>- `NetworkPPSUnderprovisioned` — The instance’s network PPS (packets per second) configuration doesn't meet the performance requirements of your workload and there is an alternative instance type that provides better network PPS performance.<br>- `DiskIOPSOverprovisioned` — The instance’s disk IOPS configuration can be sized down while still meeting the performance requirements of your workload.<br>- `DiskIOPSUnderprovisioned` — The instance’s disk IOPS configuration doesn't meet the performance requirements of your workload and there is an alternative instance type that provides better disk IOPS performance.<br>- `DiskThroughputOverprovisioned` — The instance’s disk throughput configuration can be sized down while still meeting the performance requirements of your workload.<br>- `DiskThroughputUnderprovisioned` — The instance’s disk throughput configuration doesn't meet the performance requirements of your workload and there is an alternative instance type that provides better disk throughput performance. |

### FilterName

- Kind: enum

| Value | Description |
|---|---|
| `Finding` |  |
| `FindingReasonCodes` |  |
| `RecommendationSourceType` |  |
| `InferredWorkloadTypes` |  |

### Finding

- Kind: enum

| Value | Description |
|---|---|
| `Underprovisioned` |  |
| `Overprovisioned` |  |
| `Optimized` |  |
| `NotOptimized` |  |

### FindingReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `MemoryOverprovisioned` |  |
| `MemoryUnderprovisioned` |  |

### GetRecommendationError

- Kind: structure
- Describes an error experienced when getting recommendations.<br>For example, an error is returned if you request recommendations for an unsupported Auto Scaling group, or if you request recommendations for an instance of an unsupported instance family.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | no |  | The ID of the error. |
| `code` | string | no |  | The error code. |
| `message` | string | no |  | The message, or reason, for the error. |

### Gpu

- Kind: structure
- Describes the GPU accelerators for the instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `gpuCount` | integer | no | model default `0` | The number of GPUs for the instance type. |
| `gpuMemorySizeInMiB` | integer | no | model default `0` | The total size of the memory for the GPU accelerators for the instance type, in MiB. |

### GpuInfo

- Kind: structure
- Describes the GPU accelerator settings for the instance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `gpus` | list<[Gpu](shapes-1.md#gpu)> | no |  | Describes the GPU accelerators for the instance type. |

### Idle

- Kind: enum

| Value | Description |
|---|---|
| `True` |  |
| `False` |  |

### IdleDimension

- Kind: structure
- Describes the dimension of an idle resource utilization metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | no |  | The name of the dimension key. |
| `values` | list<string> | no |  | The value of the dimension. |

### IdleEstimatedMonthlySavings

- Kind: structure
- Describes the estimated monthly savings possible for idle resources by adopting Compute Optimizer recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `currency` | [Currency](shapes-1.md#currency) | no |  | The currency of the estimated monthly savings. |
| `value` | double | no | model default `0` | The value of the estimated monthly savings for Idle resources. |

### IdleFinding

- Kind: enum

| Value | Description |
|---|---|
| `Idle` |  |
| `Unattached` |  |
| `Unused` |  |

### IdleMetricName

- Kind: enum

| Value | Description |
|---|---|
| `CPU` |  |
| `Memory` |  |
| `NetworkOutBytesPerSecond` |  |
| `NetworkInBytesPerSecond` |  |
| `DatabaseConnections` |  |
| `EBSVolumeReadIOPS` |  |
| `EBSVolumeWriteIOPS` |  |
| `VolumeReadOpsPerSecond` |  |
| `VolumeWriteOpsPerSecond` |  |
| `ActiveConnectionCount` |  |
| `PacketsInFromSource` |  |
| `PacketsInFromDestination` |  |
| `ConsumedReadCapacityUnits` |  |
| `ConsumedWriteCapacityUnits` |  |
| `ConsumedChangeDataCaptureUnits` |  |
| `NewConnections` |  |
| `EngineCPUUtilization` |  |
| `CacheHits` |  |
| `CacheMisses` |  |
| `KeyspaceHits` |  |
| `KeyspaceMisses` |  |
| `IsIdle` |  |
| `UserConnected` |  |
| `Invocations` |  |
| `GetTypeCmds` |  |
| `SetTypeCmds` |  |
| `ElastiCacheProcessingUnits` |  |
| `CurrConnections` |  |
| `VolumeConsumedBytes` |  |

### IdleRecommendationError

- Kind: structure
- Returns of list of resources that doesn't have idle recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | no |  | The ID of the error. |
| `code` | string | no |  | The error code. |
| `message` | string | no |  | The error message. |
| `resourceType` | [IdleRecommendationResourceType](shapes-1.md#idlerecommendationresourcetype) | no |  | The type of resource associated with the error. |

### IdleRecommendationFilter

- Kind: structure
- Describes a filter that returns a more specific list of idle resource recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [IdleRecommendationFilterName](shapes-1.md#idlerecommendationfiltername) | no |  | The name of the filter.<br>Specify `Finding` to return recommendations with a specific finding classification.<br>You can filter your idle resource recommendations by `tag:key` and `tag-key` tags.<br>A `tag:key` is a key and value combination of a tag assigned to your idle resource recommendations. Use the tag key in the filter name and the tag value as the filter value. For example, to find all idle resource service recommendations that have a tag with the key of `Owner` and the value of `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>A `tag-key` is the key of a tag assigned to your idle resource recommendations. Use this filter to find all of your idle resource recommendations that have a tag with a specific key. This doesn’t consider the tag value. For example, you can find your idle resource service recommendations with a tag key value of `Owner` or without any tag keys assigned. |
| `values` | list<string> | no |  | The value of the filter. |

### IdleRecommendationFilterName

- Kind: enum

| Value | Description |
|---|---|
| `Finding` |  |
| `ResourceType` |  |

### IdleRecommendationResourceType

- Kind: enum

| Value | Description |
|---|---|
| `EC2Instance` |  |
| `AutoScalingGroup` |  |
| `EBSVolume` |  |
| `ECSService` |  |
| `RDSDBInstance` |  |
| `NatGateway` |  |
| `DynamoDBTable` |  |
| `ElastiCacheCluster` |  |
| `MemoryDBCluster` |  |
| `DocumentDBCluster` |  |
| `WorkSpaces` |  |
| `SageMakerEndpoint` |  |

### IdleSavingsOpportunity

- Kind: structure
- Describes the savings opportunity for idle resource recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `savingsOpportunityPercentage` | double | no | model default `0` | The estimated monthly savings possible as a percentage of monthly cost by adopting Compute Optimizer's idle resource recommendations. |
| `estimatedMonthlySavings` | [IdleEstimatedMonthlySavings](shapes-1.md#idleestimatedmonthlysavings) | no |  | The estimated monthly savings possible by adopting Compute Optimizer's idle resource recommendations. |

### IdleSavingsOpportunityAfterDiscounts

- Kind: structure
- Describes the savings opportunity for idle resource recommendations after applying discounts.<br>Savings opportunity represents the estimated monthly savings after applying discounts. You can achieve this by implementing a given Compute Optimizer recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `savingsOpportunityPercentage` | double | no | model default `0` | The estimated monthly savings possible as a percentage of monthly cost by adopting Compute Optimizer's idle resource recommendations. This includes any applicable discounts. |
| `estimatedMonthlySavings` | [IdleEstimatedMonthlySavings](shapes-1.md#idleestimatedmonthlysavings) | no |  | The estimated monthly savings possible by adopting Compute Optimizer's idle resource recommendations. This includes any applicable discounts. |

### IdleSummary

- Kind: structure
- Describes the findings summary of the idle resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [IdleFinding](shapes-1.md#idlefinding) | no |  | The name of the finding group for the idle resources. |
| `value` | double | no | model default `0` | The count of idle resources in the finding group. |

### InferredWorkloadSaving

- Kind: structure
- The estimated monthly savings after you adjust the configurations of your instances running on the inferred workload types to the recommended configurations. If the `inferredWorkloadTypes` list contains multiple entries, then the savings are the sum of the monthly savings from instances that run the exact combination of the inferred workload types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inferredWorkloadTypes` | list<[InferredWorkloadType](shapes-1.md#inferredworkloadtype)> | no |  | The applications that might be running on the instance as inferred by Compute Optimizer.<br>Compute Optimizer can infer if one of the following applications might be running on the instance:<br>- `AmazonEmr` - Infers that Amazon EMR might be running on the instance.<br>- `ApacheCassandra` - Infers that Apache Cassandra might be running on the instance.<br>- `ApacheHadoop` - Infers that Apache Hadoop might be running on the instance.<br>- `Memcached` - Infers that Memcached might be running on the instance.<br>- `NGINX` - Infers that NGINX might be running on the instance.<br>- `PostgreSql` - Infers that PostgreSQL might be running on the instance.<br>- `Redis` - Infers that Redis might be running on the instance.<br>- `Kafka` - Infers that Kafka might be running on the instance.<br>- `SQLServer` - Infers that SQLServer might be running on the instance. |
| `estimatedMonthlySavings` | [EstimatedMonthlySavings](shapes-1.md#estimatedmonthlysavings) | no |  | An object that describes the estimated monthly savings amount possible by adopting Compute Optimizer recommendations for a given resource. This is based on the On-Demand instance pricing. |

### InferredWorkloadType

- Kind: enum

| Value | Description |
|---|---|
| `AmazonEmr` |  |
| `ApacheCassandra` |  |
| `ApacheHadoop` |  |
| `Memcached` |  |
| `Nginx` |  |
| `PostgreSql` |  |
| `Redis` |  |
| `Kafka` |  |
| `SQLServer` |  |

### InferredWorkloadTypesPreference

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `Inactive` |  |

### InstanceEstimatedMonthlySavings

- Kind: structure
- An object that describes the estimated monthly savings possible by adopting Compute Optimizer’s Amazon EC2 instance recommendations. This is based on the Savings Plans and Reserved Instances pricing discounts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `currency` | [Currency](shapes-1.md#currency) | no |  | The currency of the estimated monthly savings. |
| `value` | double | no | model default `0` | The value of the estimated monthly savings. |

### InstanceIdle

- Kind: enum

| Value | Description |
|---|---|
| `True` |  |
| `False` |  |

### InstanceRecommendationFindingReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `CPUOverprovisioned` |  |
| `CPUUnderprovisioned` |  |
| `MemoryOverprovisioned` |  |
| `MemoryUnderprovisioned` |  |
| `EBSThroughputOverprovisioned` |  |
| `EBSThroughputUnderprovisioned` |  |
| `EBSIOPSOverprovisioned` |  |
| `EBSIOPSUnderprovisioned` |  |
| `NetworkBandwidthOverprovisioned` |  |
| `NetworkBandwidthUnderprovisioned` |  |
| `NetworkPPSOverprovisioned` |  |
| `NetworkPPSUnderprovisioned` |  |
| `DiskIOPSOverprovisioned` |  |
| `DiskIOPSUnderprovisioned` |  |
| `DiskThroughputOverprovisioned` |  |
| `DiskThroughputUnderprovisioned` |  |
| `GPUUnderprovisioned` |  |
| `GPUOverprovisioned` |  |
| `GPUMemoryUnderprovisioned` |  |
| `GPUMemoryOverprovisioned` |  |

### InstanceSavingsEstimationMode

- Kind: structure
- Describes the savings estimation mode used for calculating savings opportunity for Amazon EC2 instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | [InstanceSavingsEstimationModeSource](shapes-1.md#instancesavingsestimationmodesource) | no |  | Describes the source for calculating the savings opportunity for Amazon EC2 instances. |

### InstanceSavingsEstimationModeSource

- Kind: enum

| Value | Description |
|---|---|
| `PublicPricing` |  |
| `CostExplorerRightsizing` |  |
| `CostOptimizationHub` |  |

### InstanceSavingsOpportunityAfterDiscounts

- Kind: structure
- Describes the savings opportunity for instance recommendations after applying the Savings Plans and Reserved Instances discounts.<br>Savings opportunity after discounts represents the estimated monthly savings you can achieve by implementing Compute Optimizer recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `savingsOpportunityPercentage` | double | no | model default `0` | The estimated monthly savings possible as a percentage of monthly cost after applying the Savings Plans and Reserved Instances discounts. This saving can be achieved by adopting Compute Optimizer’s EC2 instance recommendations. |
| `estimatedMonthlySavings` | [InstanceEstimatedMonthlySavings](shapes-1.md#instanceestimatedmonthlysavings) | no |  | An object that describes the estimated monthly savings possible by adopting Compute Optimizer’s Amazon EC2 instance recommendations. This is based on pricing after applying the Savings Plans and Reserved Instances discounts. |

### InstanceState

- Kind: enum

| Value | Description |
|---|---|
| `pending` |  |
| `running` |  |
| `shutting-down` |  |
| `terminated` |  |
| `stopping` |  |
| `stopped` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal error has occurred. Try your call again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidParameterValueException

- Kind: structure (error, client, HTTP 400)
- The value supplied for the input parameter is out of range or not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### JobFilter

- Kind: structure
- Describes a filter that returns a more specific list of recommendation export jobs. Use this filter with the DescribeRecommendationExportJobs action.<br>You can use `EBSFilter` with the GetEBSVolumeRecommendations action, `LambdaFunctionRecommendationFilter` with the GetLambdaFunctionRecommendations action, and `Filter` with the GetAutoScalingGroupRecommendations and GetEC2InstanceRecommendations actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [JobFilterName](shapes-1.md#jobfiltername) | no |  | The name of the filter.<br>Specify `ResourceType` to return export jobs of a specific resource type (for example, `Ec2Instance`).<br>Specify `JobStatus` to return export jobs with a specific status (e.g, `Complete`). |
| `values` | list<string> | no |  | The value of the filter.<br>The valid values for this parameter are as follows, depending on what you specify for the `name` parameter:<br>- Specify `Ec2Instance` or `AutoScalingGroup` if you specify the `name` parameter as `ResourceType`. There is no filter for EBS volumes because volume recommendations cannot be exported at this time.<br>- Specify `Queued`, `InProgress`, `Complete`, or `Failed` if you specify the `name` parameter as `JobStatus`. |

### JobFilterName

- Kind: enum

| Value | Description |
|---|---|
| `ResourceType` |  |
| `JobStatus` |  |

### JobStatus

- Kind: enum

| Value | Description |
|---|---|
| `Queued` |  |
| `InProgress` |  |
| `Complete` |  |
| `Failed` |  |

### LambdaEstimatedMonthlySavings

- Kind: structure
- Describes the estimated monthly savings possible for Lambda functions by adopting Compute Optimizer recommendations. This is based on Lambda functions pricing after applying Savings Plans discounts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `currency` | [Currency](shapes-1.md#currency) | no |  | The currency of the estimated monthly savings. |
| `value` | double | no | model default `0` | The value of the estimated monthly savings. |

### LambdaFunctionMemoryMetricName

- Kind: enum

| Value | Description |
|---|---|
| `Duration` |  |

### LambdaFunctionMemoryMetricStatistic

- Kind: enum

| Value | Description |
|---|---|
| `LowerBound` |  |
| `UpperBound` |  |
| `Expected` |  |

### LambdaFunctionMemoryProjectedMetric

- Kind: structure
- Describes a projected utilization metric of an Lambda function recommendation option.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [LambdaFunctionMemoryMetricName](shapes-1.md#lambdafunctionmemorymetricname) | no |  | The name of the projected utilization metric. |
| `statistic` | [LambdaFunctionMemoryMetricStatistic](shapes-1.md#lambdafunctionmemorymetricstatistic) | no |  | The statistic of the projected utilization metric. |
| `value` | double | no | model default `0` | The values of the projected utilization metrics. |

### LambdaFunctionMetricName

- Kind: enum

| Value | Description |
|---|---|
| `Duration` |  |
| `Memory` |  |

### LambdaFunctionMetricStatistic

- Kind: enum

| Value | Description |
|---|---|
| `Maximum` |  |
| `Average` |  |

### LambdaFunctionRecommendationFilter

- Kind: structure
- Describes a filter that returns a more specific list of Lambda function recommendations. Use this filter with the GetLambdaFunctionRecommendations action.<br>You can use `EBSFilter` with the GetEBSVolumeRecommendations action, `JobFilter` with the DescribeRecommendationExportJobs action, and `Filter` with the GetAutoScalingGroupRecommendations and GetEC2InstanceRecommendations actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [LambdaFunctionRecommendationFilterName](shapes-1.md#lambdafunctionrecommendationfiltername) | no |  | The name of the filter.<br>Specify `Finding` to return recommendations with a specific finding classification (for example, `NotOptimized`).<br>Specify `FindingReasonCode` to return recommendations with a specific finding reason code (for example, `MemoryUnderprovisioned`).<br>You can filter your Lambda function recommendations by `tag:key` and `tag-key` tags.<br>A `tag:key` is a key and value combination of a tag assigned to your Lambda function recommendations. Use the tag key in the filter name and the tag value as the filter value. For example, to find all Lambda function recommendations that have a tag with the key of `Owner` and the value of `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>A `tag-key` is the key of a tag assigned to your Lambda function recommendations. Use this filter to find all of your Lambda function recommendations that have a tag with a specific key. This doesn’t consider the tag value. For example, you can find your Lambda function recommendations with a tag key value of `Owner` or without any tag keys assigned. |
| `values` | list<string> | no |  | The value of the filter.<br>The valid values for this parameter are as follows, depending on what you specify for the `name` parameter:<br>- Specify `Optimized`, `NotOptimized`, or `Unavailable` if you specify the `name` parameter as `Finding`.<br>- Specify `MemoryOverprovisioned`, `MemoryUnderprovisioned`, `InsufficientData`, or `Inconclusive` if you specify the `name` parameter as `FindingReasonCode`. |

### LambdaFunctionRecommendationFilterName

- Kind: enum

| Value | Description |
|---|---|
| `Finding` |  |
| `FindingReasonCode` |  |

### LambdaFunctionRecommendationFinding

- Kind: enum

| Value | Description |
|---|---|
| `Optimized` |  |
| `NotOptimized` |  |
| `Unavailable` |  |

### LambdaFunctionRecommendationFindingReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `MemoryOverprovisioned` |  |
| `MemoryUnderprovisioned` |  |
| `InsufficientData` |  |
| `Inconclusive` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/compute-optimizer/service/2019-11-01/compute-optimizer-2019-11-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
