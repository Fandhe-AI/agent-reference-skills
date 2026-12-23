---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-layerversion.html
---

# CloudFormation resources generated when AWS::Serverless::LayerVersion is specified

## Signature / Usage

When an `AWS::Serverless::LayerVersion` is specified, AWS Serverless Application Model (AWS SAM) generates an `AWS::Lambda::LayerVersion` base CloudFormation resource.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::Lambda::LayerVersion` | `{{<layerversion‑LogicalId>}}` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |

Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/building-layers.html

```yaml
Resources:
  MyLayer:
    Type: AWS::Serverless::LayerVersion
    Properties:
      ContentUri: my_layer
      CompatibleRuntimes:
        - python3.12
    Metadata:
      BuildMethod: python3.12   # Required to have AWS SAM build this layer
```

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-layerversion.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-layerversion.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/building-layers.html (retrieved 2026-12-24): it declares the `AWS::Serverless::LayerVersion` resource that this page is about.
- The `{{...}}` values in the text and tables are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values.

## Related

- [template-specification](./README.md)
- [Generated CloudFormation resources for AWS SAM](./sam-specification-generated-resources.md)
- [Resource attributes supported by AWS SAM](./sam-specification-resource-attributes.md)
