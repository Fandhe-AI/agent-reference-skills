---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-graphqlapi-datasource-dynamodb.html
---

# DynamoDb

## Signature / Usage

Configure an Amazon DynamoDB table as a data source for your GraphQL API resolver.

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 11 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
LogicalId:
  DeltaSync: DeltaSyncConfig
  Description: String
  Name: String
  Permissions: List
  Region: String
  ServiceRoleArn: String
  TableArn: String
  TableName: String
  UseCallerCredentials: Boolean
  Versioned: Boolean
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `DeltaSync` | [DeltaSyncConfig](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-appsync-datasource-deltasyncconfig.html) | No | — | Describes a Delta Sync configuration.<br>*CloudFormation compatibility*: This property is passed directly to the [`DeltaSyncConfig`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-appsync-datasource-dynamodbconfig.html#cfn-appsync-datasource-dynamodbconfig-deltasyncconfig) property of an `AWS::AppSync::DataSource DynamoDBConfig` object. |
| `Description` | String | No | — | The description of your data source.<br>*CloudFormation compatibility*: This property is passed directly to the [`Description`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-appsync-datasource.html#cfn-appsync-datasource-description) property of an `AWS::AppSync::DataSource` resource. |
| `LogicalId` | String | Yes | — | The unique name of your data source.<br>*CloudFormation compatibility*: This property is passed directly to the [`Name`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-appsync-datasource.html#cfn-appsync-datasource-name) property of an `AWS::AppSync::DataSource` resource. |
| `Name` | String | No | — | The name of your data source. Specify this property to override the `LogicalId` value.<br>*CloudFormation compatibility*: This property is passed directly to the [`Name`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-appsync-datasource.html#cfn-appsync-datasource-name) property of an `AWS::AppSync::DataSource` resource. |
| `Permissions` | List | No | — | Provision permissions to your data source using [AWS SAM connectors](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/managing-permissions-connectors.html). You can provide any of the following values in a list:<br>- `Read` – Allow your resolver to read your data source.<br>- `Write` – Allow your resolver to write to your data source.<br>AWS SAM uses an `AWS::Serverless::Connector` resource which is transformed at deployment to provision your permissions. To learn about generated resources, see [CloudFormation resources generated when you specify AWS::Serverless::Connector](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-connector.html).<br>**Note**<br>You can specify `Permissions` or `ServiceRoleArn`, but not both. If neither are specified, AWS SAM will generate default values of `Read` and `Write`. To revoke access to your data source, remove the DynamoDB object from your AWS SAM template.<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn’t have an CloudFormation equivalent. It is similar to the `Permissions` property of an `AWS::Serverless::Connector` resource. |
| `Region` | String | No | — | The AWS Region of your DynamoDB table. If you don’t specify it, AWS SAM uses [`AWS::Region`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/pseudo-parameter-reference.html#cfn-pseudo-param-region).<br>*CloudFormation compatibility*: This property is passed directly to the [`AwsRegion`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-appsync-datasource-dynamodbconfig.html#cfn-appsync-datasource-dynamodbconfig-awsregion) property of an `AWS::AppSync::DataSource DynamoDBConfig` object. |
| `ServiceRoleArn` | String | No. If not specified, AWS SAM applies the default value for `Permissions`. | — | The AWS Identity and Access Management (IAM) service role ARN for the data source. The system assumes this role when accessing the data source.<br>You can specify `Permissions` or `ServiceRoleArn`, but not both.<br>*CloudFormation compatibility*: This property is passed directly to the [`ServiceRoleArn`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-appsync-datasource.html#cfn-appsync-datasource-servicerolearn) property of an `AWS::AppSync::DataSource` resource. |
| `TableArn` | String | Conditional. If you don’t specify `ServiceRoleArn`, `TableArn` is required. | — | The ARN for the DynamoDB table.<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn’t have an CloudFormation equivalent. |
| `TableName` | String | Yes | — | The table name.<br>*CloudFormation compatibility*: This property is passed directly to the [`TableName`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-appsync-datasource-dynamodbconfig.html#cfn-appsync-datasource-dynamodbconfig-tablename) property of an `AWS::AppSync::DataSource DynamoDBConfig` object. |
| `UseCallerCredentials` | Boolean | No | — | Set to `true` to use IAM with this data source.<br>*CloudFormation compatibility*: This property is passed directly to the [`UseCallerCredentials`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-appsync-datasource-dynamodbconfig.html#cfn-appsync-datasource-dynamodbconfig-usecallercredentials) property of an `AWS::AppSync::DataSource DynamoDBConfig` object. |
| `Versioned` | Boolean | No | — | Set to `true` to use [Conflict Detection, Conflict Resolution, and Sync](https://docs.aws.amazon.com/appsync/latest/devguide/conflict-detection-and-sync.html) with this data source.<br>*CloudFormation compatibility*: This property is passed directly to the [`Versioned`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-appsync-datasource-dynamodbconfig.html#cfn-appsync-datasource-dynamodbconfig-versioned) property of an `AWS::AppSync::DataSource DynamoDBConfig` object. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-graphqlapi-datasource-dynamodb.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-graphqlapi-datasource-dynamodb.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Callout labels in "Properties" were restored from the rendered page (the Markdown twin dropped them).
- Links that the Markdown twin adds inside code blocks were removed to match the rendered page.
- Adapted from the official docs: the source Markdown twin wraps 11 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.

## Related

- [resources-graphqlapi](./README.md)
- [AWS::Serverless::GraphQLApi](./sam-resource-graphqlapi.md)
- [DataSource](./sam-property-graphqlapi-datasource.md)
- [Managing resource permissions with AWS SAM connectors](../develop/managing-permissions-connectors.md)
