---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kendra.html
---

# Amazon Kendra IAM actions, resources and condition keys (`kendra`)

## Signature / Usage

Use `kendra:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `kendra` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/kendra/latest/dg/security_iam_id-based-policy-examples.html (lines 107-123 of its Markdown twin https://docs.aws.amazon.com/kendra/latest/dg/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{ 
    "Version":"2012-10-17",
    "Statement": [ 
        { 
            "Effect": "Allow", 
            "Action": [ 
                "kendra:Query" 
            ], 
            "Resource": "*", 
            "Condition": { 
                "StringEquals": { 
                    "aws:ResourceTag/department": "finance" 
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
| `kendra:AssociateEntitiesToExperience` | Grants permission to put principal mapping in index | Write | experience\*, index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:AssociatePersonasToEntities` | Defines the specific permissions of users or groups in your AWS SSO identity source with access to your Amazon Kendra experience | Write | experience\*, index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:BatchDeleteDocument` | Grants permission to batch delete document | Write | index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:BatchDeleteFeaturedResultsSet` | Grants permission to delete a featured results set | Write | featured-results-set\*, index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:BatchGetDocumentStatus` | Grants permission to do batch get document status | Read | index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:BatchPutDocument` | Grants permission to batch put document | Write | index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:ClearQuerySuggestions` | Grants permission to clear out the suggestions for a given index, generated so far | Write | index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:CreateAccessControlConfiguration` | Grants permission to create an access control configuration | Write | index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:CreateDataSource` | Grants permission to create a data source | Write | index\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kendra:CreateExperience` | Creates an Amazon Kendra experience such as a search application | Write | index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:CreateFaq` | Grants permission to create an Faq | Write | index\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kendra:CreateFeaturedResultsSet` | Grants permission to create a featured results set | Write | index\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kendra:CreateIndex` | Grants permission to create an Index | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `kendra:CreateQuerySuggestionsBlockList` | Grants permission to create a QuerySuggestions BlockList | Write | index\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kendra:CreateThesaurus` | Grants permission to create a Thesaurus | Write | index\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kendra:DeleteAccessControlConfiguration` | Grants permission to delete an access control configuration | Write | access-control-configuration\*, index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:DeleteDataSource` | Grants permission to delete a data source | Write | data-source\*, index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:DeleteExperience` | Deletes your Amazon Kendra experience such as a search application | Write | experience\*, index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:DeleteFaq` | Grants permission to delete an Faq | Write | faq\*, index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:DeleteIndex` | Grants permission to delete an Index | Write | index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:DeletePrincipalMapping` | Grants permission to delete principal mapping from index | Write | data-source, index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:DeleteQuerySuggestionsBlockList` | Grants permission to delete a QuerySuggestions BlockList | Write | index\*, query-suggestions-block-list\* | `aws:ResourceTag/${TagKey}` |
| `kendra:DeleteThesaurus` | Grants permission to delete a Thesaurus | Write | index\*, thesaurus\* | `aws:ResourceTag/${TagKey}` |
| `kendra:DescribeAccessControlConfiguration` | Grants permission to describe an access control configuration | Read | access-control-configuration\*, index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:DescribeDataSource` | Grants permission to describe a data source | Read | data-source\*, index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:DescribeExperience` | Gets information about your Amazon Kendra experience such as a search application | Read | experience\*, index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:DescribeFaq` | Grants permission to describe an Faq | Read | faq\*, index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:DescribeFeaturedResultsSet` | Grants permission to describe a featured results set | Read | featured-results-set\*, index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:DescribeIndex` | Grants permission to describe an Index | Read | index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:DescribePrincipalMapping` | Grants permission to describe principal mapping from index | Read | data-source, index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:DescribeQuerySuggestionsBlockList` | Grants permission to describe a QuerySuggestions BlockList | Read | index\*, query-suggestions-block-list\* | `aws:ResourceTag/${TagKey}` |
| `kendra:DescribeQuerySuggestionsConfig` | Grants permission to describe the query suggestions configuration for an index | Read | index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:DescribeThesaurus` | Grants permission to describe a Thesaurus | Read | index\*, thesaurus\* | `aws:ResourceTag/${TagKey}` |
| `kendra:DisassociateEntitiesFromExperience` | Prevents users or groups in your AWS SSO identity source from accessing your Amazon Kendra experience | Write | experience\*, index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:DisassociatePersonasFromEntities` | Removes the specific permissions of users or groups in your AWS SSO identity source with access to your Amazon Kendra experience | Write | experience\*, index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:GetQuerySuggestions` | Grants permission to get suggestions for a query prefix | Read | index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:GetSnapshots` | Retrieves search metrics data | Read | index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:ListAccessControlConfigurations` | Grants permission to list the access control configurations | List | index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:ListDataSourceSyncJobs` | Grants permission to get Data Source sync job history | List | data-source\*, index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:ListDataSources` | Grants permission to list the data sources | List | index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:ListEntityPersonas` | Lists specific permissions of users and groups with access to your Amazon Kendra experience | List | experience\*, index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:ListExperienceEntities` | Lists users or groups in your AWS SSO identity source that are granted access to your Amazon Kendra experience | List | experience\*, index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:ListExperiences` | Lists one or more Amazon Kendra experiences. You can create an Amazon Kendra experience such as a search application | List | index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:ListFaqs` | Grants permission to list the Faqs | List | index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:ListFeaturedResultsSets` | Grants permission to list the featured results sets | List | index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:ListGroupsOlderThanOrderingId` | Grants permission to list groups that are older than an ordering id | List | data-source, index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:ListIndices` | Grants permission to list the indexes | List | not listed | not listed |
| `kendra:ListQuerySuggestionsBlockLists` | Grants permission to list the QuerySuggestions BlockLists | List | index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:ListTagsForResource` | Grants permission to list tags for a resource | Read | data-source, faq, featured-results-set, index, query-suggestions-block-list, thesaurus | `aws:ResourceTag/${TagKey}` |
| `kendra:ListThesauri` | Grants permission to list the Thesauri | List | index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:PutPrincipalMapping` | Grants permission to put principal mapping in index | Write | data-source, index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:Query` | Grants permission to query documents and faqs | Read | index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:Retrieve` | Grants permission to retrieve relevant content from an index | Read | index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:StartDataSourceSyncJob` | Grants permission to start Data Source sync job | Write | data-source\*, index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:StopDataSourceSyncJob` | Grants permission to stop Data Source sync job | Write | data-source\*, index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:SubmitFeedback` | Grants permission to send feedback about a query results | Write | index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:TagResource` | Grants permission to tag a resource with given key value pairs | Tagging, Write | data-source, faq, featured-results-set, index, query-suggestions-block-list, thesaurus | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kendra:UntagResource` | Grants permission to remove the tag with the given key from a resource | Tagging, Write | data-source, faq, featured-results-set, index, query-suggestions-block-list, thesaurus | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `kendra:UpdateAccessControlConfiguration` | Grants permission to update an access control configuration | Write | access-control-configuration\*, index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:UpdateDataSource` | Grants permission to update a data source | Write | data-source\*, index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:UpdateExperience` | Updates your Amazon Kendra experience such as a search application | Write | index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:UpdateFeaturedResultsSet` | Grants permission to update a featured results set | Write | featured-results-set\*, index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:UpdateIndex` | Grants permission to update an Index | Write | index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:UpdateQuerySuggestionsBlockList` | Grants permission to update a QuerySuggestions BlockList | Write | index\*, query-suggestions-block-list\* | `aws:ResourceTag/${TagKey}` |
| `kendra:UpdateQuerySuggestionsConfig` | Grants permission to update the query suggestions configuration for an index | Write | index\* | `aws:ResourceTag/${TagKey}` |
| `kendra:UpdateThesaurus` | Grants permission to update a thesaurus | Write | index\*, thesaurus\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `access-control-configuration` | `arn:${Partition}:kendra:${Region}:${Account}:index/${IndexId}/access-control-configuration/${AccessControlConfigurationId}` | not listed |
| `data-source` | `arn:${Partition}:kendra:${Region}:${Account}:index/${IndexId}/data-source/${DataSourceId}` | `aws:ResourceTag/${TagKey}` |
| `experience` | `arn:${Partition}:kendra:${Region}:${Account}:index/${IndexId}/experience/${ExperienceId}` | not listed |
| `faq` | `arn:${Partition}:kendra:${Region}:${Account}:index/${IndexId}/faq/${FaqId}` | `aws:ResourceTag/${TagKey}` |
| `featured-results-set` | `arn:${Partition}:kendra:${Region}:${Account}:index/${IndexId}/featured-results-set/${FeaturedResultsSetId}` | `aws:ResourceTag/${TagKey}` |
| `index` | `arn:${Partition}:kendra:${Region}:${Account}:index/${IndexId}` | `aws:ResourceTag/${TagKey}` |
| `query-suggestions-block-list` | `arn:${Partition}:kendra:${Region}:${Account}:index/${IndexId}/query-suggestions-block-list/${QuerySuggestionsBlockListId}` | `aws:ResourceTag/${TagKey}` |
| `thesaurus` | `arn:${Partition}:kendra:${Region}:${Account}:index/${IndexId}/thesaurus/${ThesaurusId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateEntitiesToExperience` | not listed | `kendra:AssociateEntitiesToExperience` |
| `AssociatePersonasToEntities` | not listed | `kendra:AssociatePersonasToEntities` |
| `BatchDeleteDocument` | not listed | `kendra:BatchDeleteDocument` |
| `BatchDeleteFeaturedResultsSet` | not listed | `kendra:BatchDeleteFeaturedResultsSet` |
| `BatchGetDocumentStatus` | not listed | `kendra:BatchGetDocumentStatus` |
| `BatchPutDocument` | not listed | `kendra:BatchPutDocument`, `iam:PassRole` |
| `ClearQuerySuggestions` | not listed | `kendra:ClearQuerySuggestions` |
| `CreateAccessControlConfiguration` | not listed | `kendra:CreateAccessControlConfiguration` |
| `CreateDataSource` | not listed | `kendra:CreateDataSource`, `kendra:TagResource`, `iam:PassRole` |
| `CreateExperience` | not listed | `kendra:CreateExperience`, `iam:PassRole` |
| `CreateFaq` | not listed | `kendra:CreateFaq`, `kendra:TagResource`, `iam:PassRole` |
| `CreateFeaturedResultsSet` | not listed | `kendra:CreateFeaturedResultsSet`, `kendra:TagResource` |
| `CreateIndex` | not listed | `kendra:CreateIndex`, `kendra:TagResource`, `iam:PassRole` |
| `CreateQuerySuggestionsBlockList` | not listed | `kendra:CreateQuerySuggestionsBlockList`, `kendra:TagResource`, `iam:PassRole` |
| `CreateThesaurus` | not listed | `kendra:CreateThesaurus`, `kendra:TagResource`, `iam:PassRole` |
| `DeleteAccessControlConfiguration` | not listed | `kendra:DeleteAccessControlConfiguration` |
| `DeleteDataSource` | not listed | `kendra:DeleteDataSource` |
| `DeleteExperience` | not listed | `kendra:DeleteExperience` |
| `DeleteFaq` | not listed | `kendra:DeleteFaq` |
| `DeleteIndex` | not listed | `kendra:DeleteIndex` |
| `DeletePrincipalMapping` | not listed | `kendra:DeletePrincipalMapping` |
| `DeleteQuerySuggestionsBlockList` | not listed | `kendra:DeleteQuerySuggestionsBlockList` |
| `DeleteThesaurus` | not listed | `kendra:DeleteThesaurus` |
| `DescribeAccessControlConfiguration` | not listed | `kendra:DescribeAccessControlConfiguration` |
| `DescribeDataSource` | not listed | `kendra:DescribeDataSource` |
| `DescribeExperience` | not listed | `kendra:DescribeExperience` |
| `DescribeFaq` | not listed | `kendra:DescribeFaq` |
| `DescribeFeaturedResultsSet` | not listed | `kendra:DescribeFeaturedResultsSet` |
| `DescribeIndex` | not listed | `kendra:DescribeIndex` |
| `DescribePrincipalMapping` | not listed | `kendra:DescribePrincipalMapping` |
| `DescribeQuerySuggestionsBlockList` | not listed | `kendra:DescribeQuerySuggestionsBlockList` |
| `DescribeQuerySuggestionsConfig` | not listed | `kendra:DescribeQuerySuggestionsConfig` |
| `DescribeThesaurus` | not listed | `kendra:DescribeThesaurus` |
| `DisassociateEntitiesFromExperience` | not listed | `kendra:DisassociateEntitiesFromExperience` |
| `DisassociatePersonasFromEntities` | not listed | `kendra:DisassociatePersonasFromEntities` |
| `GetQuerySuggestions` | not listed | `kendra:GetQuerySuggestions` |
| `GetSnapshots` | not listed | `kendra:GetSnapshots` |
| `ListAccessControlConfigurations` | not listed | `kendra:ListAccessControlConfigurations` |
| `ListDataSourceSyncJobs` | not listed | `kendra:ListDataSourceSyncJobs` |
| `ListDataSources` | not listed | `kendra:ListDataSources` |
| `ListEntityPersonas` | not listed | `kendra:ListEntityPersonas` |
| `ListExperienceEntities` | not listed | `kendra:ListExperienceEntities` |
| `ListExperiences` | not listed | `kendra:ListExperiences` |
| `ListFaqs` | not listed | `kendra:ListFaqs` |
| `ListFeaturedResultsSets` | not listed | `kendra:ListFeaturedResultsSets` |
| `ListGroupsOlderThanOrderingId` | not listed | `kendra:ListGroupsOlderThanOrderingId` |
| `ListIndices` | not listed | `kendra:ListIndices` |
| `ListQuerySuggestionsBlockLists` | not listed | `kendra:ListQuerySuggestionsBlockLists` |
| `ListTagsForResource` | not listed | `kendra:ListTagsForResource` |
| `ListThesauri` | not listed | `kendra:ListThesauri` |
| `PutPrincipalMapping` | not listed | `kendra:PutPrincipalMapping`, `iam:PassRole` |
| `Query` | not listed | `kendra:Query` |
| `Retrieve` | not listed | `kendra:Retrieve` |
| `StartDataSourceSyncJob` | not listed | `kendra:StartDataSourceSyncJob` |
| `StopDataSourceSyncJob` | not listed | `kendra:StopDataSourceSyncJob` |
| `SubmitFeedback` | not listed | `kendra:SubmitFeedback` |
| `TagResource` | not listed | `kendra:TagResource` |
| `UntagResource` | not listed | `kendra:UntagResource` |
| `UpdateAccessControlConfiguration` | not listed | `kendra:UpdateAccessControlConfiguration` |
| `UpdateDataSource` | not listed | `kendra:UpdateDataSource`, `iam:PassRole` |
| `UpdateExperience` | not listed | `kendra:UpdateExperience`, `iam:PassRole` |
| `UpdateFeaturedResultsSet` | not listed | `kendra:UpdateFeaturedResultsSet` |
| `UpdateIndex` | not listed | `kendra:UpdateIndex`, `iam:PassRole` |
| `UpdateQuerySuggestionsBlockList` | not listed | `kendra:UpdateQuerySuggestionsBlockList`, `iam:PassRole` |
| `UpdateQuerySuggestionsConfig` | not listed | `kendra:UpdateQuerySuggestionsConfig` |
| `UpdateThesaurus` | not listed | `kendra:UpdateThesaurus`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kendra.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/kendra/latest/dg/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/kendra/latest/dg/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
