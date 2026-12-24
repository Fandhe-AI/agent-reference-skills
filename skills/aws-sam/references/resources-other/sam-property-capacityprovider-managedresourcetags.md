---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-capacityprovider-managedresourcetags.html
---

# ManagedResourceTags

## Signature / Usage

Applies explicit tags to the Amazon Elastic Compute Cloud instances and other resources that the capacity provider provisions and manages on your behalf.

> [!NOTE]
> The `ManagedResourceTags` property controls tagging of the Amazon EC2 instances and other resources that Lambda manages for the capacity provider. This property differs from the [PropagateTags](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-capacityprovider.html#sam-capacityprovider-propagatetags) property, which specifies whether AWS SAM propagates the [Tags](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-capacityprovider.html#sam-capacityprovider-tags) property to the CloudFormation resources that AWS SAM generates from your template.

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
Tags: Map
```

### Examples

#### Apply explicit tags to managed resources

The following example applies an explicit set of tags to the Amazon EC2 instances that the capacity provider manages.

Adapted (not in the official docs): the source Markdown twin wraps 2 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
ManagedResourceTags:
  Tags:
    CostCenter: cc-1234
    Environment: Production
```

## Options / Props

The following properties are supported for `ManagedResourceTags`.

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `Tags` | Map | No | — | A map of key-value pairs to apply to the Amazon EC2 instances and other resources that the capacity provider manages.<br>*CloudFormation compatibility*: AWS SAM uses this property to construct the [`PropagateTags`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-capacityprovider.html#cfn-lambda-capacityprovider-propagatetags) property of an `AWS::Lambda::CapacityProvider` resource. AWS SAM sets `Mode` to `Explicit` and converts the key-value pairs to a list of Tag objects in `ExplicitTags`. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-capacityprovider-managedresourcetags.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-capacityprovider-managedresourcetags.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Links that the Markdown twin adds inside code blocks were removed to match the rendered page.
- Adapted from the official docs: the source Markdown twin wraps 3 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.

## Related

- [resources-other](./README.md)
- [AWS::Serverless::CapacityProvider](./sam-resource-capacityprovider.md)
