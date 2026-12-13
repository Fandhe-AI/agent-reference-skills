# AWS Batch API (batch)

| Name | Description | Path |
|---|---|---|
| `CancelJob` | Cancels a job in an Batch job queue. | [operations-1.md](operations-1.md#canceljob) |
| `CancelJobs` | Cancels up to 50 jobs in an Batch job queue. | [operations-1.md](operations-1.md#canceljobs) |
| `CreateComputeEnvironment` | Creates an Batch compute environment. | [operations-1.md](operations-1.md#createcomputeenvironment) |
| `CreateConsumableResource` | Creates an Batch consumable resource. | [operations-1.md](operations-1.md#createconsumableresource) |
| `CreateJobQueue` | Creates an Batch job queue. | [operations-1.md](operations-1.md#createjobqueue) |
| `CreateQuotaShare` | Creates an Batch quota share. | [operations-1.md](operations-1.md#createquotashare) |
| `CreateSchedulingPolicy` | Creates an Batch scheduling policy. | [operations-1.md](operations-1.md#createschedulingpolicy) |
| `CreateServiceEnvironment` | Creates a service environment for running service jobs. | [operations-1.md](operations-1.md#createserviceenvironment) |
| `DeleteComputeEnvironment` | Deletes an Batch compute environment. | [operations-1.md](operations-1.md#deletecomputeenvironment) |
| `DeleteConsumableResource` | Deletes the specified consumable resource. | [operations-1.md](operations-1.md#deleteconsumableresource) |
| `DeleteJobQueue` | Deletes the specified job queue. | [operations-1.md](operations-1.md#deletejobqueue) |
| `DeleteQuotaShare` | Deletes the specified quota share. | [operations-1.md](operations-1.md#deletequotashare) |
| `DeleteSchedulingPolicy` | Deletes the specified scheduling policy. | [operations-1.md](operations-1.md#deleteschedulingpolicy) |
| `DeleteServiceEnvironment` | Deletes a Service environment. | [operations-1.md](operations-1.md#deleteserviceenvironment) |
| `DeregisterJobDefinition` | Deregisters an Batch job definition. | [operations-1.md](operations-1.md#deregisterjobdefinition) |
| `DescribeComputeEnvironments` | Describes one or more of your compute environments. | [operations-1.md](operations-1.md#describecomputeenvironments) |
| `DescribeConsumableResource` | Returns a description of the specified consumable resource. | [operations-1.md](operations-1.md#describeconsumableresource) |
| `DescribeJobDefinitions` | Describes a list of job definitions. | [operations-1.md](operations-1.md#describejobdefinitions) |
| `DescribeJobQueues` | Describes one or more of your job queues. | [operations-1.md](operations-1.md#describejobqueues) |
| `DescribeJobs` | Describes a list of Batch jobs. | [operations-1.md](operations-1.md#describejobs) |
| `DescribeQuotaShare` | Returns a description of the specified quota share. | [operations-1.md](operations-1.md#describequotashare) |
| `DescribeSchedulingPolicies` | Describes one or more of your scheduling policies. | [operations-1.md](operations-1.md#describeschedulingpolicies) |
| `DescribeServiceEnvironments` | Describes one or more of your service environments. | [operations-1.md](operations-1.md#describeserviceenvironments) |
| `DescribeServiceJob` | The details of a service job. | [operations-1.md](operations-1.md#describeservicejob) |
| `GetJobQueueSnapshot` | Provides a snapshot of job queue state, including ordering of `RUNNABLE` jobs, as well as capacity utilization for ... | [operations-1.md](operations-1.md#getjobqueuesnapshot) |
| `ListConsumableResources` | Returns a list of Batch consumable resources. | [operations-1.md](operations-1.md#listconsumableresources) |
| `ListJobs` | Returns a list of Batch jobs. | [operations-1.md](operations-1.md#listjobs) |
| `ListJobsByConsumableResource` | Returns a list of Batch jobs that require a specific consumable resource. | [operations-2.md](operations-2.md#listjobsbyconsumableresource) |
| `ListQuotaShares` | Returns a list of Batch quota shares associated with a job queue. | [operations-2.md](operations-2.md#listquotashares) |
| `ListSchedulingPolicies` | Returns a list of Batch scheduling policies. | [operations-2.md](operations-2.md#listschedulingpolicies) |
| `ListServiceJobs` | Returns a list of service jobs for a specified job queue. | [operations-2.md](operations-2.md#listservicejobs) |
| `ListTagsForResource` | Lists the tags for an Batch resource. | [operations-2.md](operations-2.md#listtagsforresource) |
| `RegisterJobDefinition` | Registers an Batch job definition. | [operations-2.md](operations-2.md#registerjobdefinition) |
| `SubmitJob` | Submits an Batch job from a job definition. | [operations-2.md](operations-2.md#submitjob) |
| `SubmitServiceJob` | Submits a service job to a specified job queue to run on SageMaker AI. | [operations-2.md](operations-2.md#submitservicejob) |
| `TagResource` | Associates the specified tags to a resource with the specified `resourceArn`. | [operations-2.md](operations-2.md#tagresource) |
| `TerminateJob` | Terminates a job in a job queue. | [operations-2.md](operations-2.md#terminatejob) |
| `TerminateJobs` | Terminates up to 50 jobs in a job queue. | [operations-2.md](operations-2.md#terminatejobs) |
| `TerminateServiceJob` | Terminates a service job in a job queue. | [operations-2.md](operations-2.md#terminateservicejob) |
| `TerminateServiceJobs` | Terminates up to 50 service jobs in a job queue. | [operations-2.md](operations-2.md#terminateservicejobs) |
| `UntagResource` | Deletes specified tags from an Batch resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateComputeEnvironment` | Updates an Batch compute environment. | [operations-2.md](operations-2.md#updatecomputeenvironment) |
| `UpdateConsumableResource` | Updates a consumable resource. | [operations-2.md](operations-2.md#updateconsumableresource) |
| `UpdateJobQueue` | Updates a job queue. | [operations-2.md](operations-2.md#updatejobqueue) |
| `UpdateQuotaShare` | Updates a quota share. | [operations-2.md](operations-2.md#updatequotashare) |
| `UpdateSchedulingPolicy` | Updates a scheduling policy. | [operations-2.md](operations-2.md#updateschedulingpolicy) |
| `UpdateServiceEnvironment` | Updates a service environment. | [operations-2.md](operations-2.md#updateserviceenvironment) |
| `UpdateServiceJob` | Updates the priority of a specified service job in an Batch job queue. | [operations-2.md](operations-2.md#updateservicejob) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `batch`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `batch`. | [shapes-2.md](shapes-2.md) |
