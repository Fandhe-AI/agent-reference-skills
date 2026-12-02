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
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `cloudformation`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `cloudformation`. | [shapes-2.md](shapes-2.md) |
