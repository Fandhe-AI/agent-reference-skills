---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-capacityproviderconfig.html
---

# CapacityProviderConfig

## Signature / Usage

Configures the capacity provider to which published versions of the function will be attached. This enables the function to run on customer-owned EC2 instances managed by Lambda.

> [!NOTE]
> This configuration determines the compute type of a function and needs to be specified during the first function deployment. It can't be added or removed after the function resource has been created.

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

```yaml
Arn: {{String}}
ExecutionEnvironmentMemoryGiBPerVCpu: {{Float}}
PerExecutionEnvironmentMaxConcurrency: {{Integer}}
```

### Examples

#### Capacity provider configuration

The following example shows a capacity provider configuration that references a capacity provider resource.

```yaml
CapacityProviderConfig:
  Arn: !GetAtt {{MyCapacityProvider}}.Arn
  ExecutionEnvironmentMemoryGiBPerVCpu: 4.0
  PerExecutionEnvironmentMaxConcurrency: 100
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `Arn` | String | Yes | — | The ARN of the capacity provider to use for this function.<br>*CloudFormation compatibility*: This property is unique to SAM. |
| `ExecutionEnvironmentMemoryGiBPerVCpu` | Float | No | — | The ratio of memory (in GiB) to vCPU for each execution environment.<br>**Note**<br>The memory ratio per CPU can't exceed function's total memory of 2048MB. The supported memory-to-CPU ratios are 2GB, 4GB, or 8GB per CPU.<br>*CloudFormation compatibility*: This property is passed directly to the [`ExecutionEnvironmentMemoryGiBPerVCpu`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-function.html#cfn-lambda-function-lambdamanagedinstancescapacityproviderconfig) property of an `AWS::Lambda::Function` resource. |
| `PerExecutionEnvironmentMaxConcurrency` | Integer | No | — | The maximum number of concurrent executions per execution environment (sandbox).<br>*CloudFormation compatibility*: This property is passed directly to the [`PerExecutionEnvironmentMaxConcurrency`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-function.html#cfn-lambda-function-lambdamanagedinstancescapacityproviderconfig) property of an `AWS::Lambda::Function` resource. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-capacityproviderconfig.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-capacityproviderconfig.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Callout labels in "Properties" were restored from the rendered page (the Markdown twin dropped them).
- Links that the Markdown twin adds inside code blocks were removed to match the rendered page.

## Related

- [resources-function](./README.md)
- [AcceleratorConfig](./sam-property-function-acceleratorconfig.md)
