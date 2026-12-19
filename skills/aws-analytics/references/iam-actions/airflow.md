---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_mwaa.html
---

# Amazon Managed Workflows for Apache Airflow IAM actions, resources and condition keys (`airflow`)

## Signature / Usage

Use `airflow:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `airflow` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `airflow:AccessAirflowResource` | Grants permission to check whether a user is authorized to perform an action on an Airflow resource within an Amazon MWAA environment | Write | environment\* | `airflow:DagAccessEntity`, `airflow:ResourceAction`, `airflow:ResourceId`, `airflow:ResourceType`, `airflow:TeamNames`, `aws:ResourceTag/${TagKey}` |
| `airflow:CreateCliToken` | Grants permission to create a short-lived token that allows a user to invoke Airflow CLI via an endpoint on the Apache Airflow Webserver | Write | environment\* | `aws:ResourceTag/${TagKey}` |
| `airflow:CreateEnvironment` | Grants permission to create an Amazon MWAA environment | Write | environment\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `airflow:CreateWebLoginToken` | Grants permission to create a short-lived token that allows a user to log into Apache Airflow web UI | Write | rbac-role\* | `aws:ResourceTag/${TagKey}` |
| `airflow:DeleteEnvironment` | Grants permission to delete an Amazon MWAA environment | Write | environment\* | `aws:ResourceTag/${TagKey}` |
| `airflow:GetEnvironment` | Grants permission to view details about an Amazon MWAA environment | Read | environment\* | `aws:ResourceTag/${TagKey}` |
| `airflow:InvokeRestApi` | Grants permission to invoke Airflow REST API via an endpoint on the Apache Airflow Webserver | Write | rbac-role\* | `aws:ResourceTag/${TagKey}` |
| `airflow:ListEnvironments` | Grants permission to list the Amazon MWAA environments in your account | List | not listed | not listed |
| `airflow:ListTagsForResource` | Grants permission to lists tag for an Amazon MWAA environment | Read | environment | `aws:ResourceTag/${TagKey}` |
| `airflow:PublishMetrics` | Grants permission to publish metrics for an Amazon MWAA environment | Write | environment\* | `aws:ResourceTag/${TagKey}` |
| `airflow:TagResource` | Grants permission to tag an Amazon MWAA environment | Tagging, Write | environment | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `airflow:UntagResource` | Grants permission to untag an Amazon MWAA environment | Tagging, Write | environment | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `airflow:UpdateEnvironment` | Grants permission to modify an Amazon MWAA environment | Write | environment\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `environment` | `arn:${Partition}:airflow:${Region}:${Account}:environment/${EnvironmentName}` | `aws:ResourceTag/${TagKey}` |
| `rbac-role` | `arn:${Partition}:airflow:${Region}:${Account}:role/${EnvironmentName}/${RoleName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `airflow:DagAccessEntity` | Filters access by the DAG sub-resource that the caller specifies in the request, such as RUN, CODE, or TASK\_LOGS | String |
| `airflow:ResourceAction` | Filters access by the action on the Airflow resource that the caller specifies in the request, such as GET, POST, PUT, DELETE, or LIST | String |
| `airflow:ResourceId` | Filters access by the Airflow resource identifier that the caller specifies in the request, such as a DAG ID or connection ID | String |
| `airflow:ResourceType` | Filters access by the Airflow resource type that the caller specifies in the request, such as DAG, Connection, Variable, or Pool | String |
| `airflow:TeamNames` | Filters access by the team names that the caller specifies in the request. AWS does not verify that the caller is a member of these teams | ArrayOfString |
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateCliToken` | not listed | `airflow:CreateCliToken` |
| `CreateEnvironment` | not listed | `airflow:CreateEnvironment`, `airflow:TagResource`, `iam:PassRole` |
| `CreateWebLoginToken` | not listed | `airflow:CreateWebLoginToken` |
| `DeleteEnvironment` | not listed | `airflow:DeleteEnvironment` |
| `GetEnvironment` | not listed | `airflow:GetEnvironment` |
| `InvokeRestApi` | not listed | `airflow:InvokeRestApi` |
| `ListEnvironments` | not listed | `airflow:ListEnvironments` |
| `ListTagsForResource` | not listed | `airflow:ListTagsForResource` |
| `PublishMetrics` | not listed | `airflow:PublishMetrics` |
| `TagResource` | not listed | `airflow:TagResource` |
| `UntagResource` | not listed | `airflow:UntagResource` |
| `UpdateEnvironment` | not listed | `airflow:UpdateEnvironment`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_mwaa.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (1 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `airflow:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
