---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-application-applicationlocationobject.html
---

# ApplicationLocationObject

## Signature / Usage

An application that has been published to the [AWS Serverless Application Repository](https://docs.aws.amazon.com/serverlessrepo/latest/devguide/what-is-serverlessrepo.html).

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 2 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
  ApplicationId: String
  SemanticVersion: String
```

### Examples

#### my-application

Example application location object

##### YAML

```yaml
Location:
  ApplicationId: 'arn:aws:serverlessrepo:us-east-1:012345678901:applications/my-application'
  SemanticVersion: 1.0.0
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `ApplicationId` | String | Yes | — | The Amazon Resource Name (ARN) of the application.<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent. |
| `SemanticVersion` | String | Yes | — | The semantic version of the application.<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-application-applicationlocationobject.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-application-applicationlocationobject.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Links that the Markdown twin adds inside code blocks were removed to match the rendered page.
- Adapted from the official docs: the source Markdown twin wraps 2 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.

## Related

- [resources-other](./README.md)
- [AWS::Serverless::Application](./sam-resource-application.md)
