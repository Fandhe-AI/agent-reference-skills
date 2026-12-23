---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/compute-optimizer/service/2019-11-01/compute-optimizer-2019-11-01.json
---

# AWS Compute Optimizer data types (compute-optimizer) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `compute-optimizer`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/compute-optimizer/service/2019-11-01/compute-optimizer-2019-11-01.json#L10133-L10143 (shape `LicenseName`, lines 10133-10143 of the model file, verbatim):

```json
    "com.amazonaws.computeoptimizer#LicenseName": {
      "type": "enum",
      "members": {
        "SQLSERVER": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "SQLServer"
          }
        }
      }
    },
```

## Options / Props

### AccountEnrollmentStatus

- Kind: structure
- Describes the enrollment status of an organization's member accounts in Compute Optimizer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no |  | The Amazon Web Services account ID. |
| `status` | [Status](shapes-2.md#status) | no |  | The account enrollment status. |
| `statusReason` | string | no |  | The reason for the account enrollment status.<br>For example, an account might show a status of `Pending` because member accounts of an organization require more time to be enrolled in the service. |
| `lastUpdatedTimestamp` | timestamp | no |  | The Unix epoch timestamp, in seconds, of when the account enrollment status was last updated. |

### AutoScalingGroupRecommendation

- Kind: structure
- Describes an Auto Scaling group recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no |  | The Amazon Web Services account ID of the Auto Scaling group. |
| `autoScalingGroupArn` | string | no |  | The Amazon Resource Name (ARN) of the Auto Scaling group. |
| `autoScalingGroupName` | string | no |  | The name of the Auto Scaling group. |
| `finding` | [Finding](shapes-1.md#finding) | no |  | The finding classification of the Auto Scaling group.<br>Findings for Auto Scaling groups include:<br>- `NotOptimized` —An Auto Scaling group is considered not optimized when Compute Optimizer identifies a recommendation that can provide better performance for your workload.<br>- `Optimized` —An Auto Scaling group is considered optimized when Compute Optimizer determines that the group is correctly provisioned to run your workload based on the chosen instance type. For optimized resources, Compute Optimizer might recommend a new generation instance type. |
| `utilizationMetrics` | list<[UtilizationMetric](shapes-2.md#utilizationmetric)> | no |  | An array of objects that describe the utilization metrics of the Auto Scaling group. |
| `lookBackPeriodInDays` | double | no | model default `0` | The number of days for which utilization metrics were analyzed for the Auto Scaling group. |
| `currentConfiguration` | [AutoScalingGroupConfiguration](shapes-1.md#autoscalinggroupconfiguration) | no |  | An array of objects that describe the current configuration of the Auto Scaling group. |
| `currentInstanceGpuInfo` | [GpuInfo](shapes-1.md#gpuinfo) | no |  | Describes the GPU accelerator settings for the current instance type of the Auto Scaling group. |
| `recommendationOptions` | list<[AutoScalingGroupRecommendationOption](shapes-2.md#autoscalinggrouprecommendationoption)> | no |  | An array of objects that describe the recommendation options for the Auto Scaling group. |
| `lastRefreshTimestamp` | timestamp | no |  | The timestamp of when the Auto Scaling group recommendation was last generated. |
| `currentPerformanceRisk` | [CurrentPerformanceRisk](shapes-1.md#currentperformancerisk) | no |  | The risk of the current Auto Scaling group not meeting the performance needs of its workloads. The higher the risk, the more likely the current Auto Scaling group configuration has insufficient capacity and cannot meet workload requirements. |
| `effectiveRecommendationPreferences` | [EffectiveRecommendationPreferences](shapes-2.md#effectiverecommendationpreferences) | no |  | An object that describes the effective recommendation preferences for the Auto Scaling group. |
| `inferredWorkloadTypes` | list<[InferredWorkloadType](shapes-1.md#inferredworkloadtype)> | no |  | The applications that might be running on the instances in the Auto Scaling group as inferred by Compute Optimizer.<br>Compute Optimizer can infer if one of the following applications might be running on the instances:<br>- `AmazonEmr` - Infers that Amazon EMR might be running on the instances.<br>- `ApacheCassandra` - Infers that Apache Cassandra might be running on the instances.<br>- `ApacheHadoop` - Infers that Apache Hadoop might be running on the instances.<br>- `Memcached` - Infers that Memcached might be running on the instances.<br>- `NGINX` - Infers that NGINX might be running on the instances.<br>- `PostgreSql` - Infers that PostgreSQL might be running on the instances.<br>- `Redis` - Infers that Redis might be running on the instances.<br>- `Kafka` - Infers that Kafka might be running on the instance.<br>- `SQLServer` - Infers that SQLServer might be running on the instance. |

### AutoScalingGroupRecommendationOption

- Kind: structure
- Describes a recommendation option for an Auto Scaling group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [AutoScalingGroupConfiguration](shapes-1.md#autoscalinggroupconfiguration) | no |  | An array of objects that describe an Auto Scaling group configuration. |
| `instanceGpuInfo` | [GpuInfo](shapes-1.md#gpuinfo) | no |  | Describes the GPU accelerator settings for the recommended instance type of the Auto Scaling group. |
| `projectedUtilizationMetrics` | list<[UtilizationMetric](shapes-2.md#utilizationmetric)> | no |  | An array of objects that describe the projected utilization metrics of the Auto Scaling group recommendation option.<br>Note:<br>The `Cpu` and `Memory` metrics are the only projected utilization metrics returned. Additionally, the `Memory` metric is returned only for resources that have the unified CloudWatch agent installed on them. For more information, see [Enabling Memory Utilization with the CloudWatch Agent](https://docs.aws.amazon.com/compute-optimizer/latest/ug/metrics.html#cw-agent). |
| `performanceRisk` | double | no | range 0..4; model default `0` | The performance risk of the Auto Scaling group configuration recommendation.<br>Performance risk indicates the likelihood of the recommended instance type not meeting the resource needs of your workload. Compute Optimizer calculates an individual performance risk score for each specification of the recommended instance, including CPU, memory, EBS throughput, EBS IOPS, disk throughput, disk IOPS, network throughput, and network PPS. The performance risk of the recommended instance is calculated as the maximum performance risk score across the analyzed resource specifications.<br>The value ranges from `0` - `4`, with `0` meaning that the recommended resource is predicted to always provide enough hardware capability. The higher the performance risk is, the more likely you should validate whether the recommendation will meet the performance requirements of your workload before migrating your resource. |
| `rank` | integer | no | model default `0` | The rank of the Auto Scaling group recommendation option.<br>The top recommendation option is ranked as `1`. |
| `savingsOpportunity` | [SavingsOpportunity](shapes-2.md#savingsopportunity) | no |  | An object that describes the savings opportunity for the Auto Scaling group recommendation option. Savings opportunity includes the estimated monthly savings amount and percentage. |
| `savingsOpportunityAfterDiscounts` | [AutoScalingGroupSavingsOpportunityAfterDiscounts](shapes-1.md#autoscalinggroupsavingsopportunityafterdiscounts) | no |  | An object that describes the savings opportunity for the Auto Scaling group recommendation option that includes Savings Plans and Reserved Instances discounts. Savings opportunity includes the estimated monthly savings and percentage. |
| `migrationEffort` | [MigrationEffort](shapes-2.md#migrationeffort) | no |  | The level of effort required to migrate from the current instance type to the recommended instance type.<br>For example, the migration effort is `Low` if Amazon EMR is the inferred workload type and an Amazon Web Services Graviton instance type is recommended. The migration effort is `Medium` if a workload type couldn't be inferred but an Amazon Web Services Graviton instance type is recommended. The migration effort is `VeryLow` if both the current and recommended instance types are of the same CPU architecture. |

### ContainerConfiguration

- Kind: structure
- Describes the container configurations within the tasks of your Amazon ECS service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containerName` | string | no |  | The name of the container. |
| `memorySizeConfiguration` | [MemorySizeConfiguration](shapes-2.md#memorysizeconfiguration) | no |  | The memory size configurations for the container. |
| `cpu` | integer | no |  | The number of CPU units reserved for the container. |

### ContainerRecommendation

- Kind: structure
- The CPU and memory recommendations for a container within the tasks of your Amazon ECS service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containerName` | string | no |  | The name of the container. |
| `memorySizeConfiguration` | [MemorySizeConfiguration](shapes-2.md#memorysizeconfiguration) | no |  | The recommended memory size configurations for the container. |
| `cpu` | integer | no |  | The recommended number of CPU units reserved for the container. |

### EBSEffectiveRecommendationPreferences

- Kind: structure
- Describes the effective recommendation preferences for Amazon EBS volumes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `savingsEstimationMode` | [EBSSavingsEstimationMode](shapes-1.md#ebssavingsestimationmode) | no |  | Describes the savings estimation mode preference applied for calculating savings opportunity for Amazon EBS volumes. |
| `lookBackPeriod` | [LookBackPeriodPreference](shapes-2.md#lookbackperiodpreference) | no |  | The number of days for which utilization metrics were analyzed for the volume. |

### EBSUtilizationMetric

- Kind: structure
- Describes a utilization metric of an Amazon Elastic Block Store (Amazon EBS) volume.<br>Compare the utilization metric data of your resource against its projected utilization metric data to determine the performance difference between your current resource and the recommended option.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [EBSMetricName](shapes-1.md#ebsmetricname) | no |  | The name of the utilization metric.<br>The following utilization metrics are available:<br>- `VolumeReadOpsPerSecond` - The completed read operations per second from the volume in a specified period of time.<br>Unit: Count<br>- `VolumeWriteOpsPerSecond` - The completed write operations per second to the volume in a specified period of time.<br>Unit: Count<br>- `VolumeReadBytesPerSecond` - The bytes read per second from the volume in a specified period of time.<br>Unit: Bytes<br>- `VolumeWriteBytesPerSecond` - The bytes written to the volume in a specified period of time.<br>Unit: Bytes<br>- `VolumeIOPSExceeded` - Indicates whether the volume's provisioned IOPS performance was exceeded in a specified period of time. A value of `1` means the provisioned IOPS were exceeded; a value of `0` means they were not.<br>Unit: None<br>- `VolumeThroughputExceeded` - Indicates whether the volume's provisioned throughput performance was exceeded in a specified period of time. A value of `1` means the provisioned throughput was exceeded; a value of `0` means it was not.<br>Unit: None<br>- `VolumeConsumedBytes` - The peak bytes consumed on the volume in a specified period of time.<br>Unit: Bytes |
| `statistic` | [MetricStatistic](shapes-2.md#metricstatistic) | no |  | The statistic of the utilization metric.<br>The Compute Optimizer API, Command Line Interface (CLI), and SDKs return utilization metrics using only the `Maximum` statistic, which is the highest value observed during the specified period.<br>The Compute Optimizer console displays graphs for some utilization metrics using the `Average` statistic, which is the value of `Sum` / `SampleCount` during the specified period. For more information, see [Viewing resource recommendations](https://docs.aws.amazon.com/compute-optimizer/latest/ug/viewing-recommendations.html) in the Compute Optimizer User Guide. You can also get averaged utilization metric data for your resources using Amazon CloudWatch. For more information, see the [Amazon CloudWatch User Guide](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html). |
| `value` | double | no | model default `0` | The value of the utilization metric. |

### ECSEffectiveRecommendationPreferences

- Kind: structure
- Describes the effective recommendation preferences for Amazon ECS services.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `savingsEstimationMode` | [ECSSavingsEstimationMode](shapes-1.md#ecssavingsestimationmode) | no |  | Describes the savings estimation mode preference applied for calculating savings opportunity for Amazon ECS services. |
| `lookBackPeriod` | [LookBackPeriodPreference](shapes-2.md#lookbackperiodpreference) | no |  | The number of days the Amazon ECS service utilization metrics were analyzed. |

### ECSServiceRecommendation

- Kind: structure
- Describes an Amazon ECS service recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceArn` | string | no |  | The Amazon Resource Name (ARN) of the current Amazon ECS service.<br>The following is the format of the ARN:<br>`arn:aws:ecs:region:aws_account_id:service/cluster-name/service-name` |
| `accountId` | string | no |  | The Amazon Web Services account ID of the Amazon ECS service. |
| `currentServiceConfiguration` | [ServiceConfiguration](shapes-2.md#serviceconfiguration) | no |  | The configuration of the current Amazon ECS service. |
| `utilizationMetrics` | list<[ECSServiceUtilizationMetric](shapes-1.md#ecsserviceutilizationmetric)> | no |  | An array of objects that describe the utilization metrics of the Amazon ECS service. |
| `lookbackPeriodInDays` | double | no | model default `0` | The number of days the Amazon ECS service utilization metrics were analyzed. |
| `launchType` | [ECSServiceLaunchType](shapes-1.md#ecsservicelaunchtype) | no |  | The launch type the Amazon ECS service is using.<br>Note:<br>Compute Optimizer only supports the Fargate launch type. |
| `lastRefreshTimestamp` | timestamp | no |  | The timestamp of when the Amazon ECS service recommendation was last generated. |
| `finding` | [ECSServiceRecommendationFinding](shapes-1.md#ecsservicerecommendationfinding) | no |  | The finding classification of an Amazon ECS service.<br>Findings for Amazon ECS services include:<br>- `Underprovisioned` — When Compute Optimizer detects that there’s not enough memory or CPU, an Amazon ECS service is considered under-provisioned. An under-provisioned service might result in poor application performance.<br>- `Overprovisioned` — When Compute Optimizer detects that there’s excessive memory or CPU, an Amazon ECS service is considered over-provisioned. An over-provisioned service might result in additional infrastructure costs.<br>- `Optimized` — When both the CPU and memory of your Amazon ECS service meet the performance requirements of your workload, the service is considered optimized. |
| `findingReasonCodes` | list<[ECSServiceRecommendationFindingReasonCode](shapes-1.md#ecsservicerecommendationfindingreasoncode)> | no |  | The reason for the finding classification of an Amazon ECS service.<br>Finding reason codes for Amazon ECS services include:<br>- `CPUUnderprovisioned` — The service CPU configuration can be sized up to enhance the performance of your workload. This is identified by analyzing the `CPUUtilization` metric of the current service during the look-back period.<br>- `CPUOverprovisioned` — The service CPU configuration can be sized down while still meeting the performance requirements of your workload. This is identified by analyzing the `CPUUtilization` metric of the current service during the look-back period.<br>- `MemoryUnderprovisioned` — The service memory configuration can be sized up to enhance the performance of your workload. This is identified by analyzing the `MemoryUtilization` metric of the current service during the look-back period.<br>- `MemoryOverprovisioned` — The service memory configuration can be sized down while still meeting the performance requirements of your workload. This is identified by analyzing the `MemoryUtilization` metric of the current service during the look-back period. |
| `serviceRecommendationOptions` | list<[ECSServiceRecommendationOption](shapes-2.md#ecsservicerecommendationoption)> | no |  | An array of objects that describe the recommendation options for the Amazon ECS service. |
| `currentPerformanceRisk` | [CurrentPerformanceRisk](shapes-1.md#currentperformancerisk) | no |  | The risk of the current Amazon ECS service not meeting the performance needs of its workloads. The higher the risk, the more likely the current service can't meet the performance requirements of its workload. |
| `effectiveRecommendationPreferences` | [ECSEffectiveRecommendationPreferences](shapes-2.md#ecseffectiverecommendationpreferences) | no |  | Describes the effective recommendation preferences for Amazon ECS services. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags assigned to your Amazon ECS service recommendations. |

### ECSServiceRecommendationOption

- Kind: structure
- Describes the recommendation options for an Amazon ECS service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `memory` | integer | no |  | The memory size of the Amazon ECS service recommendation option. |
| `cpu` | integer | no |  | The CPU size of the Amazon ECS service recommendation option. |
| `savingsOpportunity` | [SavingsOpportunity](shapes-2.md#savingsopportunity) | no |  |  |
| `savingsOpportunityAfterDiscounts` | [ECSSavingsOpportunityAfterDiscounts](shapes-1.md#ecssavingsopportunityafterdiscounts) | no |  | Describes the savings opportunity for Amazon ECS service recommendations or for the recommendation option.<br>Savings opportunity represents the estimated monthly savings after applying Savings Plans discounts. You can achieve this by implementing a given Compute Optimizer recommendation. |
| `projectedUtilizationMetrics` | list<[ECSServiceProjectedUtilizationMetric](shapes-1.md#ecsserviceprojectedutilizationmetric)> | no |  | An array of objects that describe the projected utilization metrics of the Amazon ECS service recommendation option. |
| `containerRecommendations` | list<[ContainerRecommendation](shapes-2.md#containerrecommendation)> | no |  | The CPU and memory size recommendations for the containers within the task of your Amazon ECS service. |

### EffectivePreferredResource

- Kind: structure
- Describes the effective preferred resources that Compute Optimizer considers as rightsizing recommendation candidates.<br>Note:<br>Compute Optimizer only supports Amazon EC2 instance types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [PreferredResourceName](shapes-2.md#preferredresourcename) | no |  | The name of the preferred resource list. |
| `includeList` | list<string> | no |  | The list of preferred resource values that you want considered as rightsizing recommendation candidates. |
| `effectiveIncludeList` | list<string> | no |  | The expanded version of your preferred resource's include list. |
| `excludeList` | list<string> | no |  | The list of preferred resources values that you want excluded from rightsizing recommendation candidates. |

### EffectiveRecommendationPreferences

- Kind: structure
- Describes the effective recommendation preferences for a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cpuVendorArchitectures` | list<[CpuVendorArchitecture](shapes-1.md#cpuvendorarchitecture)> | no |  | Describes the CPU vendor and architecture for an instance or Auto Scaling group recommendations.<br>For example, when you specify `AWS_ARM64` with:<br>- A GetEC2InstanceRecommendations or GetAutoScalingGroupRecommendations request, Compute Optimizer returns recommendations that consist of Graviton instance types only.<br>- A GetEC2RecommendationProjectedMetrics request, Compute Optimizer returns projected utilization metrics for Graviton instance type recommendations only.<br>- A ExportEC2InstanceRecommendations or ExportAutoScalingGroupRecommendations request, Compute Optimizer exports recommendations that consist of Graviton instance types only. |
| `enhancedInfrastructureMetrics` | [EnhancedInfrastructureMetrics](shapes-1.md#enhancedinfrastructuremetrics) | no |  | Describes the activation status of the enhanced infrastructure metrics preference.<br>A status of `Active` confirms that the preference is applied in the latest recommendation refresh, and a status of `Inactive` confirms that it's not yet applied to recommendations.<br>For more information, see [Enhanced infrastructure metrics](https://docs.aws.amazon.com/compute-optimizer/latest/ug/enhanced-infrastructure-metrics.html) in the Compute Optimizer User Guide. |
| `inferredWorkloadTypes` | [InferredWorkloadTypesPreference](shapes-1.md#inferredworkloadtypespreference) | no |  | Describes the activation status of the inferred workload types preference.<br>A status of `Active` confirms that the preference is applied in the latest recommendation refresh. A status of `Inactive` confirms that it's not yet applied to recommendations. |
| `externalMetricsPreference` | [ExternalMetricsPreference](shapes-1.md#externalmetricspreference) | no |  | An object that describes the external metrics recommendation preference.<br>If the preference is applied in the latest recommendation refresh, an object with a valid `source` value appears in the response. If the preference isn't applied to the recommendations already, then this object doesn't appear in the response. |
| `lookBackPeriod` | [LookBackPeriodPreference](shapes-2.md#lookbackperiodpreference) | no |  | The number of days the utilization metrics of the Amazon Web Services resource are analyzed. |
| `utilizationPreferences` | list<[UtilizationPreference](shapes-2.md#utilizationpreference)> | no |  | The resource’s CPU and memory utilization preferences, such as threshold and headroom, that are used to generate rightsizing recommendations.<br>Note:<br>This preference is only available for the Amazon EC2 instance resource type. |
| `preferredResources` | list<[EffectivePreferredResource](shapes-2.md#effectivepreferredresource)> | no |  | The resource type values that are considered as candidates when generating rightsizing recommendations. |
| `savingsEstimationMode` | [InstanceSavingsEstimationMode](shapes-1.md#instancesavingsestimationmode) | no |  | Describes the savings estimation mode applied for calculating savings opportunity for a resource. |

### ExportDestination

- Kind: structure
- Describes the destination of the recommendations export and metadata files.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3` | [S3Destination](shapes-2.md#s3destination) | no |  | An object that describes the destination Amazon Simple Storage Service (Amazon S3) bucket name and object keys of a recommendations export file, and its associated metadata file. |

### IdleRecommendation

- Kind: structure
- Describes an Idle resource recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | no |  | The ARN of the current idle resource. |
| `resourceId` | string | no |  | The unique identifier for the resource. |
| `resourceType` | [IdleRecommendationResourceType](shapes-1.md#idlerecommendationresourcetype) | no |  | The type of resource that is idle. |
| `accountId` | string | no |  | The Amazon Web Services account ID of the idle resource. |
| `finding` | [IdleFinding](shapes-1.md#idlefinding) | no |  | The finding classification of an idle resource. |
| `findingDescription` | string | no |  | A summary of the findings for the resource. |
| `savingsOpportunity` | [IdleSavingsOpportunity](shapes-1.md#idlesavingsopportunity) | no |  | The savings opportunity for the idle resource. |
| `savingsOpportunityAfterDiscounts` | [IdleSavingsOpportunityAfterDiscounts](shapes-1.md#idlesavingsopportunityafterdiscounts) | no |  | The savings opportunity for the idle resource after any applying discounts. |
| `utilizationMetrics` | list<[IdleUtilizationMetric](shapes-2.md#idleutilizationmetric)> | no |  | An array of objects that describe the utilization metrics of the idle resource. |
| `lookBackPeriodInDays` | double | no | model default `0` | The number of days the idle resource utilization metrics were analyzed. |
| `lastRefreshTimestamp` | timestamp | no |  | The timestamp of when the idle resource recommendation was last generated. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags assigned to your idle resource recommendations. |

### IdleUtilizationMetric

- Kind: structure
- Describes the utilization metric of an idle resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [IdleMetricName](shapes-1.md#idlemetricname) | no |  | The name of the utilization metric. |
| `statistic` | [MetricStatistic](shapes-2.md#metricstatistic) | no |  | The statistic of the utilization metric.<br>The Compute Optimizer API, Command Line Interface (CLI), and SDKs return utilization metrics using only the `Maximum` statistic, which is the highest value observed during the specified period.<br>The Compute Optimizer console displays graphs for some utilization metrics using the `Average` statistic, which is the value of `Sum` / `SampleCount` during the specified period. For more information, see [Viewing resource recommendations](https://docs.aws.amazon.com/compute-optimizer/latest/ug/viewing-recommendations.html) in the Compute Optimizer User Guide. You can also get averaged utilization metric data for your resources using Amazon CloudWatch. For more information, see the [Amazon CloudWatch User Guide](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html). |
| `value` | double | no | model default `0` | The value of the utilization metric. |
| `dimensions` | list<[IdleDimension](shapes-1.md#idledimension)> | no |  | The dimensions of the utilization metric. |

### InstanceRecommendation

- Kind: structure
- Describes an Amazon EC2 instance recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceArn` | string | no |  | The Amazon Resource Name (ARN) of the current instance. |
| `accountId` | string | no |  | The Amazon Web Services account ID of the instance. |
| `instanceName` | string | no |  | The name of the current instance. |
| `currentInstanceType` | string | no |  | The instance type of the current instance. |
| `finding` | [Finding](shapes-1.md#finding) | no |  | The finding classification of the instance.<br>Findings for instances include:<br>- `Underprovisioned` —An instance is considered under-provisioned when at least one specification of your instance, such as CPU, memory, or network, does not meet the performance requirements of your workload. Under-provisioned instances may lead to poor application performance.<br>- `Overprovisioned` —An instance is considered over-provisioned when at least one specification of your instance, such as CPU, memory, or network, can be sized down while still meeting the performance requirements of your workload, and no specification is under-provisioned. Over-provisioned instances may lead to unnecessary infrastructure cost.<br>- `Optimized` —An instance is considered optimized when all specifications of your instance, such as CPU, memory, and network, meet the performance requirements of your workload and is not over provisioned. For optimized resources, Compute Optimizer might recommend a new generation instance type.<br>Note:<br>The valid values in your API responses appear as OVER_PROVISIONED, UNDER_PROVISIONED, or OPTIMIZED. |
| `findingReasonCodes` | list<[InstanceRecommendationFindingReasonCode](shapes-1.md#instancerecommendationfindingreasoncode)> | no |  | The reason for the finding classification of the instance.<br>Finding reason codes for instances include:<br>- `CPUOverprovisioned` — The instance’s CPU configuration can be sized down while still meeting the performance requirements of your workload. This is identified by analyzing the `CPUUtilization` metric of the current instance during the look-back period.<br>- `CPUUnderprovisioned` — The instance’s CPU configuration doesn't meet the performance requirements of your workload and there is an alternative instance type that provides better CPU performance. This is identified by analyzing the `CPUUtilization` metric of the current instance during the look-back period.<br>- `MemoryOverprovisioned` — The instance’s memory configuration can be sized down while still meeting the performance requirements of your workload. This is identified by analyzing the memory utilization metric of the current instance during the look-back period.<br>- `MemoryUnderprovisioned` — The instance’s memory configuration doesn't meet the performance requirements of your workload and there is an alternative instance type that provides better memory performance. This is identified by analyzing the memory utilization metric of the current instance during the look-back period.<br>Note:<br>Memory utilization is analyzed only for resources that have the unified CloudWatch agent installed on them. For more information, see [Enabling memory utilization with the Amazon CloudWatch Agent](https://docs.aws.amazon.com/compute-optimizer/latest/ug/metrics.html#cw-agent) in the Compute Optimizer User Guide. On Linux instances, Compute Optimizer analyses the `mem_used_percent` metric in the `CWAgent` namespace, or the legacy `MemoryUtilization` metric in the `System/Linux` namespace. On Windows instances, Compute Optimizer analyses the `Memory % Committed Bytes In Use` metric in the `CWAgent` namespace.<br>- `EBSThroughputOverprovisioned` — The instance’s EBS throughput configuration can be sized down while still meeting the performance requirements of your workload. This is identified by analyzing the `VolumeReadBytes` and `VolumeWriteBytes` metrics of EBS volumes attached to the current instance during the look-back period.<br>- `EBSThroughputUnderprovisioned` — The instance’s EBS throughput configuration doesn't meet the performance requirements of your workload and there is an alternative instance type that provides better EBS throughput performance. This is identified by analyzing the `VolumeReadBytes` and `VolumeWriteBytes` metrics of EBS volumes attached to the current instance during the look-back period.<br>- `EBSIOPSOverprovisioned` — The instance’s EBS IOPS configuration can be sized down while still meeting the performance requirements of your workload. This is identified by analyzing the `VolumeReadOps` and `VolumeWriteOps` metric of EBS volumes attached to the current instance during the look-back period.<br>- `EBSIOPSUnderprovisioned` — The instance’s EBS IOPS configuration doesn't meet the performance requirements of your workload and there is an alternative instance type that provides better EBS IOPS performance. This is identified by analyzing the `VolumeReadOps` and `VolumeWriteOps` metric of EBS volumes attached to the current instance during the look-back period.<br>- `NetworkBandwidthOverprovisioned` — The instance’s network bandwidth configuration can be sized down while still meeting the performance requirements of your workload. This is identified by analyzing the `NetworkIn` and `NetworkOut` metrics of the current instance during the look-back period.<br>- `NetworkBandwidthUnderprovisioned` — The instance’s network bandwidth configuration doesn't meet the performance requirements of your workload and there is an alternative instance type that provides better network bandwidth performance. This is identified by analyzing the `NetworkIn` and `NetworkOut` metrics of the current instance during the look-back period. This finding reason happens when the `NetworkIn` or `NetworkOut` performance of an instance is impacted.<br>- `NetworkPPSOverprovisioned` — The instance’s network PPS (packets per second) configuration can be sized down while still meeting the performance requirements of your workload. This is identified by analyzing the `NetworkPacketsIn` and `NetworkPacketsIn` metrics of the current instance during the look-back period.<br>- `NetworkPPSUnderprovisioned` — The instance’s network PPS (packets per second) configuration doesn't meet the performance requirements of your workload and there is an alternative instance type that provides better network PPS performance. This is identified by analyzing the `NetworkPacketsIn` and `NetworkPacketsIn` metrics of the current instance during the look-back period.<br>- `DiskIOPSOverprovisioned` — The instance’s disk IOPS configuration can be sized down while still meeting the performance requirements of your workload. This is identified by analyzing the `DiskReadOps` and `DiskWriteOps` metrics of the current instance during the look-back period.<br>- `DiskIOPSUnderprovisioned` — The instance’s disk IOPS configuration doesn't meet the performance requirements of your workload and there is an alternative instance type that provides better disk IOPS performance. This is identified by analyzing the `DiskReadOps` and `DiskWriteOps` metrics of the current instance during the look-back period.<br>- `DiskThroughputOverprovisioned` — The instance’s disk throughput configuration can be sized down while still meeting the performance requirements of your workload. This is identified by analyzing the `DiskReadBytes` and `DiskWriteBytes` metrics of the current instance during the look-back period.<br>- `DiskThroughputUnderprovisioned` — The instance’s disk throughput configuration doesn't meet the performance requirements of your workload and there is an alternative instance type that provides better disk throughput performance. This is identified by analyzing the `DiskReadBytes` and `DiskWriteBytes` metrics of the current instance during the look-back period.<br>Note:<br>For more information about instance metrics, see [List the available CloudWatch metrics for your instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/viewing_metrics_with_cloudwatch.html) in the Amazon Elastic Compute Cloud User Guide. For more information about EBS volume metrics, see [Amazon CloudWatch metrics for Amazon EBS](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using_cloudwatch_ebs.html) in the Amazon Elastic Compute Cloud User Guide. |
| `utilizationMetrics` | list<[UtilizationMetric](shapes-2.md#utilizationmetric)> | no |  | An array of objects that describe the utilization metrics of the instance. |
| `lookBackPeriodInDays` | double | no | model default `0` | The number of days for which utilization metrics were analyzed for the instance. |
| `recommendationOptions` | list<[InstanceRecommendationOption](shapes-2.md#instancerecommendationoption)> | no |  | An array of objects that describe the recommendation options for the instance. |
| `recommendationSources` | list<[RecommendationSource](shapes-2.md#recommendationsource)> | no |  | An array of objects that describe the source resource of the recommendation. |
| `lastRefreshTimestamp` | timestamp | no |  | The timestamp of when the instance recommendation was last generated. |
| `currentPerformanceRisk` | [CurrentPerformanceRisk](shapes-1.md#currentperformancerisk) | no |  | The risk of the current instance not meeting the performance needs of its workloads. The higher the risk, the more likely the current instance cannot meet the performance requirements of its workload. |
| `effectiveRecommendationPreferences` | [EffectiveRecommendationPreferences](shapes-2.md#effectiverecommendationpreferences) | no |  | An object that describes the effective recommendation preferences for the instance. |
| `inferredWorkloadTypes` | list<[InferredWorkloadType](shapes-1.md#inferredworkloadtype)> | no |  | The applications that might be running on the instance as inferred by Compute Optimizer.<br>Compute Optimizer can infer if one of the following applications might be running on the instance:<br>- `AmazonEmr` - Infers that Amazon EMR might be running on the instance.<br>- `ApacheCassandra` - Infers that Apache Cassandra might be running on the instance.<br>- `ApacheHadoop` - Infers that Apache Hadoop might be running on the instance.<br>- `Memcached` - Infers that Memcached might be running on the instance.<br>- `NGINX` - Infers that NGINX might be running on the instance.<br>- `PostgreSql` - Infers that PostgreSQL might be running on the instance.<br>- `Redis` - Infers that Redis might be running on the instance.<br>- `Kafka` - Infers that Kafka might be running on the instance.<br>- `SQLServer` - Infers that SQLServer might be running on the instance. |
| `instanceState` | [InstanceState](shapes-1.md#instancestate) | no |  | The state of the instance when the recommendation was generated. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags assigned to your Amazon EC2 instance recommendations. |
| `externalMetricStatus` | [ExternalMetricStatus](shapes-1.md#externalmetricstatus) | no |  | An object that describes Compute Optimizer's integration status with your external metrics provider. |
| `currentInstanceGpuInfo` | [GpuInfo](shapes-1.md#gpuinfo) | no |  | Describes the GPU accelerator settings for the current instance type. |
| `idle` | [InstanceIdle](shapes-1.md#instanceidle) | no |  | Describes if an Amazon EC2 instance is idle. |

### InstanceRecommendationOption

- Kind: structure
- Describes a recommendation option for an Amazon EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceType` | string | no |  | The instance type of the instance recommendation. |
| `instanceGpuInfo` | [GpuInfo](shapes-1.md#gpuinfo) | no |  | Describes the GPU accelerator settings for the recommended instance type. |
| `projectedUtilizationMetrics` | list<[UtilizationMetric](shapes-2.md#utilizationmetric)> | no |  | An array of objects that describe the projected utilization metrics of the instance recommendation option.<br>Note:<br>The `Cpu` and `Memory` metrics are the only projected utilization metrics returned. Additionally, the `Memory` metric is returned only for resources that have the unified CloudWatch agent installed on them. For more information, see [Enabling Memory Utilization with the CloudWatch Agent](https://docs.aws.amazon.com/compute-optimizer/latest/ug/metrics.html#cw-agent). |
| `platformDifferences` | list<[PlatformDifference](shapes-2.md#platformdifference)> | no |  | Describes the configuration differences between the current instance and the recommended instance type. You should consider the configuration differences before migrating your workloads from the current instance to the recommended instance type. The [Change the instance type guide for Linux](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-resize.html) and [Change the instance type guide for Windows](https://docs.aws.amazon.com/AWSEC2/latest/WindowsGuide/ec2-instance-resize.html) provide general guidance for getting started with an instance migration.<br>Platform differences include:<br>- `Hypervisor` — The hypervisor of the recommended instance type is different than that of the current instance. For example, the recommended instance type uses a Nitro hypervisor and the current instance uses a Xen hypervisor. The differences that you should consider between these hypervisors are covered in the [Nitro Hypervisor](http://aws.amazon.com/ec2/faqs/#Nitro_Hypervisor) section of the Amazon EC2 frequently asked questions. For more information, see [Instances built on the Nitro System](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-types.html#ec2-nitro-instances) in the Amazon EC2 User Guide for Linux, or [Instances built on the Nitro System](https://docs.aws.amazon.com/AWSEC2/latest/WindowsGuide/instance-types.html#ec2-nitro-instances) in the Amazon EC2 User Guide for Windows.<br>- `NetworkInterface` — The network interface of the recommended instance type is different than that of the current instance. For example, the recommended instance type supports enhanced networking and the current instance might not. To enable enhanced networking for the recommended instance type, you must install the Elastic Network Adapter (ENA) driver or the Intel 82599 Virtual Function driver. For more information, see [Networking and storage features](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-types.html#instance-networking-storage) and [Enhanced networking on Linux](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/enhanced-networking.html) in the Amazon EC2 User Guide for Linux, or [Networking and storage features](https://docs.aws.amazon.com/AWSEC2/latest/WindowsGuide/instance-types.html#instance-networking-storage) and [Enhanced networking on Windows](https://docs.aws.amazon.com/AWSEC2/latest/WindowsGuide/enhanced-networking.html) in the Amazon EC2 User Guide for Windows.<br>- `StorageInterface` — The storage interface of the recommended instance type is different than that of the current instance. For example, the recommended instance type uses an NVMe storage interface and the current instance does not. To access NVMe volumes for the recommended instance type, you will need to install or upgrade the NVMe driver. For more information, see [Networking and storage features](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-types.html#instance-networking-storage) and [Amazon EBS and NVMe on Linux instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/nvme-ebs-volumes.html) in the Amazon EC2 User Guide for Linux, or [Networking and storage features](https://docs.aws.amazon.com/AWSEC2/latest/WindowsGuide/instance-types.html#instance-networking-storage) and [Amazon EBS and NVMe on Windows instances](https://docs.aws.amazon.com/AWSEC2/latest/WindowsGuide/nvme-ebs-volumes.html) in the Amazon EC2 User Guide for Windows.<br>- `InstanceStoreAvailability` — The recommended instance type does not support instance store volumes and the current instance does. Before migrating, you might need to back up the data on your instance store volumes if you want to preserve them. For more information, see [How do I back up an instance store volume on my Amazon EC2 instance to Amazon EBS?](https://aws.amazon.com/premiumsupport/knowledge-center/back-up-instance-store-ebs/) in the Amazon Web Services Premium Support Knowledge Base. For more information, see [Networking and storage features](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-types.html#instance-networking-storage) and [Amazon EC2 instance store](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/InstanceStorage.html) in the Amazon EC2 User Guide for Linux, or see [Networking and storage features](https://docs.aws.amazon.com/AWSEC2/latest/WindowsGuide/instance-types.html#instance-networking-storage) and [Amazon EC2 instance store](https://docs.aws.amazon.com/AWSEC2/latest/WindowsGuide/InstanceStorage.html) in the Amazon EC2 User Guide for Windows.<br>- `VirtualizationType` — The recommended instance type uses the hardware virtual machine (HVM) virtualization type and the current instance uses the paravirtual (PV) virtualization type. For more information about the differences between these virtualization types, see [Linux AMI virtualization types](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/virtualization_types.html) in the Amazon EC2 User Guide for Linux, or [Windows AMI virtualization types](https://docs.aws.amazon.com/AWSEC2/latest/WindowsGuide/windows-ami-version-history.html#virtualization-types) in the Amazon EC2 User Guide for Windows.<br>- `Architecture` — The CPU architecture between the recommended instance type and the current instance is different. For example, the recommended instance type might use an Arm CPU architecture and the current instance type might use a different one, such as x86. Before migrating, you should consider recompiling the software on your instance for the new architecture. Alternatively, you might switch to an Amazon Machine Image (AMI) that supports the new architecture. For more information about the CPU architecture for each instance type, see [Amazon EC2 Instance Types](http://aws.amazon.com/ec2/instance-types/). |
| `performanceRisk` | double | no | range 0..4; model default `0` | The performance risk of the instance recommendation option.<br>Performance risk indicates the likelihood of the recommended instance type not meeting the resource needs of your workload. Compute Optimizer calculates an individual performance risk score for each specification of the recommended instance, including CPU, memory, EBS throughput, EBS IOPS, disk throughput, disk IOPS, network throughput, and network PPS. The performance risk of the recommended instance is calculated as the maximum performance risk score across the analyzed resource specifications.<br>The value ranges from `0` - `4`, with `0` meaning that the recommended resource is predicted to always provide enough hardware capability. The higher the performance risk is, the more likely you should validate whether the recommendation will meet the performance requirements of your workload before migrating your resource. |
| `rank` | integer | no | model default `0` | The rank of the instance recommendation option.<br>The top recommendation option is ranked as `1`. |
| `savingsOpportunity` | [SavingsOpportunity](shapes-2.md#savingsopportunity) | no |  | An object that describes the savings opportunity for the instance recommendation option. Savings opportunity includes the estimated monthly savings amount and percentage. |
| `savingsOpportunityAfterDiscounts` | [InstanceSavingsOpportunityAfterDiscounts](shapes-1.md#instancesavingsopportunityafterdiscounts) | no |  | An object that describes the savings opportunity for the instance recommendation option that includes Savings Plans and Reserved Instances discounts. Savings opportunity includes the estimated monthly savings and percentage. |
| `migrationEffort` | [MigrationEffort](shapes-2.md#migrationeffort) | no |  | The level of effort required to migrate from the current instance type to the recommended instance type.<br>For example, the migration effort is `Low` if Amazon EMR is the inferred workload type and an Amazon Web Services Graviton instance type is recommended. The migration effort is `Medium` if a workload type couldn't be inferred but an Amazon Web Services Graviton instance type is recommended. The migration effort is `VeryLow` if both the current and recommended instance types are of the same CPU architecture. |

### LambdaEffectiveRecommendationPreferences

- Kind: structure
- Describes the effective recommendation preferences for Lambda functions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `savingsEstimationMode` | [LambdaSavingsEstimationMode](shapes-2.md#lambdasavingsestimationmode) | no |  | Describes the savings estimation mode applied for calculating savings opportunity for Lambda functions. |

### LambdaFunctionMemoryRecommendationOption

- Kind: structure
- Describes a recommendation option for an Lambda function.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rank` | integer | no | model default `0` | The rank of the function recommendation option.<br>The top recommendation option is ranked as `1`. |
| `memorySize` | integer | no | model default `0` | The memory size, in MB, of the function recommendation option. |
| `projectedUtilizationMetrics` | list<[LambdaFunctionMemoryProjectedMetric](shapes-1.md#lambdafunctionmemoryprojectedmetric)> | no |  | An array of objects that describe the projected utilization metrics of the function recommendation option. |
| `savingsOpportunity` | [SavingsOpportunity](shapes-2.md#savingsopportunity) | no |  | An object that describes the savings opportunity for the Lambda function recommendation option. Savings opportunity includes the estimated monthly savings amount and percentage. |
| `savingsOpportunityAfterDiscounts` | [LambdaSavingsOpportunityAfterDiscounts](shapes-2.md#lambdasavingsopportunityafterdiscounts) | no |  | An object that describes the savings opportunity for the Lambda recommendation option which includes Saving Plans discounts. Savings opportunity includes the estimated monthly savings and percentage. |

### LambdaFunctionRecommendation

- Kind: structure
- Describes an Lambda function recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `functionArn` | string | no |  | The Amazon Resource Name (ARN) of the current function. |
| `functionVersion` | string | no |  | The version number of the current function. |
| `accountId` | string | no |  | The Amazon Web Services account ID of the function. |
| `currentMemorySize` | integer | no | model default `0` | The amount of memory, in MB, that's allocated to the current function. |
| `numberOfInvocations` | long | no | model default `0` | The number of times your function code was applied during the look-back period. |
| `utilizationMetrics` | list<[LambdaFunctionUtilizationMetric](shapes-2.md#lambdafunctionutilizationmetric)> | no |  | An array of objects that describe the utilization metrics of the function. |
| `lookbackPeriodInDays` | double | no | model default `0` | The number of days for which utilization metrics were analyzed for the function. |
| `lastRefreshTimestamp` | timestamp | no |  | The timestamp of when the function recommendation was last generated. |
| `finding` | [LambdaFunctionRecommendationFinding](shapes-1.md#lambdafunctionrecommendationfinding) | no |  | The finding classification of the function.<br>Findings for functions include:<br>- `Optimized` — The function is correctly provisioned to run your workload based on its current configuration and its utilization history. This finding classification does not include finding reason codes.<br>- `NotOptimized` — The function is performing at a higher level (over-provisioned) or at a lower level (under-provisioned) than required for your workload because its current configuration is not optimal. Over-provisioned resources might lead to unnecessary infrastructure cost, and under-provisioned resources might lead to poor application performance. This finding classification can include the `MemoryUnderprovisioned` and `MemoryUnderprovisioned` finding reason codes.<br>- `Unavailable` — Compute Optimizer was unable to generate a recommendation for the function. This could be because the function has not accumulated sufficient metric data, or the function does not qualify for a recommendation. This finding classification can include the `InsufficientData` and `Inconclusive` finding reason codes.<br>Note:<br>Functions with a finding of unavailable are not returned unless you specify the `filter` parameter with a value of `Unavailable` in your `GetLambdaFunctionRecommendations` request. |
| `findingReasonCodes` | list<[LambdaFunctionRecommendationFindingReasonCode](shapes-1.md#lambdafunctionrecommendationfindingreasoncode)> | no |  | The reason for the finding classification of the function.<br>Note:<br>Functions that have a finding classification of `Optimized` don't have a finding reason code.<br>Finding reason codes for functions include:<br>- `MemoryOverprovisioned` — The function is over-provisioned when its memory configuration can be sized down while still meeting the performance requirements of your workload. An over-provisioned function might lead to unnecessary infrastructure cost. This finding reason code is part of the `NotOptimized` finding classification.<br>- `MemoryUnderprovisioned` — The function is under-provisioned when its memory configuration doesn't meet the performance requirements of the workload. An under-provisioned function might lead to poor application performance. This finding reason code is part of the `NotOptimized` finding classification.<br>- `InsufficientData` — The function does not have sufficient metric data for Compute Optimizer to generate a recommendation. For more information, see the [Supported resources and requirements](https://docs.aws.amazon.com/compute-optimizer/latest/ug/requirements.html) in the Compute Optimizer User Guide. This finding reason code is part of the `Unavailable` finding classification.<br>- `Inconclusive` — The function does not qualify for a recommendation because Compute Optimizer cannot generate a recommendation with a high degree of confidence. This finding reason code is part of the `Unavailable` finding classification. |
| `memorySizeRecommendationOptions` | list<[LambdaFunctionMemoryRecommendationOption](shapes-2.md#lambdafunctionmemoryrecommendationoption)> | no |  | An array of objects that describe the memory configuration recommendation options for the function. |
| `currentPerformanceRisk` | [CurrentPerformanceRisk](shapes-1.md#currentperformancerisk) | no |  | The risk of the current Lambda function not meeting the performance needs of its workloads. The higher the risk, the more likely the current Lambda function requires more memory. |
| `effectiveRecommendationPreferences` | [LambdaEffectiveRecommendationPreferences](shapes-2.md#lambdaeffectiverecommendationpreferences) | no |  | Describes the effective recommendation preferences for Lambda functions. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags assigned to your Lambda function recommendations. |

### LambdaFunctionUtilizationMetric

- Kind: structure
- Describes a utilization metric of an Lambda function.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [LambdaFunctionMetricName](shapes-1.md#lambdafunctionmetricname) | no |  | The name of the utilization metric.<br>The following utilization metrics are available:<br>- `Duration` - The amount of time that your function code spends processing an event.<br>- `Memory` - The amount of memory used per invocation. |
| `statistic` | [LambdaFunctionMetricStatistic](shapes-1.md#lambdafunctionmetricstatistic) | no |  | The statistic of the utilization metric.<br>The Compute Optimizer API, Command Line Interface (CLI), and SDKs return utilization metrics using only the `Maximum` statistic, which is the highest value observed during the specified period.<br>The Compute Optimizer console displays graphs for some utilization metrics using the `Average` statistic, which is the value of `Sum` / `SampleCount` during the specified period. For more information, see [Viewing resource recommendations](https://docs.aws.amazon.com/compute-optimizer/latest/ug/viewing-recommendations.html) in the Compute Optimizer User Guide. You can also get averaged utilization metric data for your resources using Amazon CloudWatch. For more information, see the [Amazon CloudWatch User Guide](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html). |
| `value` | double | no | model default `0` | The value of the utilization metric. |

### LambdaSavingsEstimationMode

- Kind: structure
- Describes the savings estimation used for calculating savings opportunity for Lambda functions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | [LambdaSavingsEstimationModeSource](shapes-2.md#lambdasavingsestimationmodesource) | no |  | Describes the source for calculation of savings opportunity for Lambda functions. |

### LambdaSavingsEstimationModeSource

- Kind: enum

| Value | Description |
|---|---|
| `PublicPricing` |  |
| `CostExplorerRightsizing` |  |
| `CostOptimizationHub` |  |

### LambdaSavingsOpportunityAfterDiscounts

- Kind: structure
- Describes the savings opportunity for Lambda functions recommendations after applying Savings Plans discounts.<br>Savings opportunity represents the estimated monthly savings after applying Savings Plans discounts. You can achieve this by implementing a given Compute Optimizer recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `savingsOpportunityPercentage` | double | no | model default `0` | The estimated monthly savings possible as a percentage of monthly cost by adopting Compute Optimizer’s Lambda function recommendations. This includes any applicable Savings Plans discounts. |
| `estimatedMonthlySavings` | [LambdaEstimatedMonthlySavings](shapes-1.md#lambdaestimatedmonthlysavings) | no |  | The estimated monthly savings possible by adopting Compute Optimizer’s Lambda function recommendations. This includes any applicable Savings Plans discounts. |

### LicenseConfiguration

- Kind: structure
- Describes the configuration of a license for an Amazon EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `numberOfCores` | integer | no | model default `0` | The current number of cores associated with the instance. |
| `instanceType` | string | no |  | The instance type used in the license. |
| `operatingSystem` | string | no |  | The operating system of the instance. |
| `licenseEdition` | [LicenseEdition](shapes-2.md#licenseedition) | no |  | The edition of the license for the application that runs on the instance. |
| `licenseName` | [LicenseName](shapes-2.md#licensename) | no |  | The name of the license for the application that runs on the instance. |
| `licenseModel` | [LicenseModel](shapes-2.md#licensemodel) | no |  | The license type associated with the instance. |
| `licenseVersion` | string | no |  | The version of the license for the application that runs on the instance. |
| `metricsSource` | list<[MetricSource](shapes-2.md#metricsource)> | no |  | The list of metric sources required to generate recommendations for commercial software licenses. |

### LicenseEdition

- Kind: enum

| Value | Description |
|---|---|
| `Enterprise` |  |
| `Standard` |  |
| `Free` |  |
| `NoLicenseEditionFound` |  |

### LicenseFinding

- Kind: enum

| Value | Description |
|---|---|
| `InsufficientMetrics` |  |
| `Optimized` |  |
| `NotOptimized` |  |

### LicenseFindingReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `InvalidCloudWatchApplicationInsightsSetup` |  |
| `CloudWatchApplicationInsightsError` |  |
| `LicenseOverprovisioned` |  |
| `Optimized` |  |

### LicenseModel

- Kind: enum

| Value | Description |
|---|---|
| `LicenseIncluded` |  |
| `BringYourOwnLicense` |  |

### LicenseName

- Kind: enum

| Value | Description |
|---|---|
| `SQLServer` |  |

### LicenseRecommendation

- Kind: structure
- Describes a license recommendation for an EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | no |  | The ARN that identifies the Amazon EC2 instance. |
| `accountId` | string | no |  | The Amazon Web Services account ID of the license. |
| `currentLicenseConfiguration` | [LicenseConfiguration](shapes-2.md#licenseconfiguration) | no |  | An object that describes the current configuration of an instance that runs on a license. |
| `lookbackPeriodInDays` | double | no | model default `0` | The number of days for which utilization metrics were analyzed for an instance that runs on a license. |
| `lastRefreshTimestamp` | timestamp | no |  | The timestamp of when the license recommendation was last generated. |
| `finding` | [LicenseFinding](shapes-2.md#licensefinding) | no |  | The finding classification for an instance that runs on a license.<br>Findings include:<br>- `InsufficentMetrics` — When Compute Optimizer detects that your CloudWatch Application Insights isn't enabled or is enabled with insufficient permissions.<br>- `NotOptimized` — When Compute Optimizer detects that your EC2 infrastructure isn't using any of the SQL server license features you're paying for, a license is considered not optimized.<br>- `Optimized` — When Compute Optimizer detects that all specifications of your license meet the performance requirements of your workload. |
| `findingReasonCodes` | list<[LicenseFindingReasonCode](shapes-2.md#licensefindingreasoncode)> | no |  | The reason for the finding classification for an instance that runs on a license.<br>Finding reason codes include:<br>- `Optimized` — All specifications of your license meet the performance requirements of your workload.<br>- `LicenseOverprovisioned` — A license is considered over-provisioned when your license can be downgraded while still meeting the performance requirements of your workload.<br>- `InvalidCloudwatchApplicationInsights` — CloudWatch Application Insights isn't configured properly.<br>- `CloudwatchApplicationInsightsError` — There is a CloudWatch Application Insights error. |
| `licenseRecommendationOptions` | list<[LicenseRecommendationOption](shapes-2.md#licenserecommendationoption)> | no |  | An array of objects that describe the license recommendation options. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags assigned to an EC2 instance. |

### LicenseRecommendationFilter

- Kind: structure
- Describes a filter that returns a more specific list of license recommendations. Use this filter with the `GetLicenseRecommendation` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [LicenseRecommendationFilterName](shapes-2.md#licenserecommendationfiltername) | no |  | The name of the filter.<br>Specify `Finding` to return recommendations with a specific finding classification.<br>Specify `FindingReasonCode` to return recommendations with a specific finding reason code.<br>You can filter your license recommendations by `tag:key` and `tag-key` tags.<br>A `tag:key` is a key and value combination of a tag assigned to your license recommendations. Use the tag key in the filter name and the tag value as the filter value. For example, to find all license recommendations that have a tag with the key of `Owner` and the value of `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>A `tag-key` is the key of a tag assigned to your license recommendations. Use this filter to find all of your license recommendations that have a tag with a specific key. This doesn’t consider the tag value. For example, you can find your license recommendations with a tag key value of `Owner` or without any tag keys assigned. |
| `values` | list<string> | no |  | The value of the filter.<br>The valid values for this parameter are as follows, depending on what you specify for the `name` parameter:<br>- If you specify the `name` parameter as `Finding`, then specify `Optimized`, `NotOptimized`, or `InsufficentMetrics`.<br>- If you specify the `name` parameter as `FindingReasonCode`, then specify `Optimized`, `LicenseOverprovisioned`, `InvalidCloudwatchApplicationInsights`, or `CloudwatchApplicationInsightsError`. |

### LicenseRecommendationFilterName

- Kind: enum

| Value | Description |
|---|---|
| `Finding` |  |
| `FindingReasonCode` |  |
| `LicenseName` |  |

### LicenseRecommendationOption

- Kind: structure
- Describes the recommendation options for licenses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rank` | integer | no | model default `0` | The rank of the license recommendation option.<br>The top recommendation option is ranked as `1`. |
| `operatingSystem` | string | no |  | The operating system of a license recommendation option. |
| `licenseEdition` | [LicenseEdition](shapes-2.md#licenseedition) | no |  | The recommended edition of the license for the application that runs on the instance. |
| `licenseModel` | [LicenseModel](shapes-2.md#licensemodel) | no |  | The recommended license type associated with the instance. |
| `savingsOpportunity` | [SavingsOpportunity](shapes-2.md#savingsopportunity) | no |  |  |

### LimitExceededException

- Kind: structure (error, client, HTTP 400)
- The request exceeds a limit of the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LookBackPeriodPreference

- Kind: enum

| Value | Description |
|---|---|
| `DAYS_14` |  |
| `DAYS_32` |  |
| `DAYS_93` |  |

### MemorySizeConfiguration

- Kind: structure
- The memory size configurations of a container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `memory` | integer | no |  | The amount of memory in the container. |
| `memoryReservation` | integer | no |  | The limit of memory reserve for the container. |

### MetricName

- Kind: enum

| Value | Description |
|---|---|
| `Cpu` |  |
| `Memory` |  |
| `EBS_READ_OPS_PER_SECOND` |  |
| `EBS_WRITE_OPS_PER_SECOND` |  |
| `EBS_READ_BYTES_PER_SECOND` |  |
| `EBS_WRITE_BYTES_PER_SECOND` |  |
| `DISK_READ_OPS_PER_SECOND` |  |
| `DISK_WRITE_OPS_PER_SECOND` |  |
| `DISK_READ_BYTES_PER_SECOND` |  |
| `DISK_WRITE_BYTES_PER_SECOND` |  |
| `NETWORK_IN_BYTES_PER_SECOND` |  |
| `NETWORK_OUT_BYTES_PER_SECOND` |  |
| `NETWORK_PACKETS_IN_PER_SECOND` |  |
| `NETWORK_PACKETS_OUT_PER_SECOND` |  |
| `GPU_PERCENTAGE` |  |
| `GPU_MEMORY_PERCENTAGE` |  |

### MetricSource

- Kind: structure
- The list of metric sources required to generate recommendations for commercial software licenses.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `provider` | [MetricSourceProvider](shapes-2.md#metricsourceprovider) | no |  | The name of the metric source provider. |
| `providerArn` | string | no |  | The ARN of the metric source provider. |

### MetricSourceProvider

- Kind: enum

| Value | Description |
|---|---|
| `CloudWatchApplicationInsights` |  |

### MetricStatistic

- Kind: enum

| Value | Description |
|---|---|
| `Maximum` |  |
| `Average` |  |

### MigrationEffort

- Kind: enum

| Value | Description |
|---|---|
| `VeryLow` |  |
| `Low` |  |
| `Medium` |  |
| `High` |  |

### MissingAuthenticationToken

- Kind: structure (error, client, HTTP 403)
- The request must contain either a valid (registered) Amazon Web Services access key ID or X.509 certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### OptInRequiredException

- Kind: structure (error, client, HTTP 403)
- The account is not opted in to Compute Optimizer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Order

- Kind: enum

| Value | Description |
|---|---|
| `Asc` |  |
| `Desc` |  |

### OrderBy

- Kind: structure
- Describes how the recommendations are ordered.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dimension` | [Dimension](shapes-1.md#dimension) | no |  | The dimension values to sort the recommendations. |
| `order` | [Order](shapes-2.md#order) | no |  | The order to sort the recommendations. |

### PlatformDifference

- Kind: enum

| Value | Description |
|---|---|
| `Hypervisor` |  |
| `NetworkInterface` |  |
| `StorageInterface` |  |
| `InstanceStoreAvailability` |  |
| `VirtualizationType` |  |
| `Architecture` |  |

### PreferredResource

- Kind: structure
- The preference to control which resource type values are considered when generating rightsizing recommendations. You can specify this preference as a combination of include and exclude lists. You must specify either an `includeList` or `excludeList`. If the preference is an empty set of resource type values, an error occurs. For more information, see [Rightsizing recommendation preferences](https://docs.aws.amazon.com/compute-optimizer/latest/ug/rightsizing-preferences.html) in the Compute Optimizer User Guide.<br>Note:<br>- This preference is only available for the Amazon EC2 instance and Auto Scaling group resource types.<br>- Compute Optimizer only supports the customization of `Ec2InstanceTypes`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [PreferredResourceName](shapes-2.md#preferredresourcename) | no |  | The type of preferred resource to customize.<br>Note:<br>Compute Optimizer only supports the customization of `Ec2InstanceTypes`. |
| `includeList` | list<string> | no |  | The preferred resource type values to include in the recommendation candidates. You can specify the exact resource type value, such as m5.large, or use wild card expressions, such as m5. If this isn’t specified, all supported resources are included by default. You can specify up to 1000 values in this list. |
| `excludeList` | list<string> | no |  | The preferred resource type values to exclude from the recommendation candidates. If this isn’t specified, all supported resources are included by default. You can specify up to 1000 values in this list. |

### PreferredResourceName

- Kind: enum

| Value | Description |
|---|---|
| `Ec2InstanceTypes` |  |

### ProjectedMetric

- Kind: structure
- Describes a projected utilization metric of a recommendation option, such as an Amazon EC2 instance. This represents the projected utilization of a recommendation option had you used that resource during the analyzed period.<br>Compare the utilization metric data of your resource against its projected utilization metric data to determine the performance difference between your current resource and the recommended option.<br>Note:<br>The `Cpu`, `Memory`, `GPU`, and `GPU_MEMORY` metrics are the only projected utilization metrics returned when you run the GetEC2RecommendationProjectedMetrics action. Additionally, these metrics are only returned for resources with the unified CloudWatch agent installed on them. For more information, see [Enabling Memory Utilization with the CloudWatch Agent](https://docs.aws.amazon.com/compute-optimizer/latest/ug/metrics.html#cw-agent) and [Enabling NVIDIA GPU utilization with the CloudWatch Agent](https://docs.aws.amazon.com/compute-optimizer/latest/ug/metrics.html#nvidia-cw-agent).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [MetricName](shapes-2.md#metricname) | no |  | The name of the projected utilization metric.<br>The following projected utilization metrics are returned:<br>- `Cpu` - The projected percentage of allocated EC2 compute units that would be in use on the recommendation option had you used that resource during the analyzed period. This metric identifies the processing power required to run an application on the recommendation option.<br>Depending on the instance type, tools in your operating system can show a lower percentage than CloudWatch when the instance is not allocated a full processor core.<br>- `Memory` - The percentage of memory that would be in use on the recommendation option had you used that resource during the analyzed period. This metric identifies the amount of memory required to run an application on the recommendation option.<br>Units: Percent<br>Note:<br>The `Memory` metric is only returned for resources with the unified CloudWatch agent installed on them. For more information, see [Enabling Memory Utilization with the CloudWatch Agent](https://docs.aws.amazon.com/compute-optimizer/latest/ug/metrics.html#cw-agent).<br>- `GPU` - The projected percentage of allocated GPUs if you adjust your configurations to Compute Optimizer's recommendation option.<br>- `GPU_MEMORY` - The projected percentage of total GPU memory if you adjust your configurations to Compute Optimizer's recommendation option.<br>Note:<br>The `GPU` and `GPU_MEMORY` metrics are only returned for resources with the unified CloudWatch Agent installed on them. For more information, see [Enabling NVIDIA GPU utilization with the CloudWatch Agent](https://docs.aws.amazon.com/compute-optimizer/latest/ug/metrics.html#nvidia-cw-agent). |
| `timestamps` | list<timestamp> | no |  | The timestamps of the projected utilization metric. |
| `values` | list<double> | no |  | The values of the projected utilization metrics. |

### RDSCurrentInstancePerformanceRisk

- Kind: enum

| Value | Description |
|---|---|
| `VeryLow` |  |
| `Low` |  |
| `Medium` |  |
| `High` |  |

### RDSDBInstanceRecommendationOption

- Kind: structure
- Describes the recommendation options for a DB instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dbInstanceClass` | string | no |  | Describes the DB instance class recommendation option for your Amazon Aurora or RDS database. |
| `projectedUtilizationMetrics` | list<[RDSDBUtilizationMetric](shapes-2.md#rdsdbutilizationmetric)> | no |  | An array of objects that describe the projected utilization metrics of the DB instance recommendation option. |
| `performanceRisk` | double | no | range 0..4; model default `0` | The performance risk of the DB instance recommendation option. |
| `rank` | integer | no | model default `0` | The rank identifier of the DB instance recommendation option. |
| `savingsOpportunity` | [SavingsOpportunity](shapes-2.md#savingsopportunity) | no |  |  |
| `savingsOpportunityAfterDiscounts` | [RDSInstanceSavingsOpportunityAfterDiscounts](shapes-2.md#rdsinstancesavingsopportunityafterdiscounts) | no |  | Describes the savings opportunity for Amazon Aurora and RDS database recommendations or for the recommendation option.<br>Savings opportunity represents the estimated monthly savings after applying Savings Plans discounts. You can achieve this by implementing a given Compute Optimizer recommendation. |

### RDSDBMetricName

- Kind: enum

| Value | Description |
|---|---|
| `CPU` |  |
| `Memory` |  |
| `EBSVolumeStorageSpaceUtilization` |  |
| `NetworkReceiveThroughput` |  |
| `NetworkTransmitThroughput` |  |
| `EBSVolumeReadIOPS` |  |
| `EBSVolumeWriteIOPS` |  |
| `EBSVolumeReadThroughput` |  |
| `EBSVolumeWriteThroughput` |  |
| `DatabaseConnections` |  |
| `StorageNetworkReceiveThroughput` |  |
| `StorageNetworkTransmitThroughput` |  |
| `AuroraMemoryHealthState` |  |
| `AuroraMemoryNumDeclinedSql` |  |
| `AuroraMemoryNumKillConnTotal` |  |
| `AuroraMemoryNumKillQueryTotal` |  |
| `ReadIOPSEphemeralStorage` |  |
| `WriteIOPSEphemeralStorage` |  |
| `VolumeReadIOPs` |  |
| `VolumeBytesUsed` |  |
| `VolumeWriteIOPs` |  |

### RDSDBMetricStatistic

- Kind: enum

| Value | Description |
|---|---|
| `Maximum` |  |
| `Minimum` |  |
| `Average` |  |

### RDSDBRecommendation

- Kind: structure
- Describes an Amazon Aurora and RDS database recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | no |  | The ARN of the current Amazon Aurora or RDS database.<br>The following is the format of the ARN:<br>`arn:aws:rds:{region}:{accountId}:db:{resourceName}` |
| `accountId` | string | no |  | The Amazon Web Services account ID of the Amazon Aurora or RDS database. |
| `engine` | string | no |  | The engine of the DB instance. |
| `engineVersion` | string | no |  | The database engine version. |
| `promotionTier` | integer | no |  | The promotion tier for the Aurora instance. |
| `currentDBInstanceClass` | string | no |  | The DB instance class of the current Aurora or RDS DB instance. |
| `currentStorageConfiguration` | [DBStorageConfiguration](shapes-1.md#dbstorageconfiguration) | no |  | The configuration of the current DB storage. |
| `dbClusterIdentifier` | string | no |  | The identifier for DB cluster. |
| `idle` | [Idle](shapes-1.md#idle) | no |  | This indicates if the DB instance is idle or not. |
| `instanceFinding` | [RDSInstanceFinding](shapes-2.md#rdsinstancefinding) | no |  | The finding classification of an Amazon Aurora and RDS DB instance.<br>For more information about finding classifications, see [Finding classifications for Aurora and RDS databases](https://docs.aws.amazon.com/compute-optimizer/latest/ug/view-rds-recommendations.html#rds-recommendations-findings) in the Compute Optimizer User Guide. |
| `storageFinding` | [RDSStorageFinding](shapes-2.md#rdsstoragefinding) | no |  | The finding classification of Amazon RDS DB instance storage.<br>For more information about finding classifications, see [Finding classifications for Aurora and RDS databases](https://docs.aws.amazon.com/compute-optimizer/latest/ug/view-rds-recommendations.html#rds-recommendations-findings) in the Compute Optimizer User Guide. |
| `instanceFindingReasonCodes` | list<[RDSInstanceFindingReasonCode](shapes-2.md#rdsinstancefindingreasoncode)> | no |  | The reason for the finding classification of a DB instance. |
| `currentInstancePerformanceRisk` | [RDSCurrentInstancePerformanceRisk](shapes-2.md#rdscurrentinstanceperformancerisk) | no |  | The performance risk for the current DB instance. |
| `currentStorageEstimatedMonthlyVolumeIOPsCostVariation` | [RDSEstimatedMonthlyVolumeIOPsCostVariation](shapes-2.md#rdsestimatedmonthlyvolumeiopscostvariation) | no |  | The level of variation in monthly I/O costs for the current DB storage configuration. |
| `storageFindingReasonCodes` | list<[RDSStorageFindingReasonCode](shapes-2.md#rdsstoragefindingreasoncode)> | no |  | The reason for the finding classification of RDS DB instance storage. |
| `instanceRecommendationOptions` | list<[RDSDBInstanceRecommendationOption](shapes-2.md#rdsdbinstancerecommendationoption)> | no |  | An array of objects that describe the recommendation options for the RDS DB instance. |
| `storageRecommendationOptions` | list<[RDSDBStorageRecommendationOption](shapes-2.md#rdsdbstoragerecommendationoption)> | no |  | An array of objects that describe the recommendation options for DB instance storage. |
| `utilizationMetrics` | list<[RDSDBUtilizationMetric](shapes-2.md#rdsdbutilizationmetric)> | no |  | An array of objects that describe the utilization metrics of the DB instance. |
| `effectiveRecommendationPreferences` | [RDSEffectiveRecommendationPreferences](shapes-2.md#rdseffectiverecommendationpreferences) | no |  | Describes the effective recommendation preferences for DB instances. |
| `lookbackPeriodInDays` | double | no | model default `0` | The number of days the DB instance utilization metrics were analyzed. |
| `lastRefreshTimestamp` | timestamp | no |  | The timestamp of when the DB instance recommendation was last generated. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags assigned to your DB instance recommendations. |

### RDSDBRecommendationFilter

- Kind: structure
- Describes a filter that returns a more specific list of DB instance recommendations. Use this filter with the GetECSServiceRecommendations action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [RDSDBRecommendationFilterName](shapes-2.md#rdsdbrecommendationfiltername) | no |  | The name of the filter.<br>Specify `Finding` to return recommendations with a specific finding classification.<br>You can filter your DB instance recommendations by `tag:key` and `tag-key` tags.<br>A `tag:key` is a key and value combination of a tag assigned to your DB instance recommendations. Use the tag key in the filter name and the tag value as the filter value. For example, to find all DB instance recommendations that have a tag with the key of `Owner` and the value of `TeamA`, specify `tag:Owner` for the filter name and `TeamA` for the filter value.<br>A `tag-key` is the key of a tag assigned to your DB instance recommendations. Use this filter to find all of your DB instance recommendations that have a tag with a specific key. This doesn’t consider the tag value. For example, you can find your DB instance recommendations with a tag key value of `Owner` or without any tag keys assigned. |
| `values` | list<string> | no |  | The value of the filter. |

### RDSDBRecommendationFilterName

- Kind: enum

| Value | Description |
|---|---|
| `InstanceFinding` |  |
| `InstanceFindingReasonCode` |  |
| `StorageFinding` |  |
| `StorageFindingReasonCode` |  |
| `Idle` |  |

### RDSDBStorageRecommendationOption

- Kind: structure
- Describes the recommendation options for DB storage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `storageConfiguration` | [DBStorageConfiguration](shapes-1.md#dbstorageconfiguration) | no |  | The recommended storage configuration. |
| `rank` | integer | no | model default `0` | The rank identifier of the DB storage recommendation option. |
| `savingsOpportunity` | [SavingsOpportunity](shapes-2.md#savingsopportunity) | no |  |  |
| `savingsOpportunityAfterDiscounts` | [RDSStorageSavingsOpportunityAfterDiscounts](shapes-2.md#rdsstoragesavingsopportunityafterdiscounts) | no |  | Describes the savings opportunity for DB storage recommendations or for the recommendation option.<br>Savings opportunity represents the estimated monthly savings after applying Savings Plans discounts. You can achieve this by implementing a given Compute Optimizer recommendation. |
| `estimatedMonthlyVolumeIOPsCostVariation` | [RDSEstimatedMonthlyVolumeIOPsCostVariation](shapes-2.md#rdsestimatedmonthlyvolumeiopscostvariation) | no |  | The projected level of variation in monthly I/O costs for the DB storage recommendation option. |

### RDSDBUtilizationMetric

- Kind: structure
- Describes the utilization metric of an Amazon Aurora and RDS database.<br>To determine the performance difference between your current DB instance and the recommended option, compare the utilization metric data of your service against its projected utilization metric data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [RDSDBMetricName](shapes-2.md#rdsdbmetricname) | no |  | The name of the utilization metric. |
| `statistic` | [RDSDBMetricStatistic](shapes-2.md#rdsdbmetricstatistic) | no |  | The statistic of the utilization metric.<br>The Compute Optimizer API, Command Line Interface (CLI), and SDKs return utilization metrics using only the `Maximum` statistic, which is the highest value observed during the specified period.<br>The Compute Optimizer console displays graphs for some utilization metrics using the `Average` statistic, which is the value of `Sum` / `SampleCount` during the specified period. For more information, see [Viewing resource recommendations](https://docs.aws.amazon.com/compute-optimizer/latest/ug/viewing-recommendations.html) in the Compute Optimizer User Guide. You can also get averaged utilization metric data for your resources using Amazon CloudWatch. For more information, see the [Amazon CloudWatch User Guide](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html). |
| `value` | double | no | model default `0` | The value of the utilization metric. |

### RDSDatabaseProjectedMetric

- Kind: structure
- Describes the projected metrics of an Amazon Aurora and RDS database recommendation option.<br>To determine the performance difference between your current Amazon Aurora and RDS database and the recommended option, compare the metric data of your service against its projected metric data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [RDSDBMetricName](shapes-2.md#rdsdbmetricname) | no |  | The name of the projected metric. |
| `timestamps` | list<timestamp> | no |  | The timestamps of the projected metric. |
| `values` | list<double> | no |  | The values for the projected metric. |

### RDSDatabaseRecommendedOptionProjectedMetric

- Kind: structure
- Describes the projected metrics of an Amazon Aurora and RDS database recommendation option.<br>To determine the performance difference between your current Amazon Aurora and RDS database and the recommended option, compare the metric data of your service against its projected metric data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recommendedDBInstanceClass` | string | no |  | The recommended DB instance class for the Amazon Aurora or RDS database. |
| `rank` | integer | no | model default `0` | The rank identifier of the Amazon Aurora or RDS DB instance recommendation option. |
| `projectedMetrics` | list<[RDSDatabaseProjectedMetric](shapes-2.md#rdsdatabaseprojectedmetric)> | no |  | An array of objects that describe the projected metric. |

### RDSEffectiveRecommendationPreferences

- Kind: structure
- Describes the effective recommendation preferences for Amazon Aurora and RDS databases.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cpuVendorArchitectures` | list<[CpuVendorArchitecture](shapes-1.md#cpuvendorarchitecture)> | no |  | Describes the CPU vendor and architecture for DB instance recommendations. |
| `enhancedInfrastructureMetrics` | [EnhancedInfrastructureMetrics](shapes-1.md#enhancedinfrastructuremetrics) | no |  | Describes the activation status of the enhanced infrastructure metrics preference.<br>A status of `Active` confirms that the preference is applied in the latest recommendation refresh, and a status of `Inactive` confirms that it's not yet applied to recommendations.<br>For more information, see [Enhanced infrastructure metrics](https://docs.aws.amazon.com/compute-optimizer/latest/ug/enhanced-infrastructure-metrics.html) in the Compute Optimizer User Guide. |
| `lookBackPeriod` | [LookBackPeriodPreference](shapes-2.md#lookbackperiodpreference) | no |  | The number of days the utilization metrics of the DB instance are analyzed. |
| `savingsEstimationMode` | [RDSSavingsEstimationMode](shapes-2.md#rdssavingsestimationmode) | no |  | Describes the savings estimation mode preference applied for calculating savings opportunity for DB instances. |

### RDSEstimatedMonthlyVolumeIOPsCostVariation

- Kind: enum

| Value | Description |
|---|---|
| `None` |  |
| `Low` |  |
| `Medium` |  |
| `High` |  |

### RDSInstanceEstimatedMonthlySavings

- Kind: structure
- Describes the estimated monthly savings possible for DB instances by adopting Compute Optimizer recommendations. This is based on DB instance pricing after applying Savings Plans discounts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `currency` | [Currency](shapes-1.md#currency) | no |  | The currency of the estimated monthly savings. |
| `value` | double | no | model default `0` | The value of the estimated monthly savings for DB instances. |

### RDSInstanceFinding

- Kind: enum

| Value | Description |
|---|---|
| `Optimized` |  |
| `Underprovisioned` |  |
| `Overprovisioned` |  |

### RDSInstanceFindingReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `CPUOverprovisioned` |  |
| `NetworkBandwidthOverprovisioned` |  |
| `EBSIOPSOverprovisioned` |  |
| `EBSIOPSUnderprovisioned` |  |
| `EBSThroughputOverprovisioned` |  |
| `CPUUnderprovisioned` |  |
| `NetworkBandwidthUnderprovisioned` |  |
| `EBSThroughputUnderprovisioned` |  |
| `NewGenerationDBInstanceClassAvailable` |  |
| `NewEngineVersionAvailable` |  |
| `DBClusterWriterUnderprovisioned` |  |
| `MemoryUnderprovisioned` |  |
| `InstanceStorageReadIOPSUnderprovisioned` |  |
| `InstanceStorageWriteIOPSUnderprovisioned` |  |

### RDSInstanceSavingsOpportunityAfterDiscounts

- Kind: structure
- Describes the savings opportunity for DB instance recommendations after applying Savings Plans discounts.<br>Savings opportunity represents the estimated monthly savings after applying Savings Plans discounts. You can achieve this by implementing a given Compute Optimizer recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `savingsOpportunityPercentage` | double | no | model default `0` | The estimated monthly savings possible as a percentage of monthly cost by adopting Compute Optimizer’s DB instance recommendations. This includes any applicable Savings Plans discounts. |
| `estimatedMonthlySavings` | [RDSInstanceEstimatedMonthlySavings](shapes-2.md#rdsinstanceestimatedmonthlysavings) | no |  | The estimated monthly savings possible by adopting Compute Optimizer’s DB instance recommendations. This includes any applicable Savings Plans discounts. |

### RDSSavingsEstimationMode

- Kind: structure
- Describes the savings estimation mode used for calculating savings opportunity for DB instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | [RDSSavingsEstimationModeSource](shapes-2.md#rdssavingsestimationmodesource) | no |  | Describes the source for calculating the savings opportunity for DB instances. |

### RDSSavingsEstimationModeSource

- Kind: enum

| Value | Description |
|---|---|
| `PublicPricing` |  |
| `CostExplorerRightsizing` |  |
| `CostOptimizationHub` |  |

### RDSStorageEstimatedMonthlySavings

- Kind: structure
- Describes the estimated monthly savings possible for DB instance storage by adopting Compute Optimizer recommendations. This is based on DB instance pricing after applying Savings Plans discounts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `currency` | [Currency](shapes-1.md#currency) | no |  | The currency of the estimated monthly savings. |
| `value` | double | no | model default `0` | The value of the estimated monthly savings for DB instance storage. |

### RDSStorageFinding

- Kind: enum

| Value | Description |
|---|---|
| `Optimized` |  |
| `Underprovisioned` |  |
| `Overprovisioned` |  |
| `NotOptimized` |  |

### RDSStorageFindingReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `EBSVolumeAllocatedStorageUnderprovisioned` |  |
| `EBSVolumeThroughputUnderprovisioned` |  |
| `EBSVolumeIOPSOverprovisioned` |  |
| `EBSVolumeThroughputOverprovisioned` |  |
| `NewGenerationStorageTypeAvailable` |  |
| `DBClusterStorageOptionAvailable` |  |
| `DBClusterStorageSavingsAvailable` |  |

### RDSStorageSavingsOpportunityAfterDiscounts

- Kind: structure
- Describes the savings opportunity for Amazon RDS storage recommendations after applying Savings Plans discounts.<br>Savings opportunity represents the estimated monthly savings after applying Savings Plans discounts. You can achieve this by implementing a given Compute Optimizer recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `savingsOpportunityPercentage` | double | no | model default `0` | The estimated monthly savings possible as a percentage of monthly cost by adopting Compute Optimizer’s DB instance storage recommendations. This includes any applicable Savings Plans discounts. |
| `estimatedMonthlySavings` | [RDSStorageEstimatedMonthlySavings](shapes-2.md#rdsstorageestimatedmonthlysavings) | no |  | The estimated monthly savings possible by adopting Compute Optimizer’s DB instance storage recommendations. This includes any applicable Savings Plans discounts. |

### ReasonCodeSummary

- Kind: structure
- A summary of a finding reason code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [FindingReasonCode](shapes-1.md#findingreasoncode) | no |  | The name of the finding reason code. |
| `value` | double | no | model default `0` | The value of the finding reason code summary. |

### RecommendationExportJob

- Kind: structure
- Describes a recommendation export job.<br>Use the DescribeRecommendationExportJobs action to view your recommendation export jobs.<br>Use the ExportAutoScalingGroupRecommendations or ExportEC2InstanceRecommendations actions to request an export of your recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | no |  | The identification number of the export job. |
| `destination` | [ExportDestination](shapes-2.md#exportdestination) | no |  | An object that describes the destination of the export file. |
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | The resource type of the exported recommendations. |
| `status` | [JobStatus](shapes-1.md#jobstatus) | no |  | The status of the export job. |
| `creationTimestamp` | timestamp | no |  | The timestamp of when the export job was created. |
| `lastUpdatedTimestamp` | timestamp | no |  | The timestamp of when the export job was last updated. |
| `failureReason` | string | no |  | The reason for an export job failure. |

### RecommendationPreferenceName

- Kind: enum

| Value | Description |
|---|---|
| `EnhancedInfrastructureMetrics` |  |
| `InferredWorkloadTypes` |  |
| `ExternalMetricsPreference` |  |
| `LookBackPeriodPreference` |  |
| `PreferredResources` |  |
| `UtilizationPreferences` |  |

### RecommendationPreferences

- Kind: structure
- Describes the recommendation preferences to return in the response of a GetAutoScalingGroupRecommendations, GetEC2InstanceRecommendations, GetEC2RecommendationProjectedMetrics, GetRDSDatabaseRecommendations, and GetRDSDatabaseRecommendationProjectedMetrics request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cpuVendorArchitectures` | list<[CpuVendorArchitecture](shapes-1.md#cpuvendorarchitecture)> | no |  | Specifies the CPU vendor and architecture for Amazon EC2 instance and Auto Scaling group recommendations.<br>For example, when you specify `AWS_ARM64` with:<br>- A GetEC2InstanceRecommendations or GetAutoScalingGroupRecommendations request, Compute Optimizer returns recommendations that consist of Graviton instance types only.<br>- A GetEC2RecommendationProjectedMetrics request, Compute Optimizer returns projected utilization metrics for Graviton instance type recommendations only.<br>- A ExportEC2InstanceRecommendations or ExportAutoScalingGroupRecommendations request, Compute Optimizer exports recommendations that consist of Graviton instance types only. |

### RecommendationPreferencesDetail

- Kind: structure
- Describes a recommendation preference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scope` | [Scope](shapes-2.md#scope) | no |  | An object that describes the scope of the recommendation preference.<br>Recommendation preferences can be created at the organization level (for management accounts of an organization only), account level, and resource level. For more information, see [Activating enhanced infrastructure metrics](https://docs.aws.amazon.com/compute-optimizer/latest/ug/enhanced-infrastructure-metrics.html) in the Compute Optimizer User Guide. |
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | The target resource type of the recommendation preference to create.<br>The `Ec2Instance` option encompasses standalone instances and instances that are part of Auto Scaling groups. The `AutoScalingGroup` option encompasses only instances that are part of an Auto Scaling group. |
| `enhancedInfrastructureMetrics` | [EnhancedInfrastructureMetrics](shapes-1.md#enhancedinfrastructuremetrics) | no |  | The status of the enhanced infrastructure metrics recommendation preference.<br>When the recommendations page is refreshed, a status of `Active` confirms that the preference is applied to the recommendations, and a status of `Inactive` confirms that the preference isn't yet applied to recommendations.<br>For more information, see [Enhanced infrastructure metrics](https://docs.aws.amazon.com/compute-optimizer/latest/ug/enhanced-infrastructure-metrics.html) in the Compute Optimizer User Guide. |
| `inferredWorkloadTypes` | [InferredWorkloadTypesPreference](shapes-1.md#inferredworkloadtypespreference) | no |  | The status of the inferred workload types recommendation preference.<br>When the recommendations page is refreshed, a status of `Active` confirms that the preference is applied to the recommendations, and a status of `Inactive` confirms that the preference isn't yet applied to recommendations. |
| `externalMetricsPreference` | [ExternalMetricsPreference](shapes-1.md#externalmetricspreference) | no |  | An object that describes the external metrics recommendation preference.<br>If the preference is applied in the latest recommendation refresh, an object with a valid `source` value appears in the response. If the preference isn't applied to the recommendations already, then this object doesn't appear in the response. |
| `lookBackPeriod` | [LookBackPeriodPreference](shapes-2.md#lookbackperiodpreference) | no |  | The preference to control the number of days the utilization metrics of the Amazon Web Services resource are analyzed. If the preference isn’t set, this object is null. |
| `utilizationPreferences` | list<[UtilizationPreference](shapes-2.md#utilizationpreference)> | no |  | The preference to control the resource’s CPU utilization threshold, CPU utilization headroom, and memory utilization headroom. If the preference isn’t set, this object is null.<br>Note:<br>This preference is only available for the Amazon EC2 instance resource type. |
| `preferredResources` | list<[EffectivePreferredResource](shapes-2.md#effectivepreferredresource)> | no |  | The preference to control which resource type values are considered when generating rightsizing recommendations. This object resolves any wildcard expressions and returns the effective list of candidate resource type values. If the preference isn’t set, this object is null. |
| `savingsEstimationMode` | [SavingsEstimationMode](shapes-2.md#savingsestimationmode) | no |  | Describes the savings estimation mode used for calculating savings opportunity.<br>Only the account manager or delegated administrator of your organization can activate this preference. |

### RecommendationSource

- Kind: structure
- Describes the source of a recommendation, such as an Amazon EC2 instance or Auto Scaling group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recommendationSourceArn` | string | no |  | The Amazon Resource Name (ARN) of the recommendation source. |
| `recommendationSourceType` | [RecommendationSourceType](shapes-2.md#recommendationsourcetype) | no |  | The resource type of the recommendation source. |

### RecommendationSourceType

- Kind: enum

| Value | Description |
|---|---|
| `Ec2Instance` |  |
| `AutoScalingGroup` |  |
| `EbsVolume` |  |
| `LambdaFunction` |  |
| `EcsService` |  |
| `License` |  |
| `RdsDBInstance` |  |
| `RdsDBInstanceStorage` |  |
| `AuroraDBClusterStorage` |  |
| `NatGateway` |  |
| `DynamoDBTable` |  |
| `ElastiCacheCluster` |  |
| `MemoryDBCluster` |  |
| `DocumentDBCluster` |  |
| `WorkSpaces` |  |
| `SageMakerEndpoint` |  |

### RecommendationSummary

- Kind: structure
- A summary of a recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `summaries` | list<[Summary](shapes-2.md#summary)> | no |  | An array of objects that describe a recommendation summary. |
| `idleSummaries` | list<[IdleSummary](shapes-1.md#idlesummary)> | no |  | Describes the findings summary of the idle resources. |
| `recommendationResourceType` | [RecommendationSourceType](shapes-2.md#recommendationsourcetype) | no |  | The resource type that the recommendation summary applies to. |
| `accountId` | string | no |  | The Amazon Web Services account ID of the recommendation summary. |
| `savingsOpportunity` | [SavingsOpportunity](shapes-2.md#savingsopportunity) | no |  | An object that describes the savings opportunity for a given resource type. Savings opportunity includes the estimated monthly savings amount and percentage. |
| `idleSavingsOpportunity` | [SavingsOpportunity](shapes-2.md#savingsopportunity) | no |  |  |
| `aggregatedSavingsOpportunity` | [SavingsOpportunity](shapes-2.md#savingsopportunity) | no |  |  |
| `currentPerformanceRiskRatings` | [CurrentPerformanceRiskRatings](shapes-1.md#currentperformanceriskratings) | no |  | An object that describes the performance risk ratings for a given resource type. |
| `inferredWorkloadSavings` | list<[InferredWorkloadSaving](shapes-1.md#inferredworkloadsaving)> | no |  | An array of objects that describes the estimated monthly saving amounts for the instances running on the specified `inferredWorkloadTypes`. The array contains the top five savings opportunites for the instances that run inferred workload types. |

### RecommendedOptionProjectedMetric

- Kind: structure
- Describes a projected utilization metric of a recommendation option.<br>Note:<br>The `Cpu` and `Memory` metrics are the only projected utilization metrics returned when you run the GetEC2RecommendationProjectedMetrics action. Additionally, the `Memory` metric is returned only for resources that have the unified CloudWatch agent installed on them. For more information, see [Enabling Memory Utilization with the CloudWatch Agent](https://docs.aws.amazon.com/compute-optimizer/latest/ug/metrics.html#cw-agent).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recommendedInstanceType` | string | no |  | The recommended instance type. |
| `rank` | integer | no | model default `0` | The rank of the recommendation option projected metric.<br>The top recommendation option is ranked as `1`.<br>The projected metric rank correlates to the recommendation option rank. For example, the projected metric ranked as `1` is related to the recommendation option that is also ranked as `1` in the same response. |
| `projectedMetrics` | list<[ProjectedMetric](shapes-2.md#projectedmetric)> | no |  | An array of objects that describe a projected utilization metric. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- A resource that is required for the action doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourceType

- Kind: enum

| Value | Description |
|---|---|
| `Ec2Instance` |  |
| `AutoScalingGroup` |  |
| `EbsVolume` |  |
| `LambdaFunction` |  |
| `NotApplicable` |  |
| `EcsService` |  |
| `License` |  |
| `RdsDBInstance` |  |
| `AuroraDBClusterStorage` |  |
| `Idle` |  |

### S3Destination

- Kind: structure
- Describes the destination Amazon Simple Storage Service (Amazon S3) bucket name and object keys of a recommendations export file, and its associated metadata file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | no |  | The name of the Amazon S3 bucket used as the destination of an export file. |
| `key` | string | no |  | The Amazon S3 bucket key of an export file.<br>The key uniquely identifies the object, or export file, in the S3 bucket. |
| `metadataKey` | string | no |  | The Amazon S3 bucket key of a metadata file.<br>The key uniquely identifies the object, or metadata file, in the S3 bucket. |

### S3DestinationConfig

- Kind: structure
- Describes the destination Amazon Simple Storage Service (Amazon S3) bucket name and key prefix for a recommendations export job.<br>You must create the destination Amazon S3 bucket for your recommendations export before you create the export job. Compute Optimizer does not create the S3 bucket for you. After you create the S3 bucket, ensure that it has the required permission policy to allow Compute Optimizer to write the export file to it. If you plan to specify an object prefix when you create the export job, you must include the object prefix in the policy that you add to the S3 bucket. For more information, see [Amazon S3 Bucket Policy for Compute Optimizer](https://docs.aws.amazon.com/compute-optimizer/latest/ug/create-s3-bucket-policy-for-compute-optimizer.html) in the Compute Optimizer User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | no |  | The name of the Amazon S3 bucket to use as the destination for an export job. |
| `keyPrefix` | string | no |  | The Amazon S3 bucket prefix for an export job. |

### SavingsEstimationMode

- Kind: enum

| Value | Description |
|---|---|
| `AfterDiscounts` |  |
| `BeforeDiscounts` |  |

### SavingsOpportunity

- Kind: structure
- Describes the savings opportunity for recommendations of a given resource type or for the recommendation option of an individual resource.<br>Savings opportunity represents the estimated monthly savings you can achieve by implementing a given Compute Optimizer recommendation.<br>Important:<br>Savings opportunity data requires that you opt in to Cost Explorer, as well as activate Receive Amazon EC2 resource recommendations in the Cost Explorer preferences page. That creates a connection between Cost Explorer and Compute Optimizer. With this connection, Cost Explorer generates savings estimates considering the price of existing resources, the price of recommended resources, and historical usage data. Estimated monthly savings reflects the projected dollar savings associated with each of the recommendations generated. For more information, see [Enabling Cost Explorer](https://docs.aws.amazon.com/cost-management/latest/userguide/ce-enable.html) and [Optimizing your cost with Rightsizing Recommendations](https://docs.aws.amazon.com/cost-management/latest/userguide/ce-rightsizing.html) in the Cost Management User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `savingsOpportunityPercentage` | double | no | model default `0` | The estimated monthly savings possible as a percentage of monthly cost by adopting Compute Optimizer recommendations for a given resource. |
| `estimatedMonthlySavings` | [EstimatedMonthlySavings](shapes-1.md#estimatedmonthlysavings) | no |  | An object that describes the estimated monthly savings amount possible by adopting Compute Optimizer recommendations for a given resource. This is based on the On-Demand instance pricing.. |

### Scope

- Kind: structure
- Describes the scope of a recommendation preference.<br>Recommendation preferences can be created at the organization level (for management accounts of an organization only), account level, and resource level. For more information, see [Activating enhanced infrastructure metrics](https://docs.aws.amazon.com/compute-optimizer/latest/ug/enhanced-infrastructure-metrics.html) in the Compute Optimizer User Guide.<br>Note:<br>You cannot create recommendation preferences for Auto Scaling groups at the organization and account levels. You can create recommendation preferences for Auto Scaling groups only at the resource level by specifying a scope name of `ResourceArn` and a scope value of the Auto Scaling group Amazon Resource Name (ARN). This will configure the preference for all instances that are part of the specified Auto Scaling group. You also cannot create recommendation preferences at the resource level for instances that are part of an Auto Scaling group. You can create recommendation preferences at the resource level only for standalone instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [ScopeName](shapes-2.md#scopename) | no |  | The name of the scope.<br>The following scopes are possible:<br>- `Organization` - Specifies that the recommendation preference applies at the organization level, for all member accounts of an organization.<br>- `AccountId` - Specifies that the recommendation preference applies at the account level, for all resources of a given resource type in an account.<br>- `ResourceArn` - Specifies that the recommendation preference applies at the individual resource level. |
| `value` | string | no |  | The value of the scope.<br>If you specified the `name` of the scope as:<br>- `Organization` - The `value` must be `ALL_ACCOUNTS`.<br>- `AccountId` - The `value` must be a 12-digit Amazon Web Services account ID.<br>- `ResourceArn` - The `value` must be the Amazon Resource Name (ARN) of an EC2 instance or an Auto Scaling group.<br>Only EC2 instance and Auto Scaling group ARNs are currently supported. |

### ScopeName

- Kind: enum

| Value | Description |
|---|---|
| `Organization` |  |
| `AccountId` |  |
| `ResourceArn` |  |

### ServiceConfiguration

- Kind: structure
- The Amazon ECS service configurations used for recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `memory` | integer | no |  | The amount of memory used by the tasks in the Amazon ECS service. |
| `cpu` | integer | no |  | The number of CPU units used by the tasks in the Amazon ECS service. |
| `containerConfigurations` | list<[ContainerConfiguration](shapes-2.md#containerconfiguration)> | no |  | The container configurations within a task of an Amazon ECS service. |
| `autoScalingConfiguration` | [AutoScalingConfiguration](shapes-1.md#autoscalingconfiguration) | no |  | Describes the Auto Scaling configuration methods for an Amazon ECS service. This affects the generated recommendations. For example, if Auto Scaling is configured on a service’s CPU, then Compute Optimizer doesn’t generate CPU size recommendations.<br>The Auto Scaling configuration methods include:<br>- `TARGET_TRACKING_SCALING_CPU` — If the Amazon ECS service is configured to use target scaling on CPU, Compute Optimizer doesn't generate CPU recommendations.<br>- `TARGET_TRACKING_SCALING_MEMORY` — If the Amazon ECS service is configured to use target scaling on memory, Compute Optimizer doesn't generate memory recommendations.<br>For more information about step scaling and target scaling, see [Step scaling policies for Application Auto Scaling](https://docs.aws.amazon.com/autoscaling/application/userguide/application-auto-scaling-step-scaling-policies.html) and [Target tracking scaling policies for Application Auto Scaling](https://docs.aws.amazon.com/autoscaling/application/userguide/application-auto-scaling-target-tracking.html) in the Application Auto Scaling User Guide. |
| `taskDefinitionArn` | string | no |  | The task definition ARN used by the tasks in the Amazon ECS service. |

### ServiceUnavailableException

- Kind: structure (error, server, HTTP 503)
- The request has failed due to a temporary failure of the server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Status

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `Inactive` |  |
| `Pending` |  |
| `Failed` |  |

### Summary

- Kind: structure
- The summary of a recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [Finding](shapes-1.md#finding) | no |  | The finding classification of the recommendation. |
| `value` | double | no | model default `0` | The value of the recommendation summary. |
| `reasonCodeSummaries` | list<[ReasonCodeSummary](shapes-2.md#reasoncodesummary)> | no |  | An array of objects that summarize a finding reason code. |

### Tag

- Kind: structure
- A list of tag key and value pairs that you define.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | no |  | One part of a key-value pair that makes up a tag. A key is a general label that acts like a category for more specific tag values. |
| `value` | string | no |  | One part of a key-value pair that make up a tag. A value acts as a descriptor within a tag category (key). The value can be empty or null. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### UtilizationMetric

- Kind: structure
- Describes a utilization metric of a resource, such as an Amazon EC2 instance.<br>Compare the utilization metric data of your resource against its projected utilization metric data to determine the performance difference between your current resource and the recommended option.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [MetricName](shapes-2.md#metricname) | no |  | The name of the utilization metric.<br>The following utilization metrics are available:<br>- `Cpu` - The percentage of allocated EC2 compute units that are currently in use on the instance. This metric identifies the processing power required to run an application on the instance.<br>Depending on the instance type, tools in your operating system can show a lower percentage than CloudWatch when the instance is not allocated a full processor core.<br>Units: Percent<br>- `Memory` - The percentage of memory that is currently in use on the instance. This metric identifies the amount of memory required to run an application on the instance.<br>Units: Percent<br>Note:<br>The `Memory` metric is returned only for resources that have the unified CloudWatch agent installed on them. For more information, see [Enabling Memory Utilization with the CloudWatch Agent](https://docs.aws.amazon.com/compute-optimizer/latest/ug/metrics.html#cw-agent).<br>- `GPU` - The percentage of allocated GPUs that currently run on the instance.<br>- `GPU_MEMORY` - The percentage of total GPU memory that currently runs on the instance.<br>Note:<br>The `GPU` and `GPU_MEMORY` metrics are only returned for resources with the unified CloudWatch Agent installed on them. For more information, see [Enabling NVIDIA GPU utilization with the CloudWatch Agent](https://docs.aws.amazon.com/compute-optimizer/latest/ug/metrics.html#nvidia-cw-agent).<br>- `EBS_READ_OPS_PER_SECOND` - The completed read operations from all EBS volumes attached to the instance in a specified period of time.<br>Unit: Count<br>- `EBS_WRITE_OPS_PER_SECOND` - The completed write operations to all EBS volumes attached to the instance in a specified period of time.<br>Unit: Count<br>- `EBS_READ_BYTES_PER_SECOND` - The bytes read from all EBS volumes attached to the instance in a specified period of time.<br>Unit: Bytes<br>- `EBS_WRITE_BYTES_PER_SECOND` - The bytes written to all EBS volumes attached to the instance in a specified period of time.<br>Unit: Bytes<br>- `DISK_READ_OPS_PER_SECOND` - The completed read operations from all instance store volumes available to the instance in a specified period of time.<br>If there are no instance store volumes, either the value is `0` or the metric is not reported.<br>- `DISK_WRITE_OPS_PER_SECOND` - The completed write operations from all instance store volumes available to the instance in a specified period of time.<br>If there are no instance store volumes, either the value is `0` or the metric is not reported.<br>- `DISK_READ_BYTES_PER_SECOND` - The bytes read from all instance store volumes available to the instance. This metric is used to determine the volume of the data the application reads from the disk of the instance. This can be used to determine the speed of the application.<br>If there are no instance store volumes, either the value is `0` or the metric is not reported.<br>- `DISK_WRITE_BYTES_PER_SECOND` - The bytes written to all instance store volumes available to the instance. This metric is used to determine the volume of the data the application writes onto the disk of the instance. This can be used to determine the speed of the application.<br>If there are no instance store volumes, either the value is `0` or the metric is not reported.<br>- `NETWORK_IN_BYTES_PER_SECOND` - The number of bytes received by the instance on all network interfaces. This metric identifies the volume of incoming network traffic to a single instance.<br>- `NETWORK_OUT_BYTES_PER_SECOND` - The number of bytes sent out by the instance on all network interfaces. This metric identifies the volume of outgoing network traffic from a single instance.<br>- `NETWORK_PACKETS_IN_PER_SECOND` - The number of packets received by the instance on all network interfaces. This metric identifies the volume of incoming traffic in terms of the number of packets on a single instance.<br>- `NETWORK_PACKETS_OUT_PER_SECOND` - The number of packets sent out by the instance on all network interfaces. This metric identifies the volume of outgoing traffic in terms of the number of packets on a single instance. |
| `statistic` | [MetricStatistic](shapes-2.md#metricstatistic) | no |  | The statistic of the utilization metric.<br>The Compute Optimizer API, Command Line Interface (CLI), and SDKs return utilization metrics using only the `Maximum` statistic, which is the highest value observed during the specified period.<br>The Compute Optimizer console displays graphs for some utilization metrics using the `Average` statistic, which is the value of `Sum` / `SampleCount` during the specified period. For more information, see [Viewing resource recommendations](https://docs.aws.amazon.com/compute-optimizer/latest/ug/viewing-recommendations.html) in the Compute Optimizer User Guide. You can also get averaged utilization metric data for your resources using Amazon CloudWatch. For more information, see the [Amazon CloudWatch User Guide](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html). |
| `value` | double | no | model default `0` | The value of the utilization metric. |

### UtilizationPreference

- Kind: structure
- The preference to control the resource’s CPU utilization threshold, CPU utilization headroom, and memory utilization headroom.<br>Note:<br>This preference is only available for the Amazon EC2 instance resource type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metricName` | [CustomizableMetricName](shapes-1.md#customizablemetricname) | no |  | The name of the resource utilization metric name to customize. |
| `metricParameters` | [CustomizableMetricParameters](shapes-1.md#customizablemetricparameters) | no |  | The parameters to set when customizing the resource utilization thresholds. |

### VolumeConfiguration

- Kind: structure
- Describes the configuration of an Amazon Elastic Block Store (Amazon EBS) volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `volumeType` | string | no |  | The volume type.<br>The volume types can be the following:<br>- General Purpose SSD `gp2`, `gp3`, and `gp3a`<br>- Provisioned IOPS SSD `io1`, `io2`, `io2 Block Express`, and `io2a`<br>- Throughput Optimized HDD `st1`<br>- Cold HDD `sc1`<br>- Magnetic volumes `standard` |
| `volumeSize` | integer | no | model default `0` | The size of the volume, in GiB. |
| `volumeBaselineIOPS` | integer | no | model default `0` | The baseline IOPS of the volume. |
| `volumeBurstIOPS` | integer | no | model default `0` | The burst IOPS of the volume. |
| `volumeBaselineThroughput` | integer | no | model default `0` | The baseline throughput of the volume. |
| `volumeBurstThroughput` | integer | no | model default `0` | The burst throughput of the volume. |
| `rootVolume` | boolean | no |  | Contains the image used to boot the instance during launch. |

### VolumeRecommendation

- Kind: structure
- Describes an Amazon Elastic Block Store (Amazon EBS) volume recommendation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `volumeArn` | string | no |  | The Amazon Resource Name (ARN) of the current volume. |
| `accountId` | string | no |  | The Amazon Web Services account ID of the volume. |
| `currentConfiguration` | [VolumeConfiguration](shapes-2.md#volumeconfiguration) | no |  | An array of objects that describe the current configuration of the volume. |
| `finding` | [EBSFinding](shapes-1.md#ebsfinding) | no |  | The finding classification of the volume.<br>Findings for volumes include:<br>- `NotOptimized` - A volume is considered not optimized when Compute Optimizer identifies a recommendation that can provide better performance or cost for your workload. If the top recommendation for a volume is `gp3a` or `io2a`, the finding is `NotOptimized`.<br>- `Optimized` —An volume is considered optimized when Compute Optimizer determines that the volume is correctly provisioned to run your workload based on the chosen volume type. For optimized resources, Compute Optimizer might recommend a new generation volume type. |
| `utilizationMetrics` | list<[EBSUtilizationMetric](shapes-2.md#ebsutilizationmetric)> | no |  | An array of objects that describe the utilization metrics of the volume. |
| `lookBackPeriodInDays` | double | no | model default `0` | The number of days for which utilization metrics were analyzed for the volume. |
| `volumeRecommendationOptions` | list<[VolumeRecommendationOption](shapes-2.md#volumerecommendationoption)> | no |  | An array of objects that describe the recommendation options for the volume. |
| `lastRefreshTimestamp` | timestamp | no |  | The timestamp of when the volume recommendation was last generated. |
| `currentPerformanceRisk` | [CurrentPerformanceRisk](shapes-1.md#currentperformancerisk) | no |  | The risk of the current EBS volume not meeting the performance needs of its workloads. The higher the risk, the more likely the current EBS volume doesn't have sufficient capacity. |
| `effectiveRecommendationPreferences` | [EBSEffectiveRecommendationPreferences](shapes-2.md#ebseffectiverecommendationpreferences) | no |  | Describes the effective recommendation preferences for Amazon EBS volume. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | A list of tags assigned to your Amazon EBS volume recommendations. |

### VolumeRecommendationOption

- Kind: structure
- Describes a recommendation option for an Amazon Elastic Block Store (Amazon EBS) instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `configuration` | [VolumeConfiguration](shapes-2.md#volumeconfiguration) | no |  | An array of objects that describe a volume configuration. |
| `performanceRisk` | double | no | range 0..4; model default `0` | The performance risk of the volume recommendation option.<br>Performance risk is the likelihood of the recommended volume type meeting the performance requirement of your workload.<br>The value ranges from `0` - `4`, with `0` meaning that the recommended resource is predicted to always provide enough hardware capability. The higher the performance risk is, the more likely you should validate whether the recommendation will meet the performance requirements of your workload before migrating your resource. |
| `rank` | integer | no | model default `0` | The rank of the volume recommendation option.<br>The top recommendation option is ranked as `1`. |
| `savingsOpportunity` | [SavingsOpportunity](shapes-2.md#savingsopportunity) | no |  | An object that describes the savings opportunity for the EBS volume recommendation option. Savings opportunity includes the estimated monthly savings amount and percentage. |
| `savingsOpportunityAfterDiscounts` | [EBSSavingsOpportunityAfterDiscounts](shapes-1.md#ebssavingsopportunityafterdiscounts) | no |  | An object that describes the savings opportunity for the Amazon EBS volume recommendation option with specific discounts. Savings opportunity includes the estimated monthly savings and percentage. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/compute-optimizer/service/2019-11-01/compute-optimizer-2019-11-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
