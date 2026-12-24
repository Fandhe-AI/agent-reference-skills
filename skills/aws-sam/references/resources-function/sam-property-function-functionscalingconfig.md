---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-functionscalingconfig.html
---

# FunctionScalingConfig

## Signature / Usage

Configures the scaling behavior for Lambda Event Function versions, controlling the number of execution environments (sandboxes) that can be created. This configuration applies to both $LATEST.PUBLISHED and numeric function versions.

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 2 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
MinExecutionEnvironments: Integer
MaxExecutionEnvironments: Integer
```

### Examples

#### Function scaling configuration

The following example shows a function scaling configuration with minimum and maximum execution environments.

```yaml
FunctionScalingConfig:
  MinExecutionEnvironments: 5
  MaxExecutionEnvironments: 100
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `MinExecutionEnvironments` | Integer | No | `3` | The minimum number of execution environments to maintain for the function version.<br>*Minimum*: `0`<br>*CloudFormation compatibility*: This property is passed directly to the [`MinExecutionEnvironments`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-function.html#cfn-lambda-function-functionscalingconfig-minexecutionenvironments) property of an `AWS::Lambda::Function` resource. |
| `MaxExecutionEnvironments` | Integer | No | `3` | The maximum number of execution environments that can be created for the function version.<br>*Minimum*: `0`<br>*CloudFormation compatibility*: This property is passed directly to the [`MaxExecutionEnvironments`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-function.html#cfn-lambda-function-functionscalingconfig-maxexecutionenvironments) property of an `AWS::Lambda::Function` resource. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-functionscalingconfig.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-functionscalingconfig.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Links that the Markdown twin adds inside code blocks were removed to match the rendered page.
- Adapted from the official docs: the source Markdown twin wraps 2 placeholder values in the code on this page in double curly braces (for example `{{Integer}}`); only the braces were removed, leaving the values unchanged.

## Related

- [resources-function](./README.md)
