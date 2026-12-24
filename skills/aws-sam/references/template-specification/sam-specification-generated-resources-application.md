---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-application.html
---

# CloudFormation resources generated when AWS::Serverless::Application is specified

## Signature / Usage

When an `AWS::Serverless::Application` is specified, AWS Serverless Application Model (AWS SAM) generates an `AWS::CloudFormation::Stack` base CloudFormation resource.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::CloudFormation::Stack` | `{{<application‑LogicalId>}}` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |

Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-application.html

```yaml
Type: AWS::Serverless::Application
Properties:
  Location:
    ApplicationId: 'arn:aws:serverlessrepo:us-east-1:012345678901:applications/my-application'
    SemanticVersion: 1.0.0
  Parameters:
    StringParameter: parameter-value
    IntegerParameter: 2
```

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-application.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-application.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-application.html (retrieved 2026-12-24): it declares the `AWS::Serverless::Application` resource that this page is about.
- The `{{...}}` values in the text and tables are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values.

## Related

- [template-specification](./README.md)
- [Generated CloudFormation resources for AWS SAM](./sam-specification-generated-resources.md)
- [Resource attributes supported by AWS SAM](./sam-specification-resource-attributes.md)
