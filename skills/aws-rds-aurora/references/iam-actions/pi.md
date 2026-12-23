---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pi.html
---

# AWS Performance Insights IAM actions, resources and condition keys (`pi`)

## Signature / Usage

Use `pi:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `pi` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PerfInsights.access-control.dimensionAccess-policy.html (lines 19-54 of its Markdown twin https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PerfInsights.access-control.dimensionAccess-policy.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AllowToDiscoverDimensions",
            "Effect": "Allow",
            "Action": [
                "pi:ListAvailableResourceDimensions"
            ],
            "Resource": [
                "arn:aws:pi:us-east-1:123456789012:metrics/rds/db-ABC1DEFGHIJKL2MNOPQRSTUV3W"
            ]
        },
        {
            "Sid": "SingleAllow",
            "Effect": "Allow",
            "Action": [
                "pi:GetResourceMetrics",
                "pi:DescribeDimensionKeys"
            ],
            "Resource": [
                "arn:aws:pi:us-east-1:123456789012:metrics/rds/db-ABC1DEFGHIJKL2MNOPQRSTUV3W"
            ],
            "Condition": {
                "ForAllValues:StringEquals": {
                    "pi:Dimensions": [
                        "db.sql_tokenized.id",
                        "db.sql_tokenized.statement"
                    ]
                }
            }
        }
        

    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `pi:CreatePerformanceAnalysisReport` | Grants permission to call CreatePerformanceAnalysisReport API to create a Performance Analysis Report for a specified DB instance | Write | perf-reports-resource\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `pi:DeletePerformanceAnalysisReport` | Grants permission to call DeletePerformanceAnalysisReport API to delete a Performance Analysis Report for a specified DB instance | Write | perf-reports-resource\* | `aws:ResourceTag/${TagKey}` |
| `pi:DescribeDimensionKeys` | Grants permission to call DescribeDimensionKeys API to retrieve the top N dimension keys for a metric for a specific time period | Read | metric-resource\* | `aws:ResourceTag/${TagKey}`, `pi:Dimensions` |
| `pi:GetDimensionKeyDetails` | Grants permission to call GetDimensionKeyDetails API to retrieve the attributes of the specified dimension group | Read | metric-resource\* | `aws:ResourceTag/${TagKey}`, `pi:Dimensions` |
| `pi:GetPerformanceAnalysisReport` | Grants permission to call GetPerformanceAnalysisReport API to retrieve a Performance Analysis Report for a specified DB instance | Read | perf-reports-resource\* | `aws:ResourceTag/${TagKey}` |
| `pi:GetResourceMetadata` | Grants permission to call GetResourceMetadata API to retrieve the metadata for different features | Read | metric-resource\* | `aws:ResourceTag/${TagKey}` |
| `pi:GetResourceMetrics` | Grants permission to call GetResourceMetrics API to retrieve PI metrics for a set of data sources, over a time period | Read | metric-resource\* | `aws:ResourceTag/${TagKey}`, `pi:Dimensions` |
| `pi:ListAvailableResourceDimensions` | Grants permission to call ListAvailableResourceDimensions API to retrieve the dimensions that can be queried for each specified metric type on a specified DB instance | Read | metric-resource\* | `aws:ResourceTag/${TagKey}` |
| `pi:ListAvailableResourceMetrics` | Grants permission to call ListAvailableResourceMetrics API to retrieve metrics of the specified types that can be queried for a specified DB instance | Read | metric-resource\* | `aws:ResourceTag/${TagKey}` |
| `pi:ListPerformanceAnalysisReportRecommendations` | Grants permission to call ListPerformanceAnalysisReportRecommendations API to retrieve a Performance Analysis Report Recommendations for a specified DB instance | List | perf-reports-resource\* | `aws:ResourceTag/${TagKey}` |
| `pi:ListPerformanceAnalysisReports` | Grants permission to call ListPerformanceAnalysisReports API to list Performance Analysis Reports for a specified DB instance | List | perf-reports-resource\* | `aws:ResourceTag/${TagKey}` |
| `pi:ListTagsForResource` | Grants permission to call ListTagsForResource API to list tags for a resource | List | metric-resource\*, perf-reports-resource\* | `aws:ResourceTag/${TagKey}` |
| `pi:TagResource` | Grants permission to call TagResource API to tag a resource | Tagging, Write | perf-reports-resource\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `pi:UntagResource` | Grants permission to call UntagResource API to untag a resource | Tagging, Write | perf-reports-resource\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `metric-resource` | `arn:${Partition}:pi:${Region}:${Account}:metrics/${ServiceType}/${Identifier}` | `aws:ResourceTag/${TagKey}` |
| `perf-reports-resource` | `arn:${Partition}:pi:${Region}:${Account}:perf-reports/${ServiceType}/${Identifier}/${ReportId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `pi:Dimensions` | Filters access by the requested dimensions | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreatePerformanceAnalysisReport` | not listed | `pi:CreatePerformanceAnalysisReport`, `pi:TagResource` |
| `DeletePerformanceAnalysisReport` | not listed | `pi:DeletePerformanceAnalysisReport` |
| `DescribeDimensionKeys` | not listed | `pi:DescribeDimensionKeys` |
| `GetDimensionKeyDetails` | not listed | `pi:GetDimensionKeyDetails` |
| `GetPerformanceAnalysisReport` | not listed | `pi:GetPerformanceAnalysisReport` |
| `GetResourceMetadata` | not listed | `pi:GetResourceMetadata` |
| `GetResourceMetrics` | not listed | `pi:GetResourceMetrics` |
| `ListAvailableResourceDimensions` | not listed | `pi:DescribeDimensionKeys`, `pi:GetDimensionKeyDetails`, `pi:GetResourceMetrics`, `pi:ListAvailableResourceDimensions` |
| `ListAvailableResourceMetrics` | not listed | `pi:ListAvailableResourceMetrics` |
| `ListPerformanceAnalysisReportRecommendations` | not listed | `pi:ListPerformanceAnalysisReportRecommendations` |
| `ListPerformanceAnalysisReports` | not listed | `pi:ListPerformanceAnalysisReports`, `pi:ListTagsForResource` |
| `ListTagsForResource` | not listed | `pi:ListTagsForResource` |
| `TagResource` | not listed | `pi:TagResource` |
| `UntagResource` | not listed | `pi:UntagResource` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pi.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PerfInsights.access-control.dimensionAccess-policy.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PerfInsights.access-control.dimensionAccess-policy.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
