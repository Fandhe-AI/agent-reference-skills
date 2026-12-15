# AWS Elastic Beanstalk API (elastic-beanstalk)

| Name | Description | Path |
|---|---|---|
| `AbortEnvironmentUpdate` | Cancels in-progress environment configuration update or application version deployment. | [operations-1.md](operations-1.md#abortenvironmentupdate) |
| `ApplyEnvironmentManagedAction` | Applies a scheduled managed action immediately. | [operations-1.md](operations-1.md#applyenvironmentmanagedaction) |
| `AssociateEnvironmentOperationsRole` | Add or change the operations role used by an environment. | [operations-1.md](operations-1.md#associateenvironmentoperationsrole) |
| `CheckDNSAvailability` | Checks if the specified CNAME is available. | [operations-1.md](operations-1.md#checkdnsavailability) |
| `ComposeEnvironments` | Create or update a group of environments that each run a separate component of a single application. | [operations-1.md](operations-1.md#composeenvironments) |
| `CreateApplication` | Creates an application that has one configuration template named `default` and no application versions. | [operations-1.md](operations-1.md#createapplication) |
| `CreateApplicationVersion` | Creates an application version for the specified application. | [operations-1.md](operations-1.md#createapplicationversion) |
| `CreateConfigurationTemplate` | Creates an Elastic Beanstalk configuration template, associated with a specific Elastic Beanstalk application. | [operations-1.md](operations-1.md#createconfigurationtemplate) |
| `CreateEnvironment` | Launches an Elastic Beanstalk environment for the specified application using the specified configuration. | [operations-1.md](operations-1.md#createenvironment) |
| `CreatePlatformVersion` | Create a new version of your custom platform. | [operations-1.md](operations-1.md#createplatformversion) |
| `CreateStorageLocation` | Creates a bucket in Amazon S3 to store application versions, logs, and other files used by Elastic Beanstalk ... | [operations-1.md](operations-1.md#createstoragelocation) |
| `DeleteApplication` | Deletes the specified application along with all associated versions and configurations. | [operations-1.md](operations-1.md#deleteapplication) |
| `DeleteApplicationVersion` | Deletes the specified version from the specified application. | [operations-1.md](operations-1.md#deleteapplicationversion) |
| `DeleteConfigurationTemplate` | Deletes the specified configuration template. | [operations-1.md](operations-1.md#deleteconfigurationtemplate) |
| `DeleteEnvironmentConfiguration` | Deletes the draft configuration associated with the running environment. | [operations-1.md](operations-1.md#deleteenvironmentconfiguration) |
| `DeletePlatformVersion` | Deletes the specified version of a custom platform. | [operations-1.md](operations-1.md#deleteplatformversion) |
| `DescribeAccountAttributes` | Returns attributes related to Elastic Beanstalk that are associated with the calling Amazon Web Services account. | [operations-1.md](operations-1.md#describeaccountattributes) |
| `DescribeApplicationVersions` | Retrieve a list of application versions. | [operations-1.md](operations-1.md#describeapplicationversions) |
| `DescribeApplications` | Returns the descriptions of existing applications. | [operations-1.md](operations-1.md#describeapplications) |
| `DescribeConfigurationOptions` | Describes the configuration options that are used in a particular configuration template or environment, or that a ... | [operations-1.md](operations-1.md#describeconfigurationoptions) |
| `DescribeConfigurationSettings` | Returns a description of the settings for the specified configuration set, that is, either a configuration template or ... | [operations-1.md](operations-1.md#describeconfigurationsettings) |
| `DescribeEnvironmentHealth` | Returns information about the overall health of the specified environment. | [operations-1.md](operations-1.md#describeenvironmenthealth) |
| `DescribeEnvironmentManagedActionHistory` | Lists an environment's completed and failed managed actions. | [operations-1.md](operations-1.md#describeenvironmentmanagedactionhistory) |
| `DescribeEnvironmentManagedActions` | Lists an environment's upcoming and in-progress managed actions. | [operations-1.md](operations-1.md#describeenvironmentmanagedactions) |
| `DescribeEnvironmentResources` | Returns Amazon Web Services resources for this environment. | [operations-1.md](operations-1.md#describeenvironmentresources) |
| `DescribeEnvironments` | Returns descriptions for existing environments. | [operations-1.md](operations-1.md#describeenvironments) |
| `DescribeEvents` | Returns list of event descriptions matching criteria up to the last 6 weeks. | [operations-1.md](operations-1.md#describeevents) |
| `DescribeInstancesHealth` | Retrieves detailed information about the health of instances in your Elastic Beanstalk environments. | [operations-1.md](operations-1.md#describeinstanceshealth) |
| `DescribePlatformVersion` | Describes a platform version. | [operations-1.md](operations-1.md#describeplatformversion) |
| `DisassociateEnvironmentOperationsRole` | Disassociate the operations role from an environment. | [operations-1.md](operations-1.md#disassociateenvironmentoperationsrole) |
| `ListAvailableSolutionStacks` | Returns a list of the available solution stack names, with the public version first and then in reverse chronological ... | [operations-1.md](operations-1.md#listavailablesolutionstacks) |
| `ListPlatformBranches` | Lists the platform branches available for your account in an Amazon Web Services Region. | [operations-1.md](operations-1.md#listplatformbranches) |
| `ListPlatformVersions` | Lists the platform versions available for your account in an Amazon Web Services Region. | [operations-2.md](operations-2.md#listplatformversions) |
| `ListTagsForResource` | Return the tags applied to an Elastic Beanstalk resource. | [operations-2.md](operations-2.md#listtagsforresource) |
| `RebuildEnvironment` | Deletes and recreates all of the Amazon Web Services resources (for example: the Auto Scaling group, load balancer, ... | [operations-2.md](operations-2.md#rebuildenvironment) |
| `RequestEnvironmentInfo` | Initiates a request to compile the specified type of information of the deployed environment. | [operations-2.md](operations-2.md#requestenvironmentinfo) |
| `RestartAppServer` | Causes the environment to restart the application container server running on each Amazon EC2 instance. | [operations-2.md](operations-2.md#restartappserver) |
| `RetrieveEnvironmentInfo` | Retrieves the compiled information from a RequestEnvironmentInfo request. | [operations-2.md](operations-2.md#retrieveenvironmentinfo) |
| `SwapEnvironmentCNAMEs` | Swaps the CNAMEs of two environments. | [operations-2.md](operations-2.md#swapenvironmentcnames) |
| `TerminateEnvironment` | Terminates the specified environment. | [operations-2.md](operations-2.md#terminateenvironment) |
| `UpdateApplication` | Updates the specified application to have the specified properties. | [operations-2.md](operations-2.md#updateapplication) |
| `UpdateApplicationResourceLifecycle` | Modifies lifecycle settings for an application. | [operations-2.md](operations-2.md#updateapplicationresourcelifecycle) |
| `UpdateApplicationVersion` | Updates the specified application version to have the specified properties. | [operations-2.md](operations-2.md#updateapplicationversion) |
| `UpdateConfigurationTemplate` | Updates the specified configuration template to have the specified properties or configuration option values. | [operations-2.md](operations-2.md#updateconfigurationtemplate) |
| `UpdateEnvironment` | Updates the environment description, deploys a new application version, updates the configuration settings to an ... | [operations-2.md](operations-2.md#updateenvironment) |
| `UpdateTagsForResource` | Update the list of tags applied to an Elastic Beanstalk resource. | [operations-2.md](operations-2.md#updatetagsforresource) |
| `ValidateConfigurationSettings` | Takes a set of configuration settings and either a configuration template or environment, and determines whether those ... | [operations-2.md](operations-2.md#validateconfigurationsettings) |
| Data types | Structures, unions, enums and errors referenced by the operations of `elastic-beanstalk`. | [shapes-1.md](shapes-1.md) |
