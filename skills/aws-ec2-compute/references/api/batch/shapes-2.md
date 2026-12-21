---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/batch/service/2016-08-10/batch-2016-08-10.json
---

# AWS Batch data types (batch) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `batch`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/batch/service/2016-08-10/batch-2016-08-10.json#L11149-L11159 (shape `ServiceEnvironmentType`, lines 11149-11159 of the model file, verbatim):

```json
    "com.amazonaws.batch#ServiceEnvironmentType": {
      "type": "enum",
      "members": {
        "SAGEMAKER_TRAINING": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "SAGEMAKER_TRAINING"
          }
        }
      }
    },
```

## Options / Props

### ComputeEnvironmentDetail

- Kind: structure
- An object that represents an Batch compute environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `computeEnvironmentName` | string | yes |  | The name of the compute environment. It can be up to 128 characters long. It can contain uppercase and lowercase letters, numbers, hyphens (-), and underscores (\_). |
| `computeEnvironmentArn` | string | yes |  | The Amazon Resource Name (ARN) of the compute environment. |
| `unmanagedvCpus` | integer | no |  | The maximum number of VCPUs expected to be used for an unmanaged compute environment. |
| `ecsClusterArn` | string | no |  | The Amazon Resource Name (ARN) of the underlying Amazon ECS cluster that the compute environment uses. |
| `tags` | map<string, string> | no | length 1..50 | The tags applied to the compute environment. |
| `type` | [CEType](shapes-1.md#cetype) | no |  | The type of the compute environment: `MANAGED` or `UNMANAGED`. For more information, see [Compute environments](https://docs.aws.amazon.com/batch/latest/userguide/compute_environments.html) in the Batch User Guide. |
| `state` | [CEState](shapes-1.md#cestate) | no |  | The state of the compute environment. The valid values are `ENABLED` or `DISABLED`.<br>If the state is `ENABLED`, then the Batch scheduler can attempt to place jobs from an associated job queue on the compute resources within the environment. If the compute environment is managed, then it can scale its instances out or in automatically based on the job queue demand.<br>If the state is `DISABLED`, then the Batch scheduler doesn't attempt to place jobs within the environment. Jobs in a `STARTING` or `RUNNING` state continue to progress normally. Managed compute environments in the `DISABLED` state don't scale out.<br>Note:<br>Compute environments in a `DISABLED` state may continue to incur billing charges, for example, if they have running instances due to jobs that are still executing or a non-zero `minvCpus` setting. To prevent additional charges, disable and delete the compute environment.<br>When an instance is idle, the instance scales down to the `minvCpus` value. However, the instance size doesn't change. For example, consider a `c5.8xlarge` instance with a `minvCpus` value of `4` and a `desiredvCpus` value of `36`. This instance doesn't scale down to a `c5.large` instance. |
| `status` | [CEStatus](shapes-1.md#cestatus) | no |  | The current status of the compute environment (for example, `CREATING` or `VALID`). |
| `statusReason` | string | no |  | A short, human-readable string to provide additional details for the current status of the compute environment. |
| `computeResources` | [ComputeResource](shapes-2.md#computeresource) | no |  | The compute resources defined for the compute environment. For more information, see [Compute environments](https://docs.aws.amazon.com/batch/latest/userguide/compute_environments.html) in the Batch User Guide. |
| `serviceRole` | string | no |  | The service role that's associated with the compute environment that allows Batch to make calls to Amazon Web Services API operations on your behalf. For more information, see [Batch service IAM role](https://docs.aws.amazon.com/batch/latest/userguide/service_IAM_role.html) in the Batch User Guide. |
| `updatePolicy` | [UpdatePolicy](shapes-2.md#updatepolicy) | no |  | Specifies the infrastructure update policy for the compute environment. For more information about infrastructure updates, see [Updating compute environments](https://docs.aws.amazon.com/batch/latest/userguide/updating-compute-environments.html) in the Batch User Guide. |
| `eksConfiguration` | [EksConfiguration](shapes-1.md#eksconfiguration) | no |  | The configuration for the Amazon EKS cluster that supports the Batch compute environment. Only specify this parameter if the `containerOrchestrationType` is `EKS`. |
| `containerOrchestrationType` | [OrchestrationType](shapes-1.md#orchestrationtype) | no |  | The orchestration type of the compute environment. The valid values are `ECS` (default) or `EKS`. |
| `uuid` | string | no |  | Unique identifier for the compute environment. |
| `context` | string | no |  | Reserved. |
| `ecsSettings` | [EcsSettings](shapes-1.md#ecssettings) | no |  | The Amazon ECS settings for the compute environment. These settings control CloudWatch Container Insights collection. |

### ComputeResource

- Kind: structure
- An object that represents an Batch compute resource. For more information, see [Compute environments](https://docs.aws.amazon.com/batch/latest/userguide/compute_environments.html) in the Batch User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [CRType](shapes-1.md#crtype) | yes |  | The type of compute environment: `EC2`, `SPOT`, `FARGATE`, `FARGATE_SPOT`, or `ECS_MANAGED_INSTANCES`. For more information, see [Compute environments](https://docs.aws.amazon.com/batch/latest/userguide/compute_environments.html) in the Batch User Guide.<br>If you choose `SPOT`, you must also specify an Amazon EC2 Spot Fleet role with the `spotIamFleetRole` parameter. For more information, see [Amazon EC2 spot fleet role](https://docs.aws.amazon.com/batch/latest/userguide/spot_fleet_IAM_role.html) in the Batch User Guide.<br>If you choose `ECS_MANAGED_INSTANCES`, you must also specify a `managedInstancesProvider` configuration. To use Spot capacity, set `capacityOptionType` to `SPOT` in the `managedInstancesProvider.instanceLaunchTemplate` configuration. For more information, see [Amazon ECS Managed Instances compute environments](https://docs.aws.amazon.com/batch/latest/userguide/ecs_managed_instances.html) in the Batch User Guide.<br>Note:<br>Multi-node parallel jobs aren't supported on Spot Instances or Amazon ECS Managed Instances. |
| `allocationStrategy` | [CRAllocationStrategy](shapes-1.md#crallocationstrategy) | no |  | The allocation strategy to use for the compute resource if not enough instances of the best fitting instance type can be allocated. This might be because of availability of the instance type in the Region or [Amazon EC2 service limits](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-resource-limits.html). For more information, see [Allocation strategies](https://docs.aws.amazon.com/batch/latest/userguide/allocation-strategies.html) in the Batch User Guide.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't specify it.<br>Note:<br>This parameter is required for Amazon EKS compute environments. For Amazon ECS compute environments, if this parameter isn't specified, the `BEST_FIT` allocation strategy is used by default.<br>BEST_FIT (default)<br>Batch selects an instance type that best fits the needs of the jobs with a preference for the lowest-cost instance type. If additional instances of the selected instance type aren't available, Batch waits for the additional instances to be available. If there aren't enough instances available or the user is reaching [Amazon EC2 service limits](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-resource-limits.html), additional jobs aren't run until the currently running jobs are completed. This allocation strategy keeps costs lower but can limit scaling. If you're using Spot Fleets with `BEST_FIT`, the Spot Fleet IAM Role must be specified. Compute resources that use a `BEST_FIT` allocation strategy don't support infrastructure updates and can't update some parameters. For more information, see [Updating compute environments](https://docs.aws.amazon.com/batch/latest/userguide/updating-compute-environments.html) in the Batch User Guide.<br>BEST_FIT_PROGRESSIVE<br>Batch selects additional instance types that are large enough to meet the requirements of the jobs in the queue. Its preference is for instance types with lower cost vCPUs. If additional instances of the previously selected instance types aren't available, Batch selects new instance types.<br>BEST_FIT_PROGRESSIVE_ORDERED<br>Important:<br>This is an advanced allocation strategy only for customers who want to control which instance types are preferred during scaling.<br>Placing large instance types at the top of the list may result in over-provisioning for small jobs. Placing small instance types at the top may cause the compute environment to reach Amazon EC2 instance count limits before reaching `maxvCpus`.<br>Batch selects instance types in the order they appear in the `instanceTypes` list. When an instance family is specified, sizes within that family are expanded using `BEST_FIT_PROGRESSIVE` logic—preferring sizes that best fit the jobs, with larger sizes as fallback. Instance types that cannot meet the resource requirements of the jobs are skipped. This strategy is only available for On-Demand Instance (`EC2`) compute resources.<br>If an instance family and an explicit instance type from that family both appear in `instanceTypes`, the explicit type takes its listed position and is excluded from the family expansion. For example, in `["m7a.4xlarge", "m7a", "m6a"]`, `m7a.4xlarge` is always placed first and is excluded from the `m7a` family expansion.<br>SPOT_CAPACITY_OPTIMIZED<br>Batch selects one or more instance types that are large enough to meet the requirements of the jobs in the queue. Its preference is for instance types that are less likely to be interrupted. This allocation strategy is only available for Spot Instance compute resources.<br>SPOT_PRICE_CAPACITY_OPTIMIZED<br>The price and capacity optimized allocation strategy looks at both price and capacity to select the Spot Instance pools that are the least likely to be interrupted and have the lowest possible price. This allocation strategy is only available for Spot Instance compute resources.<br>SPOT_CAPACITY_OPTIMIZED_PRIORITIZED<br>Important:<br>This is an advanced allocation strategy for customers who want to influence instance type selection during scaling. This strategy optimizes for capacity first, and honors instance type priorities on a best-effort basis (priorities are honored when they do not significantly reduce available Spot capacity).<br>Placing large instance types at the top of the list may result in over-provisioning for small jobs. Placing small instance types at the top may cause the compute environment to reach Amazon EC2 instance count limits before reaching `maxvCpus`.<br>Batch selects instance types in the order they appear in the `instanceTypes` list, but optimizes for capacity first. The customer-defined priority is honored on a best-effort basis. When Spot Instance capacity pools are similarly available, priority order is respected. When capacity is constrained, Batch selects from the most available pools regardless of priority to minimize the likelihood of Spot Instance interruptions. This strategy is only available for Spot Instance compute resources.<br>With any allocation strategy except `BEST_FIT` using On-Demand (`EC2`) compute resources, Batch might need to exceed `maxvCpus` to meet your capacity requirements. In this event, Batch never exceeds `maxvCpus` by more than a single instance. |
| `minvCpus` | integer | no |  | The minimum number of vCPUs that a compute environment should maintain (even if the compute environment is `DISABLED`).<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't specify it. |
| `maxvCpus` | integer | yes |  | The maximum number of vCPUs that a compute environment can support.<br>Note:<br>With any allocation strategy except `BEST_FIT` using On-Demand (`EC2`) compute resources, Batch might need to exceed `maxvCpus` to meet your capacity requirements. In this event, Batch never exceeds `maxvCpus` by more than a single instance. |
| `desiredvCpus` | integer | no |  | The desired number of vCPUS in the compute environment. Batch modifies this value between the minimum and maximum values based on job queue demand.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't specify it. |
| `instanceTypes` | list<string> | no |  | The instances types that can be launched. You can specify instance families to launch any instance type within those families (for example, `c5` or `p3`), or you can specify specific sizes within a family (such as `c5.8xlarge`).<br>Batch can select the instance type for you if you choose one of the following:<br>- `default_x86_64` to choose x86 based instance types (from the `m6i`, `c6i`, `r6i`, and `c7i` instance families) that matches the resource demands of the job queue.<br>- `default_arm64` to choose ARM based instance types (from the `m6g`, `c6g`, `r6g`, and `c7g` instance families) that matches the resource demands of the job queue.<br>- `optimal` Semantically equivalent to `default_x86_64`, see [Optimal instance type configuration to receive automatic instance family updates](https://docs.aws.amazon.com/batch/latest/userguide/optimal-default-instance-troubleshooting.html) for details.<br>Note:<br>Instance family availability varies by Amazon Web Services Region. For example, some Amazon Web Services Regions may not have any fourth generation instance families but have fifth and sixth generation instance families.<br>When using `default_x86_64` or `default_arm64` instance bundles, Batch selects instance families based on a balance of cost-effectiveness and performance. While newer generation instances often provide better price-performance, Batch may choose an earlier generation instance family if it provides the optimal combination of availability, cost, and performance for your workload. For example, in an Amazon Web Services Region where both c6i and c7i instances are available, Batch might select c6i instances if they offer better cost-effectiveness for your specific job requirements. For more information on Batch instance types and Amazon Web Services Region availability, see [Instance type compute table](https://docs.aws.amazon.com/batch/latest/userguide/instance-type-compute-table.html) in the Batch User Guide.<br>Batch periodically updates your instances in default bundles to newer, more cost-effective options. Updates happen automatically without requiring any action from you. Your workloads continue running during updates with no interruption<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't specify it.<br>Note:<br>When you create a compute environment, the instance types that you select for the compute environment must share the same architecture. For example, you can't mix x86 and ARM instances in the same compute environment. |
| `imageId` | string | no | deprecated: This field is deprecated, use ec2Configuration[].imageIdOverride instead. | The Amazon Machine Image (AMI) ID used for instances launched in the compute environment. This parameter is overridden by the `imageIdOverride` member of the `Ec2Configuration` structure.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't specify it.<br>Note:<br>The AMI that you choose for a compute environment must match the architecture of the instance types that you intend to use for that compute environment. For example, if your compute environment uses A1 instance types, the compute resource AMI that you choose must support ARM instances. Amazon ECS vends both x86 and ARM versions of the Amazon ECS-optimized Amazon Linux 2023 AMI. For more information, see [Amazon ECS-optimized Amazon Linux 2023 AMI](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-optimized_AMI.html#ecs-optimized-ami-linux-variants.html) in the Amazon Elastic Container Service Developer Guide. |
| `subnets` | list<string> | no |  | The VPC subnets where the compute resources are launched. These subnets must be within the same VPC. Fargate compute resources can contain up to 16 subnets. For more information, see [VPCs and subnets](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Subnets.html) in the Amazon VPC User Guide. This parameter is required for compute environments using `EC2`, `SPOT`, `FARGATE`, or `FARGATE_SPOT` compute resources.<br>Note:<br>Batch on Amazon EC2 and Batch on Amazon EKS support Local Zones. For more information, see [Local Zones](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-regions-availability-zones.html#concepts-local-zones) in the Amazon EC2 User Guide for Linux Instances, [Amazon EKS and Amazon Web Services Local Zones](https://docs.aws.amazon.com/eks/latest/userguide/local-zones.html) in the Amazon EKS User Guide and [Amazon ECS clusters in Local Zones, Wavelength Zones, and Amazon Web Services Outposts](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/cluster-regions-zones.html#clusters-local-zones) in the Amazon ECS Developer Guide.<br>Batch on Fargate doesn't currently support Local Zones. |
| `securityGroupIds` | list<string> | no |  | The Amazon EC2 security groups that are associated with instances launched in the compute environment. One or more security groups must be specified, either in `securityGroupIds` or using a launch template referenced in `launchTemplate`. This parameter is required for jobs that are running on Fargate resources and must contain at least one security group. Fargate doesn't support launch templates. If security groups are specified using both `securityGroupIds` and `launchTemplate`, the values in `securityGroupIds` are used. |
| `ec2KeyPair` | string | no |  | The Amazon EC2 key pair that's used for instances launched in the compute environment. You can use this key pair to log in to your instances with SSH.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't specify it. |
| `instanceRole` | string | no |  | The Amazon ECS instance profile applied to Amazon EC2 instances in a compute environment. This parameter is required for Amazon EC2 instances types. You can specify the short name or full Amazon Resource Name (ARN) of an instance profile. For example, `ecsInstanceRole` or `arn:aws:iam::<aws_account_id>:instance-profile/ecsInstanceRole`. For more information, see [Amazon ECS instance role](https://docs.aws.amazon.com/batch/latest/userguide/instance_IAM_role.html) in the Batch User Guide.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't specify it. |
| `tags` | map<string, string> | no |  | Key-value pair tags to be applied to Amazon EC2 resources that are launched in the compute environment. For Batch, these take the form of `"String1": "String2"`, where `String1` is the tag key and `String2` is the tag value (for example, `{ "Name": "Batch Instance - C4OnDemand" }`). This is helpful for recognizing your Batch instances in the Amazon EC2 console. Updating these tags requires an infrastructure update to the compute environment. For more information, see [Updating compute environments](https://docs.aws.amazon.com/batch/latest/userguide/updating-compute-environments.html) in the Batch User Guide. These tags aren't seen when using the Batch `ListTagsForResource` API operation.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't specify it. |
| `placementGroup` | string | no |  | The Amazon EC2 placement group to associate with your compute resources. If you intend to submit multi-node parallel jobs to your compute environment, you should consider creating a cluster placement group and associate it with your compute resources. This keeps your multi-node parallel job on a logical grouping of instances within a single Availability Zone with high network flow potential. For more information, see [Placement groups](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/placement-groups.html) in the Amazon EC2 User Guide for Linux Instances.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't specify it. |
| `bidPercentage` | integer | no |  | The maximum percentage that a Spot Instance price can be when compared with the On-Demand price for that instance type before instances are launched. For example, if your maximum percentage is 20%, then the Spot price must be less than 20% of the current On-Demand price for that Amazon EC2 instance. You always pay the lowest (market) price and never more than your maximum percentage. If you leave this field empty, the default value is 100% of the On-Demand price. For most use cases, we recommend leaving this field empty.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't specify it. |
| `spotIamFleetRole` | string | no |  | The Amazon Resource Name (ARN) of the Amazon EC2 Spot Fleet IAM role applied to a `SPOT` compute environment. This role is required if the allocation strategy set to `BEST_FIT` or if the allocation strategy isn't specified. For more information, see [Amazon EC2 spot fleet role](https://docs.aws.amazon.com/batch/latest/userguide/spot_fleet_IAM_role.html) in the Batch User Guide.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't specify it.<br>Important:<br>To tag your Spot Instances on creation, the Spot Fleet IAM role specified here must use the newer AmazonEC2SpotFleetTaggingRole managed policy. The previously recommended AmazonEC2SpotFleetRole managed policy doesn't have the required permissions to tag Spot Instances. For more information, see [Spot instances not tagged on creation](https://docs.aws.amazon.com/batch/latest/userguide/troubleshooting.html#spot-instance-no-tag) in the Batch User Guide. |
| `launchTemplate` | [LaunchTemplateSpecification](shapes-2.md#launchtemplatespecification) | no |  | The launch template to use for your compute resources. Any other compute resource parameters that you specify in a [CreateComputeEnvironment](https://docs.aws.amazon.com/batch/latest/APIReference/API_CreateComputeEnvironment.html) API operation override the same parameters in the launch template. You must specify either the launch template ID or launch template name in the request, but not both. For more information, see [Launch template support](https://docs.aws.amazon.com/batch/latest/userguide/launch-templates.html) in the Batch User Guide.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't specify it. |
| `ec2Configuration` | list<[Ec2Configuration](shapes-1.md#ec2configuration)> | no |  | Provides information that's used to select Amazon Machine Images (AMIs) for Amazon EC2 instances in the compute environment. If `Ec2Configuration` isn't specified, the default is `ECS_AL2023` for EC2 (ECS) compute environments and `EKS_AL2023` for EKS compute environments.<br>One or two values can be provided.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't specify it. |
| `scalingPolicy` | [ComputeScalingPolicy](shapes-1.md#computescalingpolicy) | no |  | The scaling policy configuration for the compute environment.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't specify it. |
| `managedInstancesProvider` | [ManagedInstancesProvider](shapes-1.md#managedinstancesprovider) | no |  | The configuration for the Amazon ECS Managed Instances capacity provider. This parameter is required when `computeResources.type` is `ECS_MANAGED_INSTANCES` and must not be specified for other compute environment types.<br>For more information, see [Amazon ECS Managed Instances compute environments](https://docs.aws.amazon.com/batch/latest/userguide/ecs_managed_instances.html) in the Batch User Guide. |
| `capacityTags` | map<string, string> | no | length 1..50 | The tags to apply to the Amazon ECS capacity provider and Amazon EC2 instances launched by the compute environment. These tags are separate from the compute environment resource tags (the top-level `tags` parameter). Use `capacityTags` for cost allocation and organization of the underlying infrastructure resources.<br>This parameter is only valid for `ECS_MANAGED_INSTANCES` compute environments. You must have the `batch:SetCapacityTags` permission on the compute environment resource to use this parameter. |

### ComputeResourceUpdate

- Kind: structure
- An object that represents the attributes of a compute environment that can be updated. For more information, see [Updating compute environments](https://docs.aws.amazon.com/batch/latest/userguide/updating-compute-environments.html) in the Batch User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `minvCpus` | integer | no |  | The minimum number of vCPUs that an environment should maintain (even if the compute environment is `DISABLED`).<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't specify it. |
| `maxvCpus` | integer | no |  | The maximum number of Amazon EC2 vCPUs that an environment can reach.<br>Note:<br>With any allocation strategy except `BEST_FIT` using On-Demand (`EC2`) compute resources, Batch might need to exceed `maxvCpus` to meet your capacity requirements. In this event, Batch never exceeds `maxvCpus` by more than a single instance. |
| `desiredvCpus` | integer | no |  | The desired number of vCPUS in the compute environment. Batch modifies this value between the minimum and maximum values based on job queue demand.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't specify it.<br>Note:<br>Batch doesn't support changing the desired number of vCPUs of an existing compute environment. Don't specify this parameter for compute environments using Amazon EKS clusters.<br>Note:<br>When you update the `desiredvCpus` setting, the value must be between the `minvCpus` and `maxvCpus` values.<br>Additionally, the updated `desiredvCpus` value must be greater than or equal to the current `desiredvCpus` value. For more information, see [Troubleshooting Batch](https://docs.aws.amazon.com/batch/latest/userguide/troubleshooting.html#error-desired-vcpus-update) in the Batch User Guide. |
| `subnets` | list<string> | no |  | The VPC subnets where the compute resources are launched. Fargate compute resources can contain up to 16 subnets. For Fargate compute resources, providing an empty list will be handled as if this parameter wasn't specified and no change is made. For Amazon EC2 compute resources, providing an empty list removes the VPC subnets from the compute resource. For more information, see [VPCs and subnets](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Subnets.html) in the Amazon VPC User Guide.<br>When updating a compute environment, changing the VPC subnets requires an infrastructure update of the compute environment. For more information, see [Updating compute environments](https://docs.aws.amazon.com/batch/latest/userguide/updating-compute-environments.html) in the Batch User Guide.<br>Note:<br>Batch on Amazon EC2 and Batch on Amazon EKS support Local Zones. For more information, see [Local Zones](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-regions-availability-zones.html#concepts-local-zones) in the Amazon EC2 User Guide for Linux Instances, [Amazon EKS and Amazon Web Services Local Zones](https://docs.aws.amazon.com/eks/latest/userguide/local-zones.html) in the Amazon EKS User Guide and [Amazon ECS clusters in Local Zones, Wavelength Zones, and Amazon Web Services Outposts](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/cluster-regions-zones.html#clusters-local-zones) in the Amazon ECS Developer Guide.<br>Batch on Fargate doesn't currently support Local Zones. |
| `securityGroupIds` | list<string> | no |  | The Amazon EC2 security groups that are associated with instances launched in the compute environment. This parameter is required for Fargate compute resources, where it can contain up to 5 security groups. For Fargate compute resources, providing an empty list is handled as if this parameter wasn't specified and no change is made. For Amazon EC2 compute resources, providing an empty list removes the security groups from the compute resource.<br>When updating a compute environment, changing the Amazon EC2 security groups requires an infrastructure update of the compute environment. For more information, see [Updating compute environments](https://docs.aws.amazon.com/batch/latest/userguide/updating-compute-environments.html) in the Batch User Guide. |
| `allocationStrategy` | [CRUpdateAllocationStrategy](shapes-1.md#crupdateallocationstrategy) | no |  | The allocation strategy to use for the compute resource if there's not enough instances of the best fitting instance type that can be allocated. This might be because of availability of the instance type in the Region or [Amazon EC2 service limits](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-resource-limits.html). For more information, see [Allocation strategies](https://docs.aws.amazon.com/batch/latest/userguide/allocation-strategies.html) in the Batch User Guide.<br>When updating a compute environment, changing the allocation strategy requires an infrastructure update of the compute environment. For more information, see [Updating compute environments](https://docs.aws.amazon.com/batch/latest/userguide/updating-compute-environments.html) in the Batch User Guide. `BEST_FIT` isn't supported when updating a compute environment.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't specify it.<br>BEST_FIT_PROGRESSIVE<br>Batch selects additional instance types that are large enough to meet the requirements of the jobs in the queue. Its preference is for instance types with lower cost vCPUs. If additional instances of the previously selected instance types aren't available, Batch selects new instance types.<br>BEST_FIT_PROGRESSIVE_ORDERED<br>Important:<br>This is an advanced allocation strategy only for customers who want to control which instance types are preferred during scaling.<br>Placing large instance types at the top of the list may result in over-provisioning for small jobs. Placing small instance types at the top may cause the compute environment to reach Amazon EC2 instance count limits before reaching `maxvCpus`.<br>Batch selects instance types in the order they appear in the `instanceTypes` list. When an instance family is specified, sizes within that family are expanded using `BEST_FIT_PROGRESSIVE` logic—preferring sizes that best fit the jobs, with larger sizes as fallback. Instance types that cannot meet the resource requirements of the jobs are skipped. This strategy is only available for On-Demand Instance (`EC2`) compute resources.<br>If an instance family and an explicit instance type from that family both appear in `instanceTypes`, the explicit type takes its listed position and is excluded from the family expansion. For example, in `["m7a.4xlarge", "m7a", "m6a"]`, `m7a.4xlarge` is always placed first and is excluded from the `m7a` family expansion.<br>SPOT_CAPACITY_OPTIMIZED<br>Batch selects one or more instance types that are large enough to meet the requirements of the jobs in the queue. Its preference is for instance types that are less likely to be interrupted. This allocation strategy is only available for Spot Instance compute resources.<br>SPOT_PRICE_CAPACITY_OPTIMIZED<br>The price and capacity optimized allocation strategy looks at both price and capacity to select the Spot Instance pools that are the least likely to be interrupted and have the lowest possible price. This allocation strategy is only available for Spot Instance compute resources.<br>SPOT_CAPACITY_OPTIMIZED_PRIORITIZED<br>Important:<br>This is an advanced allocation strategy for customers who want to influence instance type selection during scaling. This strategy optimizes for capacity first, and honors instance type priorities on a best-effort basis (priorities are honored when they do not significantly reduce available Spot capacity).<br>Placing large instance types at the top of the list may result in over-provisioning for small jobs. Placing small instance types at the top may cause the compute environment to reach Amazon EC2 instance count limits before reaching `maxvCpus`.<br>Batch selects instance types in the order they appear in the `instanceTypes` list, but optimizes for capacity first. The customer-defined priority is honored on a best-effort basis. When Spot Instance capacity pools are similarly available, priority order is respected. When capacity is constrained, Batch selects from the most available pools regardless of priority to minimize the likelihood of Spot Instance interruptions. This strategy is only available for Spot Instance compute resources.<br>With any allocation strategy except `BEST_FIT` using On-Demand (`EC2`) compute resources, Batch might need to exceed `maxvCpus` to meet your capacity requirements. In this event, Batch never exceeds `maxvCpus` by more than a single instance. |
| `instanceTypes` | list<string> | no |  | The instances types that can be launched. You can specify instance families to launch any instance type within those families (for example, `c5` or `p3`), or you can specify specific sizes within a family (such as `c5.8xlarge`).<br>Batch can select the instance type for you if you choose one of the following:<br>- `optimal` to select instance types (from the `c4`, `m4`, `r4`, `c5`, `m5`, and `r5` instance families) that match the demand of your job queues.<br>- `default_x86_64` to choose x86 based instance types (from the `m6i`, `c6i`, `r6i`, and `c7i` instance families) that matches the resource demands of the job queue.<br>- `default_arm64` to choose x86 based instance types (from the `m6g`, `c6g`, `r6g`, and `c7g` instance families) that matches the resource demands of the job queue.<br>Note:<br>Starting on 11/01/2025 the behavior of `optimal` is going to be changed to match `default_x86_64`. During the change your instance families could be updated to a newer generation. You do not need to perform any actions for the upgrade to happen. For more information about change, see [Optimal instance type configuration to receive automatic instance family updates](https://docs.aws.amazon.com/batch/latest/userguide/optimal-default-instance-troubleshooting.html).<br>Note:<br>Instance family availability varies by Amazon Web Services Region. For example, some Amazon Web Services Regions may not have any fourth generation instance families but have fifth and sixth generation instance families.<br>When using `default_x86_64` or `default_arm64` instance bundles, Batch selects instance families based on a balance of cost-effectiveness and performance. While newer generation instances often provide better price-performance, Batch may choose an earlier generation instance family if it provides the optimal combination of availability, cost, and performance for your workload. For example, in an Amazon Web Services Region where both c6i and c7i instances are available, Batch might select c6i instances if they offer better cost-effectiveness for your specific job requirements. For more information on Batch instance types and Amazon Web Services Region availability, see [Instance type compute table](https://docs.aws.amazon.com/batch/latest/userguide/instance-type-compute-table.html) in the Batch User Guide.<br>Batch periodically updates your instances in default bundles to newer, more cost-effective options. Updates happen automatically without requiring any action from you. Your workloads continue running during updates with no interruption<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't specify it.<br>Note:<br>When you create a compute environment, the instance types that you select for the compute environment must share the same architecture. For example, you can't mix x86 and ARM instances in the same compute environment. |
| `ec2KeyPair` | string | no |  | The Amazon EC2 key pair that's used for instances launched in the compute environment. You can use this key pair to log in to your instances with SSH. To remove the Amazon EC2 key pair, set this value to an empty string.<br>When updating a compute environment, changing the Amazon EC2 key pair requires an infrastructure update of the compute environment. For more information, see [Updating compute environments](https://docs.aws.amazon.com/batch/latest/userguide/updating-compute-environments.html) in the Batch User Guide.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't specify it. |
| `instanceRole` | string | no |  | The Amazon ECS instance profile applied to Amazon EC2 instances in a compute environment. Required for Amazon EC2 instances. You can specify the short name or full Amazon Resource Name (ARN) of an instance profile. For example, `ecsInstanceRole` or `arn:aws:iam::<aws_account_id>:instance-profile/ecsInstanceRole`. For more information, see [Amazon ECS instance role](https://docs.aws.amazon.com/batch/latest/userguide/instance_IAM_role.html) in the Batch User Guide.<br>When updating a compute environment, changing this setting requires an infrastructure update of the compute environment. For more information, see [Updating compute environments](https://docs.aws.amazon.com/batch/latest/userguide/updating-compute-environments.html) in the Batch User Guide.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't specify it. |
| `tags` | map<string, string> | no |  | Key-value pair tags to be applied to Amazon EC2 resources that are launched in the compute environment. For Batch, these take the form of `"String1": "String2"`, where `String1` is the tag key and `String2` is the tag value (for example, `{ "Name": "Batch Instance - C4OnDemand" }`). This is helpful for recognizing your Batch instances in the Amazon EC2 console. These tags aren't seen when using the Batch `ListTagsForResource` API operation.<br>When updating a compute environment, changing this setting requires an infrastructure update of the compute environment. For more information, see [Updating compute environments](https://docs.aws.amazon.com/batch/latest/userguide/updating-compute-environments.html) in the Batch User Guide.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't specify it. |
| `placementGroup` | string | no |  | The Amazon EC2 placement group to associate with your compute resources. If you intend to submit multi-node parallel jobs to your compute environment, you should consider creating a cluster placement group and associate it with your compute resources. This keeps your multi-node parallel job on a logical grouping of instances within a single Availability Zone with high network flow potential. For more information, see [Placement groups](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/placement-groups.html) in the Amazon EC2 User Guide for Linux Instances.<br>When updating a compute environment, changing the placement group requires an infrastructure update of the compute environment. For more information, see [Updating compute environments](https://docs.aws.amazon.com/batch/latest/userguide/updating-compute-environments.html) in the Batch User Guide.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't specify it. |
| `bidPercentage` | integer | no |  | The maximum percentage that a Spot Instance price can be when compared with the On-Demand price for that instance type before instances are launched. For example, if your maximum percentage is 20%, the Spot price must be less than 20% of the current On-Demand price for that Amazon EC2 instance. You always pay the lowest (market) price and never more than your maximum percentage. For most use cases, we recommend leaving this field empty.<br>When updating a compute environment, changing the bid percentage requires an infrastructure update of the compute environment. For more information, see [Updating compute environments](https://docs.aws.amazon.com/batch/latest/userguide/updating-compute-environments.html) in the Batch User Guide.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't specify it. |
| `launchTemplate` | [LaunchTemplateSpecification](shapes-2.md#launchtemplatespecification) | no |  | The updated launch template to use for your compute resources. You must specify either the launch template ID or launch template name in the request, but not both. For more information, see [Launch template support](https://docs.aws.amazon.com/batch/latest/userguide/launch-templates.html) in the Batch User Guide. To remove the custom launch template and use the default launch template, set `launchTemplateId` or `launchTemplateName` member of the launch template specification to an empty string. Removing the launch template from a compute environment will not remove the AMI specified in the launch template. In order to update the AMI specified in a launch template, the `updateToLatestImageVersion` parameter must be set to `true`.<br>When updating a compute environment, changing the launch template requires an infrastructure update of the compute environment. For more information, see [Updating compute environments](https://docs.aws.amazon.com/batch/latest/userguide/updating-compute-environments.html) in the Batch User Guide.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't specify it. |
| `ec2Configuration` | list<[Ec2Configuration](shapes-1.md#ec2configuration)> | no |  | Provides information used to select Amazon Machine Images (AMIs) for Amazon EC2 instances in the compute environment. If `Ec2Configuration` isn't specified, the default is `ECS_AL2023` for EC2 (ECS) compute environments and `EKS_AL2023` for EKS compute environments.<br>When updating a compute environment, changing this setting requires an infrastructure update of the compute environment. For more information, see [Updating compute environments](https://docs.aws.amazon.com/batch/latest/userguide/updating-compute-environments.html) in the Batch User Guide. To remove the Amazon EC2 configuration and any custom AMI ID specified in `imageIdOverride`, set this value to an empty string.<br>One or two values can be provided.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't specify it. |
| `updateToLatestImageVersion` | boolean | no |  | Specifies whether the AMI ID is updated to the latest one that's supported by Batch when the compute environment has an infrastructure update. The default value is `false`.<br>Note:<br>An AMI ID can either be specified in the `imageId` or `imageIdOverride` parameters or be determined by the launch template that's specified in the `launchTemplate` parameter. If an AMI ID is specified any of these ways, this parameter is ignored. For more information about to update AMI IDs during an infrastructure update, see [Updating the AMI ID](https://docs.aws.amazon.com/batch/latest/userguide/updating-compute-environments.html#updating-compute-environments-ami) in the Batch User Guide.<br>When updating a compute environment, changing this setting requires an infrastructure update of the compute environment. For more information, see [Updating compute environments](https://docs.aws.amazon.com/batch/latest/userguide/updating-compute-environments.html) in the Batch User Guide. |
| `type` | [CRType](shapes-1.md#crtype) | no |  | The type of compute environment: `EC2`, `SPOT`, `FARGATE`, `FARGATE_SPOT`, or `ECS_MANAGED_INSTANCES`. For more information, see [Compute environments](https://docs.aws.amazon.com/batch/latest/userguide/compute_environments.html) in the Batch User Guide.<br>If you choose `SPOT`, you must also specify an Amazon EC2 Spot Fleet role with the `spotIamFleetRole` parameter. For more information, see [Amazon EC2 spot fleet role](https://docs.aws.amazon.com/batch/latest/userguide/spot_fleet_IAM_role.html) in the Batch User Guide.<br>When updating a compute environment, changing the type of a compute environment requires an infrastructure update of the compute environment. For more information, see [Updating compute environments](https://docs.aws.amazon.com/batch/latest/userguide/updating-compute-environments.html) in the Batch User Guide.<br>You cannot change the type to or from `ECS_MANAGED_INSTANCES`. |
| `imageId` | string | no |  | The Amazon Machine Image (AMI) ID used for instances launched in the compute environment. This parameter is overridden by the `imageIdOverride` member of the `Ec2Configuration` structure. To remove the custom AMI ID and use the default AMI ID, set this value to an empty string.<br>When updating a compute environment, changing the AMI ID requires an infrastructure update of the compute environment. For more information, see [Updating compute environments](https://docs.aws.amazon.com/batch/latest/userguide/updating-compute-environments.html) in the Batch User Guide.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't specify it.<br>Note:<br>The AMI that you choose for a compute environment must match the architecture of the instance types that you intend to use for that compute environment. For example, if your compute environment uses A1 instance types, the compute resource AMI that you choose must support ARM instances. Amazon ECS vends both x86 and ARM versions of the Amazon ECS-optimized Amazon Linux 2023 AMI. For more information, see [Amazon ECS-optimized Amazon Linux 2023 AMI](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-optimized_AMI.html#ecs-optimized-ami-linux-variants.html) in the Amazon Elastic Container Service Developer Guide. |
| `scalingPolicy` | [ComputeScalingPolicy](shapes-1.md#computescalingpolicy) | no |  | The scaling policy configuration for the compute environment.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't specify it. |
| `managedInstancesProvider` | [UpdateManagedInstancesProviderConfiguration](shapes-2.md#updatemanagedinstancesproviderconfiguration) | no |  | The updated configuration for the Amazon ECS Managed Instances capacity provider. This parameter is only valid when the compute environment type is `ECS_MANAGED_INSTANCES`. You cannot change `capacityOptionType` or `fipsEnabled` on update. |
| `capacityTags` | map<string, string> | no | length 1..50 | The updated tags to apply to the Amazon ECS capacity provider and Amazon EC2 instances. This parameter is only valid for `ECS_MANAGED_INSTANCES` compute environments. You must have the `batch:SetCapacityTags` permission on the compute environment resource to use this parameter. |

### ContainerDetail

- Kind: structure
- An object that represents the details of a container that's part of a job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `image` | string | no |  | The image used to start the container. |
| `vcpus` | integer | no |  | The number of vCPUs reserved for the container. For jobs that run on Amazon EC2 resources, you can specify the vCPU requirement for the job using `resourceRequirements`, but you can't specify the vCPU requirements in both the `vcpus` and `resourceRequirements` object. This parameter maps to `CpuShares` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `--cpu-shares` option to [docker run](https://docs.docker.com/engine/reference/run/). Each vCPU is equivalent to 1,024 CPU shares. You must specify at least one vCPU. This is required but can be specified in several places. It must be specified for each node at least once.<br>Note:<br>This parameter isn't applicable to jobs that run on Fargate resources. For jobs that run on Fargate resources, you must specify the vCPU requirement for the job using `resourceRequirements`. |
| `memory` | integer | no |  | For jobs running on Amazon EC2 resources that didn't specify memory requirements using `resourceRequirements`, the number of MiB of memory reserved for the job. For other jobs, including all run on Fargate resources, see `resourceRequirements`. |
| `command` | list<string> | no |  | The command that's passed to the container. |
| `jobRoleArn` | string | no |  | The Amazon Resource Name (ARN) that's associated with the job when run. |
| `executionRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the execution role that Batch can assume. For more information, see [Batch execution IAM role](https://docs.aws.amazon.com/batch/latest/userguide/execution-IAM-role.html) in the Batch User Guide. |
| `volumes` | list<[Volume](shapes-2.md#volume)> | no |  | A list of volumes that are associated with the job. |
| `environment` | list<[KeyValuePair](shapes-1.md#keyvaluepair)> | no |  | The environment variables to pass to a container.<br>Note:<br>Environment variables cannot start with "`AWS_BATCH`". This naming convention is reserved for variables that Batch sets. |
| `mountPoints` | list<[MountPoint](shapes-1.md#mountpoint)> | no |  | The mount points for data volumes in your container. |
| `readonlyRootFilesystem` | boolean | no |  | When this parameter is true, the container is given read-only access to its root file system. This parameter maps to `ReadonlyRootfs` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `--read-only` option to [`docker run`](https://docs.docker.com/engine/reference/commandline/run/). |
| `ulimits` | list<[Ulimit](shapes-2.md#ulimit)> | no |  | A list of `ulimit` values to set in the container. This parameter maps to `Ulimits` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `--ulimit` option to [docker run](https://docs.docker.com/engine/reference/run/).<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. |
| `privileged` | boolean | no |  | When this parameter is true, the container is given elevated permissions on the host container instance (similar to the `root` user). The default value is `false`.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources and shouldn't be provided, or specified as `false`. |
| `user` | string | no |  | The user name to use inside the container. This parameter maps to `User` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `--user` option to [docker run](https://docs.docker.com/engine/reference/run/). |
| `exitCode` | integer | no |  | The exit code returned upon completion. |
| `reason` | string | no |  | A short (255 max characters) human-readable string to provide additional details for a running or stopped container. |
| `containerInstanceArn` | string | no |  | The Amazon Resource Name (ARN) of the container instance that the container is running on. |
| `taskArn` | string | no |  | The Amazon Resource Name (ARN) of the Amazon ECS task that's associated with the container job. Each container attempt receives a task ARN when they reach the `STARTING` status. |
| `logStreamName` | string | no |  | The name of the Amazon CloudWatch Logs log stream that's associated with the container. The log group for Batch jobs is `/aws/batch/job`. Each container attempt receives a log stream name when they reach the `RUNNING` status. |
| `instanceType` | string | no |  | The instance type of the underlying host infrastructure of a multi-node parallel job.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. |
| `networkInterfaces` | list<[NetworkInterface](shapes-1.md#networkinterface)> | no |  | The network interfaces that are associated with the job. |
| `resourceRequirements` | list<[ResourceRequirement](shapes-1.md#resourcerequirement)> | no |  | The type and amount of resources to assign to a container. The supported resources include `GPU`, `MEMORY`, and `VCPU`. |
| `linuxParameters` | [LinuxParameters](shapes-2.md#linuxparameters) | no |  | Linux-specific modifications that are applied to the container, such as details for device mappings. |
| `logConfiguration` | [LogConfiguration](shapes-2.md#logconfiguration) | no |  | The log configuration specification for the container.<br>This parameter maps to `LogConfig` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `--log-driver` option to [docker run](https://docs.docker.com/engine/reference/run/). By default, containers use the same logging driver that the Docker daemon uses. However, the container might use a different logging driver than the Docker daemon by specifying a log driver with this parameter in the container definition. To use a different logging driver for a container, the log system must be configured properly on the container instance. Or, alternatively, it must be configured on a different log server for remote logging options. For more information on the options for different supported log drivers, see [Configure logging drivers](https://docs.docker.com/engine/admin/logging/overview/) in the Docker documentation.<br>Note:<br>Batch currently supports a subset of the logging drivers available to the Docker daemon (shown in the [LogConfiguration](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-batch-jobdefinition-containerproperties-logconfiguration.html) data type). Additional log drivers might be available in future releases of the Amazon ECS container agent.<br>This parameter requires version 1.18 of the Docker Remote API or greater on your container instance. To check the Docker Remote API version on your container instance, log in to your container instance and run the following command: `sudo docker version \| grep "Server API version"`<br>Note:<br>The Amazon ECS container agent running on a container instance must register the logging drivers available on that instance with the `ECS_AVAILABLE_LOGGING_DRIVERS` environment variable before containers placed on that instance can use these log configuration options. For more information, see [Amazon ECS container agent configuration](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-agent-config.html) in the Amazon Elastic Container Service Developer Guide. |
| `secrets` | list<[Secret](shapes-2.md#secret)> | no |  | The secrets to pass to the container. For more information, see [Specifying sensitive data](https://docs.aws.amazon.com/batch/latest/userguide/specifying-sensitive-data.html) in the Batch User Guide. |
| `networkConfiguration` | [NetworkConfiguration](shapes-1.md#networkconfiguration) | no |  | The network configuration for jobs that are running on Fargate resources. Jobs that are running on Amazon EC2 resources must not specify this parameter. |
| `fargatePlatformConfiguration` | [FargatePlatformConfiguration](shapes-1.md#fargateplatformconfiguration) | no |  | The platform configuration for jobs that are running on Fargate resources. Jobs that are running on Amazon EC2 resources must not specify this parameter. |
| `ephemeralStorage` | [EphemeralStorage](shapes-1.md#ephemeralstorage) | no |  | The amount of ephemeral storage allocated for the task. This parameter is used to expand the total amount of ephemeral storage available, beyond the default amount, for tasks hosted on Fargate. |
| `runtimePlatform` | [RuntimePlatform](shapes-2.md#runtimeplatform) | no |  | An object that represents the compute environment architecture for Batch jobs on Fargate. |
| `repositoryCredentials` | [RepositoryCredentials](shapes-1.md#repositorycredentials) | no |  | The private repository authentication credentials to use. |
| `enableExecuteCommand` | boolean | no |  | Determines whether execute command functionality is turned on for this task. If `true`, execute command functionality is turned on all the containers in the task. |

### ContainerProperties

- Kind: structure
- Container properties are used for Amazon ECS based job definitions. These properties to describe the container that's launched as part of a job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `image` | string | no |  | Required. The image used to start a container. This string is passed directly to the Docker daemon. Images in the Docker Hub registry are available by default. Other repositories are specified with `repository-url/image:tag`. It can be 255 characters long. It can contain uppercase and lowercase letters, numbers, hyphens (-), underscores (\_), colons (:), periods (.), forward slashes (/), and number signs (#). This parameter maps to `Image` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `IMAGE` parameter of [docker run](https://docs.docker.com/engine/reference/run/).<br>Note:<br>Docker image architecture must match the processor architecture of the compute resources that they're scheduled on. For example, ARM-based Docker images can only run on ARM-based compute resources.<br>- Images in Amazon ECR Public repositories use the full `registry/repository[:tag]` or `registry/repository[@digest]` naming conventions. For example, `public.ecr.aws/registry_alias/my-web-app:latest`.<br>- Images in Amazon ECR repositories use the full registry and repository URI (for example, `123456789012.dkr.ecr.<region-name>.amazonaws.com/<repository-name>`).<br>- Images in official repositories on Docker Hub use a single name (for example, `ubuntu` or `mongo`).<br>- Images in other repositories on Docker Hub are qualified with an organization name (for example, `amazon/amazon-ecs-agent`).<br>- Images in other online repositories are qualified further by a domain name (for example, `quay.io/assemblyline/ubuntu`). |
| `vcpus` | integer | no | deprecated: This field is deprecated, use resourceRequirements instead. | This parameter is deprecated, use `resourceRequirements` to specify the vCPU requirements for the job definition. It's not supported for jobs running on Fargate resources. For jobs running on Amazon EC2 resources, it specifies the number of vCPUs reserved for the job.<br>Each vCPU is equivalent to 1,024 CPU shares. This parameter maps to `CpuShares` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `--cpu-shares` option to [docker run](https://docs.docker.com/engine/reference/run/). The number of vCPUs must be specified but can be specified in several places. You must specify it at least once for each node. |
| `memory` | integer | no | deprecated: This field is deprecated, use resourceRequirements instead. | This parameter is deprecated, use `resourceRequirements` to specify the memory requirements for the job definition. It's not supported for jobs running on Fargate resources. For jobs that run on Amazon EC2 resources, it specifies the memory hard limit (in MiB) for a container. If your container attempts to exceed the specified number, it's terminated. You must specify at least 4 MiB of memory for a job using this parameter. The memory hard limit can be specified in several places. It must be specified for each node at least once. |
| `command` | list<string> | no |  | The command that's passed to the container. This parameter maps to `Cmd` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `COMMAND` parameter to [docker run](https://docs.docker.com/engine/reference/run/). For more information, see [https://docs.docker.com/engine/reference/builder/#cmd](https://docs.docker.com/engine/reference/builder/#cmd). |
| `jobRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM role that the container can assume for Amazon Web Services permissions. For more information, see [IAM roles for tasks](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-iam-roles.html) in the Amazon Elastic Container Service Developer Guide. |
| `executionRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the execution role that Batch can assume. For jobs that run on Fargate resources, you must provide an execution role. For more information, see [Batch execution IAM role](https://docs.aws.amazon.com/batch/latest/userguide/execution-IAM-role.html) in the Batch User Guide. |
| `volumes` | list<[Volume](shapes-2.md#volume)> | no |  | A list of data volumes used in a job. |
| `environment` | list<[KeyValuePair](shapes-1.md#keyvaluepair)> | no |  | The environment variables to pass to a container. This parameter maps to `Env` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `--env` option to [docker run](https://docs.docker.com/engine/reference/run/).<br>Important:<br>We don't recommend using plaintext environment variables for sensitive information, such as credential data.<br>Note:<br>Environment variables cannot start with "`AWS_BATCH`". This naming convention is reserved for variables that Batch sets. |
| `mountPoints` | list<[MountPoint](shapes-1.md#mountpoint)> | no |  | The mount points for data volumes in your container. This parameter maps to `Volumes` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `--volume` option to [docker run](https://docs.docker.com/engine/reference/run/). |
| `readonlyRootFilesystem` | boolean | no |  | When this parameter is true, the container is given read-only access to its root file system. This parameter maps to `ReadonlyRootfs` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `--read-only` option to `docker run`. |
| `privileged` | boolean | no |  | When this parameter is true, the container is given elevated permissions on the host container instance (similar to the `root` user). This parameter maps to `Privileged` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `--privileged` option to [docker run](https://docs.docker.com/engine/reference/run/). The default value is false.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources and shouldn't be provided, or specified as false. |
| `ulimits` | list<[Ulimit](shapes-2.md#ulimit)> | no |  | A list of `ulimits` to set in the container. This parameter maps to `Ulimits` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `--ulimit` option to [docker run](https://docs.docker.com/engine/reference/run/).<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources and shouldn't be provided. |
| `user` | string | no |  | The user name to use inside the container. This parameter maps to `User` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `--user` option to [docker run](https://docs.docker.com/engine/reference/run/). |
| `instanceType` | string | no |  | The instance type to use for a multi-node parallel job. All node groups in a multi-node parallel job must use the same instance type.<br>Note:<br>This parameter isn't applicable to single-node container jobs or jobs that run on Fargate resources, and shouldn't be provided. |
| `resourceRequirements` | list<[ResourceRequirement](shapes-1.md#resourcerequirement)> | no |  | The type and amount of resources to assign to a container. The supported resources include `GPU`, `MEMORY`, and `VCPU`. |
| `linuxParameters` | [LinuxParameters](shapes-2.md#linuxparameters) | no |  | Linux-specific modifications that are applied to the container, such as details for device mappings. |
| `logConfiguration` | [LogConfiguration](shapes-2.md#logconfiguration) | no |  | The log configuration specification for the container.<br>This parameter maps to `LogConfig` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `--log-driver` option to [docker run](https://docs.docker.com/engine/reference/run/). By default, containers use the same logging driver that the Docker daemon uses. However the container might use a different logging driver than the Docker daemon by specifying a log driver with this parameter in the container definition. To use a different logging driver for a container, the log system must be configured properly on the container instance (or on a different log server for remote logging options). For more information on the options for different supported log drivers, see [Configure logging drivers](https://docs.docker.com/engine/admin/logging/overview/) in the Docker documentation.<br>Note:<br>Batch currently supports a subset of the logging drivers available to the Docker daemon (shown in the [LogConfiguration](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-batch-jobdefinition-containerproperties-logconfiguration.html) data type).<br>This parameter requires version 1.18 of the Docker Remote API or greater on your container instance. To check the Docker Remote API version on your container instance, log in to your container instance and run the following command: `sudo docker version \| grep "Server API version"`<br>Note:<br>The Amazon ECS container agent running on a container instance must register the logging drivers available on that instance with the `ECS_AVAILABLE_LOGGING_DRIVERS` environment variable before containers placed on that instance can use these log configuration options. For more information, see [Amazon ECS container agent configuration](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-agent-config.html) in the Amazon Elastic Container Service Developer Guide. |
| `secrets` | list<[Secret](shapes-2.md#secret)> | no |  | The secrets for the container. For more information, see [Specifying sensitive data](https://docs.aws.amazon.com/batch/latest/userguide/specifying-sensitive-data.html) in the Batch User Guide. |
| `networkConfiguration` | [NetworkConfiguration](shapes-1.md#networkconfiguration) | no |  | The network configuration for jobs that are running on Fargate resources. Jobs that are running on Amazon EC2 resources must not specify this parameter. |
| `fargatePlatformConfiguration` | [FargatePlatformConfiguration](shapes-1.md#fargateplatformconfiguration) | no |  | The platform configuration for jobs that are running on Fargate resources. Jobs that are running on Amazon EC2 resources must not specify this parameter. |
| `enableExecuteCommand` | boolean | no |  | Determines whether execute command functionality is turned on for this task. If `true`, execute command functionality is turned on all the containers in the task. |
| `ephemeralStorage` | [EphemeralStorage](shapes-1.md#ephemeralstorage) | no |  | The amount of ephemeral storage to allocate for the task. This parameter is used to expand the total amount of ephemeral storage available, beyond the default amount, for tasks hosted on Fargate. |
| `runtimePlatform` | [RuntimePlatform](shapes-2.md#runtimeplatform) | no |  | An object that represents the compute environment architecture for Batch jobs on Fargate. |
| `repositoryCredentials` | [RepositoryCredentials](shapes-1.md#repositorycredentials) | no |  | The private repository authentication credentials to use. |

### EcsProperties

- Kind: structure
- An object that contains the properties for the Amazon ECS resources of a job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskProperties` | list<[EcsTaskProperties](shapes-2.md#ecstaskproperties)> | yes |  | An object that contains the properties for the Amazon ECS task definition of a job.<br>Note:<br>This object is currently limited to one task element. However, the task element can run up to 10 containers. |

### EcsPropertiesDetail

- Kind: structure
- An object that contains the details for the Amazon ECS resources of a job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskProperties` | list<[EcsTaskDetails](shapes-2.md#ecstaskdetails)> | no |  | The properties for the Amazon ECS task definition of a job. |

### EcsPropertiesOverride

- Kind: structure
- An object that contains overrides for the Amazon ECS task definition of a job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskProperties` | list<[TaskPropertiesOverride](shapes-2.md#taskpropertiesoverride)> | no |  | The overrides for the Amazon ECS task definition of a job.<br>Note:<br>This object is currently limited to one element. |

### EcsTaskDetails

- Kind: structure
- The details of a task definition that describes the container and volume definitions of an Amazon ECS task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containers` | list<[TaskContainerDetails](shapes-2.md#taskcontainerdetails)> | no |  | A list of containers that are included in the `taskProperties` list. |
| `containerInstanceArn` | string | no |  | The Amazon Resource Name (ARN) of the container instance that hosts the task. |
| `taskArn` | string | no |  | The ARN of the Amazon ECS task. |
| `ephemeralStorage` | [EphemeralStorage](shapes-1.md#ephemeralstorage) | no |  | The amount of ephemeral storage allocated for the task. |
| `executionRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the execution role that Batch can assume. For more information, see [Batch execution IAM role](https://docs.aws.amazon.com/batch/latest/userguide/execution-IAM-role.html) in the Batch User Guide. |
| `platformVersion` | string | no |  | The Fargate platform version where the jobs are running. |
| `ipcMode` | string | no |  | The IPC resource namespace to use for the containers in the task. The valid values are `host`, `task`, or `none`. For more information see `ipcMode` in [EcsTaskProperties](https://docs.aws.amazon.com/batch/latest/APIReference/API_EcsTaskProperties.html). |
| `taskRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM role that the container can assume for Amazon Web Services permissions. For more information, see [IAM roles for tasks](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task-iam-roles.html) in the Amazon Elastic Container Service Developer Guide.<br>Note:<br>This is object is comparable to [ContainerProperties:jobRoleArn](https://docs.aws.amazon.com/batch/latest/APIReference/API_ContainerProperties.html). |
| `pidMode` | string | no |  | The process namespace to use for the containers in the task. The valid values are `host`, or `task`. For more information see `pidMode` in [EcsTaskProperties](https://docs.aws.amazon.com/batch/latest/APIReference/API_EcsTaskProperties.html). |
| `networkConfiguration` | [NetworkConfiguration](shapes-1.md#networkconfiguration) | no |  | The network configuration for jobs that are running on Fargate resources. Jobs that are running on Amazon EC2 resources must not specify this parameter. |
| `runtimePlatform` | [RuntimePlatform](shapes-2.md#runtimeplatform) | no |  | An object that represents the compute environment architecture for Batch jobs on Fargate or Amazon ECS Managed Instances. Contains the operating system family and CPU architecture of the task. |
| `volumes` | list<[Volume](shapes-2.md#volume)> | no |  | A list of data volumes used in a job. |
| `enableExecuteCommand` | boolean | no |  | Determines whether execute command functionality is turned on for this task. If `true`, execute command functionality is turned on all the containers in the task. |
| `networkMode` | string | no |  | The network mode configured for the task. This field is populated for jobs running on Amazon ECS Managed Instances (`MANAGED_INSTANCES` platform capability) and always returns `host`. |

### EcsTaskProperties

- Kind: structure
- The properties for a task definition that describes the container and volume definitions of an Amazon ECS task. You can specify which Docker images to use, the required resources, and other configurations related to launching the task definition through an Amazon ECS service or task.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containers` | list<[TaskContainerProperties](shapes-2.md#taskcontainerproperties)> | yes |  | This object is a list of containers. |
| `ephemeralStorage` | [EphemeralStorage](shapes-1.md#ephemeralstorage) | no |  | The amount of ephemeral storage to allocate for the task. This parameter is used to expand the total amount of ephemeral storage available, beyond the default amount, for tasks hosted on Fargate. |
| `executionRoleArn` | string | no |  | The Amazon Resource Name (ARN) of the execution role that Batch can assume. For jobs that run on Fargate resources, you must provide an execution role. For more information, see [Batch execution IAM role](https://docs.aws.amazon.com/batch/latest/userguide/execution-IAM-role.html) in the Batch User Guide. |
| `platformVersion` | string | no |  | The Fargate platform version where the jobs are running. A platform version is specified only for jobs that are running on Fargate resources. If one isn't specified, the `LATEST` platform version is used by default. This uses a recent, approved version of the Fargate platform for compute resources. For more information, see [Fargate platform versions](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/platform_versions.html) in the Amazon Elastic Container Service Developer Guide. |
| `ipcMode` | string | no |  | The IPC resource namespace to use for the containers in the task. The valid values are `host`, `task`, or `none`.<br>If `host` is specified, all containers within the tasks that specified the `host` IPC mode on the same container instance share the same IPC resources with the host Amazon EC2 instance.<br>If `task` is specified, all containers within the specified `task` share the same IPC resources.<br>If `none` is specified, the IPC resources within the containers of a task are private, and are not shared with other containers in a task or on the container instance.<br>If no value is specified, then the IPC resource namespace sharing depends on the Docker daemon setting on the container instance. For more information, see [IPC settings](https://docs.docker.com/engine/reference/run/#ipc-settings---ipc) in the Docker run reference.<br>Note:<br>This parameter is not supported for jobs that run on Fargate resources. |
| `taskRoleArn` | string | no |  | The Amazon Resource Name (ARN) that's associated with the Amazon ECS task.<br>Note:<br>This is object is comparable to [ContainerProperties:jobRoleArn](https://docs.aws.amazon.com/batch/latest/APIReference/API_ContainerProperties.html). |
| `pidMode` | string | no |  | The process namespace to use for the containers in the task. The valid values are `host` or `task`. For example, monitoring sidecars might need `pidMode` to access information about other containers running in the same task.<br>If `host` is specified, all containers within the tasks that specified the `host` PID mode on the same container instance share the process namespace with the host Amazon EC2 instance.<br>If `task` is specified, all containers within the specified task share the same process namespace.<br>If no value is specified, the default is a private namespace for each container. For more information, see [PID settings](https://docs.docker.com/engine/reference/run/#pid-settings---pid) in the Docker run reference. |
| `networkConfiguration` | [NetworkConfiguration](shapes-1.md#networkconfiguration) | no |  | The network configuration for jobs that are running on Fargate resources. Jobs that are running on Amazon EC2 resources or Amazon ECS Managed Instances must not specify this parameter. |
| `runtimePlatform` | [RuntimePlatform](shapes-2.md#runtimeplatform) | no |  | An object that represents the compute environment architecture for Batch jobs on Fargate or Amazon ECS Managed Instances. Use this to specify the operating system family (`operatingSystemFamily`) and CPU architecture (`cpuArchitecture`).<br>For Amazon ECS Managed Instances, the valid value for `operatingSystemFamily` is `LINUX` (default). The valid values for `cpuArchitecture` are `X86_64` and `ARM64`. |
| `volumes` | list<[Volume](shapes-2.md#volume)> | no |  | A list of volumes that are associated with the job. |
| `enableExecuteCommand` | boolean | no |  | Determines whether execute command functionality is turned on for this task. If `true`, execute command functionality is turned on all the containers in the task. |
| `networkMode` | string | no |  | The network mode to use for the task. Valid values: `host`. When not specified, the default is `host`.<br>With `host` mode, the container shares the host instance's network stack directly. When running tasks that use the `host` network mode, do not run containers using the root user (UID 0). Running as root grants unrestricted access to host resources and increases the attack surface.<br>This parameter only applies to jobs running on Amazon ECS Managed Instances (`MANAGED_INSTANCES` platform capability). It cannot be specified for Fargate or Amazon EC2 platform job definitions. |

### FairsharePolicy

- Kind: structure
- The fair-share scheduling policy details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `shareDecaySeconds` | integer | no |  | The amount of time (in seconds) to use to calculate a fair-share percentage for each share identifier in use. A value of zero (0) indicates the default minimum time window (600 seconds). The maximum supported value is 604800 (1 week).<br>The decay allows for more recently run jobs to have more weight than jobs that ran earlier. Consider adjusting this number if you have jobs that (on average) run longer than ten minutes, or a large difference in job count or job run times between share identifiers, and the allocation of resources doesn't meet your needs. |
| `computeReservation` | integer | no |  | A value used to reserve some of the available maximum vCPU for share identifiers that aren't already used.<br>The reserved ratio is `(computeReservation/100)^ActiveFairShares` where `ActiveFairShares` is the number of active share identifiers.<br>For example, a `computeReservation` value of 50 indicates that Batch reserves 50% of the maximum available vCPU if there's only one share identifier. It reserves 25% if there are two share identifiers. It reserves 12.5% if there are three share identifiers. A `computeReservation` value of 25 indicates that Batch should reserve 25% of the maximum available vCPU if there's only one share identifier, 6.25% if there are two fair share identifiers, and 1.56% if there are three share identifiers.<br>The minimum value is 0 and the maximum value is 99. |
| `shareDistribution` | list<[ShareAttributes](shapes-2.md#shareattributes)> | no |  | An array of `SharedIdentifier` objects that contain the weights for the share identifiers for the fair-share policy. Share identifiers that aren't included have a default weight of `1.0`. |

### JobDefinition

- Kind: structure
- An object that represents an Batch job definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobDefinitionName` | string | yes |  | The name of the job definition. |
| `jobDefinitionArn` | string | yes |  | The Amazon Resource Name (ARN) for the job definition. |
| `revision` | integer | yes |  | The revision of the job definition. |
| `status` | string | no |  | The status of the job definition. |
| `type` | string | yes |  | The type of job definition. It's either `container` or `multinode`. If the job is run on Fargate resources, then `multinode` isn't supported. For more information about multi-node parallel jobs, see [Creating a multi-node parallel job definition](https://docs.aws.amazon.com/batch/latest/userguide/multi-node-job-def.html) in the Batch User Guide. |
| `schedulingPriority` | integer | no |  | The scheduling priority of the job definition. This only affects jobs in job queues with a fair-share policy. Jobs with a higher scheduling priority are scheduled before jobs with a lower scheduling priority. |
| `parameters` | map<string, string> | no |  | Default parameters or parameter substitution placeholders that are set in the job definition. Parameters are specified as a key-value pair mapping. Parameters in a `SubmitJob` request override any corresponding parameter defaults from the job definition. For more information about specifying parameters, see [Job definition parameters](https://docs.aws.amazon.com/batch/latest/userguide/job_definition_parameters.html) in the Batch User Guide. |
| `retryStrategy` | [RetryStrategy](shapes-1.md#retrystrategy) | no |  | The retry strategy to use for failed jobs that are submitted with this job definition. |
| `containerProperties` | [ContainerProperties](shapes-2.md#containerproperties) | no |  | An object with properties specific to Amazon ECS-based jobs. When `containerProperties` is used in the job definition, it can't be used in addition to `eksProperties`, `ecsProperties`, or `nodeProperties`. |
| `timeout` | [JobTimeout](shapes-1.md#jobtimeout) | no |  | The timeout time for jobs that are submitted with this job definition. After the amount of time you specify passes, Batch terminates your jobs if they aren't finished. |
| `nodeProperties` | [NodeProperties](shapes-2.md#nodeproperties) | no |  | An object with properties that are specific to multi-node parallel jobs. When `nodeProperties` is used in the job definition, it can't be used in addition to `containerProperties`, `ecsProperties`, or `eksProperties`.<br>Note:<br>If the job runs on Fargate resources, don't specify `nodeProperties`. We recommend `ecsProperties`, which supports both single-container and multi-container jobs. `containerProperties` is also supported for single-container jobs. |
| `tags` | map<string, string> | no | length 1..50 | The tags that are applied to the job definition. |
| `propagateTags` | boolean | no |  | Specifies whether to propagate the tags from the job or job definition to the corresponding Amazon ECS task. If no value is specified, the tags aren't propagated. Tags can only be propagated to the tasks when the tasks are created. For tags with the same name, job tags are given priority over job definitions tags. If the total number of combined tags from the job and job definition is over 50, the job is moved to the `FAILED` state. |
| `platformCapabilities` | list<[PlatformCapability](shapes-1.md#platformcapability)> | no |  | The platform capabilities required by the job definition. If no value is specified, it defaults to `EC2`. Jobs run on Fargate resources specify `FARGATE`. Jobs run on Amazon ECS Managed Instances specify `MANAGED_INSTANCES`. |
| `ecsProperties` | [EcsProperties](shapes-2.md#ecsproperties) | no |  | An object that contains the properties for the Amazon ECS resources of a job.When `ecsProperties` is used in the job definition, it can't be used in addition to `containerProperties`, `eksProperties`, or `nodeProperties`. |
| `eksProperties` | [EksProperties](shapes-1.md#eksproperties) | no |  | An object with properties that are specific to Amazon EKS-based jobs. When `eksProperties` is used in the job definition, it can't be used in addition to `containerProperties`, `ecsProperties`, or `nodeProperties`. |
| `containerOrchestrationType` | [OrchestrationType](shapes-1.md#orchestrationtype) | no |  | The orchestration type of the compute environment. The valid values are `ECS` (default) or `EKS`. |
| `consumableResourceProperties` | [ConsumableResourceProperties](shapes-1.md#consumableresourceproperties) | no |  | Contains a list of consumable resources required by the job. |

### JobDetail

- Kind: structure
- An object that represents an Batch job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobArn` | string | no |  | The Amazon Resource Name (ARN) of the job. |
| `jobName` | string | yes |  | The job name. |
| `jobId` | string | yes |  | The job ID. |
| `jobQueue` | string | yes |  | The Amazon Resource Name (ARN) of the job queue that the job is associated with. |
| `status` | [JobStatus](shapes-1.md#jobstatus) | yes |  | The current status for the job.<br>Note:<br>If your jobs don't progress to `STARTING`, see [Jobs stuck in RUNNABLE status](https://docs.aws.amazon.com/batch/latest/userguide/troubleshooting.html#job_stuck_in_runnable) in the troubleshooting section of the Batch User Guide. |
| `shareIdentifier` | string | no |  | The share identifier for the job. |
| `schedulingPriority` | integer | no |  | The scheduling policy of the job definition. This only affects jobs in job queues with a fair-share policy. Jobs with a higher scheduling priority are scheduled before jobs with a lower scheduling priority. |
| `attempts` | list<[AttemptDetail](shapes-1.md#attemptdetail)> | no |  | A list of job attempts that are associated with this job. |
| `statusReason` | string | no |  | A short, human-readable string to provide more details for the current status of the job.<br>- `CAPACITY:INSUFFICIENT_INSTANCE_CAPACITY` - All compute environments have insufficient capacity to service the job.<br>- `MISCONFIGURATION:COMPUTE_ENVIRONMENT_MAX_RESOURCE` - All compute environments have a `maxVcpu` setting that is smaller than the job requirements.<br>- `MISCONFIGURATION:JOB_RESOURCE_REQUIREMENT` - All compute environments have no connected instances that meet the job requirements.<br>- `MISCONFIGURATION:SERVICE_ROLE_PERMISSIONS` - All compute environments have problems with the service role permissions. |
| `createdAt` | long | no |  | The Unix timestamp (in milliseconds) for when the job was created. For non-array jobs and parent array jobs, this is when the job entered the `SUBMITTED` state. This is specifically at the time [SubmitJob](https://docs.aws.amazon.com/batch/latest/APIReference/API_SubmitJob.html) was called. For array child jobs, this is when the child job was spawned by its parent and entered the `PENDING` state. |
| `retryStrategy` | [RetryStrategy](shapes-1.md#retrystrategy) | no |  | The retry strategy to use for this job if an attempt fails. |
| `startedAt` | long | yes |  | The Unix timestamp (in milliseconds) for when the job was started. More specifically, it's when the job transitioned from the `STARTING` state to the `RUNNING` state. |
| `stoppedAt` | long | no |  | The Unix timestamp (in milliseconds) for when the job was stopped. More specifically, it's when the job transitioned from the `RUNNING` state to a terminal state, such as `SUCCEEDED` or `FAILED`. |
| `dependsOn` | list<[JobDependency](shapes-1.md#jobdependency)> | no |  | A list of job IDs that this job depends on. |
| `jobDefinition` | string | yes |  | The Amazon Resource Name (ARN) of the job definition that this job uses. |
| `parameters` | map<string, string> | no |  | Additional parameters that are passed to the job that replace parameter substitution placeholders or override any corresponding parameter defaults from the job definition. |
| `container` | [ContainerDetail](shapes-2.md#containerdetail) | no |  | An object that represents the details for the container that's associated with the job. If the details are for a multiple-container job, this object will be empty. |
| `nodeDetails` | [NodeDetails](shapes-1.md#nodedetails) | no |  | An object that represents the details of a node that's associated with a multi-node parallel job. |
| `nodeProperties` | [NodeProperties](shapes-2.md#nodeproperties) | no |  | An object that represents the node properties of a multi-node parallel job.<br>Note:<br>This isn't applicable to jobs that are running on Fargate resources. |
| `arrayProperties` | [ArrayPropertiesDetail](shapes-1.md#arraypropertiesdetail) | no |  | The array properties of the job, if it's an array job. |
| `timeout` | [JobTimeout](shapes-1.md#jobtimeout) | no |  | The timeout configuration for the job. |
| `tags` | map<string, string> | no | length 1..50 | The tags that are applied to the job. |
| `propagateTags` | boolean | no |  | Specifies whether to propagate the tags from the job or job definition to the corresponding Amazon ECS task. If no value is specified, the tags aren't propagated. Tags can only be propagated to the tasks when the tasks are created. For tags with the same name, job tags are given priority over job definitions tags. If the total number of combined tags from the job and job definition is over 50, the job is moved to the `FAILED` state. |
| `platformCapabilities` | list<[PlatformCapability](shapes-1.md#platformcapability)> | no |  | The platform capabilities required by the job definition. If no value is specified, it defaults to `EC2`. Jobs run on Fargate resources specify `FARGATE`. Jobs run on Amazon ECS Managed Instances specify `MANAGED_INSTANCES`. |
| `eksProperties` | [EksPropertiesDetail](shapes-1.md#ekspropertiesdetail) | no |  | An object with various properties that are specific to Amazon EKS based jobs. |
| `eksAttempts` | list<[EksAttemptDetail](shapes-1.md#eksattemptdetail)> | no |  | A list of job attempts that are associated with this job. |
| `ecsProperties` | [EcsPropertiesDetail](shapes-2.md#ecspropertiesdetail) | no |  | An object with properties that are specific to Amazon ECS-based jobs. |
| `isCancelled` | boolean | no |  | Indicates whether the job is cancelled. |
| `isTerminated` | boolean | no |  | Indicates whether the job is terminated. |
| `consumableResourceProperties` | [ConsumableResourceProperties](shapes-1.md#consumableresourceproperties) | no |  | Contains a list of consumable resources required by the job. |

### JobQueueDetail

- Kind: structure
- An object that represents the details for an Batch job queue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobQueueName` | string | yes |  | The job queue name. |
| `jobQueueArn` | string | yes |  | The Amazon Resource Name (ARN) of the job queue. |
| `state` | [JQState](shapes-1.md#jqstate) | yes |  | Describes the ability of the queue to accept new jobs. If the job queue state is `ENABLED`, it can accept jobs. If the job queue state is `DISABLED`, new jobs can't be added to the queue, but jobs already in the queue can finish. |
| `schedulingPolicyArn` | string | no |  | The Amazon Resource Name (ARN) of the scheduling policy. The format is `aws:Partition:batch:Region:Account:scheduling-policy/Name`. For example, `aws:aws:batch:us-west-2:123456789012:scheduling-policy/MySchedulingPolicy`. |
| `status` | [JQStatus](shapes-1.md#jqstatus) | no |  | The status of the job queue (for example, `CREATING` or `VALID`). |
| `statusReason` | string | no |  | A short, human-readable string to provide additional details for the current status of the job queue. |
| `priority` | integer | yes |  | The priority of the job queue. Job queue priority determines the order that job queues are evaluated when multiple queues dispatch jobs within a shared compute environment. A higher value for `priority` indicates a higher priority. Queues are evaluated in cycles, in descending order by priority. For example, a job queue with a priority value of `10` is evaluated before a queue with a priority value of `1`. All of the compute environments must be either Amazon EC2 (`EC2` or `SPOT`) or Fargate (`FARGATE` or `FARGATE_SPOT`). Amazon EC2 and Fargate compute environments can't be mixed.<br>Note:<br>Job queue priority doesn't guarantee that a particular job executes before a job in a lower priority queue. Jobs added to higher priority queues during the queue evaluation cycle might not be evaluated until the next cycle. A job is dispatched from a queue only if resources are available when the queue is evaluated. If there are insufficient resources available at that time, the cycle proceeds to the next queue. This means that jobs added to higher priority queues might have to wait for jobs in multiple lower priority queues to complete before they are dispatched. You can use job dependencies to control the order for jobs from queues with different priorities. For more information, see [Job Dependencies](https://docs.aws.amazon.com/batch/latest/userguide/job_dependencies.html) in the Batch User Guide. |
| `computeEnvironmentOrder` | list<[ComputeEnvironmentOrder](shapes-1.md#computeenvironmentorder)> | yes |  | The compute environments that are attached to the job queue and the order that job placement is preferred. Compute environments are selected for job placement in ascending order. |
| `serviceEnvironmentOrder` | list<[ServiceEnvironmentOrder](shapes-2.md#serviceenvironmentorder)> | no |  | The order of the service environment associated with the job queue. Job queues with a higher priority are evaluated first when associated with the same service environment. |
| `jobQueueType` | [JobQueueType](shapes-1.md#jobqueuetype) | no |  | The type of job queue. For service jobs that run on SageMaker Training, this value is `SAGEMAKER_TRAINING`. For regular container jobs, this value is `EKS`, `ECS`, or `ECS_FARGATE` depending on the compute environment. |
| `tags` | map<string, string> | no | length 1..50 | The tags that are applied to the job queue. For more information, see [Tagging your Batch resources](https://docs.aws.amazon.com/batch/latest/userguide/using-tags.html) in Batch User Guide. |
| `jobStateTimeLimitActions` | list<[JobStateTimeLimitAction](shapes-1.md#jobstatetimelimitaction)> | no |  | The set of actions that Batch perform on jobs that remain at the head of the job queue in the specified state longer than specified times. Batch will perform each action after `maxTimeSeconds` has passed. |

### LatestServiceJobAttempt

- Kind: structure
- Information about the latest attempt of a service job. A Service job can transition from `SCHEDULED` back to `RUNNABLE` state when they encounter capacity constraints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceResourceId` | [ServiceResourceId](shapes-2.md#serviceresourceid) | no |  | The service resource identifier associated with the service job attempt. |

### LaunchTemplateSpecification

- Kind: structure
- An object that represents a launch template that's associated with a compute resource. You must specify either the launch template ID or launch template name in the request, but not both.<br>If security groups are specified using both the `securityGroupIds` parameter of `CreateComputeEnvironment` and the launch template, the values in the `securityGroupIds` parameter of `CreateComputeEnvironment` will be used.<br>Note:<br>This object isn't applicable to jobs that are running on Fargate resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `launchTemplateId` | string | no |  | The ID of the launch template. |
| `launchTemplateName` | string | no |  | The name of the launch template. |
| `version` | string | no |  | The version number of the launch template, `$Default`, or `$Latest`.<br>If the value is `$Default`, the default version of the launch template is used. If the value is `$Latest`, the latest version of the launch template is used.<br>Important:<br>If the AMI ID that's used in a compute environment is from the launch template, the AMI isn't changed when the compute environment is updated. It's only changed if the `updateToLatestImageVersion` parameter for the compute environment is set to `true`. During an infrastructure update, if either `$Default` or `$Latest` is specified, Batch re-evaluates the launch template version, and it might use a different version of the launch template. This is the case even if the launch template isn't specified in the update. When updating a compute environment, changing the launch template requires an infrastructure update of the compute environment. For more information, see [Updating compute environments](https://docs.aws.amazon.com/batch/latest/userguide/updating-compute-environments.html) in the Batch User Guide.<br>Default: `$Default`<br>Latest: `$Latest` |
| `overrides` | list<[LaunchTemplateSpecificationOverride](shapes-2.md#launchtemplatespecificationoverride)> | no |  | A launch template to use in place of the default launch template. You must specify either the launch template ID or launch template name in the request, but not both.<br>You can specify up to ten (10) launch template overrides that are associated to unique instance types or families for each compute environment.<br>Note:<br>To unset all override templates for a compute environment, you can pass an empty array to the [UpdateComputeEnvironment.overrides](https://docs.aws.amazon.com/batch/latest/APIReference/API_UpdateComputeEnvironment.html) parameter, or not include the `overrides` parameter when submitting the `UpdateComputeEnvironment` API operation. |
| `userdataType` | [UserdataType](shapes-2.md#userdatatype) | no |  | The EKS node initialization process to use. You only need to specify this value if you are using a custom AMI. The default value is `EKS_BOOTSTRAP_SH`. If imageType is a custom AMI based on EKS_AL2023 or EKS_AL2023_NVIDIA then you must choose `EKS_NODEADM`. |

### LaunchTemplateSpecificationOverride

- Kind: structure
- An object that represents a launch template to use in place of the default launch template. You must specify either the launch template ID or launch template name in the request, but not both.<br>If security groups are specified using both the `securityGroupIds` parameter of `CreateComputeEnvironment` and the launch template, the values in the `securityGroupIds` parameter of `CreateComputeEnvironment` will be used.<br>You can define up to ten (10) overrides for each compute environment.<br>Note:<br>This object isn't applicable to jobs that are running on Fargate resources.<br>Note:<br>To unset all override templates for a compute environment, you can pass an empty array to the [UpdateComputeEnvironment.overrides](https://docs.aws.amazon.com/batch/latest/APIReference/API_UpdateComputeEnvironment.html) parameter, or not include the `overrides` parameter when submitting the `UpdateComputeEnvironment` API operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `launchTemplateId` | string | no |  | The ID of the launch template.<br>Note: If you specify the `launchTemplateId` you can't specify the `launchTemplateName` as well. |
| `launchTemplateName` | string | no |  | The name of the launch template.<br>Note: If you specify the `launchTemplateName` you can't specify the `launchTemplateId` as well. |
| `version` | string | no |  | The version number of the launch template, `$Default`, or `$Latest`.<br>If the value is `$Default`, the default version of the launch template is used. If the value is `$Latest`, the latest version of the launch template is used.<br>Important:<br>If the AMI ID that's used in a compute environment is from the launch template, the AMI isn't changed when the compute environment is updated. It's only changed if the `updateToLatestImageVersion` parameter for the compute environment is set to `true`. During an infrastructure update, if either `$Default` or `$Latest` is specified, Batch re-evaluates the launch template version, and it might use a different version of the launch template. This is the case even if the launch template isn't specified in the update. When updating a compute environment, changing the launch template requires an infrastructure update of the compute environment. For more information, see [Updating compute environments](https://docs.aws.amazon.com/batch/latest/userguide/updating-compute-environments.html) in the Batch User Guide.<br>Default: `$Default`<br>Latest: `$Latest` |
| `targetInstanceTypes` | list<string> | no |  | The instance type or family that this override launch template should be applied to.<br>This parameter is required when defining a launch template override.<br>Information included in this parameter must meet the following requirements:<br>- Must be a valid Amazon EC2 instance type or family.<br>- The following Batch `InstanceTypes` are not allowed: `optimal`, `default_x86_64`, and `default_arm64`.<br>- `targetInstanceTypes` can target only instance types and families that are included within the [`ComputeResource.instanceTypes`](https://docs.aws.amazon.com/batch/latest/APIReference/API_ComputeResource.html#Batch-Type-ComputeResource-instanceTypes) set. `targetInstanceTypes` doesn't need to include all of the instances from the `instanceType` set, but at least a subset. For example, if `ComputeResource.instanceTypes` includes `[m5, g5]`, `targetInstanceTypes` can include `[m5.2xlarge]` and `[m5.large]` but not `[c5.large]`.<br>- `targetInstanceTypes` included within the same launch template override or across launch template overrides can't overlap for the same compute environment. For example, you can't define one launch template override to target an instance family and another define an instance type within this same family. |
| `userdataType` | [UserdataType](shapes-2.md#userdatatype) | no |  | The EKS node initialization process to use. You only need to specify this value if you are using a custom AMI. The default value is `EKS_BOOTSTRAP_SH`. If imageType is a custom AMI based on EKS_AL2023 or EKS_AL2023_NVIDIA then you must choose `EKS_NODEADM`. |

### LinuxParameters

- Kind: structure
- Linux-specific modifications that are applied to the container, such as details for device mappings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `devices` | list<[Device](shapes-1.md#device)> | no |  | Any of the host devices to expose to the container. This parameter maps to `Devices` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `--device` option to [docker run](https://docs.docker.com/engine/reference/run/).<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't provide it for these jobs. |
| `initProcessEnabled` | boolean | no |  | If true, run an `init` process inside the container that forwards signals and reaps processes. This parameter maps to the `--init` option to [docker run](https://docs.docker.com/engine/reference/run/). This parameter requires version 1.25 of the Docker Remote API or greater on your container instance. To check the Docker Remote API version on your container instance, log in to your container instance and run the following command: `sudo docker version \| grep "Server API version"` |
| `sharedMemorySize` | integer | no |  | The value for the size (in MiB) of the `/dev/shm` volume. This parameter maps to the `--shm-size` option to [docker run](https://docs.docker.com/engine/reference/run/).<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't provide it for these jobs. |
| `tmpfs` | list<[Tmpfs](shapes-2.md#tmpfs)> | no |  | The container path, mount options, and size (in MiB) of the `tmpfs` mount. This parameter maps to the `--tmpfs` option to [docker run](https://docs.docker.com/engine/reference/run/).<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't provide this parameter for this resource type. |
| `maxSwap` | integer | no |  | The total amount of swap memory (in MiB) a container can use. This parameter is translated to the `--memory-swap` option to [docker run](https://docs.docker.com/engine/reference/run/) where the value is the sum of the container memory plus the `maxSwap` value. For more information, see [`--memory-swap` details](https://docs.docker.com/config/containers/resource_constraints/#--memory-swap-details) in the Docker documentation.<br>If a `maxSwap` value of `0` is specified, the container doesn't use swap. Accepted values are `0` or any positive integer. If the `maxSwap` parameter is omitted, the container doesn't use the swap configuration for the container instance on which it runs. A `maxSwap` value must be set for the `swappiness` parameter to be used.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't provide it for these jobs. |
| `swappiness` | integer | no |  | You can use this parameter to tune a container's memory swappiness behavior. A `swappiness` value of `0` causes swapping to not occur unless absolutely necessary. A `swappiness` value of `100` causes pages to be swapped aggressively. Valid values are whole numbers between `0` and `100`. If the `swappiness` parameter isn't specified, a default value of `60` is used. If a value isn't specified for `maxSwap`, then this parameter is ignored. If `maxSwap` is set to 0, the container doesn't use swap. This parameter maps to the `--memory-swappiness` option to [docker run](https://docs.docker.com/engine/reference/run/).<br>Consider the following when you use a per-container swap configuration.<br>- Swap space must be enabled and allocated on the container instance for the containers to use.<br>Note:<br>By default, the Amazon ECS optimized AMIs don't have swap enabled. You must enable swap on the instance to use this feature. For more information, see [Instance store swap volumes](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-store-swap-volumes.html) in the Amazon EC2 User Guide for Linux Instances or [How do I allocate memory to work as swap space in an Amazon EC2 instance by using a swap file?](http://aws.amazon.com/premiumsupport/knowledge-center/ec2-memory-swap-file/)<br>- The swap space parameters are only supported for job definitions using EC2 resources.<br>- If the `maxSwap` and `swappiness` parameters are omitted from a job definition, each container has a default `swappiness` value of 60. Moreover, the total swap usage is limited to two times the memory reservation of the container.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't provide it for these jobs. |

### LogConfiguration

- Kind: structure
- Log configuration options to send to a custom log driver for the container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logDriver` | [LogDriver](shapes-1.md#logdriver) | yes |  | The log driver to use for the container. The valid values that are listed for this parameter are log drivers that the Amazon ECS container agent can communicate with by default.<br>The supported log drivers are `awsfirelens`, `awslogs`, `fluentd`, `gelf`, `json-file`, `journald`, `logentries`, `syslog`, and `splunk`.<br>Note:<br>Jobs that are running on Fargate resources are restricted to the `awslogs` and `splunk` log drivers.<br>awsfirelens<br>Specifies the firelens logging driver. For more information on configuring Firelens, see [Send Amazon ECS logs to an Amazon Web Services service or Amazon Web Services Partner](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/using_firelens.html) in the Amazon Elastic Container Service Developer Guide.<br>awslogs<br>Specifies the Amazon CloudWatch Logs logging driver. For more information, see [Using the awslogs log driver](https://docs.aws.amazon.com/batch/latest/userguide/using_awslogs.html) in the Batch User Guide and [Amazon CloudWatch Logs logging driver](https://docs.docker.com/config/containers/logging/awslogs/) in the Docker documentation.<br>fluentd<br>Specifies the Fluentd logging driver. For more information including usage and options, see [Fluentd logging driver](https://docs.docker.com/config/containers/logging/fluentd/) in the Docker documentation.<br>gelf<br>Specifies the Graylog Extended Format (GELF) logging driver. For more information including usage and options, see [Graylog Extended Format logging driver](https://docs.docker.com/config/containers/logging/gelf/) in the Docker documentation.<br>journald<br>Specifies the journald logging driver. For more information including usage and options, see [Journald logging driver](https://docs.docker.com/config/containers/logging/journald/) in the Docker documentation.<br>json-file<br>Specifies the JSON file logging driver. For more information including usage and options, see [JSON File logging driver](https://docs.docker.com/config/containers/logging/json-file/) in the Docker documentation.<br>splunk<br>Specifies the Splunk logging driver. For more information including usage and options, see [Splunk logging driver](https://docs.docker.com/config/containers/logging/splunk/) in the Docker documentation.<br>syslog<br>Specifies the syslog logging driver. For more information including usage and options, see [Syslog logging driver](https://docs.docker.com/config/containers/logging/syslog/) in the Docker documentation.<br>Note:<br>If you have a custom driver that's not listed earlier that you want to work with the Amazon ECS container agent, you can fork the Amazon ECS container agent project that's [available on GitHub](https://github.com/aws/amazon-ecs-agent) and customize it to work with that driver. We encourage you to submit pull requests for changes that you want to have included. However, Amazon Web Services doesn't currently support running modified copies of this software.<br>This parameter requires version 1.18 of the Docker Remote API or greater on your container instance. To check the Docker Remote API version on your container instance, log in to your container instance and run the following command: `sudo docker version \| grep "Server API version"` |
| `options` | map<string, string> | no |  | The configuration options to send to the log driver. This parameter requires version 1.19 of the Docker Remote API or greater on your container instance. To check the Docker Remote API version on your container instance, log in to your container instance and run the following command: `sudo docker version \| grep "Server API version"` |
| `secretOptions` | list<[Secret](shapes-2.md#secret)> | no |  | The secrets to pass to the log configuration. For more information, see [Specifying sensitive data](https://docs.aws.amazon.com/batch/latest/userguide/specifying-sensitive-data.html) in the Batch User Guide. |

### NodeOverrides

- Kind: structure
- An object that represents any node overrides to a job definition that's used in a [SubmitJob](https://docs.aws.amazon.com/batch/latest/APIReference/API_SubmitJob.html) API operation.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources. Don't provide it for these jobs. Rather, use `containerOverrides` instead.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `numNodes` | integer | no |  | The number of nodes to use with a multi-node parallel job. This value overrides the number of nodes that are specified in the job definition. To use this override, you must meet the following conditions:<br>- There must be at least one node range in your job definition that has an open upper boundary, such as `:` or `n:`.<br>- The lower boundary of the node range that's specified in the job definition must be fewer than the number of nodes specified in the override.<br>- The main node index that's specified in the job definition must be fewer than the number of nodes specified in the override. |
| `nodePropertyOverrides` | list<[NodePropertyOverride](shapes-2.md#nodepropertyoverride)> | no |  | The node property overrides for the job. |

### NodeProperties

- Kind: structure
- An object that represents the node properties of a multi-node parallel job.<br>Note:<br>Node properties can't be specified for Amazon EKS based job definitions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `numNodes` | integer | yes |  | The number of nodes that are associated with a multi-node parallel job. |
| `mainNode` | integer | yes |  | Specifies the node index for the main node of a multi-node parallel job. This node index value must be fewer than the number of nodes. |
| `nodeRangeProperties` | list<[NodeRangeProperty](shapes-2.md#noderangeproperty)> | yes |  | A list of node ranges and their properties that are associated with a multi-node parallel job. |

### NodePropertyOverride

- Kind: structure
- The object that represents any node overrides to a job definition that's used in a [SubmitJob](https://docs.aws.amazon.com/batch/latest/APIReference/API_SubmitJob.html) API operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetNodes` | string | yes |  | The range of nodes, using node index values, that's used to override. A range of `0:3` indicates nodes with index values of `0` through `3`. If the starting range value is omitted (`:n`), then `0` is used to start the range. If the ending range value is omitted (`n:`), then the highest possible node index is used to end the range. |
| `containerOverrides` | [ContainerOverrides](shapes-1.md#containeroverrides) | no |  | The overrides that are sent to a node range. |
| `ecsPropertiesOverride` | [EcsPropertiesOverride](shapes-2.md#ecspropertiesoverride) | no |  | An object that contains the properties that you want to replace for the existing Amazon ECS resources of a job. |
| `instanceTypes` | list<string> | no |  | An object that contains the instance types that you want to replace for the existing resources of a job. |
| `eksPropertiesOverride` | [EksPropertiesOverride](shapes-1.md#ekspropertiesoverride) | no |  | An object that contains the properties that you want to replace for the existing Amazon EKS resources of a job. |
| `consumableResourcePropertiesOverride` | [ConsumableResourceProperties](shapes-1.md#consumableresourceproperties) | no |  | An object that contains overrides for the consumable resources of a job. |

### NodeRangeProperty

- Kind: structure
- This is an object that represents the properties of the node range for a multi-node parallel job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetNodes` | string | yes |  | The range of nodes, using node index values. A range of `0:3` indicates nodes with index values of `0` through `3`. If the starting range value is omitted (`:n`), then `0` is used to start the range. If the ending range value is omitted (`n:`), then the highest possible node index is used to end the range. Your accumulative node ranges must account for all nodes (`0:n`). You can nest node ranges (for example, `0:10` and `4:5`). In this case, the `4:5` range properties override the `0:10` properties. |
| `container` | [ContainerProperties](shapes-2.md#containerproperties) | no |  | The container details for the node range. |
| `instanceTypes` | list<string> | no |  | The instance types of the underlying host infrastructure of a multi-node parallel job.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources.<br>In addition, this list object is currently limited to one element. |
| `ecsProperties` | [EcsProperties](shapes-2.md#ecsproperties) | no |  | This is an object that represents the properties of the node range for a multi-node parallel job. |
| `eksProperties` | [EksProperties](shapes-1.md#eksproperties) | no |  | This is an object that represents the properties of the node range for a multi-node parallel job. |
| `consumableResourceProperties` | [ConsumableResourceProperties](shapes-1.md#consumableresourceproperties) | no |  | Contains a list of consumable resources required by a job. |

### RuntimePlatform

- Kind: structure
- An object that represents the compute environment architecture for Batch jobs on Fargate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `operatingSystemFamily` | string | no |  | The operating system for the compute environment. Valid values are: `LINUX` (default), `WINDOWS_SERVER_2019_CORE`, `WINDOWS_SERVER_2019_FULL`, `WINDOWS_SERVER_2022_CORE`, and `WINDOWS_SERVER_2022_FULL`.<br>Note:<br>The following parameters can’t be set for Windows containers: `linuxParameters`, `privileged`, `user`, `ulimits`, `readonlyRootFilesystem`, and `efsVolumeConfiguration`.<br>Note:<br>The Batch Scheduler checks the compute environments that are attached to the job queue before registering a task definition with Fargate. In this scenario, the job queue is where the job is submitted. If the job requires a Windows container and the first compute environment is `LINUX`, the compute environment is skipped and the next compute environment is checked until a Windows-based compute environment is found.<br>Note:<br>Fargate Spot is not supported on Windows-based containers on Fargate. A job queue will be blocked if a Windows job is submitted to a job queue with only Fargate Spot compute environments. However, you can attach both `FARGATE` and `FARGATE_SPOT` compute environments to the same job queue. |
| `cpuArchitecture` | string | no |  | The vCPU architecture. The default value is `X86_64`. Valid values are `X86_64` and `ARM64`.<br>Note:<br>This parameter must be set to `X86_64` for Windows containers.<br>Note:<br>Fargate Spot is not supported on Windows-based containers on Fargate. A job queue will be blocked if a Windows job is submitted to a job queue with only Fargate Spot compute environments. However, you can attach both `FARGATE` and `FARGATE_SPOT` compute environments to the same job queue. |

### S3FilesVolumeConfiguration

- Kind: structure
- This is used when you're using an S3Files file system for job storage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fileSystemArn` | string | yes |  | The Amazon Resource Name (ARN) of the S3Files file system to use. |
| `rootDirectory` | string | no |  | The directory within the S3Files file system to mount as the root directory. |
| `transitEncryptionPort` | integer | no |  | The port to use when sending encrypted data between the Amazon ECS host and the S3Files file system server. |
| `accessPointArn` | string | no |  | The Amazon Resource Name (ARN) of the S3Files access point to use. |

### SchedulingPolicyDetail

- Kind: structure
- An object that represents a scheduling policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the fair-share scheduling policy. |
| `arn` | string | yes |  | The Amazon Resource Name (ARN) of the scheduling policy. An example is `arn:aws:batch:us-east-1:123456789012:scheduling-policy/HighPriority`. |
| `quotaSharePolicy` | [QuotaSharePolicy](shapes-1.md#quotasharepolicy) | no |  | The quota share scheduling policy details. |
| `fairsharePolicy` | [FairsharePolicy](shapes-2.md#fairsharepolicy) | no |  | The fair-share scheduling policy details. |
| `tags` | map<string, string> | no | length 1..50 | The tags that you apply to the fair-share scheduling policy to categorize and organize your resources. Each tag consists of a key and an optional value. For more information, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in Amazon Web Services General Reference. |

### SchedulingPolicyListingDetail

- Kind: structure
- An object that contains the details of a scheduling policy that's returned in a `ListSchedulingPolicy` action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes |  | Amazon Resource Name (ARN) of the scheduling policy. |

### Secret

- Kind: structure
- An object that represents the secret to expose to your container. Secrets can be exposed to a container in the following ways:<br>- To inject sensitive data into your containers as environment variables, use the `secrets` container definition parameter.<br>- To reference sensitive information in the log configuration of a container, use the `secretOptions` container definition parameter.<br>For more information, see [Specifying sensitive data](https://docs.aws.amazon.com/batch/latest/userguide/specifying-sensitive-data.html) in the Batch User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the secret. |
| `valueFrom` | string | yes |  | The secret to expose to the container. The supported values are either the full Amazon Resource Name (ARN) of the Secrets Manager secret or the full ARN of the parameter in the Amazon Web Services Systems Manager Parameter Store.<br>Note:<br>If the Amazon Web Services Systems Manager Parameter Store parameter exists in the same Region as the job you're launching, then you can use either the full Amazon Resource Name (ARN) or name of the parameter. If the parameter exists in a different Region, then the full ARN must be specified. |

### ServerException

- Kind: structure (error, server, HTTP 500)
- These errors are usually caused by a server issue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ServiceEnvironmentDetail

- Kind: structure
- Detailed information about a service environment, including its configuration, state, and capacity limits.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceEnvironmentName` | string | yes |  | The name of the service environment. |
| `serviceEnvironmentArn` | string | yes |  | The Amazon Resource Name (ARN) of the service environment. |
| `serviceEnvironmentType` | [ServiceEnvironmentType](shapes-2.md#serviceenvironmenttype) | yes |  | The type of service environment. For SageMaker Training jobs, this value is `SAGEMAKER_TRAINING`. |
| `state` | [ServiceEnvironmentState](shapes-2.md#serviceenvironmentstate) | no |  | The state of the service environment. Valid values are `ENABLED` and `DISABLED`. |
| `status` | [ServiceEnvironmentStatus](shapes-2.md#serviceenvironmentstatus) | no |  | The current status of the service environment. |
| `capacityLimits` | list<[CapacityLimit](shapes-1.md#capacitylimit)> | yes |  | The capacity limits for the service environment. This defines the maximum resources that can be used by service jobs in this environment. |
| `tags` | map<string, string> | no | length 1..50 | The tags associated with the service environment. Each tag consists of a key and an optional value. For more information, see [Tagging your Batch resources](https://docs.aws.amazon.com/batch/latest/userguide/using-tags.html). |

### ServiceEnvironmentOrder

- Kind: structure
- Specifies the order of a service environment for a job queue. This determines the priority order when multiple service environments are associated with the same job queue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `order` | integer | yes |  | The order of the service environment. Job queues with a higher priority are evaluated first when associated with the same service environment. |
| `serviceEnvironment` | string | yes |  | The name or ARN of the service environment. |

### ServiceEnvironmentState

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### ServiceEnvironmentStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `DELETED` |  |
| `VALID` |  |
| `INVALID` |  |

### ServiceEnvironmentType

- Kind: enum

| Value | Description |
|---|---|
| `SAGEMAKER_TRAINING` |  |

### ServiceJobAttemptDetail

- Kind: structure
- Detailed information about an attempt to run a service job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceResourceId` | [ServiceResourceId](shapes-2.md#serviceresourceid) | no |  | The service resource identifier associated with the service job attempt. |
| `startedAt` | long | no |  | The Unix timestamp (in milliseconds) for when the service job attempt was started. |
| `stoppedAt` | long | no |  | The Unix timestamp (in milliseconds) for when the service job attempt stopped running. |
| `statusReason` | string | no |  | A string that provides additional details for the current status of the service job attempt. |

### ServiceJobCapacityUsageDetail

- Kind: structure
- The capacity usage for a service job, including the unit of measure and quantity of resources being consumed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capacityUnit` | string | no |  | The unit of measure for the service job capacity usage. For service jobs, this is the instance type. |
| `quantity` | double | no |  | The quantity of capacity being used by the service job, measured in the units specified by `capacityUnit`. |

### ServiceJobCapacityUsageSummary

- Kind: structure
- The capacity usage for a service job, including the unit of measure and quantity of resources being used.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `capacityUnit` | string | no |  | The unit of measure for the service job capacity usage. For service jobs, this is the instance type. |
| `quantity` | double | no |  | The quantity of capacity being used by the service job, measured in the units specified by `capacityUnit`. |

### ServiceJobEvaluateOnExit

- Kind: structure
- Specifies conditions for when to exit or retry a service job based on the exit status or status reason.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `action` | [ServiceJobRetryAction](shapes-2.md#servicejobretryaction) | no |  | The action to take if the service job exits with the specified condition. Valid values are `RETRY` and `EXIT`. |
| `onStatusReason` | string | no |  | Contains a glob pattern to match against the StatusReason returned for a job. The pattern can contain up to 512 characters and can contain all printable characters. It can optionally end with an asterisk (\*) so that only the start of the string needs to be an exact match. |

### ServiceJobPreemptedAttempt

- Kind: structure
- Detailed information about a preempted attempt of a service job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceResourceId` | [ServiceResourceId](shapes-2.md#serviceresourceid) | no |  | The service resource identifier associated with the service job attempt. |
| `startedAt` | long | no |  | The Unix timestamp (in milliseconds) for when the service job attempt was started. |
| `stoppedAt` | long | no |  | The Unix timestamp (in milliseconds) for when the service job attempt stopped running. |
| `statusReason` | string | no |  | A string that provides additional details for the current status of the service job attempt. |

### ServiceJobPreemptionConfiguration

- Kind: structure
- Specifies the service job behavior when preempted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `preemptionRetriesBeforeTermination` | integer | no |  | The number of times a service job can be retried after it is preempted. A job will be terminated when preemption retries have been exhausted. If this field is unset, preempted jobs will be requeued an unlimited number of times. |

### ServiceJobPreemptionSummary

- Kind: structure
- Summarizes the preemptions of the service job. This field appears on a service job when it has been preempted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `preemptedAttemptCount` | integer | no |  | The total number of times the service job has been preempted. |
| `recentPreemptedAttempts` | list<[ServiceJobPreemptedAttempt](shapes-2.md#servicejobpreemptedattempt)> | no |  | A list of the most recent preemption attempts for the service job. |

### ServiceJobRetryAction

- Kind: enum

| Value | Description |
|---|---|
| `RETRY` |  |
| `EXIT` |  |

### ServiceJobRetryStrategy

- Kind: structure
- The retry strategy for service jobs. This defines how many times to retry a failed service job and under what conditions. For more information, see [Service job retry strategies](https://docs.aws.amazon.com/batch/latest/userguide/service-job-retries.html) in the Batch User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attempts` | integer | yes |  | The number of times to move a service job to `RUNNABLE` status. You can specify between 1 and 10 attempts. |
| `evaluateOnExit` | list<[ServiceJobEvaluateOnExit](shapes-2.md#servicejobevaluateonexit)> | no |  | Array of `ServiceJobEvaluateOnExit` objects that specify conditions under which the service job should be retried or failed. |

### ServiceJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUBMITTED` |  |
| `PENDING` |  |
| `RUNNABLE` |  |
| `SCHEDULED` |  |
| `STARTING` |  |
| `RUNNING` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |

### ServiceJobSummary

- Kind: structure
- Summary information about a service job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `latestAttempt` | [LatestServiceJobAttempt](shapes-2.md#latestservicejobattempt) | no |  | Information about the latest attempt for the service job. |
| `capacityUsage` | list<[ServiceJobCapacityUsageSummary](shapes-2.md#servicejobcapacityusagesummary)> | no |  | The capacity usage information for this service job, including the unit of measure and quantity of resources being used. |
| `createdAt` | long | no |  | The Unix timestamp (in milliseconds) for when the service job was created. |
| `jobArn` | string | no |  | The Amazon Resource Name (ARN) of the service job. |
| `jobId` | string | yes |  | The job ID for the service job. |
| `jobName` | string | yes |  | The name of the service job. |
| `scheduledAt` | long | no |  | The Unix timestamp (in milliseconds) for when the service job was scheduled for execution. |
| `serviceJobType` | [ServiceJobType](shapes-2.md#servicejobtype) | yes |  | The type of service job. For SageMaker Training jobs, this value is `SAGEMAKER_TRAINING`. |
| `shareIdentifier` | string | no |  | The share identifier for the job. |
| `quotaShareName` | string | no |  | The quota share for the service job. |
| `status` | [ServiceJobStatus](shapes-2.md#servicejobstatus) | no |  | The current status of the service job. |
| `statusReason` | string | no |  | A short string to provide more details on the current status of the service job. |
| `startedAt` | long | no |  | The Unix timestamp (in milliseconds) for when the service job was started. |
| `stoppedAt` | long | no |  | The Unix timestamp (in milliseconds) for when the service job stopped running. |
| `isTerminated` | boolean | no |  | Indicates whether a termination request has been accepted for the service job. This field is only present when the value is `true`. |

### ServiceJobTimeout

- Kind: structure
- The timeout configuration for service jobs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attemptDurationSeconds` | integer | no |  | The maximum duration in seconds that a service job attempt can run. After this time is reached, Batch terminates the service job attempt. |

### ServiceJobType

- Kind: enum

| Value | Description |
|---|---|
| `SAGEMAKER_TRAINING` |  |

### ServiceResourceId

- Kind: structure
- The Batch unique identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [ServiceResourceIdName](shapes-2.md#serviceresourceidname) | yes |  | The name of the resource identifier. |
| `value` | string | yes |  | The value of the resource identifier. |

### ServiceResourceIdName

- Kind: enum

| Value | Description |
|---|---|
| `TrainingJobArn` |  |

### ShareAttributes

- Kind: structure
- Specifies the weights for the share identifiers for the fair-share policy. Share identifiers that aren't included have a default weight of `1.0`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `shareIdentifier` | string | yes |  | A share identifier or share identifier prefix. If the string ends with an asterisk (\*), this entry specifies the weight factor to use for share identifiers that start with that prefix. The list of share identifiers in a fair-share policy can't overlap. For example, you can't have one that specifies a `shareIdentifier` of `UserA*` and another that specifies a `shareIdentifier` of `UserA1`.<br>There can be no more than 500 share identifiers active in a job queue.<br>The string is limited to 255 alphanumeric characters, and can be followed by an asterisk (\*). |
| `weightFactor` | float | no |  | The weight factor for the share identifier. The default value is 1.0. A lower value has a higher priority for compute resources. For example, jobs that use a share identifier with a weight factor of 0.125 (1/8) get 8 times the compute resources of jobs that use a share identifier with a weight factor of 1.<br>The smallest supported value is 0.0001, and the largest supported value is 999.9999. |

### TaskContainerDependency

- Kind: structure
- A list of containers that this task depends on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containerName` | string | no |  | A unique identifier for the container. |
| `condition` | string | no |  | The dependency condition of the container. The following are the available conditions and their behavior:<br>- `START` - This condition emulates the behavior of links and volumes today. It validates that a dependent container is started before permitting other containers to start.<br>- `COMPLETE` - This condition validates that a dependent container runs to completion (exits) before permitting other containers to start. This can be useful for nonessential containers that run a script and then exit. This condition can't be set on an essential container.<br>- `SUCCESS` - This condition is the same as `COMPLETE`, but it also requires that the container exits with a zero status. This condition can't be set on an essential container. |

### TaskContainerDetails

- Kind: structure
- The details for the container in this task attempt.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `command` | list<string> | no |  | The command that's passed to the container. This parameter maps to `Cmd` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `COMMAND` parameter to [docker run](https://docs.docker.com/engine/reference/run/). For more information, see [https://docs.docker.com/engine/reference/builder/#cmd](https://docs.docker.com/engine/reference/builder/#cmd). |
| `dependsOn` | list<[TaskContainerDependency](shapes-2.md#taskcontainerdependency)> | no |  | A list of containers that this container depends on. |
| `environment` | list<[KeyValuePair](shapes-1.md#keyvaluepair)> | no |  | The environment variables to pass to a container. This parameter maps to `Env` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `--env` option to [docker run](https://docs.docker.com/engine/reference/run/).<br>Important:<br>We don't recommend using plaintext environment variables for sensitive information, such as credential data. |
| `essential` | boolean | no |  | If the essential parameter of a container is marked as `true`, and that container fails or stops for any reason, all other containers that are part of the task are stopped. If the `essential` parameter of a container is marked as false, its failure doesn't affect the rest of the containers in a task. If this parameter is omitted, a container is assumed to be essential.<br>All jobs must have at least one essential container. If you have an application that's composed of multiple containers, group containers that are used for a common purpose into components, and separate the different components into multiple task definitions. For more information, see [Application Architecture](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/application_architecture.html) in the Amazon Elastic Container Service Developer Guide. |
| `firelensConfiguration` | [FirelensConfiguration](shapes-1.md#firelensconfiguration) | no |  | The FireLens configuration for the container. This is used to specify and configure a log router for container logs. For more information, see [Custom log](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/using_firelens.html) routing in the Amazon Elastic Container Service Developer Guide. |
| `image` | string | no |  | The image used to start a container. This string is passed directly to the Docker daemon. By default, images in the Docker Hub registry are available. Other repositories are specified with either `repository-url/image:tag` or `repository-url/image@digest`. Up to 255 letters (uppercase and lowercase), numbers, hyphens, underscores, colons, periods, forward slashes, and number signs are allowed. This parameter maps to `Image` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `IMAGE` parameter of the [docker run](https://docs.docker.com/engine/reference/run/#security-configuration). |
| `linuxParameters` | [LinuxParameters](shapes-2.md#linuxparameters) | no |  | Linux-specific modifications that are applied to the container, such as Linux kernel capabilities. For more information, see [KernelCapabilities](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_KernelCapabilities.html).<br>Note:<br>This parameter is not supported for Windows containers. |
| `logConfiguration` | [LogConfiguration](shapes-2.md#logconfiguration) | no |  | The log configuration specification for the container.<br>This parameter maps to `LogConfig` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `--log-driver` option to [docker run](https://docs.docker.com/engine/reference/run/#security-configuration).<br>By default, containers use the same logging driver that the Docker daemon uses. However the container can use a different logging driver than the Docker daemon by specifying a log driver with this parameter in the container definition. To use a different logging driver for a container, the log system must be configured properly on the container instance (or on a different log server for remote logging options). For more information about the options for different supported log drivers, see [Configure logging drivers](https://docs.docker.com/engine/admin/logging/overview/) in the Docker documentation.<br>Note:<br>Amazon ECS currently supports a subset of the logging drivers available to the Docker daemon (shown in the `LogConfiguration` data type). Additional log drivers may be available in future releases of the Amazon ECS container agent.<br>This parameter requires version 1.18 of the Docker Remote API or greater on your container instance. To check the Docker Remote API version on your container instance, log in to your container instance and run the following command: sudo docker version `--format '{{.Server.APIVersion}}'`<br>Note:<br>The Amazon ECS container agent running on a container instance must register the logging drivers available on that instance with the `ECS_AVAILABLE_LOGGING_DRIVERS` environment variable before containers placed on that instance can use these log configuration options. For more information, see [Amazon ECS container agent configuration](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-agent-config.html) in the Amazon Elastic Container Service Developer Guide. |
| `mountPoints` | list<[MountPoint](shapes-1.md#mountpoint)> | no |  | The mount points for data volumes in your container.<br>This parameter maps to `Volumes` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the --volume option to [docker run](https://docs.docker.com/engine/reference/run/#security-configuration).<br>Windows containers can mount whole directories on the same drive as `$env:ProgramData`. Windows containers can't mount directories on a different drive, and mount point can't be across drives. |
| `name` | string | no |  | The name of a container. |
| `privileged` | boolean | no |  | When this parameter is `true`, the container is given elevated privileges on the host container instance (similar to the `root` user). This parameter maps to `Privileged` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `--privileged` option to [docker run](https://docs.docker.com/engine/reference/run/#security-configuration).<br>Note:<br>This parameter is not supported for Windows containers or tasks run on Fargate. |
| `readonlyRootFilesystem` | boolean | no |  | When this parameter is true, the container is given read-only access to its root file system. This parameter maps to `ReadonlyRootfs` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `--read-only` option to [docker run](https://docs.docker.com/engine/reference/run/#security-configuration).<br>Note:<br>This parameter is not supported for Windows containers. |
| `repositoryCredentials` | [RepositoryCredentials](shapes-1.md#repositorycredentials) | no |  | The private repository authentication credentials to use. |
| `resourceRequirements` | list<[ResourceRequirement](shapes-1.md#resourcerequirement)> | no |  | The type and amount of a resource to assign to a container. The only supported resource is a GPU. |
| `secrets` | list<[Secret](shapes-2.md#secret)> | no |  | The secrets to pass to the container. For more information, see [Specifying Sensitive Data](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/specifying-sensitive-data.html) in the Amazon Elastic Container Service Developer Guide. |
| `ulimits` | list<[Ulimit](shapes-2.md#ulimit)> | no |  | A list of `ulimits` to set in the container. If a `ulimit` value is specified in a task definition, it overrides the default values set by Docker. This parameter maps to `Ulimits` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `--ulimit` option to [docker run](https://docs.docker.com/engine/reference/run/#security-configuration).<br>Amazon ECS tasks hosted on Fargate use the default resource limit values set by the operating system with the exception of the nofile resource limit parameter which Fargate overrides. The `nofile` resource limit sets a restriction on the number of open files that a container can use. The default `nofile` soft limit is `1024` and the default hard limit is `65535`.<br>This parameter requires version 1.18 of the Docker Remote API or greater on your container instance. To check the Docker Remote API version on your container instance, log in to your container instance and run the following command: sudo docker version `--format '{{.Server.APIVersion}}'`<br>Note:<br>This parameter is not supported for Windows containers. |
| `user` | string | no |  | The user to use inside the container. This parameter maps to User in the Create a container section of the Docker Remote API and the --user option to docker run.<br>Note:<br>When running tasks using the `host` network mode, don't run containers using the `root user (UID 0)`. We recommend using a non-root user for better security.<br>You can specify the `user` using the following formats. If specifying a UID or GID, you must specify it as a positive integer.<br>- `user`<br>- `user:group`<br>- `uid`<br>- `uid:gid`<br>- `user:gi`<br>- `uid:group`<br>- Note:<br>This parameter is not supported for Windows containers. |
| `startTimeout` | integer | no |  | Time duration (in seconds) to wait before giving up on resolving dependencies for a container. The minimum value is 2 seconds and the maximum value for Fargate is 120 seconds. |
| `stopTimeout` | integer | no |  | Time duration (in seconds) to wait before the container is forcefully killed if it doesn't exit normally on its own. The minimum value is 2 seconds and the maximum value for Fargate is 120 seconds. If the parameter is not specified, the default value of 30 seconds is used. For tasks that use the EC2 launch type, if the `stopTimeout` parameter isn't specified, the value set for the Amazon ECS container agent configuration variable `ECS_CONTAINER_STOP_TIMEOUT` is used. If neither the `stopTimeout` parameter nor the `ECS_CONTAINER_STOP_TIMEOUT` agent configuration variable are set, then the default value of 30 seconds is used. |
| `exitCode` | integer | no |  | The exit code returned upon completion. |
| `reason` | string | no |  | A short (255 max characters) human-readable string to provide additional details for a running or stopped container. |
| `logStreamName` | string | no |  | The name of the CloudWatch Logs log stream that's associated with the container. The log group for Batch jobs is /aws/batch/job. Each container attempt receives a log stream name when they reach the `RUNNING` status. |
| `networkInterfaces` | list<[NetworkInterface](shapes-1.md#networkinterface)> | no |  | The network interfaces that are associated with the job. |

### TaskContainerOverrides

- Kind: structure
- The overrides that should be sent to a container.<br>For information about using Batch overrides when you connect event sources to targets, see [BatchContainerOverrides](https://docs.aws.amazon.com/eventbridge/latest/pipes-reference/API_BatchContainerOverrides.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `command` | list<string> | no |  | The command to send to the container that overrides the default command from the Docker image or the job definition.<br>Note:<br>This parameter can't contain an empty string. |
| `environment` | list<[KeyValuePair](shapes-1.md#keyvaluepair)> | no |  | The environment variables to send to the container. You can add new environment variables, which are added to the container at launch, or you can override the existing environment variables from the Docker image or the job definition.<br>Note:<br>Environment variables cannot start with `AWS_BATCH`. This naming convention is reserved for variables that Batch sets. |
| `name` | string | no |  | A pointer to the container that you want to override. The container's name provides a unique identifier for the container being used. |
| `resourceRequirements` | list<[ResourceRequirement](shapes-1.md#resourcerequirement)> | no |  | The type and amount of resources to assign to a container. This overrides the settings in the job definition. The supported resources include `GPU`, `MEMORY`, and `VCPU`. |

### TaskContainerProperties

- Kind: structure
- Container properties are used for Amazon ECS-based job definitions. These properties to describe the container that's launched as part of a job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `command` | list<string> | no |  | The command that's passed to the container. This parameter maps to `Cmd` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `COMMAND` parameter to [docker run](https://docs.docker.com/engine/reference/run/). For more information, see [Dockerfile reference: CMD](https://docs.docker.com/engine/reference/builder/#cmd). |
| `dependsOn` | list<[TaskContainerDependency](shapes-2.md#taskcontainerdependency)> | no |  | A list of containers that this container depends on. |
| `environment` | list<[KeyValuePair](shapes-1.md#keyvaluepair)> | no |  | The environment variables to pass to a container. This parameter maps to Env in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `--env` parameter to [docker run](https://docs.docker.com/engine/reference/run/).<br>Important:<br>We don't recommend using plaintext environment variables for sensitive information, such as credential data.<br>Note:<br>Environment variables cannot start with `AWS_BATCH`. This naming convention is reserved for variables that Batch sets. |
| `essential` | boolean | no |  | If the essential parameter of a container is marked as `true`, and that container fails or stops for any reason, all other containers that are part of the task are stopped. If the `essential` parameter of a container is marked as false, its failure doesn't affect the rest of the containers in a task. If this parameter is omitted, a container is assumed to be essential.<br>All jobs must have at least one essential container. If you have an application that's composed of multiple containers, group containers that are used for a common purpose into components, and separate the different components into multiple task definitions. For more information, see [Application Architecture](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/application_architecture.html) in the Amazon Elastic Container Service Developer Guide. |
| `firelensConfiguration` | [FirelensConfiguration](shapes-1.md#firelensconfiguration) | no |  | The FireLens configuration for the container. This is used to specify and configure a log router for container logs. For more information, see [Custom log](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/using_firelens.html) routing in the Amazon Elastic Container Service Developer Guide. |
| `image` | string | yes |  | The image used to start a container. This string is passed directly to the Docker daemon. By default, images in the Docker Hub registry are available. Other repositories are specified with either `repository-url/image:tag` or `repository-url/image@digest`. Up to 255 letters (uppercase and lowercase), numbers, hyphens, underscores, colons, periods, forward slashes, and number signs are allowed. This parameter maps to `Image` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `IMAGE` parameter of the [docker run](https://docs.docker.com/engine/reference/run/#security-configuration). |
| `linuxParameters` | [LinuxParameters](shapes-2.md#linuxparameters) | no |  | Linux-specific modifications that are applied to the container, such as Linux kernel capabilities. For more information, see [KernelCapabilities](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_KernelCapabilities.html). |
| `logConfiguration` | [LogConfiguration](shapes-2.md#logconfiguration) | no |  | The log configuration specification for the container.<br>This parameter maps to `LogConfig` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `--log-driver` option to [docker run](https://docs.docker.com/engine/reference/run/#security-configuration).<br>By default, containers use the same logging driver that the Docker daemon uses. However the container can use a different logging driver than the Docker daemon by specifying a log driver with this parameter in the container definition. To use a different logging driver for a container, the log system must be configured properly on the container instance (or on a different log server for remote logging options). For more information about the options for different supported log drivers, see [Configure logging drivers](https://docs.docker.com/engine/admin/logging/overview/) in the Docker documentation.<br>Note:<br>Amazon ECS currently supports a subset of the logging drivers available to the Docker daemon (shown in the `LogConfiguration` data type). Additional log drivers may be available in future releases of the Amazon ECS container agent.<br>This parameter requires version 1.18 of the Docker Remote API or greater on your container instance. To check the Docker Remote API version on your container instance, log in to your container instance and run the following command: sudo docker version `--format '{{.Server.APIVersion}}'`<br>Note:<br>The Amazon ECS container agent running on a container instance must register the logging drivers available on that instance with the `ECS_AVAILABLE_LOGGING_DRIVERS` environment variable before containers placed on that instance can use these log configuration options. For more information, see [Amazon ECS container agent configuration](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-agent-config.html) in the Amazon Elastic Container Service Developer Guide. |
| `mountPoints` | list<[MountPoint](shapes-1.md#mountpoint)> | no |  | The mount points for data volumes in your container.<br>This parameter maps to `Volumes` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the --volume option to [docker run](https://docs.docker.com/engine/reference/run/#security-configuration).<br>Windows containers can mount whole directories on the same drive as `$env:ProgramData`. Windows containers can't mount directories on a different drive, and mount point can't be across drives. |
| `name` | string | no |  | The name of a container. The name can be used as a unique identifier to target your `dependsOn` and `Overrides` objects. |
| `privileged` | boolean | no |  | When this parameter is `true`, the container is given elevated privileges on the host container instance (similar to the `root` user). This parameter maps to `Privileged` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `--privileged` option to [docker run](https://docs.docker.com/engine/reference/run/#security-configuration).<br>Note:<br>This parameter is not supported for Windows containers or tasks run on Fargate. |
| `readonlyRootFilesystem` | boolean | no |  | When this parameter is true, the container is given read-only access to its root file system. This parameter maps to `ReadonlyRootfs` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `--read-only` option to [docker run](https://docs.docker.com/engine/reference/run/#security-configuration).<br>Note:<br>This parameter is not supported for Windows containers. |
| `repositoryCredentials` | [RepositoryCredentials](shapes-1.md#repositorycredentials) | no |  | The private repository authentication credentials to use. |
| `resourceRequirements` | list<[ResourceRequirement](shapes-1.md#resourcerequirement)> | no |  | The type and amount of a resource to assign to a container. The supported resources include `GPU`, `MEMORY`, and `VCPU`. |
| `secrets` | list<[Secret](shapes-2.md#secret)> | no |  | The secrets to pass to the container. For more information, see [Specifying Sensitive Data](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/specifying-sensitive-data.html) in the Amazon Elastic Container Service Developer Guide. |
| `ulimits` | list<[Ulimit](shapes-2.md#ulimit)> | no |  | A list of `ulimits` to set in the container. If a `ulimit` value is specified in a task definition, it overrides the default values set by Docker. This parameter maps to `Ulimits` in the [Create a container](https://docs.docker.com/engine/api/latest/#tag/Container/operation/ContainerCreate) section of the [Docker Remote API](https://docs.docker.com/engine/api/latest/) and the `--ulimit` option to [docker run](https://docs.docker.com/engine/reference/run/#security-configuration).<br>Amazon ECS tasks hosted on Fargate use the default resource limit values set by the operating system with the exception of the nofile resource limit parameter which Fargate overrides. The `nofile` resource limit sets a restriction on the number of open files that a container can use. The default `nofile` soft limit is `1024` and the default hard limit is `65535`.<br>This parameter requires version 1.18 of the Docker Remote API or greater on your container instance. To check the Docker Remote API version on your container instance, log in to your container instance and run the following command: sudo docker version `--format '{{.Server.APIVersion}}'`<br>Note:<br>This parameter is not supported for Windows containers. |
| `user` | string | no |  | The user to use inside the container. This parameter maps to User in the Create a container section of the Docker Remote API and the --user option to docker run.<br>Note:<br>When running tasks using the `host` network mode, don't run containers using the `root user (UID 0)`. We recommend using a non-root user for better security.<br>You can specify the `user` using the following formats. If specifying a UID or GID, you must specify it as a positive integer.<br>- `user`<br>- `user:group`<br>- `uid`<br>- `uid:gid`<br>- `user:gi`<br>- `uid:group`<br>Note:<br>This parameter is not supported for Windows containers. |
| `startTimeout` | integer | no |  | Time duration (in seconds) to wait before giving up on resolving dependencies for a container. The minimum value is 2 seconds and the maximum value for Fargate is 120 seconds. |
| `stopTimeout` | integer | no |  | Time duration (in seconds) to wait before the container is forcefully killed if it doesn't exit normally on its own. The minimum value is 2 seconds and the maximum value for Fargate is 120 seconds. If the parameter is not specified, the default value of 30 seconds is used. For tasks that use the EC2 launch type, if the `stopTimeout` parameter isn't specified, the value set for the Amazon ECS container agent configuration variable `ECS_CONTAINER_STOP_TIMEOUT` is used. If neither the `stopTimeout` parameter nor the `ECS_CONTAINER_STOP_TIMEOUT` agent configuration variable are set, then the default value of 30 seconds is used. |

### TaskPropertiesOverride

- Kind: structure
- An object that contains overrides for the task definition of a job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containers` | list<[TaskContainerOverrides](shapes-2.md#taskcontaineroverrides)> | no |  | The overrides for the container definition of a job. |

### TerminateJobsErrorDetail

- Kind: structure
- An object that contains the details of a job that couldn't be terminated by a `TerminateJobs` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `job` | string | yes |  | The Batch job ID of the job that couldn't be terminated. |
| `code` | string | yes |  | An error code that identifies the reason the job couldn't be terminated. Valid values are:<br>- `ValidationException` – A job identifier in the request is malformed or isn't valid.<br>- `ClientException` – The request failed because of a client error.<br>- `ThrottlingException` – The request was throttled. Retry the request.<br>- `ServerException` – An internal error occurred. Retry the request.<br>- `AccessDenied` – The caller isn't authorized to perform the action on the specified job. |
| `message` | string | yes |  | A message that describes the reason the job couldn't be terminated. |

### TerminateServiceJobsErrorDetail

- Kind: structure
- An object that contains the details of a service job that couldn't be terminated by a `TerminateServiceJobs` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `job` | string | yes |  | The service job ID of the service job that couldn't be terminated. |
| `code` | string | yes |  | An error code that identifies the reason the service job couldn't be terminated. Valid values are:<br>- `ValidationException` – A service job identifier in the request is malformed or isn't valid.<br>- `ClientException` – The request failed because of a client error.<br>- `ThrottlingException` – The request was throttled. Retry the request.<br>- `ServerException` – An internal error occurred. Retry the request.<br>- `AccessDenied` – The caller isn't authorized to perform the action on the specified service job. |
| `message` | string | yes |  | A message that describes the reason the service job couldn't be terminated. |

### Tmpfs

- Kind: structure
- The container path, mount options, and size of the `tmpfs` mount.<br>Note:<br>This object isn't applicable to jobs that are running on Fargate resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containerPath` | string | yes |  | The absolute file path in the container where the `tmpfs` volume is mounted. |
| `size` | integer | yes |  | The size (in MiB) of the `tmpfs` volume. |
| `mountOptions` | list<string> | no |  | The list of `tmpfs` volume mount options.<br>Valid values: "`defaults`" \| "`ro`" \| "`rw`" \| "`suid`" \| "`nosuid`" \| "`dev`" \| "`nodev`" \| "`exec`" \| "`noexec`" \| "`sync`" \| "`async`" \| "`dirsync`" \| "`remount`" \| "`mand`" \| "`nomand`" \| "`atime`" \| "`noatime`" \| "`diratime`" \| "`nodiratime`" \| "`bind`" \| "`rbind" \| "unbindable" \| "runbindable" \| "private" \| "rprivate" \| "shared" \| "rshared" \| "slave" \| "rslave" \| "relatime`" \| "`norelatime`" \| "`strictatime`" \| "`nostrictatime`" \| "`mode`" \| "`uid`" \| "`gid`" \| "`nr_inodes`" \| "`nr_blocks`" \| "`mpol`" |

### Ulimit

- Kind: structure
- The `ulimit` settings to pass to the container. For more information, see [Ulimit](https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_Ulimit.html).<br>Note:<br>This object isn't applicable to jobs that are running on Fargate resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `hardLimit` | integer | yes |  | The hard limit for the `ulimit` type. |
| `name` | string | yes |  | The `type` of the `ulimit`. Valid values are: `core` \| `cpu` \| `data` \| `fsize` \| `locks` \| `memlock` \| `msgqueue` \| `nice` \| `nofile` \| `nproc` \| `rss` \| `rtprio` \| `rttime` \| `sigpending` \| `stack`. |
| `softLimit` | integer | yes |  | The soft limit for the `ulimit` type. |

### UpdateManagedInstancesProviderConfiguration

- Kind: structure
- The configuration for updating an Amazon ECS Managed Instances capacity provider. Used in `UpdateComputeEnvironment` requests. The `capacityOptionType` and `fipsEnabled` fields cannot be changed on update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `propagateTags` | string | no |  | Specifies whether tags on the capacity provider are propagated to the Amazon EC2 instances it launches. Valid values:<br>- `CAPACITY_PROVIDER` — Propagates tags to instances.<br>- `NONE` — Does not propagate tags to instances. |
| `infrastructureRoleArn` | string | no |  | The updated Amazon Resource Name (ARN) of the IAM role that Amazon ECS assumes to manage Amazon EC2 instances on your behalf. |
| `instanceLaunchTemplate` | [InstanceLaunchTemplateUpdate](shapes-1.md#instancelaunchtemplateupdate) | no |  | The updated instance launch configuration for the Amazon ECS Managed Instances capacity provider. |
| `infrastructureOptimization` | [InfrastructureOptimization](shapes-1.md#infrastructureoptimization) | no |  | The updated infrastructure optimization configuration. |

### UpdatePolicy

- Kind: structure
- Specifies the infrastructure update policy for the Amazon EC2 compute environment. For more information about infrastructure updates, see [Updating compute environments](https://docs.aws.amazon.com/batch/latest/userguide/updating-compute-environments.html) in the Batch User Guide.<br>Important:<br>The `updatePolicy` property applies only to Amazon EC2 managed compute environments. Batch doesn't support `updatePolicy` for Fargate compute environments. If you specify it for a Fargate compute environment, Batch ignores it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `terminateJobsOnUpdate` | boolean | no |  | Specifies whether jobs are automatically terminated when the compute environment infrastructure is updated. The default value is `false`. |
| `jobExecutionTimeoutMinutes` | long | no | range 1..7200 | Specifies the job timeout (in minutes) when the compute environment infrastructure is updated. The default value is 30. The maximum value is 7200.<br>Note:<br>Increasing `jobExecutionTimeoutMinutes` during infrastructure updates delays the replacement of instances with new instances that include updates such as security patches, but provides more time for jobs to execute. Consider the security implications of this tradeoff when setting timeout values. |

### UserdataType

- Kind: enum

| Value | Description |
|---|---|
| `EKS_BOOTSTRAP_SH` |  |
| `EKS_NODEADM` |  |

### Volume

- Kind: structure
- A data volume that's used in a job's container properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `host` | [Host](shapes-1.md#host) | no |  | The contents of the `host` parameter determine whether your data volume persists on the host container instance and where it's stored. If the host parameter is empty, then the Docker daemon assigns a host path for your data volume. However, the data isn't guaranteed to persist after the containers that are associated with it stop running.<br>Note:<br>This parameter isn't applicable to jobs that are running on Fargate resources and shouldn't be provided. |
| `name` | string | no |  | The name of the volume. It can be up to 255 characters long. It can contain uppercase and lowercase letters, numbers, hyphens (-), and underscores (\_). This name is referenced in the `sourceVolume` parameter of container definition `mountPoints`. |
| `efsVolumeConfiguration` | [EFSVolumeConfiguration](shapes-1.md#efsvolumeconfiguration) | no |  | This parameter is specified when you're using an Amazon Elastic File System file system for job storage. Jobs that are running on Fargate resources must specify a `platformVersion` of at least `1.4.0`. |
| `s3filesVolumeConfiguration` | [S3FilesVolumeConfiguration](shapes-2.md#s3filesvolumeconfiguration) | no |  | This parameter is specified when you're using an S3Files file system for job storage. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/batch/service/2016-08-10/batch-2016-08-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `ComputeResource`: `imageId` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This field is deprecated, use ec2Configuration[].imageIdOverride instead.").
- Deprecated: members of the data type `ContainerProperties`: `vcpus` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This field is deprecated, use resourceRequirements instead."); `memory` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This field is deprecated, use resourceRequirements instead.").

## Related

- [README](README.md)
