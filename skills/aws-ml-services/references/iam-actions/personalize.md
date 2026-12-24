---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_personalize.html
---

# Amazon Personalize IAM actions, resources and condition keys (`personalize`)

## Signature / Usage

Use `personalize:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `personalize` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/personalize/latest/dg/service-role-managed.html (lines 56-67 of its Markdown twin https://docs.aws.amazon.com/personalize/latest/dg/service-role-managed.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 3 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "personalize:GetPersonalizedRanking"
            ],
            "Resource": "arn:aws:personalize:us-east-1:111122223333:campaign/YourResourceId"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `personalize:CreateBatchInferenceJob` | Grants permission to create a batch inference job | Write | batchInferenceJob\*, solution\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `personalize:CreateBatchSegmentJob` | Grants permission to create a batch segment job | Write | batchSegmentJob\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `personalize:CreateCampaign` | Grants permission to create a campaign | Write | campaign\*, solution\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `personalize:CreateDataDeletionJob` | Grants permission to create a data deletion job | Write | dataDeletionJob\*, datasetGroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `personalize:CreateDataInsightsJob` | Grants permission to create a data insights job | Write | dataInsightsJob\* | not listed |
| `personalize:CreateDataset` | Grants permission to create a dataset | Write | dataset\*, datasetGroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `personalize:CreateDatasetExportJob` | Grants permission to create a dataset export job | Write | dataset\*, datasetExportJob\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `personalize:CreateDatasetGroup` | Grants permission to create a dataset group | Write | datasetGroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `personalize:CreateDatasetImportJob` | Grants permission to create a dataset import job | Write | dataset\*, datasetImportJob\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `personalize:CreateEventTracker` | Grants permission to create an event tracker | Write | datasetGroup\*, eventTracker\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `personalize:CreateFilter` | Grants permission to create a filter | Write | datasetGroup\*, filter\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `personalize:CreateMetricAttribution` | Grants permission to create a metric attribution | Write | datasetGroup\*, metricAttribution\* | `aws:ResourceTag/${TagKey}` |
| `personalize:CreateRecommender` | Grants permission to create a recommender | Write | datasetGroup\*, recommender\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `personalize:CreateSchema` | Grants permission to create a schema | Write | schema\* | not listed |
| `personalize:CreateSolution` | Grants permission to create a solution | Write | datasetGroup\*, solution\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `personalize:CreateSolutionVersion` | Grants permission to create a solution version | Write | solution\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `personalize:DeleteCampaign` | Grants permission to delete a campaign | Write | campaign\* | `aws:ResourceTag/${TagKey}` |
| `personalize:DeleteDataset` | Grants permission to delete a dataset | Write | dataset\* | `aws:ResourceTag/${TagKey}` |
| `personalize:DeleteDatasetGroup` | Grants permission to delete a dataset group | Write | datasetGroup\* | `aws:ResourceTag/${TagKey}` |
| `personalize:DeleteEventTracker` | Grants permission to delete an event tracker | Write | eventTracker\* | `aws:ResourceTag/${TagKey}` |
| `personalize:DeleteFilter` | Grants permission to delete a filter | Write | filter\* | `aws:ResourceTag/${TagKey}` |
| `personalize:DeleteMetricAttribution` | Grants permission to delete a metric attribution | Write | metricAttribution\* | not listed |
| `personalize:DeleteRecommender` | Grants permission to delete a recommender | Write | recommender\* | `aws:ResourceTag/${TagKey}` |
| `personalize:DeleteSchema` | Grants permission to delete a schema | Write | schema\* | not listed |
| `personalize:DeleteSolution` | Grants permission to delete a solution including all versions of the solution | Write | solution\* | `aws:ResourceTag/${TagKey}` |
| `personalize:DescribeAlgorithm` | Grants permission to describe an algorithm | Read | algorithm\* | not listed |
| `personalize:DescribeBatchInferenceJob` | Grants permission to describe a batch inference job | Read | batchInferenceJob\* | `aws:ResourceTag/${TagKey}` |
| `personalize:DescribeBatchSegmentJob` | Grants permission to describe a batch segment job | Read | batchSegmentJob\* | `aws:ResourceTag/${TagKey}` |
| `personalize:DescribeCampaign` | Grants permission to describe a campaign | Read | campaign\* | `aws:ResourceTag/${TagKey}` |
| `personalize:DescribeDataDeletionJob` | Grants permission to describe a data deletion job | Read | dataDeletionJob\* | `aws:ResourceTag/${TagKey}` |
| `personalize:DescribeDataInsightsJob` | Grants permission to describe a data insights job | Read | dataInsightsJob\* | not listed |
| `personalize:DescribeDataset` | Grants permission to describe a dataset | Read | dataset\* | `aws:ResourceTag/${TagKey}` |
| `personalize:DescribeDatasetExportJob` | Grants permission to describe a dataset export job | Read | datasetExportJob\* | `aws:ResourceTag/${TagKey}` |
| `personalize:DescribeDatasetGroup` | Grants permission to describe a dataset group | Read | datasetGroup\* | `aws:ResourceTag/${TagKey}` |
| `personalize:DescribeDatasetImportJob` | Grants permission to describe a dataset import job | Read | datasetImportJob\* | `aws:ResourceTag/${TagKey}` |
| `personalize:DescribeEventTracker` | Grants permission to describe an event tracker | Read | eventTracker\* | `aws:ResourceTag/${TagKey}` |
| `personalize:DescribeFeatureTransformation` | Grants permission to describe a feature transformation | Read | featureTransformation\* | not listed |
| `personalize:DescribeFilter` | Grants permission to describe a filter | Read | filter\* | `aws:ResourceTag/${TagKey}` |
| `personalize:DescribeMetricAttribution` | Grants permission to describe a metric attribution | Read | metricAttribution\* | not listed |
| `personalize:DescribeRecipe` | Grants permission to describe a recipe | Read | recipe\* | not listed |
| `personalize:DescribeRecommender` | Grants permission to describe a recommender | Read | recommender\* | `aws:ResourceTag/${TagKey}` |
| `personalize:DescribeSchema` | Grants permission to describe a schema | Read | schema\* | not listed |
| `personalize:DescribeSolution` | Grants permission to describe a solution | Read | solution\* | `aws:ResourceTag/${TagKey}` |
| `personalize:DescribeSolutionVersion` | Grants permission to describe a version of a solution | Read | solution\* | `aws:ResourceTag/${TagKey}` |
| `personalize:GetActionRecommendations` | Grants permission to get a list of recommended actions | Read | campaign\* | `aws:ResourceTag/${TagKey}` |
| `personalize:GetDataInsights` | Grants permission to get data insights from a data insights job | Read | dataInsightsJob\* | not listed |
| `personalize:GetPersonalizedRanking` | Grants permission to get a re-ranked list of recommendations | Read | campaign\* | `aws:ResourceTag/${TagKey}` |
| `personalize:GetRecommendations` | Grants permission to get a list of recommendations from a campaign | Read | campaign\* | `aws:ResourceTag/${TagKey}` |
| `personalize:GetSolutionMetrics` | Grants permission to get metrics for a solution version | Read | solution\* | `aws:ResourceTag/${TagKey}` |
| `personalize:ListBatchInferenceJobs` | Grants permission to list batch inference jobs | List | not listed | not listed |
| `personalize:ListBatchSegmentJobs` | Grants permission to list batch segment jobs | List | not listed | not listed |
| `personalize:ListCampaigns` | Grants permission to list campaigns | List | not listed | not listed |
| `personalize:ListDataDeletionJobs` | Grants permission to list data deletion jobs | List | not listed | not listed |
| `personalize:ListDataInsightsJobs` | Grants permission to list data insights jobs | List | not listed | not listed |
| `personalize:ListDatasetExportJobs` | Grants permission to list dataset export jobs | List | not listed | not listed |
| `personalize:ListDatasetGroups` | Grants permission to list dataset groups | List | not listed | not listed |
| `personalize:ListDatasetImportJobs` | Grants permission to list dataset import jobs | List | not listed | not listed |
| `personalize:ListDatasets` | Grants permission to list datasets | List | not listed | not listed |
| `personalize:ListEventTrackers` | Grants permission to list event trackers | List | not listed | not listed |
| `personalize:ListFilters` | Grants permission to list filters | List | not listed | not listed |
| `personalize:ListMetricAttributionMetrics` | Grants permission to list metric attribution metrics | List | not listed | not listed |
| `personalize:ListMetricAttributions` | Grants permission to list metric attributions | List | not listed | not listed |
| `personalize:ListRecipes` | Grants permission to list recipes | List | not listed | not listed |
| `personalize:ListRecommenders` | Grants permission to list recommenders | List | not listed | not listed |
| `personalize:ListSchemas` | Grants permission to list schemas | List | not listed | not listed |
| `personalize:ListSolutionVersions` | Grants permission to list versions of a solution | List | not listed | not listed |
| `personalize:ListSolutions` | Grants permission to list solutions | List | not listed | not listed |
| `personalize:ListTagsForResource` | Grants permission to list tags for a resource | List | batchInferenceJob, batchSegmentJob, campaign, dataDeletionJob, dataset, datasetExportJob, datasetGroup, datasetImportJob, eventTracker, filter, recommender, solution | `aws:ResourceTag/${TagKey}` |
| `personalize:PutActionInteractions` | Grants permission to put real time action interaction data | Write | not listed | not listed |
| `personalize:PutActions` | Grants permission to ingest Actions data | Write | dataset\* | `aws:ResourceTag/${TagKey}` |
| `personalize:PutEvents` | Grants permission to put real time event data | Write | not listed | not listed |
| `personalize:PutItems` | Grants permission to ingest Items data | Write | dataset\* | `aws:ResourceTag/${TagKey}` |
| `personalize:PutUsers` | Grants permission to ingest Users data | Write | dataset\* | `aws:ResourceTag/${TagKey}` |
| `personalize:StartRecommender` | Grants permission to start a recommender | Write | recommender\* | `aws:ResourceTag/${TagKey}` |
| `personalize:StopRecommender` | Grants permission to stop a recommender | Write | recommender\* | `aws:ResourceTag/${TagKey}` |
| `personalize:StopSolutionVersionCreation` | Grants permission to stop a solution version creation | Write | solution\* | `aws:ResourceTag/${TagKey}` |
| `personalize:TagResource` | Grants permission to tag a resource | Tagging, Write | batchInferenceJob, batchSegmentJob, campaign, dataDeletionJob, dataset, datasetExportJob, datasetGroup, datasetImportJob, eventTracker, filter, recommender, solution | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `personalize:UntagResource` | Grants permission to untag a resource | Tagging, Write | batchInferenceJob, batchSegmentJob, campaign, dataDeletionJob, dataset, datasetExportJob, datasetGroup, datasetImportJob, eventTracker, filter, recommender, solution | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `personalize:UpdateCampaign` | Grants permission to update a campaign | Write | campaign\* | `aws:ResourceTag/${TagKey}` |
| `personalize:UpdateDataset` | Grants permission to update a dataset | Write | dataset\* | `aws:ResourceTag/${TagKey}` |
| `personalize:UpdateMetricAttribution` | Grants permission to update a metric attribution | Write | metricAttribution\* | not listed |
| `personalize:UpdateRecommender` | Grants permission to update a recommender | Write | recommender\* | `aws:ResourceTag/${TagKey}` |
| `personalize:UpdateSolution` | Grants permission to update a solution | Write | solution\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `algorithm` | `arn:${Partition}:personalize:::algorithm/${ResourceId}` | not listed |
| `batchInferenceJob` | `arn:${Partition}:personalize:${Region}:${Account}:batch-inference-job/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `batchSegmentJob` | `arn:${Partition}:personalize:${Region}:${Account}:batch-segment-job/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `campaign` | `arn:${Partition}:personalize:${Region}:${Account}:campaign/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `dataDeletionJob` | `arn:${Partition}:personalize:${Region}:${Account}:data-deletion-job/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `dataInsightsJob` | `arn:${Partition}:personalize:${Region}:${Account}:data-insights-job/${ResourceId}` | not listed |
| `dataset` | `arn:${Partition}:personalize:${Region}:${Account}:dataset/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `datasetExportJob` | `arn:${Partition}:personalize:${Region}:${Account}:dataset-export-job/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `datasetGroup` | `arn:${Partition}:personalize:${Region}:${Account}:dataset-group/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `datasetImportJob` | `arn:${Partition}:personalize:${Region}:${Account}:dataset-import-job/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `eventTracker` | `arn:${Partition}:personalize:${Region}:${Account}:event-tracker/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `featureTransformation` | `arn:${Partition}:personalize:::feature-transformation/${ResourceId}` | not listed |
| `filter` | `arn:${Partition}:personalize:${Region}:${Account}:filter/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `metricAttribution` | `arn:${Partition}:personalize:${Region}:${Account}:metric-attribution/${ResourceId}` | not listed |
| `recipe` | `arn:${Partition}:personalize:::recipe/${ResourceId}` | not listed |
| `recommender` | `arn:${Partition}:personalize:${Region}:${Account}:recommender/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `schema` | `arn:${Partition}:personalize:${Region}:${Account}:schema/${ResourceId}` | not listed |
| `solution` | `arn:${Partition}:personalize:${Region}:${Account}:solution/${ResourceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateBatchInferenceJob` | `personalize` | `personalize:CreateBatchInferenceJob`, `personalize:TagResource`, `iam:PassRole` |
| `CreateBatchSegmentJob` | `personalize` | `personalize:CreateBatchSegmentJob`, `personalize:TagResource`, `iam:PassRole` |
| `CreateCampaign` | `personalize` | `personalize:CreateCampaign`, `personalize:TagResource` |
| `CreateDataDeletionJob` | `personalize` | `personalize:CreateDataDeletionJob`, `personalize:TagResource`, `iam:PassRole` |
| `CreateDataset` | `personalize` | `personalize:CreateDataset`, `personalize:TagResource` |
| `CreateDatasetExportJob` | `personalize` | `personalize:CreateDatasetExportJob`, `personalize:TagResource`, `iam:PassRole` |
| `CreateDatasetGroup` | `personalize` | `personalize:CreateDatasetGroup`, `personalize:TagResource`, `iam:PassRole` |
| `CreateDatasetImportJob` | `personalize` | `personalize:CreateDatasetImportJob`, `personalize:TagResource`, `iam:PassRole` |
| `CreateEventTracker` | `personalize` | `personalize:CreateEventTracker`, `personalize:TagResource` |
| `CreateFilter` | `personalize` | `personalize:CreateFilter`, `personalize:TagResource` |
| `CreateMetricAttribution` | `personalize` | `personalize:CreateMetricAttribution`, `iam:PassRole` |
| `CreateRecommender` | `personalize` | `personalize:CreateRecommender`, `personalize:TagResource` |
| `CreateSchema` | `personalize` | `personalize:CreateSchema` |
| `CreateSolution` | `personalize` | `personalize:CreateSolution`, `personalize:TagResource` |
| `CreateSolutionVersion` | `personalize` | `personalize:CreateSolutionVersion`, `personalize:TagResource` |
| `DeleteCampaign` | `personalize` | `personalize:DeleteCampaign` |
| `DeleteDataset` | `personalize` | `personalize:DeleteDataset` |
| `DeleteDatasetGroup` | `personalize` | `personalize:DeleteDatasetGroup` |
| `DeleteEventTracker` | `personalize` | `personalize:DeleteEventTracker` |
| `DeleteFilter` | `personalize` | `personalize:DeleteFilter` |
| `DeleteMetricAttribution` | `personalize` | `personalize:DeleteMetricAttribution` |
| `DeleteRecommender` | `personalize` | `personalize:DeleteRecommender` |
| `DeleteSchema` | `personalize` | `personalize:DeleteSchema` |
| `DeleteSolution` | `personalize` | `personalize:DeleteSolution` |
| `DescribeAlgorithm` | `personalize` | `personalize:DescribeAlgorithm` |
| `DescribeBatchInferenceJob` | `personalize` | `personalize:DescribeBatchInferenceJob` |
| `DescribeBatchSegmentJob` | `personalize` | `personalize:DescribeBatchSegmentJob` |
| `DescribeCampaign` | `personalize` | `personalize:DescribeCampaign` |
| `DescribeDataDeletionJob` | `personalize` | `personalize:DescribeDataDeletionJob` |
| `DescribeDataset` | `personalize` | `personalize:DescribeDataset` |
| `DescribeDatasetExportJob` | `personalize` | `personalize:DescribeDatasetExportJob` |
| `DescribeDatasetGroup` | `personalize` | `personalize:DescribeDatasetGroup` |
| `DescribeDatasetImportJob` | `personalize` | `personalize:DescribeDatasetImportJob` |
| `DescribeEventTracker` | `personalize` | `personalize:DescribeEventTracker` |
| `DescribeFeatureTransformation` | `personalize` | `personalize:DescribeFeatureTransformation` |
| `DescribeFilter` | `personalize` | `personalize:DescribeFilter` |
| `DescribeMetricAttribution` | `personalize` | `personalize:DescribeMetricAttribution` |
| `DescribeRecipe` | `personalize` | `personalize:DescribeRecipe` |
| `DescribeRecommender` | `personalize` | `personalize:DescribeRecommender` |
| `DescribeSchema` | `personalize` | `personalize:DescribeSchema` |
| `DescribeSolution` | `personalize` | `personalize:DescribeSolution` |
| `DescribeSolutionVersion` | `personalize` | `personalize:DescribeSolutionVersion` |
| `GetSolutionMetrics` | `personalize` | `personalize:GetSolutionMetrics` |
| `ListBatchInferenceJobs` | `personalize` | `personalize:ListBatchInferenceJobs` |
| `ListBatchSegmentJobs` | `personalize` | `personalize:ListBatchSegmentJobs` |
| `ListCampaigns` | `personalize` | `personalize:ListCampaigns` |
| `ListDataDeletionJobs` | `personalize` | `personalize:ListDataDeletionJobs` |
| `ListDatasetExportJobs` | `personalize` | `personalize:ListDatasetExportJobs` |
| `ListDatasetGroups` | `personalize` | `personalize:ListDatasetGroups` |
| `ListDatasetImportJobs` | `personalize` | `personalize:ListDatasetImportJobs` |
| `ListDatasets` | `personalize` | `personalize:ListDatasets` |
| `ListEventTrackers` | `personalize` | `personalize:ListEventTrackers` |
| `ListFilters` | `personalize` | `personalize:ListFilters` |
| `ListMetricAttributionMetrics` | `personalize` | `personalize:ListMetricAttributionMetrics` |
| `ListMetricAttributions` | `personalize` | `personalize:ListMetricAttributions` |
| `ListRecipes` | `personalize` | `personalize:ListRecipes` |
| `ListRecommenders` | `personalize` | `personalize:ListRecommenders` |
| `ListSchemas` | `personalize` | `personalize:ListSchemas` |
| `ListSolutionVersions` | `personalize` | `personalize:ListSolutionVersions` |
| `ListSolutions` | `personalize` | `personalize:ListSolutions` |
| `ListTagsForResource` | `personalize` | `personalize:ListTagsForResource` |
| `StartRecommender` | `personalize` | `personalize:StartRecommender` |
| `StopRecommender` | `personalize` | `personalize:StopRecommender` |
| `StopSolutionVersionCreation` | `personalize` | `personalize:StopSolutionVersionCreation` |
| `TagResource` | `personalize` | `personalize:TagResource` |
| `UntagResource` | `personalize` | `personalize:UntagResource` |
| `UpdateCampaign` | `personalize` | `personalize:UpdateCampaign` |
| `UpdateDataset` | `personalize` | `personalize:UpdateDataset` |
| `UpdateMetricAttribution` | `personalize` | `personalize:UpdateMetricAttribution`, `iam:PassRole` |
| `UpdateRecommender` | `personalize` | `personalize:UpdateRecommender` |
| `UpdateSolution` | `personalize` | `personalize:UpdateSolution` |
| `PutActionInteractions` | `personalize-events` | `personalize:PutActionInteractions` |
| `PutActions` | `personalize-events` | `personalize:PutActions` |
| `PutEvents` | `personalize-events` | `personalize:PutEvents` |
| `PutItems` | `personalize-events` | `personalize:PutItems` |
| `PutUsers` | `personalize-events` | `personalize:PutUsers` |
| `GetActionRecommendations` | `personalize-runtime` | `personalize:GetActionRecommendations` |
| `GetPersonalizedRanking` | `personalize-runtime` | `personalize:GetPersonalizedRanking` |
| `GetRecommendations` | `personalize-runtime` | `personalize:GetRecommendations` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_personalize.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/personalize/latest/dg/service-role-managed.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/personalize/latest/dg/service-role-managed.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 56-67 the Markdown twin wraps 3 placeholder values of the policy example in double curly braces (for example `{{us-east-1}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
