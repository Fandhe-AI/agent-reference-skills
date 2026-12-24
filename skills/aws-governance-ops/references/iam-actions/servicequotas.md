---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_service-quotas.html
---

# Service Quotas IAM actions, resources and condition keys (`servicequotas`)

## Signature / Usage

Use `servicequotas:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `servicequotas` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/servicequotas/latest/userguide/sq_tags_access.html (lines 15-27 of its Markdown twin https://docs.aws.amazon.com/servicequotas/latest/userguide/sq_tags_access.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": ["servicequotas:RequestServiceQuotaIncrease"],
            "Resource": "arn:aws:servicequotas:*:*:athena/*",
            "Condition": {
                "StringEquals": {"aws:ResourceTag/Owner": "admin"}
            }
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `servicequotas:AssociateServiceQuotaTemplate` | Grants permission to associate the Service Quotas template with your organization | Write | not listed | not listed |
| `servicequotas:CreateSupportCase` | Grants permission to submit a request to create a support case for an existing quota increase request | Write | not listed | not listed |
| `servicequotas:DeleteServiceQuotaIncreaseRequestFromTemplate` | Grants permission to remove the specified service quota from the service quota template | Write | not listed | not listed |
| `servicequotas:DisassociateServiceQuotaTemplate` | Grants permission to disassociate the Service Quotas template from your organization | Write | not listed | not listed |
| `servicequotas:GetAWSDefaultServiceQuota` | Grants permission to return the details for the specified service quota, including the AWS default value | Read | not listed | not listed |
| `servicequotas:GetAssociationForServiceQuotaTemplate` | Grants permission to retrieve the ServiceQuotaTemplateAssociationStatus value, which tells you if the Service Quotas template is associated with an organization | Read | not listed | not listed |
| `servicequotas:GetAutoManagementConfiguration` | Grants permission to retrieve the automatic management of Service Quotas configuration, including notification settings, opt-in type, and excluded quotas | Read | not listed | not listed |
| `servicequotas:GetQuotaUtilizationReport` | Grants permission to view the generated report | Read | not listed | not listed |
| `servicequotas:GetRequestedServiceQuotaChange` | Grants permission to retrieve the details for a particular service quota increase request | Read | not listed | not listed |
| `servicequotas:GetServiceQuota` | Grants permission to return the details for the specified service quota, including the applied value | Read | quota | `servicequotas:service` |
| `servicequotas:GetServiceQuotaIncreaseRequestFromTemplate` | Grants permission to retrieve the details for a service quota increase request from the service quota template | Read | quota | `servicequotas:service` |
| `servicequotas:ListAWSDefaultServiceQuotas` | Grants permission to list all default service quotas for the specified AWS service | Read | not listed | not listed |
| `servicequotas:ListRequestedServiceQuotaChangeHistory` | Grants permission to request a list of the changes to quotas for a service | Read | not listed | not listed |
| `servicequotas:ListRequestedServiceQuotaChangeHistoryByQuota` | Grants permission to request a list of the changes to specific service quotas | Read | quota | `servicequotas:service` |
| `servicequotas:ListServiceQuotaIncreaseRequestsInTemplate` | Grants permission to return a list of the service quota increase requests from the service quota template | Read | not listed | not listed |
| `servicequotas:ListServiceQuotas` | Grants permission to list all service quotas for the specified AWS service, in that account, in that Region | Read | not listed | not listed |
| `servicequotas:ListServices` | Grants permission to list the AWS services available in Service Quotas | Read | not listed | not listed |
| `servicequotas:ListTagsForResource` | Grants permission to view the existing tags on a SQ resource | Read | not listed | not listed |
| `servicequotas:PutServiceQuotaIncreaseRequestIntoTemplate` | Grants permission to define and add a quota to the service quota template | Write | quota | `servicequotas:service` |
| `servicequotas:RequestServiceQuotaIncrease` | Grants permission to submit the request for a service quota increase | Write | quota | `servicequotas:service` |
| `servicequotas:StartAutoManagement` | Grants permission to enable automatic management of Service Quotas for an AWS account, including notification preferences and excluded quotas configurations | Write | not listed | not listed |
| `servicequotas:StartQuotaUtilizationReport` | Grants permission to query quota utilization and create a report for your account | Read | not listed | not listed |
| `servicequotas:StopAutoManagement` | Grants permission to stop automatic management of Service Quotas for an AWS account and remove all associated configurations | Write | not listed | not listed |
| `servicequotas:TagResource` | Grants permission to associate a set of tags with an existing SQ resource | Tagging, Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `servicequotas:UntagResource` | Grants permission to remove a set of tags from a SQ resource, where tags to be removed match a set of customer-supplied tag keys | Tagging, Write | not listed | `aws:TagKeys` |
| `servicequotas:UpdateAutoManagement` | Grants permission to update the automatic management of Service Quotas configuration, including notification preferences and excluded quotas | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `quota` | `arn:${Partition}:servicequotas:${Region}:${Account}:${ServiceCode}/${QuotaCode}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `servicequotas:service` | Filters access by the specified AWS service | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateServiceQuotaTemplate` | not listed | `servicequotas:AssociateServiceQuotaTemplate` |
| `CreateSupportCase` | not listed | `servicequotas:CreateSupportCase` |
| `DeleteServiceQuotaIncreaseRequestFromTemplate` | not listed | `servicequotas:DeleteServiceQuotaIncreaseRequestFromTemplate` |
| `DisassociateServiceQuotaTemplate` | not listed | `servicequotas:DisassociateServiceQuotaTemplate` |
| `GetAWSDefaultServiceQuota` | not listed | `servicequotas:GetAWSDefaultServiceQuota` |
| `GetAssociationForServiceQuotaTemplate` | not listed | `servicequotas:GetAssociationForServiceQuotaTemplate` |
| `GetAutoManagementConfiguration` | not listed | `servicequotas:GetAutoManagementConfiguration` |
| `GetQuotaUtilizationReport` | not listed | `servicequotas:GetQuotaUtilizationReport` |
| `GetRequestedServiceQuotaChange` | not listed | `servicequotas:GetRequestedServiceQuotaChange` |
| `GetServiceQuota` | not listed | `servicequotas:GetServiceQuota` |
| `GetServiceQuotaIncreaseRequestFromTemplate` | not listed | `servicequotas:GetServiceQuotaIncreaseRequestFromTemplate` |
| `ListAWSDefaultServiceQuotas` | not listed | `servicequotas:ListAWSDefaultServiceQuotas` |
| `ListRequestedServiceQuotaChangeHistory` | not listed | `servicequotas:ListRequestedServiceQuotaChangeHistory` |
| `ListRequestedServiceQuotaChangeHistoryByQuota` | not listed | `servicequotas:ListRequestedServiceQuotaChangeHistoryByQuota` |
| `ListServiceQuotaIncreaseRequestsInTemplate` | not listed | `servicequotas:ListServiceQuotaIncreaseRequestsInTemplate` |
| `ListServiceQuotas` | not listed | `servicequotas:ListServiceQuotas` |
| `ListServices` | not listed | `servicequotas:ListServices` |
| `ListTagsForResource` | not listed | `servicequotas:ListTagsForResource` |
| `PutServiceQuotaIncreaseRequestIntoTemplate` | not listed | `servicequotas:PutServiceQuotaIncreaseRequestIntoTemplate` |
| `RequestServiceQuotaIncrease` | not listed | `servicequotas:RequestServiceQuotaIncrease` |
| `StartAutoManagement` | not listed | `servicequotas:StartAutoManagement` |
| `StartQuotaUtilizationReport` | not listed | `servicequotas:StartQuotaUtilizationReport` |
| `StopAutoManagement` | not listed | `servicequotas:StopAutoManagement` |
| `TagResource` | not listed | `servicequotas:TagResource` |
| `UntagResource` | not listed | `servicequotas:UntagResource` |
| `UpdateAutoManagement` | not listed | `servicequotas:UpdateAutoManagement` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_service-quotas.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/servicequotas/latest/userguide/sq_tags_access.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/servicequotas/latest/userguide/sq_tags_access.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Caution about the policy example above (https://docs.aws.amazon.com/servicequotas/latest/userguide/sq_tags_access.html): it allows `servicequotas:RequestServiceQuotaIncrease` only with the condition key `aws:ResourceTag/Owner`, but the actions table does not list this key for that action. Whether the key is evaluated for that action has not been verified. It is the only condition of the only statement, so if the key is not in the request, the example allows nothing.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
