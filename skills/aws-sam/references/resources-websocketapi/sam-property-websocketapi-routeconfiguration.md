---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-websocketapi-routeconfiguration.html
---

# RouteConfiguration

## Signature / Usage

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 8 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
ApiKeyRequired: Boolean
FunctionArn: String
IntegrationTimeout: Integer
ModelSelectionExpression: String
OperationName: String
RequestModels: Json
RequestParameters: Json
RouteResponseSelectionExpression: String
```

### Examples

#### Simple Route

The following example configures a simple route.

```yaml
Routes:
  $connect:
    FunctionArn: !GetAtt ConnectFunction.Arn
  sendMessage:
    FunctionArn: !GetAtt SendMessageFunction.Arn
    OperationName: SendMessage
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `ApiKeyRequired` | Boolean | No | — | Specifies whether an API key is required for this route.<br>*CloudFormation compatibility*: This property is passed directly to the [`ApiKeyRequired`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apigatewayv2-route.html#cfn-apigatewayv2-route-apikeyrequired) property of an `AWS::ApiGatewayV2::Route` resource. |
| `FunctionArn` | String | Yes | — | The ARN of the Lambda Event Function that handles this route. AWS SAM creates an integration and the necessary permissions for API Gateway to invoke the function.<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent. |
| `IntegrationTimeout` | Integer | No | — | The timeout for the integration, in milliseconds. The maximum value is 29,000 milliseconds (29 seconds).<br>*CloudFormation compatibility*: This property is passed directly to the [`TimeoutInMillis`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apigatewayv2-integration.html#cfn-apigatewayv2-integration-timeoutinmillis) property of an `AWS::ApiGatewayV2::Integration` resource. |
| `ModelSelectionExpression` | String | No | — | The model selection expression for the route.<br>*CloudFormation compatibility*: This property is passed directly to the [`ModelSelectionExpression`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apigatewayv2-route.html#cfn-apigatewayv2-route-modelselectionexpression) property of an `AWS::ApiGatewayV2::Route` resource. |
| `OperationName` | String | No | — | The operation name for the route.<br>*CloudFormation compatibility*: This property is passed directly to the [`OperationName`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apigatewayv2-route.html#cfn-apigatewayv2-route-operationname) property of an `AWS::ApiGatewayV2::Route` resource. |
| `RequestModels` | Json | No | — | The request models for the route.<br>*CloudFormation compatibility*: This property is passed directly to the [`RequestModels`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apigatewayv2-route.html#cfn-apigatewayv2-route-requestmodels) property of an `AWS::ApiGatewayV2::Route` resource. |
| `RequestParameters` | Json | No | — | The request parameters for the route.<br>*CloudFormation compatibility*: This property is passed directly to the [`RequestParameters`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apigatewayv2-route.html#cfn-apigatewayv2-route-requestparameters) property of an `AWS::ApiGatewayV2::Route` resource. |
| `RouteResponseSelectionExpression` | String | No | — | The route response selection expression for the route.<br>*CloudFormation compatibility*: This property is passed directly to the [`RouteResponseSelectionExpression`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apigatewayv2-route.html#cfn-apigatewayv2-route-routeresponseselectionexpression) property of an `AWS::ApiGatewayV2::Route` resource. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-websocketapi-routeconfiguration.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-websocketapi-routeconfiguration.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Links that the Markdown twin adds inside code blocks were removed to match the rendered page.
- Adapted from the official docs: the source Markdown twin wraps 8 placeholder values in the code on this page in double curly braces (for example `{{Boolean}}`); only the braces were removed, leaving the values unchanged.

## Related

- [resources-websocketapi](./README.md)
