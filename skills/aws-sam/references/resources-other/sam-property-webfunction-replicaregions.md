---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-webfunction-replicaregions.html
---

# ReplicaRegions

## Signature / Usage

Specifies the Regions that a `MultiRegion` or `PerRegion` Web Function endpoint replicates the function to. You can specify a list of Region codes and Region groups, or an object that includes Regions and optionally excludes some of them.

You can use the following Region groups anywhere you specify a Region:
- `US`: `us-east-1`, `us-east-2`, `us-west-1`, `us-west-2`
- `EU`: `eu-west-1`, `eu-west-2`, `eu-west-3`, `eu-central-1`, `eu-north-1`
- `AP`: `ap-south-1`, `ap-northeast-1`, `ap-northeast-2`, `ap-northeast-3`, `ap-southeast-1`, `ap-southeast-2`
- `CA`: `ca-central-1`
- `SA`: `sa-east-1`
- `SPARSE_GLOBAL`: one or two Regions per continent for global coverage with fewer Regions: `us-east-1`, `eu-west-1`, `eu-central-1`, `ap-northeast-1`, `ap-southeast-1`, `ap-southeast-2`, `sa-east-1`
- `ALL_STANDARD`: every Region in the `US`, `EU`, `AP`, `CA`, and `SA` groups (17 Regions)

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 2 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
ExcludeRegions: List
IncludeRegions: List
```

### Examples

#### List of Regions

The following example replicates the function to two Regions.

```yaml
ReplicaRegions:
  - us-east-1
  - eu-west-1
```

#### Region group with exclusions

The following example replicates the function to the US Regions except `us-west-1`.

```yaml
ReplicaRegions:
  IncludeRegions:
    - US
  ExcludeRegions:
    - us-west-1
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `ExcludeRegions` | List | No | — | A list of Region codes and Region groups to remove from `IncludeRegions`. You must also specify `IncludeRegions`. Entries can't be intrinsic functions, and you can't use `ExcludeRegions` when `IncludeRegions` contains intrinsic functions.<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent. |
| `IncludeRegions` | List | No | — | A list of Region codes and Region groups to replicate the function to. The list itself can't be an intrinsic function, but individual entries can.<br>*CloudFormation compatibility*: This property is similar to the [`Regions`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-webfunctionendpoint.html#cfn-lambda-webfunctionendpoint-regions) property of an `AWS::Lambda::WebFunctionEndpoint` resource. AWS SAM expands Region groups and removes any `ExcludeRegions` entries to produce the Region list. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-webfunction-replicaregions.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-webfunction-replicaregions.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Links that the Markdown twin adds inside code blocks were removed to match the rendered page.
- Adapted from the official docs: the source Markdown twin wraps 2 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.

## Related

- [resources-other](./README.md)
