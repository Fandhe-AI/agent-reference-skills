---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_scheduler.html
---

# Amazon EventBridge Scheduler IAM actions, resources and condition keys (`scheduler`)

## Signature / Usage

Use `scheduler:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `scheduler` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/scheduler/latest/UserGuide/security_iam_id-based-policy-examples.html (lines 192-208 of its Markdown twin https://docs.aws.amazon.com/scheduler/latest/UserGuide/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 2 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version":"2012-10-17",
    "Statement":
    [
        {
            "Action":
            [
                "scheduler:GetSchedule"
            ],
            "Effect": "Allow",
            "Resource":
            [
                "arn:aws:scheduler:us-west-2:123456789012:schedule/my-group/my-schedule-name"
            ]
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `scheduler:CreateSchedule` | Grants permission to create an Amazon EventBridge Scheduler schedule | Write | schedule\* | `aws:ResourceTag/${TagKey}` |
| `scheduler:CreateScheduleGroup` | Grants permission to create an Amazon EventBridge Scheduler schedule group | Write | schedule-group\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `scheduler:DeleteSchedule` | Grants permission to delete an Amazon EventBridge Scheduler schedule | Write | schedule\* | `aws:ResourceTag/${TagKey}` |
| `scheduler:DeleteScheduleGroup` | Grants permission to delete an Amazon EventBridge Scheduler schedule group | Write | schedule-group\* | `aws:ResourceTag/${TagKey}` |
| `scheduler:GetSchedule` | Grants permission to view details about an Amazon EventBridge Scheduler schedule | Read | schedule\* | `aws:ResourceTag/${TagKey}` |
| `scheduler:GetScheduleGroup` | Grants permission to view details about an Amazon EventBridge Scheduler schedule group | Read | schedule-group\* | `aws:ResourceTag/${TagKey}` |
| `scheduler:ListScheduleGroups` | Grants permission to list the Amazon EventBridge Scheduler schedule groups in your account | List | not listed | not listed |
| `scheduler:ListSchedules` | Grants permission to list the Amazon EventBridge Scheduler schedules in your account | List | not listed | not listed |
| `scheduler:ListSchedulesByTarget` | Grants permission to list the Amazon EventBridge Scheduler schedules in your account associated with a target | List | not listed | not listed |
| `scheduler:ListTagsForResource` | Grants permission to lists tag for an Amazon EventBridge Scheduler resource | Read | schedule-group | `aws:ResourceTag/${TagKey}` |
| `scheduler:TagResource` | Grants permission to tag an Amazon EventBridge Scheduler resource | Tagging, Write | schedule-group\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `scheduler:UntagResource` | Grants permission to untag an Amazon EventBridge Scheduler resource | Tagging, Write | schedule-group\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `scheduler:UpdateSchedule` | Grants permission to modify an Amazon EventBridge Scheduler schedule | Write | schedule\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `schedule` | `arn:${Partition}:scheduler:${Region}:${Account}:schedule/${GroupName}/${ScheduleName}` | not listed |
| `schedule-group` | `arn:${Partition}:scheduler:${Region}:${Account}:schedule-group/${GroupName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateSchedule` | not listed | `scheduler:CreateSchedule`, `iam:PassRole` |
| `CreateScheduleGroup` | not listed | `scheduler:CreateScheduleGroup`, `scheduler:TagResource` |
| `DeleteSchedule` | not listed | `scheduler:DeleteSchedule` |
| `DeleteScheduleGroup` | not listed | `scheduler:DeleteSchedule`, `scheduler:DeleteScheduleGroup` |
| `GetSchedule` | not listed | `scheduler:GetSchedule` |
| `GetScheduleGroup` | not listed | `scheduler:GetScheduleGroup` |
| `ListScheduleGroups` | not listed | `scheduler:ListScheduleGroups` |
| `ListSchedules` | not listed | `scheduler:ListSchedules` |
| `ListTagsForResource` | not listed | `scheduler:ListTagsForResource` |
| `TagResource` | not listed | `scheduler:TagResource` |
| `UntagResource` | not listed | `scheduler:UntagResource` |
| `UpdateSchedule` | not listed | `scheduler:UpdateSchedule`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_scheduler.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/scheduler/latest/UserGuide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/scheduler/latest/UserGuide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 192-208 the Markdown twin wraps 2 placeholder values of the policy example in double curly braces (for example `{{my-group}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
