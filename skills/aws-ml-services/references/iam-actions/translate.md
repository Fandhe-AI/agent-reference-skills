---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_translate.html
---

# Amazon Translate IAM actions, resources and condition keys (`translate`)

## Signature / Usage

Use `translate:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `translate` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/translate/latest/dg/security-iam-awsmanpol.html (lines 64-85 of its Markdown twin https://docs.aws.amazon.com/translate/latest/dg/security-iam-awsmanpol.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
  "Version":"2012-10-17",
    "Statement": [
        {
            "Action": [
                "translate:TranslateText",
                "translate:TranslateDocument",
                "translate:GetTerminology",
                "translate:ListTerminologies",
                "translate:ListTextTranslationJobs",
                "translate:DescribeTextTranslationJob",
                "translate:GetParallelData",
                "translate:ListParallelData",
                "comprehend:DetectDominantLanguage",
                "cloudwatch:GetMetricStatistics",
                "cloudwatch:ListMetrics"
            ],
            "Effect": "Allow",
            "Resource": "*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `translate:CreateParallelData` | Grants permission to create a Parallel Data | Write | parallel-data | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `translate:DeleteParallelData` | Grants permission to delete a Parallel Data | Write | parallel-data | `aws:ResourceTag/${TagKey}` |
| `translate:DeleteTerminology` | Grants permission to delete a terminology | Write | terminology | `aws:ResourceTag/${TagKey}` |
| `translate:DescribeTextTranslationJob` | Grants permission to get the properties associated with an asynchronous batch translation job | Read | not listed | not listed |
| `translate:GetParallelData` | Grants permission to get a Parallel Data | Read | parallel-data | `aws:ResourceTag/${TagKey}` |
| `translate:GetTerminology` | Grants permission to retrieve a terminology | Read | terminology | `aws:ResourceTag/${TagKey}` |
| `translate:ImportTerminology` | Grants permission to create or update a terminology, depending on whether or not one already exists for the given terminology name | Write | terminology | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `translate:ListLanguages` | Grants permission to list supported languages | List | not listed | not listed |
| `translate:ListParallelData` | Grants permission to list Parallel Data associated with your account | List | not listed | not listed |
| `translate:ListTagsForResource` | Grants permission to list tags for a resource | Read | parallel-data, terminology | `aws:ResourceTag/${TagKey}` |
| `translate:ListTerminologies` | Grants permission to list terminologies associated with your account | List | not listed | not listed |
| `translate:ListTextTranslationJobs` | Grants permission to list batch translation jobs that you have submitted | List | not listed | not listed |
| `translate:StartTextTranslationJob` | Grants permission to start an asynchronous batch translation job. Batch translation jobs can be used to translate large volumes of text across multiple documents at once | Write | parallel-data, terminology | `aws:ResourceTag/${TagKey}` |
| `translate:StopTextTranslationJob` | Grants permission to stop an asynchronous batch translation job that is in progress | Write | not listed | not listed |
| `translate:TagResource` | Grants permission to tag a resource with given key value pairs | Tagging, Write | parallel-data, terminology | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `translate:TranslateDocument` | Grants permission to translate a document from a source language to a target language | Read | terminology | `aws:ResourceTag/${TagKey}` |
| `translate:TranslateText` | Grants permission to translate text from a source language to a target language | Read | parallel-data, terminology | `aws:ResourceTag/${TagKey}` |
| `translate:UntagResource` | Grants permission to untag a resource with given key | Tagging, Write | parallel-data, terminology | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `translate:UpdateParallelData` | Grants permission to update an existing Parallel Data | Write | parallel-data | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `parallel-data` | `arn:${Partition}:translate:${Region}:${Account}:parallel-data/${ResourceName}` | `aws:ResourceTag/${TagKey}` |
| `terminology` | `arn:${Partition}:translate:${Region}:${Account}:terminology/${ResourceName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by requiring tag values present in a resource creation request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by requiring tag value associated with the resource | String |
| `aws:TagKeys` | Filters access by requiring the presence of mandatory tags in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateParallelData` | not listed | `translate:CreateParallelData`, `translate:TagResource` |
| `DeleteParallelData` | not listed | `translate:DeleteParallelData` |
| `DeleteTerminology` | not listed | `translate:DeleteTerminology` |
| `DescribeTextTranslationJob` | not listed | `translate:DescribeTextTranslationJob` |
| `GetParallelData` | not listed | `translate:GetParallelData` |
| `GetTerminology` | not listed | `translate:GetTerminology` |
| `ImportTerminology` | not listed | `translate:ImportTerminology`, `translate:TagResource` |
| `ListLanguages` | not listed | `translate:ListLanguages` |
| `ListParallelData` | not listed | `translate:ListParallelData` |
| `ListTagsForResource` | not listed | `translate:ListTagsForResource` |
| `ListTerminologies` | not listed | `translate:ListTerminologies` |
| `ListTextTranslationJobs` | not listed | `translate:ListTextTranslationJobs` |
| `StartTextTranslationJob` | not listed | `translate:StartTextTranslationJob`, `iam:PassRole` |
| `StopTextTranslationJob` | not listed | `translate:StopTextTranslationJob` |
| `TagResource` | not listed | `translate:TagResource` |
| `TranslateDocument` | not listed | `translate:TranslateDocument` |
| `TranslateText` | not listed | `translate:TranslateText` |
| `UntagResource` | not listed | `translate:UntagResource` |
| `UpdateParallelData` | not listed | `translate:UpdateParallelData` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_translate.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/translate/latest/dg/security-iam-awsmanpol.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/translate/latest/dg/security-iam-awsmanpol.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
