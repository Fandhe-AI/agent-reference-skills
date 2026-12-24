---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_appconfig.html
---

# AWS AppConfig IAM actions, resources and condition keys (`appconfig`)

## Signature / Usage

Use `appconfig:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `appconfig` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-agent-how-to-use-additional-features-multi-account.html (lines 103-114 of its Markdown twin https://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-agent-how-to-use-additional-features-multi-account.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 1 placeholder value in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
   {
       "Version":"2012-10-17",
       "Statement": [{
           "Effect": "Allow",
           "Action": [
               "appconfig:StartConfigurationSession",
               "appconfig:GetLatestConfiguration"
           ],
           "Resource": "arn:aws:appconfig:us-east-2:111122223333:application/abc123/environment/def456/configuration/hij789"
       }
      ]
   }
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `appconfig:CreateApplication` | Grants permission to create an application | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `appconfig:CreateConfigurationProfile` | Grants permission to create a configuration profile | Write | application\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `appconfig:CreateDeploymentStrategy` | Grants permission to create a deployment strategy | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `appconfig:CreateEnvironment` | Grants permission to create an environment | Write | application\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `appconfig:CreateExperimentDefinition` | Grants permission to create an experiment definition | Write | application\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `appconfig:CreateExtension` | Grants permission to create an extension | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `appconfig:CreateExtensionAssociation` | Grants permission to create an extension association | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `appconfig:CreateHostedConfigurationVersion` | Grants permission to create a hosted configuration version | Write | application\*, configurationprofile\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:DeleteApplication` | Grants permission to delete an application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:DeleteConfigurationProfile` | Grants permission to delete a configuration profile | Write | application\*, configurationprofile\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:DeleteDeploymentStrategy` | Grants permission to delete a deployment strategy | Write | deploymentstrategy\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:DeleteEnvironment` | Grants permission to delete an environment | Write | application\*, environment\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:DeleteExperimentDefinition` | Grants permission to delete an experiment definition | Write | application\*, experimentdefinition\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:DeleteExtension` | Grants permission to delete an extension | Write | extension\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:DeleteExtensionAssociation` | Grants permission to delete an extension association | Write | extensionassociation\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:DeleteHostedConfigurationVersion` | Grants permission to delete a hosted configuration version | Write | application\*, configurationprofile\*, hostedconfigurationversion\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:GetAccountSettings` | Grants permission to view account-wide AppConfig settings | Read | not listed | not listed |
| `appconfig:GetApplication` | Grants permission to view details about an application | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:GetConfiguration` | Grants permission to view details about a configuration | Read | application\*, configurationprofile\*, environment\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:GetConfigurationProfile` | Grants permission to view details about a configuration profile | Read | application\*, configurationprofile\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:GetDeployment` | Grants permission to view details about a deployment | Read | application\*, deployment\*, environment\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:GetDeploymentStrategy` | Grants permission to view details about a deployment strategy | Read | deploymentstrategy\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:GetEnvironment` | Grants permission to view details about an environment | Read | application\*, environment\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:GetExperimentDefinition` | Grants permission to view details about an experiment definition | Read | application\*, experimentdefinition\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:GetExperimentRun` | Grants permission to view details about an experiment run | Read | application\*, experimentdefinition\*, experimentrun\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:GetExtension` | Grants permission to view details about an extension | Read | extension\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:GetExtensionAssociation` | Grants permission to view details about an extension association | Read | extensionassociation\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:GetHostedConfigurationVersion` | Grants permission to view details about a hosted configuration version | Read | application\*, configurationprofile\*, hostedconfigurationversion\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:GetLatestConfiguration` | Grants permission to retrieve a deployed configuration | Read | configuration\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:ListApplications` | Grants permission to list the applications in your account | List | not listed | not listed |
| `appconfig:ListConfigurationProfiles` | Grants permission to list the configuration profiles for an application | List | application\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:ListDeploymentStrategies` | Grants permission to list the deployment strategies for your account | List | not listed | not listed |
| `appconfig:ListDeployments` | Grants permission to list the deployments for an environment | List | application\*, environment\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:ListEnvironments` | Grants permission to list the environments for an application | List | application\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:ListExperimentDefinitions` | Grants permission to list the experiment definitions in your account | List | not listed | not listed |
| `appconfig:ListExperimentRunEvents` | Grants permission to list the events for an experiment run | List | application\*, experimentdefinition\*, experimentrun\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:ListExperimentRuns` | Grants permission to list the experiment runs for an experiment definition | List | application\*, experimentdefinition\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:ListExtensionAssociations` | Grants permission to list the extension associations in your account | List | not listed | not listed |
| `appconfig:ListExtensions` | Grants permission to list the extensions in your account | List | not listed | not listed |
| `appconfig:ListHostedConfigurationVersions` | Grants permission to list the hosted configuration versions for a configuration profile | List | application\*, configurationprofile\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:ListTagsForResource` | Grants permission to view a list of resource tags for a specified resource | Read | application, configurationprofile, deployment, deploymentstrategy, environment, experimentdefinition, experimentrun, extension, extensionassociation | `aws:ResourceTag/${TagKey}` |
| `appconfig:StartConfigurationSession` | Grants permission to start a configuration session | Write | configuration\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:StartDeployment` | Grants permission to initiate a deployment | Write | application\*, configurationprofile\*, deploymentstrategy\*, environment\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `appconfig:StartExperimentRun` | Grants permission to start an experiment run | Write | application\*, experimentdefinition\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `appconfig:StopDeployment` | Grants permission to stop a deployment | Write | application\*, deployment\*, environment\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:StopExperimentRun` | Grants permission to stop an experiment run | Write | application\*, experimentdefinition\*, experimentrun\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:TagResource` | Grants permission to tag an appconfig resource | Tagging, Write | application, configuration, configurationprofile, deployment, deploymentstrategy, environment, experimentdefinition, experimentrun, extension, extensionassociation | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `appconfig:UntagResource` | Grants permission to untag an appconfig resource | Tagging, Write | application, configuration, configurationprofile, deployment, deploymentstrategy, environment, experimentdefinition, experimentrun, extension, extensionassociation | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `appconfig:UpdateAccountSettings` | Grants permission to modify account-wide AppConfig settings | Write | not listed | not listed |
| `appconfig:UpdateApplication` | Grants permission to modify an application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:UpdateConfigurationProfile` | Grants permission to modify a configuration profile | Write | application\*, configurationprofile\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:UpdateDeploymentStrategy` | Grants permission to modify a deployment strategy | Write | deploymentstrategy\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:UpdateEnvironment` | Grants permission to modify an environment | Write | application\*, environment\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:UpdateExperimentDefinition` | Grants permission to modify an experiment definition | Write | application\*, experimentdefinition\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:UpdateExperimentRun` | Grants permission to modify an experiment run | Write | application\*, experimentdefinition\*, experimentrun\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:UpdateExtension` | Grants permission to modify an extension | Write | extension\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:UpdateExtensionAssociation` | Grants permission to modify an extension association | Write | extensionassociation\* | `aws:ResourceTag/${TagKey}` |
| `appconfig:ValidateConfiguration` | Grants permission to validate a configuration | Write | application\*, configurationprofile\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `application` | `arn:${Partition}:appconfig:${Region}:${Account}:application/${ApplicationId}` | `aws:ResourceTag/${TagKey}` |
| `configuration` | `arn:${Partition}:appconfig:${Region}:${Account}:application/${ApplicationId}/environment/${EnvironmentId}/configuration/${ConfigurationProfileId}` | `aws:ResourceTag/${TagKey}` |
| `configurationprofile` | `arn:${Partition}:appconfig:${Region}:${Account}:application/${ApplicationId}/configurationprofile/${ConfigurationProfileId}` | `aws:ResourceTag/${TagKey}` |
| `deployment` | `arn:${Partition}:appconfig:${Region}:${Account}:application/${ApplicationId}/environment/${EnvironmentId}/deployment/${DeploymentNumber}` | `aws:ResourceTag/${TagKey}` |
| `deploymentstrategy` | `arn:${Partition}:appconfig:${Region}:${Account}:deploymentstrategy/${DeploymentStrategyId}` | `aws:ResourceTag/${TagKey}` |
| `environment` | `arn:${Partition}:appconfig:${Region}:${Account}:application/${ApplicationId}/environment/${EnvironmentId}` | `aws:ResourceTag/${TagKey}` |
| `experimentdefinition` | `arn:${Partition}:appconfig:${Region}:${Account}:application/${ApplicationId}/experimentdefinition/${ExperimentDefinitionId}` | `aws:ResourceTag/${TagKey}` |
| `experimentrun` | `arn:${Partition}:appconfig:${Region}:${Account}:application/${ApplicationId}/experimentdefinition/${ExperimentDefinitionId}/experimentrun/${ExperimentRunNumber}` | `aws:ResourceTag/${TagKey}` |
| `extension` | `arn:${Partition}:appconfig:${Region}:${Account}:extension/${ExtensionId}/${ExtensionVersionNumber}` | `aws:ResourceTag/${TagKey}` |
| `extensionassociation` | `arn:${Partition}:appconfig:${Region}:${Account}:extensionassociation/${ExtensionAssociationId}` | `aws:ResourceTag/${TagKey}` |
| `hostedconfigurationversion` | `arn:${Partition}:appconfig:${Region}:${Account}:application/${ApplicationId}/configurationprofile/${ConfigurationProfileId}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the allowed set of values for a specified tag | String |
| `aws:ResourceTag/${TagKey}` | Filters access by a tag key-value pair assigned to the AWS resource | String |
| `aws:TagKeys` | Filters access by a list of tag keys that are allowed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateApplication` | `appconfig` | `appconfig:CreateApplication`, `appconfig:TagResource` |
| `CreateConfigurationProfile` | `appconfig` | `appconfig:CreateConfigurationProfile`, `appconfig:TagResource`, `iam:PassRole` |
| `CreateDeploymentStrategy` | `appconfig` | `appconfig:CreateDeploymentStrategy`, `appconfig:TagResource` |
| `CreateEnvironment` | `appconfig` | `appconfig:CreateEnvironment`, `appconfig:TagResource`, `iam:PassRole` |
| `CreateExperimentDefinition` | `appconfig` | `appconfig:CreateExperimentDefinition`, `appconfig:TagResource` |
| `CreateExtension` | `appconfig` | `appconfig:CreateExtension`, `appconfig:TagResource`, `iam:PassRole` |
| `CreateExtensionAssociation` | `appconfig` | `appconfig:CreateExtensionAssociation`, `appconfig:TagResource` |
| `CreateHostedConfigurationVersion` | `appconfig` | `appconfig:CreateHostedConfigurationVersion` |
| `DeleteApplication` | `appconfig` | `appconfig:DeleteApplication` |
| `DeleteConfigurationProfile` | `appconfig` | `appconfig:DeleteConfigurationProfile` |
| `DeleteDeploymentStrategy` | `appconfig` | `appconfig:DeleteDeploymentStrategy` |
| `DeleteEnvironment` | `appconfig` | `appconfig:DeleteEnvironment` |
| `DeleteExperimentDefinition` | `appconfig` | `appconfig:DeleteExperimentDefinition` |
| `DeleteExtension` | `appconfig` | `appconfig:DeleteExtension` |
| `DeleteExtensionAssociation` | `appconfig` | `appconfig:DeleteExtensionAssociation` |
| `DeleteHostedConfigurationVersion` | `appconfig` | `appconfig:DeleteHostedConfigurationVersion` |
| `GetAccountSettings` | `appconfig` | `appconfig:GetAccountSettings` |
| `GetApplication` | `appconfig` | `appconfig:GetApplication` |
| `GetConfiguration` | `appconfig` | `appconfig:GetConfiguration` |
| `GetConfigurationProfile` | `appconfig` | `appconfig:GetConfigurationProfile` |
| `GetDeployment` | `appconfig` | `appconfig:GetDeployment` |
| `GetDeploymentStrategy` | `appconfig` | `appconfig:GetDeploymentStrategy` |
| `GetEnvironment` | `appconfig` | `appconfig:GetEnvironment` |
| `GetExperimentDefinition` | `appconfig` | `appconfig:GetExperimentDefinition` |
| `GetExperimentRun` | `appconfig` | `appconfig:GetExperimentRun` |
| `GetExtension` | `appconfig` | `appconfig:GetExtension` |
| `GetExtensionAssociation` | `appconfig` | `appconfig:GetExtensionAssociation` |
| `GetHostedConfigurationVersion` | `appconfig` | `appconfig:GetHostedConfigurationVersion` |
| `ListApplications` | `appconfig` | `appconfig:ListApplications` |
| `ListConfigurationProfiles` | `appconfig` | `appconfig:ListConfigurationProfiles` |
| `ListDeploymentStrategies` | `appconfig` | `appconfig:ListDeploymentStrategies` |
| `ListDeployments` | `appconfig` | `appconfig:ListDeployments` |
| `ListEnvironments` | `appconfig` | `appconfig:ListEnvironments` |
| `ListExperimentDefinitions` | `appconfig` | `appconfig:ListExperimentDefinitions` |
| `ListExperimentRunEvents` | `appconfig` | `appconfig:ListExperimentRunEvents` |
| `ListExperimentRuns` | `appconfig` | `appconfig:ListExperimentRuns` |
| `ListExtensionAssociations` | `appconfig` | `appconfig:ListExtensionAssociations` |
| `ListExtensions` | `appconfig` | `appconfig:ListExtensions` |
| `ListHostedConfigurationVersions` | `appconfig` | `appconfig:ListHostedConfigurationVersions` |
| `ListTagsForResource` | `appconfig` | `appconfig:ListTagsForResource` |
| `StartDeployment` | `appconfig` | `appconfig:StartDeployment`, `appconfig:TagResource` |
| `StartExperimentRun` | `appconfig` | `appconfig:StartExperimentRun`, `appconfig:TagResource` |
| `StopDeployment` | `appconfig` | `appconfig:StopDeployment` |
| `StopExperimentRun` | `appconfig` | `appconfig:StopExperimentRun` |
| `TagResource` | `appconfig` | `appconfig:TagResource` |
| `UntagResource` | `appconfig` | `appconfig:UntagResource` |
| `UpdateAccountSettings` | `appconfig` | `appconfig:UpdateAccountSettings` |
| `UpdateApplication` | `appconfig` | `appconfig:UpdateApplication` |
| `UpdateConfigurationProfile` | `appconfig` | `appconfig:UpdateConfigurationProfile`, `iam:PassRole` |
| `UpdateDeploymentStrategy` | `appconfig` | `appconfig:UpdateDeploymentStrategy` |
| `UpdateEnvironment` | `appconfig` | `appconfig:UpdateEnvironment`, `iam:PassRole` |
| `UpdateExperimentDefinition` | `appconfig` | `appconfig:UpdateExperimentDefinition` |
| `UpdateExperimentRun` | `appconfig` | `appconfig:UpdateExperimentRun` |
| `UpdateExtension` | `appconfig` | `appconfig:UpdateExtension`, `iam:PassRole` |
| `UpdateExtensionAssociation` | `appconfig` | `appconfig:UpdateExtensionAssociation` |
| `ValidateConfiguration` | `appconfig` | `appconfig:ValidateConfiguration` |
| `GetConfiguration` | `appconfigcloudextension` | `appconfig:GetConfiguration` |
| `GetLatestConfiguration` | `appconfigdata` | `appconfig:GetLatestConfiguration` |
| `StartConfigurationSession` | `appconfigdata` | `appconfig:StartConfigurationSession` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_appconfig.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-agent-how-to-use-additional-features-multi-account.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-agent-how-to-use-additional-features-multi-account.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 103-114 the Markdown twin wraps 1 placeholder value of the policy example in double curly braces (for example `{{111122223333}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
