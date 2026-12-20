---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_textract.html
---

# Amazon Textract IAM actions, resources and condition keys (`textract`)

## Signature / Usage

Use `textract:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `textract` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/textract/latest/dg/security_iam_id-based-policy-examples.html (lines 104-118 of its Markdown twin https://docs.aws.amazon.com/textract/latest/dg/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "textract:StartDocumentTextDetection",
                "textract:StartDocumentAnalysis",
                "textract:GetDocumentTextDetection",
                "textract:GetDocumentAnalysis"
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
| `textract:AnalyzeDocument` | Grants permission to detect instances of real-world document entities within an image provided as input | Read | not listed | not listed |
| `textract:AnalyzeExpense` | Grants permission to detect instances of real-world document entities within an image provided as input | Read | not listed | not listed |
| `textract:AnalyzeID` | Grants permission to detect relevant information from identity documents provided as input | Read | not listed | not listed |
| `textract:CreateAdapter` | Grants permission to create an Amazon Textract adapter | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `textract:CreateAdapterVersion` | Grants permission to create an Amazon Textract adapter version | Write | adapter\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `textract:CreateBlueprint` | Grants permission to create an Amazon Textract blueprint | Write | blueprint\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `textract:CreateBlueprintVersion` | Grants permission to create an Amazon Textract blueprint version | Write | blueprint\* | `aws:ResourceTag/${TagKey}` |
| `textract:CreateProject` | Grants permission to create an Amazon Textract project | Write | blueprint, project\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `textract:DeleteAdapter` | Grants permission to delete an Amazon Textract adapter | Write | adapter\* | `aws:ResourceTag/${TagKey}` |
| `textract:DeleteAdapterVersion` | Grants permission to delete an Amazon Textract adapter version | Write | adapterversion\* | `aws:ResourceTag/${TagKey}` |
| `textract:DeleteBlueprint` | Grants permission to delete an Amazon Textract blueprint | Write | blueprint\* | `aws:ResourceTag/${TagKey}` |
| `textract:DeleteProject` | Grants permission to delete an Amazon Textract project | Write | project\* | `aws:ResourceTag/${TagKey}` |
| `textract:DetectDocumentText` | Grants permission to detect text in document images | Read | not listed | not listed |
| `textract:GetAdapter` | Grants permission to get an Amazon Textract adapter | Read | adapter\* | `aws:ResourceTag/${TagKey}` |
| `textract:GetAdapterVersion` | Grants permission to get an Amazon Textract adapter version | Read | adapterversion\* | `aws:ResourceTag/${TagKey}` |
| `textract:GetBlueprint` | Grants permission to get an Amazon Textract blueprint | Read | blueprint\* | `aws:ResourceTag/${TagKey}` |
| `textract:GetDocumentAnalysis` | Grants permission to return information about a document analysis job | Read | not listed | not listed |
| `textract:GetDocumentInsights` | Grants permission to return information about a document insights job | Read | job\* | `aws:ResourceTag/${TagKey}` |
| `textract:GetDocumentTextDetection` | Grants permission to return information about a document text detection job | Read | not listed | not listed |
| `textract:GetExpenseAnalysis` | Grants permission to return information about an expense analysis job | Read | not listed | not listed |
| `textract:GetLendingAnalysis` | Grants permission to retrieve page-level information regarding a lending analysis job | Read | not listed | not listed |
| `textract:GetLendingAnalysisSummary` | Grants permission to retrieve summarized information regarding a lending analysis job | Read | not listed | not listed |
| `textract:GetProject` | Grants permission to get an Amazon Textract project | Read | project\* | `aws:ResourceTag/${TagKey}` |
| `textract:ListAdapterVersions` | Grants permission to list Amazon Textract adapter versions | Read | not listed | not listed |
| `textract:ListAdapters` | Grants permission to list Amazon Textract adapters | Read | not listed | not listed |
| `textract:ListBlueprints` | Grants permission to list Amazon Textract blueprints | List | blueprint\*, project | `aws:ResourceTag/${TagKey}` |
| `textract:ListProjects` | Grants permission to list Amazon Textract projects | List | blueprint, project\* | `aws:ResourceTag/${TagKey}` |
| `textract:ListTagsForResource` | Grants permission to return a list of tags associated with a resource | Read | adapter, adapterversion, blueprint, job, project | `aws:ResourceTag/${TagKey}` |
| `textract:StartDocumentAnalysis` | Grants permission to start an asynchronous job to detect instances of real-world document entities within an image or pdf provided as input | Write | not listed | not listed |
| `textract:StartDocumentInsights` | Grants permission to start an asynchronous job to extract insights from a document | Write | blueprint, job\*, project | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `textract:StartDocumentTextDetection` | Grants permission to start an asynchronous job to detect text in document images or pdfs | Write | not listed | not listed |
| `textract:StartExpenseAnalysis` | Grants permission to start an asynchronous job to detect instances of invoices or receipts within an image or pdf provided as input | Write | not listed | not listed |
| `textract:StartLendingAnalysis` | Grants permission to start an asynchronous job for detection of entities in a lending document, takes a provided image or PDF as input | Write | not listed | not listed |
| `textract:TagResource` | Grants permission to add one or more tags to a resource | Tagging, Write | adapter, adapterversion, blueprint, job, project | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `textract:UntagResource` | Grants permission to remove one or more tags from a resource | Tagging, Write | adapter, adapterversion, blueprint, job, project | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `textract:UpdateAdapter` | Grants permission to update Amazon Textract adapter | Write | adapter\* | `aws:ResourceTag/${TagKey}` |
| `textract:UpdateBlueprint` | Grants permission to update an Amazon Textract blueprint | Write | blueprint\* | `aws:ResourceTag/${TagKey}` |
| `textract:UpdateProject` | Grants permission to update an Amazon Textract project | Write | blueprint, project\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `adapter` | `arn:${Partition}:textract:${Region}:${Account}:/adapters/${AdapterId}` | `aws:ResourceTag/${TagKey}` |
| `adapterversion` | `arn:${Partition}:textract:${Region}:${Account}:/adapters/${AdapterId}/versions/${AdapterVersion}` | `aws:ResourceTag/${TagKey}` |
| `blueprint` | `arn:${Partition}:textract:${Region}:${Account}:blueprint/${BlueprintId}` | `aws:ResourceTag/${TagKey}` |
| `job` | `arn:${Partition}:textract:${Region}:${Account}:job/${JobId}` | `aws:ResourceTag/${TagKey}` |
| `project` | `arn:${Partition}:textract:${Region}:${Account}:project/${ProjectId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tags associated with the resource | String |
| `aws:TagKeys` | Filters access by tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AnalyzeDocument` | not listed | `textract:AnalyzeDocument` |
| `AnalyzeExpense` | not listed | `textract:AnalyzeExpense` |
| `AnalyzeID` | not listed | `textract:AnalyzeID` |
| `CreateAdapter` | not listed | `textract:CreateAdapter`, `textract:TagResource` |
| `CreateAdapterVersion` | not listed | `textract:CreateAdapterVersion`, `textract:TagResource` |
| `CreateBlueprint` | not listed | `textract:CreateBlueprint`, `textract:TagResource` |
| `CreateBlueprintVersion` | not listed | `textract:CreateBlueprintVersion` |
| `CreateProject` | not listed | `textract:CreateProject`, `textract:TagResource` |
| `DeleteAdapter` | not listed | `textract:DeleteAdapter` |
| `DeleteAdapterVersion` | not listed | `textract:DeleteAdapterVersion` |
| `DeleteBlueprint` | not listed | `textract:DeleteBlueprint` |
| `DeleteProject` | not listed | `textract:DeleteProject` |
| `DetectDocumentText` | not listed | `textract:DetectDocumentText` |
| `GetAdapter` | not listed | `textract:GetAdapter` |
| `GetAdapterVersion` | not listed | `textract:GetAdapterVersion` |
| `GetBlueprint` | not listed | `textract:GetBlueprint` |
| `GetDocumentAnalysis` | not listed | `textract:GetDocumentAnalysis` |
| `GetDocumentInsights` | not listed | `textract:GetDocumentInsights` |
| `GetDocumentTextDetection` | not listed | `textract:GetDocumentTextDetection` |
| `GetExpenseAnalysis` | not listed | `textract:GetExpenseAnalysis` |
| `GetLendingAnalysis` | not listed | `textract:GetLendingAnalysis` |
| `GetLendingAnalysisSummary` | not listed | `textract:GetLendingAnalysisSummary` |
| `GetProject` | not listed | `textract:GetProject` |
| `ListAdapterVersions` | not listed | `textract:ListAdapterVersions` |
| `ListAdapters` | not listed | `textract:ListAdapters` |
| `ListBlueprints` | not listed | `textract:ListBlueprints` |
| `ListProjects` | not listed | `textract:ListProjects` |
| `ListTagsForResource` | not listed | `textract:ListTagsForResource` |
| `StartDocumentAnalysis` | not listed | `textract:StartDocumentAnalysis`, `iam:PassRole` |
| `StartDocumentInsights` | not listed | `textract:StartDocumentInsights`, `textract:TagResource` |
| `StartDocumentTextDetection` | not listed | `textract:StartDocumentTextDetection`, `iam:PassRole` |
| `StartExpenseAnalysis` | not listed | `textract:StartExpenseAnalysis`, `iam:PassRole` |
| `StartLendingAnalysis` | not listed | `textract:StartLendingAnalysis`, `iam:PassRole` |
| `TagResource` | not listed | `textract:TagResource` |
| `UntagResource` | not listed | `textract:UntagResource` |
| `UpdateAdapter` | not listed | `textract:UpdateAdapter` |
| `UpdateBlueprint` | not listed | `textract:UpdateBlueprint` |
| `UpdateProject` | not listed | `textract:UpdateProject` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_textract.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/textract/latest/dg/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/textract/latest/dg/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
