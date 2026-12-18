---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/emr-serverless/service/2021-07-13/emr-serverless-2021-07-13.json
---

# EMR Serverless data types (emr-serverless)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `emr-serverless`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/emr-serverless/service/2021-07-13/emr-serverless-2021-07-13.json#L399-L412 (shape `AutoStartConfig`, lines 399-412 of the model file, verbatim):

```json
    "com.amazonaws.emrserverless#AutoStartConfig": {
      "type": "structure",
      "members": {
        "enabled": {
          "target": "smithy.api#Boolean",
          "traits": {
            "smithy.api#documentation": "<p>Enables the application to automatically start on job submission. Defaults to true.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The configuration for an application to automatically start on job submission.</p>"
      }
    },
```

## Options / Props

### Application

- Kind: structure
- Information about an application. Amazon EMR Serverless uses applications to run jobs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationId` | string | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the application. |
| `name` | string | no | length 1..64; pattern `^[A-Za-z0-9._/#-]+$` | The name of the application. |
| `arn` | string | yes | length 60..1024; pattern `^arn:(aws[a-zA-Z0-9-]*):emr-serverless:.+:(\d{12}):\/applications\/[0-9a-zA-Z]+$` | The ARN of the application. |
| `releaseLabel` | string | yes | length 1..64; pattern `^[A-Za-z0-9._/-]+$` | The Amazon EMR release associated with the application. |
| `type` | string | yes | length 1..64 | The type of application, such as Spark or Hive. |
| `state` | string | yes |  | The state of the application. |
| `stateDetails` | string | no | length 1..256; pattern `.*\S.*` | The state details of the application. |
| `initialCapacity` | map<string, [InitialCapacityConfig](shapes-1.md#initialcapacityconfig)> | no | length 0..10 | The initial capacity of the application. |
| `maximumCapacity` | [MaximumAllowedResources](shapes-1.md#maximumallowedresources) | no |  | The maximum capacity of the application. This is cumulative across all workers at any given point in time during the lifespan of the application is created. No new resources will be created once any one of the defined limits is hit. |
| `createdAt` | timestamp | yes |  | The date and time when the application run was created. |
| `updatedAt` | timestamp | yes |  | The date and time when the application run was last updated. |
| `tags` | map<string, string> | no | length 0..200 | The tags assigned to the application. |
| `autoStartConfiguration` | [AutoStartConfig](shapes-1.md#autostartconfig) | no |  | The configuration for an application to automatically start on job submission. |
| `autoStopConfiguration` | [AutoStopConfig](shapes-1.md#autostopconfig) | no |  | The configuration for an application to automatically stop after a certain amount of time being idle. |
| `networkConfiguration` | [NetworkConfiguration](shapes-1.md#networkconfiguration) | no |  | The network configuration for customer VPC connectivity for the application. |
| `architecture` | string | no |  | The CPU architecture of an application. |
| `imageConfiguration` | [ImageConfiguration](shapes-1.md#imageconfiguration) | no |  | The image configuration applied to all worker types. |
| `workerTypeSpecifications` | map<string, [WorkerTypeSpecification](shapes-1.md#workertypespecification)> | no |  | The specification applied to each worker type. |
| `runtimeConfiguration` | list<[Configuration](shapes-1.md#configuration)> | no | length 0..100 | The [Configuration](https://docs.aws.amazon.com/emr-serverless/latest/APIReference/API_Configuration.html) specifications of an application. Each configuration consists of a classification and properties. You use this parameter when creating or updating an application. To see the runtimeConfiguration object of an application, run the [GetApplication](https://docs.aws.amazon.com/emr-serverless/latest/APIReference/API_GetApplication.html) API operation. |
| `monitoringConfiguration` | [MonitoringConfiguration](shapes-1.md#monitoringconfiguration) | no |  |  |
| `diskEncryptionConfiguration` | [DiskEncryptionConfiguration](shapes-1.md#diskencryptionconfiguration) | no |  | The configuration object that allows encrypting local disks. |
| `interactiveConfiguration` | [InteractiveConfiguration](shapes-1.md#interactiveconfiguration) | no |  | The interactive configuration object that enables the interactive use cases for an application. |
| `schedulerConfiguration` | [SchedulerConfiguration](shapes-1.md#schedulerconfiguration) | no |  | The scheduler configuration for batch and streaming jobs running on this application. Supported with release labels emr-7.0.0 and above. |
| `identityCenterConfiguration` | [IdentityCenterConfiguration](shapes-1.md#identitycenterconfiguration) | no |  | The IAM Identity Center configuration applied to enable trusted identity propagation. |
| `jobLevelCostAllocationConfiguration` | [JobLevelCostAllocationConfiguration](shapes-1.md#joblevelcostallocationconfiguration) | no |  | The configuration object that enables job level cost allocation. |

### ApplicationSummary

- Kind: structure
- The summary of attributes associated with an application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the application. |
| `name` | string | no | length 1..64; pattern `^[A-Za-z0-9._/#-]+$` | The name of the application. |
| `arn` | string | yes | length 60..1024; pattern `^arn:(aws[a-zA-Z0-9-]*):emr-serverless:.+:(\d{12}):\/applications\/[0-9a-zA-Z]+$` | The ARN of the application. |
| `releaseLabel` | string | yes | length 1..64; pattern `^[A-Za-z0-9._/-]+$` | The Amazon EMR release associated with the application. |
| `type` | string | yes | length 1..64 | The type of application, such as Spark or Hive. |
| `state` | string | yes |  | The state of the application. |
| `stateDetails` | string | no | length 1..256; pattern `.*\S.*` | The state details of the application. |
| `createdAt` | timestamp | yes |  | The date and time when the application was created. |
| `updatedAt` | timestamp | yes |  | The date and time when the application was last updated. |
| `architecture` | string | no |  | The CPU architecture of an application. |

### AutoStartConfig

- Kind: structure
- The configuration for an application to automatically start on job submission.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | no |  | Enables the application to automatically start on job submission. Defaults to true. |

### AutoStopConfig

- Kind: structure
- The configuration for an application to automatically stop after a certain amount of time being idle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | no |  | Enables the application to automatically stop after a certain amount of time being idle. Defaults to true. |
| `idleTimeoutMinutes` | integer | no | range 1..10080 | The amount of idle time in minutes after which your application will automatically stop. Defaults to 15 minutes. |

### CloudWatchLoggingConfiguration

- Kind: structure
- The Amazon CloudWatch configuration for monitoring logs. You can configure your jobs to send log information to CloudWatch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | yes |  | Enables CloudWatch logging. |
| `logGroupName` | string | no | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the log group in Amazon CloudWatch Logs where you want to publish your logs. |
| `logStreamNamePrefix` | string | no | length 1..512; pattern `^[^:*]*$` | Prefix for the CloudWatch log stream name. |
| `encryptionKeyArn` | string | no | length 20..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):kms:[a-zA-Z0-9\-]*:([0-9]{12}):key\/[a-zA-Z0-9-]+$` | The Key Management Service (KMS) key ARN to encrypt the logs that you store in CloudWatch Logs. |
| `logTypes` | map<string, list<string>> | no | length 1..4 | The types of logs that you want to publish to CloudWatch. If you don't specify any log types, driver STDOUT and STDERR logs will be published to CloudWatch Logs by default. For more information including the supported worker types for Hive and Spark, see [Logging for EMR Serverless with CloudWatch](https://docs.aws.amazon.com/emr/latest/EMR-Serverless-UserGuide/logging.html#jobs-log-storage-cw).<br>- Key Valid Values: `SPARK_DRIVER`, `SPARK_EXECUTOR`, `HIVE_DRIVER`, `TEZ_TASK`<br>- Array Members Valid Values: `STDOUT`, `STDERR`, `HIVE_LOG`, `TEZ_AM`, `SYSTEM_LOGS` |

### Configuration

- Kind: structure
- A configuration specification to be used when provisioning an application. A configuration consists of a classification, properties, and optional nested configurations. A classification refers to an application-specific configuration file. Properties are the settings you want to change in that file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `classification` | string | yes | length 1..1024; pattern `.*\S.*` | The classification within a configuration. |
| `properties` | map<string, string> | no | length 0..100; sensitive | A set of properties specified within a configuration classification. |
| `configurations` | list<[Configuration](shapes-1.md#configuration)> | no | length 0..100 | A list of additional configurations to apply within a configuration object. |

### ConfigurationOverrides

- Kind: structure
- A configuration specification to be used to override existing configurations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationConfiguration` | list<[Configuration](shapes-1.md#configuration)> | no | length 0..100 | The override configurations for the application. |
| `monitoringConfiguration` | [MonitoringConfiguration](shapes-1.md#monitoringconfiguration) | no |  | The override configurations for monitoring. |
| `diskEncryptionConfiguration` | [DiskEncryptionConfiguration](shapes-1.md#diskencryptionconfiguration) | no |  | The override configuration to encrypt local disks. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request could not be processed because of conflict in the current state of the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 1..1024; pattern `.*\S.*` |  |

### DiskEncryptionConfiguration

- Kind: structure
- The configuration object that allows encrypting local disks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `encryptionContext` | map<string, string> | no | length ..8 | Specifies the optional encryption context that will be used when encrypting the data. An encryption context is a collection of non-secret key-value pairs that represent additional authenticated data. |
| `encryptionKeyArn` | string | no | length 20..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):kms:[a-zA-Z0-9\-]*:([0-9]{12}):key\/[a-zA-Z0-9-]+$` | The KMS key ARN to encrypt local disks. |

### FlexExecution

- Kind: structure
- The Amazon EMR Serverless Flex settings for the job run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | no |  | Enables Amazon EMR Serverless Flex capacity for the job run and defaults to false. If set to true, the job run uses Flex capacity. |

### Hive

- Kind: structure
- The configurations for the Hive job driver.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `query` | string | yes | length 1..10280; pattern `.*\S.*`; sensitive | The query for the Hive job run. |
| `initQueryFile` | string | no | length 1..256; pattern `.*\S.*`; sensitive | The query file for the Hive job run. |
| `parameters` | string | no | length 1..102400; pattern `.*\S.*`; sensitive | The parameters for the Hive job run. |

### IdentityCenterConfiguration

- Kind: structure
- The IAM Identity Center Configuration accepts the Identity Center instance parameter required to enable trusted identity propagation. This configuration allows identity propagation between integrated services and the Identity Center instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identityCenterInstanceArn` | string | no | length 10..1024; pattern `^arn:(aws[a-zA-Z0-9-]*):sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance. |
| `identityCenterApplicationArn` | string | no | pattern `^arn:(aws[a-zA-Z0-9-]*):sso::\d{12}:application/(sso)?ins-[a-zA-Z0-9-.]{16}/apl-[a-zA-Z0-9]{16}$` | The ARN of the EMR Serverless created IAM Identity Center Application that provides trusted-identity propagation. |
| `userBackgroundSessionsEnabled` | boolean | no |  | Enables user background sessions for this application so Livy sessions can continue running after users log out of their interactive notebook or their Identity Center sessions expire. |

### IdentityCenterConfigurationInput

- Kind: structure
- The IAM Identity Center Configuration accepts the Identity Center instance parameter required to enable trusted identity propagation. This configuration allows identity propagation between integrated services and the Identity Center instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identityCenterInstanceArn` | string | no | length 10..1024; pattern `^arn:(aws[a-zA-Z0-9-]*):sso:::instance/(sso)?ins-[a-zA-Z0-9-.]{16}$` | The ARN of the IAM Identity Center instance. |
| `userBackgroundSessionsEnabled` | boolean | no |  | Enables user background sessions for this application so Livy sessions can continue running after users log out of their interactive notebook or their Identity Center sessions expire. |

### ImageConfiguration

- Kind: structure
- The applied image configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageUri` | string | yes | length 1..1024; pattern `^([0-9]{12})\.dkr\.ecr\.([a-z0-9-]+).([a-z0-9._-]+)\/((?:[a-z0-9]+(?:[-._][a-z0-9]+)*/)*[a-z0-9]+(?:[-._][a-z0-9]+)*)(?::([a-zA-Z0-9_]+[a-zA-Z0-9-._]*)\|@(sha256:[0-9a-f]{64}))$` | The image URI. |
| `resolvedImageDigest` | string | no | pattern `^sha256:[0-9a-f]{64}$` | The SHA256 digest of the image URI. This indicates which specific image the application is configured for. The image digest doesn't exist until an application has started. |
| `applicationLevelDigestResolution` | boolean | no |  | Boolean value indicating if the digest resolution is application level or workload level. If true, a custom image URI is resolved at application start time and all workloads submitted will use that image digest. If false, the custom image URI is resolved at the workload submission time. |

### ImageConfigurationInput

- Kind: structure
- The image configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageUri` | string | no | length 1..1024; pattern `^([0-9]{12})\.dkr\.ecr\.([a-z0-9-]+).([a-z0-9._-]+)\/((?:[a-z0-9]+(?:[-._][a-z0-9]+)*/)*[a-z0-9]+(?:[-._][a-z0-9]+)*)(?::([a-zA-Z0-9_]+[a-zA-Z0-9-._]*)\|@(sha256:[0-9a-f]{64}))$` | The URI of an image in the Amazon ECR registry. This field is required when you create a new application. If you leave this field blank in an update, Amazon EMR will remove the image configuration. |
| `applicationLevelDigestResolution` | boolean | no |  | Boolean value indicating if the digest resolution is application level or workload level. If true, a custom image URI is resolved at application start time and all workloads submitted will use that image digest. If false, the custom image URI is resolved at the workload submission time. |

### InitialCapacityConfig

- Kind: structure
- The initial capacity configuration per worker.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workerCount` | long | yes | range 1..1000000; model default `0` | The number of workers in the initial capacity configuration. |
| `workerConfiguration` | [WorkerResourceConfig](shapes-1.md#workerresourceconfig) | no |  | The resource configuration of the initial capacity configuration. |

### InteractiveConfiguration

- Kind: structure
- The configuration to use to enable the different types of interactive use cases in an application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `studioEnabled` | boolean | no |  | Enables you to connect an application to Amazon EMR Studio to run interactive workloads in a notebook. |
| `livyEndpointEnabled` | boolean | no |  | Enables an Apache Livy endpoint that you can connect to and run interactive jobs. |
| `sessionEnabled` | boolean | no |  | Enables interactive sessions on the application. When set to `true`, you can start interactive sessions using the `StartSession` operation. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- Request processing failed because of an error or failure with the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 1..1024; pattern `.*\S.*` |  |

### JobDriver

- Kind: union
- The driver that the job runs on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sparkSubmit` | [SparkSubmit](shapes-1.md#sparksubmit) | no |  | The job driver parameters specified for Spark. |
| `hive` | [Hive](shapes-1.md#hive) | no |  | The job driver parameters specified for Hive. |

### JobLevelCostAllocationConfiguration

- Kind: structure
- The configuration object that enables job level cost allocation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | no |  | Enables job level cost allocation for the application. |

### JobRun

- Kind: structure
- Information about a job run. A job run is a unit of work, such as a Spark JAR, Hive query, or SparkSQL query, that you submit to an Amazon EMR Serverless application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationId` | string | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the application the job is running on. |
| `jobRunId` | string | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the job run. |
| `name` | string | no | length 1..256; pattern `.*\S.*` | The optional job run name. This doesn't have to be unique. |
| `arn` | string | yes | length 60..1024; pattern `^arn:(aws[a-zA-Z0-9-]*):emr-serverless:.+:(\d{12}):\/applications\/[0-9a-zA-Z]+\/jobruns\/[0-9a-zA-Z]+$` | The execution role ARN of the job run. |
| `createdBy` | string | yes | length 20..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):(iam\|sts)::(\d{12})?:[\w/+=,.@-]+$` | The user who created the job run. |
| `createdAt` | timestamp | yes |  | The date and time when the job run was created. |
| `updatedAt` | timestamp | yes |  | The date and time when the job run was updated. |
| `executionRole` | string | yes | length 20..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):iam::([0-9]{12}):(role((\u002F)\|(\u002F[\u0021-\u007F]+\u002F))[\w+=,.@-]+)$` | The execution role ARN of the job run. |
| `executionIamPolicy` | [JobRunExecutionIamPolicy](shapes-1.md#jobrunexecutioniampolicy) | no |  |  |
| `state` | string | yes |  | The state of the job run. |
| `stateDetails` | string | yes | length 1..256; pattern `.*\S.*` | The state details of the job run. |
| `releaseLabel` | string | yes | length 1..64; pattern `^[A-Za-z0-9._/-]+$` | The Amazon EMR release associated with the application your job is running on. |
| `configurationOverrides` | [ConfigurationOverrides](shapes-1.md#configurationoverrides) | no |  | The configuration settings that are used to override default configuration. |
| `jobDriver` | [JobDriver](shapes-1.md#jobdriver) | yes |  | The job driver for the job run. |
| `tags` | map<string, string> | no | length 0..200 | The tags assigned to the job run. |
| `totalResourceUtilization` | [TotalResourceUtilization](shapes-1.md#totalresourceutilization) | no |  | The aggregate vCPU, memory, and storage resources used from the time the job starts to execute, until the time the job terminates, rounded up to the nearest second. |
| `networkConfiguration` | [NetworkConfiguration](shapes-1.md#networkconfiguration) | no |  |  |
| `totalExecutionDurationSeconds` | integer | no |  | The job run total execution duration in seconds. This field is only available for job runs in a `COMPLETED`, `FAILED`, or `CANCELLED` state. |
| `executionTimeoutMinutes` | long | no | range 0..1000000 | Returns the job run timeout value from the `StartJobRun` call. If you didn't specify a timeout, this value defaults to 720 minutes.<br>For BATCH mode job runs, the maximum value is 10080 minutes (7 days) starting with Amazon EMR release 7.11. |
| `billedResourceUtilization` | [ResourceUtilization](shapes-1.md#resourceutilization) | no |  | The aggregate vCPU, memory, and storage that Amazon Web Services has billed for the job run. The billed resources include a 1-minute minimum usage for workers, plus additional storage over 20 GB per worker. Note that billed resources do not include usage for idle pre-initialized workers. |
| `mode` | string | no |  | The mode of the job run. |
| `retryPolicy` | [RetryPolicy](shapes-1.md#retrypolicy) | no |  | The retry policy of the job run. |
| `attempt` | integer | no | range 1.. | The attempt of the job run. |
| `attemptCreatedAt` | timestamp | no |  | The date and time of when the job run attempt was created. |
| `attemptUpdatedAt` | timestamp | no |  | The date and time of when the job run attempt was last updated. |
| `startedAt` | timestamp | no |  | The date and time when the job moved to the RUNNING state. |
| `endedAt` | timestamp | no |  | The date and time when the job was terminated. |
| `queuedDurationMilliseconds` | long | no |  | The total time for a job in the QUEUED state in milliseconds. |
| `imageConfiguration` | [ImageConfiguration](shapes-1.md#imageconfiguration) | no |  |  |
| `workerTypeSpecifications` | map<string, [WorkerTypeSpecification](shapes-1.md#workertypespecification)> | no |  | The specification applied to each worker type. Includes the JobRun-level ImageConfiguration when the applicationLevelDigestResolution is false for the application. |
| `flexExecution` | [FlexExecution](shapes-1.md#flexexecution) | no |  | The Amazon EMR Serverless Flex settings for the job run. |

### JobRunAttemptSummary

- Kind: structure
- The summary of attributes associated with a job run attempt.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationId` | string | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the application the job is running on. |
| `id` | string | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the job run attempt. |
| `name` | string | no | length 1..256; pattern `.*\S.*` | The name of the job run attempt. |
| `mode` | string | no |  | The mode of the job run attempt. |
| `arn` | string | yes | length 60..1024; pattern `^arn:(aws[a-zA-Z0-9-]*):emr-serverless:.+:(\d{12}):\/applications\/[0-9a-zA-Z]+\/jobruns\/[0-9a-zA-Z]+$` | The Amazon Resource Name (ARN) of the job run. |
| `createdBy` | string | yes | length 20..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):(iam\|sts)::(\d{12})?:[\w/+=,.@-]+$` | The user who created the job run. |
| `jobCreatedAt` | timestamp | yes |  | The date and time of when the job run was created. |
| `createdAt` | timestamp | yes |  | The date and time when the job run attempt was created. |
| `updatedAt` | timestamp | yes |  | The date and time of when the job run attempt was last updated. |
| `executionRole` | string | yes | length 20..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):iam::([0-9]{12}):(role((\u002F)\|(\u002F[\u0021-\u007F]+\u002F))[\w+=,.@-]+)$` | The Amazon Resource Name (ARN) of the execution role of the job run.. |
| `state` | string | yes |  | The state of the job run attempt. |
| `stateDetails` | string | yes | length 1..256; pattern `.*\S.*` | The state details of the job run attempt. |
| `releaseLabel` | string | yes | length 1..64; pattern `^[A-Za-z0-9._/-]+$` | The Amazon EMR release label of the job run attempt. |
| `type` | string | no |  | The type of the job run, such as Spark or Hive. |
| `attempt` | integer | no | range 1.. | The attempt number of the job run execution. |
| `flexExecution` | [FlexExecution](shapes-1.md#flexexecution) | no |  | The Amazon EMR Serverless Flex settings for the job run attempt. |

### JobRunExecutionIamPolicy

- Kind: structure
- Optional IAM policy. The resulting job IAM role permissions will be an intersection of the policies passed and the policy associated with your job execution role.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policy` | string | no | length 1..2048; pattern `^([\t\n\r -ÿ]+)$` | An IAM inline policy to use as an execution IAM policy. |
| `policyArns` | list<string> | no | length 0..10 | A list of Amazon Resource Names (ARNs) to use as an execution IAM policy. |

### JobRunSummary

- Kind: structure
- The summary of attributes associated with a job run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationId` | string | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the application the job is running on. |
| `id` | string | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the job run. |
| `name` | string | no | length 1..256; pattern `.*\S.*` | The optional job run name. This doesn't have to be unique. |
| `mode` | string | no |  | The mode of the job run. |
| `arn` | string | yes | length 60..1024; pattern `^arn:(aws[a-zA-Z0-9-]*):emr-serverless:.+:(\d{12}):\/applications\/[0-9a-zA-Z]+\/jobruns\/[0-9a-zA-Z]+$` | The ARN of the job run. |
| `createdBy` | string | yes | length 20..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):(iam\|sts)::(\d{12})?:[\w/+=,.@-]+$` | The user who created the job run. |
| `createdAt` | timestamp | yes |  | The date and time when the job run was created. |
| `updatedAt` | timestamp | yes |  | The date and time when the job run was last updated. |
| `executionRole` | string | yes | length 20..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):iam::([0-9]{12}):(role((\u002F)\|(\u002F[\u0021-\u007F]+\u002F))[\w+=,.@-]+)$` | The execution role ARN of the job run. |
| `state` | string | yes |  | The state of the job run. |
| `stateDetails` | string | yes | length 1..256; pattern `.*\S.*` | The state details of the job run. |
| `releaseLabel` | string | yes | length 1..64; pattern `^[A-Za-z0-9._/-]+$` | The Amazon EMR release associated with the application your job is running on. |
| `type` | string | no |  | The type of job run, such as Spark or Hive. |
| `attempt` | integer | no | range 1.. | The attempt number of the job run execution. |
| `attemptCreatedAt` | timestamp | no |  | The date and time of when the job run attempt was created. |
| `attemptUpdatedAt` | timestamp | no |  | The date and time of when the job run attempt was last updated. |
| `flexExecution` | [FlexExecution](shapes-1.md#flexexecution) | no |  | The Amazon EMR Serverless Flex settings for the job run. |

### ManagedPersistenceMonitoringConfiguration

- Kind: structure
- The managed log persistence configuration for a job run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enabled` | boolean | no |  | Enables managed logging and defaults to true. If set to false, managed logging will be turned off. |
| `encryptionKeyArn` | string | no | length 20..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):kms:[a-zA-Z0-9\-]*:([0-9]{12}):key\/[a-zA-Z0-9-]+$` | The KMS key ARN to encrypt the logs stored in managed log persistence. |

### MaximumAllowedResources

- Kind: structure
- The maximum allowed cumulative resources for an application. No new resources will be created once the limit is hit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cpu` | string | yes | length 1..15; pattern `^[1-9][0-9]*(\s)?(vCPU\|vcpu\|VCPU)?$` | The maximum allowed CPU for an application. |
| `memory` | string | yes | length 1..15; pattern `^[1-9][0-9]*(\s)?(GB\|gb\|gB\|Gb)?$` | The maximum allowed resources for an application. |
| `disk` | string | no | length 1..15; pattern `^[1-9][0-9]*(\s)?(GB\|gb\|gB\|Gb)$` | The maximum allowed disk for an application. |

### MonitoringConfiguration

- Kind: structure
- The configuration setting for monitoring.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3MonitoringConfiguration` | [S3MonitoringConfiguration](shapes-1.md#s3monitoringconfiguration) | no |  | The Amazon S3 configuration for monitoring log publishing. |
| `managedPersistenceMonitoringConfiguration` | [ManagedPersistenceMonitoringConfiguration](shapes-1.md#managedpersistencemonitoringconfiguration) | no |  | The managed log persistence configuration for a job run. |
| `cloudWatchLoggingConfiguration` | [CloudWatchLoggingConfiguration](shapes-1.md#cloudwatchloggingconfiguration) | no |  | The Amazon CloudWatch configuration for monitoring logs. You can configure your jobs to send log information to CloudWatch. |
| `prometheusMonitoringConfiguration` | [PrometheusMonitoringConfiguration](shapes-1.md#prometheusmonitoringconfiguration) | no |  | The monitoring configuration object you can configure to send metrics to Amazon Managed Service for Prometheus for a job run. |

### NetworkConfiguration

- Kind: structure
- The network configuration for customer VPC connectivity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subnetIds` | list<string> | no | length 0..16 | The array of subnet Ids for customer VPC connectivity. |
| `securityGroupIds` | list<string> | no | length 0..5 | The array of security group Ids for customer VPC connectivity. |

### PrometheusMonitoringConfiguration

- Kind: structure
- The monitoring configuration object you can configure to send metrics to Amazon Managed Service for Prometheus for a job run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `remoteWriteUrl` | string | no | length 1..10280; pattern `^https://aps-workspaces.([a-z]{2}-[a-z-]{1,20}-[1-9]).amazonaws(.[0-9A-Za-z]{2,4})+/workspaces/[-_.0-9A-Za-z]{1,100}/api/v1/remote_write$` | The remote write URL in the Amazon Managed Service for Prometheus workspace to send metrics to. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 1..1024; pattern `.*\S.*` |  |

### ResourceUtilization

- Kind: structure
- The resource utilization for memory, storage, and vCPU for jobs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vCPUHour` | double | no |  | The aggregated vCPU used per hour from the time the job starts executing until the job is terminated. |
| `memoryGBHour` | double | no |  | The aggregated memory used per hour from the time the job starts executing until the job is terminated. |
| `storageGBHour` | double | no |  | The aggregated storage used per hour from the time the job starts executing until the job is terminated. |

### RetryPolicy

- Kind: structure
- The retry policy to use for a job run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxAttempts` | integer | no | range 1.. | Maximum number of attempts for the job run. This parameter is only applicable for `BATCH` mode. |
| `maxFailedAttemptsPerHour` | integer | no | range 1.. | Maximum number of failed attempts per hour. This [arameter is only applicable for `STREAMING` mode. |

### S3MonitoringConfiguration

- Kind: structure
- The Amazon S3 configuration for monitoring log publishing. You can configure your jobs to send log information to Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logUri` | string | no | length 1..10280; pattern `[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\r\n\t]*` | The Amazon S3 destination URI for log publishing. |
| `encryptionKeyArn` | string | no | length 20..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):kms:[a-zA-Z0-9\-]*:([0-9]{12}):key\/[a-zA-Z0-9-]+$` | The KMS key ARN to encrypt the logs published to the given Amazon S3 destination. |

### SchedulerConfiguration

- Kind: structure
- The scheduler configuration for batch and streaming jobs running on this application. Supported with release labels emr-7.0.0 and above.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `queueTimeoutMinutes` | integer | no |  | The maximum duration in minutes for the job in QUEUED state. If scheduler configuration is enabled on your application, the default value is 360 minutes (6 hours). The valid range is from 15 to 720. |
| `maxConcurrentRuns` | integer | no |  | The maximum concurrent job runs on this application. If scheduler configuration is enabled on your application, the default value is 15. The valid range is 1 to 1000. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The maximum number of resources per account has been reached.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 1..1024; pattern `.*\S.*` |  |

### Session

- Kind: structure
- Information about a session, including the session state, configuration, and timestamps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationId` | string | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the application that the session belongs to. |
| `sessionId` | string | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the session. |
| `arn` | string | yes | length 60..1024; pattern `^arn:(aws[a-zA-Z0-9-]*):emr-serverless:.+:(\d{12}):\/applications\/[0-9a-zA-Z]+\/sessions\/[0-9a-zA-Z]+$` | The Amazon Resource Name (ARN) of the session. |
| `name` | string | no | length 1..256; pattern `.*\S.*` | The optional name of the session. |
| `state` | string | yes |  | The state of the session. |
| `stateDetails` | string | yes | length 1..1024; pattern `.*\S.*` | Additional details about the current state of the session. |
| `releaseLabel` | string | yes | length 1..64; pattern `^[A-Za-z0-9._/-]+$` | The Amazon EMR release label associated with the session. |
| `executionRoleArn` | string | yes | length 20..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):iam::([0-9]{12}):(role((\u002F)\|(\u002F[\u0021-\u007F]+\u002F))[\w+=,.@-]+)$` | The Amazon Resource Name (ARN) of the execution role for the session. |
| `createdBy` | string | yes | length 20..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):(iam\|sts)::(\d{12})?:[\w/+=,.@-]+$` | The IAM principal that created the session. |
| `createdAt` | timestamp | yes |  | The date and time that the session was created. |
| `updatedAt` | timestamp | yes |  | The date and time that the session was last updated. |
| `startedAt` | timestamp | no |  | The date and time that the session moved to a running state. |
| `endedAt` | timestamp | no |  | The date and time that the session was terminated or failed. |
| `idleSince` | timestamp | no |  | The date and time that the session became idle. |
| `configurationOverrides` | [SessionConfigurationOverrides](shapes-1.md#sessionconfigurationoverrides) | no |  | The configuration overrides for the session, including runtime configuration properties. |
| `networkConfiguration` | [NetworkConfiguration](shapes-1.md#networkconfiguration) | no |  | The network configuration for customer VPC connectivity for the session. |
| `idleTimeoutMinutes` | long | no | range 0..1000000 | The idle timeout in minutes for the session. After the session remains idle for this duration, it is automatically terminated. |
| `tags` | map<string, string> | no | length 0..200 | The tags assigned to the session. |
| `totalResourceUtilization` | [TotalResourceUtilization](shapes-1.md#totalresourceutilization) | no |  | The aggregate vCPU, memory, and storage resources used from the time the session starts to execute, until the time the session terminates, rounded up to the nearest second. |
| `billedResourceUtilization` | [ResourceUtilization](shapes-1.md#resourceutilization) | no |  | The aggregate vCPU, memory, and storage that Amazon Web Services has billed for the session. The billed resources include a 1-minute minimum usage for workers, plus additional storage over 20 GB per worker. Note that billed resources do not include usage for idle pre-initialized workers. |
| `totalExecutionDurationSeconds` | long | no |  | The total execution duration of the session in seconds. |

### SessionConfigurationOverrides

- Kind: structure
- The configuration overrides for a session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `runtimeConfiguration` | list<[Configuration](shapes-1.md#configuration)> | no | length 0..100 | The runtime configuration for the session. Contains Spark configuration properties specified at session creation time. |

### SessionSummary

- Kind: structure
- The summary of attributes associated with a session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationId` | string | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the application that the session belongs to. |
| `sessionId` | string | yes | length 1..64; pattern `^[0-9a-z]+$` | The ID of the session. |
| `arn` | string | yes | length 60..1024; pattern `^arn:(aws[a-zA-Z0-9-]*):emr-serverless:.+:(\d{12}):\/applications\/[0-9a-zA-Z]+\/sessions\/[0-9a-zA-Z]+$` | The Amazon Resource Name (ARN) of the session. |
| `name` | string | no | length 1..256; pattern `.*\S.*` | The optional name of the session. |
| `state` | string | yes |  | The state of the session. |
| `stateDetails` | string | yes | length 1..1024; pattern `.*\S.*` | Additional details about the current state of the session. |
| `releaseLabel` | string | yes | length 1..64; pattern `^[A-Za-z0-9._/-]+$` | The Amazon EMR release label associated with the session. |
| `executionRoleArn` | string | yes | length 20..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):iam::([0-9]{12}):(role((\u002F)\|(\u002F[\u0021-\u007F]+\u002F))[\w+=,.@-]+)$` | The Amazon Resource Name (ARN) of the execution role for the session. |
| `createdBy` | string | yes | length 20..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):(iam\|sts)::(\d{12})?:[\w/+=,.@-]+$` | The IAM principal that created the session. |
| `createdAt` | timestamp | yes |  | The date and time that the session was created. |
| `updatedAt` | timestamp | yes |  | The date and time that the session was last updated. |

### SparkSubmit

- Kind: structure
- The configurations for the Spark submit job driver.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entryPoint` | string | yes | length 1..4096; pattern `.*\S.*`; sensitive | The entry point for the Spark submit job run. |
| `entryPointArguments` | list<string> | no | length 0..1024 | The arguments for the Spark submit job run. |
| `sparkSubmitParameters` | string | no | length 1..102400; pattern `.*\S.*`; sensitive | The parameters for the Spark submit job run. |

### TotalResourceUtilization

- Kind: structure
- The aggregate vCPU, memory, and storage resources used from the time job start executing till the time job is terminated, rounded up to the nearest second.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vCPUHour` | double | no |  | The aggregated vCPU used per hour from the time job start executing till the time job is terminated. |
| `memoryGBHour` | double | no |  | The aggregated memory used per hour from the time job start executing till the time job is terminated. |
| `storageGBHour` | double | no |  | The aggregated storage used per hour from the time job start executing till the time job is terminated. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by an Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 1..1024; pattern `.*\S.*` |  |

### WorkerResourceConfig

- Kind: structure
- The cumulative configuration requirements for every worker instance of the worker type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cpu` | string | yes | length 1..15; pattern `^[1-9][0-9]*(\s)?(vCPU\|vcpu\|VCPU)?$` | The CPU requirements for every worker instance of the worker type. |
| `memory` | string | yes | length 1..15; pattern `^[1-9][0-9]*(\s)?(GB\|gb\|gB\|Gb)?$` | The memory requirements for every worker instance of the worker type. |
| `disk` | string | no | length 1..15; pattern `^[1-9][0-9]*(\s)?(GB\|gb\|gB\|Gb)$` | The disk requirements for every worker instance of the worker type. |
| `diskType` | string | no | pattern `^(SHUFFLE_OPTIMIZED\|[Ss]huffle_[Oo]ptimized\|STANDARD\|[Ss]tandard)$` | The disk type for every worker instance of the work type. Shuffle optimized disks have higher performance characteristics and are better for shuffle heavy workloads. Default is `STANDARD`. |

### WorkerTypeSpecification

- Kind: structure
- The specifications for a worker type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageConfiguration` | [ImageConfiguration](shapes-1.md#imageconfiguration) | no |  | The image configuration for a worker type. |

### WorkerTypeSpecificationInput

- Kind: structure
- The specifications for a worker type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageConfiguration` | [ImageConfigurationInput](shapes-1.md#imageconfigurationinput) | no |  | The image configuration for a worker type. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/emr-serverless/service/2021-07-13/emr-serverless-2021-07-13.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
