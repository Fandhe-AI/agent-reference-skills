---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-statemachine-statemachinescheduletarget.html
---

# Target

## Signature / Usage

Configures the AWS resource that EventBridge invokes when a rule is triggered.

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
  Id: String
```

### Examples

#### Target

##### YAML

```yaml
EBRule:
  Type: Schedule
  Properties:
    Target:
      Id: MyTarget
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `Id` | String | Yes | — | The logical ID of the target.<br>The value of `Id` can include alphanumeric characters, periods (`.`), hyphens (`-`), and underscores (`_`).<br>*CloudFormation compatibility*: This property is passed directly to the [`Id`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-events-rule-target.html#cfn-events-rule-target-id) property of the `AWS::Events::Rule` `Target` data type. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-statemachine-statemachinescheduletarget.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-statemachine-statemachinescheduletarget.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Links that the Markdown twin adds inside code blocks were removed to match the rendered page.
- Adapted from the official docs: the source Markdown twin wraps 1 placeholder value in the code on this page in double curly braces (for example `{{String}}`); only the braces were removed, leaving the values unchanged.
- Source inconsistency: the example is an event source of `Type: Schedule` without a `Schedule` property, which https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-statemachine-statemachineschedule.html marks "*Required*: Yes".

## Related

- [resources-statemachine](./README.md)
