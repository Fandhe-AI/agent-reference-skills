---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-acceleratorconfig.html
---

# AcceleratorConfig

## Signature / Usage

`AcceleratorConfig` is a property of `AWS::Serverless::Function` that configures accelerator resources, such as GPUs, for an AWS Lambda (Lambda) function that runs on Lambda Managed Instances. You specify the amount of accelerator memory that Lambda allocates to each execution environment of the function.

To use `AcceleratorConfig`, the function must also specify [CapacityProviderConfig](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-function.html#sam-function-capacityproviderconfig). Lambda supports accelerator configuration only for functions that use the `Image` package type and the `x86_64` architecture.

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

```yaml
AcceleratorMemorySize: {{Integer}}
```

### Examples

#### GPU function on a capacity provider

The following example defines a container image function that requests 24 GiB of accelerator memory and runs on a capacity provider.

##### YAML

```yaml
Resources:
  MyGpuFunction:
    Type: AWS::Serverless::Function
    Properties:
      PackageType: Image
      ImageUri: {{111122223333.dkr.ecr.us-east-1.amazonaws.com/my-gpu-image:latest}}
      Architectures:
        - x86_64
      MemorySize: 2048
      CapacityProviderConfig:
        Arn: !GetAtt {{MyCapacityProvider}}.Arn
      AcceleratorConfig:
        AcceleratorMemorySize: 24
```

## Options / Props

`AcceleratorConfig` has the following property.

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `AcceleratorMemorySize` | Integer | Yes | — | The amount of accelerator memory, in GiB, that Lambda allocates to each execution environment.<br>*Valid values*: `3`, `6`, `12`, `16`, `24`, or `48`<br>*CloudFormation compatibility*: This property is passed directly to the [AcceleratorMemorySize](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-lambda-function-acceleratorconfig.html#cfn-lambda-function-acceleratorconfig-acceleratormemorysize) property of the `AWS::Lambda::Function` `AcceleratorConfig` data type. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-acceleratorconfig.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-acceleratorconfig.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Links that the Markdown twin adds inside code blocks were removed to match the rendered page.

## Related

- [resources-function](./README.md)
- [CapacityProviderConfig](./sam-property-function-capacityproviderconfig.md)
