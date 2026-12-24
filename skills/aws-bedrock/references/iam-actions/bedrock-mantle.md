---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock-mantle.html
---

# Amazon Bedrock Powered by AWS Mantle IAM actions, resources and condition keys (`bedrock-mantle`)

## Signature / Usage

Use `bedrock-mantle:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `bedrock-mantle` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/bedrock/latest/userguide/inference.html (lines 48-63 of its Markdown twin https://docs.aws.amazon.com/bedrock/latest/userguide/inference.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "MantleInferencePermissions",
            "Effect": "Allow",
            "Action": [
                "bedrock-mantle:CreateInference",
                "bedrock-mantle:GetProject",
                "bedrock-mantle:ListProjects",
                "bedrock-mantle:ListTagsForResource"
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
| `bedrock-mantle:ArchiveProject` | Grants permission to archive a specific project | Write | project\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-mantle:AssociateCustomizedModel` | Grants permission to associate a customized model with a project | Write | customized-model\*, project\* | `aws:ResourceTag/${TagKey}`, `bedrock-mantle:CustomizedModelArn`, `bedrock-mantle:ProjectArn` |
| `bedrock-mantle:CancelFineTuningJob` | Grants permission to cancel an in-progress fine tuning job | Write | project\* | `aws:ResourceTag/${TagKey}`, `bedrock-mantle:FineTuningJob` |
| `bedrock-mantle:CancelInference` | Grants permission to cancel an in-progress inference request | Write | project\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-mantle:CountTokens` | Grants permission to count the tokens in an inference request | Read | project\* | `aws:ResourceTag/${TagKey}`, `bedrock-mantle:Model` |
| `bedrock-mantle:CreateCustomizedModel` | Grants permission to import a customized model with custom weights | Write | customized-model\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock-mantle:CreateFile` | Grants permission to create a file in a project | Write | project\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-mantle:CreateFineTuningJob` | Grants permission to create a fine tuning job | Write | project\* | `aws:ResourceTag/${TagKey}`, `bedrock-mantle:Files`, `bedrock-mantle:Model` |
| `bedrock-mantle:CreateInference` | Grants permission to create an inference request | Write | project\* | `aws:ResourceTag/${TagKey}`, `bedrock-mantle:Model`, `bedrock-mantle:ServiceTier` |
| `bedrock-mantle:CreateProject` | Grants permission to create a project | Write | project\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `bedrock-mantle:DataRetentionMode` |
| `bedrock-mantle:CreateReservation` | Grants permission to create a capacity reservation for a model | Write | project\*, reservation\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `bedrock-mantle:ProjectArn`, `bedrock-mantle:ReservationArn` |
| `bedrock-mantle:DeleteCustomizedModel` | Grants permission to delete a customized model | Write | customized-model\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-mantle:DeleteFile` | Grants permission to delete a specific file | Write | project\* | `aws:ResourceTag/${TagKey}`, `bedrock-mantle:Files` |
| `bedrock-mantle:DeleteInference` | Grants permission to delete a specific inference request | Write | project\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-mantle:DeleteReservation` | Grants permission to delete a capacity reservation | Write | project\*, reservation\* | `aws:ResourceTag/${TagKey}`, `bedrock-mantle:ProjectArn`, `bedrock-mantle:ReservationArn` |
| `bedrock-mantle:DisassociateCustomizedModel` | Grants permission to disassociate a customized model from a project | Write | customized-model\*, project\* | `aws:ResourceTag/${TagKey}`, `bedrock-mantle:CustomizedModelArn`, `bedrock-mantle:ProjectArn` |
| `bedrock-mantle:GetAccountDataRetention` | Grants permission to retrieve the account-wide data retention setting | Read | not listed | not listed |
| `bedrock-mantle:GetCustomizedModel` | Grants permission to get customized model | Read | customized-model\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-mantle:GetFile` | Grants permission to retrieve information about a specific file | Read | project\* | `aws:ResourceTag/${TagKey}`, `bedrock-mantle:Files` |
| `bedrock-mantle:GetFineTuningJob` | Grants permission to retrieve details of a specific fine tuning job | Read | project\* | `aws:ResourceTag/${TagKey}`, `bedrock-mantle:FineTuningJob` |
| `bedrock-mantle:GetInference` | Grants permission to retrieve details of a specific inference request | Read | project\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-mantle:GetModel` | Grants permission to retrieve information about a specific model | Read | project\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-mantle:GetProject` | Grants permission to retrieve details of a specific project | Read | project\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-mantle:GetReservation` | Grants permission to get reservation | Read | reservation\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-mantle:ListCustomizedModelAssociations` | Grants permission to list project associations for a customized model | List | customized-model\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-mantle:ListCustomizedModels` | Grants permission to list customized models | List | customized-model\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-mantle:ListFiles` | Grants permission to list all available files in a project | List | project\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-mantle:ListFineTuningJobs` | Grants permission to list all available fine tuning jobs in a project | List | project\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-mantle:ListModels` | Grants permission to list all available models in a project | List | project\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-mantle:ListProjects` | Grants permission to list projects | List | project\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-mantle:ListReservations` | Grants permission to list reservations | List | reservation\* | `aws:ResourceTag/${TagKey}` |
| `bedrock-mantle:ListTagsForResource` | Grants permission to list tags for a resource | Read | customized-model, project, reservation | `aws:ResourceTag/${TagKey}` |
| `bedrock-mantle:PutAccountDataRetention` | Grants permission to set the account-wide data retention setting | Write | not listed | `bedrock-mantle:DataRetentionMode` |
| `bedrock-mantle:TagResource` | Grants permission to tag a resource | Tagging, Write | customized-model, project, reservation | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock-mantle:UntagResource` | Grants permission to untag a resource | Tagging, Write | customized-model, project, reservation | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `bedrock-mantle:UpdateProject` | Grants permission to update a specific project | Write | project\* | `aws:ResourceTag/${TagKey}`, `bedrock-mantle:DataRetentionMode` |
| `bedrock-mantle:UpdateReservation` | Grants permission to update reservation | Write | project\*, reservation\* | `aws:ResourceTag/${TagKey}`, `bedrock-mantle:ProjectArn`, `bedrock-mantle:ReservationArn` |
| `bedrock-mantle:CallWithBearerToken` | Grants permission to make API calls using bearer token authentication | List | not listed | `bedrock-mantle:BearerTokenType` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `customized-model` | `arn:${Partition}:bedrock-mantle:${Region}:${Account}:customized-model/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `project` | `arn:${Partition}:bedrock-mantle:${Region}:${Account}:project/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `reservation` | `arn:${Partition}:bedrock-mantle:${Region}:${Account}:reservation/${ResourceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `bedrock-mantle:BearerTokenType` | Filters access by the Short-term or Long-term bearer tokens | String |
| `bedrock-mantle:CustomizedModelArn` | Filters access by the ARN of the customized model being associated or referenced in cross-resource operations | String |
| `bedrock-mantle:DataRetentionMode` | Filters access by the data retention mode being set on a project or account | String |
| `bedrock-mantle:Files` | Filters access by the specified file identifiers | ArrayOfString |
| `bedrock-mantle:FineTuningJob` | Filters access by the specified fine-tuning job identifier | String |
| `bedrock-mantle:Model` | Filters access by the specified Model | String |
| `bedrock-mantle:ProjectArn` | Filters access by the ARN of the project being associated or referenced in cross-resource operations | String |
| `bedrock-mantle:ReservationArn` | Filters access by the ARN of the reservation being referenced in cross-resource operations | String |
| `bedrock-mantle:ServiceTier` | Filters access by the specified ServiceTier | String |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock-mantle.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/bedrock/latest/userguide/inference.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/bedrock/latest/userguide/inference.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
