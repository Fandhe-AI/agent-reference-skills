# AWS Proton API (proton)

| Name | Description | Path |
|---|---|---|
| `AcceptEnvironmentAccountConnection` | In a management account, an environment account connection request is accepted. | [operations-1.md](operations-1.md#acceptenvironmentaccountconnection) |
| `CancelComponentDeployment` | Attempts to cancel a component deployment (for a component that is in the `IN_PROGRESS` deployment status). | [operations-1.md](operations-1.md#cancelcomponentdeployment) |
| `CancelEnvironmentDeployment` | Attempts to cancel an environment deployment on an UpdateEnvironment action, if the deployment is `IN_PROGRESS`. | [operations-1.md](operations-1.md#cancelenvironmentdeployment) |
| `CancelServiceInstanceDeployment` | Attempts to cancel a service instance deployment on an UpdateServiceInstance action, if the deployment is `IN_PROGRESS`. | [operations-1.md](operations-1.md#cancelserviceinstancedeployment) |
| `CancelServicePipelineDeployment` | Attempts to cancel a service pipeline deployment on an UpdateServicePipeline action, if the deployment is `IN_PROGRESS`. | [operations-1.md](operations-1.md#cancelservicepipelinedeployment) |
| `CreateComponent` | Create an Proton component. | [operations-1.md](operations-1.md#createcomponent) |
| `CreateEnvironment` | Deploy a new environment. | [operations-1.md](operations-1.md#createenvironment) |
| `CreateEnvironmentAccountConnection` | Create an environment account connection in an environment account so that environment infrastructure resources can be ... | [operations-1.md](operations-1.md#createenvironmentaccountconnection) |
| `CreateEnvironmentTemplate` | Create an environment template for Proton. | [operations-1.md](operations-1.md#createenvironmenttemplate) |
| `CreateEnvironmentTemplateVersion` | Create a new major or minor version of an environment template. | [operations-1.md](operations-1.md#createenvironmenttemplateversion) |
| `CreateRepository` | Create and register a link to a repository. | [operations-1.md](operations-1.md#createrepository) |
| `CreateService` | Create an Proton service. | [operations-1.md](operations-1.md#createservice) |
| `CreateServiceInstance` | Create a service instance. | [operations-1.md](operations-1.md#createserviceinstance) |
| `CreateServiceSyncConfig` | Create the Proton Ops configuration file. | [operations-1.md](operations-1.md#createservicesyncconfig) |
| `CreateServiceTemplate` | Create a service template. | [operations-1.md](operations-1.md#createservicetemplate) |
| `CreateServiceTemplateVersion` | Create a new major or minor version of a service template. | [operations-1.md](operations-1.md#createservicetemplateversion) |
| `CreateTemplateSyncConfig` | Set up a template to create new template versions automatically by tracking a linked repository. | [operations-1.md](operations-1.md#createtemplatesyncconfig) |
| `DeleteComponent` | Delete an Proton component resource. | [operations-1.md](operations-1.md#deletecomponent) |
| `DeleteDeployment` | Delete the deployment. | [operations-1.md](operations-1.md#deletedeployment) |
| `DeleteEnvironment` | Delete an environment. | [operations-1.md](operations-1.md#deleteenvironment) |
| `DeleteEnvironmentAccountConnection` | In an environment account, delete an environment account connection. | [operations-1.md](operations-1.md#deleteenvironmentaccountconnection) |
| `DeleteEnvironmentTemplate` | If no other major or minor versions of an environment template exist, delete the environment template. | [operations-1.md](operations-1.md#deleteenvironmenttemplate) |
| `DeleteEnvironmentTemplateVersion` | If no other minor versions of an environment template exist, delete a major version of the environment template if it's ... | [operations-1.md](operations-1.md#deleteenvironmenttemplateversion) |
| `DeleteRepository` | De-register and unlink your repository. | [operations-1.md](operations-1.md#deleterepository) |
| `DeleteService` | Delete a service, with its instances and pipeline. | [operations-1.md](operations-1.md#deleteservice) |
| `DeleteServiceSyncConfig` | Delete the Proton Ops file. | [operations-1.md](operations-1.md#deleteservicesyncconfig) |
| `DeleteServiceTemplate` | If no other major or minor versions of the service template exist, delete the service template. | [operations-1.md](operations-1.md#deleteservicetemplate) |
| `DeleteServiceTemplateVersion` | If no other minor versions of a service template exist, delete a major version of the service template if it's not the ... | [operations-1.md](operations-1.md#deleteservicetemplateversion) |
| `DeleteTemplateSyncConfig` | Delete a template sync configuration. | [operations-1.md](operations-1.md#deletetemplatesyncconfig) |
| `GetAccountSettings` | Get detail data for Proton account-wide settings. | [operations-1.md](operations-1.md#getaccountsettings) |
| `GetComponent` | Get detailed data for a component. | [operations-1.md](operations-1.md#getcomponent) |
| `GetDeployment` | Get detailed data for a deployment. | [operations-1.md](operations-1.md#getdeployment) |
| `GetEnvironment` | Get detailed data for an environment. | [operations-1.md](operations-1.md#getenvironment) |
| `GetEnvironmentAccountConnection` | In an environment account, get the detailed data for an environment account connection. | [operations-1.md](operations-1.md#getenvironmentaccountconnection) |
| `GetEnvironmentTemplate` | Get detailed data for an environment template. | [operations-1.md](operations-1.md#getenvironmenttemplate) |
| `GetEnvironmentTemplateVersion` | Get detailed data for a major or minor version of an environment template. | [operations-1.md](operations-1.md#getenvironmenttemplateversion) |
| `GetRepository` | Get detail data for a linked repository. | [operations-1.md](operations-1.md#getrepository) |
| `GetRepositorySyncStatus` | Get the sync status of a repository used for Proton template sync. | [operations-1.md](operations-1.md#getrepositorysyncstatus) |
| `GetResourcesSummary` | Get counts of Proton resources. | [operations-1.md](operations-1.md#getresourcessummary) |
| `GetService` | Get detailed data for a service. | [operations-1.md](operations-1.md#getservice) |
| `GetServiceInstance` | Get detailed data for a service instance. | [operations-1.md](operations-1.md#getserviceinstance) |
| `GetServiceInstanceSyncStatus` | Get the status of the synced service instance. | [operations-1.md](operations-1.md#getserviceinstancesyncstatus) |
| `GetServiceSyncBlockerSummary` | Get detailed data for the service sync blocker summary. | [operations-1.md](operations-1.md#getservicesyncblockersummary) |
| `GetServiceSyncConfig` | Get detailed information for the service sync configuration. | [operations-1.md](operations-1.md#getservicesyncconfig) |
| `GetServiceTemplate` | Get detailed data for a service template. | [operations-1.md](operations-1.md#getservicetemplate) |
| `GetServiceTemplateVersion` | Get detailed data for a major or minor version of a service template. | [operations-1.md](operations-1.md#getservicetemplateversion) |
| `GetTemplateSyncConfig` | Get detail data for a template sync configuration. | [operations-1.md](operations-1.md#gettemplatesyncconfig) |
| `GetTemplateSyncStatus` | Get the status of a template sync. | [operations-1.md](operations-1.md#gettemplatesyncstatus) |
| `ListComponentOutputs` | Get a list of component Infrastructure as Code (IaC) outputs. | [operations-1.md](operations-1.md#listcomponentoutputs) |
| `ListComponentProvisionedResources` | List provisioned resources for a component with details. | [operations-1.md](operations-1.md#listcomponentprovisionedresources) |
| `ListComponents` | List components with summary data. | [operations-1.md](operations-1.md#listcomponents) |
| `ListDeployments` | List deployments. | [operations-1.md](operations-1.md#listdeployments) |
| `ListEnvironmentAccountConnections` | View a list of environment account connections. | [operations-1.md](operations-1.md#listenvironmentaccountconnections) |
| `ListEnvironmentOutputs` | List the infrastructure as code outputs for your environment. | [operations-1.md](operations-1.md#listenvironmentoutputs) |
| `ListEnvironmentProvisionedResources` | List the provisioned resources for your environment. | [operations-1.md](operations-1.md#listenvironmentprovisionedresources) |
| `ListEnvironmentTemplateVersions` | List major or minor versions of an environment template with detail data. | [operations-2.md](operations-2.md#listenvironmenttemplateversions) |
| `ListEnvironmentTemplates` | List environment templates. | [operations-2.md](operations-2.md#listenvironmenttemplates) |
| `ListEnvironments` | List environments with detail data summaries. | [operations-2.md](operations-2.md#listenvironments) |
| `ListRepositories` | List linked repositories with detail data. | [operations-2.md](operations-2.md#listrepositories) |
| `ListRepositorySyncDefinitions` | List repository sync definitions with detail data. | [operations-2.md](operations-2.md#listrepositorysyncdefinitions) |
| `ListServiceInstanceOutputs` | Get a list service of instance Infrastructure as Code (IaC) outputs. | [operations-2.md](operations-2.md#listserviceinstanceoutputs) |
| `ListServiceInstanceProvisionedResources` | List provisioned resources for a service instance with details. | [operations-2.md](operations-2.md#listserviceinstanceprovisionedresources) |
| `ListServiceInstances` | List service instances with summary data. | [operations-2.md](operations-2.md#listserviceinstances) |
| `ListServicePipelineOutputs` | Get a list of service pipeline Infrastructure as Code (IaC) outputs. | [operations-2.md](operations-2.md#listservicepipelineoutputs) |
| `ListServicePipelineProvisionedResources` | List provisioned resources for a service and pipeline with details. | [operations-2.md](operations-2.md#listservicepipelineprovisionedresources) |
| `ListServiceTemplateVersions` | List major or minor versions of a service template with detail data. | [operations-2.md](operations-2.md#listservicetemplateversions) |
| `ListServiceTemplates` | List service templates with detail data. | [operations-2.md](operations-2.md#listservicetemplates) |
| `ListServices` | List services with summaries of detail data. | [operations-2.md](operations-2.md#listservices) |
| `ListTagsForResource` | List tags for a resource. | [operations-2.md](operations-2.md#listtagsforresource) |
| `NotifyResourceDeploymentStatusChange` | Notify Proton of status changes to a provisioned resource when you use self-managed provisioning. | [operations-2.md](operations-2.md#notifyresourcedeploymentstatuschange) |
| `RejectEnvironmentAccountConnection` | In a management account, reject an environment account connection from another environment account. | [operations-2.md](operations-2.md#rejectenvironmentaccountconnection) |
| `TagResource` | Tag a resource. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Remove a customer tag from a resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateAccountSettings` | Update Proton settings that are used for multiple services in the Amazon Web Services account. | [operations-2.md](operations-2.md#updateaccountsettings) |
| `UpdateComponent` | Update a component. | [operations-2.md](operations-2.md#updatecomponent) |
| `UpdateEnvironment` | Update an environment. | [operations-2.md](operations-2.md#updateenvironment) |
| `UpdateEnvironmentAccountConnection` | In an environment account, update an environment account connection to use a new IAM role. | [operations-2.md](operations-2.md#updateenvironmentaccountconnection) |
| `UpdateEnvironmentTemplate` | Update an environment template. | [operations-2.md](operations-2.md#updateenvironmenttemplate) |
| `UpdateEnvironmentTemplateVersion` | Update a major or minor version of an environment template. | [operations-2.md](operations-2.md#updateenvironmenttemplateversion) |
| `UpdateService` | Edit a service description or use a spec to add and delete service instances. | [operations-2.md](operations-2.md#updateservice) |
| `UpdateServiceInstance` | Update a service instance. | [operations-2.md](operations-2.md#updateserviceinstance) |
| `UpdateServicePipeline` | Update the service pipeline. | [operations-2.md](operations-2.md#updateservicepipeline) |
| `UpdateServiceSyncBlocker` | Update the service sync blocker by resolving it. | [operations-2.md](operations-2.md#updateservicesyncblocker) |
| `UpdateServiceSyncConfig` | Update the Proton Ops config file. | [operations-2.md](operations-2.md#updateservicesyncconfig) |
| `UpdateServiceTemplate` | Update a service template. | [operations-2.md](operations-2.md#updateservicetemplate) |
| `UpdateServiceTemplateVersion` | Update a major or minor version of a service template. | [operations-2.md](operations-2.md#updateservicetemplateversion) |
| `UpdateTemplateSyncConfig` | Update template sync configuration parameters, except for the `templateName` and `templateType`. | [operations-2.md](operations-2.md#updatetemplatesyncconfig) |
| Data types | Structures, unions, enums and errors referenced by the operations of `proton`. | [shapes-1.md](shapes-1.md) |
