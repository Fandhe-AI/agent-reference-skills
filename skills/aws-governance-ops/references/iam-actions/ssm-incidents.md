---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm-incidents.html
---

# AWS Systems Manager Incident Manager IAM actions, resources and condition keys (`ssm-incidents`)

## Signature / Usage

Use `ssm-incidents:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `ssm-incidents` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/incident-manager/latest/userguide/security_iam_resource-based-policy-examples.html (lines 26-56 of its Markdown twin https://docs.aws.amazon.com/incident-manager/latest/userguide/security_iam_resource-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "OrganizationAccess",
            "Effect": "Allow",
            "Principal": "*",
            "Condition": {
                "StringEquals": {
                    "aws:PrincipalOrgID": "o-abc123def45"
                }
            },
            "Action": [
                "ssm-incidents:GetResponsePlan",
                "ssm-incidents:StartIncident",
                "ssm-incidents:UpdateIncidentRecord",
                "ssm-incidents:GetIncidentRecord",
                "ssm-incidents:CreateTimelineEvent",
                "ssm-incidents:UpdateTimelineEvent",
                "ssm-incidents:GetTimelineEvent",
                "ssm-incidents:ListTimelineEvents",
                "ssm-incidents:UpdateRelatedItems",
                "ssm-incidents:ListRelatedItems"
            ],
            "Resource": [
                "arn:aws:ssm-incidents:*:111122223333:response-plan/myplan",
                "arn:aws:ssm-incidents:*:111122223333:incident-record/myplan/*"
            ]
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `ssm-incidents:BatchGetIncidentFindings` | Grants permission to retrieve details about specified findings for an incident record | Read | incident-record\*, response-plan\* | `aws:ResourceTag/${TagKey}` |
| `ssm-incidents:CreateReplicationSet` | Grants permission to create a replication set | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `ssm-incidents:CreateResponsePlan` | Grants permission to create a response plan | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `ssm-incidents:CreateTimelineEvent` | Grants permission to create a timeline event for an incident record | Write | incident-record\*, response-plan\* | `aws:ResourceTag/${TagKey}` |
| `ssm-incidents:DeleteIncidentRecord` | Grants permission to delete an incident record | Write | incident-record\* | `aws:ResourceTag/${TagKey}` |
| `ssm-incidents:DeleteReplicationSet` | Grants permission to delete a replication set | Write | replication-set\* | `aws:ResourceTag/${TagKey}` |
| `ssm-incidents:DeleteResourcePolicy` | Grants permission to delete resource policy from a response plan | Permissions management, Write | response-plan\* | `aws:ResourceTag/${TagKey}` |
| `ssm-incidents:DeleteResponsePlan` | Grants permission to delete a response plan | Write | response-plan\* | `aws:ResourceTag/${TagKey}` |
| `ssm-incidents:DeleteTimelineEvent` | Grants permission to delete a timeline event | Write | incident-record\* | `aws:ResourceTag/${TagKey}` |
| `ssm-incidents:GetIncidentRecord` | Grants permission to view the contents of an incident record | Read | incident-record\*, response-plan\* | `aws:ResourceTag/${TagKey}` |
| `ssm-incidents:GetReplicationSet` | Grants permission to view the replication set | Read | replication-set\* | `aws:ResourceTag/${TagKey}` |
| `ssm-incidents:GetResourcePolicies` | Grants permission to view resource policies of a response plan | Read | response-plan\* | `aws:ResourceTag/${TagKey}` |
| `ssm-incidents:GetResponsePlan` | Grants permission to view the contents of a specified response plan | Read | response-plan\* | `aws:ResourceTag/${TagKey}` |
| `ssm-incidents:GetTimelineEvent` | Grants permission to view a timeline event | Read | incident-record\*, response-plan\* | `aws:ResourceTag/${TagKey}` |
| `ssm-incidents:ListIncidentFindings` | Grants permission to list findings for an incident record | List | incident-record\*, response-plan\* | `aws:ResourceTag/${TagKey}` |
| `ssm-incidents:ListIncidentRecords` | Grants permission to list the contents of all incident records | List | not listed | not listed |
| `ssm-incidents:ListRelatedItems` | Grants permission to list related items of an incident record | List | incident-record\*, response-plan\* | `aws:ResourceTag/${TagKey}` |
| `ssm-incidents:ListReplicationSets` | Grants permission to list all replication sets | List | not listed | not listed |
| `ssm-incidents:ListResponsePlans` | Grants permission to list all response plans | List | not listed | not listed |
| `ssm-incidents:ListTagsForResource` | Grants permission to view a list of resource tags for a specified resource | Read | incident-record, replication-set, response-plan | `aws:ResourceTag/${TagKey}` |
| `ssm-incidents:ListTimelineEvents` | Grants permission to list all timeline events for an incident record | List | incident-record\*, response-plan\* | `aws:ResourceTag/${TagKey}` |
| `ssm-incidents:PutResourcePolicy` | Grants permission to put resource policy on a response plan | Permissions management, Write | response-plan\* | `aws:ResourceTag/${TagKey}` |
| `ssm-incidents:StartIncident` | Grants permission to start a new incident using a response plan | Write | response-plan\* | `aws:ResourceTag/${TagKey}` |
| `ssm-incidents:TagResource` | Grants permission to add tags to a response plan | Tagging, Write | incident-record, replication-set, response-plan | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `ssm-incidents:UntagResource` | Grants permission to remove tags from a response plan | Tagging, Write | incident-record, replication-set, response-plan | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `ssm-incidents:UpdateDeletionProtection` | Grants permission to update replication set deletion protection | Write | replication-set\* | `aws:ResourceTag/${TagKey}` |
| `ssm-incidents:UpdateIncidentRecord` | Grants permission to update the contents of an incident record | Write | incident-record\*, response-plan\* | `aws:ResourceTag/${TagKey}` |
| `ssm-incidents:UpdateRelatedItems` | Grants permission to update related items of an incident record | Write | incident-record\*, response-plan\* | `aws:ResourceTag/${TagKey}` |
| `ssm-incidents:UpdateReplicationSet` | Grants permission to update a replication set | Write | replication-set\* | `aws:ResourceTag/${TagKey}` |
| `ssm-incidents:UpdateResponsePlan` | Grants permission to update the contents of a response plan | Write | response-plan\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `ssm-incidents:UpdateTimelineEvent` | Grants permission to update a timeline event | Write | incident-record\*, response-plan\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `incident-record` | `arn:${Partition}:ssm-incidents::${Account}:incident-record/${ResponsePlan}/${IncidentRecord}` | `aws:ResourceTag/${TagKey}` |
| `replication-set` | `arn:${Partition}:ssm-incidents::${Account}:replication-set/${ReplicationSet}` | `aws:ResourceTag/${TagKey}` |
| `response-plan` | `arn:${Partition}:ssm-incidents::${Account}:response-plan/${ResponsePlan}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `BatchGetIncidentFindings` | not listed | `ssm-incidents:BatchGetIncidentFindings` |
| `CreateReplicationSet` | not listed | `ssm-incidents:CreateReplicationSet`, `ssm-incidents:TagResource` |
| `CreateResponsePlan` | not listed | `ssm-incidents:CreateResponsePlan`, `ssm-incidents:TagResource`, `iam:PassRole` |
| `CreateTimelineEvent` | not listed | `ssm-incidents:CreateTimelineEvent` |
| `DeleteIncidentRecord` | not listed | `ssm-incidents:DeleteIncidentRecord` |
| `DeleteReplicationSet` | not listed | `ssm-incidents:DeleteReplicationSet` |
| `DeleteResourcePolicy` | not listed | `ssm-incidents:DeleteResourcePolicy` |
| `DeleteResponsePlan` | not listed | `ssm-incidents:DeleteResponsePlan` |
| `DeleteTimelineEvent` | not listed | `ssm-incidents:DeleteTimelineEvent` |
| `GetIncidentRecord` | not listed | `ssm-incidents:GetIncidentRecord` |
| `GetReplicationSet` | not listed | `ssm-incidents:GetReplicationSet` |
| `GetResourcePolicies` | not listed | `ssm-incidents:GetResourcePolicies` |
| `GetResponsePlan` | not listed | `ssm-incidents:GetResponsePlan` |
| `GetTimelineEvent` | not listed | `ssm-incidents:GetTimelineEvent` |
| `ListIncidentFindings` | not listed | `ssm-incidents:ListIncidentFindings` |
| `ListIncidentRecords` | not listed | `ssm-incidents:ListIncidentRecords` |
| `ListRelatedItems` | not listed | `ssm-incidents:ListRelatedItems` |
| `ListReplicationSets` | not listed | `ssm-incidents:ListReplicationSets` |
| `ListResponsePlans` | not listed | `ssm-incidents:ListResponsePlans` |
| `ListTagsForResource` | not listed | `ssm-incidents:ListTagsForResource` |
| `ListTimelineEvents` | not listed | `ssm-incidents:ListTimelineEvents` |
| `PutResourcePolicy` | not listed | `ssm-incidents:PutResourcePolicy` |
| `StartIncident` | not listed | `ssm-incidents:StartIncident` |
| `TagResource` | not listed | `ssm-incidents:TagResource` |
| `UntagResource` | not listed | `ssm-incidents:UntagResource` |
| `UpdateDeletionProtection` | not listed | `ssm-incidents:UpdateDeletionProtection` |
| `UpdateIncidentRecord` | not listed | `ssm-incidents:UpdateIncidentRecord` |
| `UpdateRelatedItems` | not listed | `ssm-incidents:UpdateRelatedItems` |
| `UpdateReplicationSet` | not listed | `ssm-incidents:UpdateReplicationSet` |
| `UpdateResponsePlan` | not listed | `ssm-incidents:TagResource`, `ssm-incidents:UpdateResponsePlan`, `iam:PassRole` |
| `UpdateTimelineEvent` | not listed | `ssm-incidents:UpdateTimelineEvent` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm-incidents.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/incident-manager/latest/userguide/security_iam_resource-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/incident-manager/latest/userguide/security_iam_resource-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
