---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_dataexchange.html
---

# AWS Data Exchange IAM actions, resources and condition keys (`dataexchange`)

## Signature / Usage

Use `dataexchange:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `dataexchange` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/data-exchange/latest/userguide/add-data-sets.html (lines 44-61 of its Markdown twin https://docs.aws.amazon.com/data-exchange/latest/userguide/add-data-sets.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
   {
     "Version":"2012-10-17",
     "Statement": [
       {
         "Effect": "Allow",
         "Action": [
           "aws-marketplace:CancelChangeSet",
           "aws-marketplace:ListChangeSets",
           "aws-marketplace:DescribeEntity",
           "aws-marketplace:StartChangeSet",
           "aws-marketplace:ListEntities",
           "aws-marketplace:DescribeChangeSet",
           "dataexchange:PublishDataSet"
         ],
         "Resource": "*"
       }
     ]
   }
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `dataexchange:AcceptDataGrant` | Grants permission to accept a data grant | Write | data-grants\* | `aws:ResourceTag/${TagKey}` |
| `dataexchange:CancelJob` | Grants permission to cancel a job | Write | jobs\* | `dataexchange:JobType` |
| `dataexchange:CreateDataGrant` | Grants permission to create a data grant | Write | data-grants\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `dataexchange:CreateDataSet` | Grants permission to create a data set | Write | data-sets\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `dataexchange:CreateEventAction` | Grants permission to create an event action | Write | event-actions\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `dataexchange:CreateJob` | Grants permission to create a job to import or export assets | Write | jobs\* | `dataexchange:JobType` |
| `dataexchange:CreateRevision` | Grants permission to create a revision | Write | data-sets\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `dataexchange:DeleteAsset` | Grants permission to delete an asset | Write | assets\* | `aws:ResourceTag/${TagKey}` |
| `dataexchange:DeleteDataGrant` | Grants permission to delete a data grant | Write | data-grants\* | `aws:ResourceTag/${TagKey}` |
| `dataexchange:DeleteDataSet` | Grants permission to delete a data set | Write | data-sets\*, entitled-data-sets\* | `aws:ResourceTag/${TagKey}` |
| `dataexchange:DeleteEventAction` | Grants permission to delete an event action | Write | event-actions\* | `aws:ResourceTag/${TagKey}` |
| `dataexchange:DeleteRevision` | Grants permission to delete a revision | Write | revisions\* | `aws:ResourceTag/${TagKey}` |
| `dataexchange:GetAsset` | Grants permission to get information about an asset and to export it (for example, in a Job) | Read | assets\*, entitled-assets\* | `aws:ResourceTag/${TagKey}` |
| `dataexchange:GetDataGrant` | Grants permission to get a data grant | Read | data-grants\* | `aws:ResourceTag/${TagKey}` |
| `dataexchange:GetDataSet` | Grants permission to get information about a data set | Read | data-sets\*, entitled-data-sets\* | `aws:ResourceTag/${TagKey}` |
| `dataexchange:GetEventAction` | Grants permission to get an event action | Read | event-actions\* | `aws:ResourceTag/${TagKey}` |
| `dataexchange:GetJob` | Grants permission to get information about a job | Read | jobs\* | `dataexchange:JobType` |
| `dataexchange:GetReceivedDataGrant` | Grants permission to get a received data grant | Read | data-grants\* | `aws:ResourceTag/${TagKey}` |
| `dataexchange:GetRevision` | Grants permission to get information about a revision | Read | entitled-revisions\*, revisions\* | `aws:ResourceTag/${TagKey}` |
| `dataexchange:ListDataGrants` | Grants permission to list data grants for the account | List | not listed | not listed |
| `dataexchange:ListDataSetRevisions` | Grants permission to list the revisions of a data set | List | data-sets\*, entitled-data-sets\* | `aws:ResourceTag/${TagKey}` |
| `dataexchange:ListDataSets` | Grants permission to list data sets for the account | List | not listed | not listed |
| `dataexchange:ListEventActions` | Grants permission to list event actions for the account | List | not listed | not listed |
| `dataexchange:ListJobs` | Grants permission to list jobs for the account | List | not listed | not listed |
| `dataexchange:ListReceivedDataGrants` | Grants permission to list received data grants for the account | List | not listed | not listed |
| `dataexchange:ListRevisionAssets` | Grants permission to get list the assets of a revision | List | entitled-revisions\*, revisions\* | `aws:ResourceTag/${TagKey}` |
| `dataexchange:ListTagsForResource` | Grants permission to list the tags that you associated with the specified resource | List | assets, data-grants, data-sets, event-actions, revisions | `aws:ResourceTag/${TagKey}` |
| `dataexchange:RevokeRevision` | Grants permission to revoke subscriber access to a revision | Write | revisions\* | `aws:ResourceTag/${TagKey}` |
| `dataexchange:SendApiAsset` | Grants permission to send a request to an API asset | Write | assets\*, entitled-assets\* | `aws:ResourceTag/${TagKey}` |
| `dataexchange:SendDataSetNotification` | Grants permission to send a notification to subscribers of a data set | Write | data-sets\* | `aws:ResourceTag/${TagKey}` |
| `dataexchange:StartJob` | Grants permission to start a job | Write | jobs\* | `dataexchange:JobType` |
| `dataexchange:TagResource` | Grants permission to add one or more tags to a specified resource | Tagging, Write | assets, data-grants, data-sets, event-actions, revisions | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `dataexchange:UntagResource` | Grants permission to remove one or more tags from a specified resource | Tagging, Write | assets, data-grants, data-sets, event-actions, revisions | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `dataexchange:UpdateAsset` | Grants permission to get update information about an asset | Write | assets\* | `aws:ResourceTag/${TagKey}` |
| `dataexchange:UpdateDataSet` | Grants permission to update information about a data set | Write | data-sets\* | `aws:ResourceTag/${TagKey}` |
| `dataexchange:UpdateEventAction` | Grants permission to update information for an event action | Write | event-actions\* | `aws:ResourceTag/${TagKey}` |
| `dataexchange:UpdateRevision` | Grants permission to update information about a revision | Write | revisions\* | `aws:ResourceTag/${TagKey}` |
| `dataexchange:CreateAsset` | Grants permission to create an asset (for example, in a Job) | Write | revisions\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `dataexchange:PublishDataSet` | Grants permission to publish a data set to a product | Write | data-sets\* | `aws:ResourceTag/${TagKey}` |
| `dataexchange:PublishToDataGrant` | Grants permission to publish a data set to a data grant | Write | data-sets\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `assets` | `arn:${Partition}:dataexchange:${Region}:${Account}:data-sets/${DataSetId}/revisions/${RevisionId}/assets/${AssetId}` | `aws:ResourceTag/${TagKey}` |
| `data-grants` | `arn:${Partition}:dataexchange:${Region}:${Account}:data-grants/${DataGrantId}` | `aws:ResourceTag/${TagKey}` |
| `data-sets` | `arn:${Partition}:dataexchange:${Region}:${Account}:data-sets/${DataSetId}` | `aws:ResourceTag/${TagKey}` |
| `entitled-assets` | `arn:${Partition}:dataexchange:${Region}::data-sets/${DataSetId}/revisions/${RevisionId}/assets/${AssetId}` | not listed |
| `entitled-data-sets` | `arn:${Partition}:dataexchange:${Region}::data-sets/${DataSetId}` | not listed |
| `entitled-revisions` | `arn:${Partition}:dataexchange:${Region}::data-sets/${DataSetId}/revisions/${RevisionId}` | not listed |
| `event-actions` | `arn:${Partition}:dataexchange:${Region}:${Account}:event-actions/${EventActionId}` | `aws:ResourceTag/${TagKey}` |
| `jobs` | `arn:${Partition}:dataexchange:${Region}:${Account}:jobs/${JobId}` | `dataexchange:JobType` |
| `revisions` | `arn:${Partition}:dataexchange:${Region}:${Account}:data-sets/${DataSetId}/revisions/${RevisionId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the allowed set of values for each of the mandatory tags in the create request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tag value associated with the resource | String |
| `aws:TagKeys` | Filters access by the presence of mandatory tags in the create request | ArrayOfString |
| `dataexchange:JobType` | Filters access by the specified job type | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AcceptDataGrant` | not listed | `dataexchange:AcceptDataGrant`, `aws-marketplace:Subscribe` |
| `CancelJob` | not listed | `dataexchange:CancelJob` |
| `CreateDataGrant` | not listed | `dataexchange:CreateDataGrant`, `dataexchange:CreateJob`, `dataexchange:PublishDataSet`, `dataexchange:PublishToDataGrant`, `dataexchange:StartJob`, `dataexchange:TagResource` |
| `CreateDataSet` | not listed | `dataexchange:CreateDataSet`, `dataexchange:TagResource` |
| `CreateEventAction` | not listed | `dataexchange:CreateEventAction`, `dataexchange:TagResource` |
| `CreateJob` | not listed | `dataexchange:CreateJob`, `iam:PassRole` |
| `CreateRevision` | not listed | `dataexchange:CreateRevision`, `dataexchange:TagResource` |
| `DeleteAsset` | not listed | `dataexchange:DeleteAsset` |
| `DeleteDataGrant` | not listed | `dataexchange:CreateJob`, `dataexchange:DeleteDataGrant`, `dataexchange:DeleteDataSet`, `dataexchange:StartJob` |
| `DeleteDataSet` | not listed | `dataexchange:DeleteDataSet` |
| `DeleteEventAction` | not listed | `dataexchange:DeleteEventAction` |
| `DeleteRevision` | not listed | `dataexchange:DeleteRevision` |
| `GetAsset` | not listed | `dataexchange:GetAsset` |
| `GetDataGrant` | not listed | `dataexchange:GetDataGrant`, `dataexchange:GetDataSet` |
| `GetDataSet` | not listed | `dataexchange:GetDataSet` |
| `GetEventAction` | not listed | `dataexchange:GetEventAction` |
| `GetJob` | not listed | `dataexchange:GetJob` |
| `GetReceivedDataGrant` | not listed | `dataexchange:GetDataSet`, `dataexchange:GetReceivedDataGrant` |
| `GetRevision` | not listed | `dataexchange:GetRevision` |
| `ListDataGrants` | not listed | `dataexchange:ListDataGrants`, `dataexchange:ListDataSets` |
| `ListDataSetRevisions` | not listed | `dataexchange:ListDataSetRevisions` |
| `ListDataSets` | not listed | `dataexchange:ListDataSets` |
| `ListEventActions` | not listed | `dataexchange:ListEventActions` |
| `ListJobs` | not listed | `dataexchange:ListJobs` |
| `ListReceivedDataGrants` | not listed | `dataexchange:ListDataSets`, `dataexchange:ListReceivedDataGrants` |
| `ListRevisionAssets` | not listed | `dataexchange:ListRevisionAssets` |
| `ListTagsForResource` | not listed | `dataexchange:ListTagsForResource` |
| `RevokeRevision` | not listed | `dataexchange:RevokeRevision` |
| `SendApiAsset` | not listed | `dataexchange:SendApiAsset` |
| `SendDataSetNotification` | not listed | `dataexchange:SendDataSetNotification` |
| `StartJob` | not listed | `dataexchange:CreateAsset`, `dataexchange:StartJob`, `dataexchange:TagResource` |
| `TagResource` | not listed | `dataexchange:TagResource` |
| `UntagResource` | not listed | `dataexchange:UntagResource` |
| `UpdateAsset` | not listed | `dataexchange:UpdateAsset` |
| `UpdateDataSet` | not listed | `dataexchange:UpdateDataSet` |
| `UpdateEventAction` | not listed | `dataexchange:UpdateEventAction` |
| `UpdateRevision` | not listed | `dataexchange:PublishDataSet`, `dataexchange:PublishToDataGrant`, `dataexchange:UpdateRevision` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_dataexchange.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/data-exchange/latest/userguide/add-data-sets.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/data-exchange/latest/userguide/add-data-sets.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
