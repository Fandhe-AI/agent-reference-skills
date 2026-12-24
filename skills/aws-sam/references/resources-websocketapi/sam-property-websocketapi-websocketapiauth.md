---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-websocketapi-websocketapiauth.html
---

# WebSocketApiAuth

## Signature / Usage

Configure authorization to control access to your Amazon API Gateway WebSocket API.

For more information about configuring access to WebSocket APIs, see [Controlling access to WebSocket APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-websocket-api-control-access.html) in the *API Gateway Developer Guide*.

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 5 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
AuthArn: String
AuthType: String
IdentitySource: List
InvokeRole: String
Name: String
```

### Examples

#### Lambda Authorizer

The following example configures a Lambda authorizer for a WebSocket API.

```yaml
Auth:
  AuthType: CUSTOM
  AuthArn: !GetAtt AuthorizerFunction.Arn
  IdentitySource:
    - route.request.header.Authorization
```

#### IAM Authorization

The following example configures IAM authorization for a WebSocket API.

```yaml
Auth:
  AuthType: AWS_IAM
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `AuthArn` | String | Conditional | — | The ARN of the Lambda Event Function to use for authorization. Required when `AuthType` is `CUSTOM`.<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent. |
| `AuthType` | String | Yes | — | The type of authorization. Valid values are `NONE`, `AWS_IAM`, or `CUSTOM`.<br>- `NONE` - No authorization<br>- `AWS_IAM` - IAM authorization<br>- `CUSTOM` - Lambda authorizer<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent. |
| `IdentitySource` | List | No | — | The identity source for which authorization is requested. For example, `route.request.header.Authorization`.<br>*CloudFormation compatibility*: This property is passed directly to the [`IdentitySource`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apigatewayv2-authorizer.html#cfn-apigatewayv2-authorizer-identitysource) property of an `AWS::ApiGatewayV2::Authorizer` resource. |
| `InvokeRole` | String | No | — | The ARN of the IAM role that API Gateway assumes when invoking the authorizer function. If not specified, AWS SAM automatically creates a resource-based permission that allows API Gateway to invoke the authorizer function.<br>*CloudFormation compatibility*: This property is passed directly to the [`AuthorizerCredentialsArn`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apigatewayv2-authorizer.html#cfn-apigatewayv2-authorizer-authorizercredentialsarn) property of an `AWS::ApiGatewayV2::Authorizer` resource. |
| `Name` | String | No | — | The name of the authorizer.<br>*CloudFormation compatibility*: This property is passed directly to the [`Name`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apigatewayv2-authorizer.html#cfn-apigatewayv2-authorizer-name) property of an `AWS::ApiGatewayV2::Authorizer` resource. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-websocketapi-websocketapiauth.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-websocketapi-websocketapiauth.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Links that the Markdown twin adds inside code blocks were removed to match the rendered page.
- Adapted from the official docs: the source Markdown twin wraps 5 placeholder values in the code on this page in double curly braces (for example `{{String}}`); only the braces were removed, leaving the values unchanged.

## Related

- [resources-websocketapi](./README.md)
