---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-durableconfig.html
---

# DurableConfig

## Signature / Usage

Configures durable execution settings for AWS Lambda functions. Durable functions can run for up to one year and automatically checkpoint progress, enabling long-running workflows and fault-tolerant applications. For more information about durable functions, see [Lambda durable functions](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html) in the *AWS Lambda Developer Guide*.

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 2 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
  ExecutionTimeout: Integer
  RetentionPeriodInDays: Integer
```

### Examples

#### DurableConfig

Durable configuration example for a function with a 1-hour execution timeout and 7-day retention period.

##### YAML

```yaml
DurableConfig:
  ExecutionTimeout: 3600
  RetentionPeriodInDays: 7
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `ExecutionTimeout` | Integer | Yes | — | The amount of time (in seconds) that Lambda allows a durable function to run before stopping it. The maximum is one 366-day year or 31,622,400 seconds.<br>*Minimum*: 1<br>*Maximum*: 31622400<br>*CloudFormation compatibility*: This property is passed directly to the [`ExecutionTimeout`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-lambda-function-durableconfig.html#cfn-lambda-function-durableconfig-executiontimeout) property of the `AWS::Lambda::Function` `DurableConfig` data type. |
| `RetentionPeriodInDays` | Integer | No | 14 | The number of days after a durable execution is closed that Lambda retains its history, from one to 90 days. The default is 14 days.<br>*Minimum*: 1<br>*Maximum*: 90<br>*CloudFormation compatibility*: This property is passed directly to the [`RetentionPeriodInDays`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-lambda-function-durableconfig.html#cfn-lambda-function-durableconfig-retentionperiodindays) property of the `AWS::Lambda::Function` `DurableConfig` data type. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-durableconfig.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-durableconfig.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Links that the Markdown twin adds inside code blocks were removed to match the rendered page.
- Adapted from the official docs: the source Markdown twin wraps 2 placeholder values in the code on this page in double curly braces (for example `{{Integer}}`); only the braces were removed, leaving the values unchanged.

## Related

- [resources-function](./README.md)
