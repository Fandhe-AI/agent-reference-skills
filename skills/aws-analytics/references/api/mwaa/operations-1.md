---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/mwaa/service/2020-07-01/mwaa-2020-07-01.json
---

# AmazonMWAA operations (mwaa)

## Signature / Usage

Operations of `mwaa` (sdkId `MWAA`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CreateCliToken`

- Creates a CLI token for the Airflow CLI. To learn more, see [Creating an Apache Airflow CLI token](https://docs.aws.amazon.com/mwaa/latest/userguide/call-mwaa-apis-cli.html).
- HTTP: `POST /clitoken/{Name}` (success 200)
- CLI: `aws mwaa create-cli-token`
- boto3: `create_cli_token` (client `mwaa`)
- IAM actions: `airflow:CreateCliToken`

Request (`CreateCliTokenRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..80; pattern `^[a-zA-Z][0-9a-zA-Z-_]*$` | The name of the Amazon MWAA environment. For example, `MyMWAAEnvironment`. |

Response (`CreateCliTokenResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CliToken` | string | body | sensitive | An Airflow CLI login token. |
| `WebServerHostname` | string | body | length 1..255; pattern `^(([a-zA-Z0-9]\|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9]\|[A-Za-z0-9][A-Za-z0-9\-]*[A-Za-z0-9])$` | The Airflow web server hostname for the environment. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateEnvironment`

- Creates an Amazon Managed Workflows for Apache Airflow (Amazon MWAA) environment.
- HTTP: `PUT /environments/{Name}` (success 200)
- CLI: `aws mwaa create-environment`
- boto3: `create_environment` (client `mwaa`)
- IAM actions: `airflow:CreateEnvironment`, `airflow:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateEnvironmentInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..80; pattern `^[a-zA-Z][0-9a-zA-Z-_]*$` | The name of the Amazon MWAA environment. For example, `MyMWAAEnvironment`. |
| `ExecutionRoleArn` | string | body | yes | length 1..1224; pattern `^arn:aws(-[a-z]+)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the execution role for your environment. An execution role is an Amazon Web Services Identity and Access Management (IAM) role that grants MWAA permission to access Amazon Web Services services and resources used by your environment. For example, `arn:aws:iam::123456789:role/my-execution-role`. For more information, refer to [Amazon MWAA Execution role](https://docs.aws.amazon.com/mwaa/latest/userguide/mwaa-create-role.html). |
| `SourceBucketArn` | string | body | yes | length 1..1224; pattern `^arn:aws(-[a-z]+)?:s3:::[a-z0-9.\-]+$` | The Amazon Resource Name (ARN) of the Amazon S3 bucket where your DAG code and supporting files are stored. For example, `arn:aws:s3:::my-airflow-bucket-unique-name`. For more information, refer to [Create an Amazon S3 bucket for Amazon MWAA](https://docs.aws.amazon.com/mwaa/latest/userguide/mwaa-s3-bucket.html). |
| `DagS3Path` | string | body | yes | length 0..1024; pattern `.*` | The relative path to the DAGs folder on your Amazon S3 bucket. For example, `dags`. For more information, refer to [Adding or updating DAGs](https://docs.aws.amazon.com/mwaa/latest/userguide/configuring-dag-folder.html). |
| `NetworkConfiguration` | [NetworkConfiguration](shapes-1.md#networkconfiguration) | body | yes |  | The VPC networking components used to secure and enable network traffic between the Amazon Web Services resources for your environment. For more information, refer to [About networking on Amazon MWAA](https://docs.aws.amazon.com/mwaa/latest/userguide/networking-about.html). |
| `PluginsS3Path` | string | body | no | length 0..1024; pattern `.*` | The relative path to the `plugins.zip` file on your Amazon S3 bucket. For example, `plugins.zip`. If specified, then the `plugins.zip` version is required. For more information, refer to [Installing custom plugins](https://docs.aws.amazon.com/mwaa/latest/userguide/configuring-dag-import-plugins.html). |
| `PluginsS3ObjectVersion` | string | body | no | length 0..1024 | The version of the plugins.zip file on your Amazon S3 bucket. You must specify a version each time a plugins.zip file is updated. For more information, refer to [How S3 Versioning works](https://docs.aws.amazon.com/AmazonS3/latest/userguide/versioning-workflows.html). |
| `RequirementsS3Path` | string | body | no | length 0..1024; pattern `.*` | The relative path to the `requirements.txt` file on your Amazon S3 bucket. For example, `requirements.txt`. If specified, then a version is required. For more information, refer to [Installing Python dependencies](https://docs.aws.amazon.com/mwaa/latest/userguide/working-dags-dependencies.html). |
| `RequirementsS3ObjectVersion` | string | body | no | length 0..1024 | The version of the `requirements.txt` file on your Amazon S3 bucket. You must specify a version each time a requirements.txt file is updated. For more information, refer to [How S3 Versioning works](https://docs.aws.amazon.com/AmazonS3/latest/userguide/versioning-workflows.html). |
| `StartupScriptS3Path` | string | body | no | length 0..1024; pattern `.*` | The relative path to the startup shell script in your Amazon S3 bucket. For example, `s3://mwaa-environment/startup.sh`.<br>Amazon MWAA runs the script as your environment starts, and before running the Apache Airflow process. You can use this script to install dependencies, modify Apache Airflow configuration options, and set environment variables. For more information, refer to [Using a startup script](https://docs.aws.amazon.com/mwaa/latest/userguide/using-startup-script.html). |
| `StartupScriptS3ObjectVersion` | string | body | no | length 0..1024 | The version of the startup shell script in your Amazon S3 bucket. You must specify the [version ID](https://docs.aws.amazon.com/AmazonS3/latest/userguide/versioning-workflows.html) that Amazon S3 assigns to the file every time you update the script.<br>Version IDs are Unicode, UTF-8 encoded, URL-ready, opaque strings that are no more than 1,024 bytes long. The following is an example:<br>`3sL4kqtJlcpXroDTDmJ+rmSpXd3dIbrHY+MTRCxf3vjVBH40Nr8X8gdRQBpUMLUo`<br>For more information, refer to [Using a startup script](https://docs.aws.amazon.com/mwaa/latest/userguide/using-startup-script.html). |
| `AirflowConfigurationOptions` | map<string, string> | body | no | sensitive | A list of key-value pairs containing the Apache Airflow configuration options you want to attach to your environment. For more information, refer to [Apache Airflow configuration options](https://docs.aws.amazon.com/mwaa/latest/userguide/configuring-env-variables.html). |
| `EnvironmentClass` | string | body | no | length 1..1024 | The environment class type. Valid values: `mw1.micro`, `mw1.small`, `mw1.medium`, `mw1.large`, `mw1.xlarge`, and `mw1.2xlarge`. For more information, refer to [Amazon MWAA environment class](https://docs.aws.amazon.com/mwaa/latest/userguide/environment-class.html). |
| `MaxWorkers` | integer | body | no | range 1.. | The maximum number of workers that you want to run in your environment. MWAA scales the number of Apache Airflow workers up to the number you specify in the `MaxWorkers` field. For example, `20`. When there are no more tasks running, and no more in the queue, MWAA disposes of the extra workers leaving the one worker that is included with your environment, or the number you specify in `MinWorkers`. |
| `KmsKey` | string | body | no | length 1..1224; pattern `^(((arn:aws(-[a-z]+)?:kms:[a-z]{2}-[a-z]+-\d:\d+:)?key\/)?[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}\|(arn:aws(-[a-z]+)?:kms:[a-z]{2}-[a-z]+-\d:\d+:)?alias/.+)$` | The Amazon Web Services Key Management Service (KMS) key to encrypt the data in your environment. You can use an Amazon Web Services owned CMK, or a Customer managed CMK (advanced). For more information, refer to [Create an Amazon MWAA environment](https://docs.aws.amazon.com/mwaa/latest/userguide/create-environment.html). |
| `AirflowVersion` | string | body | no | length 1..32; pattern `^[0-9a-z.]+$` | The Apache Airflow version for your environment. If no value is specified, it defaults to the latest version. For more information, refer to [Apache Airflow versions on Amazon Managed Workflows for Apache Airflow (Amazon MWAA)](https://docs.aws.amazon.com/mwaa/latest/userguide/airflow-versions.html).<br>Valid values: `2.7.2`, `2.8.1`, `2.9.2`, `2.10.1`, `2.10.3`, `2.11.0`, and `3.0.6`. |
| `LoggingConfiguration` | [LoggingConfigurationInput](shapes-1.md#loggingconfigurationinput) | body | no |  | Defines the Apache Airflow logs to send to CloudWatch Logs. |
| `WeeklyMaintenanceWindowStart` | string | body | no | length 1..9; pattern `(MON\|TUE\|WED\|THU\|FRI\|SAT\|SUN):([01]\d\|2[0-3]):(00\|30)` | The day and time of the week in Coordinated Universal Time (UTC) 24-hour standard time to start weekly maintenance updates of your environment in the following format: `DAY:HH:MM`. For example: `TUE:03:30`. You can specify a start time in 30 minute increments only. |
| `Tags` | map<string, string> | body | no | length 1..50 | The key-value tag pairs you want to associate to your environment. For example, `"Environment": "Staging"`. For more information, refer to [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html). |
| `WebserverAccessMode` | string | body | no |  | Defines the access mode for the Apache Airflow web server. For more information, refer to [Apache Airflow access modes](https://docs.aws.amazon.com/mwaa/latest/userguide/configuring-networking.html).<br>If set to `PUBLIC_AND_PRIVATE`, creates both a public network load balancer (NLB) for browser access and a private VPC endpoint (VPCE) for worker-to-webserver communication. This mode is only available for Apache Airflow version 3.2 and later. |
| `MinWorkers` | integer | body | no | range 1.. | The minimum number of workers that you want to run in your environment. MWAA scales the number of Apache Airflow workers up to the number you specify in the `MaxWorkers` field. When there are no more tasks running, and no more in the queue, MWAA disposes of the extra workers leaving the worker count you specify in the `MinWorkers` field. For example, `2`. |
| `Schedulers` | integer | body | no | range ..5 | The number of Apache Airflow schedulers to run in your environment. Valid values:<br>- v2 - For environments larger than mw1.micro, accepts values from `2` to `5`. Defaults to `2` for all environment sizes except mw1.micro, which defaults to `1`.<br>- v1 - Accepts `1`. |
| `EndpointManagement` | string | body | no |  | Defines whether the VPC endpoints configured for the environment are created, and managed, by the customer or by Amazon MWAA. If set to `SERVICE`, Amazon MWAA will create and manage the required VPC endpoints in your VPC. If set to `CUSTOMER`, you must create, and manage, the VPC endpoints for your VPC. If you choose to create an environment in a shared VPC, you must set this value to `CUSTOMER`. In a shared VPC deployment, the environment will remain in `PENDING` status until you create the VPC endpoints. If you do not take action to create the endpoints within 72 hours, the status will change to `CREATE_FAILED`. You can delete the failed environment and create a new one. |
| `MinWebservers` | integer | body | no | range 1.. | The minimum number of web servers that you want to run in your environment. Amazon MWAA scales the number of Apache Airflow web servers up to the number you specify for `MaxWebservers` when you interact with your Apache Airflow environment using Apache Airflow REST API, or the Apache Airflow CLI. As the transaction-per-second rate, and the network load, decrease, Amazon MWAA disposes of the additional web servers, and scales down to the number set in `MinxWebserers`.<br>Valid values: For environments larger than mw1.micro, accepts values from `2` to `5`. Defaults to `2` for all environment sizes except mw1.micro, which defaults to `1`. |
| `MaxWebservers` | integer | body | no | range 1.. | The maximum number of web servers that you want to run in your environment. Amazon MWAA scales the number of Apache Airflow web servers up to the number you specify for `MaxWebservers` when you interact with your Apache Airflow environment using Apache Airflow REST API, or the Apache Airflow CLI. For example, in scenarios where your workload requires network calls to the Apache Airflow REST API with a high transaction-per-second (TPS) rate, Amazon MWAA will increase the number of web servers up to the number set in `MaxWebserers`. As TPS rates decrease Amazon MWAA disposes of the additional web servers, and scales down to the number set in `MinxWebserers`.<br>Valid values: For environments larger than mw1.micro, accepts values from `2` to `5`. Defaults to `2` for all environment sizes except mw1.micro, which defaults to `1`. |
| `IdentityCenterConfiguration` | [IdentityCenterConfiguration](shapes-1.md#identitycenterconfiguration) | body | no |  | The Amazon Web Services IAM Identity Center configuration used to authenticate users to the Apache Airflow web UI for your environment. |
| `Teams` | map<string, [TeamConfig](shapes-1.md#teamconfig)> | body | no | length 1..20 | A map of teams to configure for Apache Airflow multi-team support on your Amazon MWAA environment. Each entry maps a team name to a object that defines the Amazon S3 location of that team's DAG code. The team name must match the display name of an Amazon Web Services IAM Identity Center group that you associate with your environment, so you must configure IAM Identity Center for the environment before you add teams. You can configure between `1` and `20` teams. For more information, refer to [Apache Airflow multi-team environments](https://docs.aws.amazon.com/mwaa/latest/userguide/multi-team-environments.html). |

Response (`CreateEnvironmentOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 1..1224; pattern `^arn:aws(-[a-z]+)?:airflow:[a-z0-9\-]+:\d{12}:environment/\w+` | The Amazon Resource Name (ARN) returned in the response for the environment. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateWebLoginToken`

- Creates a web login token for the Airflow Web UI. To learn more, see [Creating an Apache Airflow web login token](https://docs.aws.amazon.com/mwaa/latest/userguide/call-mwaa-apis-web.html).
- HTTP: `POST /webtoken/{Name}` (success 200)
- CLI: `aws mwaa create-web-login-token`
- boto3: `create_web_login_token` (client `mwaa`)
- IAM actions: `airflow:CreateWebLoginToken`
- Idempotent

Request (`CreateWebLoginTokenRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..80; pattern `^[a-zA-Z][0-9a-zA-Z-_]*$` | The name of the Amazon MWAA environment. For example, `MyMWAAEnvironment`. |

Response (`CreateWebLoginTokenResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `WebToken` | string | body | sensitive | An Airflow web server login token. |
| `WebServerHostname` | string | body | length 1..255; pattern `^(([a-zA-Z0-9]\|[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9])\.)*([A-Za-z0-9]\|[A-Za-z0-9][A-Za-z0-9\-]*[A-Za-z0-9])$` | The Airflow web server hostname for the environment. |
| `IamIdentity` | string | body |  | The name of the IAM identity creating the web login token. This might be an IAM user, or an assumed or federated identity. For example, `assumed-role/Admin/your-name`. |
| `AirflowIdentity` | string | body | length 1..64 | The user name of the Apache Airflow identity creating the web login token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteEnvironment`

- Deletes an Amazon Managed Workflows for Apache Airflow (Amazon MWAA) environment.
- HTTP: `DELETE /environments/{Name}` (success 200)
- CLI: `aws mwaa delete-environment`
- boto3: `delete_environment` (client `mwaa`)
- IAM actions: `airflow:DeleteEnvironment`
- Idempotent

Request (`DeleteEnvironmentInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..80; pattern `^[a-zA-Z][0-9a-zA-Z-_]*$` | The name of the Amazon MWAA environment. For example, `MyMWAAEnvironment`. |

Response (`DeleteEnvironmentOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetEnvironment`

- Describes an Amazon Managed Workflows for Apache Airflow (MWAA) environment.
- HTTP: `GET /environments/{Name}` (success 200)
- CLI: `aws mwaa get-environment`
- boto3: `get_environment` (client `mwaa`)
- IAM actions: `airflow:GetEnvironment`
- Read-only

Request (`GetEnvironmentInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..80; pattern `^[a-zA-Z][0-9a-zA-Z-_]*$` | The name of the Amazon MWAA environment. For example, `MyMWAAEnvironment`. |

Response (`GetEnvironmentOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Environment` | [Environment](shapes-1.md#environment) | body |  | An object containing all available details about the environment. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `InvokeRestApi`

- Invokes the Apache Airflow REST API on the webserver with the specified inputs. To learn more, see [Using the Apache Airflow REST API](https://docs.aws.amazon.com/mwaa/latest/userguide/access-mwaa-apache-airflow-rest-api.html)
- HTTP: `POST /restapi/{Name}` (success 200)
- CLI: `aws mwaa invoke-rest-api`
- boto3: `invoke_rest_api` (client `mwaa`)
- IAM actions: `airflow:InvokeRestApi`

Request (`InvokeRestApiRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..80; pattern `^[a-zA-Z][0-9a-zA-Z-_]*$` | The name of the Amazon MWAA environment. For example, `MyMWAAEnvironment`. |
| `Path` | string | body | yes | length 1..64 | The Apache Airflow REST API endpoint path to be called. For example, `/dags/123456/clearTaskInstances`. For more information, see [Apache Airflow API](https://airflow.apache.org/docs/apache-airflow/stable/stable-rest-api-ref.html) |
| `Method` | string | body | yes |  | The HTTP method used for making Airflow REST API calls. For example, `POST`. |
| `QueryParameters` | document | body | no |  | Query parameters to be included in the Apache Airflow REST API call, provided as a JSON object. |
| `Body` | document | body | no | sensitive | The request body for the Apache Airflow REST API call, provided as a JSON object. |

Response (`InvokeRestApiResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RestApiStatusCode` | integer | body |  | The HTTP status code returned by the Apache Airflow REST API call. |
| `RestApiResponse` | document | body | sensitive | The response data from the Apache Airflow REST API call, provided as a JSON object. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RestApiClientException`](shapes-1.md#restapiclientexception), [`RestApiServerException`](shapes-1.md#restapiserverexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `InvokeRestApi`, lines 2048-2068 of the model file, verbatim): Listing Airflow variables.

```json
          {
            "title": "Listing Airflow variables.",
            "input": {
              "Name": "MyEnvironment",
              "Path": "/variables",
              "Method": "GET"
            },
            "output": {
              "RestApiStatusCode": 200,
              "RestApiResponse": {
                "total_entries": 1,
                "variables": [
                  {
                    "description": "Example variable",
                    "key": "test-variable",
                    "value": "123"
                  }
                ]
              }
            }
          }
```

### `ListEnvironments`

- Lists the Amazon Managed Workflows for Apache Airflow (MWAA) environments.
- HTTP: `GET /environments` (success 200)
- CLI: `aws mwaa list-environments`
- boto3: `list_environments` (client `mwaa`)
- IAM actions: `airflow:ListEnvironments`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Environments`
- Read-only

Request (`ListEnvironmentsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no | length ..2048 | Retrieves the next page of the results. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..25 | The maximum number of results to retrieve per page. For example, `5` environments per page. |

Response (`ListEnvironmentsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Environments` | list<string> | body |  | Returns a list of Amazon MWAA environments. |
| `NextToken` | string | body | length ..2048 | Retrieves the next page of the results. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the key-value tag pairs associated to the Amazon Managed Workflows for Apache Airflow (MWAA) environment. For example, `"Environment": "Staging"`.
- HTTP: `GET /tags/{ResourceArn}` (success 200)
- CLI: `aws mwaa list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `mwaa`)
- IAM actions: `airflow:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 1..1224; pattern `^arn:aws(-[a-z]+)?:airflow:[a-z0-9\-]+:\d{12}:environment/\w+` | The Amazon Resource Name (ARN) of the Amazon MWAA environment. For example, `arn:aws:airflow:us-east-1:123456789012:environment/MyMWAAEnvironment`. |

Response (`ListTagsForResourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body | length 1..50 | The key-value tag pairs associated to your environment. For more information, refer to [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html). |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `PublishMetrics`

- Deprecated: This API is for internal use and not meant for public use, and is no longer available.
- Internal only. Publishes environment health metrics to Amazon CloudWatch.
- HTTP: `POST /metrics/environments/{EnvironmentName}` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `publish_metrics` (client `mwaa`)
- IAM actions: `airflow:PublishMetrics`

Request (`PublishMetricsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `EnvironmentName` | string | uri | yes | length 1..80; pattern `^[a-zA-Z][0-9a-zA-Z-_]*$` | Internal only. The name of the environment. |
| `MetricData` | list<[MetricDatum](shapes-1.md#metricdatum)> | body | yes |  | Internal only. Publishes metrics to Amazon CloudWatch. To learn more about the metrics published to Amazon CloudWatch, see [Amazon MWAA performance metrics in Amazon CloudWatch](https://docs.aws.amazon.com/mwaa/latest/userguide/cw-metrics.html). |

Response (`PublishMetricsOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Associates key-value tag pairs to your Amazon Managed Workflows for Apache Airflow (MWAA) environment.
- HTTP: `POST /tags/{ResourceArn}` (success 200)
- CLI: `aws mwaa tag-resource`
- boto3: `tag_resource` (client `mwaa`)
- IAM actions: `airflow:TagResource`

Request (`TagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 1..1224; pattern `^arn:aws(-[a-z]+)?:airflow:[a-z0-9\-]+:\d{12}:environment/\w+` | The Amazon Resource Name (ARN) of the Amazon MWAA environment. For example, `arn:aws:airflow:us-east-1:123456789012:environment/MyMWAAEnvironment`. |
| `Tags` | map<string, string> | body | yes | length 1..50 | The key-value tag pairs you want to associate to your environment. For example, `"Environment": "Staging"`. For more information, refer to [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html). |

Response (`TagResourceOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes key-value tag pairs associated to your Amazon Managed Workflows for Apache Airflow (MWAA) environment. For example, `"Environment": "Staging"`.
- HTTP: `DELETE /tags/{ResourceArn}` (success 200)
- CLI: `aws mwaa untag-resource`
- boto3: `untag_resource` (client `mwaa`)
- IAM actions: `airflow:UntagResource`
- Idempotent

Request (`UntagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length 1..1224; pattern `^arn:aws(-[a-z]+)?:airflow:[a-z0-9\-]+:\d{12}:environment/\w+` | The Amazon Resource Name (ARN) of the Amazon MWAA environment. For example, `arn:aws:airflow:us-east-1:123456789012:environment/MyMWAAEnvironment`. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length ..50 | The key-value tag pair you want to remove. For example, `"Environment": "Staging"`. |

Response (`UntagResourceOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateEnvironment`

- Updates an Amazon Managed Workflows for Apache Airflow (MWAA) environment.
- HTTP: `PATCH /environments/{Name}` (success 200)
- CLI: `aws mwaa update-environment`
- boto3: `update_environment` (client `mwaa`)
- IAM actions: `airflow:UpdateEnvironment`, `iam:PassRole`

Request (`UpdateEnvironmentInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..80; pattern `^[a-zA-Z][0-9a-zA-Z-_]*$` | The name of your Amazon MWAA environment. For example, `MyMWAAEnvironment`. |
| `ExecutionRoleArn` | string | body | no | length 1..1224; pattern `^arn:aws(-[a-z]+)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the execution role in IAM that allows MWAA to access Amazon Web Services resources in your environment. For example, `arn:aws:iam::123456789:role/my-execution-role`. For more information, refer to [Amazon MWAA Execution role](https://docs.aws.amazon.com/mwaa/latest/userguide/mwaa-create-role.html). |
| `AirflowConfigurationOptions` | map<string, string> | body | no | sensitive | A list of key-value pairs containing the Apache Airflow configuration options you want to attach to your environment. For more information, refer to [Apache Airflow configuration options](https://docs.aws.amazon.com/mwaa/latest/userguide/configuring-env-variables.html). |
| `AirflowVersion` | string | body | no | length 1..32; pattern `^[0-9a-z.]+$` | The Apache Airflow version for your environment. To upgrade your environment, specify a newer version of Apache Airflow supported by Amazon MWAA. To downgrade your environment, specify an older version of Apache Airflow supported by Amazon MWAA.<br>Before you upgrade or downgrade an environment, make sure your requirements, DAGs, plugins, and other resources used in your workflows are compatible with the new Apache Airflow version. For more information about updating your resources, see [Upgrading and downgrading an Amazon MWAA environment](https://docs.aws.amazon.com/mwaa/latest/userguide/upgrading-environment.html).<br>Valid values: `2.7.2`, `2.8.1`, `2.9.2`, `2.10.1`, `2.10.3`, `2.11.0`, and `3.0.6`. |
| `DagS3Path` | string | body | no | length 0..1024; pattern `.*` | The relative path to the DAGs folder on your Amazon S3 bucket. For example, `dags`. For more information, refer to [Adding or updating DAGs](https://docs.aws.amazon.com/mwaa/latest/userguide/configuring-dag-folder.html). |
| `EnvironmentClass` | string | body | no | length 1..1024 | The environment class type. Valid values: `mw1.micro`, `mw1.small`, `mw1.medium`, `mw1.large`, `mw1.xlarge`, and `mw1.2xlarge`. For more information, refer to [Amazon MWAA environment class](https://docs.aws.amazon.com/mwaa/latest/userguide/environment-class.html). |
| `LoggingConfiguration` | [LoggingConfigurationInput](shapes-1.md#loggingconfigurationinput) | body | no |  | The Apache Airflow log types to send to CloudWatch Logs. |
| `MaxWorkers` | integer | body | no | range 1.. | The maximum number of workers that you want to run in your environment. MWAA scales the number of Apache Airflow workers up to the number you specify in the `MaxWorkers` field. For example, `20`. When there are no more tasks running, and no more in the queue, MWAA disposes of the extra workers leaving the one worker that is included with your environment, or the number you specify in `MinWorkers`. |
| `MinWorkers` | integer | body | no | range 1.. | The minimum number of workers that you want to run in your environment. MWAA scales the number of Apache Airflow workers up to the number you specify in the `MaxWorkers` field. When there are no more tasks running, and no more in the queue, MWAA disposes of the extra workers leaving the worker count you specify in the `MinWorkers` field. For example, `2`. |
| `MaxWebservers` | integer | body | no | range 1.. | The maximum number of web servers that you want to run in your environment. Amazon MWAA scales the number of Apache Airflow web servers up to the number you specify for `MaxWebservers` when you interact with your Apache Airflow environment using Apache Airflow REST API, or the Apache Airflow CLI. For example, in scenarios where your workload requires network calls to the Apache Airflow REST API with a high transaction-per-second (TPS) rate, Amazon MWAA will increase the number of web servers up to the number set in `MaxWebserers`. As TPS rates decrease Amazon MWAA disposes of the additional web servers, and scales down to the number set in `MinxWebserers`.<br>Valid values: For environments larger than mw1.micro, accepts values from `2` to `5`. Defaults to `2` for all environment sizes except mw1.micro, which defaults to `1`. |
| `MinWebservers` | integer | body | no | range 1.. | The minimum number of web servers that you want to run in your environment. Amazon MWAA scales the number of Apache Airflow web servers up to the number you specify for `MaxWebservers` when you interact with your Apache Airflow environment using Apache Airflow REST API, or the Apache Airflow CLI. As the transaction-per-second rate, and the network load, decrease, Amazon MWAA disposes of the additional web servers, and scales down to the number set in `MinxWebserers`.<br>Valid values: For environments larger than mw1.micro, accepts values from `2` to `5`. Defaults to `2` for all environment sizes except mw1.micro, which defaults to `1`. |
| `WorkerReplacementStrategy` | string | body | no |  | The worker replacement strategy to use when updating the environment.<br>You can select one of the following strategies:<br>- Forced - Stops and replaces Apache Airflow workers without waiting for tasks to complete before an update.<br>- Graceful - Allows Apache Airflow workers to complete running tasks for up to 12 hours during an update before they're stopped and replaced. |
| `NetworkConfiguration` | [UpdateNetworkConfigurationInput](shapes-1.md#updatenetworkconfigurationinput) | body | no |  | The VPC networking components used to secure and enable network traffic between the Amazon Web Services resources for your environment. For more information, refer to [About networking on Amazon MWAA](https://docs.aws.amazon.com/mwaa/latest/userguide/networking-about.html). |
| `PluginsS3Path` | string | body | no | length 0..1024; pattern `.*` | The relative path to the `plugins.zip` file on your Amazon S3 bucket. For example, `plugins.zip`. If specified, then the plugins.zip version is required. For more information, refer to [Installing custom plugins](https://docs.aws.amazon.com/mwaa/latest/userguide/configuring-dag-import-plugins.html). |
| `PluginsS3ObjectVersion` | string | body | no | length 0..1024 | The version of the plugins.zip file on your Amazon S3 bucket. You must specify a version each time a `plugins.zip` file is updated. For more information, refer to [How S3 Versioning works](https://docs.aws.amazon.com/AmazonS3/latest/userguide/versioning-workflows.html). |
| `RequirementsS3Path` | string | body | no | length 0..1024; pattern `.*` | The relative path to the `requirements.txt` file on your Amazon S3 bucket. For example, `requirements.txt`. If specified, then a file version is required. For more information, refer to [Installing Python dependencies](https://docs.aws.amazon.com/mwaa/latest/userguide/working-dags-dependencies.html). |
| `RequirementsS3ObjectVersion` | string | body | no | length 0..1024 | The version of the requirements.txt file on your Amazon S3 bucket. You must specify a version each time a `requirements.txt` file is updated. For more information, refer to [How S3 Versioning works](https://docs.aws.amazon.com/AmazonS3/latest/userguide/versioning-workflows.html). |
| `Schedulers` | integer | body | no | range ..5 | The number of Apache Airflow schedulers to run in your Amazon MWAA environment. |
| `SourceBucketArn` | string | body | no | length 1..1224; pattern `^arn:aws(-[a-z]+)?:s3:::[a-z0-9.\-]+$` | The Amazon Resource Name (ARN) of the Amazon S3 bucket where your DAG code and supporting files are stored. For example, `arn:aws:s3:::my-airflow-bucket-unique-name`. For more information, refer to [Create an Amazon S3 bucket for Amazon MWAA](https://docs.aws.amazon.com/mwaa/latest/userguide/mwaa-s3-bucket.html). |
| `StartupScriptS3Path` | string | body | no | length 0..1024; pattern `.*` | The relative path to the startup shell script in your Amazon S3 bucket. For example, `s3://mwaa-environment/startup.sh`.<br>Amazon MWAA runs the script as your environment starts, and before running the Apache Airflow process. You can use this script to install dependencies, modify Apache Airflow configuration options, and set environment variables. For more information, refer to [Using a startup script](https://docs.aws.amazon.com/mwaa/latest/userguide/using-startup-script.html). |
| `StartupScriptS3ObjectVersion` | string | body | no | length 0..1024 | The version of the startup shell script in your Amazon S3 bucket. You must specify the [version ID](https://docs.aws.amazon.com/AmazonS3/latest/userguide/versioning-workflows.html) that Amazon S3 assigns to the file every time you update the script.<br>Version IDs are Unicode, UTF-8 encoded, URL-ready, opaque strings that are no more than 1,024 bytes long. The following is an example:<br>`3sL4kqtJlcpXroDTDmJ+rmSpXd3dIbrHY+MTRCxf3vjVBH40Nr8X8gdRQBpUMLUo`<br>For more information, refer to [Using a startup script](https://docs.aws.amazon.com/mwaa/latest/userguide/using-startup-script.html). |
| `WebserverAccessMode` | string | body | no |  | The Apache Airflow Web server access mode. For more information, refer to [Apache Airflow access modes](https://docs.aws.amazon.com/mwaa/latest/userguide/configuring-networking.html).<br>If set to `PUBLIC_AND_PRIVATE`, creates both a public network load balancer (NLB) for browser access and a private VPC endpoint (VPCE) for worker-to-webserver communication. This mode is only available for Apache Airflow version 3.2 and later. |
| `WeeklyMaintenanceWindowStart` | string | body | no | length 1..9; pattern `(MON\|TUE\|WED\|THU\|FRI\|SAT\|SUN):([01]\d\|2[0-3]):(00\|30)` | The day and time of the week in Coordinated Universal Time (UTC) 24-hour standard time to start weekly maintenance updates of your environment in the following format: `DAY:HH:MM`. For example: `TUE:03:30`. You can specify a start time in 30 minute increments only. |
| `IdentityCenterConfiguration` | [IdentityCenterConfiguration](shapes-1.md#identitycenterconfiguration) | body | no |  | The Amazon Web Services IAM Identity Center configuration used to authenticate users to the Apache Airflow web UI for your environment. |
| `Teams` | [UpdateTeamsInput](shapes-1.md#updateteamsinput) | body | no |  | Updates the teams configured for Apache Airflow multi-team support on your Amazon MWAA environment. Use `AddOrUpdate` to add new teams or change the configuration of existing teams, and `Remove` to remove teams by name. For more information, refer to [Apache Airflow multi-team environments](https://docs.aws.amazon.com/mwaa/latest/userguide/multi-team-environments.html). |

Response (`UpdateEnvironmentOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length 1..1224; pattern `^arn:aws(-[a-z]+)?:airflow:[a-z0-9\-]+:\d{12}:environment/\w+` | The Amazon Resource Name (ARN) of the Amazon MWAA environment. For example, `arn:aws:airflow:us-east-1:123456789012:environment/MyMWAAEnvironment`. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/mwaa/service/2020-07-01/mwaa-2020-07-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the operation `PublishMetrics` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This API is for internal use and not meant for public use, and is no longer available.").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_mwaa.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/mwaa/2020-07-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source inconsistency: the model documentation of `CreateEnvironmentInput.ExecutionRoleArn` gives the example `arn:aws:iam::123456789:role/my-execution-role`, which does not match the member's own `smithy.api#pattern` (`^arn:aws(-[a-z]+)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$`) in the same model. The table keeps the model text.
- Source inconsistency: the model documentation of `UpdateEnvironmentInput.ExecutionRoleArn` gives the example `arn:aws:iam::123456789:role/my-execution-role`, which does not match the member's own `smithy.api#pattern` (`^arn:aws(-[a-z]+)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$`) in the same model. The table keeps the model text.
- Source: https://docs.aws.amazon.com/cli/latest/reference/mwaa/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
