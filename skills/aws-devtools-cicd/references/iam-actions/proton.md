---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_proton.html
---

# AWS Proton IAM actions, resources and condition keys (`proton`)

## Signature / Usage

Use `proton:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `proton` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `proton:AcceptEnvironmentAccountConnection` | Grants permission to reject an environment account connection request from another environment account | Write | environment-account-connection\* | `aws:ResourceTag/${TagKey}` |
| `proton:CancelComponentDeployment` | Grants permission to cancel component deployment | Write | component\* | `aws:ResourceTag/${TagKey}` |
| `proton:CancelEnvironmentDeployment` | Grants permission to cancel an environment deployment | Write | environment\* | `aws:ResourceTag/${TagKey}`, `proton:EnvironmentTemplate` |
| `proton:CancelServiceInstanceDeployment` | Grants permission to cancel a service instance deployment | Write | service-instance\* | `aws:ResourceTag/${TagKey}`, `proton:ServiceTemplate` |
| `proton:CancelServicePipelineDeployment` | Grants permission to cancel a service pipeline deployment | Write | service\* | `aws:ResourceTag/${TagKey}`, `proton:ServiceTemplate` |
| `proton:CreateComponent` | Grants permission to create component | Write | component\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `proton:CreateEnvironment` | Grants permission to create an environment | Write | environment\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `proton:EnvironmentTemplate` |
| `proton:CreateEnvironmentAccountConnection` | Grants permission to create an environment account connection | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `proton:CreateEnvironmentTemplate` | Grants permission to create an environment template | Write | environment-template\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `proton:CreateEnvironmentTemplateMajorVersion` | Grants permission to create an environment template major version. DEPRECATED - use CreateEnvironmentTemplateVersion instead | Write | environment-template\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `proton:CreateEnvironmentTemplateMinorVersion` | Grants permission to create an environment template minor version. DEPRECATED - use CreateEnvironmentTemplateVersion instead | Write | environment-template\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `proton:CreateEnvironmentTemplateVersion` | Grants permission to create an environment template version | Write | environment-template\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `proton:CreateRepository` | Grants permission to create a repository | Write | repository\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `proton:CreateService` | Grants permission to create a service | Write | service\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `proton:ServiceTemplate` |
| `proton:CreateServiceInstance` | Grants permission to create a service instance | Write | service-instance\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `proton:ServiceTemplate` |
| `proton:CreateServiceSyncConfig` | Grants permission to create a service sync config | Write | not listed | not listed |
| `proton:CreateServiceTemplate` | Grants permission to create a service template | Write | service-template\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `proton:CreateServiceTemplateMajorVersion` | Grants permission to create a service template major version. DEPRECATED - use CreateServiceTemplateVersion instead | Write | service-template\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `proton:CreateServiceTemplateMinorVersion` | Grants permission to create a service template minor version. DEPRECATED - use CreateServiceTemplateVersion instead | Write | service-template\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `proton:CreateServiceTemplateVersion` | Grants permission to create a service template version | Write | service-template\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `proton:CreateTemplateSyncConfig` | Grants permission to create a template sync config | Write | not listed | not listed |
| `proton:DeleteAccountRoles` | Grants permission to delete account roles. DEPRECATED - use UpdateAccountSettings instead | Write | not listed | not listed |
| `proton:DeleteComponent` | Grants permission to delete component | Write | component\* | `aws:ResourceTag/${TagKey}` |
| `proton:DeleteDeployment` | Grants permission to delete a deployment | Write | deployment\* | `aws:ResourceTag/${TagKey}` |
| `proton:DeleteEnvironment` | Grants permission to delete an environment | Write | environment\* | `aws:ResourceTag/${TagKey}`, `proton:EnvironmentTemplate` |
| `proton:DeleteEnvironmentAccountConnection` | Grants permission to delete an environment account connection | Write | environment-account-connection\* | `aws:ResourceTag/${TagKey}` |
| `proton:DeleteEnvironmentTemplate` | Grants permission to delete an environment template | Write | environment-template\* | `aws:ResourceTag/${TagKey}` |
| `proton:DeleteEnvironmentTemplateMajorVersion` | Grants permission to delete an environment template major version. DEPRECATED - use DeleteEnvironmentTemplateVersion instead | Write | environment-template\* | `aws:ResourceTag/${TagKey}` |
| `proton:DeleteEnvironmentTemplateMinorVersion` | Grants permission to delete an environment template minor version. DEPRECATED - use DeleteEnvironmentTemplateVersion instead | Write | environment-template\* | `aws:ResourceTag/${TagKey}` |
| `proton:DeleteEnvironmentTemplateVersion` | Grants permission to delete an environment template version | Write | environment-template\* | `aws:ResourceTag/${TagKey}` |
| `proton:DeleteRepository` | Grants permission to delete a repository | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `proton:DeleteService` | Grants permission to delete a service | Write | service\* | `aws:ResourceTag/${TagKey}`, `proton:ServiceTemplate` |
| `proton:DeleteServiceSyncConfig` | Grants permission to delete a service sync config | Write | not listed | not listed |
| `proton:DeleteServiceTemplate` | Grants permission to delete a service template | Write | service-template\* | `aws:ResourceTag/${TagKey}` |
| `proton:DeleteServiceTemplateMajorVersion` | Grants permission to delete a service template major version. DEPRECATED - use DeleteServiceTemplateVersion instead | Write | service-template\* | `aws:ResourceTag/${TagKey}` |
| `proton:DeleteServiceTemplateMinorVersion` | Grants permission to delete a service template minor version. DEPRECATED - use DeleteServiceTemplateVersion instead | Write | service-template\* | `aws:ResourceTag/${TagKey}` |
| `proton:DeleteServiceTemplateVersion` | Grants permission to delete a service template version | Write | service-template\* | `aws:ResourceTag/${TagKey}` |
| `proton:DeleteTemplateSyncConfig` | Grants permission to delete a TemplateSyncConfig | Write | not listed | not listed |
| `proton:GetAccountRoles` | Grants permission to get account roles. DEPRECATED - use GetAccountSettings instead | Read | not listed | not listed |
| `proton:GetAccountSettings` | Grants permission to describe the account settings | Read | not listed | not listed |
| `proton:GetComponent` | Grants permission to describe a component | Read | component\* | `aws:ResourceTag/${TagKey}` |
| `proton:GetDeployment` | Grants permission to describe a deployment | Read | deployment\* | `aws:ResourceTag/${TagKey}` |
| `proton:GetEnvironment` | Grants permission to describe an environment | Read | environment\* | `aws:ResourceTag/${TagKey}` |
| `proton:GetEnvironmentAccountConnection` | Grants permission to describe an environment account connection | Read | environment-account-connection\* | `aws:ResourceTag/${TagKey}` |
| `proton:GetEnvironmentTemplate` | Grants permission to describe an environment template | Read | environment-template\* | `aws:ResourceTag/${TagKey}` |
| `proton:GetEnvironmentTemplateMajorVersion` | Grants permission to get an environment template major version. DEPRECATED - use GetEnvironmentTemplateVersion instead | Read | environment-template\* | `aws:ResourceTag/${TagKey}` |
| `proton:GetEnvironmentTemplateMinorVersion` | Grants permission to get an environment template minor version. DEPRECATED - use GetEnvironmentTemplateVersion instead | Read | environment-template\* | `aws:ResourceTag/${TagKey}` |
| `proton:GetEnvironmentTemplateVersion` | Grants permission to describe an environment template version | Read | environment-template\* | `aws:ResourceTag/${TagKey}` |
| `proton:GetRepository` | Grants permission to describe a repository | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `proton:GetRepositorySyncStatus` | Grants permission to get the latest sync status for a repository | Read | not listed | not listed |
| `proton:GetResourceTemplateVersionStatusCounts` | Grants permission to list resource template version status counts | Read | not listed | not listed |
| `proton:GetResourcesSummary` | Grants permission to get resources summary | Read | not listed | not listed |
| `proton:GetService` | Grants permission to describe a service | Read | service\* | `aws:ResourceTag/${TagKey}` |
| `proton:GetServiceInstance` | Grants permission to describe a service instance | Read | service-instance\* | `aws:ResourceTag/${TagKey}` |
| `proton:GetServiceInstanceSyncStatus` | Grants permission to describe the sync status of a service instance | Read | not listed | not listed |
| `proton:GetServiceSyncBlockerSummary` | Grants permission to describe service sync blockers on a service or service instance | Read | not listed | not listed |
| `proton:GetServiceSyncConfig` | Grants permission to describe a service sync config | Read | not listed | not listed |
| `proton:GetServiceTemplate` | Grants permission to describe a service template | Read | service-template\* | `aws:ResourceTag/${TagKey}` |
| `proton:GetServiceTemplateMajorVersion` | Grants permission to get a service template major version. DEPRECATED - use GetServiceTemplateVersion instead | Read | service-template\* | `aws:ResourceTag/${TagKey}` |
| `proton:GetServiceTemplateMinorVersion` | Grants permission to get a service template minor version. DEPRECATED - use GetServiceTemplateVersion instead | Read | service-template\* | `aws:ResourceTag/${TagKey}` |
| `proton:GetServiceTemplateVersion` | Grants permission to describe a service template version | Read | service-template\* | `aws:ResourceTag/${TagKey}` |
| `proton:GetTemplateSyncConfig` | Grants permission to describe a TemplateSyncConfig | Read | not listed | not listed |
| `proton:GetTemplateSyncStatus` | Grants permission to describe the sync status of a template | Read | not listed | not listed |
| `proton:ListComponentOutputs` | Grants permission to list component outputs | List | component\*, deployment | `aws:ResourceTag/${TagKey}` |
| `proton:ListComponentProvisionedResources` | Grants permission to list component provisioned resources | List | component\* | `aws:ResourceTag/${TagKey}` |
| `proton:ListComponents` | Grants permission to list components | List | environment, service, service-instance | `aws:ResourceTag/${TagKey}` |
| `proton:ListDeployments` | Grants permission to list deployments | List | not listed | not listed |
| `proton:ListEnvironmentAccountConnections` | Grants permission to list environment account connections | List | not listed | not listed |
| `proton:ListEnvironmentOutputs` | Grants permission to list environment outputs | List | deployment, environment\* | `aws:ResourceTag/${TagKey}` |
| `proton:ListEnvironmentProvisionedResources` | Grants permission to list environment provisioned resources | List | environment\* | `aws:ResourceTag/${TagKey}` |
| `proton:ListEnvironmentTemplateMajorVersions` | Grants permission to list environment template major versions. DEPRECATED - use ListEnvironmentTemplateVersions instead | List | environment-template\* | `aws:ResourceTag/${TagKey}` |
| `proton:ListEnvironmentTemplateMinorVersions` | Grants permission to list an environment template minor versions. DEPRECATED - use ListEnvironmentTemplateVersions instead | List | environment-template\* | `aws:ResourceTag/${TagKey}` |
| `proton:ListEnvironmentTemplateVersions` | Grants permission to list environment template versions | List | environment-template\* | `aws:ResourceTag/${TagKey}` |
| `proton:ListEnvironmentTemplates` | Grants permission to list environment templates | List | not listed | not listed |
| `proton:ListEnvironments` | Grants permission to list environments | List | not listed | not listed |
| `proton:ListRepositories` | Grants permission to list repositories | List | not listed | not listed |
| `proton:ListRepositorySyncDefinitions` | Grants permission to list repository sync definitions | List | not listed | not listed |
| `proton:ListServiceInstanceOutputs` | Grants permission to list service instance outputs | List | deployment, service\*, service-instance\* | `aws:ResourceTag/${TagKey}` |
| `proton:ListServiceInstanceProvisionedResources` | Grants permission to list service instance provisioned resources | List | service\*, service-instance\* | `aws:ResourceTag/${TagKey}` |
| `proton:ListServiceInstances` | Grants permission to list service instances | List | not listed | not listed |
| `proton:ListServicePipelineOutputs` | Grants permission to list service pipeline outputs | List | deployment, service\* | `aws:ResourceTag/${TagKey}` |
| `proton:ListServicePipelineProvisionedResources` | Grants permission to list service pipeline provisioned resources | List | service\* | `aws:ResourceTag/${TagKey}` |
| `proton:ListServiceTemplateMajorVersions` | Grants permission to list service template major versions. DEPRECATED - use ListServiceTemplateVersions instead | List | service-template\* | `aws:ResourceTag/${TagKey}` |
| `proton:ListServiceTemplateMinorVersions` | Grants permission to list service template minor versions. DEPRECATED - use ListServiceTemplateVersions instead | List | service-template\* | `aws:ResourceTag/${TagKey}` |
| `proton:ListServiceTemplateVersions` | Grants permission to list service template versions | List | service-template\* | `aws:ResourceTag/${TagKey}` |
| `proton:ListServiceTemplates` | Grants permission to list service templates | List | not listed | not listed |
| `proton:ListServices` | Grants permission to list services | List | not listed | not listed |
| `proton:ListTagsForResource` | Grants permission to list tags of a resource | Read | component, environment, environment-account-connection, environment-template, environment-template-major-version, environment-template-minor-version, environment-template-version, repository, service, service-instance, service-template, service-template-major-version, service-template-minor-version, service-template-version | `aws:ResourceTag/${TagKey}` |
| `proton:NotifyResourceDeploymentStatusChange` | Grants permission to notify Proton of resource deployment status changes | Write | environment, service-instance | `aws:ResourceTag/${TagKey}` |
| `proton:RejectEnvironmentAccountConnection` | Grants permission to reject an environment account connection request from another environment account | Write | environment-account-connection\* | `aws:ResourceTag/${TagKey}` |
| `proton:TagResource` | Grants permission to add tags to a resource | Tagging, Write | component, environment, environment-account-connection, environment-template, environment-template-major-version, environment-template-minor-version, environment-template-version, repository, service, service-instance, service-template, service-template-major-version, service-template-minor-version, service-template-version | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `proton:UntagResource` | Grants permission to remove tags from a resource | Tagging, Write | component, environment, environment-account-connection, environment-template, environment-template-major-version, environment-template-minor-version, environment-template-version, repository, service, service-instance, service-template, service-template-major-version, service-template-minor-version, service-template-version | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `proton:UpdateAccountRoles` | Grants permission to update account roles. DEPRECATED - use UpdateAccountSettings instead | Write | not listed | not listed |
| `proton:UpdateAccountSettings` | Grants permission to update the account settings | Write | not listed | not listed |
| `proton:UpdateComponent` | Grants permission to update component | Write | component\* | `aws:ResourceTag/${TagKey}` |
| `proton:UpdateEnvironment` | Grants permission to update an environment | Write | environment\* | `aws:ResourceTag/${TagKey}`, `proton:EnvironmentTemplate` |
| `proton:UpdateEnvironmentAccountConnection` | Grants permission to update an environment account connection | Write | environment-account-connection\* | `aws:ResourceTag/${TagKey}` |
| `proton:UpdateEnvironmentTemplate` | Grants permission to update an environment template | Write | environment-template\* | `aws:ResourceTag/${TagKey}` |
| `proton:UpdateEnvironmentTemplateMajorVersion` | Grants permission to update an environment template major version. DEPRECATED - use UpdateEnvironmentTemplateVersion instead | Write | environment-template\* | `aws:ResourceTag/${TagKey}` |
| `proton:UpdateEnvironmentTemplateMinorVersion` | Grants permission to update an environment template minor version. DEPRECATED - use UpdateEnvironmentTemplateVersion instead | Write | environment-template\* | `aws:ResourceTag/${TagKey}` |
| `proton:UpdateEnvironmentTemplateVersion` | Grants permission to update an environment template version | Write | environment-template\* | `aws:ResourceTag/${TagKey}` |
| `proton:UpdateService` | Grants permission to update a service | Write | service\* | `aws:ResourceTag/${TagKey}`, `proton:ServiceTemplate` |
| `proton:UpdateServiceInstance` | Grants permission to update a service instance | Write | service-instance\* | `aws:ResourceTag/${TagKey}`, `proton:ServiceTemplate` |
| `proton:UpdateServicePipeline` | Grants permission to update a service pipeline | Write | service\* | `aws:ResourceTag/${TagKey}`, `proton:ServiceTemplate` |
| `proton:UpdateServiceSyncBlocker` | Grants permission to update a service sync blocker | Write | not listed | not listed |
| `proton:UpdateServiceSyncConfig` | Grants permission to update a service sync config | Write | not listed | not listed |
| `proton:UpdateServiceTemplate` | Grants permission to update a service template | Write | service-template\* | `aws:ResourceTag/${TagKey}` |
| `proton:UpdateServiceTemplateMajorVersion` | Grants permission to update a service template major version. DEPRECATED - use UpdateServiceTemplateVersion instead | Write | service-template\* | `aws:ResourceTag/${TagKey}` |
| `proton:UpdateServiceTemplateMinorVersion` | Grants permission to create a service template minor version. DEPRECATED - use UpdateServiceTemplateVersion instead | Write | service-template\* | `aws:ResourceTag/${TagKey}` |
| `proton:UpdateServiceTemplateVersion` | Grants permission to update a service template version | Write | service-template\* | `aws:ResourceTag/${TagKey}` |
| `proton:UpdateTemplateSyncConfig` | Grants permission to update a TemplateSyncConfig | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `component` | `arn:${Partition}:proton:${Region}:${Account}:component/${Id}` | `aws:ResourceTag/${TagKey}` |
| `deployment` | `arn:${Partition}:proton:${Region}:${Account}:deployment/${Id}` | `aws:ResourceTag/${TagKey}` |
| `environment` | `arn:${Partition}:proton:${Region}:${Account}:environment/${Name}` | `aws:ResourceTag/${TagKey}` |
| `environment-account-connection` | `arn:${Partition}:proton:${Region}:${Account}:environment-account-connection/${Id}` | `aws:ResourceTag/${TagKey}` |
| `environment-template` | `arn:${Partition}:proton:${Region}:${Account}:environment-template/${Name}` | `aws:ResourceTag/${TagKey}` |
| `environment-template-major-version` | `arn:${Partition}:proton:${Region}:${Account}:environment-template/${TemplateName}:${MajorVersionId}` | `aws:ResourceTag/${TagKey}` |
| `environment-template-minor-version` | `arn:${Partition}:proton:${Region}:${Account}:environment-template/${TemplateName}:${MajorVersionId}.${MinorVersionId}` | `aws:ResourceTag/${TagKey}` |
| `environment-template-version` | `arn:${Partition}:proton:${Region}:${Account}:environment-template/${TemplateName}:${MajorVersion}.${MinorVersion}` | `aws:ResourceTag/${TagKey}` |
| `repository` | `arn:${Partition}:proton:${Region}:${Account}:repository/${Provider}:${Name}` | `aws:ResourceTag/${TagKey}` |
| `service` | `arn:${Partition}:proton:${Region}:${Account}:service/${Name}` | `aws:ResourceTag/${TagKey}` |
| `service-instance` | `arn:${Partition}:proton:${Region}:${Account}:service/${ServiceName}/service-instance/${Name}` | `aws:ResourceTag/${TagKey}` |
| `service-template` | `arn:${Partition}:proton:${Region}:${Account}:service-template/${Name}` | `aws:ResourceTag/${TagKey}` |
| `service-template-major-version` | `arn:${Partition}:proton:${Region}:${Account}:service-template/${TemplateName}:${MajorVersionId}` | `aws:ResourceTag/${TagKey}` |
| `service-template-minor-version` | `arn:${Partition}:proton:${Region}:${Account}:service-template/${TemplateName}:${MajorVersionId}.${MinorVersionId}` | `aws:ResourceTag/${TagKey}` |
| `service-template-version` | `arn:${Partition}:proton:${Region}:${Account}:service-template/${TemplateName}:${MajorVersion}.${MinorVersion}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by tag keys in the request | ArrayOfString |
| `proton:EnvironmentTemplate` | Filters access by specified environment template related to resource | String |
| `proton:ServiceTemplate` | Filters access by specified service template related to resource | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AcceptEnvironmentAccountConnection` | not listed | `proton:AcceptEnvironmentAccountConnection` |
| `CancelComponentDeployment` | not listed | `proton:CancelComponentDeployment` |
| `CancelEnvironmentDeployment` | not listed | `proton:CancelEnvironmentDeployment` |
| `CancelServiceInstanceDeployment` | not listed | `proton:CancelServiceInstanceDeployment` |
| `CancelServicePipelineDeployment` | not listed | `proton:CancelServicePipelineDeployment` |
| `CreateComponent` | not listed | `proton:CreateComponent`, `proton:TagResource` |
| `CreateEnvironment` | not listed | `proton:CreateEnvironment`, `proton:TagResource`, `iam:PassRole` |
| `CreateEnvironmentAccountConnection` | not listed | `proton:CreateEnvironmentAccountConnection`, `proton:TagResource`, `iam:PassRole` |
| `CreateEnvironmentTemplate` | not listed | `proton:CreateEnvironmentTemplate`, `proton:TagResource` |
| `CreateEnvironmentTemplateVersion` | not listed | `proton:CreateEnvironmentTemplateVersion`, `proton:TagResource` |
| `CreateRepository` | not listed | `proton:CreateRepository`, `codestar-connections:PassConnection` |
| `CreateService` | not listed | `proton:CreateService`, `proton:TagResource`, `codestar-connections:PassConnection` |
| `CreateServiceInstance` | not listed | `proton:CreateServiceInstance`, `proton:TagResource` |
| `CreateServiceTemplate` | not listed | `proton:CreateServiceTemplate`, `proton:TagResource` |
| `CreateServiceTemplateVersion` | not listed | `proton:CreateServiceTemplateVersion`, `proton:TagResource` |
| `CreateTemplateSyncConfig` | not listed | `proton:CreateTemplateSyncConfig` |
| `DeleteComponent` | not listed | `proton:DeleteComponent` |
| `DeleteDeployment` | not listed | `proton:DeleteDeployment` |
| `DeleteEnvironment` | not listed | `proton:DeleteEnvironment` |
| `DeleteEnvironmentAccountConnection` | not listed | `proton:DeleteEnvironmentAccountConnection` |
| `DeleteEnvironmentTemplate` | not listed | `proton:DeleteEnvironmentTemplate` |
| `DeleteEnvironmentTemplateVersion` | not listed | `proton:DeleteEnvironmentTemplateVersion` |
| `DeleteRepository` | not listed | `proton:DeleteRepository` |
| `DeleteService` | not listed | `proton:DeleteService` |
| `DeleteServiceSyncConfig` | not listed | `proton:DeleteServiceSyncConfig` |
| `DeleteServiceTemplate` | not listed | `proton:DeleteServiceTemplate` |
| `DeleteServiceTemplateVersion` | not listed | `proton:DeleteServiceTemplateVersion` |
| `DeleteTemplateSyncConfig` | not listed | `proton:DeleteTemplateSyncConfig` |
| `GetAccountSettings` | not listed | `proton:GetAccountSettings` |
| `GetComponent` | not listed | `proton:GetComponent` |
| `GetDeployment` | not listed | `proton:GetComponent`, `proton:GetDeployment`, `proton:GetEnvironment`, `proton:GetService`, `proton:GetServiceInstance` |
| `GetEnvironment` | not listed | `proton:GetEnvironment` |
| `GetEnvironmentAccountConnection` | not listed | `proton:GetEnvironmentAccountConnection` |
| `GetEnvironmentTemplate` | not listed | `proton:GetEnvironmentTemplate` |
| `GetEnvironmentTemplateVersion` | not listed | `proton:GetEnvironmentTemplateVersion` |
| `GetRepository` | not listed | `proton:GetRepository` |
| `GetRepositorySyncStatus` | not listed | `proton:GetRepositorySyncStatus` |
| `GetResourcesSummary` | not listed | `proton:GetResourcesSummary` |
| `GetService` | not listed | `proton:GetService` |
| `GetServiceInstance` | not listed | `proton:GetServiceInstance` |
| `GetServiceInstanceSyncStatus` | not listed | `proton:GetServiceInstanceSyncStatus` |
| `GetServiceSyncBlockerSummary` | not listed | `proton:GetServiceSyncBlockerSummary` |
| `GetServiceSyncConfig` | not listed | `proton:GetServiceSyncConfig` |
| `GetServiceTemplate` | not listed | `proton:GetServiceTemplate` |
| `GetServiceTemplateVersion` | not listed | `proton:GetServiceTemplateVersion` |
| `GetTemplateSyncConfig` | not listed | `proton:GetTemplateSyncConfig` |
| `GetTemplateSyncStatus` | not listed | `proton:GetTemplateSyncStatus` |
| `ListComponentOutputs` | not listed | `proton:ListComponentOutputs` |
| `ListComponentProvisionedResources` | not listed | `proton:ListComponentProvisionedResources` |
| `ListComponents` | not listed | `proton:ListComponents` |
| `ListDeployments` | not listed | `proton:ListDeployments` |
| `ListEnvironmentAccountConnections` | not listed | `proton:ListEnvironmentAccountConnections` |
| `ListEnvironmentOutputs` | not listed | `proton:ListEnvironmentOutputs` |
| `ListEnvironmentProvisionedResources` | not listed | `proton:ListEnvironmentProvisionedResources` |
| `ListEnvironmentTemplateVersions` | not listed | `proton:ListEnvironmentTemplateVersions` |
| `ListEnvironmentTemplates` | not listed | `proton:ListEnvironmentTemplates` |
| `ListEnvironments` | not listed | `proton:ListEnvironments` |
| `ListRepositories` | not listed | `proton:ListRepositories` |
| `ListRepositorySyncDefinitions` | not listed | `proton:ListRepositorySyncDefinitions` |
| `ListServiceInstanceOutputs` | not listed | `proton:ListServiceInstanceOutputs` |
| `ListServiceInstanceProvisionedResources` | not listed | `proton:ListServiceInstanceProvisionedResources` |
| `ListServiceInstances` | not listed | `proton:ListServiceInstances` |
| `ListServicePipelineOutputs` | not listed | `proton:ListServicePipelineOutputs` |
| `ListServicePipelineProvisionedResources` | not listed | `proton:ListServicePipelineProvisionedResources` |
| `ListServiceTemplateVersions` | not listed | `proton:ListServiceTemplateVersions` |
| `ListServiceTemplates` | not listed | `proton:ListServiceTemplates` |
| `ListServices` | not listed | `proton:ListServices` |
| `ListTagsForResource` | not listed | `proton:ListTagsForResource` |
| `NotifyResourceDeploymentStatusChange` | not listed | `proton:NotifyResourceDeploymentStatusChange` |
| `RejectEnvironmentAccountConnection` | not listed | `proton:RejectEnvironmentAccountConnection` |
| `TagResource` | not listed | `proton:TagResource` |
| `UntagResource` | not listed | `proton:UntagResource` |
| `UpdateAccountSettings` | not listed | `proton:UpdateAccountSettings`, `iam:PassRole` |
| `UpdateComponent` | not listed | `proton:UpdateComponent` |
| `UpdateEnvironment` | not listed | `proton:UpdateEnvironment`, `iam:PassRole` |
| `UpdateEnvironmentAccountConnection` | not listed | `proton:UpdateEnvironmentAccountConnection`, `iam:PassRole` |
| `UpdateEnvironmentTemplate` | not listed | `proton:UpdateEnvironmentTemplate` |
| `UpdateEnvironmentTemplateVersion` | not listed | `proton:UpdateEnvironmentTemplateVersion` |
| `UpdateService` | not listed | `proton:UpdateService` |
| `UpdateServiceInstance` | not listed | `proton:UpdateServiceInstance` |
| `UpdateServicePipeline` | not listed | `proton:UpdateServicePipeline` |
| `UpdateServiceSyncBlocker` | not listed | `proton:UpdateServiceSyncBlocker` |
| `UpdateServiceTemplate` | not listed | `proton:UpdateServiceTemplate` |
| `UpdateServiceTemplateVersion` | not listed | `proton:UpdateServiceTemplateVersion` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_proton.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: the service's own guides (`https://docs.aws.amazon.com/proton/latest/adminguide/`, `https://docs.aws.amazon.com/proton/latest/userguide/`, `https://docs.aws.amazon.com/proton/latest/APIReference/`) could not be searched: their tables of contents and full-text Markdown return HTTP 404 (checked 2026-12-24); none of the 655 searched pages of the IAM User Guide (retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `proton:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 84 entries for this prefix (the rows of "API operations and the actions they authorize"). For 3 further operations of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)
