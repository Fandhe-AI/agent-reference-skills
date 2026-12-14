# Amazon EC2 Container Service API (ecs)

| Name | Description | Path |
|---|---|---|
| `AssociateGatewayWithCluster` | Associates a gateway with an Amazon ECS cluster. | [operations-1.md](operations-1.md#associategatewaywithcluster) |
| `ContinueServiceDeployment` | Continues or rolls back an Amazon ECS service deployment that is paused at a lifecycle hook. | [operations-1.md](operations-1.md#continueservicedeployment) |
| `CreateCapacityProvider` | Creates a capacity provider. | [operations-1.md](operations-1.md#createcapacityprovider) |
| `CreateCluster` | Creates a new Amazon ECS cluster. | [operations-1.md](operations-1.md#createcluster) |
| `CreateDaemon` | Creates a new daemon in the specified cluster and capacity providers. | [operations-1.md](operations-1.md#createdaemon) |
| `CreateExpressGatewayService` | Creates an Express service that simplifies deploying containerized web applications on Amazon ECS with managed Amazon ... | [operations-1.md](operations-1.md#createexpressgatewayservice) |
| `CreateGateway` | Creates a gateway. | [operations-1.md](operations-1.md#creategateway) |
| `CreateService` | Runs and maintains your desired number of tasks from a specified task definition. | [operations-1.md](operations-1.md#createservice) |
| `CreateTaskSet` | Create a task set in the specified cluster and service. | [operations-1.md](operations-1.md#createtaskset) |
| `DeleteAccountSetting` | Disables an account setting for a specified user, role, or the root user for an account. | [operations-1.md](operations-1.md#deleteaccountsetting) |
| `DeleteAttributes` | Deletes one or more custom attributes from an Amazon ECS resource. | [operations-1.md](operations-1.md#deleteattributes) |
| `DeleteCapacityProvider` | Deletes the specified capacity provider. | [operations-1.md](operations-1.md#deletecapacityprovider) |
| `DeleteCluster` | Deletes the specified cluster. | [operations-1.md](operations-1.md#deletecluster) |
| `DeleteDaemon` | Deletes the specified daemon. | [operations-1.md](operations-1.md#deletedaemon) |
| `DeleteDaemonTaskDefinition` | Deletes the specified daemon task definition. | [operations-1.md](operations-1.md#deletedaemontaskdefinition) |
| `DeleteExpressGatewayService` | Deletes an Express service and removes all associated Amazon Web Services resources. | [operations-1.md](operations-1.md#deleteexpressgatewayservice) |
| `DeleteGateway` | Deletes a gateway. | [operations-1.md](operations-1.md#deletegateway) |
| `DeleteService` | Deletes a specified service within a cluster. | [operations-1.md](operations-1.md#deleteservice) |
| `DeleteTaskDefinitions` | Deletes one or more task definitions. | [operations-1.md](operations-1.md#deletetaskdefinitions) |
| `DeleteTaskSet` | Deletes a specified task set within a service. | [operations-1.md](operations-1.md#deletetaskset) |
| `DeregisterContainerInstance` | Deregisters an Amazon ECS container instance from the specified cluster. | [operations-1.md](operations-1.md#deregistercontainerinstance) |
| `DeregisterTaskDefinition` | Deregisters the specified task definition by family and revision. | [operations-1.md](operations-1.md#deregistertaskdefinition) |
| `DescribeCapacityProviders` | Describes one or more of your capacity providers. | [operations-2.md](operations-2.md#describecapacityproviders) |
| `DescribeClusters` | Describes one or more of your clusters. | [operations-2.md](operations-2.md#describeclusters) |
| `DescribeContainerInstances` | Describes one or more container instances. | [operations-2.md](operations-2.md#describecontainerinstances) |
| `DescribeDaemon` | Describes the specified daemon. | [operations-2.md](operations-2.md#describedaemon) |
| `DescribeDaemonDeployments` | Describes one or more of your daemon deployments. | [operations-2.md](operations-2.md#describedaemondeployments) |
| `DescribeDaemonRevisions` | Describes one or more of your daemon revisions. | [operations-2.md](operations-2.md#describedaemonrevisions) |
| `DescribeDaemonTaskDefinition` | Describes a daemon task definition. | [operations-2.md](operations-2.md#describedaemontaskdefinition) |
| `DescribeExpressGatewayService` | Retrieves detailed information about an Express service, including current status, configuration, managed ... | [operations-2.md](operations-2.md#describeexpressgatewayservice) |
| `DescribeGateway` | Describes a gateway, including its configuration, status, and the type-specific infrastructure settings that it uses. | [operations-2.md](operations-2.md#describegateway) |
| `DescribeGatewayResources` | Returns the infrastructure that a gateway has created and manages, so that you can follow the traffic path from ... | [operations-2.md](operations-2.md#describegatewayresources) |
| `DescribeGatewayRoute` | Describes a gateway route, including its status, the service it routes traffic to, and the service-specific ... | [operations-2.md](operations-2.md#describegatewayroute) |
| `DescribeServiceDeployments` | Describes one or more of your service deployments. | [operations-2.md](operations-2.md#describeservicedeployments) |
| `DescribeServiceRevisions` | Describes one or more service revisions. | [operations-2.md](operations-2.md#describeservicerevisions) |
| `DescribeServices` | Describes the specified services running in your cluster. | [operations-2.md](operations-2.md#describeservices) |
| `DescribeTaskDefinition` | Describes a task definition. | [operations-2.md](operations-2.md#describetaskdefinition) |
| `DescribeTaskSets` | Describes the task sets in the specified cluster and service. | [operations-2.md](operations-2.md#describetasksets) |
| `DescribeTasks` | Describes a specified task or tasks. | [operations-2.md](operations-2.md#describetasks) |
| `DisassociateGatewayFromCluster` | Removes the association between a gateway and an Amazon ECS cluster. | [operations-2.md](operations-2.md#disassociategatewayfromcluster) |
| `DiscoverPollEndpoint` | Returns an endpoint for the Amazon ECS agent to poll for updates. | [operations-2.md](operations-2.md#discoverpollendpoint) |
| `ExecuteCommand` | Runs a command remotely on a container within a task. | [operations-3.md](operations-3.md#executecommand) |
| `GetTaskProtection` | Retrieves the protection status of tasks in an Amazon ECS service. | [operations-3.md](operations-3.md#gettaskprotection) |
| `ListAccountSettings` | Lists the account settings for a specified principal. | [operations-3.md](operations-3.md#listaccountsettings) |
| `ListAttributes` | Lists the attributes for Amazon ECS resources within a specified target type and cluster. | [operations-3.md](operations-3.md#listattributes) |
| `ListClusters` | Returns a list of existing clusters. | [operations-3.md](operations-3.md#listclusters) |
| `ListContainerInstances` | Returns a list of container instances in a specified cluster. | [operations-3.md](operations-3.md#listcontainerinstances) |
| `ListDaemonDeployments` | Returns a list of daemon deployments for a specified daemon. | [operations-3.md](operations-3.md#listdaemondeployments) |
| `ListDaemonTaskDefinitions` | Returns a list of daemon task definitions that are registered to your account. | [operations-3.md](operations-3.md#listdaemontaskdefinitions) |
| `ListDaemons` | Returns a list of daemons. | [operations-3.md](operations-3.md#listdaemons) |
| `ListGatewayClusterAssociations` | Returns a list of the associations between gateways and clusters. | [operations-3.md](operations-3.md#listgatewayclusterassociations) |
| `ListGatewayRoutes` | Returns a list of gateway routes. | [operations-3.md](operations-3.md#listgatewayroutes) |
| `ListGateways` | Returns a list of gateways in your account. | [operations-3.md](operations-3.md#listgateways) |
| `ListServiceDeployments` | This operation lists all the service deployments that meet the specified filter criteria. | [operations-3.md](operations-3.md#listservicedeployments) |
| `ListServices` | Returns a list of services. | [operations-3.md](operations-3.md#listservices) |
| `ListServicesByNamespace` | This operation lists all of the services that are associated with a Cloud Map namespace. | [operations-3.md](operations-3.md#listservicesbynamespace) |
| `ListTagsForResource` | List the tags for an Amazon ECS resource. | [operations-3.md](operations-3.md#listtagsforresource) |
| `ListTaskDefinitionFamilies` | Returns a list of task definition families that are registered to your account. | [operations-3.md](operations-3.md#listtaskdefinitionfamilies) |
| `ListTaskDefinitions` | Returns a list of task definitions that are registered to your account. | [operations-3.md](operations-3.md#listtaskdefinitions) |
| `ListTasks` | Returns a list of tasks. | [operations-3.md](operations-3.md#listtasks) |
| `PutAccountSetting` | Modifies an account setting. | [operations-3.md](operations-3.md#putaccountsetting) |
| `PutAccountSettingDefault` | Modifies an account setting for all users on an account for whom no individual account setting has been specified. | [operations-3.md](operations-3.md#putaccountsettingdefault) |
| `PutAttributes` | Create or update an attribute on an Amazon ECS resource. | [operations-3.md](operations-3.md#putattributes) |
| `PutClusterCapacityProviders` | Modifies the available capacity providers and the default capacity provider strategy for a cluster. | [operations-4.md](operations-4.md#putclustercapacityproviders) |
| `RegisterContainerInstance` | Registers an EC2 instance into the specified cluster. | [operations-4.md](operations-4.md#registercontainerinstance) |
| `RegisterDaemonTaskDefinition` | Registers a new daemon task definition from the supplied `family` and `containerDefinitions`. | [operations-4.md](operations-4.md#registerdaemontaskdefinition) |
| `RegisterTaskDefinition` | Registers a new task definition from the supplied `family` and `containerDefinitions`. | [operations-4.md](operations-4.md#registertaskdefinition) |
| `RunTask` | Starts a new task using the specified task definition. | [operations-4.md](operations-4.md#runtask) |
| `StartTask` | Starts a new task from the specified task definition on the specified container instance or instances. | [operations-4.md](operations-4.md#starttask) |
| `StopServiceDeployment` | Stops an ongoing service deployment. | [operations-4.md](operations-4.md#stopservicedeployment) |
| `StopTask` | Stops a running task. | [operations-4.md](operations-4.md#stoptask) |
| `SubmitAttachmentStateChanges` | Sent to acknowledge that an attachment changed states. | [operations-4.md](operations-4.md#submitattachmentstatechanges) |
| `SubmitContainerStateChange` | Sent to acknowledge that a container changed states. | [operations-4.md](operations-4.md#submitcontainerstatechange) |
| `SubmitTaskStateChange` | Sent to acknowledge that a task changed states. | [operations-4.md](operations-4.md#submittaskstatechange) |
| `TagResource` | Associates the specified tags to a resource with the specified `resourceArn`. | [operations-4.md](operations-4.md#tagresource) |
| `UntagResource` | Deletes specified tags from a resource. | [operations-4.md](operations-4.md#untagresource) |
| `UpdateCapacityProvider` | Modifies the parameters for a capacity provider. | [operations-4.md](operations-4.md#updatecapacityprovider) |
| `UpdateCluster` | Updates the cluster. | [operations-4.md](operations-4.md#updatecluster) |
| `UpdateClusterSettings` | Modifies the settings to use for a cluster. | [operations-4.md](operations-4.md#updateclustersettings) |
| `UpdateContainerAgent` | Updates the Amazon ECS container agent on a specified container instance. | [operations-4.md](operations-4.md#updatecontaineragent) |
| `UpdateContainerInstancesState` | Modifies the status of an Amazon ECS container instance. | [operations-5.md](operations-5.md#updatecontainerinstancesstate) |
| `UpdateDaemon` | Updates the specified daemon. | [operations-5.md](operations-5.md#updatedaemon) |
| `UpdateExpressGatewayService` | Updates an existing Express service configuration. | [operations-5.md](operations-5.md#updateexpressgatewayservice) |
| `UpdateGateway` | Modifies the configuration of a gateway. | [operations-5.md](operations-5.md#updategateway) |
| `UpdateService` | Modifies the parameters of a service. | [operations-5.md](operations-5.md#updateservice) |
| `UpdateServicePrimaryTaskSet` | Modifies which task set in a service is the primary task set. | [operations-5.md](operations-5.md#updateserviceprimarytaskset) |
| `UpdateTaskProtection` | Updates the protection status of a task. | [operations-5.md](operations-5.md#updatetaskprotection) |
| `UpdateTaskSet` | Modifies a task set. | [operations-5.md](operations-5.md#updatetaskset) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `ecs`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `ecs`. | [shapes-2.md](shapes-2.md) |
| Data types (shapes-3) | Structures, unions, enums and errors referenced by the operations of `ecs`. | [shapes-3.md](shapes-3.md) |
| Data types (shapes-4) | Structures, unions, enums and errors referenced by the operations of `ecs`. | [shapes-4.md](shapes-4.md) |
