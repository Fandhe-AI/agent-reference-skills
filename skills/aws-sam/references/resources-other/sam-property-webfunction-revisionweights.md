---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-webfunction-revisionweights.html
---

# RevisionWeights

## Signature / Usage

Specifies how a Web Function endpoint splits traffic across revisions. Use this property when `AutoDeploymentMode` is `Disabled`, for example to run a canary or blue/green deployment.

`RevisionWeights` is a map. Each key is a revision ID, and each value is the percentage of traffic to route to that revision. The following rules apply:
- Specify at most two revisions.
- Each weight is an integer from 1 to 100, and the weights must add up to 100.
- Individual weights can be intrinsic functions, but the map itself can't be an intrinsic function.

*Type*: Map

*CloudFormation compatibility*: This property is similar to the [`RevisionWeights`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-webfunctionendpoint.html#cfn-lambda-webfunctionendpoint-revisionweights) property of an `AWS::Lambda::WebFunctionEndpoint` resource. AWS SAM converts the map into a list of objects, each with a `RevisionId` and a `Weight`.

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 4 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
revision-id: Integer
revision-id: Integer
```

### Examples

#### Canary split

The following example sends 90% of traffic to `rev-abc123` and 10% to `rev-def456`.

```yaml
AutoDeploymentMode: Disabled
RevisionWeights:
  rev-abc123: 90
  rev-def456: 10
```

AWS SAM transforms this into the following endpoint property:

```yaml
RevisionWeights:
  - RevisionId: rev-abc123
    Weight: 90
  - RevisionId: rev-def456
    Weight: 10
```

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-webfunction-revisionweights.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-webfunction-revisionweights.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Adapted from the official docs: the source Markdown twin wraps 4 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.

## Related

- [resources-other](./README.md)
