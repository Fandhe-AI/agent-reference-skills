---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/emr-containers/service/2020-10-01/emr-containers-2020-10-01.json
---

# Amazon EMR Containers data types (emr-containers)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `emr-containers`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/emr-containers/service/2020-10-01/emr-containers-2020-10-01.json#L1429-L1439 (shape `CertificateProviderType`, lines 1429-1439 of the model file, verbatim):

```json
    "com.amazonaws.emrcontainers#CertificateProviderType": {
      "type": "enum",
      "members": {
        "PEM": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "PEM"
          }
        }
      }
    },
```

## Options / Props

### AllowAWSToRetainLogs

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### AuthenticationConfiguration

- Kind: structure
- Contains the authentication settings for a security configuration, including Identity Center and IAM configuration options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identityCenterConfiguration` | [IdentityCenterConfiguration](shapes-1.md#identitycenterconfiguration) | no |  | The IAM Identity Center configuration to use for authentication. |
| `iamConfiguration` | [IAMConfiguration](shapes-1.md#iamconfiguration) | no |  | The IAM configuration to use for authentication. |

### AuthorizationConfiguration

- Kind: structure
- Authorization-related configuration inputs for the security configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lakeFormationConfiguration` | [LakeFormationConfiguration](shapes-1.md#lakeformationconfiguration) | no |  | Lake Formation related configuration inputs for the security configuration. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | Encryption-related configuration input for the security configuration. |

### Certificate

- Kind: structure
- The entity representing certificate data generated for managed endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `certificateArn` | string | no | length 44..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):acm:.+:(\d{12}):certificate/.+$` | The ARN of the certificate generated for managed endpoint. |
| `certificateData` | string | no | length 0..5000; pattern `^([A-Za-z0-9+/]{4})*([A-Za-z0-9+/]{4}\|[A-Za-z0-9+/]{3}=\|[A-Za-z0-9+/]{2}==)?$` | The base64 encoded PEM certificate data generated for managed endpoint. |

### CertificateProviderType

- Kind: enum

| Value | Description |
|---|---|
| `PEM` |  |

### CloudWatchMonitoringConfiguration

- Kind: structure
- A configuration for CloudWatch monitoring. You can configure your jobs to send log information to CloudWatch Logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | yes | length 1..512; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the log group for log publishing. |
| `logStreamNamePrefix` | string | no | length 1..256; pattern `\S` | The specified name prefix for log streams. |

### Configuration

- Kind: structure
- A configuration specification to be used when provisioning virtual clusters, which can include configurations for applications and software bundled with Amazon EMR on EKS. A configuration consists of a classification, properties, and optional nested configurations. A classification refers to an application-specific configuration file. Properties are the settings you want to change in that file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `classification` | string | yes | length 1..1024; pattern `\S` | The classification within a configuration. |
| `properties` | map<string, string> | no | length 0..100; sensitive | A set of properties specified within a configuration classification. |
| `configurations` | list<[Configuration](shapes-1.md#configuration)> | no | length 0..100 | A list of additional configurations to apply within a configuration object. |

### ConfigurationOverrides

- Kind: structure
- A configuration specification to be used to override existing configurations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationConfiguration` | list<[Configuration](shapes-1.md#configuration)> | no | length 0..100 | The configurations for the application running by the job run. |
| `monitoringConfiguration` | [MonitoringConfiguration](shapes-1.md#monitoringconfiguration) | no |  | The configurations for monitoring. |

### ContainerInfo

- Kind: union
- The information about the container used for a job run or a managed endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eksInfo` | [EksInfo](shapes-1.md#eksinfo) | no |  | The information about the Amazon EKS cluster. |

### ContainerLogRotationConfiguration

- Kind: structure
- The settings for container log rotation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rotationSize` | string | yes | length 3..12; pattern `^\d+(\.\d+)?[KMG][Bb]?$` | The file size at which to rotate logs. Minimum of 2KB, Maximum of 2GB. |
| `maxFilesToKeep` | integer | yes | range 1..50 | The number of files to keep in container after rotation. |

### ContainerProvider

- Kind: structure
- The information about the container provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [ContainerProviderType](shapes-1.md#containerprovidertype) | yes |  | The type of the container provider. Amazon EKS is the only supported type as of now. |
| `id` | string | yes | length 1..100; pattern `^[0-9A-Za-z][A-Za-z0-9\-_]*$` | The ID of the container cluster. |
| `info` | [ContainerInfo](shapes-1.md#containerinfo) | no |  | The information about the container cluster. |

### ContainerProviderType

- Kind: enum

| Value | Description |
|---|---|
| `EKS` |  |

### Credentials

- Kind: union
- The structure containing the session token being returned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `token` | string | no | length 1..; pattern `^.*\S.*$`; sensitive | The actual session token being returned. |

### EKSRequestThrottledException

- Kind: structure (error, client, HTTP 429)
- The request exceeded the Amazon EKS API operation limits.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..1024; pattern `\S` |  |

### EksInfo

- Kind: structure
- The information about the Amazon EKS cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespace` | string | no | length 1..63; pattern `^[a-z0-9]([-a-z0-9]*[a-z0-9])?$` | The namespaces of the Amazon EKS cluster. |
| `nodeLabel` | string | no | length 1..64; pattern `^[a-z0-9](?:[a-z0-9-]*[a-z0-9])?$` | The nodeLabel of the nodes where the resources of this virtual cluster can get scheduled. It requires relevant scaling and policy engine addons. |

### EncryptionConfiguration

- Kind: structure
- Configurations related to encryption for the security configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inTransitEncryptionConfiguration` | [InTransitEncryptionConfiguration](shapes-1.md#intransitencryptionconfiguration) | no |  | In-transit encryption-related input for the security configuration. |

### Endpoint

- Kind: structure
- This entity represents the endpoint that is managed by Amazon EMR on EKS.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1..64; pattern `^[0-9a-z]+$` | The ID of the endpoint. |
| `name` | string | no | length 1..64; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the endpoint. |
| `arn` | string | no | length 60..1024; pattern `^arn:(aws[a-zA-Z0-9-]*):emr-containers:.+:(\d{12}):\/virtualclusters\/[0-9a-zA-Z]+\/endpoints\/[0-9a-zA-Z]+$` | The ARN of the endpoint. |
| `virtualClusterId` | string | no | length 1..64; pattern `^[0-9a-z]+$` | The ID of the endpoint's virtual cluster. |
| `type` | string | no | length 1..64; pattern `\S` | The type of the endpoint. |
| `state` | [EndpointState](shapes-1.md#endpointstate) | no |  | The state of the endpoint. |
| `releaseLabel` | string | no | length 1..64; pattern `^[\.\-_/A-Za-z0-9]+$` | The EMR release version to be used for the endpoint. |
| `executionRoleArn` | string | no | length 20..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):iam::(\d{12})?:(role((\u002F)\|(\u002F[\u0021-\u007F]+\u002F))[\w+=,.@-]+)$` | The execution role ARN of the endpoint. |
| `certificateArn` | string | no | length 44..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):acm:.+:(\d{12}):certificate/.+$`; deprecated: Customer provided certificate-arn is deprecated and would be removed in future. | The certificate ARN of the endpoint. This field is under deprecation and will be removed in future. |
| `certificateAuthority` | [Certificate](shapes-1.md#certificate) | no |  | The certificate generated by emr control plane on customer behalf to secure the managed endpoint. |
| `configurationOverrides` | [ConfigurationOverrides](shapes-1.md#configurationoverrides) | no |  | The configuration settings that are used to override existing configurations for endpoints. |
| `serverUrl` | string | no | length 1..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\r\n\t]*$` | The server URL of the endpoint. |
| `authProxyUrl` | string | no | length 1..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\r\n\t]*$` | The authentication proxy URL of the endpoint. |
| `createdAt` | timestamp | no |  | The date and time when the endpoint was created. |
| `securityGroup` | string | no | length 1..256; pattern `\S` | The security group configuration of the endpoint. |
| `subnetIds` | list<string> | no |  | The subnet IDs of the endpoint. |
| `stateDetails` | string | no | length 1..256; pattern `\S` | Additional details of the endpoint state. |
| `failureReason` | [FailureReason](shapes-1.md#failurereason) | no |  | The reasons why the endpoint has failed. |
| `tags` | map<string, string> | no | length 0..50 | The tags of the endpoint. |

### EndpointState

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `TERMINATING` |  |
| `TERMINATED` |  |
| `TERMINATED_WITH_ERRORS` |  |

### FailureReason

- Kind: enum

| Value | Description |
|---|---|
| `INTERNAL_ERROR` |  |
| `USER_ERROR` |  |
| `VALIDATION_ERROR` |  |
| `CLUSTER_UNAVAILABLE` |  |

### IAMConfiguration

- Kind: structure
- Contains the IAM settings for a security configuration, including the system role used for authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `systemRole` | string | no | length 20..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):iam::(\d{12})?:(role((\u002F)\|(\u002F[\u0021-\u007F]+\u002F))[\w+=,.@-]+)$` | The Amazon Resource Name (ARN) of the system role used by the security configuration. |

### IdentityCenterConfiguration

- Kind: structure
- Contains the IAM Identity Center settings for a security configuration, including instance ARN, application assignment requirements, and application ARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enableIdentityCenter` | boolean | no |  | Specifies whether Identity Center is enabled for the security configuration. |
| `identityCenterApplicationAssignmentRequired` | boolean | no |  | Specifies whether user assignment is required for the Identity Center application. |
| `identityCenterInstanceARN` | string | no | length 10..1224; pattern `^arn:(aws[a-zA-Z0-9-]*):sso:::instance/ssoins-[0-9a-zA-Z/\\-_]+$` | The Amazon Resource Name (ARN) of the Identity Center instance. |
| `emrIdentityCenterApplicationARN` | string | no | pattern `^arn:(aws[a-zA-Z0-9-]*):sso:::application/ssoins-[0-9a-zA-Z/\\-_]+/apl-[0-9a-zA-Z/\\-_]+$` | The Amazon Resource Name (ARN) of the Amazon EMR Identity Center application. |

### InTransitEncryptionConfiguration

- Kind: structure
- Configurations related to in-transit encryption for the security configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tlsCertificateConfiguration` | [TLSCertificateConfiguration](shapes-1.md#tlscertificateconfiguration) | no |  | TLS certificate-related configuration input for the security configuration. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- This is an internal server exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..1024; pattern `\S` |  |

### JobDriver

- Kind: structure
- Specify the driver that the job runs on. Exactly one of the two available job drivers is required, either sparkSqlJobDriver or sparkSubmitJobDriver.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sparkSubmitJobDriver` | [SparkSubmitJobDriver](shapes-1.md#sparksubmitjobdriver) | no |  | The job driver parameters specified for spark submit. |
| `sparkSqlJobDriver` | [SparkSqlJobDriver](shapes-1.md#sparksqljobdriver) | no |  | The job driver for job type. |

### JobRun

- Kind: structure
- This entity describes a job run. A job run is a unit of work, such as a Spark jar, PySpark script, or SparkSQL query, that you submit to Amazon EMR on EKS.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1..64; pattern `^[0-9a-z]+$` | The ID of the job run. |
| `name` | string | no | length 1..64; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the job run. |
| `virtualClusterId` | string | no | length 1..64; pattern `^[0-9a-z]+$` | The ID of the job run's virtual cluster. |
| `arn` | string | no | length 60..1024; pattern `^arn:(aws[a-zA-Z0-9-]*):emr-containers:.+:(\d{12}):\/virtualclusters\/[0-9a-zA-Z]+\/jobruns\/[0-9a-zA-Z]+$` | The ARN of job run. |
| `state` | [JobRunState](shapes-1.md#jobrunstate) | no |  | The state of the job run. |
| `clientToken` | string | no | length 1..64; pattern `\S` | The client token used to start a job run. |
| `executionRoleArn` | string | no | length 20..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):iam::(\d{12})?:(role((\u002F)\|(\u002F[\u0021-\u007F]+\u002F))[\w+=,.@-]+)$` | The execution role ARN of the job run. |
| `releaseLabel` | string | no | length 1..64; pattern `^[\.\-_/A-Za-z0-9]+$` | The release version of Amazon EMR. |
| `configurationOverrides` | [ConfigurationOverrides](shapes-1.md#configurationoverrides) | no |  | The configuration settings that are used to override default configuration. |
| `jobDriver` | [JobDriver](shapes-1.md#jobdriver) | no |  | Parameters of job driver for the job run. |
| `createdAt` | timestamp | no |  | The date and time when the job run was created. |
| `createdBy` | string | no | length 20..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):(iam\|sts)::(\d{12})?:[\w/+=,.@-]+$` | The user who created the job run. |
| `finishedAt` | timestamp | no |  | The date and time when the job run has finished. |
| `stateDetails` | string | no | length 1..256; pattern `\S` | Additional details of the job run state. |
| `failureReason` | [FailureReason](shapes-1.md#failurereason) | no |  | The reasons why the job run has failed. |
| `tags` | map<string, string> | no | length 0..50 | The assigned tags of the job run. |
| `retryPolicyConfiguration` | [RetryPolicyConfiguration](shapes-1.md#retrypolicyconfiguration) | no |  | The configuration of the retry policy that the job runs on. |
| `retryPolicyExecution` | [RetryPolicyExecution](shapes-1.md#retrypolicyexecution) | no |  | The current status of the retry policy executed on the job. |

### JobRunState

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `SUBMITTED` |  |
| `RUNNING` |  |
| `FAILED` |  |
| `CANCELLED` |  |
| `CANCEL_PENDING` |  |
| `COMPLETED` |  |

### JobTemplate

- Kind: structure
- This entity describes a job template. Job template stores values of StartJobRun API request in a template and can be used to start a job run. Job template allows two use cases: avoid repeating recurring StartJobRun API request values, enforcing certain values in StartJobRun API request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..64; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the job template. |
| `id` | string | no | length 1..64; pattern `^[0-9a-z]+$` | The ID of the job template. |
| `arn` | string | no | length 60..1024; pattern `^arn:(aws[a-zA-Z0-9-]*):emr-containers:.+:(\d{12}):\/jobtemplates\/[0-9a-zA-Z]+$` | The ARN of the job template. |
| `createdAt` | timestamp | no |  | The date and time when the job template was created. |
| `createdBy` | string | no | length 20..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):(iam\|sts)::(\d{12})?:[\w/+=,.@-]+$` | The user who created the job template. |
| `tags` | map<string, string> | no | length 0..50 | The tags assigned to the job template. |
| `jobTemplateData` | [JobTemplateData](shapes-1.md#jobtemplatedata) | yes |  | The job template data which holds values of StartJobRun API request. |
| `kmsKeyArn` | string | no | length 3..2048; pattern `^(arn:(aws[a-zA-Z0-9-]*):kms:.+:(\d{12})?:key\/[(0-9a-zA-Z)-?]+\|\$\{[a-zA-Z]\w*\})$` | The KMS key ARN used to encrypt the job template. |
| `decryptionError` | string | no | length 1..2048; pattern `\S` | The error message in case the decryption of job template fails. |

### JobTemplateData

- Kind: structure
- The values of StartJobRun API requests used in job runs started using the job template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `executionRoleArn` | string | yes | length 4..2048; pattern `^(^arn:(aws[a-zA-Z0-9-]*):iam::(\d{12})?:(role((\u002F)\|(\u002F[\u0021-\u007F]+\u002F))[\w+=,.@-]+)$)\|([\.\-_\#A-Za-z0-9\$\{\}]+)$` | The execution role ARN of the job run. |
| `releaseLabel` | string | yes | length 1..64; pattern `^([\.\-_/A-Za-z0-9]+\|\$\{[a-zA-Z]\w*\})$` | The release version of Amazon EMR. |
| `configurationOverrides` | [ParametricConfigurationOverrides](shapes-1.md#parametricconfigurationoverrides) | no |  | The configuration settings that are used to override defaults configuration. |
| `jobDriver` | [JobDriver](shapes-1.md#jobdriver) | yes |  |  |
| `parameterConfiguration` | map<string, [TemplateParameterConfiguration](shapes-1.md#templateparameterconfiguration)> | no | length 0..100 | The configuration of parameters existing in the job template. |
| `jobTags` | map<string, string> | no | length 0..50 | The tags assigned to jobs started using the job template. |

### LakeFormationConfiguration

- Kind: structure
- Lake Formation related configuration inputs for the security configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authorizedSessionTagValue` | string | no | length 1..512; pattern `^[\.\-_/#A-Za-z0-9 ]+$` | The session tag to authorize Amazon EMR on EKS for API calls to Lake Formation. |
| `secureNamespaceInfo` | [SecureNamespaceInfo](shapes-1.md#securenamespaceinfo) | no |  | The namespace input of the system job. |
| `queryEngineRoleArn` | string | no | length 20..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):iam::(\d{12})?:(role((\u002F)\|(\u002F[\u0021-\u007F]+\u002F))[\w+=,.@-]+)$` | The query engine IAM role ARN that is tied to the secure Spark job. The `QueryEngine` role assumes the `JobExecutionRole` to execute all the Lake Formation calls. |

### ManagedLogs

- Kind: structure
- The entity that provides configuration control over managed logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allowAWSToRetainLogs` | [AllowAWSToRetainLogs](shapes-1.md#allowawstoretainlogs) | no |  | Determines whether Amazon Web Services can retain logs. |
| `encryptionKeyArn` | string | no | length 3..2048; pattern `^(arn:(aws[a-zA-Z0-9-]*):kms:.+:(\d{12})?:key\/[(0-9a-zA-Z)-?]+\|\$\{[a-zA-Z]\w*\})$` | The Amazon resource name (ARN) of the encryption key for logs. |

### MonitoringConfiguration

- Kind: structure
- Configuration setting for monitoring.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `managedLogs` | [ManagedLogs](shapes-1.md#managedlogs) | no |  | The entity that controls configuration for managed logs. |
| `persistentAppUI` | [PersistentAppUI](shapes-1.md#persistentappui) | no |  | Monitoring configurations for the persistent application UI. |
| `cloudWatchMonitoringConfiguration` | [CloudWatchMonitoringConfiguration](shapes-1.md#cloudwatchmonitoringconfiguration) | no |  | Monitoring configurations for CloudWatch. |
| `s3MonitoringConfiguration` | [S3MonitoringConfiguration](shapes-1.md#s3monitoringconfiguration) | no |  | Amazon S3 configuration for monitoring log publishing. |
| `containerLogRotationConfiguration` | [ContainerLogRotationConfiguration](shapes-1.md#containerlogrotationconfiguration) | no |  | Enable or disable container log rotation. |

### ParametricCloudWatchMonitoringConfiguration

- Kind: structure
- A configuration for CloudWatch monitoring. You can configure your jobs to send log information to CloudWatch Logs. This data type allows job template parameters to be specified within.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logGroupName` | string | no | length 1..512; pattern `^[\.\-_/#A-Za-z0-9\$\{\}]+$` | The name of the log group for log publishing. |
| `logStreamNamePrefix` | string | no | length 1..256; pattern `\S` | The specified name prefix for log streams. |

### ParametricConfigurationOverrides

- Kind: structure
- A configuration specification to be used to override existing configurations. This data type allows job template parameters to be specified within.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `applicationConfiguration` | list<[Configuration](shapes-1.md#configuration)> | no | length 0..100 | The configurations for the application running by the job run. |
| `monitoringConfiguration` | [ParametricMonitoringConfiguration](shapes-1.md#parametricmonitoringconfiguration) | no |  | The configurations for monitoring. |

### ParametricMonitoringConfiguration

- Kind: structure
- Configuration setting for monitoring. This data type allows job template parameters to be specified within.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `persistentAppUI` | string | no | length 1..512; pattern `^[\.\-_/#A-Za-z0-9\$\{\}]+$` | Monitoring configurations for the persistent application UI. |
| `cloudWatchMonitoringConfiguration` | [ParametricCloudWatchMonitoringConfiguration](shapes-1.md#parametriccloudwatchmonitoringconfiguration) | no |  | Monitoring configurations for CloudWatch. |
| `s3MonitoringConfiguration` | [ParametricS3MonitoringConfiguration](shapes-1.md#parametrics3monitoringconfiguration) | no |  | Amazon S3 configuration for monitoring log publishing. |

### ParametricS3MonitoringConfiguration

- Kind: structure
- Amazon S3 configuration for monitoring log publishing. You can configure your jobs to send log information to Amazon S3. This data type allows job template parameters to be specified within.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logUri` | string | no | length 1..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\r\n\t]*$` | Amazon S3 destination URI for log publishing. |

### PersistentAppUI

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### RequestThrottledException

- Kind: structure (error, client, HTTP 400)
- The request throttled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..1024; pattern `\S` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 400)
- The specified resource was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..1024; pattern `\S` |  |

### RetryPolicyConfiguration

- Kind: structure
- The configuration of the retry policy that the job runs on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxAttempts` | integer | yes |  | The maximum number of attempts on the job's driver. |

### RetryPolicyExecution

- Kind: structure
- The current status of the retry policy executed on the job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `currentAttemptCount` | integer | yes |  | The current number of attempts made on the driver of the job. |

### S3MonitoringConfiguration

- Kind: structure
- Amazon S3 configuration for monitoring log publishing. You can configure your jobs to send log information to Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logUri` | string | yes | length 1..10280; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDBFF-\uDC00\uDFFF\r\n\t]*$` | Amazon S3 destination URI for log publishing. |
| `encryptionKeyArn` | string | no | length 3..2048; pattern `^(arn:(aws[a-zA-Z0-9-]*):kms:.+:(\d{12})?:key\/[(0-9a-zA-Z)-?]+\|\$\{[a-zA-Z]\w*\})$` | The Amazon Resource Name (ARN) of the encryption key for logs. |

### SchedulerConfiguration

- Kind: structure
- The scheduler configuration for a virtual cluster on Amazon EMR on EKS. It controls how many job runs can run concurrently and how many can wait in the queue. If you omit this configuration, the service applies a default limit of 1,000 concurrent job runs and does not limit queue depth.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxInQueueJobRuns` | integer | no | range 1..1000 | The maximum number of job runs that can be in the `PENDING` or `SUBMITTED` state at any time for the virtual cluster. When the queue is full, the service rejects `StartJobRun` requests with a `ValidationException`. If you omit this field, the service applies no queue-depth limit. |
| `maxConcurrentJobRuns` | integer | no | range 1..1000 | The maximum number of job runs that can be in the `RUNNING` state at any time for the virtual cluster. As running slots free up, queued job runs start automatically. If you omit this field, the service applies a default limit of 1,000 concurrent job runs to the virtual cluster. |

### SchedulerStatus

- Kind: structure
- The current job-run counts for a virtual cluster, reflecting how much of the configured scheduler capacity is in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `currentInQueueJobRuns` | integer | no | range 0..; model default `0` | The number of job runs currently waiting in the queue (`PENDING` or `SUBMITTED`) for the virtual cluster. |
| `currentConcurrentJobRuns` | integer | no | range 0..; model default `0` | The number of job runs currently in the `RUNNING` state for the virtual cluster. |

### SecureNamespaceInfo

- Kind: structure
- Namespace inputs for the system job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterId` | string | no | length 1..100; pattern `^[0-9A-Za-z][A-Za-z0-9\-_]*$` | The ID of the Amazon EKS cluster where Amazon EMR on EKS jobs run. |
| `namespace` | string | no | length 1..63; pattern `^[a-z0-9]([-a-z0-9]*[a-z0-9])?$` | The namespace of the Amazon EKS cluster where the system jobs run. |

### SecurityConfiguration

- Kind: structure
- Inputs related to the security configuration. Security configurations in Amazon EMR on EKS are templates for different security setups. You can use security configurations to configure the Lake Formation integration setup. You can also create a security configuration to re-use a security setup each time you create a virtual cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1..64; pattern `^[0-9a-z]+$` | The ID of the security configuration. |
| `name` | string | no | length 1..64; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the security configuration. |
| `arn` | string | no | length 60..1024; pattern `^arn:(aws[a-zA-Z0-9-]*):emr-containers:.+:(\d{12}):\/securityconfigurations\/[0-9a-zA-Z]+$` | The ARN (Amazon Resource Name) of the security configuration. |
| `createdAt` | timestamp | no |  | The date and time that the job run was created. |
| `createdBy` | string | no | length 20..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):(iam\|sts)::(\d{12})?:[\w/+=,.@-]+$` | The user who created the job run. |
| `securityConfigurationData` | [SecurityConfigurationData](shapes-1.md#securityconfigurationdata) | no |  | Security configuration inputs for the request. |
| `tags` | map<string, string> | no | length 0..50 | The tags to assign to the security configuration. |

### SecurityConfigurationData

- Kind: structure
- Configurations related to the security configuration for the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authorizationConfiguration` | [AuthorizationConfiguration](shapes-1.md#authorizationconfiguration) | no |  | Authorization-related configuration input for the security configuration. |
| `authenticationConfiguration` | [AuthenticationConfiguration](shapes-1.md#authenticationconfiguration) | no |  | Authentication-related configuration input for the security configuration. |

### SparkSqlJobDriver

- Kind: structure
- The job driver for job type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entryPoint` | string | no | length 1..256; pattern `\S`; sensitive | The SQL file to be executed. |
| `sparkSqlParameters` | string | no | length 1..102400; pattern `\S`; sensitive | The Spark parameters to be included in the Spark SQL command. |

### SparkSubmitJobDriver

- Kind: structure
- The information about job driver for Spark submit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entryPoint` | string | yes | length 1..256; pattern `\S`; sensitive | The entry point of job application. |
| `entryPointArguments` | list<string> | no |  | The arguments for job application. |
| `sparkSubmitParameters` | string | no | length 1..102400; pattern `\S`; sensitive | The Spark submit parameters that are used for job runs. |

### TLSCertificateConfiguration

- Kind: structure
- Configurations related to the TLS certificate for the security configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `certificateProviderType` | [CertificateProviderType](shapes-1.md#certificateprovidertype) | no |  | The TLS certificate type. Acceptable values: `PEM` or `Custom`. |
| `publicCertificateSecretArn` | string | no | length 3..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):secretsmanager:.+:(\d{12}):secret:[0-9a-zA-Z/_+=.@-]+$` | Secrets Manager ARN that contains the public TLS certificate contents, used for communication between the user job and the system job. |
| `privateCertificateSecretArn` | string | no | length 3..2048; pattern `^arn:(aws[a-zA-Z0-9-]*):secretsmanager:.+:(\d{12}):secret:[0-9a-zA-Z/_+=.@-]+$` | Secrets Manager ARN that contains the private TLS certificate contents, used for communication between the user job and the system job. |

### TemplateParameterConfiguration

- Kind: structure
- The configuration of a job template parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [TemplateParameterDataType](shapes-1.md#templateparameterdatatype) | no |  | The type of the job template parameter. Allowed values are: ‘STRING’, ‘NUMBER’. |
| `defaultValue` | string | no | length 1..1024; pattern `\S` | The default value for the job template parameter. |

### TemplateParameterDataType

- Kind: enum

| Value | Description |
|---|---|
| `NUMBER` |  |
| `STRING` |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- There are invalid parameters in the client request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 1..1024; pattern `\S` |  |

### VirtualCluster

- Kind: structure
- This entity describes a virtual cluster. A virtual cluster is a Kubernetes namespace that Amazon EMR is registered with. Amazon EMR uses virtual clusters to run jobs and host endpoints. Multiple virtual clusters can be backed by the same physical cluster. However, each virtual cluster maps to one namespace on an Amazon EKS cluster. Virtual clusters do not create any active resources that contribute to your bill or that require lifecycle management outside the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 1..64; pattern `^[0-9a-z]+$` | The ID of the virtual cluster. |
| `name` | string | no | length 1..64; pattern `^[\.\-_/#A-Za-z0-9]+$` | The name of the virtual cluster. |
| `arn` | string | no | length 60..1024; pattern `^arn:(aws[a-zA-Z0-9-]*):emr-containers:.+:(\d{12}):\/virtualclusters\/[0-9a-zA-Z]+$` | The ARN of the virtual cluster. |
| `state` | [VirtualClusterState](shapes-1.md#virtualclusterstate) | no |  | The state of the virtual cluster. Virtual clusters that are created asynchronously start in `SUBMITTED` and move through `BOOTSTRAPPING` to `RUNNING`. Valid values:<br>- `SUBMITTED` - The service accepted the request to create the virtual cluster, and creation hasn't started yet.<br>- `BOOTSTRAPPING` - The service is provisioning the virtual cluster.<br>- `RUNNING` - The virtual cluster is ready.<br>- `TERMINATING` - The virtual cluster is being deleted, or is being cleaned up after its creation failed.<br>- `TERMINATED` - The virtual cluster is deleted. This is a terminal state.<br>- `TERMINATED_WITH_ERRORS` - The virtual cluster terminated with errors. This is a terminal state. For the cause, see `stateDetails` and `failureReason`.<br>- `ARRESTED` - The virtual cluster can't be used, and action is required before it can return to service. |
| `containerProvider` | [ContainerProvider](shapes-1.md#containerprovider) | no |  | The container provider of the virtual cluster. |
| `createdAt` | timestamp | no |  | The date and time when the virtual cluster is created. |
| `tags` | map<string, string> | no | length 0..50 | The assigned tags of the virtual cluster. |
| `securityConfigurationId` | string | no | length 1..64; pattern `^[0-9a-z]+$` | The ID of the security configuration. |
| `sessionEnabled` | boolean | no |  | Specifies whether the virtual cluster has session support enabled. |
| `schedulerConfiguration` | [SchedulerConfiguration](shapes-1.md#schedulerconfiguration) | no |  | The scheduler configuration (concurrency and queue limits) applied to the virtual cluster. The service does not return this field when no scheduler limits are configured. |
| `schedulerStatus` | [SchedulerStatus](shapes-1.md#schedulerstatus) | no |  | The current in-queue and concurrent job-run counts for the virtual cluster. |
| `stateDetails` | string | no | length 1..256; pattern `\S` | The details about the current state of the virtual cluster. |
| `failureReason` | [FailureReason](shapes-1.md#failurereason) | no |  | The reason for the virtual cluster to be in its current state. |

### VirtualClusterState

- Kind: enum

| Value | Description |
|---|---|
| `RUNNING` |  |
| `TERMINATING` |  |
| `TERMINATED` |  |
| `ARRESTED` |  |
| `SUBMITTED` |  |
| `BOOTSTRAPPING` |  |
| `TERMINATED_WITH_ERRORS` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/emr-containers/service/2020-10-01/emr-containers-2020-10-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `Endpoint`: `certificateArn` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Customer provided certificate-arn is deprecated and would be removed in future.").

## Related

- [README](README.md)
