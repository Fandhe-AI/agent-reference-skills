---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-connector.html
---

# CloudFormation resources generated when you specify AWS::Serverless::Connector

## Signature / Usage

> [!NOTE]
> When you define connectors through the embedded `Connectors` property, it is first transformed into an `AWS::Serverless::Connector` resource before generating these resources.

When you specify an `AWS::Serverless::Connector` resource in an AWS SAM template, AWS SAM generates the following AWS CloudFormation resources as needed.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::IAM::ManagedPolicy` | `{{<connector‑LogicalId>}}Policy` | N/A (To reference this CloudFormation resource, you must use the `LogicalId`.) |
| `AWS::SNS::TopicPolicy` | `{{<connector‑LogicalId>}}TopicPolicy` | N/A (To reference this CloudFormation resource, you must use the `LogicalId`.) |
| `AWS::SQS::QueuePolicy` | `{{<connector‑LogicalId>}}QueuePolicy` | N/A (To reference this CloudFormation resource, you must use the `LogicalId`.) |
| `AWS::Lambda::Permission` | `{{<connector‑LogicalId>}}{{<permission>}}LambdaPermission` | N/A (To reference this CloudFormation resource, you must use the `LogicalId`.) |

`{{<permission>}}` is a permission specified by the `Permissions` property. For example, `Write`.

Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-connector.html

```yaml
Transform: AWS::Serverless-2016-10-31
...
Resources:
  MyTable:
    Type: AWS::Serverless::SimpleTable
  MyFunction:
    Type: AWS::Serverless::Function
    Connectors:
      MyConn:
        Properties:
          Destination:
            Id: MyTable
          Permissions:
            - Write
    ...
```

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-connector.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-connector.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-connector.html (retrieved 2026-12-24): it defines an embedded connector, which this page covers.
- The `{{...}}` values in the text and tables are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values.

## Related

- [template-specification](./README.md)
- [Generated CloudFormation resources for AWS SAM](./sam-specification-generated-resources.md)
- [Resource attributes supported by AWS SAM](./sam-specification-resource-attributes.md)
