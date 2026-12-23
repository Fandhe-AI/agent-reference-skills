---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_health.html
---

# AWS Health APIs and Notifications IAM actions, resources and condition keys (`health`)

## Signature / Usage

Use `health:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `health` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/health/latest/ug/security_iam_id-based-policy-examples.html (lines 169-179 of its Markdown twin https://docs.aws.amazon.com/health/latest/ug/security_iam_id-based-policy-examples.md, retrieved 2026-12-17, verbatim: a policy example from the service's own documentation):

```json
{
  "Version":"2012-10-17",
  "Statement": [
  {
    "Effect": "Allow",
    "Action": [
      "health:Describe*"
    ],
    "Resource": "*"
  }]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `health:ConfigureTags` | Grants permission to configure the resource tag keys propagated to AWS Health events for an account | Write | not listed | `health:TagChannel`, `health:TagKeys` |
| `health:ConfigureTagsForOrganization` | Grants permission to configure the resource tag keys propagated to AWS Health events for an organization | Write | not listed | `health:TagChannel`, `health:TagKeys` |
| `health:DescribeAffectedAccountsForOrganization` | Grants permission to retrieve a list of accounts that have been affected by the specified events in organization | Read | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `health:DescribeAffectedEntities` | Grants permission to retrieve a list of entities that have been affected by the specified events | Read | event\* | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `health:eventTypeCode`, `health:service` |
| `health:DescribeAffectedEntitiesForOrganization` | Grants permission to retrieve a list of entities that have been affected by the specified events and accounts in organization | Read | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `health:DescribeEntityAggregates` | Grants permission to retrieve the number of entities that are affected by each of the specified events | Read | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `health:DescribeEntityAggregatesForOrganization` | Grants permission to retrieve the number of entities that are affected by each of the specified events in an organization | Read | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `health:DescribeEventAggregates` | Grants permission to retrieve the number of events of each event type (issue, scheduled change, and account notification) | Read | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `health:DescribeEventDetails` | Grants permission to retrieve detailed information about one or more specified events | Read | event\* | `health:eventTypeCode`, `health:service` |
| `health:DescribeEventDetailsForOrganization` | Grants permission to retrieve detailed information about one or more specified events for provided accounts in organization | Read | not listed | not listed |
| `health:DescribeEventTypes` | Grants permission to retrieve the event types that meet the specified filter criteria | Read | not listed | not listed |
| `health:DescribeEvents` | Grants permission to retrieve information about events that meet the specified filter criteria | Read | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `health:DescribeEventsForOrganization` | Grants permission to retrieve information about events that meet the specified filter criteria in organization | Read | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `health:DescribeHealthServiceStatusForOrganization` | Grants permission to retrieve the status of enabling or disabling the Organizational View feature | Read | not listed | not listed |
| `health:DescribeServiceLifecycle` | Grants permission to retrieve lifecycle information for AWS services | Read | not listed | not listed |
| `health:DescribeTagKeys` | Grants permission to retrieve the resource tag keys configured for an account | Read | not listed | not listed |
| `health:DescribeTagKeysForOrganization` | Grants permission to retrieve the resource tag keys configured for an organization | Read | not listed | not listed |
| `health:DescribeTags` | Grants permission to retrieve the resource tags configured for an account | Read | not listed | not listed |
| `health:DescribeTagsForOrganization` | Grants permission to retrieve the resource tags configured for an organization | Read | not listed | not listed |
| `health:DescribeTagsOnboardingStatus` | Grants permission to retrieve the onboarding status of the resource tags feature for an account | Read | not listed | not listed |
| `health:DescribeTagsOnboardingStatusForOrganization` | Grants permission to retrieve the onboarding status of the resource tags feature for an organization | Read | not listed | not listed |
| `health:DisableHealthServiceAccessForOrganization` | Grants permission to disable the Organizational View feature | Permissions management, Write | not listed | not listed |
| `health:DisableTags` | Grants permission to disable the resource tags feature for an account | Write | not listed | not listed |
| `health:DisableTagsForOrganization` | Grants permission to disable the resource tags feature for an organization | Write | not listed | not listed |
| `health:EnableHealthServiceAccessForOrganization` | Grants permission to enable the Organizational View feature | Permissions management, Write | not listed | not listed |
| `health:EnableTags` | Grants permission to enable the resource tags feature for an account | Write | not listed | not listed |
| `health:EnableTagsForOrganization` | Grants permission to enable the resource tags feature for an organization | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `event` | `arn:${Partition}:health:*::event/${Service}/${EventTypeCode}/*` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tag key-value pairs in the request filter | String |
| `aws:TagKeys` | Filters access by the tag keys in the request filter | ArrayOfString |
| `health:TagChannel` | Filters access by the channel (API or EventBridge) for which tag keys are configured | ArrayOfString |
| `health:TagKeys` | Filters access by the resource tag keys being configured | ArrayOfString |
| `health:eventTypeCode` | Filters access by event type | String |
| `health:service` | Filters access by impacted service | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `ConfigureTags` | not listed | `health:ConfigureTags` |
| `ConfigureTagsForOrganization` | not listed | `health:ConfigureTagsForOrganization` |
| `DescribeAffectedAccountsForOrganization` | not listed | `health:DescribeAffectedAccountsForOrganization`, `organizations:ListAccounts` |
| `DescribeAffectedEntities` | not listed | `health:DescribeAffectedEntities` |
| `DescribeAffectedEntitiesForOrganization` | not listed | `health:DescribeAffectedEntitiesForOrganization`, `organizations:ListAccounts` |
| `DescribeEntityAggregates` | not listed | `health:DescribeEntityAggregates` |
| `DescribeEntityAggregatesForOrganization` | not listed | `health:DescribeEntityAggregatesForOrganization`, `organizations:ListAccounts` |
| `DescribeEventAggregates` | not listed | `health:DescribeEventAggregates` |
| `DescribeEventDetails` | not listed | `health:DescribeEventDetails` |
| `DescribeEventDetailsForOrganization` | not listed | `health:DescribeEventDetailsForOrganization`, `organizations:ListAccounts` |
| `DescribeEventTypes` | not listed | `health:DescribeEventTypes` |
| `DescribeEvents` | not listed | `health:DescribeEvents` |
| `DescribeEventsForOrganization` | not listed | `health:DescribeEventsForOrganization`, `organizations:ListAccounts` |
| `DescribeHealthServiceStatusForOrganization` | not listed | `health:DescribeHealthServiceStatusForOrganization`, `organizations:ListAccounts` |
| `DescribeServiceLifecycle` | not listed | `health:DescribeServiceLifecycle` |
| `DescribeTagKeys` | not listed | `health:DescribeTagKeys` |
| `DescribeTagKeysForOrganization` | not listed | `health:DescribeTagKeysForOrganization`, `organizations:ListAccounts` |
| `DescribeTags` | not listed | `health:DescribeTags` |
| `DescribeTagsForOrganization` | not listed | `health:DescribeTagsForOrganization`, `organizations:ListAccounts` |
| `DescribeTagsOnboardingStatus` | not listed | `health:DescribeTagsOnboardingStatus` |
| `DescribeTagsOnboardingStatusForOrganization` | not listed | `health:DescribeTagsOnboardingStatusForOrganization`, `organizations:ListAccounts` |
| `DisableHealthServiceAccessForOrganization` | not listed | `health:DisableHealthServiceAccessForOrganization`, `organizations:DisableAWSServiceAccess`, `organizations:ListAccounts` |
| `DisableTags` | not listed | `health:DisableTags` |
| `DisableTagsForOrganization` | not listed | `health:DisableTagsForOrganization`, `organizations:ListAccounts` |
| `EnableHealthServiceAccessForOrganization` | not listed | `health:EnableHealthServiceAccessForOrganization`, `iam:CreateServiceLinkedRole`, `organizations:EnableAWSServiceAccess`, `organizations:ListAccounts` |
| `EnableTags` | not listed | `health:EnableTags` |
| `EnableTagsForOrganization` | not listed | `health:EnableTagsForOrganization` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_health.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/health/latest/ug/security_iam_id-based-policy-examples.html (retrieved 2026-12-17 as the Markdown twin https://docs.aws.amazon.com/health/latest/ug/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
