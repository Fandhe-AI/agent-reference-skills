---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-graphqlapi-apikeys.html
---

# ApiKeys

## Signature / Usage

Create a unique key that can be used to perform GraphQL operations requiring an API key.

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 4 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
LogicalId:
  ApiKeyId: String
  Description: String
  ExpiresOn: Double
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `ApiKeyId` | String | Yes | — | The unique name of your API key. Specify to override the `LogicalId` value.<br>*CloudFormation compatibility*: This property is passed directly to the [`ApiKeyId`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-appsync-apikey.html#cfn-appsync-apikey-apikeyid) property of an `AWS::AppSync::ApiKey` resource. |
| `Description` | String | No | — | Description of your API key.<br>*CloudFormation compatibility*: This property is passed directly to the [`Description`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-appsync-apikey.html#cfn-appsync-apikey-description) property of an `AWS::AppSync::ApiKey` resource. |
| `ExpiresOn` | Double | No | — | The time after which the API key expires. The date is represented as seconds since the epoch, rounded down to the nearest hour.<br>*CloudFormation compatibility*: This property is passed directly to the [`Expires`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-appsync-apikey.html#cfn-appsync-apikey-expires) property of an `AWS::AppSync::ApiKey` resource. |
| `LogicalId` | String | Yes | — | The unique name of your API key.<br>*CloudFormation compatibility*: This property is passed directly to the [`ApiKeyId`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-appsync-apikey.html#cfn-appsync-apikey-apikeyid) property of an `AWS::AppSync::ApiKey` resource. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-graphqlapi-apikeys.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-graphqlapi-apikeys.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Adapted from the official docs: the source Markdown twin wraps 4 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.
- `ApiKeyId` is listed as required here, but the examples on https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-graphqlapi.html specify only `Description` for an API key, and https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-appsync-apikey.html (retrieved 2026-12-24) lists `ApiKeyId` only as a return value.

## Related

- [resources-graphqlapi](./README.md)
- [AWS::Serverless::GraphQLApi](./sam-resource-graphqlapi.md)
- [Auth](./sam-property-graphqlapi-auth.md)
