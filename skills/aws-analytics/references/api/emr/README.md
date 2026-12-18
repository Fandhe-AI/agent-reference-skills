# Amazon EMR API (emr)

| Name | Description | Path |
|---|---|---|
| `AddInstanceFleet` | Adds an instance fleet to a running cluster. | [operations-1.md](operations-1.md#addinstancefleet) |
| `AddInstanceGroups` | Adds one or more instance groups to a running cluster. | [operations-1.md](operations-1.md#addinstancegroups) |
| `AddJobFlowSteps` | AddJobFlowSteps adds new steps to a running cluster. | [operations-1.md](operations-1.md#addjobflowsteps) |
| `AddTags` | Adds tags to an Amazon EMR resource, such as a cluster or an Amazon EMR Studio. | [operations-1.md](operations-1.md#addtags) |
| `CancelSteps` | Cancels a pending step or steps in a running cluster. | [operations-1.md](operations-1.md#cancelsteps) |
| `CreatePersistentAppUI` | Creates a persistent application user interface. | [operations-1.md](operations-1.md#createpersistentappui) |
| `CreateSecurityConfiguration` | Creates a security configuration, which is stored in the service and can be specified when a cluster is created. | [operations-1.md](operations-1.md#createsecurityconfiguration) |
| `CreateStudio` | Creates a new Amazon EMR Studio. | [operations-1.md](operations-1.md#createstudio) |
| `CreateStudioSessionMapping` | Maps a user or group to the Amazon EMR Studio specified by `StudioId`, and applies a session policy to refine Studio ... | [operations-1.md](operations-1.md#createstudiosessionmapping) |
| `DeleteSecurityConfiguration` | Deletes a security configuration. | [operations-1.md](operations-1.md#deletesecurityconfiguration) |
| `DeleteStudio` | Removes an Amazon EMR Studio from the Studio metadata store. | [operations-1.md](operations-1.md#deletestudio) |
| `DeleteStudioSessionMapping` | Removes a user or group from an Amazon EMR Studio. | [operations-1.md](operations-1.md#deletestudiosessionmapping) |
| `DescribeCluster` | Provides cluster-level details including status, hardware and software configuration, VPC settings, and so on. | [operations-1.md](operations-1.md#describecluster) |
| `DescribeJobFlows` | This API is no longer supported and will eventually be removed. | [operations-1.md](operations-1.md#describejobflows) |
| `DescribeNotebookExecution` | Provides details of a notebook execution. | [operations-1.md](operations-1.md#describenotebookexecution) |
| `DescribePersistentAppUI` | Describes a persistent application user interface. | [operations-1.md](operations-1.md#describepersistentappui) |
| `DescribeReleaseLabel` | Provides Amazon EMR release label details, such as the releases available the Region where the API request is run, and ... | [operations-1.md](operations-1.md#describereleaselabel) |
| `DescribeSecurityConfiguration` | Provides the details of a security configuration by returning the configuration JSON. | [operations-1.md](operations-1.md#describesecurityconfiguration) |
| `DescribeStep` | Provides more detail about the cluster step. | [operations-1.md](operations-1.md#describestep) |
| `DescribeStudio` | Returns details for the specified Amazon EMR Studio including ID, Name, VPC, Studio access URL, and so on. | [operations-1.md](operations-1.md#describestudio) |
| `GetAutoTerminationPolicy` | Returns the auto-termination policy for an Amazon EMR cluster. | [operations-1.md](operations-1.md#getautoterminationpolicy) |
| `GetBlockPublicAccessConfiguration` | Returns the Amazon EMR block public access configuration for your Amazon Web Services account in the current Region. | [operations-1.md](operations-1.md#getblockpublicaccessconfiguration) |
| `GetClusterSessionCredentials` | Provides temporary, HTTP basic credentials that are associated with a given runtime IAM role and used by a cluster with ... | [operations-1.md](operations-1.md#getclustersessioncredentials) |
| `GetManagedScalingPolicy` | Fetches the attached managed scaling policy for an Amazon EMR cluster. | [operations-1.md](operations-1.md#getmanagedscalingpolicy) |
| `GetOnClusterAppUIPresignedURL` | The presigned URL properties for the cluster's application user interface. | [operations-1.md](operations-1.md#getonclusterappuipresignedurl) |
| `GetPersistentAppUIPresignedURL` | The presigned URL properties for the cluster's application user interface. | [operations-1.md](operations-1.md#getpersistentappuipresignedurl) |
| `GetSession` | Returns detailed information about a session. | [operations-1.md](operations-1.md#getsession) |
| `GetSessionEndpoint` | Returns the Spark Connect endpoint URL and a time-limited authentication token for the specified session. | [operations-1.md](operations-1.md#getsessionendpoint) |
| `GetStudioSessionMapping` | Fetches mapping details for the specified Amazon EMR Studio and identity (user or group). | [operations-1.md](operations-1.md#getstudiosessionmapping) |
| `GetSystemTablesConfiguration` | Returns the system tables configuration of your account in the current Region. | [operations-1.md](operations-1.md#getsystemtablesconfiguration) |
| `ListBootstrapActions` | Provides information about the bootstrap actions associated with a cluster. | [operations-1.md](operations-1.md#listbootstrapactions) |
| `ListClusters` | Provides the status of all clusters visible to this Amazon Web Services account. | [operations-1.md](operations-1.md#listclusters) |
| `ListInstanceFleets` | Lists all available details about the instance fleets in a cluster. | [operations-1.md](operations-1.md#listinstancefleets) |
| `ListInstanceGroups` | Provides all available details about the instance groups in a cluster. | [operations-1.md](operations-1.md#listinstancegroups) |
| `ListInstances` | Provides information for all active Amazon EC2 instances and Amazon EC2 instances terminated in the last 30 days, up to ... | [operations-1.md](operations-1.md#listinstances) |
| `ListNotebookExecutions` | Provides summaries of all notebook executions. | [operations-1.md](operations-1.md#listnotebookexecutions) |
| `ListReleaseLabels` | Retrieves release labels of Amazon EMR services in the Region where the API is called. | [operations-1.md](operations-1.md#listreleaselabels) |
| `ListSecurityConfigurations` | Lists all the security configurations visible to this account, providing their creation dates and times, and their ... | [operations-1.md](operations-1.md#listsecurityconfigurations) |
| `ListSessions` | Lists the sessions on a cluster. | [operations-1.md](operations-1.md#listsessions) |
| `ListSteps` | Provides a list of steps for the cluster in reverse order unless you specify `stepIds` with the request or filter by ... | [operations-1.md](operations-1.md#liststeps) |
| `ListStudioSessionMappings` | Returns a list of all user or group session mappings for the Amazon EMR Studio specified by `StudioId`. | [operations-1.md](operations-1.md#liststudiosessionmappings) |
| `ListStudios` | Returns a list of all Amazon EMR Studios associated with the Amazon Web Services account. | [operations-1.md](operations-1.md#liststudios) |
| `ListSupportedInstanceTypes` | A list of the instance types that Amazon EMR supports. | [operations-1.md](operations-1.md#listsupportedinstancetypes) |
| `ModifyCluster` | Modifies the number of steps that can be executed concurrently for the cluster specified using ClusterID. | [operations-1.md](operations-1.md#modifycluster) |
| `ModifyInstanceFleet` | Modifies the target On-Demand and target Spot capacities for the instance fleet with the specified InstanceFleetID ... | [operations-1.md](operations-1.md#modifyinstancefleet) |
| `ModifyInstanceGroups` | ModifyInstanceGroups modifies the number of nodes and configuration settings of an instance group. | [operations-1.md](operations-1.md#modifyinstancegroups) |
| `PutAutoScalingPolicy` | Creates or updates an automatic scaling policy for a core instance group or task instance group in an Amazon EMR ... | [operations-1.md](operations-1.md#putautoscalingpolicy) |
| `PutAutoTerminationPolicy` | Creates or updates an auto-termination policy for an Amazon EMR cluster. | [operations-1.md](operations-1.md#putautoterminationpolicy) |
| `PutBlockPublicAccessConfiguration` | Creates or updates an Amazon EMR block public access configuration for your Amazon Web Services account in the current ... | [operations-1.md](operations-1.md#putblockpublicaccessconfiguration) |
| `PutManagedScalingPolicy` | Creates or updates a managed scaling policy for an Amazon EMR cluster. | [operations-1.md](operations-1.md#putmanagedscalingpolicy) |
| `PutSystemTablesConfiguration` | Enables or disables system tables for one or more Amazon EMR platforms in your account in the current Region. | [operations-1.md](operations-1.md#putsystemtablesconfiguration) |
| `RemoveAutoScalingPolicy` | Removes an automatic scaling policy from a specified instance group within an Amazon EMR cluster. | [operations-1.md](operations-1.md#removeautoscalingpolicy) |
| `RemoveAutoTerminationPolicy` | Removes an auto-termination policy from an Amazon EMR cluster. | [operations-1.md](operations-1.md#removeautoterminationpolicy) |
| `RemoveManagedScalingPolicy` | Removes a managed scaling policy from a specified Amazon EMR cluster. | [operations-1.md](operations-1.md#removemanagedscalingpolicy) |
| `RemoveTags` | Removes tags from an Amazon EMR resource, such as a cluster or Amazon EMR Studio. | [operations-1.md](operations-1.md#removetags) |
| `RunJobFlow` | RunJobFlow creates and starts running a new cluster (job flow). | [operations-1.md](operations-1.md#runjobflow) |
| `SetKeepJobFlowAliveWhenNoSteps` | You can use the `SetKeepJobFlowAliveWhenNoSteps` to configure a cluster (job flow) to terminate after the step ... | [operations-1.md](operations-1.md#setkeepjobflowalivewhennosteps) |
| `SetTerminationProtection` | SetTerminationProtection locks a cluster (job flow) so the Amazon EC2 instances in the cluster cannot be terminated by ... | [operations-1.md](operations-1.md#setterminationprotection) |
| `SetUnhealthyNodeReplacement` | Specify whether to enable unhealthy node replacement, which lets Amazon EMR gracefully replace core nodes on a cluster ... | [operations-1.md](operations-1.md#setunhealthynodereplacement) |
| `SetVisibleToAllUsers` | Sets the Cluster$VisibleToAllUsers value for an Amazon EMR cluster. | [operations-1.md](operations-1.md#setvisibletoallusers) |
| `StartNotebookExecution` | Starts a notebook execution. | [operations-2.md](operations-2.md#startnotebookexecution) |
| `StartSession` | Creates and starts a new Spark Connect session on the specified cluster. | [operations-2.md](operations-2.md#startsession) |
| `StopNotebookExecution` | Stops a notebook execution. | [operations-2.md](operations-2.md#stopnotebookexecution) |
| `TerminateJobFlows` | TerminateJobFlows shuts a list of clusters (job flows) down. | [operations-2.md](operations-2.md#terminatejobflows) |
| `TerminateSession` | Terminates an active session. | [operations-2.md](operations-2.md#terminatesession) |
| `UpdateStudio` | Updates an Amazon EMR Studio configuration, including attributes such as name, description, and subnets. | [operations-2.md](operations-2.md#updatestudio) |
| `UpdateStudioSessionMapping` | Updates the session policy attached to the user or group for the specified Amazon EMR Studio. | [operations-2.md](operations-2.md#updatestudiosessionmapping) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `emr`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `emr`. | [shapes-2.md](shapes-2.md) |
