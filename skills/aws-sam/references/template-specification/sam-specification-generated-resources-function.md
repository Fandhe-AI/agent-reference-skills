---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-function.html
---

# CloudFormation resources generated when AWS::Serverless::Function is specified

## Signature / Usage

When an `AWS::Serverless::Function` is specified, AWS Serverless Application Model (AWS SAM) always creates an `AWS::Lambda::Function` base CloudFormation resource.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::Lambda::Function` | `{{<function‑LogicalId>}}` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |

In addition to this CloudFormation resource, when `AWS::Serverless::Function` is specified, AWS SAM also generates CloudFormation resources for the following scenarios.

### Core function properties

The following scenarios generate CloudFormation resources based on core function properties:

#### Role property is not specified

When the `Role` property of an `AWS::Serverless::Function` is *not* specified, AWS SAM generates an `AWS::IAM::Role` CloudFormation resource.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::IAM::Role` | `{{<function‑LogicalId>}}Role` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |

#### AutoPublishAlias property is specified

When the `AutoPublishAlias` property of an `AWS::Serverless::Function` is specified, AWS SAM generates the following CloudFormation resources: `AWS::Lambda::Alias` and `AWS::Lambda::Version`.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::Lambda::Alias` | `{{<function‑LogicalId>}}Alias{{<alias‑name>}}` | `{{<function‑LogicalId>}}.Alias` |
| `AWS::Lambda::Version` | `{{<function‑LogicalId>}}Version{{<sha>}}` | `{{<function‑LogicalId>}}.Version` |

`{{<alias‑name>}}` is the string that `AutoPublishAlias` is set to. For example, if you set `AutoPublishAlias` to `live`, the `LogicalId` is: {{MyFunction}}Alias{{live}}.

`{{<sha>}}` is a unique hash value that is generated when the stack is created. For example, {{MyFunction}}Version{{926eeb5ff1}}.

For additional information on the `AutoPublishAlias` property, see the [Properties section of AWS::Serverless::Function](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-function.html#sam-resource-function-properties).

#### DeploymentPreference property is specified

When the `DeploymentPreference` property of an `AWS::Serverless::Function` is specified, AWS SAM generates the following resources CloudFormation resources: `AWS::CodeDeploy::Application` and `AWS::CodeDeploy::DeploymentGroup`. In addition, if the `Role` property of the `DeploymentPreference` object is *not* specified, AWS SAM also generates an `AWS::IAM::Role` CloudFormation resource.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::CodeDeploy::Application` | `ServerlessDeploymentApplication` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |
| `AWS::CodeDeploy::DeploymentGroup` | `{{<function‑LogicalId>}}DeploymentGroup` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |
| `AWS::IAM::Role` | `CodeDeployServiceRole` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |

#### FunctionUrlConfig property is specified

When the `FunctionUrlConfig` property is specified, AWS SAM generates different CloudFormation resources based on the `AuthType`.

When `AuthType: NONE` is specified, AWS SAM generates the following CloudFormation resources:

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::Lambda::Permission` (Invoke Access) | `{{<function‑LogicalId>}}URLInvokeAllowPublicAccess` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |
| `AWS::Lambda::Permission` (Public Access) | `{{<function‑LogicalId>}}UrlPublicPermissions` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |
| `AWS::Lambda::Url` | `{{<function‑LogicalId>}}Url` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |

When `AuthType: AWS_IAM` is specified, AWS SAM generates only:

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::Lambda::Url` | `{{<function‑LogicalId>}}Url` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |

For additional information on the `FunctionUrlConfig` property, see [FunctionUrlConfig](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-functionurlconfig.html).

### Event sources

The following scenarios generate CloudFormation resources based on event sources:

#### An Api event source is specified

When the `Events.<event‑LogicalId>.Type` property of an `AWS::Serverless::Function` is set to `Api`, but the `RestApiId` property is *not* specified, AWS SAM generates the `AWS::ApiGateway::RestApi` CloudFormation resource.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::ApiGateway::RestApi` | `ServerlessRestApi` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |

#### An HttpApi event source is specified

When the `Events.<event‑LogicalId>.Type` property of an `AWS::Serverless::Function` is set to `HttpApi`, but the `ApiId` property is *not* specified, AWS SAM generates the `AWS::ApiGatewayV2::Api` CloudFormation resource.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::ApiGatewayV2::Api` | `ServerlessHttpApi` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |

#### A streaming event source is specified

When the `Events.<event‑LogicalId>.Type` property of an `AWS::Serverless::Function` is set to one of the streaming types, AWS SAM generates the `AWS::Lambda::EventSourceMapping` CloudFormation resource. This applies to the following types: `DynamoDB`, `Kinesis`, `MQ`, `MSK`, and `SQS`.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::Lambda::EventSourceMapping` | `{{<function‑LogicalId><event‑LogicalId>}}` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |

#### An event bridge (or event bus) event source is specified

When the `Events.<event‑LogicalId>.Type` property of an `AWS::Serverless::Function` is set to one of the event bridge (or event bus) types, AWS SAM generates the `AWS::Events::Rule` CloudFormation resource. This applies to the following types: `EventBridgeRule`, `Schedule`, and `CloudWatchEvent`.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::Events::Rule` | `{{<function‑LogicalId><event‑LogicalId>}}` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |

#### An IotRule event source is specified

When the `Events.<event‑LogicalId>.Type` property of an `AWS::Serverless::Function` is set to IoTRule, AWS SAM generates the `AWS::IoT::TopicRule` CloudFormation resource.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::IoT::TopicRule` | `{{<function‑LogicalId><event‑LogicalId>}}` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |

### Event configuration

The following scenarios generate CloudFormation resources based on event configuration:

#### OnSuccess (or OnFailure) property is specified for Amazon SNS events

When the `OnSuccess` (or `OnFailure`) property of the `DestinationConfig` property of the `EventInvokeConfig` property of an `AWS::Serverless::Function` is specified, and the destination type is `SNS` but the destination ARN is *not* specified, AWS SAM generates the following CloudFormation resources: `AWS::Lambda::EventInvokeConfig` and `AWS::SNS::Topic`.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::Lambda::EventInvokeConfig` | `{{<function‑LogicalId>}}EventInvokeConfig` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |
| `AWS::SNS::Topic` | `{{<function‑LogicalId>}}OnSuccessTopic` (or `{{<function‑LogicalId>}}OnFailureTopic`) | `{{<function‑LogicalId>}}.DestinationTopic` |

If both `OnSuccess` and `OnFailure` are specified for an Amazon SNS event, to distinguish between the generated resources, you must use the `LogicalId`.

#### OnSuccess (or OnFailure) property is specified for Amazon SQS events

When the `OnSuccess` (or `OnFailure`) property of the `DestinationConfig` property of the `EventInvokeConfig` property of an `AWS::Serverless::Function` is specified, and the destination type is `SQS` but the destination ARN is *not* specified, AWS SAM generates the following CloudFormation resources: `AWS::Lambda::EventInvokeConfig` and `AWS::SQS::Queue`.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::Lambda::EventInvokeConfig` | `{{<function‑LogicalId>}}EventInvokeConfig` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |
| `AWS::SQS::Queue` | `{{<function‑LogicalId>}}OnSuccessQueue` (or `{{<function‑LogicalId>}}OnFailureQueue`) | `{{<function‑LogicalId>}}.DestinationQueue` |

If both `OnSuccess` and `OnFailure` are specified for an Amazon SQS event, to distinguish between the generated resources, you must use the `LogicalId`.

Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-api.html

```yaml
Events:
  ApiEvent:
    Type: Api
    Properties:
      Path: /path
      Method: get
      RequestParameters:
        - method.request.header.Authorization
        - method.request.querystring.keyword:
            Required: true
            Caching: false
```

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-function.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-function.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-api.html (retrieved 2026-12-24): it declares an `Api` event source, one of the scenarios on this page.
- Omitted: the Topics link list (page navigation).
- The `{{...}}` values in the text and tables are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values.
- Corrected from the official docs: the source says "When the `Event` property of an `AWS::Serverless::Function` is set to ..."; https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-function.html and https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-eventsource.html (retrieved 2026-12-24) show that the resource has an `Events` property and that each event source in it declares its event type in `Type`.
- Corrected from the official docs: the source says "This applies to the following types: `EventBridgeRule`, `Schedule`, and `CloudWatchEvents`."; https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-eventsource.html (retrieved 2026-12-24) lists `CloudWatchEvent` (singular) among the valid values of `Type`.

## Related

- [template-specification](./README.md)
- [Generated CloudFormation resources for AWS SAM](./sam-specification-generated-resources.md)
- [Resource attributes supported by AWS SAM](./sam-specification-resource-attributes.md)
- [Api](../resources-function/sam-property-function-api.md)
- [DeploymentPreference](../resources-function/sam-property-function-deploymentpreference.md)
