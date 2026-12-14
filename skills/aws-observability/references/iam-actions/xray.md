---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_xray.html
---

# AWS X-Ray IAM actions, resources and condition keys (`xray`)

## Signature / Usage

Use `xray:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `xray` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/xray/latest/devguide/security_iam_id-based-policy-examples.html (lines 359-372 of its Markdown twin https://docs.aws.amazon.com/xray/latest/devguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "xray:CreateGroup"
            ],
            "Resource": [
                "arn:aws:xray:eu-west-1:123456789012:group/local-users/*"
            ]
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `xray:BatchGetTraces` | Grants permission to retrieve a list of traces specified by ID. Each trace is a collection of segment documents that originates from a single request. Use GetTraceSummaries to get a list of trace IDs | List | not listed | not listed |
| `xray:CancelTraceRetrieval` | Grants permission to cancel an ongoing trace retrieval job initiated by StartTraceRetrieval using the provided RetrievalToken. A successful cancellation will return an HTTP 200 response | Read | not listed | not listed |
| `xray:CreateGroup` | Grants permission to create a group resource with a name and a filter expression | Write | group\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `xray:CreateSamplingRule` | Grants permission to create a rule to control sampling behavior for instrumented applications | Write | sampling-rule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `xray:DeleteGroup` | Grants permission to delete a group resource | Write | group\* | `aws:ResourceTag/${TagKey}` |
| `xray:DeleteResourcePolicy` | Grants permission to delete resource policies | Write | not listed | `xray:ResourcePolicyName` |
| `xray:DeleteSamplingRule` | Grants permission to delete a sampling rule | Write | sampling-rule\* | `aws:ResourceTag/${TagKey}` |
| `xray:GetEncryptionConfig` | Grants permission to retrieve the current encryption configuration for X-Ray data | Read | not listed | not listed |
| `xray:GetGroup` | Grants permission to retrieve group resource details | Read | group\* | `aws:ResourceTag/${TagKey}` |
| `xray:GetGroups` | Grants permission to retrieve all active group details | Read | not listed | not listed |
| `xray:GetIndexingRules` | Grants permission to retrieve all indexing rules. Indexing rules are used to determine the server-side sampling rate for spans ingested through the CloudWatchLogs destination and indexed by X-Ray | Read | not listed | not listed |
| `xray:GetInsight` | Grants permission to retrieve the details of a specific insight | Read | not listed | not listed |
| `xray:GetInsightEvents` | Grants permission to retrieve the events of a specific insight | Read | not listed | not listed |
| `xray:GetInsightImpactGraph` | Grants permission to retrieve the part of the service graph which is impacted for a specific insight | Read | not listed | not listed |
| `xray:GetInsightSummaries` | Grants permission to retrieve the summary of all insights for a group and time range with optional filters | Read | not listed | not listed |
| `xray:GetRetrievedTracesGraph` | Grants permission to retrieve a service graph for traces based on the specified RetrievalToken from the Transaction Search CloudWatch log group | Read | not listed | not listed |
| `xray:GetSamplingRules` | Grants permission to retrieve all sampling rules | Read | not listed | not listed |
| `xray:GetSamplingStatisticSummaries` | Grants permission to retrieve information about recent sampling results for all sampling rules | Read | not listed | not listed |
| `xray:GetSamplingTargets` | Grants permission to request a sampling quota for rules that the service is using to sample requests | Read | not listed | not listed |
| `xray:GetServiceGraph` | Grants permission to retrieve a document that describes services that process incoming requests, and downstream services that they call as a result | Read | not listed | not listed |
| `xray:GetTimeSeriesServiceStatistics` | Grants permission to retrieve an aggregation of service statistics defined by a specific time range bucketed into time intervals | Read | not listed | not listed |
| `xray:GetTraceGraph` | Grants permission to retrieve a service graph for one or more specific trace IDs | Read | not listed | not listed |
| `xray:GetTraceSegmentDestination` | Grants permission to retrieve the current destination of data sent to PutTraceSegments and OpenTelemetry API | Read | not listed | not listed |
| `xray:GetTraceSummaries` | Grants permission to retrieve IDs and metadata for traces available for a specified time frame using an optional filter. To get the full traces, pass the trace IDs to BatchGetTraces | Read | not listed | not listed |
| `xray:ListResourcePolicies` | Grants permission to list resource policies | List | not listed | not listed |
| `xray:ListRetrievedTraces` | Grants permission to retrieve a list of traces for a given RetrievalToken from the Transaction Search CloudWatch log group | List | not listed | not listed |
| `xray:ListTagsForResource` | Grants permission to list tags for an X-Ray resource | List | group, sampling-rule | `aws:ResourceTag/${TagKey}` |
| `xray:PutEncryptionConfig` | Grants permission to update the encryption configuration for X-Ray data | Permissions management, Write | not listed | not listed |
| `xray:PutResourcePolicy` | Grants permission to create or update resource policies | Write | not listed | `xray:ResourcePolicyName` |
| `xray:PutSpans` | Grants permission to upload OpenTelemetry spans to AWS X-Ray | Write | not listed | `logs:LogGeneratingResourceArns` |
| `xray:PutTelemetryRecords` | Grants permission to send AWS X-Ray daemon telemetry to the service | Write | not listed | not listed |
| `xray:PutTraceSegments` | Grants permission to upload segment documents to AWS X-Ray. The X-Ray SDK generates segment documents and sends them to the X-Ray daemon, which uploads them in batches | Write | not listed | `logs:LogGeneratingResourceArns` |
| `xray:StartTraceRetrieval` | Grants permission to initiate a trace retrieval process using the specified time range and for the given trace IDs on the Transaction Search CloudWatch log group | Read | not listed | not listed |
| `xray:TagResource` | Grants permission to add tags to an X-Ray resource | Tagging, Write | group, sampling-rule | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `xray:UntagResource` | Grants permission to remove tags from an X-Ray resource | Tagging, Write | group, sampling-rule | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `xray:UpdateGroup` | Grants permission to update a group resource | Write | group\* | `aws:ResourceTag/${TagKey}` |
| `xray:UpdateIndexingRule` | Grants permission to modify an indexing rule's configuration | Write | not listed | not listed |
| `xray:UpdateSamplingRule` | Grants permission to modify a sampling rule's configuration | Write | sampling-rule\* | `aws:ResourceTag/${TagKey}` |
| `xray:UpdateTraceSegmentDestination` | Grants permission to modify the destination of data sent to PutTraceSegments and OpenTelemetry API | Write | not listed | `xray:TraceSegmentDestination` |
| `xray:BatchGetTraceSummaryById` | Grants permission to retrieve metadata for a list of traces specified by ID | Read | not listed | not listed |
| `xray:CallWithBearerToken` | Grants permission to authenticate requests to AWS X-Ray using a bearer token | Write | not listed | not listed |
| `xray:GetDistinctTraceGraphs` | Grants permission to retrieve distinct service graphs for one or more specific trace IDs | Read | not listed | not listed |
| `xray:Link` | Grants permission to share X-Ray resources with a monitoring account | Write | not listed | not listed |
| `xray:PutSpansForIndexing` | Grants permission to upload spans to AWS X-Ray to be indexed | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `group` | `arn:${Partition}:xray:${Region}:${Account}:group/${GroupName}/${Id}` | `aws:ResourceTag/${TagKey}` |
| `sampling-rule` | `arn:${Partition}:xray:${Region}:${Account}:sampling-rule/${SamplingRuleName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `logs:LogGeneratingResourceArns` | Filters access by LogGeneratingResourceArn in the request | ArrayOfARN |
| `xray:ResourcePolicyName` | Filters access by PolicyName in the request | String |
| `xray:TraceSegmentDestination` | Filters access by TraceSegmentDestination type in the request | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `BatchGetTraces` | not listed | `xray:BatchGetTraces` |
| `CancelTraceRetrieval` | not listed | `xray:CancelTraceRetrieval` |
| `CreateGroup` | not listed | `xray:CreateGroup`, `xray:TagResource` |
| `CreateSamplingRule` | not listed | `xray:CreateSamplingRule`, `xray:TagResource` |
| `DeleteGroup` | not listed | `xray:DeleteGroup` |
| `DeleteResourcePolicy` | not listed | `xray:DeleteResourcePolicy` |
| `DeleteSamplingRule` | not listed | `xray:DeleteSamplingRule` |
| `GetEncryptionConfig` | not listed | `xray:GetEncryptionConfig` |
| `GetGroup` | not listed | `xray:GetGroup` |
| `GetGroups` | not listed | `xray:GetGroups` |
| `GetIndexingRules` | not listed | `xray:GetIndexingRules` |
| `GetInsight` | not listed | `xray:GetInsight` |
| `GetInsightEvents` | not listed | `xray:GetInsightEvents` |
| `GetInsightImpactGraph` | not listed | `xray:GetInsightImpactGraph` |
| `GetInsightSummaries` | not listed | `xray:GetInsightSummaries` |
| `GetRetrievedTracesGraph` | not listed | `xray:GetRetrievedTracesGraph` |
| `GetSamplingRules` | not listed | `xray:GetSamplingRules` |
| `GetSamplingStatisticSummaries` | not listed | `xray:GetSamplingStatisticSummaries` |
| `GetSamplingTargets` | not listed | `xray:GetSamplingTargets` |
| `GetServiceGraph` | not listed | `xray:GetServiceGraph` |
| `GetTimeSeriesServiceStatistics` | not listed | `xray:GetTimeSeriesServiceStatistics` |
| `GetTraceGraph` | not listed | `xray:GetTraceGraph` |
| `GetTraceSegmentDestination` | not listed | `xray:GetTraceSegmentDestination` |
| `GetTraceSummaries` | not listed | `xray:GetTraceSummaries` |
| `ListResourcePolicies` | not listed | `xray:ListResourcePolicies` |
| `ListRetrievedTraces` | not listed | `xray:ListRetrievedTraces` |
| `ListTagsForResource` | not listed | `xray:ListTagsForResource` |
| `PutEncryptionConfig` | not listed | `xray:PutEncryptionConfig` |
| `PutResourcePolicy` | not listed | `xray:PutResourcePolicy` |
| `PutTelemetryRecords` | not listed | `xray:PutTelemetryRecords` |
| `PutTraceSegments` | not listed | `xray:PutTraceSegments` |
| `StartTraceRetrieval` | not listed | `xray:StartTraceRetrieval` |
| `TagResource` | not listed | `xray:TagResource` |
| `UntagResource` | not listed | `xray:UntagResource` |
| `UpdateGroup` | not listed | `xray:UpdateGroup` |
| `UpdateIndexingRule` | not listed | `xray:UpdateIndexingRule` |
| `UpdateSamplingRule` | not listed | `xray:UpdateSamplingRule` |
| `UpdateTraceSegmentDestination` | not listed | `xray:UpdateTraceSegmentDestination` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_xray.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/xray/latest/devguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/xray/latest/devguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
