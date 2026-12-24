---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-runtimeconfig.html
---

# RuntimeConfig

## Signature / Usage

`RuntimeConfig` is a property of `AWS::Serverless::Function` that configures an AWS Lambda (Lambda) Event Function to use a customer-managed runtime. You specify the runtime and the runtime alias that the function uses. The runtime publisher controls which runtime version the alias points to.

AWS SAM supports functions that use an existing customer-managed runtime. It doesn't provide a resource type for creating or publishing runtimes. To create a runtime, see [Creating a runtime](https://docs.aws.amazon.com/lambda/latest/dg/cmr-create.html) in the *AWS Lambda Developer Guide*.

To use `RuntimeConfig`, set the function's [Runtime](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-function.html#sam-function-runtime) property to `custom`. To learn more about customer-managed runtimes, see [Customer-managed runtimes](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-customer-managed.html) and [Using a customer-managed runtime](https://docs.aws.amazon.com/lambda/latest/dg/cmr-using.html) in the *AWS Lambda Developer Guide*.

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 2 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
RuntimeAlias: String
RuntimeArn: String
```

### Examples

#### RuntimeConfig

The following example configures a function to use the `prod` alias of a customer-managed runtime. The function must also set `Runtime` to `custom`.

##### YAML

Adapted (not in the official docs): the source Markdown twin wraps 2 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
RuntimeConfig:
  RuntimeArn: arn:aws:lambda:us-east-1:111122223333:runtime/companyphp8
  RuntimeAlias: prod
```

## Options / Props

`RuntimeConfig` has the following properties. You must specify both.

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `RuntimeAlias` | String | Yes | — | The name of the runtime alias that the function uses, such as `prod`. The alias points to a runtime version. By default, when the runtime publisher points the alias to a new runtime version, the function uses the new version at its next cold start. To control when your function picks up runtime updates, use [RuntimeManagementConfig](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-function.html#sam-function-runtimemanagementconfig).<br>*CloudFormation compatibility*: This property is passed directly to the [RuntimeAlias](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-lambda-function-runtimeconfig.html#cfn-lambda-function-runtimeconfig-runtimealias) property of the `AWS::Lambda::Function` `RuntimeConfig` data type. |
| `RuntimeArn` | String | Yes | — | The Amazon Resource Name (ARN) of the customer-managed runtime, such as `arn:aws:lambda:us-east-1:111122223333:runtime/companyphp8`. Specify the ARN of the runtime, not the ARN of a runtime alias. The runtime must be in the same AWS Region as the function.<br>To create a function that uses the runtime, or to change its `RuntimeConfig`, you need the `lambda:AssociateRuntimeAlias` permission on the runtime alias. To use a runtime that another AWS account owns, the runtime's resource-based policy must also allow your account to use it. For more information, see [Before you begin](https://docs.aws.amazon.com/lambda/latest/dg/cmr-using.html#cmr-using-before) in the *AWS Lambda Developer Guide*.<br>*CloudFormation compatibility*: This property is passed directly to the [RuntimeArn](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-lambda-function-runtimeconfig.html#cfn-lambda-function-runtimeconfig-runtimearn) property of the `AWS::Lambda::Function` `RuntimeConfig` data type. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-runtimeconfig.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-runtimeconfig.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Links that the Markdown twin adds inside code blocks were removed to match the rendered page.
- Adapted from the official docs: the source Markdown twin wraps 4 placeholder values in the code on this page in double curly braces (for example `{{String}}`); only the braces were removed, leaving the values unchanged.

## Related

- [resources-function](./README.md)
- [AWS::Serverless::Function](./sam-resource-function.md)
