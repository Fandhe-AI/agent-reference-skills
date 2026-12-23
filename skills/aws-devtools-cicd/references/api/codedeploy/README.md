# AWS CodeDeploy API (codedeploy)

| Name | Description | Path |
|---|---|---|
| `AddTagsToOnPremisesInstances` | Adds tags to on-premises instances. | [operations-1.md](operations-1.md#addtagstoonpremisesinstances) |
| `BatchGetApplicationRevisions` | Gets information about one or more application revisions. | [operations-1.md](operations-1.md#batchgetapplicationrevisions) |
| `BatchGetApplications` | Gets information about one or more applications. | [operations-1.md](operations-1.md#batchgetapplications) |
| `BatchGetDeploymentGroups` | Gets information about one or more deployment groups. | [operations-1.md](operations-1.md#batchgetdeploymentgroups) |
| `BatchGetDeploymentInstances` | Returns an array of one or more instances associated with a deployment. | [operations-1.md](operations-1.md#batchgetdeploymentinstances) |
| `BatchGetDeploymentTargets` | Returns an array of one or more targets associated with a deployment. | [operations-1.md](operations-1.md#batchgetdeploymenttargets) |
| `BatchGetDeployments` | Gets information about one or more deployments. | [operations-1.md](operations-1.md#batchgetdeployments) |
| `BatchGetOnPremisesInstances` | Gets information about one or more on-premises instances. | [operations-1.md](operations-1.md#batchgetonpremisesinstances) |
| `ContinueDeployment` | For a blue/green deployment, starts the process of rerouting traffic from instances in the original environment to ... | [operations-1.md](operations-1.md#continuedeployment) |
| `CreateApplication` | Creates an application. | [operations-1.md](operations-1.md#createapplication) |
| `CreateDeployment` | Deploys an application revision through the specified deployment group. | [operations-1.md](operations-1.md#createdeployment) |
| `CreateDeploymentConfig` | Creates a deployment configuration. | [operations-1.md](operations-1.md#createdeploymentconfig) |
| `CreateDeploymentGroup` | Creates a deployment group to which application revisions are deployed. | [operations-1.md](operations-1.md#createdeploymentgroup) |
| `DeleteApplication` | Deletes an application. | [operations-1.md](operations-1.md#deleteapplication) |
| `DeleteDeploymentConfig` | Deletes a deployment configuration. | [operations-1.md](operations-1.md#deletedeploymentconfig) |
| `DeleteDeploymentGroup` | Deletes a deployment group. | [operations-1.md](operations-1.md#deletedeploymentgroup) |
| `DeleteGitHubAccountToken` | Deletes a GitHub account connection. | [operations-1.md](operations-1.md#deletegithubaccounttoken) |
| `DeleteResourcesByExternalId` | Deletes resources linked to an external ID. | [operations-1.md](operations-1.md#deleteresourcesbyexternalid) |
| `DeregisterOnPremisesInstance` | Deregisters an on-premises instance. | [operations-1.md](operations-1.md#deregisteronpremisesinstance) |
| `GetApplication` | Gets information about an application. | [operations-1.md](operations-1.md#getapplication) |
| `GetApplicationRevision` | Gets information about an application revision. | [operations-1.md](operations-1.md#getapplicationrevision) |
| `GetDeployment` | Gets information about a deployment. | [operations-1.md](operations-1.md#getdeployment) |
| `GetDeploymentConfig` | Gets information about a deployment configuration. | [operations-1.md](operations-1.md#getdeploymentconfig) |
| `GetDeploymentGroup` | Gets information about a deployment group. | [operations-1.md](operations-1.md#getdeploymentgroup) |
| `GetDeploymentInstance` | Gets information about an instance as part of a deployment. | [operations-1.md](operations-1.md#getdeploymentinstance) |
| `GetDeploymentTarget` | Returns information about a deployment target. | [operations-1.md](operations-1.md#getdeploymenttarget) |
| `GetOnPremisesInstance` | Gets information about an on-premises instance. | [operations-1.md](operations-1.md#getonpremisesinstance) |
| `ListApplicationRevisions` | Lists information about revisions for an application. | [operations-1.md](operations-1.md#listapplicationrevisions) |
| `ListApplications` | Lists the applications registered with the user or Amazon Web Services account. | [operations-1.md](operations-1.md#listapplications) |
| `ListDeploymentConfigs` | Lists the deployment configurations with the user or Amazon Web Services account. | [operations-1.md](operations-1.md#listdeploymentconfigs) |
| `ListDeploymentGroups` | Lists the deployment groups for an application registered with the Amazon Web Services user or Amazon Web Services ... | [operations-1.md](operations-1.md#listdeploymentgroups) |
| `ListDeploymentInstances` | Lists the instance for a deployment associated with the user or Amazon Web Services account. | [operations-1.md](operations-1.md#listdeploymentinstances) |
| `ListDeploymentTargets` | Returns an array of target IDs that are associated a deployment. | [operations-1.md](operations-1.md#listdeploymenttargets) |
| `ListDeployments` | Lists the deployments in a deployment group for an application registered with the user or Amazon Web Services account. | [operations-1.md](operations-1.md#listdeployments) |
| `ListGitHubAccountTokenNames` | Lists the names of stored connections to GitHub accounts. | [operations-1.md](operations-1.md#listgithubaccounttokennames) |
| `ListOnPremisesInstances` | Gets a list of names for one or more on-premises instances. | [operations-1.md](operations-1.md#listonpremisesinstances) |
| `ListTagsForResource` | Returns a list of tags for the resource identified by a specified Amazon Resource Name (ARN). | [operations-1.md](operations-1.md#listtagsforresource) |
| `PutLifecycleEventHookExecutionStatus` | Sets the result of a Lambda validation function. | [operations-1.md](operations-1.md#putlifecycleeventhookexecutionstatus) |
| `RegisterApplicationRevision` | Registers with CodeDeploy a revision for the specified application. | [operations-1.md](operations-1.md#registerapplicationrevision) |
| `RegisterOnPremisesInstance` | Registers an on-premises instance. | [operations-1.md](operations-1.md#registeronpremisesinstance) |
| `RemoveTagsFromOnPremisesInstances` | Removes one or more tags from one or more on-premises instances. | [operations-1.md](operations-1.md#removetagsfromonpremisesinstances) |
| `SkipWaitTimeForInstanceTermination` | In a blue/green deployment, overrides any specified wait time and starts terminating instances immediately after the ... | [operations-1.md](operations-1.md#skipwaittimeforinstancetermination) |
| `StopDeployment` | Attempts to stop an ongoing deployment, or a deployment that is waiting to start. | [operations-1.md](operations-1.md#stopdeployment) |
| `TagResource` | Associates the list of tags in the input `Tags` parameter with the resource identified by the `ResourceArn` input ... | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Disassociates a resource from a list of tags. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateApplication` | Changes the name of an application. | [operations-1.md](operations-1.md#updateapplication) |
| `UpdateDeploymentGroup` | Changes information about a deployment group. | [operations-1.md](operations-1.md#updatedeploymentgroup) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `codedeploy`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `codedeploy`. | [shapes-2.md](shapes-2.md) |
