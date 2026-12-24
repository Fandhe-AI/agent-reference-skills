---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-requestparameter.html
---

# RequestParameter

## Signature / Usage

Configure Request Parameter for a specific Api\+Path\+Method.

Either `Required` or `Caching` property needs to be specified for request parameter

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 2 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
  Caching: Boolean
  Required: Boolean
```

### Examples

#### Request Parameter

Example of setting Request Parameters

##### YAML

```yaml
RequestParameters:
  - method.request.header.Authorization:
      Required: true
      Caching: true
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `Caching` | Boolean | Conditional | — | Adds `cacheKeyParameters` section to the API Gateway OpenApi definition<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent. |
| `Required` | Boolean | Conditional | — | This field specifies whether a parameter is required<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-requestparameter.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-requestparameter.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Links that the Markdown twin adds inside code blocks were removed to match the rendered page.
- Adapted from the official docs: the source Markdown twin wraps 2 placeholder values in the code on this page in double curly braces (for example `{{Boolean}}`); only the braces were removed, leaving the values unchanged.

## Related

- [resources-function](./README.md)
