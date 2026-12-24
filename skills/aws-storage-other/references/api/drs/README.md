# Elastic Disaster Recovery Service API (drs)

| Name | Description | Path |
|---|---|---|
| `AssociateSourceNetworkStack` | Associate a Source Network to an existing CloudFormation Stack and modify launch templates to use this network. | [operations-1.md](operations-1.md#associatesourcenetworkstack) |
| `CancelRecoveryPlanExecution` | Cancels an in-progress Recovery Plan execution. | [operations-1.md](operations-1.md#cancelrecoveryplanexecution) |
| `CreateExtendedSourceServer` | Create an extended source server in the target Account based on the source server in staging account. | [operations-1.md](operations-1.md#createextendedsourceserver) |
| `CreateLaunchConfigurationTemplate` | Creates a new Launch Configuration Template. | [operations-1.md](operations-1.md#createlaunchconfigurationtemplate) |
| `CreateRecoveryPlan` | Creates a Recovery Plan to orchestrate multi-server disaster recovery. | [operations-1.md](operations-1.md#createrecoveryplan) |
| `CreateRecoveryPlanStep` | Creates a step in a Recovery Plan. | [operations-1.md](operations-1.md#createrecoveryplanstep) |
| `CreateReplicationConfigurationTemplate` | Creates a new ReplicationConfigurationTemplate. | [operations-1.md](operations-1.md#createreplicationconfigurationtemplate) |
| `CreateSourceNetwork` | Create a new Source Network resource for a provided VPC ID. | [operations-1.md](operations-1.md#createsourcenetwork) |
| `DeleteJob` | Deletes a single Job by ID. | [operations-1.md](operations-1.md#deletejob) |
| `DeleteLaunchAction` | Deletes a resource launch action. | [operations-1.md](operations-1.md#deletelaunchaction) |
| `DeleteLaunchConfigurationTemplate` | Deletes a single Launch Configuration Template by ID. | [operations-1.md](operations-1.md#deletelaunchconfigurationtemplate) |
| `DeleteRecoveryInstance` | Deletes a single Recovery Instance by ID. | [operations-1.md](operations-1.md#deleterecoveryinstance) |
| `DeleteRecoveryPlan` | Deletes a Recovery Plan. | [operations-1.md](operations-1.md#deleterecoveryplan) |
| `DeleteRecoveryPlanExecution` | Deletes a Recovery Plan execution record. | [operations-1.md](operations-1.md#deleterecoveryplanexecution) |
| `DeleteRecoveryPlanStep` | Deletes a step from a Recovery Plan. | [operations-1.md](operations-1.md#deleterecoveryplanstep) |
| `DeleteReplicationConfigurationTemplate` | Deletes a single Replication Configuration Template by ID | [operations-1.md](operations-1.md#deletereplicationconfigurationtemplate) |
| `DeleteSourceNetwork` | Delete Source Network resource. | [operations-1.md](operations-1.md#deletesourcenetwork) |
| `DeleteSourceServer` | Deletes a single Source Server by ID. | [operations-1.md](operations-1.md#deletesourceserver) |
| `DescribeJobLogItems` | Retrieves a detailed Job log with pagination. | [operations-1.md](operations-1.md#describejoblogitems) |
| `DescribeJobs` | Returns a list of Jobs. | [operations-1.md](operations-1.md#describejobs) |
| `DescribeLaunchConfigurationTemplates` | Lists all Launch Configuration Templates, filtered by Launch Configuration Template IDs | [operations-1.md](operations-1.md#describelaunchconfigurationtemplates) |
| `DescribeRecoveryInstances` | Lists all Recovery Instances or multiple Recovery Instances by ID. | [operations-1.md](operations-1.md#describerecoveryinstances) |
| `DescribeRecoverySnapshots` | Lists all Recovery Snapshots for a single Source Server. | [operations-1.md](operations-1.md#describerecoverysnapshots) |
| `DescribeReplicationConfigurationTemplates` | Lists all ReplicationConfigurationTemplates, filtered by Source Server IDs. | [operations-1.md](operations-1.md#describereplicationconfigurationtemplates) |
| `DescribeSourceNetworks` | Lists all Source Networks or multiple Source Networks filtered by ID. | [operations-1.md](operations-1.md#describesourcenetworks) |
| `DescribeSourceServers` | Lists all Source Servers or multiple Source Servers filtered by ID. | [operations-1.md](operations-1.md#describesourceservers) |
| `DisconnectRecoveryInstance` | Disconnect a Recovery Instance from Elastic Disaster Recovery. | [operations-1.md](operations-1.md#disconnectrecoveryinstance) |
| `DisconnectSourceServer` | Disconnects a specific Source Server from Elastic Disaster Recovery. | [operations-1.md](operations-1.md#disconnectsourceserver) |
| `ExportSourceNetworkCfnTemplate` | Export the Source Network CloudFormation template to an S3 bucket. | [operations-1.md](operations-1.md#exportsourcenetworkcfntemplate) |
| `GetFailbackReplicationConfiguration` | Lists all Failback ReplicationConfigurations, filtered by Recovery Instance ID. | [operations-1.md](operations-1.md#getfailbackreplicationconfiguration) |
| `GetLaunchConfiguration` | Gets a LaunchConfiguration, filtered by Source Server IDs. | [operations-1.md](operations-1.md#getlaunchconfiguration) |
| `GetRecoveryPlan` | Gets a Recovery Plan by ARN. | [operations-1.md](operations-1.md#getrecoveryplan) |
| `GetRecoveryPlanExecution` | Gets the details of a Recovery Plan execution. | [operations-1.md](operations-1.md#getrecoveryplanexecution) |
| `GetRecoveryPlanExecutionStep` | Gets the details of a step within a Recovery Plan execution. | [operations-1.md](operations-1.md#getrecoveryplanexecutionstep) |
| `GetRecoveryPlanStep` | Gets a Recovery Plan step by ARN. | [operations-1.md](operations-1.md#getrecoveryplanstep) |
| `GetReplicationConfiguration` | Gets a ReplicationConfiguration, filtered by Source Server ID. | [operations-1.md](operations-1.md#getreplicationconfiguration) |
| `InitializeService` | Initialize Elastic Disaster Recovery. | [operations-1.md](operations-1.md#initializeservice) |
| `ListExtensibleSourceServers` | Returns a list of source servers on a staging account that are extensible, which means that: a. | [operations-1.md](operations-1.md#listextensiblesourceservers) |
| `ListLaunchActions` | Lists resource launch actions. | [operations-1.md](operations-1.md#listlaunchactions) |
| `ListRecoveryPlanExecutionSteps` | Lists all steps within a Recovery Plan execution. | [operations-1.md](operations-1.md#listrecoveryplanexecutionsteps) |
| `ListRecoveryPlanExecutions` | Lists executions of Recovery Plans, optionally filtered by plan or status. | [operations-1.md](operations-1.md#listrecoveryplanexecutions) |
| `ListRecoveryPlanSteps` | Lists all steps in a Recovery Plan. | [operations-1.md](operations-1.md#listrecoveryplansteps) |
| `ListRecoveryPlans` | Lists all Recovery Plans in the account. | [operations-1.md](operations-1.md#listrecoveryplans) |
| `ListStagingAccounts` | Returns an array of staging accounts for existing extended source servers. | [operations-1.md](operations-1.md#liststagingaccounts) |
| `ListTagsForResource` | List all tags for your Elastic Disaster Recovery resources. | [operations-1.md](operations-1.md#listtagsforresource) |
| `PutLaunchAction` | Puts a resource launch action. | [operations-1.md](operations-1.md#putlaunchaction) |
| `ReorderRecoveryPlanSteps` | Reorders steps in a Recovery Plan. | [operations-1.md](operations-1.md#reorderrecoveryplansteps) |
| `RetryDataReplication` | WARNING: RetryDataReplication is deprecated. | [operations-1.md](operations-1.md#retrydatareplication) |
| `RetryRecoveryPlanExecutionStep` | Retries a failed `SERVER` type execution step. | [operations-1.md](operations-1.md#retryrecoveryplanexecutionstep) |
| `ReverseReplication` | Start replication to origin / target region - applies only to protected instances that originated in EC2. | [operations-1.md](operations-1.md#reversereplication) |
| `StartFailbackLaunch` | Initiates a Job for launching the machine that is being failed back to from the specified Recovery Instance. | [operations-1.md](operations-1.md#startfailbacklaunch) |
| `StartRecovery` | Launches Recovery Instances for the specified Source Servers. | [operations-1.md](operations-1.md#startrecovery) |
| `StartRecoveryPlanExecution` | Starts executing a Recovery Plan in `DRILL` or `RECOVERY` mode. | [operations-1.md](operations-1.md#startrecoveryplanexecution) |
| `StartReplication` | Starts replication for a stopped Source Server. | [operations-1.md](operations-1.md#startreplication) |
| `StartSourceNetworkRecovery` | Deploy VPC for the specified Source Network and modify launch templates to use this network. | [operations-1.md](operations-1.md#startsourcenetworkrecovery) |
| `StartSourceNetworkReplication` | Starts replication for a Source Network. | [operations-1.md](operations-1.md#startsourcenetworkreplication) |
| `StopFailback` | Stops the failback process for a specified Recovery Instance. | [operations-2.md](operations-2.md#stopfailback) |
| `StopReplication` | Stops replication for a Source Server. | [operations-2.md](operations-2.md#stopreplication) |
| `StopSourceNetworkReplication` | Stops replication for a Source Network. | [operations-2.md](operations-2.md#stopsourcenetworkreplication) |
| `TagResource` | Adds or overwrites only the specified tags for the specified Elastic Disaster Recovery resource or resources. | [operations-2.md](operations-2.md#tagresource) |
| `TerminateRecoveryInstances` | Initiates a Job for terminating the EC2 resources associated with the specified Recovery Instances, and then will ... | [operations-2.md](operations-2.md#terminaterecoveryinstances) |
| `UntagResource` | Deletes the specified set of tags from the specified set of Elastic Disaster Recovery resources. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateFailbackReplicationConfiguration` | Allows you to update the failback replication configuration of a Recovery Instance by ID. | [operations-2.md](operations-2.md#updatefailbackreplicationconfiguration) |
| `UpdateLaunchConfiguration` | Updates a LaunchConfiguration by Source Server ID. | [operations-2.md](operations-2.md#updatelaunchconfiguration) |
| `UpdateLaunchConfigurationTemplate` | Updates an existing Launch Configuration Template by ID. | [operations-2.md](operations-2.md#updatelaunchconfigurationtemplate) |
| `UpdateRecoveryPlan` | Updates a Recovery Plan's name or description. | [operations-2.md](operations-2.md#updaterecoveryplan) |
| `UpdateRecoveryPlanExecutionStep` | Updates an execution step. | [operations-2.md](operations-2.md#updaterecoveryplanexecutionstep) |
| `UpdateRecoveryPlanStep` | Updates a Recovery Plan step's name or configuration. | [operations-2.md](operations-2.md#updaterecoveryplanstep) |
| `UpdateReplicationConfiguration` | Allows you to update a ReplicationConfiguration by Source Server ID. | [operations-2.md](operations-2.md#updatereplicationconfiguration) |
| `UpdateReplicationConfigurationTemplate` | Updates a ReplicationConfigurationTemplate by ID. | [operations-2.md](operations-2.md#updatereplicationconfigurationtemplate) |
| Data types | Structures, unions, enums and errors referenced by the operations of `drs`. | [shapes-1.md](shapes-1.md) |
