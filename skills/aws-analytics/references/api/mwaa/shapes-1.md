---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/mwaa/service/2020-07-01/mwaa-2020-07-01.json
---

# AmazonMWAA data types (mwaa)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `mwaa`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/mwaa/service/2020-07-01/mwaa-2020-07-01.json#L4-L16 (shape `AccessDeniedException`, lines 4-16 of the model file, verbatim):

```json
    "com.amazonaws.mwaa#AccessDeniedException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "smithy.api#String"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Access to the Apache Airflow Web UI or CLI has been denied due to insufficient permissions. To learn more, see <a href=\"https://docs.aws.amazon.com/mwaa/latest/userguide/access-policies.html\">Accessing an Amazon MWAA environment</a>.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 403
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- Access to the Apache Airflow Web UI or CLI has been denied due to insufficient permissions. To learn more, see [Accessing an Amazon MWAA environment](https://docs.aws.amazon.com/mwaa/latest/userguide/access-policies.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Dimension

- Kind: structure
- Deprecated: This type is for internal use and not meant for public use. Data set for this type will be ignored.
- Internal only. Represents the dimensions of a metric. To learn more about the metrics published to Amazon CloudWatch, see [Amazon MWAA performance metrics in Amazon CloudWatch](https://docs.aws.amazon.com/mwaa/latest/userguide/cw-metrics.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | Internal only. The name of the dimension. |
| `Value` | string | yes |  | Internal only. The value of the dimension. |

### Environment

- Kind: structure
- Describes an Amazon Managed Workflows for Apache Airflow (MWAA) environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..80; pattern `^[a-zA-Z][0-9a-zA-Z-_]*$` | The name of the Amazon MWAA environment. For example, `MyMWAAEnvironment`. |
| `Status` | string | no |  | The status of the Amazon MWAA environment.<br>Valid values:<br>- `CREATING` - The request to create the environment is in progress.<br>- `CREATING_SNAPSHOT` - The request to update environment details, or upgrade the environment version, is in progress and Amazon MWAA is creating a storage volume snapshot of the Amazon RDS database cluster associated with the environment. A database snapshot is a backup created at a specific point in time. Amazon MWAA uses snapshots to recover environment metadata if the process to update or upgrade an environment fails.<br>- `CREATE_FAILED` - The request to create the environment failed and the environment was not created.<br>- `AVAILABLE` - The request was successful and the environment is ready to use.<br>- `PENDING` - The request was successful, but the process to create the environment is paused until you create the required VPC endpoints in your VPC. After you create the VPC endpoints, the process resumes.<br>- `UPDATING` - The request to update the environment is in progress.<br>- `ROLLING_BACK` - The request to update environment details or upgrade the environment version failed and Amazon MWAA is restoring the environment using the latest storage volume snapshot.<br>- `DELETING` - The request to delete the environment is in progress.<br>- `DELETED` - The request to delete the environment is complete, and the environment has been deleted.<br>- `UNAVAILABLE` - The request failed, but the environment did not return to its previous state and is not stable.<br>- `UPDATE_FAILED` - The request to update the environment failed and the environment was restored to its previous state successfully and is ready to use.<br>- `MAINTENANCE` - The environment is undergoing maintenance. Depending on the type of work Amazon MWAA is performing, your environment might be unavailable during this process. Note that as part of the maintenance work, Amazon MWAA performs with a `GRACEFUL` [`workerReplacementStrategy`](https://docs.aws.amazon.com/mwaa/latest/API/API_UpdateEnvironment.html#mwaa-UpdateEnvironment-request-WorkerReplacementStrategy).<br>You can review our troubleshooting guide for a list of common errors and their solutions. For more information, refer to [Amazon MWAA troubleshooting](https://docs.aws.amazon.com/mwaa/latest/userguide/troubleshooting.html). |
| `Arn` | string | no | length 1..1224; pattern `^arn:aws(-[a-z]+)?:airflow:[a-z0-9\-]+:\d{12}:environment/\w+` | The Amazon Resource Name (ARN) of the Amazon MWAA environment. |
| `CreatedAt` | timestamp | no |  | The day and time the environment was created. |
| `WebserverUrl` | string | no | length 1..256; pattern `^https://.+$` | The Apache Airflow web server host name for the Amazon MWAA environment. For more information, refer to [Accessing the Apache Airflow UI](https://docs.aws.amazon.com/mwaa/latest/userguide/access-airflow-ui.html). |
| `ExecutionRoleArn` | string | no | length 1..1224; pattern `^arn:aws(-[a-z]+)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the execution role in IAM that allows MWAA to access Amazon Web Services resources in your environment. For example, `arn:aws:iam::123456789:role/my-execution-role`. For more information, refer to [Amazon MWAA Execution role](https://docs.aws.amazon.com/mwaa/latest/userguide/mwaa-create-role.html). |
| `ServiceRoleArn` | string | no | length 1..1224; pattern `^arn:aws(-[a-z]+)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) for the service-linked role of the environment. For more information, refer to [Amazon MWAA Service-linked role](https://docs.aws.amazon.com/mwaa/latest/userguide/mwaa-slr.html). |
| `KmsKey` | string | no | length 1..1224; pattern `^(((arn:aws(-[a-z]+)?:kms:[a-z]{2}-[a-z]+-\d:\d+:)?key\/)?[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}\|(arn:aws(-[a-z]+)?:kms:[a-z]{2}-[a-z]+-\d:\d+:)?alias/.+)$` | The KMS encryption key used to encrypt the data in your environment. |
| `AirflowVersion` | string | no | length 1..32; pattern `^[0-9a-z.]+$` | The Apache Airflow version on your environment.<br>Valid values: `2.7.2`, `2.8.1`, `2.9.2`, `2.10.1`, `2.10.3`, `2.11.0`, and `3.0.6`. |
| `SourceBucketArn` | string | no | length 1..1224; pattern `^arn:aws(-[a-z]+)?:s3:::[a-z0-9.\-]+$` | The Amazon Resource Name (ARN) of the Amazon S3 bucket where your DAG code and supporting files are stored. For example, `arn:aws:s3:::my-airflow-bucket-unique-name`. For more information, refer to [Create an Amazon S3 bucket for Amazon MWAA](https://docs.aws.amazon.com/mwaa/latest/userguide/mwaa-s3-bucket.html). |
| `DagS3Path` | string | no | length 0..1024; pattern `.*` | The relative path to the DAGs folder in your Amazon S3 bucket. For example, `s3://mwaa-environment/dags`. For more information, refer to [Adding or updating DAGs](https://docs.aws.amazon.com/mwaa/latest/userguide/configuring-dag-folder.html). |
| `PluginsS3Path` | string | no | length 0..1024; pattern `.*` | The relative path to the file in your Amazon S3 bucket. For example, `s3://mwaa-environment/plugins.zip`. For more information, refer to [Installing custom plugins](https://docs.aws.amazon.com/mwaa/latest/userguide/configuring-dag-import-plugins.html). |
| `PluginsS3ObjectVersion` | string | no | length 0..1024 | The version of the `plugins.zip` file in your Amazon S3 bucket. You must specify the [version ID](https://docs.aws.amazon.com/AmazonS3/latest/userguide/versioning-workflows.html) that Amazon S3 assigns to the file.<br>Version IDs are Unicode, UTF-8 encoded, URL-ready, opaque strings that are no more than 1,024 bytes long. The following is an example:<br>`3sL4kqtJlcpXroDTDmJ+rmSpXd3dIbrHY+MTRCxf3vjVBH40Nr8X8gdRQBpUMLUo`<br>For more information, refer to [Installing custom plugins](https://docs.aws.amazon.com/mwaa/latest/userguide/configuring-dag-import-plugins.html). |
| `RequirementsS3Path` | string | no | length 0..1024; pattern `.*` | The relative path to the `requirements.txt` file in your Amazon S3 bucket. For example, `s3://mwaa-environment/requirements.txt`. For more information, refer to [Installing Python dependencies](https://docs.aws.amazon.com/mwaa/latest/userguide/working-dags-dependencies.html). |
| `RequirementsS3ObjectVersion` | string | no | length 0..1024 | The version of the `requirements.txt` file on your Amazon S3 bucket. You must specify the [version ID](https://docs.aws.amazon.com/AmazonS3/latest/userguide/versioning-workflows.html) that Amazon S3 assigns to the file.<br>Version IDs are Unicode, UTF-8 encoded, URL-ready, opaque strings that are no more than 1,024 bytes long. The following is an example:<br>`3sL4kqtJlcpXroDTDmJ+rmSpXd3dIbrHY+MTRCxf3vjVBH40Nr8X8gdRQBpUMLUo`<br>For more information, refer to [Installing Python dependencies](https://docs.aws.amazon.com/mwaa/latest/userguide/working-dags-dependencies.html). |
| `StartupScriptS3Path` | string | no |  | The relative path to the startup shell script in your Amazon S3 bucket. For example, `s3://mwaa-environment/startup.sh`.<br>Amazon MWAA runs the script as your environment starts, and before running the Apache Airflow process. You can use this script to install dependencies, modify Apache Airflow configuration options, and set environment variables. For more information, refer to [Using a startup script](https://docs.aws.amazon.com/mwaa/latest/userguide/using-startup-script.html). |
| `StartupScriptS3ObjectVersion` | string | no |  | The version of the startup shell script in your Amazon S3 bucket. You must specify the [version ID](https://docs.aws.amazon.com/AmazonS3/latest/userguide/versioning-workflows.html) that Amazon S3 assigns to the file.<br>Version IDs are Unicode, UTF-8 encoded, URL-ready, opaque strings that are no more than 1,024 bytes long. The following is an example:<br>`3sL4kqtJlcpXroDTDmJ+rmSpXd3dIbrHY+MTRCxf3vjVBH40Nr8X8gdRQBpUMLUo`<br>For more information, refer to [Using a startup script](https://docs.aws.amazon.com/mwaa/latest/userguide/using-startup-script.html). |
| `AirflowConfigurationOptions` | map<string, string> | no | sensitive | A list of key-value pairs containing the Apache Airflow configuration options attached to your environment. For more information, refer to [Apache Airflow configuration options](https://docs.aws.amazon.com/mwaa/latest/userguide/configuring-env-variables.html). |
| `EnvironmentClass` | string | no | length 1..1024 | The environment class type. Valid values: `mw1.micro`, `mw1.small`, `mw1.medium`, `mw1.large`, `mw1.xlarge`, and `mw1.2xlarge`. For more information, refer to [Amazon MWAA environment class](https://docs.aws.amazon.com/mwaa/latest/userguide/environment-class.html). |
| `MaxWorkers` | integer | no | range 1.. | The maximum number of workers that run in your environment. For example, `20`. |
| `NetworkConfiguration` | [NetworkConfiguration](shapes-1.md#networkconfiguration) | no |  | Describes the VPC networking components used to secure and enable network traffic between the Amazon Web Services resources for your environment. For more information, refer to [About networking on Amazon MWAA](https://docs.aws.amazon.com/mwaa/latest/userguide/networking-about.html). |
| `LoggingConfiguration` | [LoggingConfiguration](shapes-1.md#loggingconfiguration) | no |  | The Apache Airflow logs published to CloudWatch Logs. |
| `LastUpdate` | [LastUpdate](shapes-1.md#lastupdate) | no |  | The status of the last update on the environment. |
| `WeeklyMaintenanceWindowStart` | string | no | length 1..9; pattern `(MON\|TUE\|WED\|THU\|FRI\|SAT\|SUN):([01]\d\|2[0-3]):(00\|30)` | The day and time of the week in Coordinated Universal Time (UTC) 24-hour standard time that weekly maintenance updates are scheduled. For example: `TUE:03:30`. |
| `Tags` | map<string, string> | no | length 1..50 | The key-value tag pairs associated to your environment. For example, `"Environment": "Staging"`. For more information, refer to [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html). |
| `WebserverAccessMode` | string | no |  | The Apache Airflow web server access mode. For more information, refer to [Apache Airflow access modes](https://docs.aws.amazon.com/mwaa/latest/userguide/configuring-networking.html).<br>If set to `PUBLIC_AND_PRIVATE`, creates both a public network load balancer (NLB) for browser access and a private VPC endpoint (VPCE) for worker-to-webserver communication. This mode is only available for Apache Airflow version 3.2 and later. |
| `MinWorkers` | integer | no | range 1.. | The minimum number of workers that run in your environment. For example, `2`. |
| `Schedulers` | integer | no | range ..5 | The number of Apache Airflow schedulers that run in your Amazon MWAA environment. |
| `WebserverVpcEndpointService` | string | no | length 1..1224; pattern `^([a-z.-]+)?com\.amazonaws\.vpce\.[a-z0-9\-]+\.[a-zA-Z_0-9+=,.@\-_/]+$` | The VPC endpoint for the environment's web server. |
| `DatabaseVpcEndpointService` | string | no | length 1..1224; pattern `^([a-z.-]+)?com\.amazonaws\.vpce\.[a-z0-9\-]+\.[a-zA-Z_0-9+=,.@\-_/]+$` | The VPC endpoint for the environment's Amazon RDS database. |
| `CeleryExecutorQueue` | string | no | length 1..1224; pattern `^arn:aws(-[a-z]+)?:sqs:[a-z0-9\-]+:\d{12}:[a-zA-Z_0-9+=,.@\-_/]+$` | The queue ARN for the environment's [Celery Executor](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/executor/celery.html). Amazon MWAA uses a Celery Executor to distribute tasks across multiple workers. When you create an environment in a shared VPC, you must provide access to the Celery Executor queue from your VPC. |
| `EndpointManagement` | string | no |  | Defines whether the VPC endpoints configured for the environment are created, and managed, by the customer or by Amazon MWAA. If set to `SERVICE`, Amazon MWAA will create and manage the required VPC endpoints in your VPC. If set to `CUSTOMER`, you must create, and manage, the VPC endpoints in your VPC. |
| `MinWebservers` | integer | no | range 1.. | The minimum number of web servers that you want to run in your environment. Amazon MWAA scales the number of Apache Airflow web servers up to the number you specify for `MaxWebservers` when you interact with your Apache Airflow environment using Apache Airflow REST API, or the Apache Airflow CLI. As the transaction-per-second rate, and the network load, decrease, Amazon MWAA disposes of the additional web servers, and scales down to the number set in `MinxWebserers`.<br>Valid values: For environments larger than mw1.micro, accepts values from `2` to `5`. Defaults to `2` for all environment sizes except mw1.micro, which defaults to `1`. |
| `MaxWebservers` | integer | no | range 1.. | The maximum number of web servers that you want to run in your environment. Amazon MWAA scales the number of Apache Airflow web servers up to the number you specify for `MaxWebservers` when you interact with your Apache Airflow environment using Apache Airflow REST API, or the Apache Airflow CLI. For example, in scenarios where your workload requires network calls to the Apache Airflow REST API with a high transaction-per-second (TPS) rate, Amazon MWAA will increase the number of web servers up to the number set in `MaxWebserers`. As TPS rates decrease Amazon MWAA disposes of the additional web servers, and scales down to the number set in `MinxWebserers`.<br>Valid values: For environments larger than mw1.micro, accepts values from `2` to `5`. Defaults to `2` for all environment sizes except mw1.micro, which defaults to `1`. |
| `IdentityCenterConfiguration` | [IdentityCenterConfiguration](shapes-1.md#identitycenterconfiguration) | no |  | The Amazon Web Services IAM Identity Center configuration used to authenticate users to the Apache Airflow web UI for your environment. |
| `Teams` | map<string, [TeamConfig](shapes-1.md#teamconfig)> | no | length 1..20 | The teams configured for Apache Airflow multi-team support on your Amazon MWAA environment. Each entry maps a team name to its settings, which define the Amazon S3 location of that team's DAG code. Each team name matches the display name of the Amazon Web Services IAM Identity Center group associated with the team. For more information, refer to [Apache Airflow multi-team environments](https://docs.aws.amazon.com/mwaa/latest/userguide/multi-team-environments.html). |

### IdentityCenterConfiguration

- Kind: structure
- Describes the Amazon Web Services IAM Identity Center configuration used to authenticate users to the Apache Airflow web UI for your Amazon MWAA environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartUrl` | string | no | length 1..512; pattern `^https://.+$` | The Amazon Web Services access portal URL of the IAM Identity Center instance associated with your environment. For example, `https://my-portal.awsapps.com/start`. |
| `IdentityStoreId` | string | no | length 1..36; pattern `d-[0-9a-f]{10}$\|^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}` | The identifier of the identity store associated with the IAM Identity Center instance for your environment. For example, `d-1234567890`. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- InternalServerException: An internal error has occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LastUpdate

- Kind: structure
- Describes the status of the last update on the environment, and any errors that were encountered.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | no |  | The status of the last update on the environment. |
| `CreatedAt` | timestamp | no |  | The day and time of the last update on the environment. |
| `Error` | [UpdateError](shapes-1.md#updateerror) | no |  | The error that was encountered during the last update of the environment. |
| `Source` | string | no | length 1..256; pattern `^.+$` | The source of the last update to the environment. Includes internal processes by Amazon MWAA, such as an environment maintenance update. |
| `WorkerReplacementStrategy` | string | no |  | The worker replacement strategy used in the last update of the environment. |

### LoggingConfiguration

- Kind: structure
- Describes the Apache Airflow log types that are published to CloudWatch Logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DagProcessingLogs` | [ModuleLoggingConfiguration](shapes-1.md#moduleloggingconfiguration) | no |  | The Airflow DAG processing logs published to CloudWatch Logs and the log level. |
| `SchedulerLogs` | [ModuleLoggingConfiguration](shapes-1.md#moduleloggingconfiguration) | no |  | The Airflow scheduler logs published to CloudWatch Logs and the log level. |
| `WebserverLogs` | [ModuleLoggingConfiguration](shapes-1.md#moduleloggingconfiguration) | no |  | The Airflow web server logs published to CloudWatch Logs and the log level. |
| `WorkerLogs` | [ModuleLoggingConfiguration](shapes-1.md#moduleloggingconfiguration) | no |  | The Airflow worker logs published to CloudWatch Logs and the log level. |
| `TaskLogs` | [ModuleLoggingConfiguration](shapes-1.md#moduleloggingconfiguration) | no |  | The Airflow task logs published to CloudWatch Logs and the log level. |

### LoggingConfigurationInput

- Kind: structure
- Defines the Apache Airflow log types to send to CloudWatch Logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DagProcessingLogs` | [ModuleLoggingConfigurationInput](shapes-1.md#moduleloggingconfigurationinput) | no |  | Publishes Airflow DAG processing logs to CloudWatch Logs. |
| `SchedulerLogs` | [ModuleLoggingConfigurationInput](shapes-1.md#moduleloggingconfigurationinput) | no |  | Publishes Airflow scheduler logs to CloudWatch Logs. |
| `WebserverLogs` | [ModuleLoggingConfigurationInput](shapes-1.md#moduleloggingconfigurationinput) | no |  | Publishes Airflow web server logs to CloudWatch Logs. |
| `WorkerLogs` | [ModuleLoggingConfigurationInput](shapes-1.md#moduleloggingconfigurationinput) | no |  | Publishes Airflow worker logs to CloudWatch Logs. |
| `TaskLogs` | [ModuleLoggingConfigurationInput](shapes-1.md#moduleloggingconfigurationinput) | no |  | Publishes Airflow task logs to CloudWatch Logs. |

### MetricDatum

- Kind: structure
- Deprecated: This type is for internal use and not meant for public use. Data set for this type will be ignored.
- Internal only. Collects Apache Airflow metrics. To learn more about the metrics published to Amazon CloudWatch, see [Amazon MWAA performance metrics in Amazon CloudWatch](https://docs.aws.amazon.com/mwaa/latest/userguide/cw-metrics.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricName` | string | yes |  | Internal only. The name of the metric. |
| `Timestamp` | timestamp | yes |  | Internal only. The time the metric data was received, expressed as an ISO 8601 datetime string. |
| `Dimensions` | list<[Dimension](shapes-1.md#dimension)> | no |  | Internal only. The dimensions associated with the metric. |
| `Value` | double | no |  | Internal only. The value for the metric. |
| `Unit` | string | no |  | Internal only. The unit used to store the metric. |
| `StatisticValues` | [StatisticSet](shapes-1.md#statisticset) | no |  | Internal only. The statistical values for the metric. |

### ModuleLoggingConfiguration

- Kind: structure
- Describes the Apache Airflow log details for the log type (e.g. `DagProcessingLogs`).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Indicates whether the Apache Airflow log type (e.g. `DagProcessingLogs`) is enabled. |
| `LogLevel` | string | no |  | The Apache Airflow log level for the log type (e.g. `DagProcessingLogs`). |
| `CloudWatchLogGroupArn` | string | no | length 1..1224; pattern `^arn:aws(-[a-z]+)?:logs:[a-z0-9\-]+:\d{12}:log-group:\w+` | The Amazon Resource Name (ARN) for the CloudWatch Logs group where the Apache Airflow log type (e.g. `DagProcessingLogs`) is published. For example, `arn:aws:logs:us-east-1:123456789012:log-group:airflow-MyMWAAEnvironment-MwaaEnvironment-DAGProcessing:*`. |

### ModuleLoggingConfigurationInput

- Kind: structure
- Enables the Apache Airflow log type (e.g. `DagProcessingLogs`) and defines the log level to send to CloudWatch Logs (e.g. `INFO`).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | Indicates whether to enable the Apache Airflow log type (e.g. `DagProcessingLogs`). |
| `LogLevel` | string | yes |  | Defines the Apache Airflow log level (e.g. `INFO`) to send to CloudWatch Logs. |

### NetworkConfiguration

- Kind: structure
- Describes the VPC networking components used to secure and enable network traffic between the Amazon Web Services resources for your environment. For more information, refer to [About networking on Amazon MWAA](https://docs.aws.amazon.com/mwaa/latest/userguide/networking-about.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetIds` | list<string> | no | length 2..2 | A list of subnet IDs. For more information, refer to [About networking on Amazon MWAA](https://docs.aws.amazon.com/mwaa/latest/userguide/networking-about.html). |
| `SecurityGroupIds` | list<string> | no | length 1..5 | A list of security group IDs. For more information, refer to [Security in your VPC on Amazon MWAA](https://docs.aws.amazon.com/mwaa/latest/userguide/vpc-security.html). |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- ResourceNotFoundException: The resource is not available.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### RestApiClientException

- Kind: structure (error, client, HTTP 400)
- An exception indicating that a client-side error occurred during the Apache Airflow REST API call.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RestApiStatusCode` | integer | no |  | The HTTP status code returned by the Apache Airflow REST API call. |
| `RestApiResponse` | document | no | sensitive | The error response data from the Apache Airflow REST API call, provided as a JSON object. |

### RestApiServerException

- Kind: structure (error, client, HTTP 400)
- An exception indicating that a server-side error occurred during the Apache Airflow REST API call.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RestApiStatusCode` | integer | no |  | The HTTP status code returned by the Apache Airflow REST API call. |
| `RestApiResponse` | document | no | sensitive | The error response data from the Apache Airflow REST API call, provided as a JSON object. |

### ServiceUnavailableException

- Kind: structure (error, server, HTTP 503)
- ServiceUnavailableException: The service is currently unavailable.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### StatisticSet

- Kind: structure
- Deprecated: This type is for internal use and not meant for public use. Data set for this type will be ignored.
- Internal only. Represents a set of statistics that describe a specific metric. To learn more about the metrics published to Amazon CloudWatch, see [Amazon MWAA performance metrics in Amazon CloudWatch](https://docs.aws.amazon.com/mwaa/latest/userguide/cw-metrics.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SampleCount` | integer | no |  | Internal only. The number of samples used for the statistic set. |
| `Sum` | double | no |  | Internal only. The sum of values for the sample set. |
| `Minimum` | double | no |  | Internal only. The minimum value of the sample set. |
| `Maximum` | double | no |  | Internal only. The maximum value of the sample set. |

### TeamConfig

- Kind: structure
- Describes the configuration for a single team in Apache Airflow multi-team support on your Amazon MWAA environment. A team configuration defines the Amazon S3 location of the DAG code for the team. The team name that maps to this configuration must match the display name of an Amazon Web Services IAM Identity Center group associated with your environment. For more information, refer to [Apache Airflow multi-team environments](https://docs.aws.amazon.com/mwaa/latest/userguide/multi-team-environments.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceBucketArn` | string | yes | length 1..1224; pattern `^arn:aws(-[a-z]+)?:s3:::[a-z0-9.\-]+$` | The Amazon Resource Name (ARN) of the Amazon S3 bucket where the team's DAG code and supporting files are stored. For example, `arn:aws:s3:::my-airflow-bucket-unique-name`. For more information, refer to [Create an Amazon S3 bucket for Amazon MWAA](https://docs.aws.amazon.com/mwaa/latest/userguide/mwaa-s3-bucket.html). |
| `DagS3Path` | string | yes | length 0..1024; pattern `.*` | The relative path to the DAGs folder for the team in the team's Amazon S3 bucket. For example, `dags/team-a`. For more information, refer to [Adding or updating DAGs](https://docs.aws.amazon.com/mwaa/latest/userguide/configuring-dag-folder.html).<br>DAG folders can't overlap. A team folder can't be inside the global folder or another team's folder, and the global folder can't be inside a team folder. Amazon Managed Workflows for Apache Airflow (Amazon MWAA) compares folder paths as Amazon S3 prefixes, so the trailing slash matters:<br>- `s3://amzn-s3-demo-bucket/dags/` and `s3://amzn-s3-demo-bucket/dags/team-a/` overlap, because the first path is a prefix of the second.<br>- `s3://amzn-s3-demo-bucket/dags/` and `s3://amzn-s3-demo-bucket/dags-team-a/` don't overlap.<br>- `s3://amzn-s3-demo-bucket/teams/team-a/` and `s3://amzn-s3-demo-bucket/teams/team-b/` don't overlap. |

### UpdateError

- Kind: structure
- Describes the error(s) encountered with the last update of the environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ErrorCode` | string | no |  | The error code that corresponds to the error with the last update. |
| `ErrorMessage` | string | no | length 1..1024; pattern `^.+$` | The error message that corresponds to the error code. |

### UpdateNetworkConfigurationInput

- Kind: structure
- Defines the VPC networking components used to secure and enable network traffic between the Amazon Web Services resources for your environment. For more information, refer to [About networking on Amazon MWAA](https://docs.aws.amazon.com/mwaa/latest/userguide/networking-about.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecurityGroupIds` | list<string> | yes | length 1..5 | A list of security group IDs. A security group must be attached to the same VPC as the subnets. For more information, refer to [Security in your VPC on Amazon MWAA](https://docs.aws.amazon.com/mwaa/latest/userguide/vpc-security.html). |

### UpdateTeamsInput

- Kind: structure
- Defines the changes to the teams configured for Apache Airflow multi-team support when you update your Amazon MWAA environment. Use `AddOrUpdate` to add or modify teams, and `Remove` to remove teams by name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AddOrUpdate` | map<string, [TeamConfig](shapes-1.md#teamconfig)> | no | length 1..20 | A map of teams to add to your environment, or to update if they already exist. Each entry maps a team name to its settings. Each team name must match the display name of an Amazon Web Services IAM Identity Center group associated with your environment. You can configure between `1` and `20` teams. |
| `Remove` | list<string> | no | length 1..20 | A list of team names to remove from your environment. For example, `team-a`. You can remove between `1` and `20` teams in a single update. Removing a team does not delete the team's DAG code from Amazon S3. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- ValidationException: The provided input is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/mwaa/service/2020-07-01/mwaa-2020-07-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: the data type `Dimension` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This type is for internal use and not meant for public use. Data set for this type will be ignored.").
- Deprecated: the data type `MetricDatum` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This type is for internal use and not meant for public use. Data set for this type will be ignored.").
- Deprecated: the data type `StatisticSet` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This type is for internal use and not meant for public use. Data set for this type will be ignored.").
- Source inconsistency: the model documentation of `Environment.ExecutionRoleArn` gives the example `arn:aws:iam::123456789:role/my-execution-role`, which does not match the member's own `smithy.api#pattern` (`^arn:aws(-[a-z]+)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$`) in the same model. The table keeps the model text.
- Source inconsistency: the model documentation of `Environment.AirflowVersion` ends its list of valid values with `3.0.6`, while the documentation of `Environment.WebserverAccessMode` in the same model says `PUBLIC_AND_PRIVATE` "is only available for Apache Airflow version 3.2 and later", a version that is not in that list. The Amazon MWAA User Guide page "Apache Airflow versions" (https://docs.aws.amazon.com/mwaa/latest/userguide/airflow-versions.html, retrieved 2026-12-19) lists the supported versions v3.3.1, v3.2.1, v2.11.2, v2.11.0, v3.0.6, v2.10.3, v2.10.1, v2.9.2, v2.8.1 and v2.7.2, so the model list does not name `2.11.2`, `3.2.1` or `3.3.1`. The member's own constraints (length 1..32, pattern `^[0-9a-z.]+$`) do not limit the value to the listed versions. The table keeps the model text.

## Related

- [README](README.md)
