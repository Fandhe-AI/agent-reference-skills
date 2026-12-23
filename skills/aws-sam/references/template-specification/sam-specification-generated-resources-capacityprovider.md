---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-capacityprovider.html
---

# CloudFormation resources generated when AWS::Serverless::CapacityProvider is specified

## Signature / Usage

When an `AWS::Serverless::CapacityProvider` is specified, AWS Serverless Application Model (AWS SAM) generates an `AWS::Lambda::CapacityProvider` base CloudFormation resource.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::Lambda::CapacityProvider` | `{{<capacityprovider‑LogicalId>}}` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |

In addition to this CloudFormation resource, when `AWS::Serverless::CapacityProvider` is specified, AWS SAM also generates CloudFormation resources for the following scenarios:

### OperatorRole property is not specified

When the `OperatorRole` property of an `AWS::Serverless::CapacityProvider` is *not* specified, AWS SAM generates an `AWS::IAM::Role` CloudFormation resource with the `AWSLambdaManagedEC2ResourceOperator` managed policy attached.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::IAM::Role` | `{{<capacityprovider‑LogicalId>}}OperatorRole` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |

Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-capacityprovider.html

```yaml
MyCapacityProvider:
  Type: AWS::Serverless::CapacityProvider
  Properties:
    CapacityProviderName: {{my-capacity-provider}}
    VpcConfig:
      SubnetIds:
        - {{subnet-12345678}}
        - {{subnet-87654321}}
      SecurityGroupIds:
        - {{sg-12345678}}
    Tags:
      Environment: Production
      Team: ServerlessTeam
```

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-capacityprovider.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-capacityprovider.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-capacityprovider.html (retrieved 2026-12-24): it declares a capacity provider without `OperatorRole`, the scenario on this page.
- Omitted: the Topics link list (page navigation).

## Related

- [template-specification](./README.md)
- [Generated CloudFormation resources for AWS SAM](./sam-specification-generated-resources.md)
- [Resource attributes supported by AWS SAM](./sam-specification-resource-attributes.md)
