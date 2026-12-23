---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_neptunedata.html
---

# Amazon Neptune IAM actions, resources and condition keys (`neptune-db`)

## Signature / Usage

Use `neptune-db:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `neptune-db` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/neptune/latest/userguide/iam-data-access-examples.html (lines 111-120 of its Markdown twin https://docs.aws.amazon.com/neptune/latest/userguide/iam-data-access-examples.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 3 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "neptune-db:ReadDataViaQuery",
      "Resource": "arn:aws:neptune-db:us-east-1:123456789012:cluster-ABCD1234EFGH5678IJKL90MNOP/*"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `neptune-db:CancelExportJob` | Grants permission to cancel an export job | Write | database\* | not listed |
| `neptune-db:CancelIndexRebuild` | Grants permission to cancel an index rebuild | Write | database\* | not listed |
| `neptune-db:CancelLoaderJob` | Grants permission to cancel a loader job | Write | database\* | not listed |
| `neptune-db:CancelMLDataProcessingJob` | Grants permission to cancel an ML data processing job | Write | database\* | not listed |
| `neptune-db:CancelMLModelTrainingJob` | Grants permission to cancel an ML model training job | Write | database\* | not listed |
| `neptune-db:CancelMLModelTransformJob` | Grants permission to cancel an ML model transform job | Write | database\* | not listed |
| `neptune-db:CancelQuery` | Grants permission to cancel a query | Write | database\* | not listed |
| `neptune-db:CreateMLEndpoint` | Grants permission to create an ML endpoint | Write | database\* | not listed |
| `neptune-db:DeleteDataViaQuery` | Grants permission to run delete data via query APIs on database | Write | database\* | `neptune-db:QueryLanguage` |
| `neptune-db:DeleteMLEndpoint` | Grants permission to delete an ML endpoint | Write | database\* | not listed |
| `neptune-db:DeleteStatistics` | Grants permission to delete all the statistics in the database | Write | database\* | not listed |
| `neptune-db:GetEngineStatus` | Grants permission to check the status of the Neptune engine | Read | database\* | not listed |
| `neptune-db:GetExportJobStatus` | Grants permission to check the status of an export job | Read | database\* | not listed |
| `neptune-db:GetGraphSummary` | Grants permission to get the graph summary from the database | Read | database\* | not listed |
| `neptune-db:GetIndexRebuildStatus` | Grants permission to check the status of an index rebuild | Read | database\* | not listed |
| `neptune-db:GetLoaderJobStatus` | Grants permission to check the status of a loader job | Read | database\* | not listed |
| `neptune-db:GetMLDataProcessingJobStatus` | Grants permission to check the status of an ML data processing job | Read | database\* | not listed |
| `neptune-db:GetMLEndpointStatus` | Grants permission to check the status of an ML endpoint | Read | database\* | not listed |
| `neptune-db:GetMLModelTrainingJobStatus` | Grants permission to check the status of an ML model training job | Read | database\* | not listed |
| `neptune-db:GetMLModelTransformJobStatus` | Grants permission to check the status of an ML model transform job | Read | database\* | not listed |
| `neptune-db:GetQueryStatus` | Grants permission to check the status of all active queries | Read | database\* | `neptune-db:QueryLanguage` |
| `neptune-db:GetStatisticsStatus` | Grants permission to check the status of statistics of the database | Read | database\* | not listed |
| `neptune-db:GetStorageInfo` | Grants permission to get a breakdown of storage usage | Read | database\* | not listed |
| `neptune-db:GetStreamRecords` | Grants permission to fetch stream records from Neptune | Read | database\* | `neptune-db:QueryLanguage` |
| `neptune-db:ListExportJobs` | Grants permission to list all the export jobs | List | database\* | not listed |
| `neptune-db:ListIndexRebuilds` | Grants permission to list all the index rebuilds | List | database\* | not listed |
| `neptune-db:ListLoaderJobs` | Grants permission to list all the loader jobs | List | database\* | not listed |
| `neptune-db:ListMLDataProcessingJobs` | Grants permission to list all the ML data processing jobs | List | database\* | not listed |
| `neptune-db:ListMLEndpoints` | Grants permission to list all the ML endpoints | List | database\* | not listed |
| `neptune-db:ListMLModelTrainingJobs` | Grants permission to list all the ML model training jobs | List | database\* | not listed |
| `neptune-db:ListMLModelTransformJobs` | Grants permission to list all the ML model transform jobs | List | database\* | not listed |
| `neptune-db:ManageStatistics` | Grants permission to manage statistics in the database | Write | database\* | not listed |
| `neptune-db:ReadDataViaQuery` | Grants permission to run read data via query APIs on database | Read | database\* | `neptune-db:QueryLanguage` |
| `neptune-db:ResetDatabase` | Grants permission to get the token needed for reset and resets the Neptune database | Write | database\* | not listed |
| `neptune-db:StartExportJob` | Grants permission to start an export job | Write | database\* | not listed |
| `neptune-db:StartIndexRebuild` | Grants permission to start an index rebuild | Write | database\* | not listed |
| `neptune-db:StartLoaderJob` | Grants permission to start a loader job | Write | database\* | not listed |
| `neptune-db:StartMLDataProcessingJob` | Grants permission to start an ML data processing job | Write | database\* | not listed |
| `neptune-db:StartMLModelTrainingJob` | Grants permission to start an ML model training job | Write | database\* | not listed |
| `neptune-db:StartMLModelTransformJob` | Grants permission to start an ML model transform job | Write | database\* | not listed |
| `neptune-db:WriteDataViaQuery` | Grants permission to run write data via query APIs on database | Write | database\* | `neptune-db:QueryLanguage` |
| `neptune-db:connect` | Grants permission to all data-access actions in engine versions prior to 1.2.0.0 | Write | database\* | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `database` | `arn:${Partition}:neptune-db:${Region}:${Account}:${ClusterResourceId}/*` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `neptune-db:QueryLanguage` | Filters access by graph model | String |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_neptunedata.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/neptune/latest/userguide/iam-data-access-examples.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/neptune/latest/userguide/iam-data-access-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 111-120 the Markdown twin wraps 3 placeholder values of the policy example in double curly braces (for example `{{us-east-1}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
