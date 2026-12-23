---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-statemachine.html
---

# CloudFormation resources generated when AWS::Serverless::StateMachine is specified

## Signature / Usage

When an `AWS::Serverless::StateMachine` is specified, AWS Serverless Application Model (AWS SAM) generates an `AWS::StepFunctions::StateMachine` base CloudFormation resource.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::StepFunctions::StateMachine` | `{{<statemachine‑LogicalId>}}` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |

In addition to this CloudFormation resource, when `AWS::Serverless::StateMachine` is specified, AWS SAM also generates CloudFormation resources for the following scenarios:

### Role property is not specified

When the `Role` property of an `AWS::Serverless::StateMachine` is *not* specified, AWS SAM generates an `AWS::IAM::Role` CloudFormation resource.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::IAM::Role` | `{{<statemachine‑LogicalId>}}Role` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |

### An API event source is specified

When the `Events.<event‑LogicalId>.Type` property of an `AWS::Serverless::StateMachine` is set to `Api`, but the `RestApiId` property is *not* specified, AWS SAM generates the `AWS::ApiGateway::RestApi` CloudFormation resource.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::ApiGateway::RestApi` | `ServerlessRestApi` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |

### An event bridge (or event bus) event source is specified

When the `Events.<event‑LogicalId>.Type` property of an `AWS::Serverless::StateMachine` is set to one of the event bridge (or event bus) types, AWS SAM generates the `AWS::Events::Rule` CloudFormation resource. This applies to the following types: `EventBridgeRule`, `Schedule`, and `CloudWatchEvent`.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::Events::Rule` | `{{<statemachine‑LogicalId><event‑LogicalId>}}` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |

Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-statemachine-statemachineeventbridgerule.html

```yaml
EBRule:
  Type: EventBridgeRule
  Properties:
    Input: '{"Key": "Value"}'
    Pattern:
      detail:
        state:
          - terminated
```

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-statemachine.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-statemachine.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-statemachine-statemachineeventbridgerule.html (retrieved 2026-12-24): it declares an `EventBridgeRule` event source, one of the scenarios on this page.
- Omitted: the Topics link list (page navigation).
- The `{{...}}` values in the text and tables are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values.
- Corrected from the official docs: the source says "When the `Event` property of an `AWS::Serverless::StateMachine` is set to ..."; https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-statemachine.html and https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-statemachine-statemachineeventsource.html (retrieved 2026-12-24) show that the resource has an `Events` property and that each event source in it declares its event type in `Type`.
- Corrected from the official docs: the source says "This applies to the following types: `EventBridgeRule`, `Schedule`, and `CloudWatchEvents`."; https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-statemachine-statemachineeventsource.html (retrieved 2026-12-24) lists `CloudWatchEvent` (singular) among the valid values of `Type`.

## Related

- [template-specification](./README.md)
- [Generated CloudFormation resources for AWS SAM](./sam-specification-generated-resources.md)
- [Resource attributes supported by AWS SAM](./sam-specification-resource-attributes.md)
