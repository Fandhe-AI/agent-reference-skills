---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-graphqlapi-datasource-lambda.html
---

# Lambda

## Signature / Usage

Configure an AWS Lambda Event Function as a data source for your GraphQL API resolver.

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 5 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
LogicalId:
  Description: String
  FunctionArn: String
  Name: String
  ServiceRoleArn: String
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `Description` | String | No | — | The description of your data source.<br>*CloudFormation compatibility*: This property is passed directly to the [`Description`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-appsync-datasource.html#cfn-appsync-datasource-description) property of an `AWS::AppSync::DataSource` resource. |
| `FunctionArn` | String | No | — | The ARN for the Lambda function.<br>*CloudFormation compatibility*: This property is passed directly to the [`LambdaFunctionArn`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-appsync-datasource-lambdaconfig.html#cfn-appsync-datasource-lambdaconfig-lambdafunctionarn) property of an `AWS::AppSync::DataSource LambdaConfig` object. |
| `LogicalId` | String | Yes | — | The unique name of your data source.<br>*CloudFormation compatibility*: This property is passed directly to the [`Name`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-appsync-datasource.html#cfn-appsync-datasource-name) property of an `AWS::AppSync::DataSource` resource. |
| `Name` | String | No | — | The name of your data source. Specify this property to override the `LogicalId` value.<br>*CloudFormation compatibility*: This property is passed directly to the [`Name`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-appsync-datasource.html#cfn-appsync-datasource-name) property of an `AWS::AppSync::DataSource` resource. |
| `ServiceRoleArn` | String | No. If not specified, AWS SAM will provision `Write` permissions using [AWS SAM connectors](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/managing-permissions-connectors.html). | — | The AWS Identity and Access Management (IAM) service role ARN for the data source. The system assumes this role when accessing the data source.<br>**Note**<br>To revoke access to your data source, remove the Lambda object from your AWS SAM template.<br>*CloudFormation compatibility*: This property is passed directly to the [`ServiceRoleArn`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-appsync-datasource.html#cfn-appsync-datasource-servicerolearn) property of an `AWS::AppSync::DataSource` resource. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-graphqlapi-datasource-lambda.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-graphqlapi-datasource-lambda.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Callout labels in "Properties" were restored from the rendered page (the Markdown twin dropped them).
- Adapted from the official docs: the source Markdown twin wraps 5 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.
- `FunctionArn` is listed as not required here, but `LambdaFunctionArn`, the CloudFormation property it is passed to, is "Required: Yes" in https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-appsync-datasource-lambdaconfig.html (retrieved 2026-12-24).

## Related

- [resources-graphqlapi](./README.md)
- [AWS::Serverless::GraphQLApi](./sam-resource-graphqlapi.md)
- [DataSource](./sam-property-graphqlapi-datasource.md)
- [Managing resource permissions with AWS SAM connectors](../develop/managing-permissions-connectors.md)
