---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-simpletable-provisionedthroughputobject.html
---

# ProvisionedThroughputObject

## Signature / Usage

The object describing the properties of a provisioned throughput.

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 2 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
  ReadCapacityUnits: Integer
  WriteCapacityUnits: Integer
```

### Examples

#### ProvisionedThroughput

Provisioned throughput example.

##### YAML

Adapted (not in the official docs): the source Markdown twin wraps 2 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
Properties:
   ProvisionedThroughput:
     ReadCapacityUnits: 5
     WriteCapacityUnits: 5
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `ReadCapacityUnits` | Integer | Yes | — | The maximum number of strongly consistent reads consumed per second before DynamoDB returns a `ThrottlingException`.<br>*CloudFormation compatibility*: This property is passed directly to the [`ReadCapacityUnits`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-dynamodb-table-provisionedthroughput.html#aws-properties-dynamodb-table-provisionedthroughput-properties) property of the `AWS::DynamoDB::Table` `ProvisionedThroughput` data type. |
| `WriteCapacityUnits` | Integer | Yes | — | The maximum number of writes consumed per second before DynamoDB returns a `ThrottlingException`.<br>*CloudFormation compatibility*: This property is passed directly to the [`WriteCapacityUnits`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-dynamodb-table-provisionedthroughput.html#aws-properties-dynamodb-table-provisionedthroughput-properties) property of the `AWS::DynamoDB::Table` `ProvisionedThroughput` data type. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-simpletable-provisionedthroughputobject.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-simpletable-provisionedthroughputobject.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Links that the Markdown twin adds inside code blocks were removed to match the rendered page.
- Adapted from the official docs: the source Markdown twin wraps 4 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.

## Related

- [resources-other](./README.md)
- [PrimaryKeyObject](./sam-property-simpletable-primarykeyobject.md)
