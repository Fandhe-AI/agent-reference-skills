---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_appintegrations.html
---

# Amazon AppIntegrations IAM actions, resources and condition keys (`app-integrations`)

## Signature / Usage

Use `app-integrations:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `app-integrations` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/connect/latest/adminguide/security_iam_resource-level-policy-examples.html (lines 335-346 of its Markdown twin https://docs.aws.amazon.com/connect/latest/adminguide/security_iam_resource-level-policy-examples.md, retrieved 2026-12-01, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 1 placeholder value in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "app-integrations:GetEventIntegration"
            ],
            "Resource": "arn:aws:app-integrations:us-west-2:111122223333:event-integration/Name"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `app-integrations:CreateApplication` | Grants permission to create a new Application | Write | application\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `app-integrations:CreateDataIntegration` | Grants permission to create a new DataIntegration | Write | data-integration\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `app-integrations:CreateDataIntegrationAssociation` | Grants permission to create a DataIntegrationAssociation | Write | data-integration\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `app-integrations:CreateDataIntegrationSchedule` | Grants permission to create a data integration schedule | Write | data-integration\* | `aws:ResourceTag/${TagKey}` |
| `app-integrations:CreateEventIntegration` | Grants permission to create a new EventIntegration | Write | event-integration\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `app-integrations:DeleteApplication` | Grants permission to delete an Application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `app-integrations:DeleteDataIntegration` | Grants permission to delete a DataIntegration | Write | data-integration\* | `aws:ResourceTag/${TagKey}` |
| `app-integrations:DeleteEventIntegration` | Grants permission to delete an EventIntegration | Write | event-integration\* | `aws:ResourceTag/${TagKey}` |
| `app-integrations:GetApplication` | Grants permission to view details about Application | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `app-integrations:GetDataIntegration` | Grants permission to view details about DataIntegrations | Read | data-integration\* | `aws:ResourceTag/${TagKey}` |
| `app-integrations:GetDataIntegrationExecution` | Grants permission to get details about a data integration execution | Read | data-integration\* | `aws:ResourceTag/${TagKey}` |
| `app-integrations:GetDataIntegrationSchedule` | Grants permission to get details about a data integration schedule | Read | data-integration\* | `aws:ResourceTag/${TagKey}` |
| `app-integrations:GetEventIntegration` | Grants permission to view details about EventIntegrations | Read | event-integration\* | `aws:ResourceTag/${TagKey}` |
| `app-integrations:ListApplicationAssociations` | Grants permission to list ApplicationAssociations | List | not listed | not listed |
| `app-integrations:ListApplications` | Grants permission to list Applications | List | not listed | not listed |
| `app-integrations:ListDataIntegrationAssociations` | Grants permission to list DataIntegrationAssociations | List | not listed | not listed |
| `app-integrations:ListDataIntegrationExecutions` | Grants permission to list data integration executions | List | data-integration\* | `aws:ResourceTag/${TagKey}` |
| `app-integrations:ListDataIntegrationSchedules` | Grants permission to list data integration schedules | List | data-integration\* | `aws:ResourceTag/${TagKey}` |
| `app-integrations:ListDataIntegrations` | Grants permission to list DataIntegrations | List | not listed | not listed |
| `app-integrations:ListEventIntegrationAssociations` | Grants permission to list EventIntegrationAssociations | Read | not listed | not listed |
| `app-integrations:ListEventIntegrations` | Grants permission to list EventIntegrations | List | not listed | not listed |
| `app-integrations:ListTagsForResource` | Grants permission to lists tag for an Amazon AppIntegration resource | Read | application, data-integration, data-integration-association, event-integration, event-integration-association | `aws:ResourceTag/${TagKey}` |
| `app-integrations:StartDataIntegrationExecution` | Grants permission to start a data integration execution | Write | data-integration\* | `aws:ResourceTag/${TagKey}` |
| `app-integrations:TagResource` | Grants permission to tag an Amazon AppIntegration resource | Tagging, Write | application, application-association, data-integration, data-integration-association, event-integration, event-integration-association | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `app-integrations:UntagResource` | Grants permission to untag an Amazon AppIntegration resource | Tagging, Write | application, application-association, data-integration, data-integration-association, event-integration, event-integration-association | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `app-integrations:UpdateApplication` | Grants permission to modify an Application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `app-integrations:UpdateDataIntegration` | Grants permission to modify a DataIntegration | Write | data-integration\* | `aws:ResourceTag/${TagKey}` |
| `app-integrations:UpdateDataIntegrationAssociation` | Grants permission to modify a DataIntegrationAssociation | Write | data-integration-association\* | `aws:ResourceTag/${TagKey}` |
| `app-integrations:UpdateDataIntegrationSchedule` | Grants permission to update a data integration schedule | Write | data-integration\* | `aws:ResourceTag/${TagKey}` |
| `app-integrations:UpdateEventIntegration` | Grants permission to modify an EventIntegration | Write | event-integration\* | `aws:ResourceTag/${TagKey}` |
| `app-integrations:CreateApplicationAssociation` | Grants permission to create an ApplicationAssociation | Write | application\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `app-integrations:CreateEventIntegrationAssociation` | Grants permission to create an EventIntegrationAssociation | Write | event-integration\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `app-integrations:DeleteApplicationAssociation` | Grants permission to delete an ApplicationAssociation | Write | application-association\* | `aws:ResourceTag/${TagKey}` |
| `app-integrations:DeleteDataIntegrationAssociation` | Grants permission to delete a DataIntegrationAssociation | Write | data-integration-association\* | `aws:ResourceTag/${TagKey}` |
| `app-integrations:DeleteEventIntegrationAssociation` | Grants permission to delete an EventIntegrationAssociation | Write | event-integration-association\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `application` | `arn:${Partition}:app-integrations:${Region}:${Account}:application/${ApplicationId}` | `aws:ResourceTag/${TagKey}` |
| `application-association` | `arn:${Partition}:app-integrations:${Region}:${Account}:application-association/${ApplicationId}/${ApplicationAssociationId}` | `aws:ResourceTag/${TagKey}` |
| `data-integration` | `arn:${Partition}:app-integrations:${Region}:${Account}:data-integration/${DataIntegrationId}` | `aws:ResourceTag/${TagKey}` |
| `data-integration-association` | `arn:${Partition}:app-integrations:${Region}:${Account}:data-integration-association/${DataIntegrationId}/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `event-integration` | `arn:${Partition}:app-integrations:${Region}:${Account}:event-integration/${EventIntegrationName}` | `aws:ResourceTag/${TagKey}` |
| `event-integration-association` | `arn:${Partition}:app-integrations:${Region}:${Account}:event-integration-association/${EventIntegrationName}/${ResourceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tags associated with the resource | String |
| `aws:TagKeys` | Filters access by tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateApplication` | not listed | `app-integrations:CreateApplication`, `app-integrations:TagResource` |
| `CreateDataIntegration` | not listed | `app-integrations:CreateDataIntegration`, `app-integrations:TagResource` |
| `CreateDataIntegrationAssociation` | not listed | `app-integrations:CreateDataIntegrationAssociation` |
| `CreateEventIntegration` | not listed | `app-integrations:CreateEventIntegration`, `app-integrations:TagResource` |
| `DeleteApplication` | not listed | `app-integrations:DeleteApplication` |
| `DeleteDataIntegration` | not listed | `app-integrations:DeleteDataIntegration` |
| `DeleteEventIntegration` | not listed | `app-integrations:DeleteEventIntegration` |
| `GetApplication` | not listed | `app-integrations:GetApplication` |
| `GetDataIntegration` | not listed | `app-integrations:GetDataIntegration` |
| `GetEventIntegration` | not listed | `app-integrations:GetEventIntegration` |
| `ListApplicationAssociations` | not listed | `app-integrations:ListApplicationAssociations` |
| `ListApplications` | not listed | `app-integrations:ListApplications` |
| `ListDataIntegrationAssociations` | not listed | `app-integrations:ListDataIntegrationAssociations` |
| `ListDataIntegrations` | not listed | `app-integrations:ListDataIntegrations` |
| `ListEventIntegrationAssociations` | not listed | `app-integrations:ListEventIntegrationAssociations` |
| `ListEventIntegrations` | not listed | `app-integrations:ListEventIntegrations` |
| `ListTagsForResource` | not listed | `app-integrations:ListTagsForResource` |
| `TagResource` | not listed | `app-integrations:TagResource` |
| `UntagResource` | not listed | `app-integrations:UntagResource` |
| `UpdateApplication` | not listed | `app-integrations:UpdateApplication` |
| `UpdateDataIntegration` | not listed | `app-integrations:UpdateDataIntegration` |
| `UpdateDataIntegrationAssociation` | not listed | `app-integrations:UpdateDataIntegrationAssociation` |
| `UpdateEventIntegration` | not listed | `app-integrations:UpdateEventIntegration` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_appintegrations.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/connect/latest/adminguide/security_iam_resource-level-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/connect/latest/adminguide/security_iam_resource-level-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 335-346 the Markdown twin wraps 1 placeholder value of the policy example in double curly braces (for example `{{111122223333}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
