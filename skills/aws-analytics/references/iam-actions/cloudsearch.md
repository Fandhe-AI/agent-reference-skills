---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudsearch.html
---

# Amazon CloudSearch IAM actions, resources and condition keys (`cloudsearch`)

## Signature / Usage

Use `cloudsearch:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `cloudsearch` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/cloudsearch/latest/developerguide/configuring-access.html (lines 147-156 of its Markdown twin https://docs.aws.amazon.com/cloudsearch/latest/developerguide/configuring-access.md, retrieved 2026-12-17, verbatim: a policy example from the service's own documentation):

```json
   {
     "Version":"2012-10-17",
     "Statement": [
       {
         "Effect": "Allow",
         "Action": ["cloudsearch:search"],
         "Resource": "arn:aws:cloudsearch:us-east-1:111111111111:domain/movies"
       }
     ]
   }
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `cloudsearch:AddTags` | Attaches resource tags to an Amazon CloudSearch domain | Tagging, Write | domain\* | not listed |
| `cloudsearch:BuildSuggesters` | Indexes the search suggestions | Write | domain\* | not listed |
| `cloudsearch:CreateDomain` | Creates a new search domain | Write | domain\* | not listed |
| `cloudsearch:DefineAnalysisScheme` | Configures an analysis scheme that can be applied to a text or text-array field to define language-specific text processing options | Write | domain\* | not listed |
| `cloudsearch:DefineExpression` | Configures an Expression for the search domain | Write | domain\* | not listed |
| `cloudsearch:DefineIndexField` | Configures an IndexField for the search domain | Write | domain\* | not listed |
| `cloudsearch:DefineSuggester` | Configures a suggester for a domain | Write | domain\* | not listed |
| `cloudsearch:DeleteAnalysisScheme` | Deletes an analysis scheme | Write | domain\* | not listed |
| `cloudsearch:DeleteDomain` | Permanently deletes a search domain and all of its data | Write | domain\* | not listed |
| `cloudsearch:DeleteExpression` | Removes an Expression from the search domain | Write | domain\* | not listed |
| `cloudsearch:DeleteIndexField` | Removes an IndexField from the search domain | Write | domain\* | not listed |
| `cloudsearch:DeleteSuggester` | Deletes a suggester | Write | domain\* | not listed |
| `cloudsearch:DescribeAnalysisSchemes` | Gets the analysis schemes configured for a domain | Read | domain\* | not listed |
| `cloudsearch:DescribeAvailabilityOptions` | Gets the availability options configured for a domain | Read | domain\* | not listed |
| `cloudsearch:DescribeDomainEndpointOptions` | Gets the domain endpoint options configured for a domain | Read | domain\* | not listed |
| `cloudsearch:DescribeDomains` | Gets information about the search domains owned by this account | List | domain\* | not listed |
| `cloudsearch:DescribeExpressions` | Gets the expressions configured for the search domain | Read | domain\* | not listed |
| `cloudsearch:DescribeIndexFields` | Gets information about the index fields configured for the search domain | Read | domain\* | not listed |
| `cloudsearch:DescribeScalingParameters` | Gets the scaling parameters configured for a domain | Read | domain\* | not listed |
| `cloudsearch:DescribeServiceAccessPolicies` | Gets information about the access policies that control access to the domain's document and search endpoints | Read | domain\* | not listed |
| `cloudsearch:DescribeSuggesters` | Gets the suggesters configured for a domain | Read | domain\* | not listed |
| `cloudsearch:IndexDocuments` | Tells the search domain to start indexing its documents using the latest indexing options | Write | domain\* | not listed |
| `cloudsearch:ListDomainNames` | Lists all search domains owned by an account | List | domain\* | not listed |
| `cloudsearch:ListTags` | Displays all of the resource tags for an Amazon CloudSearch domain | Read | domain\* | not listed |
| `cloudsearch:RemoveTags` | Removes the specified resource tags from an Amazon ES domain | Tagging, Write | domain\* | not listed |
| `cloudsearch:UpdateAvailabilityOptions` | Configures the availability options for a domain | Write | domain\* | not listed |
| `cloudsearch:UpdateDomainEndpointOptions` | Configures the domain endpoint options for a domain | Write | domain\* | not listed |
| `cloudsearch:UpdateScalingParameters` | Configures scaling parameters for a domain | Write | domain\* | not listed |
| `cloudsearch:UpdateServiceAccessPolicies` | Configures the access rules that control access to the domain's document and search endpoints | Permissions management, Write | domain\* | not listed |
| `cloudsearch:document` | Allows access to the document service operations | Write | domain | not listed |
| `cloudsearch:search` | Allows access to the search operations | Read | domain | not listed |
| `cloudsearch:suggest` | Allows access to the suggest operations | Read | domain | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `domain` | `arn:${Partition}:cloudsearch:${Region}:${Account}:domain/${DomainName}` | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `BuildSuggesters` | `cloudsearch` | `cloudsearch:BuildSuggesters` |
| `CreateDomain` | `cloudsearch` | `cloudsearch:CreateDomain` |
| `DefineAnalysisScheme` | `cloudsearch` | `cloudsearch:DefineAnalysisScheme` |
| `DefineExpression` | `cloudsearch` | `cloudsearch:DefineExpression` |
| `DefineIndexField` | `cloudsearch` | `cloudsearch:DefineIndexField` |
| `DefineSuggester` | `cloudsearch` | `cloudsearch:DefineSuggester` |
| `DeleteAnalysisScheme` | `cloudsearch` | `cloudsearch:DeleteAnalysisScheme` |
| `DeleteDomain` | `cloudsearch` | `cloudsearch:DeleteDomain` |
| `DeleteExpression` | `cloudsearch` | `cloudsearch:DeleteExpression` |
| `DeleteIndexField` | `cloudsearch` | `cloudsearch:DeleteIndexField` |
| `DeleteSuggester` | `cloudsearch` | `cloudsearch:DeleteSuggester` |
| `DescribeAnalysisSchemes` | `cloudsearch` | `cloudsearch:DescribeAnalysisSchemes` |
| `DescribeAvailabilityOptions` | `cloudsearch` | `cloudsearch:DescribeAvailabilityOptions` |
| `DescribeDomainEndpointOptions` | `cloudsearch` | `cloudsearch:DescribeDomainEndpointOptions` |
| `DescribeDomains` | `cloudsearch` | `cloudsearch:DescribeDomains` |
| `DescribeExpressions` | `cloudsearch` | `cloudsearch:DescribeExpressions` |
| `DescribeIndexFields` | `cloudsearch` | `cloudsearch:DescribeIndexFields` |
| `DescribeScalingParameters` | `cloudsearch` | `cloudsearch:DescribeScalingParameters` |
| `DescribeServiceAccessPolicies` | `cloudsearch` | `cloudsearch:DescribeServiceAccessPolicies` |
| `DescribeSuggesters` | `cloudsearch` | `cloudsearch:DescribeSuggesters` |
| `IndexDocuments` | `cloudsearch` | `cloudsearch:IndexDocuments` |
| `ListDomainNames` | `cloudsearch` | `cloudsearch:ListDomainNames` |
| `UpdateAvailabilityOptions` | `cloudsearch` | `cloudsearch:UpdateAvailabilityOptions` |
| `UpdateDomainEndpointOptions` | `cloudsearch` | `cloudsearch:UpdateDomainEndpointOptions` |
| `UpdateScalingParameters` | `cloudsearch` | `cloudsearch:UpdateScalingParameters` |
| `UpdateServiceAccessPolicies` | `cloudsearch` | `cloudsearch:UpdateServiceAccessPolicies` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudsearch.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/cloudsearch/latest/developerguide/configuring-access.html (retrieved 2026-12-17 as the Markdown twin https://docs.aws.amazon.com/cloudsearch/latest/developerguide/configuring-access.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
