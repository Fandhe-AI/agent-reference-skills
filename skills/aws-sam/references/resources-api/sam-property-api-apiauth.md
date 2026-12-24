---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-api-apiauth.html
---

# ApiAuth

## Signature / Usage

Configure authorization to control access to your API Gateway API.

For more information and examples for configuring access using AWS SAM see [Control API access with your AWS SAM template](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-controlling-access-to-apis.html).

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 8 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
  AddApiKeyRequiredToCorsPreflight: Boolean
  AddDefaultAuthorizerToCorsPreflight: Boolean
  ApiKeyRequired: Boolean
  Authorizers: CognitoAuthorizer | LambdaTokenAuthorizer | LambdaRequestAuthorizer | AWS_IAM
  DefaultAuthorizer: String
  InvokeRole: String
  ResourcePolicy: ResourcePolicyStatement
  UsagePlan: ApiUsagePlan
```

> [!NOTE]
> The `Authorizers` property includes `AWS_IAM`, but there is no extra configuration needed for `AWS_IAM`. For an example, see [AWS IAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-api-apiauth.html#sam-property-api-apiauth--examples--aws_iam).

### Examples

#### CognitoAuth

Cognito Auth example

##### YAML

Adapted (not in the official docs): changed `IpRangeDenylist` to `IpRangeBlacklist`, the property name that ResourcePolicyStatement defines.

```yaml
Auth:
  Authorizers:
    MyCognitoAuth:
     UserPoolArn:
       Fn::GetAtt:
         - MyUserPool
         - Arn
     AuthType: "COGNITO_USER_POOLS"
  DefaultAuthorizer: MyCognitoAuth
  InvokeRole: CALLER_CREDENTIALS
  AddDefaultAuthorizerToCorsPreflight: false
  ApiKeyRequired: false
  ResourcePolicy:
    CustomStatements: [{
      "Effect": "Allow",
      "Principal": "*",
      "Action": "execute-api:Invoke",
      "Resource": "execute-api:/Prod/GET/pets",
      "Condition": {
          "IpAddress": {
              "aws:SourceIp": "1.2.3.4"
          }
        }
    }]
    IpRangeBlacklist:
      - "10.20.30.40"
```

#### AWS IAM

AWS IAM example

##### YAML

Adapted (not in the official docs): changed `Authorizers: AWS_IAM` to `DefaultAuthorizer: AWS_IAM`, as in the IAM permission example of the same guide.

```yaml
Auth:
  DefaultAuthorizer: AWS_IAM
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `AddApiKeyRequiredToCorsPreflight` | Boolean | No | `True` | If the `ApiKeyRequired` and `Cors` properties are set, then setting `AddApiKeyRequiredToCorsPreflight` will cause the API key to be added to the `Options` property.<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent. |
| `AddDefaultAuthorizerToCorsPreflight` | Boolean | No | True | If the `DefaultAuthorizer` and `Cors` properties are set, then setting `AddDefaultAuthorizerToCorsPreflight` will cause the default authorizer to be added to the `Options` property in the OpenAPI section.<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent. |
| `ApiKeyRequired` | Boolean | No | — | If set to true then an API key is required for all API events. For more information about API keys see [Create and Use Usage Plans with API Keys](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-api-usage-plans.html) in the *API Gateway Developer Guide*.<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent. |
| `Authorizers` | [CognitoAuthorizer](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-api-cognitoauthorizer.html) \| [LambdaTokenAuthorizer](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-api-lambdatokenauthorizer.html) \| [LambdaRequestAuthorizer](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-api-lambdarequestauthorizer.html) \| AWS\_IAM | No | None | The authorizer used to control access to your API Gateway API.<br>For more information, see [Control API access with your AWS SAM template](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-controlling-access-to-apis.html).<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent.<br>*Additional notes*: SAM adds the Authorizers to the OpenApi definition of an Api. |
| `DefaultAuthorizer` | String | No | None | Specify a default authorizer for an API Gateway API, which will be used for authorizing API calls by default.<br>**Note**<br>If the Api EventSource for the function associated with this API is configured to use IAM Permissions, then this property must be set to `AWS_IAM`, otherwise an error will result.<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent. |
| `InvokeRole` | String | No | `CALLER_CREDENTIALS` | Sets integration credentials for all resources and methods to this value.<br>`CALLER_CREDENTIALS` maps to `arn:aws:iam::*:user/*`, which uses the caller credentials to invoke the endpoint.<br>*Valid values*: `CALLER_CREDENTIALS`, `NONE`, `IAMRoleArn`<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent. |
| `ResourcePolicy` | [ResourcePolicyStatement](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-api-resourcepolicystatement.html) | No | — | Configure Resource Policy for all methods and paths on an API.<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent.<br>*Additional notes*: This setting can also be defined on individual `AWS::Serverless::Function` using the [ApiFunctionAuth](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-apifunctionauth.html). This is required for APIs with `EndpointConfiguration: PRIVATE`. |
| `UsagePlan` | [ApiUsagePlan](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-api-apiusageplan.html) | No | — | Configures a usage plan associated with this API. For more information about usage plans see [Create and Use Usage Plans with API Keys](https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-api-usage-plans.html) in the *API Gateway Developer Guide*.<br>This AWS SAM property generates three additional CloudFormation resources when this property is set: an [AWS::ApiGateway::UsagePlan](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apigateway-usageplan.html), an [AWS::ApiGateway::UsagePlanKey](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apigateway-usageplankey.html), and an [AWS::ApiGateway::ApiKey](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-apigateway-apikey.html). For information about this scenario, see [UsagePlan property is specified](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-api.html#sam-specification-generated-resources-api-usage-plan). For general information about generated CloudFormation resources, see [Generated CloudFormation resources for AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources.html).<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-api-apiauth.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-api-apiauth.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Callout labels in "Properties" were restored from the rendered page (the Markdown twin dropped them).
- Links that the Markdown twin adds inside code blocks were removed to match the rendered page.
- Adapted from the official docs: the source Markdown twin wraps 8 placeholder values in the code on this page in double curly braces (for example `{{Boolean}}`); only the braces were removed, leaving the values unchanged.
- Corrected from the official docs: the source says "`CALLER_CREDENTIALS` maps to `arn:aws:iam:::<user>/`, which uses the caller credentials to invoke the endpoint."; https://docs.aws.amazon.com/apigateway/latest/api/API_PutIntegration.html (retrieved 2026-12-24) shows "To require that the caller's identity be passed through from the request, specify the string `arn:aws:iam::\*:user/\*`."
- Adapted (not in the official docs): the CognitoAuth example writes `IpRangeDenylist`, which is not a property of ResourcePolicyStatement, so the list of addresses would not be applied as a block list; https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-api-resourcepolicystatement.html (retrieved 2026-12-24) names the property `IpRangeBlacklist`.
- Corrected from the official docs: the source says "Authorizers: AWS_IAM" in the "AWS IAM" example; https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-controlling-access-to-apis-permissions.html (retrieved 2026-12-24) shows "DefaultAuthorizer: AWS_IAM #sets AWS_IAM auth for all methods in this API". The `Authorizers` line of the syntax and the note after it still name `AWS_IAM`, as in the source.
- Source inconsistency: the CognitoAuth example sets `AuthType`, which https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-api-cognitoauthorizer.html does not list as a property.

## Related

- [resources-api](./README.md)
- [CognitoAuthorizer](./sam-property-api-cognitoauthorizer.md)
- [LambdaTokenAuthorizer](./sam-property-api-lambdatokenauthorizer.md)
- [LambdaRequestAuthorizer](./sam-property-api-lambdarequestauthorizer.md)
- [ApiFunctionAuth](../resources-function/sam-property-function-apifunctionauth.md)
- [ResourcePolicyStatement](./sam-property-api-resourcepolicystatement.md)
- [CloudFormation resources generated when AWS::Serverless::Api is specified](../template-specification/sam-specification-generated-resources-api.md)
- [Generated CloudFormation resources for AWS SAM](../template-specification/sam-specification-generated-resources.md)
- [ApiUsagePlan](./sam-property-api-apiusageplan.md)
