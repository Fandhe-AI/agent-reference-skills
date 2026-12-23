# AWS CloudFormation API (cloudformation)

| Name | Description | Path |
|---|---|---|
| `ActivateOrganizationsAccess` | Activate trusted access with Organizations. | [operations-1.md](operations-1.md#activateorganizationsaccess) |
| `ActivateType` | Activates a public third-party extension, such as a resource or module, to make it available for use in stack templates ... | [operations-1.md](operations-1.md#activatetype) |
| `BatchDescribeTypeConfigurations` | Returns configuration data for the specified CloudFormation extensions, from the CloudFormation registry in your ... | [operations-1.md](operations-1.md#batchdescribetypeconfigurations) |
| `CancelUpdateStack` | Cancels an update on the specified stack. | [operations-1.md](operations-1.md#cancelupdatestack) |
| `ContinueUpdateRollback` | Continues rolling back a stack from `UPDATE_ROLLBACK_FAILED` to `UPDATE_ROLLBACK_COMPLETE` state. | [operations-1.md](operations-1.md#continueupdaterollback) |
| `CreateChangeSet` | Creates a list of changes that will be applied to a stack so that you can review the changes before executing them. | [operations-1.md](operations-1.md#createchangeset) |
| `CreateGeneratedTemplate` | Creates a template from existing resources that are not already managed with CloudFormation. | [operations-1.md](operations-1.md#creategeneratedtemplate) |
| `CreateStack` | Creates a stack as specified in the template. | [operations-1.md](operations-1.md#createstack) |
| `CreateStackInstances` | Creates stack instances for the specified accounts, within the specified Amazon Web Services Regions. | [operations-1.md](operations-1.md#createstackinstances) |
| `CreateStackRefactor` | Creates a refactor across multiple stacks, with the list of stacks and resources that are affected. | [operations-1.md](operations-1.md#createstackrefactor) |
| `CreateStackSet` | Creates a StackSet. | [operations-1.md](operations-1.md#createstackset) |
| `DeactivateOrganizationsAccess` | Deactivates trusted access with Organizations. | [operations-1.md](operations-1.md#deactivateorganizationsaccess) |
| `DeactivateType` | Deactivates a public third-party extension, such as a resource or module, or a CloudFormation Hook when you no longer ... | [operations-1.md](operations-1.md#deactivatetype) |
| `DeleteChangeSet` | Deletes the specified change set. | [operations-1.md](operations-1.md#deletechangeset) |
| `DeleteGeneratedTemplate` | Deleted a generated template. | [operations-1.md](operations-1.md#deletegeneratedtemplate) |
| `DeleteStack` | Deletes a specified stack. | [operations-1.md](operations-1.md#deletestack) |
| `DeleteStackInstances` | Deletes stack instances for the specified accounts, in the specified Amazon Web Services Regions. | [operations-1.md](operations-1.md#deletestackinstances) |
| `DeleteStackSet` | Deletes a StackSet. | [operations-1.md](operations-1.md#deletestackset) |
| `DeregisterType` | Marks an extension or extension version as `DEPRECATED` in the CloudFormation registry, removing it from active use. | [operations-1.md](operations-1.md#deregistertype) |
| `DescribeAccountLimits` | Retrieves your account's CloudFormation limits, such as the maximum number of stacks that you can create in your ... | [operations-1.md](operations-1.md#describeaccountlimits) |
| `DescribeChangeSet` | Returns the inputs for the change set and a list of changes that CloudFormation will make if you execute the change set. | [operations-1.md](operations-1.md#describechangeset) |
| `DescribeChangeSetHooks` | Returns Hook-related information for the change set and a list of changes that CloudFormation makes when you run the ... | [operations-1.md](operations-1.md#describechangesethooks) |
| `DescribeEvents` | Returns CloudFormation events based on flexible query criteria. | [operations-1.md](operations-1.md#describeevents) |
| `DescribeGeneratedTemplate` | Describes a generated template. | [operations-1.md](operations-1.md#describegeneratedtemplate) |
| `DescribeOrganizationsAccess` | Retrieves information about the account's `OrganizationAccess` status. | [operations-1.md](operations-1.md#describeorganizationsaccess) |
| `DescribePublisher` | Returns information about a CloudFormation extension publisher. | [operations-1.md](operations-1.md#describepublisher) |
| `DescribeResourceScan` | Describes details of a resource scan. | [operations-1.md](operations-1.md#describeresourcescan) |
| `DescribeStackDriftDetectionStatus` | Returns information about a stack drift detection operation. | [operations-1.md](operations-1.md#describestackdriftdetectionstatus) |
| `DescribeStackEvents` | Returns all stack related events for a specified stack in reverse chronological order. | [operations-1.md](operations-1.md#describestackevents) |
| `DescribeStackInstance` | Returns the stack instance that's associated with the specified StackSet, Amazon Web Services account, and Amazon Web ... | [operations-1.md](operations-1.md#describestackinstance) |
| `DescribeStackRefactor` | Describes the stack refactor status. | [operations-1.md](operations-1.md#describestackrefactor) |
| `DescribeStackResource` | Returns a description of the specified resource in the specified stack. | [operations-1.md](operations-1.md#describestackresource) |
| `DescribeStackResourceDrifts` | Returns drift information for the resources that have been checked for drift in the specified stack. | [operations-1.md](operations-1.md#describestackresourcedrifts) |
| `DescribeStackResources` | Returns Amazon Web Services resource descriptions for running and deleted stacks. | [operations-1.md](operations-1.md#describestackresources) |
| `DescribeStackSet` | Returns the description of the specified StackSet. | [operations-1.md](operations-1.md#describestackset) |
| `DescribeStackSetOperation` | Returns the description of the specified StackSet operation. | [operations-1.md](operations-1.md#describestacksetoperation) |
| `DescribeStacks` | Returns the description for the specified stack; if no stack name was specified, then it returns the description for ... | [operations-1.md](operations-1.md#describestacks) |
| `DescribeType` | Returns detailed information about an extension from the CloudFormation registry in your current account and Region. | [operations-1.md](operations-1.md#describetype) |
| `DescribeTypeRegistration` | Returns information about an extension's registration, including its current status and type and version identifiers. | [operations-1.md](operations-1.md#describetyperegistration) |
| `DetectStackDrift` | Detects whether a stack's actual configuration differs, or has drifted, from its expected configuration, as defined in ... | [operations-1.md](operations-1.md#detectstackdrift) |
| `DetectStackResourceDrift` | Returns information about whether a resource's actual configuration differs, or has drifted, from its expected ... | [operations-1.md](operations-1.md#detectstackresourcedrift) |
| `DetectStackSetDrift` | Detect drift on a StackSet. | [operations-1.md](operations-1.md#detectstacksetdrift) |
| `EstimateTemplateCost` | Returns the estimated monthly cost of a template. | [operations-1.md](operations-1.md#estimatetemplatecost) |
| `ExecuteChangeSet` | Updates a stack using the input information that was provided when the specified change set was created. | [operations-1.md](operations-1.md#executechangeset) |
| `ExecuteStackRefactor` | Executes the stack refactor operation. | [operations-1.md](operations-1.md#executestackrefactor) |
| `GetGeneratedTemplate` | Retrieves a generated template. | [operations-1.md](operations-1.md#getgeneratedtemplate) |
| `GetHookResult` | Retrieves detailed information and remediation guidance for a Hook invocation result. | [operations-1.md](operations-1.md#gethookresult) |
| `GetStackPolicy` | Returns the stack policy for a specified stack. | [operations-1.md](operations-1.md#getstackpolicy) |
| `GetTemplate` | Returns the template body for a specified stack. | [operations-1.md](operations-1.md#gettemplate) |
| `GetTemplateSummary` | Returns information about a new or existing template. | [operations-1.md](operations-1.md#gettemplatesummary) |
| `ImportStacksToStackSet` | Import existing stacks into a new StackSets. | [operations-1.md](operations-1.md#importstackstostackset) |
| `ListChangeSets` | Returns the ID and status of each active change set for a stack. | [operations-1.md](operations-1.md#listchangesets) |
| `DeleteTypePolicy` | Deletes the type policy for a private resource type. | [operations-2.md](operations-2.md#deletetypepolicy) |
| `GetTypePolicy` | Returns the type policy for a private resource type. | [operations-2.md](operations-2.md#gettypepolicy) |
| `ListExports` | Lists all exported output values in the account and Region in which you call this action. | [operations-2.md](operations-2.md#listexports) |
| `ListGeneratedTemplates` | Lists your generated templates in this Region. | [operations-2.md](operations-2.md#listgeneratedtemplates) |
| `ListHookResults` | Returns summaries of invoked Hooks. | [operations-2.md](operations-2.md#listhookresults) |
| `ListImports` | Lists all stacks that are importing an exported output value. | [operations-2.md](operations-2.md#listimports) |
| `ListResourceScanRelatedResources` | Lists the related resources for a list of resources from a resource scan. | [operations-2.md](operations-2.md#listresourcescanrelatedresources) |
| `ListResourceScanResources` | Lists the resources from a resource scan. | [operations-2.md](operations-2.md#listresourcescanresources) |
| `ListResourceScans` | List the resource scans from newest to oldest. | [operations-2.md](operations-2.md#listresourcescans) |
| `ListStackInstanceResourceDrifts` | Returns drift information for resources in a stack instance. | [operations-2.md](operations-2.md#liststackinstanceresourcedrifts) |
| `ListStackInstances` | Returns summary information about stack instances that are associated with the specified StackSet. | [operations-2.md](operations-2.md#liststackinstances) |
| `ListStackRefactorActions` | Lists the stack refactor actions that will be taken after calling the ExecuteStackRefactor action. | [operations-2.md](operations-2.md#liststackrefactoractions) |
| `ListStackRefactors` | Lists all account stack refactor operations and their statuses. | [operations-2.md](operations-2.md#liststackrefactors) |
| `ListStackResources` | Returns descriptions of all resources of the specified stack. | [operations-2.md](operations-2.md#liststackresources) |
| `ListStackSetAutoDeploymentTargets` | Returns summary information about deployment targets for a StackSet. | [operations-2.md](operations-2.md#liststacksetautodeploymenttargets) |
| `ListStackSetOperationResults` | Returns summary information about the results of a StackSet operation. | [operations-2.md](operations-2.md#liststacksetoperationresults) |
| `ListStackSetOperations` | Returns summary information about operations performed on a StackSet. | [operations-2.md](operations-2.md#liststacksetoperations) |
| `ListStackSets` | Returns summary information about StackSets that are associated with the user. | [operations-2.md](operations-2.md#liststacksets) |
| `ListStacks` | Returns the summary information for stacks whose status matches the specified `StackStatusFilter`. | [operations-2.md](operations-2.md#liststacks) |
| `ListTypeRegistrations` | Returns a list of registration tokens for the specified extension(s). | [operations-2.md](operations-2.md#listtyperegistrations) |
| `ListTypeVersions` | Returns summary information about the versions of an extension. | [operations-2.md](operations-2.md#listtypeversions) |
| `ListTypes` | Returns summary information about all extensions, including your private resource types, modules, and Hooks as well as ... | [operations-2.md](operations-2.md#listtypes) |
| `PublishType` | Publishes the specified extension to the CloudFormation registry as a public extension in this Region. | [operations-2.md](operations-2.md#publishtype) |
| `PutTypePolicy` | Creates or replaces the type policy for a private resource type. | [operations-2.md](operations-2.md#puttypepolicy) |
| `RecordHandlerProgress` | Reports progress of a resource handler to CloudFormation. | [operations-2.md](operations-2.md#recordhandlerprogress) |
| `RegisterPublisher` | Registers your account as a publisher of public extensions in the CloudFormation registry. | [operations-2.md](operations-2.md#registerpublisher) |
| `RegisterType` | Registers an extension with the CloudFormation service. | [operations-2.md](operations-2.md#registertype) |
| `RemoveAlias` | Removes an alias from a stack. | [operations-2.md](operations-2.md#removealias) |
| `RollbackStack` | When specifying `RollbackStack`, you preserve the state of previously provisioned resources when an operation fails. | [operations-2.md](operations-2.md#rollbackstack) |
| `SetAlias` | Assigns an alias to an existing stack. | [operations-2.md](operations-2.md#setalias) |
| `SetStackPolicy` | Sets a stack policy for a specified stack. | [operations-2.md](operations-2.md#setstackpolicy) |
| `SetTypeConfiguration` | Specifies the configuration data for a CloudFormation extension, such as a resource or Hook, in the given account and ... | [operations-2.md](operations-2.md#settypeconfiguration) |
| `SetTypeDefaultVersion` | Specify the default version of an extension. | [operations-2.md](operations-2.md#settypedefaultversion) |
| `SignalResource` | Sends a signal to the specified resource with a success or failure status. | [operations-2.md](operations-2.md#signalresource) |
| `StartResourceScan` | Starts a scan of the resources in this account in this Region. | [operations-2.md](operations-2.md#startresourcescan) |
| `StopStackSetOperation` | Stops an in-progress operation on a StackSet and its associated stack instances. | [operations-2.md](operations-2.md#stopstacksetoperation) |
| `TestType` | Tests a registered extension to make sure it meets all necessary requirements for being published in the CloudFormation ... | [operations-2.md](operations-2.md#testtype) |
| `UpdateGeneratedTemplate` | Updates a generated template. | [operations-2.md](operations-2.md#updategeneratedtemplate) |
| `UpdateStack` | Updates a stack as specified in the template. | [operations-2.md](operations-2.md#updatestack) |
| `UpdateStackInstances` | Updates the parameter values for stack instances for the specified accounts, within the specified Amazon Web Services ... | [operations-2.md](operations-2.md#updatestackinstances) |
| `UpdateStackSet` | Updates the StackSet and associated stack instances in the specified accounts and Amazon Web Services Regions. | [operations-2.md](operations-2.md#updatestackset) |
| `UpdateTerminationProtection` | Updates termination protection for the specified stack. | [operations-2.md](operations-2.md#updateterminationprotection) |
| `ValidateTemplate` | Validates a specified template. | [operations-2.md](operations-2.md#validatetemplate) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `cloudformation`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `cloudformation`. | [shapes-2.md](shapes-2.md) |
