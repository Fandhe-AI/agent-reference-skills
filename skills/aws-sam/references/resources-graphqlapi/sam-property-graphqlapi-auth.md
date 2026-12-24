---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-graphqlapi-auth.html
---

# Auth

## Signature / Usage

Configure authorization for your GraphQL API.

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 5 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
Additional:
- AuthProvider
LambdaAuthorizer: LambdaAuthorizerConfig
OpenIDConnect: OpenIDConnectConfig
Type: String
UserPool: UserPoolConfig
```

### Examples

#### Configure a default and additional authorization type

In this example, we start by configuring a Lambda authorizer as the default authorization type for our GraphQL API.

```yaml
AWSTemplateFormatVersion: '2010-09-09'
Transform: AWS::Serverless-2016-10-31
...
Resources:
  MyGraphQLAPI:
    Type: AWS::Serverless::GraphQLApi
    Properties:
      Auth:
        Type: AWS_LAMBDA
        LambdaAuthorizer:
          AuthorizerUri: !GetAtt Authorizer1.Arn
          AuthorizerResultTtlInSeconds: 10
          IdentityValidationExpression: hello
```

Next, we configure additional authorization types for our GraphQL API by adding the following to our AWS SAM template:

Adapted (not in the official docs): `Issuer: prod` is replaced with an HTTPS issuer URL.

```yaml
        Additional:
        - Type: AWS_IAM
        - Type: API_KEY
        - Type: OPENID_CONNECT
          OpenIDConnect:
            AuthTTL: 10
            ClientId: myId
            IatTTL: 10
            Issuer: https://auth.example.com
```

This results in the following AWS SAM template:

Adapted (not in the official docs): `Issuer: prod` is replaced with an HTTPS issuer URL.

```yaml
AWSTemplateFormatVersion: '2010-09-09'
Transform: AWS::Serverless-2016-10-31
...
Resources:
  MyGraphQLAPI:
    Type: AWS::Serverless::GraphQLApi
    Properties:
      Auth:
        Type: AWS_LAMBDA
        LambdaAuthorizer:
          AuthorizerUri: !GetAtt Authorizer1.Arn
          AuthorizerResultTtlInSeconds: 10
          IdentityValidationExpression: hello
        Additional:
        - Type: AWS_IAM
        - Type: API_KEY
        - Type: OPENID_CONNECT
          OpenIDConnect:
            AuthTTL: 10
            ClientId: myId
            IatTTL: 10
            Issuer: https://auth.example.com
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `Additional` | List of [AuthProvider](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-graphqlapi-auth-authprovider.html) | No | — | A list of additional authorization types for your GraphQL API.<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent. |
| `LambdaAuthorizer` | [LambdaAuthorizerConfig](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-appsync-graphqlapi.html#cfn-appsync-graphqlapi-lambdaauthorizerconfig) | No | — | Specify the optional authorization configuration for your Lambda Event Function authorizer. You can configure this optional property when `Type` is specified as `AWS_LAMBDA`.<br>*CloudFormation compatibility*: This property is passed directly to the [`LambdaAuthorizerConfig`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-appsync-graphqlapi-lambdaauthorizerconfig.html) property of an `AWS::AppSync::GraphQLApi` resource. |
| `OpenIDConnect` | [OpenIDConnectConfig](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-appsync-graphqlapi.html#cfn-appsync-graphqlapi-openidconnectconfig) | No | — | Specify the optional authorization configuration for your OpenID Connect compliant service. You can configure this optional property when `Type` is specified as `OPENID_CONNECT`.<br>*CloudFormation compatibility*: This property is passed directly to the [`OpenIDConnectConfig`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-appsync-graphqlapi-openidconnectconfig.html) property of an `AWS::AppSync::GraphQLApi` resource. |
| `Type` | String | Yes | — | The default authorization type between applications and your AWS AppSync GraphQL API.<br>For a list and description of allowed values, see [Authorization and authentication](https://docs.aws.amazon.com/appsync/latest/devguide/security-authz.html) in the *AWS AppSync Developer Guide*.<br>When you specify a Lambda authorizer (`AWS_LAMBDA`), AWS SAM creates an AWS Identity and Access Management (IAM) policy to provision permissions between your GraphQL API and Lambda function.<br>*CloudFormation compatibility*: This property is passed directly to the [`AuthenticationType`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-appsync-graphqlapi.html#cfn-appsync-graphqlapi-authenticationtype) property of an `AWS::AppSync::GraphQLApi` resource. |
| `UserPool` | [UserPoolConfig](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-appsync-graphqlapi.html#cfn-appsync-graphqlapi-userpoolconfig) | No | — | Specify the optional authorization configuration for using Amazon Cognito user pools. You can configure this optional property when `Type` is specified as `AMAZON_COGNITO_USER_POOLS`.<br>*CloudFormation compatibility*: This property is passed directly to the [`UserPoolConfig`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-appsync-graphqlapi-userpoolconfig.html) property of an `AWS::AppSync::GraphQLApi` resource. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-graphqlapi-auth.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-graphqlapi-auth.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Links that the Markdown twin adds inside code blocks were removed to match the rendered page.
- Adapted from the official docs: the source Markdown twin wraps 5 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.
- Adapted (not in the official docs): the source says "Issuer: prod"; https://docs.aws.amazon.com/appsync/latest/devguide/security-authz.html (retrieved 2026-12-24) states that the issuer URL "must be addressable over HTTPS" and gives `https://auth.example.com` as an example. Both examples were changed to that value.

## Related

- [resources-graphqlapi](./README.md)
- [AWS::Serverless::GraphQLApi](./sam-resource-graphqlapi.md)
- [AuthProvider](./sam-property-graphqlapi-auth-authprovider.md)
- [ApiKeys](./sam-property-graphqlapi-apikeys.md)
