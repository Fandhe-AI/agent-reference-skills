---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-graphqlapi-datasource.html
---

# DataSource

## Signature / Usage

Configure a data source that your GraphQL API resolver can connect to. You can use AWS Serverless Application Model (AWS SAM) templates to configure connections to the following data sources:
- Amazon DynamoDB
- AWS Lambda

To learn more about data sources, see [Attaching a data source](https://docs.aws.amazon.com/appsync/latest/devguide/attaching-a-data-source.html) in the *AWS AppSync Developer Guide*.

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 2 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
DynamoDb: DynamoDb
Lambda: Lambda
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `DynamoDb` | [DynamoDb](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-graphqlapi-datasource-dynamodb.html) | No | — | Configure a DynamoDB table as a data source for your GraphQL API resolver.<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn’t have an CloudFormation equivalent. |
| `Lambda` | [Lambda](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-graphqlapi-datasource-lambda.html) | No | — | Configure a Lambda Event Function as a data source for your GraphQL API resolver.<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn’t have an CloudFormation equivalent. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-graphqlapi-datasource.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-graphqlapi-datasource.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Adapted from the official docs: the source Markdown twin wraps 2 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.

## Related

- [resources-graphqlapi](./README.md)
- [AWS::Serverless::GraphQLApi](./sam-resource-graphqlapi.md)
- [DynamoDb](./sam-property-graphqlapi-datasource-dynamodb.md)
- [Lambda](./sam-property-graphqlapi-datasource-lambda.md)
