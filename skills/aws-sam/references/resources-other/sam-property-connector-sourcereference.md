---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-connector-sourcereference.html
---

# SourceReference

## Signature / Usage

A reference to a source resource that the [AWS::Serverless::Connector](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-connector.html) resource type uses.

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
Qualifier: String
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `Qualifier` | String | Conditional | — | A qualifier for a resource that narrows its scope. `Qualifier` replaces the `*` value at the end of a resource constraint ARN.<br>**Note**<br>Qualifier definition varies per resource type. For a list of supported source and destination resource types, see [AWS SAM connector reference](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/reference-sam-connector.html).<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-connector-sourcereference.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-connector-sourcereference.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Callout labels in "Properties" were restored from the rendered page (the Markdown twin dropped them).
- Links that the Markdown twin adds inside code blocks were removed to match the rendered page.
- Adapted from the official docs: the source Markdown twin wraps 1 placeholder value in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.
- Omitted: the embedded-connector example and its introduction, which connect an `AWS::Serverless::Api` source to an `AWS::DynamoDB::Table` destination; https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/reference-sam-connector.html (retrieved 2026-12-24) lists only `AWS::Lambda::Function` and `AWS::Serverless::Function` as destinations for an `AWS::Serverless::Api` source.

## Related

- [resources-other](./README.md)
- [ResourceReference](./sam-property-connector-resourcereference.md)
- [Other connector usage with properties](../develop/connector-usage-other-properties.md)
