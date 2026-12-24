---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-graphqlapi-auth-authprovider.html
---

# AuthProvider

## Signature / Usage

Optional authorization configuration for your additional GraphQL API authorization types.

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 4 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
LambdaAuthorizer: LambdaAuthorizerConfig
OpenIDConnect: OpenIDConnectConfig
Type: String
UserPool: UserPoolConfig
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `LambdaAuthorizer` | [LambdaAuthorizerConfig](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-appsync-graphqlapi.html#cfn-appsync-graphqlapi-lambdaauthorizerconfig) | No | — | Specify the optional authorization configuration for your AWS Lambda Event Function authorizer. You can configure this optional property when `Type` is specified as `AWS_LAMBDA`.<br>*CloudFormation compatibility*: This property is passed directly to the [`LambdaAuthorizerConfig`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-appsync-graphqlapi-lambdaauthorizerconfig.html) property of an `AWS::AppSync::GraphQLApi` [`AdditionalAuthenticationProvider`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-appsync-graphqlapi-additionalauthenticationprovider.html) object. |
| `OpenIDConnect` | [OpenIDConnectConfig](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-appsync-graphqlapi.html#cfn-appsync-graphqlapi-openidconnectconfig) | No | — | Specify the optional authorization configuration for your OpenID Connect compliant service. You can configure this optional property when `Type` is specified as `OPENID_CONNECT`.<br>*CloudFormation compatibility*: This property is passed directly to the [`OpenIDConnectConfig`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-appsync-graphqlapi-openidconnectconfig.html) property of an `AWS::AppSync::GraphQLApi` [`AdditionalAuthenticationProvider`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-appsync-graphqlapi-additionalauthenticationprovider.html) object. |
| `Type` | String | Yes | — | The default authorization type between applications and your AWS AppSync GraphQL API.<br>For a list and description of allowed values, see [Authorization and authentication](https://docs.aws.amazon.com/appsync/latest/devguide/security-authz.html) in the *AWS AppSync Developer Guide*.<br>When you specify a Lambda authorizer (`AWS_LAMBDA`), AWS SAM creates an AWS Identity and Access Management (IAM) policy to provision permissions between your GraphQL API and Lambda function.<br>*CloudFormation compatibility*: This property is passed directly to the [`AuthenticationType`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-appsync-graphqlapi-additionalauthenticationprovider.html#cfn-appsync-graphqlapi-additionalauthenticationprovider-authenticationtype) property of an `AWS::AppSync::GraphQLApi` [`AdditionalAuthenticationProvider`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-appsync-graphqlapi-additionalauthenticationprovider.html) object. |
| `UserPool` | [UserPoolConfig](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-appsync-graphqlapi.html#cfn-appsync-graphqlapi-userpoolconfig) | No | — | Specify the optional authorization configuration for using Amazon Cognito user pools. You can configure this optional property when `Type` is specified as `AMAZON_COGNITO_USER_POOLS`.<br>*CloudFormation compatibility*: This property is passed directly to the [`UserPoolConfig`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-appsync-graphqlapi-userpoolconfig.html) property of an `AWS::AppSync::GraphQLApi` [`AdditionalAuthenticationProvider`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-appsync-graphqlapi-additionalauthenticationprovider.html) object. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-graphqlapi-auth-authprovider.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-graphqlapi-auth-authprovider.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Links that the Markdown twin adds inside code blocks were removed to match the rendered page.
- Adapted from the official docs: the source Markdown twin wraps 4 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.

## Related

- [resources-graphqlapi](./README.md)
- [AWS::Serverless::GraphQLApi](./sam-resource-graphqlapi.md)
- [Auth](./sam-property-graphqlapi-auth.md)
