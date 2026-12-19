---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/trustedadvisor/service/2022-09-15/trustedadvisor-2022-09-15.json
---

# TrustedAdvisor Public API data types (trustedadvisor)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `trustedadvisor`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/trustedadvisor/service/2022-09-15/trustedadvisor-2022-09-15.json#L3341-L3351 (shape `StatusReason`, lines 3341-3351 of the model file, verbatim):

```json
    "com.amazonaws.trustedadvisor#StatusReason": {
      "type": "enum",
      "members": {
        "NO_DATA_OK": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "no_data_ok"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- Exception that access has been denied due to insufficient access

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### AccountRecommendationLifecycleSummary

- Kind: structure
- Summary of an AccountRecommendationLifecycle for an Organization Recommendation

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no | length 12..12; pattern `^\d+$` | The AWS account ID |
| `accountRecommendationArn` | string | no | length 20..2048; pattern `^arn:[\w-]+:trustedadvisor::\d{12}:recommendation\/[\w-]+$` | The Recommendation ARN |
| `lifecycleStage` | [RecommendationLifecycleStage](shapes-1.md#recommendationlifecyclestage) | no |  | The lifecycle stage from AWS Trusted Advisor Priority |
| `updatedOnBehalfOf` | string | no |  | The person on whose behalf a Technical Account Manager (TAM) updated the recommendation. This information is only available when a Technical Account Manager takes an action on a recommendation managed by AWS Trusted Advisor Priority |
| `updatedOnBehalfOfJobTitle` | string | no |  | The job title of the person on whose behalf a Technical Account Manager (TAM) updated the recommendation. This information is only available when a Technical Account Manager takes an action on a recommendation managed by AWS Trusted Advisor Priority |
| `updateReason` | string | no | length 10..4096; pattern `^[\s\S]*$`; sensitive | Reason for the lifecycle stage change |
| `updateReasonCode` | [UpdateRecommendationLifecycleStageReasonCode](shapes-1.md#updaterecommendationlifecyclestagereasoncode) | no |  | Reason code for the lifecycle state change |
| `lastUpdatedAt` | timestamp | no |  | When the Recommendation was last updated |

### CheckSummary

- Kind: structure
- A summary of an AWS Trusted Advisor Check

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The unique identifier of the AWS Trusted Advisor Check |
| `arn` | string | yes | length 20..2048; pattern `^arn:[\w-]+:trustedadvisor:::check\/[\w-]+$` | The ARN of the AWS Trusted Advisor Check |
| `name` | string | yes |  | The name of the AWS Trusted Advisor Check |
| `description` | string | yes |  | A description of what the AWS Trusted Advisor Check is monitoring |
| `pillars` | list<[RecommendationPillar](shapes-1.md#recommendationpillar)> | yes | length 1..50 | The Recommendation pillars that the AWS Trusted Advisor Check falls under |
| `awsServices` | list<string> | yes |  | The AWS Services that the Check applies to |
| `source` | [RecommendationSource](shapes-1.md#recommendationsource) | yes |  | The source of the Recommendation |
| `metadata` | map<string, string> | yes |  | The column headings for the metadata returned in the resource |
| `resourceArnQueryable` | boolean | no | model default `false` | Indicates whether this check is supported by the ListRecommendationsForResource API. |
| `awsResourceTypes` | list<string> | no | model default `[]` | The AWS resource types that this check evaluates (for example, AWS::EC2::Instance). |
| `checkGranularity` | string | no |  | The granularity level at which the check operates: resource, account, or account_region. |
| `recommendationId` | string | no |  | The recommendation identifier associated with the check. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Exception that the request was denied due to conflictions in state

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ExclusionStatus

- Kind: enum

| Value | Description |
|---|---|
| `excluded` |  |
| `included` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- Exception to notify that an unexpected internal error occurred during processing of the request

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### OrganizationRecommendation

- Kind: structure
- A Recommendation for accounts within an Organization

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The ID which identifies where the Recommendation was produced |
| `type` | [RecommendationType](shapes-1.md#recommendationtype) | yes |  | Whether the Recommendation was automated or generated by AWS Trusted Advisor Priority |
| `checkArn` | string | no |  | The AWS Trusted Advisor Check ARN that relates to the Recommendation |
| `status` | [RecommendationStatus](shapes-1.md#recommendationstatus) | yes |  | The status of the Recommendation |
| `lifecycleStage` | [RecommendationLifecycleStage](shapes-1.md#recommendationlifecyclestage) | no |  | The lifecycle stage from AWS Trusted Advisor Priority |
| `pillars` | list<[RecommendationPillar](shapes-1.md#recommendationpillar)> | yes | length 1..50 | The Pillars that the Recommendation is optimizing |
| `source` | [RecommendationSource](shapes-1.md#recommendationsource) | yes |  | The source of the Recommendation |
| `awsServices` | list<string> | no |  | The AWS Services that the Recommendation applies to |
| `name` | string | yes |  | The name of the AWS Trusted Advisor Recommendation |
| `resourcesAggregates` | [RecommendationResourcesAggregates](shapes-1.md#recommendationresourcesaggregates) | yes |  | An aggregation of all resources |
| `pillarSpecificAggregates` | [RecommendationPillarSpecificAggregates](shapes-1.md#recommendationpillarspecificaggregates) | no |  | The pillar aggregations for cost savings |
| `createdAt` | timestamp | no |  | When the Recommendation was created, if created by AWS Trusted Advisor Priority |
| `lastUpdatedAt` | timestamp | no |  | When the Recommendation was last updated |
| `arn` | string | yes | length 20..2048; pattern `^arn:[\w-]+:trustedadvisor:::organization-recommendation\/[\w-]+$` | The ARN of the Recommendation |
| `description` | string | yes |  | A description for AWS Trusted Advisor recommendations |
| `createdBy` | string | no |  | The creator, if created by AWS Trusted Advisor Priority |
| `updatedOnBehalfOf` | string | no |  | The person on whose behalf a Technical Account Manager (TAM) updated the recommendation. This information is only available when a Technical Account Manager takes an action on a recommendation managed by AWS Trusted Advisor Priority |
| `updatedOnBehalfOfJobTitle` | string | no |  | The job title of the person on whose behalf a Technical Account Manager (TAM) updated the recommendation. This information is only available when a Technical Account Manager takes an action on a recommendation managed by AWS Trusted Advisor Priority |
| `updateReason` | string | no | length 10..4096; pattern `^[\s\S]*$`; sensitive | Reason for the lifecycle stage change |
| `updateReasonCode` | [UpdateRecommendationLifecycleStageReasonCode](shapes-1.md#updaterecommendationlifecyclestagereasoncode) | no |  | Reason code for the lifecycle state change |
| `resolvedAt` | timestamp | no |  | When the Recommendation was resolved |

### OrganizationRecommendationResourceSummary

- Kind: structure
- Organization Recommendation Resource Summary

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The ID of the Recommendation Resource |
| `arn` | string | yes | length 20..2048; pattern `^arn:[\w-]+:trustedadvisor::\d{12}:recommendation-resource\/[\w-]+\/[\w-]+$` | The ARN of the Recommendation Resource |
| `awsResourceId` | string | yes |  | The AWS resource identifier. There are certain checks that generate recommendation resources without an awsResourceId. |
| `regionCode` | string | yes | length 9..20 | The AWS Region code that the Recommendation Resource is in |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) | yes |  | The current status of the Recommendation Resource |
| `metadata` | map<string, string> | yes |  | Metadata associated with the Recommendation Resource |
| `lastUpdatedAt` | timestamp | yes |  | When the Recommendation Resource was last updated |
| `exclusionStatus` | [ExclusionStatus](shapes-1.md#exclusionstatus) | no | model default `"included"` | The exclusion status of the Recommendation Resource |
| `accountId` | string | no | length 12..12; pattern `^\d+$` | The AWS account ID |
| `recommendationArn` | string | yes | length 20..2048; pattern `^arn:[\w-]+:trustedadvisor:::organization-recommendation\/[\w-]+$` | The Recommendation ARN |

### OrganizationRecommendationSummary

- Kind: structure
- Summary of recommendation for accounts within an Organization

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The ID which identifies where the Recommendation was produced |
| `type` | [RecommendationType](shapes-1.md#recommendationtype) | yes |  | Whether the Recommendation was automated or generated by AWS Trusted Advisor Priority |
| `checkArn` | string | no |  | The AWS Trusted Advisor Check ARN that relates to the Recommendation |
| `status` | [RecommendationStatus](shapes-1.md#recommendationstatus) | yes |  | The status of the Recommendation |
| `lifecycleStage` | [RecommendationLifecycleStage](shapes-1.md#recommendationlifecyclestage) | no |  | The lifecycle stage from AWS Trusted Advisor Priority |
| `pillars` | list<[RecommendationPillar](shapes-1.md#recommendationpillar)> | yes | length 1..50 | The Pillars that the Recommendation is optimizing |
| `source` | [RecommendationSource](shapes-1.md#recommendationsource) | yes |  | The source of the Recommendation |
| `awsServices` | list<string> | no |  | The AWS Services that the Recommendation applies to |
| `name` | string | yes |  | The name of the AWS Trusted Advisor Recommendation |
| `resourcesAggregates` | [RecommendationResourcesAggregates](shapes-1.md#recommendationresourcesaggregates) | yes |  | An aggregation of all resources |
| `pillarSpecificAggregates` | [RecommendationPillarSpecificAggregates](shapes-1.md#recommendationpillarspecificaggregates) | no |  | The pillar aggregations for cost savings |
| `createdAt` | timestamp | no |  | When the Recommendation was created, if created by AWS Trusted Advisor Priority |
| `lastUpdatedAt` | timestamp | no |  | When the Recommendation was last updated |
| `arn` | string | yes | length 20..2048; pattern `^arn:[\w-]+:trustedadvisor:::organization-recommendation\/[\w-]+$` | The ARN of the Recommendation |

### Recommendation

- Kind: structure
- A Recommendation for an Account

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The ID which identifies where the Recommendation was produced |
| `type` | [RecommendationType](shapes-1.md#recommendationtype) | yes |  | Whether the Recommendation was automated or generated by AWS Trusted Advisor Priority |
| `checkArn` | string | no |  | The AWS Trusted Advisor Check ARN that relates to the Recommendation |
| `status` | [RecommendationStatus](shapes-1.md#recommendationstatus) | yes |  | The status of the Recommendation |
| `lifecycleStage` | [RecommendationLifecycleStage](shapes-1.md#recommendationlifecyclestage) | no |  | The lifecycle stage from AWS Trusted Advisor Priority |
| `pillars` | list<[RecommendationPillar](shapes-1.md#recommendationpillar)> | yes | length 1..50 | The Pillars that the Recommendation is optimizing |
| `source` | [RecommendationSource](shapes-1.md#recommendationsource) | yes |  | The source of the Recommendation |
| `awsServices` | list<string> | no |  | The AWS Services that the Recommendation applies to |
| `name` | string | yes |  | The name of the AWS Trusted Advisor Recommendation |
| `resourcesAggregates` | [RecommendationResourcesAggregates](shapes-1.md#recommendationresourcesaggregates) | yes |  | An aggregation of all resources |
| `pillarSpecificAggregates` | [RecommendationPillarSpecificAggregates](shapes-1.md#recommendationpillarspecificaggregates) | no |  | The pillar aggregations for cost savings |
| `createdAt` | timestamp | no |  | When the Recommendation was created, if created by AWS Trusted Advisor Priority |
| `lastUpdatedAt` | timestamp | no |  | When the Recommendation was last updated |
| `arn` | string | yes | length 20..2048; pattern `^arn:[\w-]+:trustedadvisor::\d{12}:recommendation\/[\w-]+$` | The ARN of the Recommendation |
| `statusReason` | [StatusReason](shapes-1.md#statusreason) | no |  | This attribute provides additional details about potential discrepancies in check status determination. |
| `description` | string | yes |  | A description for AWS Trusted Advisor recommendations |
| `createdBy` | string | no |  | The creator, if created by AWS Trusted Advisor Priority |
| `updatedOnBehalfOf` | string | no |  | The person on whose behalf a Technical Account Manager (TAM) updated the recommendation. This information is only available when a Technical Account Manager takes an action on a recommendation managed by AWS Trusted Advisor Priority |
| `updatedOnBehalfOfJobTitle` | string | no |  | The job title of the person on whose behalf a Technical Account Manager (TAM) updated the recommendation. This information is only available when a Technical Account Manager takes an action on a recommendation managed by AWS Trusted Advisor Priority |
| `updateReason` | string | no | length 10..4096; pattern `^[\s\S]*$`; sensitive | Reason for the lifecycle stage change |
| `updateReasonCode` | [UpdateRecommendationLifecycleStageReasonCode](shapes-1.md#updaterecommendationlifecyclestagereasoncode) | no |  | Reason code for the lifecycle state change |
| `resolvedAt` | timestamp | no |  | When the Recommendation was resolved |

### RecommendationCostOptimizingAggregates

- Kind: structure
- Cost optimizing aggregates for a Recommendation

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `estimatedMonthlySavings` | double | yes |  | The estimated monthly savings |
| `estimatedPercentMonthlySavings` | double | yes |  | The estimated percently monthly savings |

### RecommendationForResourceSummary

- Kind: structure
- Summary of a Recommendation for a specific AWS Resource

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `checkArn` | string | yes | length 20..2048; pattern `^arn:[\w-]+:trustedadvisor:::check\/[\w-]+$` | The Check ARN |
| `recommendationArn` | string | yes | length 20..2048; pattern `^arn:[\w-]+:trustedadvisor::\d{12}:recommendation\/[\w-]+$` | The Recommendation ARN |
| `awsResourceArn` | string | yes | length 20..2048; pattern `^arn:aws(-\w+)*:[\w\d-]+:([\w\d-]*)?:[\w\d_-]*([:/].+)*$` | The AWS Resource ARN |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) | yes |  | The current status of the recommendation |
| `lastUpdatedAt` | timestamp | yes |  | When the recommendation was last updated |
| `exclusionStatus` | [ExclusionStatus](shapes-1.md#exclusionstatus) | yes |  | The exclusion status of the recommendation |
| `metadata` | map<string, string> | yes |  | Metadata associated with the recommendation |
| `pillars` | list<[RecommendationPillar](shapes-1.md#recommendationpillar)> | yes | length 1..50 | The Pillars that the Recommendation is optimizing |

### RecommendationLanguage

- Kind: enum

| Value | Description |
|---|---|
| `en` |  |
| `ja` |  |
| `zh` |  |
| `fr` |  |
| `de` |  |
| `ko` |  |
| `zh_TW` |  |
| `it` |  |
| `es` |  |
| `pt_BR` |  |
| `id` |  |

### RecommendationLifecycleStage

- Kind: enum

| Value | Description |
|---|---|
| `in_progress` |  |
| `pending_response` |  |
| `dismissed` |  |
| `resolved` |  |

### RecommendationPillar

- Kind: enum

| Value | Description |
|---|---|
| `cost_optimizing` |  |
| `performance` |  |
| `security` |  |
| `service_limits` |  |
| `fault_tolerance` |  |
| `operational_excellence` |  |

### RecommendationPillarSpecificAggregates

- Kind: structure
- Recommendation pillar aggregates

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `costOptimizing` | [RecommendationCostOptimizingAggregates](shapes-1.md#recommendationcostoptimizingaggregates) | no |  | Cost optimizing aggregates |

### RecommendationResourceExclusion

- Kind: structure
- The request entry for Recommendation Resource exclusion. Each entry is a combination of Recommendation Resource ARN and corresponding exclusion status

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 20..2048; pattern `^arn:[\w-]+:trustedadvisor::\d{12}:recommendation-resource\/[\w-]+\/[\w-]+$` | The ARN of the Recommendation Resource |
| `isExcluded` | boolean | yes |  | The exclusion status |

### RecommendationResourceSummary

- Kind: structure
- Summary of a Recommendation Resource

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The ID of the Recommendation Resource |
| `arn` | string | yes | length 20..2048; pattern `^arn:[\w-]+:trustedadvisor::\d{12}:recommendation-resource\/[\w-]+\/[\w-]+$` | The ARN of the Recommendation Resource |
| `awsResourceId` | string | yes |  | The AWS resource identifier. There are certain checks that generate recommendation resources without an awsResourceId. |
| `regionCode` | string | yes | length 9..20 | The AWS Region code that the Recommendation Resource is in |
| `status` | [ResourceStatus](shapes-1.md#resourcestatus) | yes |  | The current status of the Recommendation Resource |
| `metadata` | map<string, string> | yes |  | Metadata associated with the Recommendation Resource |
| `lastUpdatedAt` | timestamp | yes |  | When the Recommendation Resource was last updated |
| `exclusionStatus` | [ExclusionStatus](shapes-1.md#exclusionstatus) | no | model default `"included"` | The exclusion status of the Recommendation Resource |
| `recommendationArn` | string | yes | length 20..2048; pattern `^arn:[\w-]+:trustedadvisor::\d{12}:recommendation\/[\w-]+$` | The Recommendation ARN |

### RecommendationResourcesAggregates

- Kind: structure
- Aggregation of Recommendation Resources

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `okCount` | long | yes |  | The number of AWS resources that were flagged to be OK according to the Trusted Advisor check |
| `warningCount` | long | yes |  | The number of AWS resources that were flagged to have warning according to the Trusted Advisor check |
| `errorCount` | long | yes |  | The number of AWS resources that were flagged to have errors according to the Trusted Advisor check |
| `excludedCount` | long | no |  | The number of AWS resources belonging to this Trusted Advisor check that were excluded by the customer |

### RecommendationSource

- Kind: enum

| Value | Description |
|---|---|
| `aws_config` |  |
| `compute_optimizer` |  |
| `cost_explorer` |  |
| `lse` |  |
| `manual` |  |
| `pse` |  |
| `rds` |  |
| `resilience` |  |
| `resilience_hub` |  |
| `security_hub` |  |
| `stir` |  |
| `ta_check` |  |
| `well_architected` |  |
| `cost_optimization_hub` |  |

### RecommendationStatus

- Kind: enum

| Value | Description |
|---|---|
| `ok` |  |
| `warning` |  |
| `error` |  |

### RecommendationSummary

- Kind: structure
- Summary of Recommendation for an Account

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The ID which identifies where the Recommendation was produced |
| `type` | [RecommendationType](shapes-1.md#recommendationtype) | yes |  | Whether the Recommendation was automated or generated by AWS Trusted Advisor Priority |
| `checkArn` | string | no |  | The AWS Trusted Advisor Check ARN that relates to the Recommendation |
| `status` | [RecommendationStatus](shapes-1.md#recommendationstatus) | yes |  | The status of the Recommendation |
| `lifecycleStage` | [RecommendationLifecycleStage](shapes-1.md#recommendationlifecyclestage) | no |  | The lifecycle stage from AWS Trusted Advisor Priority |
| `pillars` | list<[RecommendationPillar](shapes-1.md#recommendationpillar)> | yes | length 1..50 | The Pillars that the Recommendation is optimizing |
| `source` | [RecommendationSource](shapes-1.md#recommendationsource) | yes |  | The source of the Recommendation |
| `awsServices` | list<string> | no |  | The AWS Services that the Recommendation applies to |
| `name` | string | yes |  | The name of the AWS Trusted Advisor Recommendation |
| `resourcesAggregates` | [RecommendationResourcesAggregates](shapes-1.md#recommendationresourcesaggregates) | yes |  | An aggregation of all resources |
| `pillarSpecificAggregates` | [RecommendationPillarSpecificAggregates](shapes-1.md#recommendationpillarspecificaggregates) | no |  | The pillar aggregations for cost savings |
| `createdAt` | timestamp | no |  | When the Recommendation was created, if created by AWS Trusted Advisor Priority |
| `lastUpdatedAt` | timestamp | no |  | When the Recommendation was last updated |
| `arn` | string | yes | length 20..2048; pattern `^arn:[\w-]+:trustedadvisor::\d{12}:recommendation\/[\w-]+$` | The ARN of the Recommendation |
| `statusReason` | [StatusReason](shapes-1.md#statusreason) | no |  | This attribute provides additional details about potential discrepancies in check status determination. |

### RecommendationType

- Kind: enum

| Value | Description |
|---|---|
| `standard` |  |
| `priority` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- Exception that the requested resource has not been found

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ResourceStatus

- Kind: enum

| Value | Description |
|---|---|
| `ok` |  |
| `warning` |  |
| `error` |  |

### StatusReason

- Kind: enum

| Value | Description |
|---|---|
| `no_data_ok` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- Exception to notify that requests are being throttled

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### UpdateRecommendationLifecycleStage

- Kind: enum

| Value | Description |
|---|---|
| `pending_response` |  |
| `in_progress` |  |
| `dismissed` |  |
| `resolved` |  |

### UpdateRecommendationLifecycleStageReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `non_critical_account` |  |
| `temporary_account` |  |
| `valid_business_case` |  |
| `other_methods_available` |  |
| `low_priority` |  |
| `not_applicable` |  |
| `other` |  |

### UpdateRecommendationResourceExclusionError

- Kind: structure
- The error entry for Recommendation Resource exclusion. Each entry is a combination of Recommendation Resource ARN, error code and error message

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 20..2048; pattern `^arn:[\w-]+:trustedadvisor::\d{12}:recommendation-resource\/[\w-]+\/[\w-]+$` | The ARN of the Recommendation Resource |
| `errorCode` | string | no |  | The error code |
| `errorMessage` | string | no |  | The error message |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- Exception that the request failed to satisfy service constraints

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/trustedadvisor/service/2022-09-15/trustedadvisor-2022-09-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
