---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-simpletable.html
---

# CloudFormation resources generated when AWS::Serverless::SimpleTable is specified

## Signature / Usage

When an `AWS::Serverless::SimpleTable` is specified, AWS Serverless Application Model (AWS SAM) generates an `AWS::DynamoDB::Table` base CloudFormation resource.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::DynamoDB::Table` | `{{<simpletable‑LogicalId>}}` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |

Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-simpletable.html

Adapted (not in the official docs): the source Markdown twin wraps 2 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
Properties:
  TableName: my-table
  PrimaryKey:
    Name: MyPrimaryKey
    Type: String
  ProvisionedThroughput:
    ReadCapacityUnits: 5
    WriteCapacityUnits: 5
  Tags:
    Department: Engineering
    AppType: Serverless
```

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-simpletable.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-simpletable.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-simpletable.html (retrieved 2026-12-24): it shows properties of the `AWS::Serverless::SimpleTable` resource that this page is about.
- Adapted from the official docs: the source Markdown twin wraps 2 placeholder values in the code on this page in double curly braces (for example `{{5}}`); only the braces were removed, leaving the values unchanged.
- The `{{...}}` values in the text and tables are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values.

## Related

- [template-specification](./README.md)
- [Generated CloudFormation resources for AWS SAM](./sam-specification-generated-resources.md)
- [Resource attributes supported by AWS SAM](./sam-specification-resource-attributes.md)
