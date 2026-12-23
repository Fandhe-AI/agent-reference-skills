---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/glue/service/2017-03-31/glue-2017-03-31.json
---

# AWS Glue data types (glue) (part 7/7)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `glue`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/glue/service/2017-03-31/glue-2017-03-31.json#L35999-L36012 (shape `JobNodeDetails`, lines 35999-36012 of the model file, verbatim):

```json
    "com.amazonaws.glue#JobNodeDetails": {
      "type": "structure",
      "members": {
        "JobRuns": {
          "target": "com.amazonaws.glue#JobRunList",
          "traits": {
            "smithy.api#documentation": "<p>The information for the job runs represented by the job node.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The details of a Job node present in the workflow.</p>"
      }
    },
```

## Options / Props

### Classifier

- Kind: structure
- Classifiers are triggered during a crawl task. A classifier checks whether a given file is in a format it can handle. If it is, the classifier creates a schema in the form of a `StructType` object that matches that data format.<br>You can use the standard classifiers that Glue provides, or you can write your own classifiers to best categorize your data sources and specify the appropriate schemas to use for them. A classifier can be a `grok` classifier, an `XML` classifier, a `JSON` classifier, or a custom `CSV` classifier, as specified in one of the fields in the `Classifier` object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GrokClassifier` | [GrokClassifier](shapes-2.md#grokclassifier) | no |  | A classifier that uses `grok`. |
| `XMLClassifier` | [XMLClassifier](shapes-7.md#xmlclassifier) | no |  | A classifier for XML content. |
| `JsonClassifier` | [JsonClassifier](shapes-3.md#jsonclassifier) | no |  | A classifier for JSON content. |
| `CsvClassifier` | [CsvClassifier](shapes-1.md#csvclassifier) | no |  | A classifier for comma-separated values (CSV). |

### Job

- Kind: structure
- Specifies a job definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name you assign to this job definition. |
| `JobMode` | [JobMode](shapes-3.md#jobmode) | no |  | A mode that describes how a job was created. Valid values are:<br>- `SCRIPT` - The job was created using the Glue Studio script editor.<br>- `VISUAL` - The job was created using the Glue Studio visual editor.<br>- `NOTEBOOK` - The job was created using an interactive sessions notebook.<br>When the `JobMode` field is missing or null, `SCRIPT` is assigned as the default value. |
| `JobRunQueuingEnabled` | boolean | no |  | Specifies whether job run queuing is enabled for the job runs for this job.<br>A value of true means job run queuing is enabled for the job runs. If false or not populated, the job runs will not be considered for queueing.<br>If this field does not match the value set in the job run, then the value from the job run field will be used. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A description of the job. |
| `LogUri` | string | no |  | This field is reserved for future use. |
| `Role` | string | no |  | The name or Amazon Resource Name (ARN) of the IAM role associated with this job. |
| `CreatedOn` | timestamp | no |  | The time and date that this job definition was created. |
| `LastModifiedOn` | timestamp | no |  | The last point in time when this job definition was modified. |
| `ExecutionProperty` | [ExecutionProperty](shapes-2.md#executionproperty) | no |  | An `ExecutionProperty` specifying the maximum number of concurrent runs allowed for this job. |
| `Command` | [JobCommand](shapes-3.md#jobcommand) | no |  | The `JobCommand` that runs this job. |
| `DefaultArguments` | map<string, string> | no |  | The default arguments for every run of this job, specified as name-value pairs.<br>You can specify arguments here that your own job-execution script consumes, as well as arguments that Glue itself consumes.<br>Job arguments may be logged. Do not pass plaintext secrets as arguments. Retrieve secrets from a Glue Connection, Secrets Manager or other secret management mechanism if you intend to keep them within the Job.<br>For information about how to specify and consume your own Job arguments, see the [Calling Glue APIs in Python](https://docs.aws.amazon.com/glue/latest/dg/aws-glue-programming-python-calling.html) topic in the developer guide.<br>For information about the arguments you can provide to this field when configuring Spark jobs, see the [Special Parameters Used by Glue](https://docs.aws.amazon.com/glue/latest/dg/aws-glue-programming-etl-glue-arguments.html) topic in the developer guide.<br>For information about the arguments you can provide to this field when configuring Ray jobs, see [Using job parameters in Ray jobs](https://docs.aws.amazon.com/glue/latest/dg/author-job-ray-job-parameters.html) in the developer guide. |
| `NonOverridableArguments` | map<string, string> | no |  | Arguments for this job that are not overridden when providing job arguments in a job run, specified as name-value pairs. |
| `Connections` | [ConnectionsList](shapes-1.md#connectionslist) | no |  | The connections used for this job. |
| `MaxRetries` | integer | no | model default `0` | The maximum number of times to retry this job after a JobRun fails. |
| `AllocatedCapacity` | integer | no | model default `0`; deprecated: This property is deprecated, use MaxCapacity instead. | This field is deprecated. Use `MaxCapacity` instead.<br>The number of Glue data processing units (DPUs) allocated to runs of this job. You can allocate a minimum of 2 DPUs; the default is 10. A DPU is a relative measure of processing power that consists of 4 vCPUs of compute capacity and 16 GB of memory. For more information, see the [Glue pricing page](https://aws.amazon.com/glue/pricing/). |
| `Timeout` | integer | no | range 1.. | The job timeout in minutes. This is the maximum time that a job run can consume resources before it is terminated and enters `TIMEOUT` status.<br>Jobs must have timeout values less than 7 days or 10080 minutes. Otherwise, the jobs will throw an exception.<br>When the value is left blank, the timeout is defaulted to 2,880 minutes for Glue version 4.0 and earlier, or 480 minutes for Glue version 5.0 and later.<br>Any existing Glue jobs that had a timeout value greater than 7 days will be defaulted to 7 days. For instance if you have specified a timeout of 20 days for a batch job, it will be stopped on the 7th day.<br>For streaming jobs, if you have set up a maintenance window, it will be restarted during the maintenance window after 7 days. |
| `MaxCapacity` | double | no |  | For Glue version 1.0 or earlier jobs, using the standard worker type, the number of Glue data processing units (DPUs) that can be allocated when this job runs. A DPU is a relative measure of processing power that consists of 4 vCPUs of compute capacity and 16 GB of memory. For more information, see the [Glue pricing page](https://aws.amazon.com/glue/pricing/).<br>For Glue version 2.0 or later jobs, you cannot specify a `Maximum capacity`. Instead, you should specify a `Worker type` and the `Number of workers`.<br>Do not set `MaxCapacity` if using `WorkerType` and `NumberOfWorkers`.<br>The value that can be allocated for `MaxCapacity` depends on whether you are running a Python shell job, an Apache Spark ETL job, or an Apache Spark streaming ETL job:<br>- When you specify a Python shell job (`JobCommand.Name`="pythonshell"), you can allocate either 0.0625 or 1 DPU. The default is 0.0625 DPU.<br>- When you specify an Apache Spark ETL job (`JobCommand.Name`="glueetl") or Apache Spark streaming ETL job (`JobCommand.Name`="gluestreaming"), you can allocate from 2 to 100 DPUs. The default is 10 DPUs. This job type cannot have a fractional DPU allocation. |
| `WorkerType` | [WorkerType](shapes-6.md#workertype) | no |  | The type of predefined worker that is allocated when a job runs.<br>Glue provides multiple worker types to accommodate different workload requirements:<br>G Worker Types (General-purpose compute workers):<br>- G.1X: 1 DPU (4 vCPUs, 16 GB memory, 94GB disk)<br>- G.2X: 2 DPU (8 vCPUs, 32 GB memory, 138GB disk)<br>- G.4X: 4 DPU (16 vCPUs, 64 GB memory, 256GB disk)<br>- G.8X: 8 DPU (32 vCPUs, 128 GB memory, 512GB disk)<br>- G.12X: 12 DPU (48 vCPUs, 192 GB memory, 768GB disk)<br>- G.16X: 16 DPU (64 vCPUs, 256 GB memory, 1024GB disk)<br>R Worker Types (Memory-optimized workers):<br>- R.1X: 1 M-DPU (4 vCPUs, 32 GB memory, 94GB disk)<br>- R.2X: 2 M-DPU (8 vCPUs, 64 GB memory, 138GB disk)<br>- R.4X: 4 M-DPU (16 vCPUs, 128 GB memory, 256GB disk)<br>- R.8X: 8 M-DPU (32 vCPUs, 256 GB memory, 512GB disk)<br>The `G.12X`, `G.16X`, and `R.1X` through `R.8X` worker types are available only for Glue version 4.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide. |
| `NumberOfWorkers` | integer | no |  | The number of workers of a defined `workerType` that are allocated when a job runs. |
| `SecurityConfiguration` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the `SecurityConfiguration` structure to be used with this job. |
| `NotificationProperty` | [NotificationProperty](shapes-4.md#notificationproperty) | no |  | Specifies configuration properties of a job notification. |
| `GlueVersion` | string | no | length 1..255; pattern `^((\w+\.)+\w+\|auto)$` | In Spark jobs, `GlueVersion` determines the versions of Apache Spark and Python that Glue available in a job. The Python version indicates the version supported for jobs of type Spark.<br>Ray jobs should set `GlueVersion` to `4.0` or greater. However, the versions of Ray, Python and additional libraries available in your Ray job are determined by the `Runtime` parameter of the Job command.<br>For more information about the available Glue versions and corresponding Spark and Python versions, see [Glue version](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>Jobs that are created without specifying a Glue version default to Glue 6.0.<br>Set `GlueVersion` to `auto` to turn on automatic version upgrades for the job. For more information, see [Automatic version upgrades for Glue jobs](https://docs.aws.amazon.com/glue/latest/dg/auto-version-upgrades.html) in the developer guide. For the job requirements, see [Before you start](https://docs.aws.amazon.com/glue/latest/dg/auto-version-upgrades.html#auto-version-upgrades-before-you-start). |
| `CodeGenConfigurationNodes` | map<string, [CodeGenConfigurationNode](shapes-6.md#codegenconfigurationnode)> | no | sensitive | The representation of a directed acyclic graph on which both the Glue Studio visual component and Glue Studio code generation is based. |
| `ExecutionClass` | [ExecutionClass](shapes-2.md#executionclass) | no | length 0..16 | Indicates whether the job is run with a standard or flexible execution class. The standard execution class is ideal for time-sensitive workloads that require fast job startup and dedicated resources.<br>The flexible execution class is appropriate for time-insensitive jobs whose start and completion times may vary.<br>Only jobs with Glue version 3.0 and above and command type `glueetl` will be allowed to set `ExecutionClass` to `FLEX`. The flexible execution class is available for Spark jobs. |
| `SourceControlDetails` | [SourceControlDetails](shapes-5.md#sourcecontroldetails) | no |  | The details for a source control configuration for a job, allowing synchronization of job artifacts to or from a remote repository. |
| `MaintenanceWindow` | string | no | pattern `^(Sun\|Mon\|Tue\|Wed\|Thu\|Fri\|Sat):([01]?[0-9]\|2[0-3])$` | This field specifies a day of the week and hour for a maintenance window for streaming jobs. Glue periodically performs maintenance activities. During these maintenance windows, Glue will need to restart your streaming jobs.<br>Glue will restart the job within 3 hours of the specified maintenance window. For instance, if you set up the maintenance window for Monday at 10:00AM GMT, your jobs will be restarted between 10:00AM GMT to 1:00PM GMT. |
| `ProfileName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of an Glue usage profile associated with the job. |
| `AutoUpgradeMetadata` | [AutoUpgradeMetadata](shapes-1.md#autoupgrademetadata) | no |  | \<text>The auto-upgrade assessment information for a job configured with glueVersion=auto. This field is null when the job is not configured to auto.\</text> |

### JobNodeDetails

- Kind: structure
- The details of a Job node present in the workflow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobRuns` | list<[JobRun](shapes-7.md#jobrun)> | no |  | The information for the job runs represented by the job node. |

### JobRun

- Kind: structure
- Contains information about a job run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of this job run. |
| `Attempt` | integer | no | model default `0` | The number of the attempt to run this job. |
| `PreviousRunId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the previous run of this job. For example, the `JobRunId` specified in the `StartJobRun` action. |
| `TriggerName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the trigger that started this job run. |
| `JobName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the job definition being used in this run. |
| `JobMode` | [JobMode](shapes-3.md#jobmode) | no |  | A mode that describes how a job was created. Valid values are:<br>- `SCRIPT` - The job was created using the Glue Studio script editor.<br>- `VISUAL` - The job was created using the Glue Studio visual editor.<br>- `NOTEBOOK` - The job was created using an interactive sessions notebook.<br>When the `JobMode` field is missing or null, `SCRIPT` is assigned as the default value. |
| `JobRunQueuingEnabled` | boolean | no |  | Specifies whether job run queuing is enabled for the job run.<br>A value of true means job run queuing is enabled for the job run. If false or not populated, the job run will not be considered for queueing. |
| `StartedOn` | timestamp | no |  | The date and time at which this job run was started. |
| `LastModifiedOn` | timestamp | no |  | The last time that this job run was modified. |
| `CompletedOn` | timestamp | no |  | The date and time that this job run completed. |
| `JobRunState` | [JobRunState](shapes-3.md#jobrunstate) | no |  | The current state of the job run. For more information about the statuses of jobs that have terminated abnormally, see [Glue Job Run Statuses](https://docs.aws.amazon.com/glue/latest/dg/job-run-statuses.html). |
| `Arguments` | map<string, string> | no |  | The job arguments associated with this run. For this job run, they replace the default arguments set in the job definition itself.<br>You can specify arguments here that your own job-execution script consumes, as well as arguments that Glue itself consumes.<br>Job arguments may be logged. Do not pass plaintext secrets as arguments. Retrieve secrets from a Glue Connection, Secrets Manager or other secret management mechanism if you intend to keep them within the Job.<br>For information about how to specify and consume your own Job arguments, see the [Calling Glue APIs in Python](https://docs.aws.amazon.com/glue/latest/dg/aws-glue-programming-python-calling.html) topic in the developer guide.<br>For information about the arguments you can provide to this field when configuring Spark jobs, see the [Special Parameters Used by Glue](https://docs.aws.amazon.com/glue/latest/dg/aws-glue-programming-etl-glue-arguments.html) topic in the developer guide.<br>For information about the arguments you can provide to this field when configuring Ray jobs, see [Using job parameters in Ray jobs](https://docs.aws.amazon.com/glue/latest/dg/author-job-ray-job-parameters.html) in the developer guide. |
| `ErrorMessage` | string | no |  | An error message associated with this job run. |
| `PredecessorRuns` | list<[Predecessor](shapes-4.md#predecessor)> | no |  | A list of predecessors to this job run. |
| `AllocatedCapacity` | integer | no | model default `0`; deprecated: This property is deprecated, use MaxCapacity instead. | This field is deprecated. Use `MaxCapacity` instead.<br>The number of Glue data processing units (DPUs) allocated to this JobRun. From 2 to 100 DPUs can be allocated; the default is 10. A DPU is a relative measure of processing power that consists of 4 vCPUs of compute capacity and 16 GB of memory. For more information, see the [Glue pricing page](https://aws.amazon.com/glue/pricing/). |
| `ExecutionTime` | integer | no | model default `0` | The amount of time (in seconds) that the job run consumed resources. |
| `Timeout` | integer | no | range 1.. | The `JobRun` timeout in minutes. This is the maximum time that a job run can consume resources before it is terminated and enters `TIMEOUT` status. This value overrides the timeout value set in the parent job.<br>Jobs must have timeout values less than 7 days or 10080 minutes. Otherwise, the jobs will throw an exception.<br>When the value is left blank, the timeout is defaulted to 2,880 minutes for Glue version 4.0 and earlier, or 480 minutes for Glue version 5.0 and later.<br>Any existing Glue jobs that had a timeout value greater than 7 days will be defaulted to 7 days. For instance if you have specified a timeout of 20 days for a batch job, it will be stopped on the 7th day.<br>For streaming jobs, if you have set up a maintenance window, it will be restarted during the maintenance window after 7 days. |
| `MaxCapacity` | double | no |  | For Glue version 1.0 or earlier jobs, using the standard worker type, the number of Glue data processing units (DPUs) that can be allocated when this job runs. A DPU is a relative measure of processing power that consists of 4 vCPUs of compute capacity and 16 GB of memory. For more information, see the [Glue pricing page](https://aws.amazon.com/glue/pricing/).<br>For Glue version 2.0+ jobs, you cannot specify a `Maximum capacity`. Instead, you should specify a `Worker type` and the `Number of workers`.<br>Do not set `MaxCapacity` if using `WorkerType` and `NumberOfWorkers`.<br>The value that can be allocated for `MaxCapacity` depends on whether you are running a Python shell job, an Apache Spark ETL job, or an Apache Spark streaming ETL job:<br>- When you specify a Python shell job (`JobCommand.Name`="pythonshell"), you can allocate either 0.0625 or 1 DPU. The default is 0.0625 DPU.<br>- When you specify an Apache Spark ETL job (`JobCommand.Name`="glueetl") or Apache Spark streaming ETL job (`JobCommand.Name`="gluestreaming"), you can allocate from 2 to 100 DPUs. The default is 10 DPUs. This job type cannot have a fractional DPU allocation. |
| `WorkerType` | [WorkerType](shapes-6.md#workertype) | no |  | The type of predefined worker that is allocated when a job runs. Accepts a value of G.025X, G.1X, G.2X, G.4X, G.8X, G.12X, G.16X, R.1X, R.2X, R.4X, or R.8X for Spark jobs. Accepts the value Z.2X for Ray jobs.<br>- For the `G.025X` worker type, each worker maps to 0.25 DPU (2 vCPUs, 4 GB of memory) with 84GB disk, and provides 1 executor per worker. We recommend this worker type for low volume streaming jobs. This worker type is only available for Glue version 3.0 or later streaming jobs.<br>- For the `G.1X` worker type, each worker maps to 1 DPU (4 vCPUs, 16 GB of memory) with 94GB disk, and provides 1 executor per worker. We recommend this worker type for workloads such as data transforms, joins, and queries, to offers a scalable and cost effective way to run most jobs.<br>- For the `G.2X` worker type, each worker maps to 2 DPU (8 vCPUs, 32 GB of memory) with 138GB disk, and provides 1 executor per worker. We recommend this worker type for workloads such as data transforms, joins, and queries, to offers a scalable and cost effective way to run most jobs.<br>- For the `G.4X` worker type, each worker maps to 4 DPU (16 vCPUs, 64 GB of memory) with 256GB disk, and provides 1 executor per worker. We recommend this worker type for jobs whose workloads contain your most demanding transforms, aggregations, joins, and queries. This worker type is available only for Glue version 3.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `G.8X` worker type, each worker maps to 8 DPU (32 vCPUs, 128 GB of memory) with 512GB disk, and provides 1 executor per worker. We recommend this worker type for jobs whose workloads contain your most demanding transforms, aggregations, joins, and queries. This worker type is available only for Glue version 3.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `G.12X` worker type, each worker maps to 12 DPU (48 vCPUs, 192 GB of memory) with 768GB disk, and provides 1 executor per worker. We recommend this worker type for jobs with very large workloads. This worker type is available only for Glue version 4.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `G.16X` worker type, each worker maps to 16 DPU (64 vCPUs, 256 GB of memory) with 1024GB disk, and provides 1 executor per worker. We recommend this worker type for jobs with very large workloads. This worker type is available only for Glue version 4.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `R.1X` worker type, each worker maps to 1 M-DPU (4 vCPUs, 32 GB of memory) with 94GB disk, and provides 1 executor per worker. We recommend this worker type for memory-intensive workloads. This worker type is available only for Glue version 4.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `R.2X` worker type, each worker maps to 2 M-DPU (8 vCPUs, 64 GB of memory) with 138GB disk, and provides 1 executor per worker. We recommend this worker type for memory-intensive workloads. This worker type is available only for Glue version 4.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `R.4X` worker type, each worker maps to 4 M-DPU (16 vCPUs, 128 GB of memory) with 256GB disk, and provides 1 executor per worker. We recommend this worker type for memory-intensive workloads. This worker type is available only for Glue version 4.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `R.8X` worker type, each worker maps to 8 M-DPU (32 vCPUs, 256 GB of memory) with 512GB disk, and provides 1 executor per worker. We recommend this worker type for memory-intensive workloads. This worker type is available only for Glue version 4.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>- For the `Z.2X` worker type, each worker maps to 2 M-DPU (8vCPUs, 64 GB of memory) with 128 GB disk, and provides up to 8 Ray workers based on the autoscaler. |
| `NumberOfWorkers` | integer | no |  | The number of workers of a defined `workerType` that are allocated when a job runs. |
| `SecurityConfiguration` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the `SecurityConfiguration` structure to be used with this job run. |
| `LogGroupName` | string | no |  | The name of the log group for secure logging that can be server-side encrypted in Amazon CloudWatch using KMS. This name can be `/aws-glue/jobs/`, in which case the default encryption is `NONE`. If you add a role name and `SecurityConfiguration` name (in other words, `/aws-glue/jobs-yourRoleName-yourSecurityConfigurationName/`), then that security configuration is used to encrypt the log group. |
| `NotificationProperty` | [NotificationProperty](shapes-4.md#notificationproperty) | no |  | Specifies configuration properties of a job run notification. |
| `GlueVersion` | string | no | length 1..255; pattern `^((\w+\.)+\w+\|auto)$` | In Spark jobs, `GlueVersion` determines the versions of Apache Spark and Python that Glue available in a job. The Python version indicates the version supported for jobs of type Spark.<br>Ray jobs should set `GlueVersion` to `4.0` or greater. However, the versions of Ray, Python and additional libraries available in your Ray job are determined by the `Runtime` parameter of the Job command.<br>For more information about the available Glue versions and corresponding Spark and Python versions, see [Glue version](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>Jobs that are created without specifying a Glue version default to Glue 5.1. |
| `DPUSeconds` | double | no |  | This field can be set for either job runs with execution class `FLEX` or when Auto Scaling is enabled, and represents the total time each executor ran during the lifecycle of a job run in seconds, multiplied by a DPU factor (1 for `G.1X`, 2 for `G.2X`, or 0.25 for `G.025X` workers). This value may be different than the `executionEngineRuntime` \* `MaxCapacity` as in the case of Auto Scaling jobs, as the number of executors running at a given time may be less than the `MaxCapacity`. Therefore, it is possible that the value of `DPUSeconds` is less than `executionEngineRuntime` \* `MaxCapacity`. |
| `ExecutionClass` | [ExecutionClass](shapes-2.md#executionclass) | no | length 0..16 | Indicates whether the job is run with a standard or flexible execution class. The standard execution-class is ideal for time-sensitive workloads that require fast job startup and dedicated resources.<br>The flexible execution class is appropriate for time-insensitive jobs whose start and completion times may vary.<br>Only jobs with Glue version 3.0 and above and command type `glueetl` will be allowed to set `ExecutionClass` to `FLEX`. The flexible execution class is available for Spark jobs. |
| `MaintenanceWindow` | string | no | pattern `^(Sun\|Mon\|Tue\|Wed\|Thu\|Fri\|Sat):([01]?[0-9]\|2[0-3])$` | This field specifies a day of the week and hour for a maintenance window for streaming jobs. Glue periodically performs maintenance activities. During these maintenance windows, Glue will need to restart your streaming jobs.<br>Glue will restart the job within 3 hours of the specified maintenance window. For instance, if you set up the maintenance window for Monday at 10:00AM GMT, your jobs will be restarted between 10:00AM GMT to 1:00PM GMT. |
| `ProfileName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of an Glue usage profile associated with the job run. |
| `StateDetail` | string | no | length 0..400000 | This field holds details that pertain to the state of a job run. The field is nullable.<br>For example, when a job run is in a WAITING state as a result of job run queuing, the field has the reason why the job run is in that state. |
| `ExecutionRoleSessionPolicy` | string | no | length 2..2048 | This inline session policy to the StartJobRun API allows you to dynamically restrict the permissions of the specified execution role for the scope of the job, without requiring the creation of additional IAM roles. |

### JobUpdate

- Kind: structure
- Specifies information used to update an existing job definition. The previous job definition is completely overwritten by this information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobMode` | [JobMode](shapes-3.md#jobmode) | no |  | A mode that describes how a job was created. Valid values are:<br>- `SCRIPT` - The job was created using the Glue Studio script editor.<br>- `VISUAL` - The job was created using the Glue Studio visual editor.<br>- `NOTEBOOK` - The job was created using an interactive sessions notebook.<br>When the `JobMode` field is missing or null, `SCRIPT` is assigned as the default value. |
| `JobRunQueuingEnabled` | boolean | no |  | Specifies whether job run queuing is enabled for the job runs for this job.<br>A value of true means job run queuing is enabled for the job runs. If false or not populated, the job runs will not be considered for queueing.<br>If this field does not match the value set in the job run, then the value from the job run field will be used. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Description of the job being defined. |
| `LogUri` | string | no |  | This field is reserved for future use. |
| `Role` | string | no |  | The name or Amazon Resource Name (ARN) of the IAM role associated with this job (required). |
| `ExecutionProperty` | [ExecutionProperty](shapes-2.md#executionproperty) | no |  | An `ExecutionProperty` specifying the maximum number of concurrent runs allowed for this job. |
| `Command` | [JobCommand](shapes-3.md#jobcommand) | no |  | The `JobCommand` that runs this job (required). |
| `DefaultArguments` | map<string, string> | no |  | The default arguments for every run of this job, specified as name-value pairs.<br>You can specify arguments here that your own job-execution script consumes, as well as arguments that Glue itself consumes.<br>Job arguments may be logged. Do not pass plaintext secrets as arguments. Retrieve secrets from a Glue Connection, Secrets Manager or other secret management mechanism if you intend to keep them within the Job.<br>For information about how to specify and consume your own Job arguments, see the [Calling Glue APIs in Python](https://docs.aws.amazon.com/glue/latest/dg/aws-glue-programming-python-calling.html) topic in the developer guide.<br>For information about the arguments you can provide to this field when configuring Spark jobs, see the [Special Parameters Used by Glue](https://docs.aws.amazon.com/glue/latest/dg/aws-glue-programming-etl-glue-arguments.html) topic in the developer guide.<br>For information about the arguments you can provide to this field when configuring Ray jobs, see [Using job parameters in Ray jobs](https://docs.aws.amazon.com/glue/latest/dg/author-job-ray-job-parameters.html) in the developer guide. |
| `NonOverridableArguments` | map<string, string> | no |  | Arguments for this job that are not overridden when providing job arguments in a job run, specified as name-value pairs. |
| `Connections` | [ConnectionsList](shapes-1.md#connectionslist) | no |  | The connections used for this job. |
| `MaxRetries` | integer | no | model default `0` | The maximum number of times to retry this job if it fails. |
| `AllocatedCapacity` | integer | no | model default `0`; deprecated: This property is deprecated, use MaxCapacity instead. | This field is deprecated. Use `MaxCapacity` instead.<br>The number of Glue data processing units (DPUs) to allocate to this job. You can allocate a minimum of 2 DPUs; the default is 10. A DPU is a relative measure of processing power that consists of 4 vCPUs of compute capacity and 16 GB of memory. For more information, see the [Glue pricing page](https://aws.amazon.com/glue/pricing/). |
| `Timeout` | integer | no | range 1.. | The job timeout in minutes. This is the maximum time that a job run can consume resources before it is terminated and enters `TIMEOUT` status.<br>Jobs must have timeout values less than 7 days or 10080 minutes. Otherwise, the jobs will throw an exception.<br>When the value is left blank, the timeout is defaulted to 2,880 minutes for Glue version 4.0 and earlier, or 480 minutes for Glue version 5.0 and later.<br>Any existing Glue jobs that had a timeout value greater than 7 days will be defaulted to 7 days. For instance if you have specified a timeout of 20 days for a batch job, it will be stopped on the 7th day.<br>For streaming jobs, if you have set up a maintenance window, it will be restarted during the maintenance window after 7 days. |
| `MaxCapacity` | double | no |  | For Glue version 1.0 or earlier jobs, using the standard worker type, the number of Glue data processing units (DPUs) that can be allocated when this job runs. A DPU is a relative measure of processing power that consists of 4 vCPUs of compute capacity and 16 GB of memory. For more information, see the [Glue pricing page](https://aws.amazon.com/glue/pricing/).<br>For Glue version 2.0+ jobs, you cannot specify a `Maximum capacity`. Instead, you should specify a `Worker type` and the `Number of workers`.<br>Do not set `MaxCapacity` if using `WorkerType` and `NumberOfWorkers`.<br>The value that can be allocated for `MaxCapacity` depends on whether you are running a Python shell job, an Apache Spark ETL job, or an Apache Spark streaming ETL job:<br>- When you specify a Python shell job (`JobCommand.Name`="pythonshell"), you can allocate either 0.0625 or 1 DPU. The default is 0.0625 DPU.<br>- When you specify an Apache Spark ETL job (`JobCommand.Name`="glueetl") or Apache Spark streaming ETL job (`JobCommand.Name`="gluestreaming"), you can allocate from 2 to 100 DPUs. The default is 10 DPUs. This job type cannot have a fractional DPU allocation. |
| `WorkerType` | [WorkerType](shapes-6.md#workertype) | no |  | The type of predefined worker that is allocated when a job runs. Accepts a value of G.025X, G.1X, G.2X, G.4X, G.8X, G.12X, G.16X, R.1X, R.2X, R.4X, or R.8X for Spark jobs. Accepts the value Z.2X for Ray jobs. For more information, see [Defining job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html#create-job)<br>The `G.12X`, `G.16X`, and `R.1X` through `R.8X` worker types are available only for Glue version 4.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide. |
| `NumberOfWorkers` | integer | no |  | The number of workers of a defined `workerType` that are allocated when a job runs. |
| `SecurityConfiguration` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the `SecurityConfiguration` structure to be used with this job. |
| `NotificationProperty` | [NotificationProperty](shapes-4.md#notificationproperty) | no |  | Specifies the configuration properties of a job notification. |
| `GlueVersion` | string | no | length 1..255; pattern `^((\w+\.)+\w+\|auto)$` | In Spark jobs, `GlueVersion` determines the versions of Apache Spark and Python that Glue available in a job. The Python version indicates the version supported for jobs of type Spark.<br>Ray jobs should set `GlueVersion` to `4.0` or greater. However, the versions of Ray, Python and additional libraries available in your Ray job are determined by the `Runtime` parameter of the Job command.<br>For more information about the available Glue versions and corresponding Spark and Python versions, see [Glue version](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide.<br>If not provided in the update request, the Glue version retains the value from the existing job definition.<br>Set `GlueVersion` to `auto` to turn on automatic version upgrades for the job. For more information, see [Automatic version upgrades for Glue jobs](https://docs.aws.amazon.com/glue/latest/dg/auto-version-upgrades.html) in the developer guide. For the job requirements, see [Before you start](https://docs.aws.amazon.com/glue/latest/dg/auto-version-upgrades.html#auto-version-upgrades-before-you-start). |
| `CodeGenConfigurationNodes` | map<string, [CodeGenConfigurationNode](shapes-6.md#codegenconfigurationnode)> | no | sensitive | The representation of a directed acyclic graph on which both the Glue Studio visual component and Glue Studio code generation is based. |
| `ExecutionClass` | [ExecutionClass](shapes-2.md#executionclass) | no | length 0..16 | Indicates whether the job is run with a standard or flexible execution class. The standard execution-class is ideal for time-sensitive workloads that require fast job startup and dedicated resources.<br>The flexible execution class is appropriate for time-insensitive jobs whose start and completion times may vary.<br>Only jobs with Glue version 3.0 and above and command type `glueetl` will be allowed to set `ExecutionClass` to `FLEX`. The flexible execution class is available for Spark jobs. |
| `SourceControlDetails` | [SourceControlDetails](shapes-5.md#sourcecontroldetails) | no |  | The details for a source control configuration for a job, allowing synchronization of job artifacts to or from a remote repository. |
| `MaintenanceWindow` | string | no | pattern `^(Sun\|Mon\|Tue\|Wed\|Thu\|Fri\|Sat):([01]?[0-9]\|2[0-3])$` | This field specifies a day of the week and hour for a maintenance window for streaming jobs. Glue periodically performs maintenance activities. During these maintenance windows, Glue will need to restart your streaming jobs.<br>Glue will restart the job within 3 hours of the specified maintenance window. For instance, if you set up the maintenance window for Monday at 10:00AM GMT, your jobs will be restarted between 10:00AM GMT to 1:00PM GMT. |

### MLTransform

- Kind: structure
- A structure for a machine learning transform.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransformId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique transform ID that is generated for the machine learning transform. The ID is guaranteed to be unique and does not change. |
| `Name` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | A user-defined name for the machine learning transform. Names are not guaranteed unique and can be changed at any time. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A user-defined, long-form description text for the machine learning transform. Descriptions are not guaranteed to be unique and can be changed at any time. |
| `Status` | [TransformStatusType](shapes-6.md#transformstatustype) | no |  | The current status of the machine learning transform. |
| `CreatedOn` | timestamp | no |  | A timestamp. The time and date that this machine learning transform was created. |
| `LastModifiedOn` | timestamp | no |  | A timestamp. The last point in time when this machine learning transform was modified. |
| `InputRecordTables` | list<[GlueTable](shapes-2.md#gluetable)> | no | length 0..10 | A list of Glue table definitions used by the transform. |
| `Parameters` | [TransformParameters](shapes-6.md#transformparameters) | no |  | A `TransformParameters` object. You can use parameters to tune (customize) the behavior of the machine learning transform by specifying what data it learns from and your preference on various tradeoffs (such as precious vs. recall, or accuracy vs. cost). |
| `EvaluationMetrics` | [EvaluationMetrics](shapes-6.md#evaluationmetrics) | no |  | An `EvaluationMetrics` object. Evaluation metrics provide an estimate of the quality of your machine learning transform. |
| `LabelCount` | integer | no | model default `0` | A count identifier for the labeling files generated by Glue for this transform. As you create a better transform, you can iteratively download, label, and upload the labeling file. |
| `Schema` | list<[SchemaColumn](shapes-5.md#schemacolumn)> | no | length 0..100 | A map of key-value pairs representing the columns and data types that this transform can run against. Has an upper bound of 100 columns. |
| `Role` | string | no |  | The name or Amazon Resource Name (ARN) of the IAM role with the required permissions. The required permissions include both Glue service role permissions to Glue resources, and Amazon S3 permissions required by the transform.<br>- This role needs Glue service role permissions to allow access to resources in Glue. See [Attach a Policy to IAM Users That Access Glue](https://docs.aws.amazon.com/glue/latest/dg/attach-policy-iam-user.html).<br>- This role needs permission to your Amazon Simple Storage Service (Amazon S3) sources, targets, temporary directory, scripts, and any libraries used by the task run for this transform. |
| `GlueVersion` | string | no | length 1..255; pattern `^((\w+\.)+\w+\|auto)$` | This value determines which version of Glue this machine learning transform is compatible with. Glue 1.0 is recommended for most customers. If the value is not set, the Glue compatibility defaults to Glue 0.9. For more information, see [Glue Versions](https://docs.aws.amazon.com/glue/latest/dg/release-notes.html#release-notes-versions) in the developer guide. |
| `MaxCapacity` | double | no |  | The number of Glue data processing units (DPUs) that are allocated to task runs for this transform. You can allocate from 2 to 100 DPUs; the default is 10. A DPU is a relative measure of processing power that consists of 4 vCPUs of compute capacity and 16 GB of memory. For more information, see the [Glue pricing page](http://aws.amazon.com/glue/pricing/).<br>`MaxCapacity` is a mutually exclusive option with `NumberOfWorkers` and `WorkerType`.<br>- If either `NumberOfWorkers` or `WorkerType` is set, then `MaxCapacity` cannot be set.<br>- If `MaxCapacity` is set then neither `NumberOfWorkers` or `WorkerType` can be set.<br>- If `WorkerType` is set, then `NumberOfWorkers` is required (and vice versa).<br>- `MaxCapacity` and `NumberOfWorkers` must both be at least 1.<br>When the `WorkerType` field is set to a value other than `Standard`, the `MaxCapacity` field is set automatically and becomes read-only. |
| `WorkerType` | [WorkerType](shapes-6.md#workertype) | no |  | The type of predefined worker that is allocated when a task of this transform runs. Accepts a value of Standard, G.1X, or G.2X.<br>- For the `Standard` worker type, each worker provides 4 vCPU, 16 GB of memory and a 50GB disk, and 2 executors per worker.<br>- For the `G.1X` worker type, each worker provides 4 vCPU, 16 GB of memory and a 64GB disk, and 1 executor per worker.<br>- For the `G.2X` worker type, each worker provides 8 vCPU, 32 GB of memory and a 128GB disk, and 1 executor per worker.<br>`MaxCapacity` is a mutually exclusive option with `NumberOfWorkers` and `WorkerType`.<br>- If either `NumberOfWorkers` or `WorkerType` is set, then `MaxCapacity` cannot be set.<br>- If `MaxCapacity` is set then neither `NumberOfWorkers` or `WorkerType` can be set.<br>- If `WorkerType` is set, then `NumberOfWorkers` is required (and vice versa).<br>- `MaxCapacity` and `NumberOfWorkers` must both be at least 1. |
| `NumberOfWorkers` | integer | no |  | The number of workers of a defined `workerType` that are allocated when a task of the transform runs.<br>If `WorkerType` is set, then `NumberOfWorkers` is required (and vice versa). |
| `Timeout` | integer | no | range 1.. | The timeout in minutes of the machine learning transform. |
| `MaxRetries` | integer | no |  | The maximum number of times to retry after an `MLTaskRun` of the machine learning transform fails. |
| `TransformEncryption` | [TransformEncryption](shapes-6.md#transformencryption) | no |  | The encryption-at-rest settings of the transform that apply to accessing user data. Machine learning transforms can access user data encrypted in Amazon S3 using KMS. |

### Node

- Kind: structure
- A node represents an Glue component (trigger, crawler, or job) on a workflow graph.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [NodeType](shapes-4.md#nodetype) | no |  | The type of Glue component represented by the node. |
| `Name` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the Glue component represented by the node. |
| `UniqueId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The unique Id assigned to the node within the workflow. |
| `TriggerDetails` | [TriggerNodeDetails](shapes-6.md#triggernodedetails) | no |  | Details of the Trigger when the node represents a Trigger. |
| `JobDetails` | [JobNodeDetails](shapes-7.md#jobnodedetails) | no |  | Details of the Job when the node represents a Job. |
| `CrawlerDetails` | [CrawlerNodeDetails](shapes-1.md#crawlernodedetails) | no |  | Details of the crawler when the node represents a crawler. |

### Session

- Kind: structure
- The period in which a remote Spark runtime environment is running.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the session. |
| `CreatedOn` | timestamp | no |  | The time and date when the session was created. |
| `Status` | [SessionStatus](shapes-5.md#sessionstatus) | no |  | The session status. |
| `ErrorMessage` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The error message displayed during the session. |
| `Description` | string | no | length 0..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The description of the session. |
| `Role` | string | no | length 20..2048; pattern `^arn:aws[^:]*:iam::[0-9]*:role/.+$` | The name or Amazon Resource Name (ARN) of the IAM role associated with the Session. |
| `Command` | [SessionCommand](shapes-5.md#sessioncommand) | no |  | The command object.See SessionCommand. |
| `DefaultArguments` | map<string, string> | no | length 0..75 | A map array of key-value pairs. Max is 75 pairs. |
| `Connections` | [ConnectionsList](shapes-1.md#connectionslist) | no |  | The number of connections used for the session. |
| `Progress` | double | no | model default `0` | The code execution progress of the session. |
| `MaxCapacity` | double | no |  | The number of Glue data processing units (DPUs) that can be allocated when the job runs. A DPU is a relative measure of processing power that consists of 4 vCPUs of compute capacity and 16 GB memory. |
| `SecurityConfiguration` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the SecurityConfiguration structure to be used with the session. |
| `GlueVersion` | string | no | length 1..255; pattern `^((\w+\.)+\w+\|auto)$` | The Glue version determines the versions of Apache Spark and Python that Glue supports. The GlueVersion must be greater than 2.0. |
| `NumberOfWorkers` | integer | no |  | The number of workers of a defined `WorkerType` to use for the session. |
| `WorkerType` | [WorkerType](shapes-6.md#workertype) | no |  | The type of predefined worker that is allocated when a session runs. Accepts a value of `G.1X`, `G.2X`, `G.4X`, `G.8X`, `G.12X`, `G.16X`, `R.1X`, `R.2X`, `R.4X`, or `R.8X` for Spark sessions. Accepts the value `Z.2X` for Ray sessions.<br>The `G.12X`, `G.16X`, and `R.1X` through `R.8X` worker types are available only for Glue version 4.0 or later Spark ETL jobs in select Amazon Web Services Regions. For the supported Regions, see [Configuring job properties for Spark jobs](https://docs.aws.amazon.com/glue/latest/dg/add-job.html) in the developer guide. |
| `CompletedOn` | timestamp | no |  | The date and time that this session is completed. |
| `ExecutionTime` | double | no |  | The total time the session ran for. |
| `DPUSeconds` | double | no |  | The DPUs consumed by the session (formula: ExecutionTime \* MaxCapacity). |
| `IdleTimeout` | integer | no |  | The number of minutes when idle before the session times out. |
| `ProfileName` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of an Glue usage profile associated with the session. |
| `SessionType` | [SessionType](shapes-5.md#sessiontype) | no |  | The type of the session. |

### Workflow

- Kind: structure
- A workflow is a collection of multiple dependent Glue jobs and crawlers that are run to complete a complex ETL task. A workflow manages the execution and monitoring of all its jobs and crawlers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the workflow. |
| `Description` | string | no |  | A description of the workflow. |
| `DefaultRunProperties` | map<string, string> | no |  | A collection of properties to be used as part of each execution of the workflow. The run properties are made available to each job in the workflow. A job can modify the properties for the next jobs in the flow. |
| `CreatedOn` | timestamp | no |  | The date and time when the workflow was created. |
| `LastModifiedOn` | timestamp | no |  | The date and time when the workflow was last modified. |
| `LastRun` | [WorkflowRun](shapes-7.md#workflowrun) | no |  | The information about the last execution of the workflow. |
| `Graph` | [WorkflowGraph](shapes-7.md#workflowgraph) | no |  | The graph representing all the Glue components that belong to the workflow as nodes and directed connections between them as edges. |
| `MaxConcurrentRuns` | integer | no |  | You can use this parameter to prevent unwanted multiple updates to data, to control costs, or in some cases, to prevent exceeding the maximum number of concurrent runs of any of the component jobs. If you leave this parameter blank, there is no limit to the number of concurrent workflow runs. |
| `BlueprintDetails` | [BlueprintDetails](shapes-1.md#blueprintdetails) | no |  | This structure indicates the details of the blueprint that this particular workflow is created from. |

### WorkflowGraph

- Kind: structure
- A workflow graph represents the complete workflow containing all the Glue components present in the workflow and all the directed connections between them.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Nodes` | list<[Node](shapes-7.md#node)> | no |  | A list of the the Glue components belong to the workflow represented as nodes. |
| `Edges` | list<[Edge](shapes-2.md#edge)> | no |  | A list of all the directed connections between the nodes belonging to the workflow. |

### WorkflowRun

- Kind: structure
- A workflow run is an execution of a workflow providing all the runtime information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | Name of the workflow that was run. |
| `WorkflowRunId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of this workflow run. |
| `PreviousRunId` | string | no | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The ID of the previous workflow run. |
| `WorkflowRunProperties` | map<string, string> | no |  | The workflow run properties which were set during the run. |
| `StartedOn` | timestamp | no |  | The date and time when the workflow run was started. |
| `CompletedOn` | timestamp | no |  | The date and time when the workflow run completed. |
| `Status` | [WorkflowRunStatus](shapes-7.md#workflowrunstatus) | no |  | The status of the workflow run. |
| `ErrorMessage` | string | no |  | This error message describes any error that may have occurred in starting the workflow run. Currently the only error message is "Concurrent runs exceeded for workflow: `foo`." |
| `Statistics` | [WorkflowRunStatistics](shapes-7.md#workflowrunstatistics) | no |  | The statistics of the run. |
| `Graph` | [WorkflowGraph](shapes-7.md#workflowgraph) | no |  | The graph representing all the Glue components that belong to the workflow as nodes and directed connections between them as edges. |
| `StartingEventBatchCondition` | [StartingEventBatchCondition](shapes-5.md#startingeventbatchcondition) | no |  | The batch condition that started the workflow run. |

### WorkflowRunStatistics

- Kind: structure
- Workflow run statistics provides statistics about the workflow run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalActions` | integer | no | model default `0` | Total number of Actions in the workflow run. |
| `TimeoutActions` | integer | no | model default `0` | Total number of Actions that timed out. |
| `FailedActions` | integer | no | model default `0` | Total number of Actions that have failed. |
| `StoppedActions` | integer | no | model default `0` | Total number of Actions that have stopped. |
| `SucceededActions` | integer | no | model default `0` | Total number of Actions that have succeeded. |
| `RunningActions` | integer | no | model default `0` | Total number Actions in running state. |
| `ErroredActions` | integer | no | model default `0` | Indicates the count of job runs in the ERROR state in the workflow run. |
| `WaitingActions` | integer | no | model default `0` | Indicates the count of job runs in WAITING state in the workflow run. |

### WorkflowRunStatus

- Kind: enum

| Value | Description |
|---|---|
| `RUNNING` |  |
| `COMPLETED` |  |
| `STOPPING` |  |
| `STOPPED` |  |
| `ERROR` |  |

### XMLClassifier

- Kind: structure
- A classifier for `XML` content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The name of the classifier. |
| `Classification` | string | yes |  | An identifier of the data format that the classifier matches. |
| `CreationTime` | timestamp | no |  | The time that this classifier was registered. |
| `LastUpdated` | timestamp | no |  | The time that this classifier was last updated. |
| `Version` | long | no | model default `0` | The version of this classifier. |
| `RowTag` | string | no |  | The XML tag designating the element that contains each record in an XML document being parsed. This can't identify a self-closing element (closed by `/>`). An empty row element that contains only attributes can be parsed as long as it ends with a closing tag (for example, `<row item_a="A" item_b="B"></row>` is okay, but `<row item_a="A" item_b="B" />` is not). |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/glue/service/2017-03-31/glue-2017-03-31.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: members of the data type `Job`: `AllocatedCapacity` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This property is deprecated, use MaxCapacity instead.").
- Deprecated: members of the data type `JobRun`: `AllocatedCapacity` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This property is deprecated, use MaxCapacity instead.").
- Deprecated: members of the data type `JobUpdate`: `AllocatedCapacity` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This property is deprecated, use MaxCapacity instead.").

## Related

- [README](README.md)
