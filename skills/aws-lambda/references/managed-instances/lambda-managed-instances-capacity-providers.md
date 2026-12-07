---
source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-capacity-providers.html
---

# Capacity providers

## Signature / Usage

A capacity provider is the foundation for running Lambda Managed Instances. It acts as the security boundary for your Lambda Event Functions and defines the compute resources that Lambda provisions and manages on your behalf.

When you create a capacity provider, you specify:
- **VPC configuration** - The subnets and security groups where instances run
- **Permissions** - IAM roles for Lambda to manage EC2 resources
- **Instance requirements** (optional) - Architecture and [instance type](https://aws.amazon.com/lambda/pricing/#:~:text=EPU%20pricing%20applies.-,Management%20Fees,-Pricing%20Example%3A%20High) preferences
- **Scaling configuration** (optional) - How Lambda scales your instances

### Understanding capacity providers as security boundary

Capacity providers serve as the security boundary for Lambda functions within your VPC, replacing Firecracker-based isolation. Functions execute in containers within instances, but containers do not provide strong security isolation between functions, unlike Firecracker MicroVMs.

**Key security concepts:**
- **Capacity Provider:** The security boundary that defines trust levels for Lambda functions
- **Container Isolation:** Containers are NOT a security provider - do not rely on them for security between untrusted workloads
- **Trust Separation:** Separate workloads that are not mutually trusted by using different capacity providers

### Creating a capacity provider

You can create a capacity provider using the AWS CLI, AWS Management Console, or AWS SDKs.

**Using AWS CLI:**

```bash
aws lambda create-capacity-provider \
  --capacity-provider-name my-capacity-provider \
  --vpc-config SubnetIds=subnet-12345,subnet-67890,subnet-11111,SecurityGroupIds=sg-12345 \
  --permissions-config CapacityProviderOperatorRoleArn=arn:aws:iam::123456789012:role/MyOperatorRole \
  --instance-requirements Architectures=x86_64 \
  --capacity-provider-scaling-config ScalingMode=Auto
```

#### Required parameters

**CapacityProviderName**
- A unique name for your capacity provider
- Must be unique within your AWS account

**VpcConfig**
- **SubnetIds** (required): At least one subnet, maximum of 16. Use subnets across multiple Availability Zones for resiliency
- **SecurityGroupIds** (required): Security groups for your instances. Defaults to the VPC default security group if not specified

**PermissionsConfig**
- **CapacityProviderOperatorRoleArn** (required): IAM role that allows Lambda to manage EC2 resources in your capacity provider

#### Optional parameters

**InstanceRequirements**

Specify the architecture and [instance types](https://aws.amazon.com/lambda/pricing/#:~:text=EPU%20pricing%20applies.-,Management%20Fees,-Pricing%20Example%3A%20High) for your capacity provider:
- **Architectures**: Choose `x86_64` or `arm64`. Default is `x86_64`
- **AllowedInstanceTypes**: Specify allowed instance types or entire instance families. You can use a wildcard (`*`) to match instance sizes within a specific instance type family. The wildcard applies only to the size portion (after the dot). For example:
  - `m5.8xlarge` — Matches the exact instance type
  - `c6i.*` — Matches all sizes in the `C6i` family (`c6i.xlarge`, `c6i.2xlarge`, `c6i.4xlarge`, and so on)

  Wildcards on instance families or generations are not supported. For example, `c5*.*`, `r*`, and `*3*` are not valid patterns for Lambda Managed Instances.
- **ExcludedInstanceTypes**: Specify instance types to exclude, using the same format as AllowedInstanceTypes. You can specify only one of AllowedInstanceTypes or ExcludedInstanceTypes.

By default, Lambda chooses optimal instance types for your workload. We recommend letting Lambda Managed Instances choose instance types for you, as restricting the number of possible instance types might result in lower availability.

**CapacityProviderScalingConfig**

Configure how Lambda scales your instances:
- **ScalingMode**: Set to `Auto` for automatic scaling or `Manual` for manual control. Default is `Auto`
- **MaxVCpuCount**: Maximum number of vCPUs for the capacity provider. Default is 400.
- **ScalingPolicies**: Define target tracking scaling policies for CPU and GPU utilization

**KmsKeyArn**

Specify a AWS KMS key for EBS encryption. Defaults to AWS managed key if not specified.

**Tags**

Add tags to organize and manage your capacity providers.

**PropagateTags**

Configure tag propagation to automatically apply tags to managed resources (Amazon EC2 instances, Amazon EBS volumes, and ENIs) launched by the capacity provider. Use tag propagation to enforce cost allocation, SCPs, and compliance requirements. For more information, see [Tag propagation](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-tag-propagation.html).

### Managing capacity providers

#### Updating a capacity provider

You can update certain properties of a capacity provider using the `UpdateCapacityProvider` API.

```bash
aws lambda update-capacity-provider \
  --capacity-provider-name my-capacity-provider \
  --capacity-provider-scaling-config ScalingMode=Auto
```

#### Deleting a capacity provider

You can delete a capacity provider when it's no longer needed using the `DeleteCapacityProvider` API.

```bash
aws lambda delete-capacity-provider \
  --capacity-provider-name my-capacity-provider
```

> [!NOTE]
> You cannot delete a capacity provider that has function versions attached to it.

#### Viewing capacity provider details

Retrieve information about a capacity provider using the `GetCapacityProvider` API.

```bash
aws lambda get-capacity-provider \
  --capacity-provider-name my-capacity-provider
```

### Capacity provider states

A capacity provider can be in one of the following states:
- **Pending**: The capacity provider is being created
- **Active**: The capacity provider is ready to use
- **Failed**: The capacity provider creation failed
- **Deleting**: The capacity provider is being deleted

### Quotas
- **Maximum capacity providers per account**: 1,000
- **Maximum function versions per capacity provider**: 100 (cannot be increased)

### Best practices

1. **Separate by trust level**: Create different capacity providers for workloads with different security requirements

1. **Use descriptive names**: Name capacity providers to clearly indicate their intended use and trust level (for example, `production-trusted`, `dev-sandbox`).

1. **Use multiple Availability Zones**: Specify subnets across multiple AZs for high availability

1. **Let Lambda choose instance types**: Unless you have specific hardware requirements, allow Lambda to select optimal instance types for availability

1. **Monitor usage**: Use AWS CloudTrail to monitor capacity provider assignments and access patterns

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-capacity-providers.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-capacity-providers.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Corrected from the official docs: the source says "Define target tracking scaling policies for CPU and memory utilization"; the Lambda API model (https://github.com/aws/api-models-aws, commit 5f67801665323ce243c208079783ed895324e99a; checked 2026-12-07) defines `TargetTrackingScalingPolicy.PredefinedMetricType` as the enum `CapacityProviderPredefinedMetricType` with only `LambdaCapacityProviderAverageCPUUtilization` and `LambdaCapacityProviderAverageGPUUtilization`, so it is shown as CPU and GPU utilization.
- Corrected from the official docs: the source says "**SecurityGroupIds** (optional)"; the Lambda API model (https://github.com/aws/api-models-aws, commit 5f67801665323ce243c208079783ed895324e99a, shape `CapacityProviderVpcConfig`; checked 2026-12-07) marks `SecurityGroupIds` as required (list length 0..5), so it is shown as required.
- Source inconsistency: the source continues "Defaults to the VPC default security group if not specified"; the API model requires the field, so this page keeps that sentence verbatim but does not confirm the default.
- Cleanup: the `delete-capacity-provider` command deletes a capacity provider; the source states that a capacity provider with function versions attached cannot be deleted.

## Related

- [README](./README.md)
- [Lambda Managed Instances](./lambda-managed-instances.md)
- [Getting started with Lambda Managed Instances](./lambda-managed-instances-getting-started.md)
- [Tag propagation](./lambda-managed-instances-tag-propagation.md)
