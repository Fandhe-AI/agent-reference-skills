# AWS Amplify Gen 3 API (amplifygen3)

| Name | Description | Path |
|---|---|---|
| `AcceptForkPullRequestDeployment` | Accepts a deployment for a specific commit from a forked-repository pull request. | [operations-1.md](operations-1.md#acceptforkpullrequestdeployment) |
| `CancelGradualRollout` | Cancels an in-progress gradual rollout for an alias of an environment and returns traffic to the previous deployment. | [operations-1.md](operations-1.md#cancelgradualrollout) |
| `CreateApp` | Creates a new Amplify Gen 3 app. | [operations-1.md](operations-1.md#createapp) |
| `CreateDeployment` | Creates a deployment for an environment of a Gen 3 app. | [operations-1.md](operations-1.md#createdeployment) |
| `CreateDomainAssociation` | Creates a domain association that connects a custom domain to a Gen 3 app. | [operations-1.md](operations-1.md#createdomainassociation) |
| `CreateEnvironment` | Creates an environment for a Gen 3 app. | [operations-1.md](operations-1.md#createenvironment) |
| `CreateIntegrationConfiguration` | Creates an integration configuration that makes an external resource available to app environments. | [operations-1.md](operations-1.md#createintegrationconfiguration) |
| `CreateIntegrationConnection` | Creates a connection between an integration configuration and an environment. | [operations-1.md](operations-1.md#createintegrationconnection) |
| `CreateNetworkConnector` | Creates a network connector that provides a Gen 3 app with access to a virtual private cloud (VPC). | [operations-1.md](operations-1.md#createnetworkconnector) |
| `CreateSourceUpload` | Creates a source upload and returns a presigned URL for uploading application source artifacts from .zip files. | [operations-1.md](operations-1.md#createsourceupload) |
| `DeleteAlias` | Deletes an alias for an environment of a Gen 3 app. | [operations-1.md](operations-1.md#deletealias) |
| `DeleteApp` | Deletes a Gen 3 app. | [operations-1.md](operations-1.md#deleteapp) |
| `DeleteBackendFromApp` | Removes the backend from an app. | [operations-1.md](operations-1.md#deletebackendfromapp) |
| `DeleteBranch` | Deletes a branch of an environment and its data. | [operations-1.md](operations-1.md#deletebranch) |
| `DeleteDeployment` | Deletes a deployment for an environment of a Gen 3 app. | [operations-1.md](operations-1.md#deletedeployment) |
| `DeleteDomainAssociation` | Deletes a domain association for a Gen 3 app. | [operations-1.md](operations-1.md#deletedomainassociation) |
| `DeleteEnvironment` | Deletes an environment for a Gen 3 app. | [operations-1.md](operations-1.md#deleteenvironment) |
| `DeleteEnvironmentVariables` | Deletes environment variables for an environment of a Gen 3 app. | [operations-1.md](operations-1.md#deleteenvironmentvariables) |
| `DeleteGitConnection` | Deletes a Git connection, so that the service can no longer access repositories through it. | [operations-1.md](operations-1.md#deletegitconnection) |
| `DeleteIdentityProviderConfig` | Deletes the identity provider configuration for a Gen 3 app. | [operations-1.md](operations-1.md#deleteidentityproviderconfig) |
| `DeleteIntegrationConfiguration` | Deletes an integration configuration. | [operations-1.md](operations-1.md#deleteintegrationconfiguration) |
| `DeleteIntegrationConnection` | Deletes an integration connection. | [operations-1.md](operations-1.md#deleteintegrationconnection) |
| `DeleteNetworkConnector` | Deletes a network connector. | [operations-1.md](operations-1.md#deletenetworkconnector) |
| `DeleteSourceUpload` | Deletes a source upload. | [operations-1.md](operations-1.md#deletesourceupload) |
| `DisableAccessControl` | Disables access control for an environment of a Gen 3 app. | [operations-1.md](operations-1.md#disableaccesscontrol) |
| `EnableAccessControl` | Enables access control for an environment of a Gen 3 app so that only authorized users can access it. | [operations-1.md](operations-1.md#enableaccesscontrol) |
| `GetAccessControl` | Retrieves the access control configuration for an environment of a Gen 3 app. | [operations-1.md](operations-1.md#getaccesscontrol) |
| `GetAlias` | Retrieves an alias for an environment of a Gen 3 app. | [operations-1.md](operations-1.md#getalias) |
| `GetApiKey` | Returns an API key for a branch, including the key value. | [operations-1.md](operations-1.md#getapikey) |
| `GetApp` | Retrieves a Gen 3 app. | [operations-1.md](operations-1.md#getapp) |
| `GetBranch` | Returns information about a branch of an environment. | [operations-1.md](operations-1.md#getbranch) |
| `GetDeployment` | Retrieves a deployment for an environment of a Gen 3 app. | [operations-1.md](operations-1.md#getdeployment) |
| `GetDomainAssociation` | Retrieves a domain association for a Gen 3 app. | [operations-1.md](operations-1.md#getdomainassociation) |
| `GetDomainConnectUrl` | Retrieves a signed URL you can use to configure DNS for a custom domain through a supported registrar. | [operations-1.md](operations-1.md#getdomainconnecturl) |
| `GetEnvironment` | Retrieves an environment for a Gen 3 app. | [operations-1.md](operations-1.md#getenvironment) |
| `GetEnvironmentsForNetworkConnector` | Returns a list of the environments that have a network connector. | [operations-1.md](operations-1.md#getenvironmentsfornetworkconnector) |
| `GetFile` | Gets the contents of a file from a repository branch. | [operations-1.md](operations-1.md#getfile) |
| `GetFolder` | Lists the files and subfolders directly inside a folder of a repository branch. | [operations-1.md](operations-1.md#getfolder) |
| `GetIdentityProviderConfig` | Retrieves the identity provider configuration for a Gen 3 app. | [operations-1.md](operations-1.md#getidentityproviderconfig) |
| `GetIntegrationConfiguration` | Retrieves an integration configuration. | [operations-1.md](operations-1.md#getintegrationconfiguration) |
| `GetIntegrationConnection` | Retrieves an integration connection. | [operations-1.md](operations-1.md#getintegrationconnection) |
| `GetNetworkConnector` | Retrieves a network connector. | [operations-1.md](operations-1.md#getnetworkconnector) |
| `GetRestoreWindow` | Returns the point-in-time restore window for the production branch. | [operations-1.md](operations-1.md#getrestorewindow) |
| `GetSourceUpload` | Retrieves a source upload. | [operations-1.md](operations-1.md#getsourceupload) |
| `ListAccessControls` | Returns a list of the access control configurations for a Gen 3 app. | [operations-1.md](operations-1.md#listaccesscontrols) |
| `ListAliases` | Returns a list of the aliases for an environment of a Gen 3 app. | [operations-1.md](operations-1.md#listaliases) |
| `ListApiKeys` | Returns a list of the API keys for a branch. | [operations-1.md](operations-1.md#listapikeys) |
| `ListApps` | Returns a list of the existing Gen 3 apps. | [operations-1.md](operations-1.md#listapps) |
| `ListBranches` | Returns a list of the branches for an environment. | [operations-1.md](operations-1.md#listbranches) |
| `ListDeploymentsForApp` | Returns a list of the deployments for a Gen 3 app. | [operations-1.md](operations-1.md#listdeploymentsforapp) |
| `ListDeploymentsForEnvironment` | Returns a list of the deployments for an environment of a Gen 3 app. | [operations-1.md](operations-1.md#listdeploymentsforenvironment) |
| `ListDomainAssociationsForAccount` | Returns a list of the domain associations for all Gen 3 apps in the account. | [operations-1.md](operations-1.md#listdomainassociationsforaccount) |
| `ListDomainAssociationsForApp` | Returns a list of the domain associations for a Gen 3 app. | [operations-1.md](operations-1.md#listdomainassociationsforapp) |
| `ListEnvironmentVariables` | Returns a list of the environment variables for an environment of a Gen 3 app. | [operations-1.md](operations-1.md#listenvironmentvariables) |
| `ListEnvironments` | Returns a list of the environments for a Gen 3 app. | [operations-2.md](operations-2.md#listenvironments) |
| `ListGitBranches` | Lists the branches of a repository. | [operations-2.md](operations-2.md#listgitbranches) |
| `ListGitConnections` | Lists the GitHub and GitLab accounts that are connected to your AWS account in this Region. | [operations-2.md](operations-2.md#listgitconnections) |
| `ListIntegrationConfigurations` | Returns a list of the integration configurations in the account. | [operations-2.md](operations-2.md#listintegrationconfigurations) |
| `ListIntegrationConnections` | Returns a list of the integration connections. | [operations-2.md](operations-2.md#listintegrationconnections) |
| `ListIntegrationTypes` | Returns a list of the available integrations. | [operations-2.md](operations-2.md#listintegrationtypes) |
| `ListNetworkConnectors` | Returns a list of the network connectors. | [operations-2.md](operations-2.md#listnetworkconnectors) |
| `ListPlanViolations` | List the violations preventing an account to change flat rate plans. | [operations-2.md](operations-2.md#listplanviolations) |
| `ListRepositories` | Lists the repositories that a Git connection can access. | [operations-2.md](operations-2.md#listrepositories) |
| `ListSourceUploads` | Returns a list of the source uploads in the account. | [operations-2.md](operations-2.md#listsourceuploads) |
| `ListTagsForResource` | Returns the tags for an Amplify resource. | [operations-2.md](operations-2.md#listtagsforresource) |
| `PutEnvironmentVariables` | Updates environment variables for an environment of a Gen 3 app. | [operations-2.md](operations-2.md#putenvironmentvariables) |
| `PutIdentityProviderConfig` | Updates the identity provider configuration for a Gen 3 app. | [operations-2.md](operations-2.md#putidentityproviderconfig) |
| `ResetCache` | Removes cached content for a deployment of an environment by cache tag. | [operations-2.md](operations-2.md#resetcache) |
| `RestoreBranch` | Restores the data of the production branch to a point in time in a new branch of the Production environment. | [operations-2.md](operations-2.md#restorebranch) |
| `ResumeBackend` | Resumes the paused backend of an app by restoring its database from a snapshot. | [operations-2.md](operations-2.md#resumebackend) |
| `RevokeApiKey` | Revokes an API key for a branch. | [operations-2.md](operations-2.md#revokeapikey) |
| `RotateIdentityProviderSecret` | Rotates the client secret for the identity provider configuration of a Gen 3 app. | [operations-2.md](operations-2.md#rotateidentityprovidersecret) |
| `StartAuthorizationFlow` | Starts connecting a GitHub or GitLab account to your AWS account. | [operations-2.md](operations-2.md#startauthorizationflow) |
| `StartCacheRevalidation` | Revalidates cached content for a deployment of an environment by cache tag. | [operations-2.md](operations-2.md#startcacherevalidation) |
| `TagResource` | Adds tags to an Amplify resource. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Removes tags from an Amplify resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateAccessControl` | Updates the access control configuration for an environment of a Gen 3 app. | [operations-2.md](operations-2.md#updateaccesscontrol) |
| `UpdateAliasRouting` | Updates the traffic routing for an alias of an environment. | [operations-2.md](operations-2.md#updatealiasrouting) |
| `UpdateApp` | Updates a Gen 3 app. | [operations-2.md](operations-2.md#updateapp) |
| `UpdateDomainAssociation` | Updates a domain association for a Gen 3 app. | [operations-2.md](operations-2.md#updatedomainassociation) |
| `UpdateEnvironment` | Updates an environment for a Gen 3 app. | [operations-2.md](operations-2.md#updateenvironment) |
| `UpdateIntegrationConfiguration` | Updates an integration configuration. | [operations-2.md](operations-2.md#updateintegrationconfiguration) |
| `UpdateNetworkConnector` | Updates a network connector. | [operations-2.md](operations-2.md#updatenetworkconnector) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `amplifygen3`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `amplifygen3`. | [shapes-2.md](shapes-2.md) |
