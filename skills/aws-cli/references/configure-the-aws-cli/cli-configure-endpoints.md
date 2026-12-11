---
source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-endpoints.html
---

# Using endpoints in the AWS CLI

## Signature / Usage

To connect programmatically to an AWS service, you use an endpoint. An *endpoint* is the URL of the entry point for an AWS web service. The AWS Command Line Interface (AWS CLI) automatically uses the default endpoint for each service in an AWS Region, but you can specify an alternate endpoint for your API requests.

### Set endpoint for a single command

To override any endpoint settings or environment variables for a single command, use the `--endpoint-url` command line option. The following command example uses a custom Amazon S3 endpoint URL.

```
$ aws s3 ls --endpoint-url {{http://localhost:4567}}
```

### Set global endpoint for all AWS services

To route requests for all services to a custom endpoint URL, use one of the following settings:
- Environment variables:
  - `AWS_IGNORE_CONFIGURED_ENDPOINT_URLS` - Ignore configured endpoint URLs.

#### Linux or macOS

```
$ export AWS_IGNORE_CONFIGURED_ENDPOINT_URLS={{true}}
```

#### Windows Command Prompt

**To set for all sessions**

```
C:\> setx AWS_IGNORE_CONFIGURED_ENDPOINT_URLS {{true}}
```

**To set for current session only**

```
C:\> set AWS_IGNORE_CONFIGURED_ENDPOINT_URLS={{true}}
```

- `AWS_ENDPOINT_URL` - Set global endpoint URL.

#### Linux or macOS

```
$ export AWS_ENDPOINT_URL={{http://localhost:4567}}
```

#### Windows Command Prompt

**To set for all sessions**

```
C:\> setx AWS_ENDPOINT_URL {{http://localhost:4567}}
```

**To set for current session only**

```
C:\> set AWS_ENDPOINT_URL={{http://localhost:4567}}
```

- The `config` file:
  - `ignore_configured_endpoint_urls` - Ignore configured endpoint URLs.

    ```
    ignore_configured_endpoint_urls = true
    ```
  - `endpoint_url` - Set global endpoint URL.

    ```
    endpoint_url = {{http://localhost:4567}}
    ```

Service-specific endpoints and the `--endpoint-url` command line option override any global endpoints.

### Set to use FIPs endpoints for all AWS services

To route requests for all services to use FIPs endpoints, use one of the following:
- `AWS_USE_FIPS_ENDPOINT` environment variable.

#### Linux or macOS

  ```
  $ export AWS_USE_FIPS_ENDPOINT={{true}}
  ```

#### Windows Command Prompt

  **To set for all sessions**

  ```
  C:\> setx AWS_USE_FIPS_ENDPOINT {{true}}
  ```

  **To set for current session only**

  ```
  C:\> set AWS_USE_FIPS_ENDPOINT={{true}}
  ```

- `use_fips_endpoint` file setting.

  ```
  use_fips_endpoint = true
  ```

Some AWS services offer endpoints that support [Federal Information Processing Standard (FIPS) 140-2](http://aws.amazon.com/compliance/fips/) in some AWS Regions. When the AWS service supports FIPS, this setting specifies what FIPS endpoint the AWS CLI should use . Unlike standard AWS endpoints, FIPS endpoints use a TLS software library that complies with FIPS 140-2. These endpoints might be required by enterprises that interact with the United States government.

If this setting is enabled, but a FIPS endpoint does not exist for the service in your AWS Region, the AWS command may fail. In this case, manually specify the endpoint to use in the command using the `--endpoint-url` option or use [service-specific endpoints](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-endpoints.html#endpoints-service-specific).

For more information on specifying FIPS endpoints by AWS Region, see [FIPS Endpoints by Service](https://aws.amazon.com/compliance/fips/).

### Set to use dual-stack endpoints for all AWS services

To route requests for all services to use dual-stack endpoints when available, use one of the following settings:
- `AWS_USE_DUALSTACK_ENDPOINT` environment variable.

#### Linux or macOS

  ```
  $ export AWS_USE_DUALSTACK_ENDPOINT={{true}}
  ```

#### Windows Command Prompt

  **To set for all sessions**

  ```
  C:\> setx AWS_USE_DUALSTACK_ENDPOINT {{true}}
  ```

  **To set for current session only**

  ```
  C:\> set AWS_USE_DUALSTACK_ENDPOINT={{true}}
  ```

- `use_dualstack_endpoint` file setting.

  ```
  use_dualstack_endpoint = true
  ```

Enables the use of dual-stack endpoints to send AWS requests. To learn more about dual-stack endpoints, which support both IPv4 and IPv6 traffic, see [Using Amazon S3 dual-stack endpoints](https://docs.aws.amazon.com/AmazonS3/latest/userguide/dual-stack-endpoints.html) in the *Amazon Simple Storage Service User Guide*. Dual-stack endpoints are available for some services in some regions. If a dual-stack endpoint does not exist for the service or AWS Region, the request fails. This is disabled by default.

### Set service-specific endpoints

Service-specific endpoint configuration provides the option to use a persistent endpoint of your choosing for AWS CLI requests. These settings provide flexibility to support local endpoints, VPC endpoints, and third-party local AWS development environments. Different endpoints can be used for testing and production environments. You can specify an endpoint URL for individual AWS services.

Service-specific endpoints can be specified in the following ways:
- The command line option `--endpoint-url` for a single command.
- Environment variables:
  - `AWS_IGNORE_CONFIGURED_ENDPOINT_URLS` - Ignore all configured endpoint URLs, unless specified on the command line.
  - `AWS_ENDPOINT_URL_<SERVICE>` - Specifies a custom endpoint that is used for a specific service, where `<SERVICE>` is replace with the AWS service identifier. For all service-specific variables, see [Service-specific endpoints: List of service-specific identifiers](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-endpoints.html#endpoints-service-specific-table).
- `config` file:
  - `ignore_configured_endpoint_urls` - Ignore all configured endpoint URLs, unless specified on the command line.
  - The [`services`](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.html#cli-configure-files-format-services) section of the `config` file combined with the `endpoint_url` file setting.

#### Service-specific endpoints: Environment variables

Environment variables override settings in your config file, but do not override options specified on the command line. Use environment variables if you want all profiles to use the same endpoints on your device.

The following are service-specific environment variables:
- `AWS_IGNORE_CONFIGURED_ENDPOINT_URLS` - Ignore all configured endpoint URLs, unless specified on the command line.

##### Linux or macOS

  ```
  $ export AWS_IGNORE_CONFIGURED_ENDPOINT_URLS={{true}}
  ```

##### Windows Command Prompt

  **To set for all sessions**

  ```
  C:\> setx AWS_IGNORE_CONFIGURED_ENDPOINT_URLS {{true}}
  ```

  **To set for current session only**

  ```
  C:\> set AWS_IGNORE_CONFIGURED_ENDPOINT_URLS={{true}}
  ```

- `AWS_ENDPOINT_URL_<SERVICE>` - Specifies a custom endpoint that is used for a specific service, where `<SERVICE>` is replaced with the AWS service identifier. For all service-specific variables, see [Service-specific endpoints: List of service-specific identifiers](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-endpoints.html#endpoints-service-specific-table).

  The following environment variable examples sets an endpoint for AWS Elastic Beanstalk:

##### Linux or macOS

  ```
  $ export AWS_ENDPOINT_URL_ELASTIC_BEANSTALK={{http://localhost:4567}}
  ```

##### Windows Command Prompt

  **To set for all sessions**

  ```
  C:\> setx AWS_ENDPOINT_URL_ELASTIC_BEANSTALK {{http://localhost:4567}}
  ```

  **To set for current session only**

  ```
  C:\> set AWS_ENDPOINT_URL_ELASTIC_BEANSTALK={{http://localhost:4567}}
  ```

For more information on setting environment variables, see [Configuring environment variables for the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-envvars.html).

#### Service-specific endpoints: Shared `config` file

In the shared `config` file, `endpoint_url` is used in multiple sections. To set a service-specific endpoint, use the `endpoint_url` setting nested under a service identifier key within a `services` section. For details on defining a `services` section in your shared `config` file, see [Section type: `services`](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.html#cli-configure-files-format-services).

Adapted (not in the official docs): the `services` value is `testing-s3` so that it matches the `[services testing-s3]` section name.

The following example uses a `services` section to configure a service-specific endpoint URL for Amazon S3 and a custom global endpoint used for all other services:

```
[profile {{dev1}}]
endpoint_url = {{http://localhost:1234}}
services = {{testing-s3}}

[services {{testing-s3}}]
s3 =
  endpoint_url = {{http://localhost:4567}}
```

A single profile can configure endpoints for multiple services. The following example sets the service-specific endpoint URLs for Amazon S3 and AWS Elastic Beanstalk in the same profile.

For a list of all service identifier keys to use in the `services` section, see [List of service-specific identifiers](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-endpoints.html#endpoints-service-specific-table).

```
[profile {{dev1}}]
services = {{testing-s3-and-eb}}

[services {{testing-s3-and-eb}}]
s3 =
  endpoint_url = {{http://localhost:4567}}
elastic_beanstalk =
  endpoint_url = {{http://localhost:8000}}
```

The service configuration section can be used in multiple profiles. The following example has two profiles use the same `services` definition:

```
[profile {{dev1}}]
output = json
services = {{testing-s3}}

[profile {{dev2}}]
output = text
services = {{testing-s3}}

[services {{testing-s3}}]
s3 =
  endpoint_url = {{https://localhost:4567}}
```

### Account-based endpoints

Account-based endpoints can be specified in the following ways:
- Environment variables
  - `AWS_ACCOUNT_ID` - Specifies the AWS account-based endpoint ID to use for calls to supported AWS services.

#### Linux or macOS

```
$ export AWS_ACCOUNT_ID={{<account-id>}}
```

#### Windows Command Prompt

**To set for all sessions**

```
C:\> setx AWS_ACCOUNT_ID {{<account-id>}}
```

**To set for current session only**

```
C:\> set AWS_ACCOUNT_ID={{<account-id>}}
```

- `AWS_ACCOUNT_ID_ENDPOINT_MODE` - Specifies whether to use AWS account-based endpoint IDs for calls to supported AWS services. Can be set to `preferred`, `disabled`, or `required`. Default value is `preferred`.

#### Linux or macOS

```
$ export AWS_ACCOUNT_ID_ENDPOINT_MODE={{preferred}}
```

#### Windows Command Prompt

**To set for all sessions**

```
C:\> setx AWS_ACCOUNT_ID_ENDPOINT_MODE {{preferred}}
```

**To set for current session only**

```
C:\> set AWS_ACCOUNT_ID_ENDPOINT_MODE={{preferred}}
```

- The `config` file:
  - `aws_account_id` - Specifies the AWS account-based endpoint ID to use for calls to supported AWS services.

    ```
    aws_account_id = {{<account-id>}}
    ```
  - `account_id_endpoint_mode` - Specifies whether to use AWS account-based endpoint IDs for calls to supported AWS services. Can be set to `preferred`, `disabled`, or `required`. Default value is preferred.

    ```
    account_id_endpoint_mode = {{preferred}}
    ```

Account-based endpoints help ensure high performance and scalability by using your AWS account ID to streamline the routing of AWS service requests for services that support this feature. When you use a credential provider and a service that supports account-based endpoints, the AWS CLI automatically constructs and uses an account-based endpoint instead of a regional endpoint.

Account-based endpoints use the following format, where `<account-id>` is replaced with your AWS account ID and `<region>` is replaced with your AWS Region:

```
https://{{<account-id>}}.myservice.{{<region>}}.amazonaws.com
```

By default in the AWS CLI, the account-based endpoint mode is set to `preferred`.

### Endpoint configuration and settings precedence

Endpoint configuration settings are located in multiple places, such as the system or user environment variables, local AWS configuration files, or explicitly declared on the command line as a parameter. The AWS CLI endpoint configuration settings take precedence in the following order:

1. The `--endpoint-url` command line option.

1. If enabled, the `AWS_IGNORE_CONFIGURED_ENDPOINT_URLS` global endpoint environment variable or profile setting `ignore_configured_endpoint_urls` to ignore custom endpoints.

1. The value provided by a service-specific environment variable `AWS_ENDPOINT_URL_<SERVICE>`, such as `AWS_ENDPOINT_URL_DYNAMODB`.

1. The values provided by the `AWS_USE_DUALSTACK_ENDPOINT`, `AWS_USE_FIPS_ENDPOINT`, and `AWS_ENDPOINT_URL` environment variables.

1. The `AWS_ACCOUNT_ID_ENDPOINT_MODE` environment variable is set to `preferred` or `required` using the Account ID in the `AWS_ACCOUNT_ID` environment variable or `aws_account_id` setting.

1. The service-specific endpoint value provided by the `endpoint_url` setting within a `services` section of the shared `config` file.

1. The value provided by the `endpoint_url` setting within a `profile` of the shared `config` file.

1. `use_dualstack_endpoint`, `use_fips_endpoint`, and `endpoint_url` settings.

1. The `account_id_endpoint_mode` setting is set to `preferred` or `required` using the Account ID in the `AWS_ACCOUNT_ID` environment variable or `aws_account_id` setting.

1. Any default endpoint URL for the respective AWS service is used last. For a list of the standard service endpoints available in each Region, see [AWS Regions and Endpoints](https://docs.aws.amazon.com/general/latest/gr/rande.html) in the *Amazon Web Services General Reference*.

## Options / Props

### Service-specific endpoints: List of service-specific identifiers

The AWS service identifier is based on the API model’s `serviceId` by replacing all spaces with underscores and lowercasing all letters.

The following table lists all service-specific identifiers, `config` file keys, and environment variables.

| `serviceId` | Service identifier key for shared AWS `config` file | `AWS_ENDPOINT_URL_<SERVICE>` environment variable |
| --- | --- | --- |
|  AccessAnalyzer  |  accessanalyzer  |  AWS\_ENDPOINT\_URL\_ACCESSANALYZER  |
|  Account  |  account  |  AWS\_ENDPOINT\_URL\_ACCOUNT  |
|  ACM  |  acm  |  AWS\_ENDPOINT\_URL\_ACM  |
|  ACM PCA  |  acm\_pca  |  AWS\_ENDPOINT\_URL\_ACM\_PCA  |
|  Alexa For Business  |  alexa\_for\_business  |  AWS\_ENDPOINT\_URL\_ALEXA\_FOR\_BUSINESS  |
|  amp  |  amp  |  AWS\_ENDPOINT\_URL\_AMP  |
|  Amplify  |  amplify  |  AWS\_ENDPOINT\_URL\_AMPLIFY  |
|  AmplifyBackend  |  amplifybackend  |  AWS\_ENDPOINT\_URL\_AMPLIFYBACKEND  |
|  AmplifyUIBuilder  |  amplifyuibuilder  |  AWS\_ENDPOINT\_URL\_AMPLIFYUIBUILDER  |
|  API Gateway  |  api\_gateway  |  AWS\_ENDPOINT\_URL\_API\_GATEWAY  |
|  ApiGatewayManagementApi  |  apigatewaymanagementapi  |  AWS\_ENDPOINT\_URL\_APIGATEWAYMANAGEMENTAPI  |
|  ApiGatewayV2  |  apigatewayv2  |  AWS\_ENDPOINT\_URL\_APIGATEWAYV2  |
|  AppConfig  |  appconfig  |  AWS\_ENDPOINT\_URL\_APPCONFIG  |
|  AppConfigData  |  appconfigdata  |  AWS\_ENDPOINT\_URL\_APPCONFIGDATA  |
|  AppFabric  |  appfabric  |  AWS\_ENDPOINT\_URL\_APPFABRIC  |
|  Appflow  |  appflow  |  AWS\_ENDPOINT\_URL\_APPFLOW  |
|  AppIntegrations  |  appintegrations  |  AWS\_ENDPOINT\_URL\_APPINTEGRATIONS  |
|  Application Auto Scaling  |  application\_auto\_scaling  |  AWS\_ENDPOINT\_URL\_APPLICATION\_AUTO\_SCALING  |
|  Application Insights  |  application\_insights  |  AWS\_ENDPOINT\_URL\_APPLICATION\_INSIGHTS  |
|  ApplicationCostProfiler  |  applicationcostprofiler  |  AWS\_ENDPOINT\_URL\_APPLICATIONCOSTPROFILER  |
|  App Mesh  |  app\_mesh  |  AWS\_ENDPOINT\_URL\_APP\_MESH  |
|  AppRunner  |  apprunner  |  AWS\_ENDPOINT\_URL\_APPRUNNER  |
|  AppStream  |  appstream  |  AWS\_ENDPOINT\_URL\_APPSTREAM  |
|  AppSync  |  appsync  |  AWS\_ENDPOINT\_URL\_APPSYNC  |
|  ARC Zonal Shift  |  arc\_zonal\_shift  |  AWS\_ENDPOINT\_URL\_ARC\_ZONAL\_SHIFT  |
|  Artifact  |  artifact  |  AWS\_ENDPOINT\_URL\_ARTIFACT  |
|  Athena  |  athena  |  AWS\_ENDPOINT\_URL\_ATHENA  |
|  AuditManager  |  auditmanager  |  AWS\_ENDPOINT\_URL\_AUDITMANAGER  |
|  Auto Scaling  |  auto\_scaling  |  AWS\_ENDPOINT\_URL\_AUTO\_SCALING  |
|  Auto Scaling Plans  |  auto\_scaling\_plans  |  AWS\_ENDPOINT\_URL\_AUTO\_SCALING\_PLANS  |
|  b2bi  |  b2bi  |  AWS\_ENDPOINT\_URL\_B2BI  |
|  Backup  |  backup  |  AWS\_ENDPOINT\_URL\_BACKUP  |
|  Backup Gateway  |  backup\_gateway  |  AWS\_ENDPOINT\_URL\_BACKUP\_GATEWAY  |
|  BackupStorage  |  backupstorage  |  AWS\_ENDPOINT\_URL\_BACKUPSTORAGE  |
|  Batch  |  batch  |  AWS\_ENDPOINT\_URL\_BATCH  |
|  BCM Data Exports  |  bcm\_data\_exports  |  AWS\_ENDPOINT\_URL\_BCM\_DATA\_EXPORTS  |
|  Bedrock  |  bedrock  |  AWS\_ENDPOINT\_URL\_BEDROCK  |
|  Bedrock Agent  |  bedrock\_agent  |  AWS\_ENDPOINT\_URL\_BEDROCK\_AGENT  |
|  Bedrock Agent Runtime  |  bedrock\_agent\_runtime  |  AWS\_ENDPOINT\_URL\_BEDROCK\_AGENT\_RUNTIME  |
|  Bedrock Runtime  |  bedrock\_runtime  |  AWS\_ENDPOINT\_URL\_BEDROCK\_RUNTIME  |
|  billingconductor  |  billingconductor  |  AWS\_ENDPOINT\_URL\_BILLINGCONDUCTOR  |
|  Braket  |  braket  |  AWS\_ENDPOINT\_URL\_BRAKET  |
|  Budgets  |  budgets  |  AWS\_ENDPOINT\_URL\_BUDGETS  |
|  Cost Explorer  |  cost\_explorer  |  AWS\_ENDPOINT\_URL\_COST\_EXPLORER  |
|  chatbot  |  chatbot  |  AWS\_ENDPOINT\_URL\_CHATBOT  |
|  Chime  |  chime  |  AWS\_ENDPOINT\_URL\_CHIME  |
|  Chime SDK Identity  |  chime\_sdk\_identity  |  AWS\_ENDPOINT\_URL\_CHIME\_SDK\_IDENTITY  |
|  Chime SDK Media Pipelines  |  chime\_sdk\_media\_pipelines  |  AWS\_ENDPOINT\_URL\_CHIME\_SDK\_MEDIA\_PIPELINES  |
|  Chime SDK Meetings  |  chime\_sdk\_meetings  |  AWS\_ENDPOINT\_URL\_CHIME\_SDK\_MEETINGS  |
|  Chime SDK Messaging  |  chime\_sdk\_messaging  |  AWS\_ENDPOINT\_URL\_CHIME\_SDK\_MESSAGING  |
|  Chime SDK Voice  |  chime\_sdk\_voice  |  AWS\_ENDPOINT\_URL\_CHIME\_SDK\_VOICE  |
|  CleanRooms  |  cleanrooms  |  AWS\_ENDPOINT\_URL\_CLEANROOMS  |
|  CleanRoomsML  |  cleanroomsml  |  AWS\_ENDPOINT\_URL\_CLEANROOMSML  |
|  Cloud9  |  cloud9  |  AWS\_ENDPOINT\_URL\_CLOUD9  |
|  CloudControl  |  cloudcontrol  |  AWS\_ENDPOINT\_URL\_CLOUDCONTROL  |
|  CloudDirectory  |  clouddirectory  |  AWS\_ENDPOINT\_URL\_CLOUDDIRECTORY  |
|  CloudFormation  |  cloudformation  |  AWS\_ENDPOINT\_URL\_CLOUDFORMATION  |
|  CloudFront  |  cloudfront  |  AWS\_ENDPOINT\_URL\_CLOUDFRONT  |
|  CloudFront KeyValueStore  |  cloudfront\_keyvaluestore  |  AWS\_ENDPOINT\_URL\_CLOUDFRONT\_KEYVALUESTORE  |
|  CloudHSM  |  cloudhsm  |  AWS\_ENDPOINT\_URL\_CLOUDHSM  |
|  CloudHSM V2  |  cloudhsm\_v2  |  AWS\_ENDPOINT\_URL\_CLOUDHSM\_V2  |
|  CloudSearch  |  cloudsearch  |  AWS\_ENDPOINT\_URL\_CLOUDSEARCH  |
|  CloudSearch Domain  |  cloudsearch\_domain  |  AWS\_ENDPOINT\_URL\_CLOUDSEARCH\_DOMAIN  |
|  CloudTrail  |  cloudtrail  |  AWS\_ENDPOINT\_URL\_CLOUDTRAIL  |
|  CloudTrail Data  |  cloudtrail\_data  |  AWS\_ENDPOINT\_URL\_CLOUDTRAIL\_DATA  |
|  CloudWatch  |  cloudwatch  |  AWS\_ENDPOINT\_URL\_CLOUDWATCH  |
|  codeartifact  |  codeartifact  |  AWS\_ENDPOINT\_URL\_CODEARTIFACT  |
|  CodeBuild  |  codebuild  |  AWS\_ENDPOINT\_URL\_CODEBUILD  |
|  CodeCatalyst  |  codecatalyst  |  AWS\_ENDPOINT\_URL\_CODECATALYST  |
|  CodeCommit  |  codecommit  |  AWS\_ENDPOINT\_URL\_CODECOMMIT  |
|  CodeDeploy  |  codedeploy  |  AWS\_ENDPOINT\_URL\_CODEDEPLOY  |
|  CodeGuru Reviewer  |  codeguru\_reviewer  |  AWS\_ENDPOINT\_URL\_CODEGURU\_REVIEWER  |
|  CodeGuru Security  |  codeguru\_security  |  AWS\_ENDPOINT\_URL\_CODEGURU\_SECURITY  |
|  CodeGuruProfiler  |  codeguruprofiler  |  AWS\_ENDPOINT\_URL\_CODEGURUPROFILER  |
|  CodePipeline  |  codepipeline  |  AWS\_ENDPOINT\_URL\_CODEPIPELINE  |
|  CodeStar  |  codestar  |  AWS\_ENDPOINT\_URL\_CODESTAR  |
|  CodeStar connections  |  codestar\_connections  |  AWS\_ENDPOINT\_URL\_CODESTAR\_CONNECTIONS  |
|  codestar notifications  |  codestar\_notifications  |  AWS\_ENDPOINT\_URL\_CODESTAR\_NOTIFICATIONS  |
|  Cognito Identity  |  cognito\_identity  |  AWS\_ENDPOINT\_URL\_COGNITO\_IDENTITY  |
|  Cognito Identity Provider  |  cognito\_identity\_provider  |  AWS\_ENDPOINT\_URL\_COGNITO\_IDENTITY\_PROVIDER  |
|  Cognito Sync  |  cognito\_sync  |  AWS\_ENDPOINT\_URL\_COGNITO\_SYNC  |
|  Comprehend  |  comprehend  |  AWS\_ENDPOINT\_URL\_COMPREHEND  |
|  ComprehendMedical  |  comprehendmedical  |  AWS\_ENDPOINT\_URL\_COMPREHENDMEDICAL  |
|  Compute Optimizer  |  compute\_optimizer  |  AWS\_ENDPOINT\_URL\_COMPUTE\_OPTIMIZER  |
|  Config Service  |  config\_service  |  AWS\_ENDPOINT\_URL\_CONFIG\_SERVICE  |
|  Connect  |  connect  |  AWS\_ENDPOINT\_URL\_CONNECT  |
|  Connect Contact Lens  |  connect\_contact\_lens  |  AWS\_ENDPOINT\_URL\_CONNECT\_CONTACT\_LENS  |
|  ConnectCampaigns  |  connectcampaigns  |  AWS\_ENDPOINT\_URL\_CONNECTCAMPAIGNS  |
|  ConnectCases  |  connectcases  |  AWS\_ENDPOINT\_URL\_CONNECTCASES  |
|  ConnectParticipant  |  connectparticipant  |  AWS\_ENDPOINT\_URL\_CONNECTPARTICIPANT  |
|  ControlTower  |  controltower  |  AWS\_ENDPOINT\_URL\_CONTROLTOWER  |
|  Cost Optimization Hub  |  cost\_optimization\_hub  |  AWS\_ENDPOINT\_URL\_COST\_OPTIMIZATION\_HUB  |
|  Cost and Usage Report Service  |  cost\_and\_usage\_report\_service  |  AWS\_ENDPOINT\_URL\_COST\_AND\_USAGE\_REPORT\_SERVICE  |
|  Customer Profiles  |  customer\_profiles  |  AWS\_ENDPOINT\_URL\_CUSTOMER\_PROFILES  |
|  DataBrew  |  databrew  |  AWS\_ENDPOINT\_URL\_DATABREW  |
|  DataExchange  |  dataexchange  |  AWS\_ENDPOINT\_URL\_DATAEXCHANGE  |
|  Data Pipeline  |  data\_pipeline  |  AWS\_ENDPOINT\_URL\_DATA\_PIPELINE  |
|  DataSync  |  datasync  |  AWS\_ENDPOINT\_URL\_DATASYNC  |
|  DataZone  |  datazone  |  AWS\_ENDPOINT\_URL\_DATAZONE  |
|  DAX  |  dax  |  AWS\_ENDPOINT\_URL\_DAX  |
|  Detective  |  detective  |  AWS\_ENDPOINT\_URL\_DETECTIVE  |
|  Device Farm  |  device\_farm  |  AWS\_ENDPOINT\_URL\_DEVICE\_FARM  |
|  DevOps Guru  |  devops\_guru  |  AWS\_ENDPOINT\_URL\_DEVOPS\_GURU  |
|  Direct Connect  |  direct\_connect  |  AWS\_ENDPOINT\_URL\_DIRECT\_CONNECT  |
|  Application Discovery Service  |  application\_discovery\_service  |  AWS\_ENDPOINT\_URL\_APPLICATION\_DISCOVERY\_SERVICE  |
|  DLM  |  dlm  |  AWS\_ENDPOINT\_URL\_DLM  |
|  Database Migration Service  |  database\_migration\_service  |  AWS\_ENDPOINT\_URL\_DATABASE\_MIGRATION\_SERVICE  |
|  DocDB  |  docdb  |  AWS\_ENDPOINT\_URL\_DOCDB  |
|  DocDB Elastic  |  docdb\_elastic  |  AWS\_ENDPOINT\_URL\_DOCDB\_ELASTIC  |
|  drs  |  drs  |  AWS\_ENDPOINT\_URL\_DRS  |
|  Directory Service  |  directory\_service  |  AWS\_ENDPOINT\_URL\_DIRECTORY\_SERVICE  |
|  DynamoDB  |  dynamodb  |  AWS\_ENDPOINT\_URL\_DYNAMODB  |
|  DynamoDB Streams  |  dynamodb\_streams  |  AWS\_ENDPOINT\_URL\_DYNAMODB\_STREAMS  |
|  EBS  |  ebs  |  AWS\_ENDPOINT\_URL\_EBS  |
|  EC2  |  ec2  |  AWS\_ENDPOINT\_URL\_EC2  |
|  EC2 Instance Connect  |  ec2\_instance\_connect  |  AWS\_ENDPOINT\_URL\_EC2\_INSTANCE\_CONNECT  |
|  ECR  |  ecr  |  AWS\_ENDPOINT\_URL\_ECR  |
|  ECR PUBLIC  |  ecr\_public  |  AWS\_ENDPOINT\_URL\_ECR\_PUBLIC  |
|  ECS  |  ecs  |  AWS\_ENDPOINT\_URL\_ECS  |
|  EFS  |  efs  |  AWS\_ENDPOINT\_URL\_EFS  |
|  EKS  |  eks  |  AWS\_ENDPOINT\_URL\_EKS  |
|  EKS Auth  |  eks\_auth  |  AWS\_ENDPOINT\_URL\_EKS\_AUTH  |
|  Elastic Inference  |  elastic\_inference  |  AWS\_ENDPOINT\_URL\_ELASTIC\_INFERENCE  |
|  ElastiCache  |  elasticache  |  AWS\_ENDPOINT\_URL\_ELASTICACHE  |
|  Elastic Beanstalk  |  elastic\_beanstalk  |  AWS\_ENDPOINT\_URL\_ELASTIC\_BEANSTALK  |
|  Elastic Transcoder  |  elastic\_transcoder  |  AWS\_ENDPOINT\_URL\_ELASTIC\_TRANSCODER  |
|  Elastic Load Balancing  |  elastic\_load\_balancing  |  AWS\_ENDPOINT\_URL\_ELASTIC\_LOAD\_BALANCING  |
|  Elastic Load Balancing v2  |  elastic\_load\_balancing\_v2  |  AWS\_ENDPOINT\_URL\_ELASTIC\_LOAD\_BALANCING\_V2  |
|  EMR  |  emr  |  AWS\_ENDPOINT\_URL\_EMR  |
|  EMR containers  |  emr\_containers  |  AWS\_ENDPOINT\_URL\_EMR\_CONTAINERS  |
|  EMR Serverless  |  emr\_serverless  |  AWS\_ENDPOINT\_URL\_EMR\_SERVERLESS  |
|  EntityResolution  |  entityresolution  |  AWS\_ENDPOINT\_URL\_ENTITYRESOLUTION  |
|  Elasticsearch Service  |  elasticsearch\_service  |  AWS\_ENDPOINT\_URL\_ELASTICSEARCH\_SERVICE  |
|  EventBridge  |  eventbridge  |  AWS\_ENDPOINT\_URL\_EVENTBRIDGE  |
|  Evidently  |  evidently  |  AWS\_ENDPOINT\_URL\_EVIDENTLY  |
|  finspace  |  finspace  |  AWS\_ENDPOINT\_URL\_FINSPACE  |
|  finspace data  |  finspace\_data  |  AWS\_ENDPOINT\_URL\_FINSPACE\_DATA  |
|  Firehose  |  firehose  |  AWS\_ENDPOINT\_URL\_FIREHOSE  |
|  fis  |  fis  |  AWS\_ENDPOINT\_URL\_FIS  |
|  FMS  |  fms  |  AWS\_ENDPOINT\_URL\_FMS  |
|  forecast  |  forecast  |  AWS\_ENDPOINT\_URL\_FORECAST  |
|  forecastquery  |  forecastquery  |  AWS\_ENDPOINT\_URL\_FORECASTQUERY  |
|  FraudDetector  |  frauddetector  |  AWS\_ENDPOINT\_URL\_FRAUDDETECTOR  |
|  FreeTier  |  freetier  |  AWS\_ENDPOINT\_URL\_FREETIER  |
|  FSx  |  fsx  |  AWS\_ENDPOINT\_URL\_FSX  |
|  GameLift  |  gamelift  |  AWS\_ENDPOINT\_URL\_GAMELIFT  |
|  Glacier  |  glacier  |  AWS\_ENDPOINT\_URL\_GLACIER  |
|  Global Accelerator  |  global\_accelerator  |  AWS\_ENDPOINT\_URL\_GLOBAL\_ACCELERATOR  |
|  Glue  |  glue  |  AWS\_ENDPOINT\_URL\_GLUE  |
|  grafana  |  grafana  |  AWS\_ENDPOINT\_URL\_GRAFANA  |
|  Greengrass  |  greengrass  |  AWS\_ENDPOINT\_URL\_GREENGRASS  |
|  GreengrassV2  |  greengrassv2  |  AWS\_ENDPOINT\_URL\_GREENGRASSV2  |
|  GroundStation  |  groundstation  |  AWS\_ENDPOINT\_URL\_GROUNDSTATION  |
|  GuardDuty  |  guardduty  |  AWS\_ENDPOINT\_URL\_GUARDDUTY  |
|  Health  |  health  |  AWS\_ENDPOINT\_URL\_HEALTH  |
|  HealthLake  |  healthlake  |  AWS\_ENDPOINT\_URL\_HEALTHLAKE  |
|  Honeycode  |  honeycode  |  AWS\_ENDPOINT\_URL\_HONEYCODE  |
|  IAM  |  iam  |  AWS\_ENDPOINT\_URL\_IAM  |
|  identitystore  |  identitystore  |  AWS\_ENDPOINT\_URL\_IDENTITYSTORE  |
|  imagebuilder  |  imagebuilder  |  AWS\_ENDPOINT\_URL\_IMAGEBUILDER  |
|  ImportExport  |  importexport  |  AWS\_ENDPOINT\_URL\_IMPORTEXPORT  |
|  Inspector  |  inspector  |  AWS\_ENDPOINT\_URL\_INSPECTOR  |
|  Inspector Scan  |  inspector\_scan  |  AWS\_ENDPOINT\_URL\_INSPECTOR\_SCAN  |
|  Inspector2  |  inspector2  |  AWS\_ENDPOINT\_URL\_INSPECTOR2  |
|  InternetMonitor  |  internetmonitor  |  AWS\_ENDPOINT\_URL\_INTERNETMONITOR  |
|  IoT  |  iot  |  AWS\_ENDPOINT\_URL\_IOT  |
|  IoT Data Plane  |  iot\_data\_plane  |  AWS\_ENDPOINT\_URL\_IOT\_DATA\_PLANE  |
|  IoT Jobs Data Plane  |  iot\_jobs\_data\_plane  |  AWS\_ENDPOINT\_URL\_IOT\_JOBS\_DATA\_PLANE  |
|  IoT 1Click Devices Service  |  iot\_1click\_devices\_service  |  AWS\_ENDPOINT\_URL\_IOT\_1CLICK\_DEVICES\_SERVICE  |
|  IoT 1Click Projects  |  iot\_1click\_projects  |  AWS\_ENDPOINT\_URL\_IOT\_1CLICK\_PROJECTS  |
|  IoTAnalytics  |  iotanalytics  |  AWS\_ENDPOINT\_URL\_IOTANALYTICS  |
|  IotDeviceAdvisor  |  iotdeviceadvisor  |  AWS\_ENDPOINT\_URL\_IOTDEVICEADVISOR  |
|  IoT Events  |  iot\_events  |  AWS\_ENDPOINT\_URL\_IOT\_EVENTS  |
|  IoT Events Data  |  iot\_events\_data  |  AWS\_ENDPOINT\_URL\_IOT\_EVENTS\_DATA  |
|  IoTFleetHub  |  iotfleethub  |  AWS\_ENDPOINT\_URL\_IOTFLEETHUB  |
|  IoTFleetWise  |  iotfleetwise  |  AWS\_ENDPOINT\_URL\_IOTFLEETWISE  |
|  IoTSecureTunneling  |  iotsecuretunneling  |  AWS\_ENDPOINT\_URL\_IOTSECURETUNNELING  |
|  IoTSiteWise  |  iotsitewise  |  AWS\_ENDPOINT\_URL\_IOTSITEWISE  |
|  IoTThingsGraph  |  iotthingsgraph  |  AWS\_ENDPOINT\_URL\_IOTTHINGSGRAPH  |
|  IoTTwinMaker  |  iottwinmaker  |  AWS\_ENDPOINT\_URL\_IOTTWINMAKER  |
|  IoT Wireless  |  iot\_wireless  |  AWS\_ENDPOINT\_URL\_IOT\_WIRELESS  |
|  ivs  |  ivs  |  AWS\_ENDPOINT\_URL\_IVS  |
|  IVS RealTime  |  ivs\_realtime  |  AWS\_ENDPOINT\_URL\_IVS\_REALTIME  |
|  ivschat  |  ivschat  |  AWS\_ENDPOINT\_URL\_IVSCHAT  |
|  Kafka  |  kafka  |  AWS\_ENDPOINT\_URL\_KAFKA  |
|  KafkaConnect  |  kafkaconnect  |  AWS\_ENDPOINT\_URL\_KAFKACONNECT  |
|  kendra  |  kendra  |  AWS\_ENDPOINT\_URL\_KENDRA  |
|  Kendra Ranking  |  kendra\_ranking  |  AWS\_ENDPOINT\_URL\_KENDRA\_RANKING  |
|  Keyspaces  |  keyspaces  |  AWS\_ENDPOINT\_URL\_KEYSPACES  |
|  Kinesis  |  kinesis  |  AWS\_ENDPOINT\_URL\_KINESIS  |
|  Kinesis Video Archived Media  |  kinesis\_video\_archived\_media  |  AWS\_ENDPOINT\_URL\_KINESIS\_VIDEO\_ARCHIVED\_MEDIA  |
|  Kinesis Video Media  |  kinesis\_video\_media  |  AWS\_ENDPOINT\_URL\_KINESIS\_VIDEO\_MEDIA  |
|  Kinesis Video Signaling  |  kinesis\_video\_signaling  |  AWS\_ENDPOINT\_URL\_KINESIS\_VIDEO\_SIGNALING  |
|  Kinesis Video WebRTC Storage  |  kinesis\_video\_webrtc\_storage  |  AWS\_ENDPOINT\_URL\_KINESIS\_VIDEO\_WEBRTC\_STORAGE  |
|  Kinesis Analytics  |  kinesis\_analytics  |  AWS\_ENDPOINT\_URL\_KINESIS\_ANALYTICS  |
|  Kinesis Analytics V2  |  kinesis\_analytics\_v2  |  AWS\_ENDPOINT\_URL\_KINESIS\_ANALYTICS\_V2  |
|  Kinesis Video  |  kinesis\_video  |  AWS\_ENDPOINT\_URL\_KINESIS\_VIDEO  |
|  KMS  |  kms  |  AWS\_ENDPOINT\_URL\_KMS  |
|  LakeFormation  |  lakeformation  |  AWS\_ENDPOINT\_URL\_LAKEFORMATION  |
|  Lambda  |  lambda  |  AWS\_ENDPOINT\_URL\_LAMBDA  |
|  Launch Wizard  |  launch\_wizard  |  AWS\_ENDPOINT\_URL\_LAUNCH\_WIZARD  |
|  Lex Model Building Service  |  lex\_model\_building\_service  |  AWS\_ENDPOINT\_URL\_LEX\_MODEL\_BUILDING\_SERVICE  |
|  Lex Runtime Service  |  lex\_runtime\_service  |  AWS\_ENDPOINT\_URL\_LEX\_RUNTIME\_SERVICE  |
|  Lex Models V2  |  lex\_models\_v2  |  AWS\_ENDPOINT\_URL\_LEX\_MODELS\_V2  |
|  Lex Runtime V2  |  lex\_runtime\_v2  |  AWS\_ENDPOINT\_URL\_LEX\_RUNTIME\_V2  |
|  License Manager  |  license\_manager  |  AWS\_ENDPOINT\_URL\_LICENSE\_MANAGER  |
|  License Manager Linux Subscriptions  |  license\_manager\_linux\_subscriptions  |  AWS\_ENDPOINT\_URL\_LICENSE\_MANAGER\_LINUX\_SUBSCRIPTIONS  |
|  License Manager User Subscriptions  |  license\_manager\_user\_subscriptions  |  AWS\_ENDPOINT\_URL\_LICENSE\_MANAGER\_USER\_SUBSCRIPTIONS  |
|  Lightsail  |  lightsail  |  AWS\_ENDPOINT\_URL\_LIGHTSAIL  |
|  Location  |  location  |  AWS\_ENDPOINT\_URL\_LOCATION  |
|  CloudWatch Logs  |  cloudwatch\_logs  |  AWS\_ENDPOINT\_URL\_CLOUDWATCH\_LOGS  |
|  LookoutEquipment  |  lookoutequipment  |  AWS\_ENDPOINT\_URL\_LOOKOUTEQUIPMENT  |
|  LookoutMetrics  |  lookoutmetrics  |  AWS\_ENDPOINT\_URL\_LOOKOUTMETRICS  |
|  LookoutVision  |  lookoutvision  |  AWS\_ENDPOINT\_URL\_LOOKOUTVISION  |
|  m2  |  m2  |  AWS\_ENDPOINT\_URL\_M2  |
|  Machine Learning  |  machine\_learning  |  AWS\_ENDPOINT\_URL\_MACHINE\_LEARNING  |
|  Macie2  |  macie2  |  AWS\_ENDPOINT\_URL\_MACIE2  |
|  ManagedBlockchain  |  managedblockchain  |  AWS\_ENDPOINT\_URL\_MANAGEDBLOCKCHAIN  |
|  ManagedBlockchain Query  |  managedblockchain\_query  |  AWS\_ENDPOINT\_URL\_MANAGEDBLOCKCHAIN\_QUERY  |
|  Marketplace Agreement  |  marketplace\_agreement  |  AWS\_ENDPOINT\_URL\_MARKETPLACE\_AGREEMENT  |
|  Marketplace Catalog  |  marketplace\_catalog  |  AWS\_ENDPOINT\_URL\_MARKETPLACE\_CATALOG  |
|  Marketplace Deployment  |  marketplace\_deployment  |  AWS\_ENDPOINT\_URL\_MARKETPLACE\_DEPLOYMENT  |
|  Marketplace Entitlement Service  |  marketplace\_entitlement\_service  |  AWS\_ENDPOINT\_URL\_MARKETPLACE\_ENTITLEMENT\_SERVICE  |
|  Marketplace Commerce Analytics  |  marketplace\_commerce\_analytics  |  AWS\_ENDPOINT\_URL\_MARKETPLACE\_COMMERCE\_ANALYTICS  |
|  MediaConnect  |  mediaconnect  |  AWS\_ENDPOINT\_URL\_MEDIACONNECT  |
|  MediaConvert  |  mediaconvert  |  AWS\_ENDPOINT\_URL\_MEDIACONVERT  |
|  MediaLive  |  medialive  |  AWS\_ENDPOINT\_URL\_MEDIALIVE  |
|  MediaPackage  |  mediapackage  |  AWS\_ENDPOINT\_URL\_MEDIAPACKAGE  |
|  MediaPackage Vod  |  mediapackage\_vod  |  AWS\_ENDPOINT\_URL\_MEDIAPACKAGE\_VOD  |
|  MediaPackageV2  |  mediapackagev2  |  AWS\_ENDPOINT\_URL\_MEDIAPACKAGEV2  |
|  MediaStore  |  mediastore  |  AWS\_ENDPOINT\_URL\_MEDIASTORE  |
|  MediaStore Data  |  mediastore\_data  |  AWS\_ENDPOINT\_URL\_MEDIASTORE\_DATA  |
|  MediaTailor  |  mediatailor  |  AWS\_ENDPOINT\_URL\_MEDIATAILOR  |
|  Medical Imaging  |  medical\_imaging  |  AWS\_ENDPOINT\_URL\_MEDICAL\_IMAGING  |
|  MemoryDB  |  memorydb  |  AWS\_ENDPOINT\_URL\_MEMORYDB  |
|  Marketplace Metering  |  marketplace\_metering  |  AWS\_ENDPOINT\_URL\_MARKETPLACE\_METERING  |
|  Migration Hub  |  migration\_hub  |  AWS\_ENDPOINT\_URL\_MIGRATION\_HUB  |
|  mgn  |  mgn  |  AWS\_ENDPOINT\_URL\_MGN  |
|  Migration Hub Refactor Spaces  |  migration\_hub\_refactor\_spaces  |  AWS\_ENDPOINT\_URL\_MIGRATION\_HUB\_REFACTOR\_SPACES  |
|  MigrationHub Config  |  migrationhub\_config  |  AWS\_ENDPOINT\_URL\_MIGRATIONHUB\_CONFIG  |
|  MigrationHubOrchestrator  |  migrationhuborchestrator  |  AWS\_ENDPOINT\_URL\_MIGRATIONHUBORCHESTRATOR  |
|  MigrationHubStrategy  |  migrationhubstrategy  |  AWS\_ENDPOINT\_URL\_MIGRATIONHUBSTRATEGY  |
|  Mobile  |  mobile  |  AWS\_ENDPOINT\_URL\_MOBILE  |
|  mq  |  mq  |  AWS\_ENDPOINT\_URL\_MQ  |
|  MTurk  |  mturk  |  AWS\_ENDPOINT\_URL\_MTURK  |
|  MWAA  |  mwaa  |  AWS\_ENDPOINT\_URL\_MWAA  |
|  Neptune  |  neptune  |  AWS\_ENDPOINT\_URL\_NEPTUNE  |
|  Neptune Graph  |  neptune\_graph  |  AWS\_ENDPOINT\_URL\_NEPTUNE\_GRAPH  |
|  neptunedata  |  neptunedata  |  AWS\_ENDPOINT\_URL\_NEPTUNEDATA  |
|  Network Firewall  |  network\_firewall  |  AWS\_ENDPOINT\_URL\_NETWORK\_FIREWALL  |
|  NetworkManager  |  networkmanager  |  AWS\_ENDPOINT\_URL\_NETWORKMANAGER  |
|  NetworkMonitor  |  networkmonitor  |  AWS\_ENDPOINT\_URL\_NETWORKMONITOR  |
|  nimble  |  nimble  |  AWS\_ENDPOINT\_URL\_NIMBLE  |
|  OAM  |  oam  |  AWS\_ENDPOINT\_URL\_OAM  |
|  Omics  |  omics  |  AWS\_ENDPOINT\_URL\_OMICS  |
|  OpenSearch  |  opensearch  |  AWS\_ENDPOINT\_URL\_OPENSEARCH  |
|  OpenSearchServerless  |  opensearchserverless  |  AWS\_ENDPOINT\_URL\_OPENSEARCHSERVERLESS  |
|  OpsWorks  |  opsworks  |  AWS\_ENDPOINT\_URL\_OPSWORKS  |
|  OpsWorksCM  |  opsworkscm  |  AWS\_ENDPOINT\_URL\_OPSWORKSCM  |
|  Organizations  |  organizations  |  AWS\_ENDPOINT\_URL\_ORGANIZATIONS  |
|  OSIS  |  osis  |  AWS\_ENDPOINT\_URL\_OSIS  |
|  Outposts  |  outposts  |  AWS\_ENDPOINT\_URL\_OUTPOSTS  |
|  p8data  |  p8data  |  AWS\_ENDPOINT\_URL\_P8DATA  |
|  p8data  |  p8data  |  AWS\_ENDPOINT\_URL\_P8DATA  |
|  Panorama  |  panorama  |  AWS\_ENDPOINT\_URL\_PANORAMA  |
|  Payment Cryptography  |  payment\_cryptography  |  AWS\_ENDPOINT\_URL\_PAYMENT\_CRYPTOGRAPHY  |
|  Payment Cryptography Data  |  payment\_cryptography\_data  |  AWS\_ENDPOINT\_URL\_PAYMENT\_CRYPTOGRAPHY\_DATA  |
|  Pca Connector Ad  |  pca\_connector\_ad  |  AWS\_ENDPOINT\_URL\_PCA\_CONNECTOR\_AD  |
|  Personalize  |  personalize  |  AWS\_ENDPOINT\_URL\_PERSONALIZE  |
|  Personalize Events  |  personalize\_events  |  AWS\_ENDPOINT\_URL\_PERSONALIZE\_EVENTS  |
|  Personalize Runtime  |  personalize\_runtime  |  AWS\_ENDPOINT\_URL\_PERSONALIZE\_RUNTIME  |
|  PI  |  pi  |  AWS\_ENDPOINT\_URL\_PI  |
|  Pinpoint  |  pinpoint  |  AWS\_ENDPOINT\_URL\_PINPOINT  |
|  Pinpoint Email  |  pinpoint\_email  |  AWS\_ENDPOINT\_URL\_PINPOINT\_EMAIL  |
|  Pinpoint SMS Voice  |  pinpoint\_sms\_voice  |  AWS\_ENDPOINT\_URL\_PINPOINT\_SMS\_VOICE  |
|  Pinpoint SMS Voice V2  |  pinpoint\_sms\_voice\_v2  |  AWS\_ENDPOINT\_URL\_PINPOINT\_SMS\_VOICE\_V2  |
|  Pipes  |  pipes  |  AWS\_ENDPOINT\_URL\_PIPES  |
|  Polly  |  polly  |  AWS\_ENDPOINT\_URL\_POLLY  |
|  Pricing  |  pricing  |  AWS\_ENDPOINT\_URL\_PRICING  |
|  PrivateNetworks  |  privatenetworks  |  AWS\_ENDPOINT\_URL\_PRIVATENETWORKS  |
|  Proton  |  proton  |  AWS\_ENDPOINT\_URL\_PROTON  |
|  QBusiness  |  qbusiness  |  AWS\_ENDPOINT\_URL\_QBUSINESS  |
|  QConnect  |  qconnect  |  AWS\_ENDPOINT\_URL\_QCONNECT  |
|  QLDB  |  qldb  |  AWS\_ENDPOINT\_URL\_QLDB  |
|  QLDB Session  |  qldb\_session  |  AWS\_ENDPOINT\_URL\_QLDB\_SESSION  |
|  QuickSight  |  quicksight  |  AWS\_ENDPOINT\_URL\_QUICKSIGHT  |
|  RAM  |  ram  |  AWS\_ENDPOINT\_URL\_RAM  |
|  rbin  |  rbin  |  AWS\_ENDPOINT\_URL\_RBIN  |
|  RDS  |  rds  |  AWS\_ENDPOINT\_URL\_RDS  |
|  RDS Data  |  rds\_data  |  AWS\_ENDPOINT\_URL\_RDS\_DATA  |
|  Redshift  |  redshift  |  AWS\_ENDPOINT\_URL\_REDSHIFT  |
|  Redshift Data  |  redshift\_data  |  AWS\_ENDPOINT\_URL\_REDSHIFT\_DATA  |
|  Redshift Serverless  |  redshift\_serverless  |  AWS\_ENDPOINT\_URL\_REDSHIFT\_SERVERLESS  |
|  Rekognition  |  rekognition  |  AWS\_ENDPOINT\_URL\_REKOGNITION  |
|  repostspace  |  repostspace  |  AWS\_ENDPOINT\_URL\_REPOSTSPACE  |
|  resiliencehub  |  resiliencehub  |  AWS\_ENDPOINT\_URL\_RESILIENCEHUB  |
|  Resource Explorer 2  |  resource\_explorer\_2  |  AWS\_ENDPOINT\_URL\_RESOURCE\_EXPLORER\_2  |
|  Resource Groups  |  resource\_groups  |  AWS\_ENDPOINT\_URL\_RESOURCE\_GROUPS  |
|  Resource Groups Tagging API  |  resource\_groups\_tagging\_api  |  AWS\_ENDPOINT\_URL\_RESOURCE\_GROUPS\_TAGGING\_API  |
|  RoboMaker  |  robomaker  |  AWS\_ENDPOINT\_URL\_ROBOMAKER  |
|  RolesAnywhere  |  rolesanywhere  |  AWS\_ENDPOINT\_URL\_ROLESANYWHERE  |
|  Route 53  |  route\_53  |  AWS\_ENDPOINT\_URL\_ROUTE\_53  |
|  Route53 Recovery Cluster  |  route53\_recovery\_cluster  |  AWS\_ENDPOINT\_URL\_ROUTE53\_RECOVERY\_CLUSTER  |
|  Route53 Recovery Control Config  |  route53\_recovery\_control\_config  |  AWS\_ENDPOINT\_URL\_ROUTE53\_RECOVERY\_CONTROL\_CONFIG  |
|  Route53 Recovery Readiness  |  route53\_recovery\_readiness  |  AWS\_ENDPOINT\_URL\_ROUTE53\_RECOVERY\_READINESS  |
|  Route 53 Domains  |  route\_53\_domains  |  AWS\_ENDPOINT\_URL\_ROUTE\_53\_DOMAINS  |
|  Route53Resolver  |  route53resolver  |  AWS\_ENDPOINT\_URL\_ROUTE53RESOLVER  |
|  RUM  |  rum  |  AWS\_ENDPOINT\_URL\_RUM  |
|  S3  |  s3  |  AWS\_ENDPOINT\_URL\_S3  |
|  S3 Control  |  s3\_control  |  AWS\_ENDPOINT\_URL\_S3\_CONTROL  |
|  S3Outposts  |  s3outposts  |  AWS\_ENDPOINT\_URL\_S3OUTPOSTS  |
|  SageMaker  |  sagemaker  |  AWS\_ENDPOINT\_URL\_SAGEMAKER  |
|  SageMaker A2I Runtime  |  sagemaker\_a2i\_runtime  |  AWS\_ENDPOINT\_URL\_SAGEMAKER\_A2I\_RUNTIME  |
|  Sagemaker Edge  |  sagemaker\_edge  |  AWS\_ENDPOINT\_URL\_SAGEMAKER\_EDGE  |
|  SageMaker FeatureStore Runtime  |  sagemaker\_featurestore\_runtime  |  AWS\_ENDPOINT\_URL\_SAGEMAKER\_FEATURESTORE\_RUNTIME  |
|  SageMaker Geospatial  |  sagemaker\_geospatial  |  AWS\_ENDPOINT\_URL\_SAGEMAKER\_GEOSPATIAL  |
|  SageMaker Metrics  |  sagemaker\_metrics  |  AWS\_ENDPOINT\_URL\_SAGEMAKER\_METRICS  |
|  SageMaker Runtime  |  sagemaker\_runtime  |  AWS\_ENDPOINT\_URL\_SAGEMAKER\_RUNTIME  |
|  savingsplans  |  savingsplans  |  AWS\_ENDPOINT\_URL\_SAVINGSPLANS  |
|  Scheduler  |  scheduler  |  AWS\_ENDPOINT\_URL\_SCHEDULER  |
|  schemas  |  schemas  |  AWS\_ENDPOINT\_URL\_SCHEMAS  |
|  SimpleDB  |  simpledb  |  AWS\_ENDPOINT\_URL\_SIMPLEDB  |
|  Secrets Manager  |  secrets\_manager  |  AWS\_ENDPOINT\_URL\_SECRETS\_MANAGER  |
|  SecurityHub  |  securityhub  |  AWS\_ENDPOINT\_URL\_SECURITYHUB  |
|  SecurityLake  |  securitylake  |  AWS\_ENDPOINT\_URL\_SECURITYLAKE  |
|  ServerlessApplicationRepository  |  serverlessapplicationrepository  |  AWS\_ENDPOINT\_URL\_SERVERLESSAPPLICATIONREPOSITORY  |
|  Service Quotas  |  service\_quotas  |  AWS\_ENDPOINT\_URL\_SERVICE\_QUOTAS  |
|  Service Catalog  |  service\_catalog  |  AWS\_ENDPOINT\_URL\_SERVICE\_CATALOG  |
|  Service Catalog AppRegistry  |  service\_catalog\_appregistry  |  AWS\_ENDPOINT\_URL\_SERVICE\_CATALOG\_APPREGISTRY  |
|  ServiceDiscovery  |  servicediscovery  |  AWS\_ENDPOINT\_URL\_SERVICEDISCOVERY  |
|  SES  |  ses  |  AWS\_ENDPOINT\_URL\_SES  |
|  SESv2  |  sesv2  |  AWS\_ENDPOINT\_URL\_SESV2  |
|  Shield  |  shield  |  AWS\_ENDPOINT\_URL\_SHIELD  |
|  signer  |  signer  |  AWS\_ENDPOINT\_URL\_SIGNER  |
|  SimSpaceWeaver  |  simspaceweaver  |  AWS\_ENDPOINT\_URL\_SIMSPACEWEAVER  |
|  SMS  |  sms  |  AWS\_ENDPOINT\_URL\_SMS  |
|  Snow Device Management  |  snow\_device\_management  |  AWS\_ENDPOINT\_URL\_SNOW\_DEVICE\_MANAGEMENT  |
|  Snowball  |  snowball  |  AWS\_ENDPOINT\_URL\_SNOWBALL  |
|  SNS  |  sns  |  AWS\_ENDPOINT\_URL\_SNS  |
|  SQS  |  sqs  |  AWS\_ENDPOINT\_URL\_SQS  |
|  SSM  |  ssm  |  AWS\_ENDPOINT\_URL\_SSM  |
|  SSM Contacts  |  ssm\_contacts  |  AWS\_ENDPOINT\_URL\_SSM\_CONTACTS  |
|  SSM Incidents  |  ssm\_incidents  |  AWS\_ENDPOINT\_URL\_SSM\_INCIDENTS  |
|  Ssm Sap  |  ssm\_sap  |  AWS\_ENDPOINT\_URL\_SSM\_SAP  |
|  SSO  |  sso  |  AWS\_ENDPOINT\_URL\_SSO  |
|  SSO Admin  |  sso\_admin  |  AWS\_ENDPOINT\_URL\_SSO\_ADMIN  |
|  SSO OIDC  |  sso\_oidc  |  AWS\_ENDPOINT\_URL\_SSO\_OIDC  |
|  SFN  |  sfn  |  AWS\_ENDPOINT\_URL\_SFN  |
|  Storage Gateway  |  storage\_gateway  |  AWS\_ENDPOINT\_URL\_STORAGE\_GATEWAY  |
|  STS  |  sts  |  AWS\_ENDPOINT\_URL\_STS  |
|  SupplyChain  |  supplychain  |  AWS\_ENDPOINT\_URL\_SUPPLYCHAIN  |
|  Support  |  support  |  AWS\_ENDPOINT\_URL\_SUPPORT  |
|  Support App  |  support\_app  |  AWS\_ENDPOINT\_URL\_SUPPORT\_APP  |
|  SWF  |  swf  |  AWS\_ENDPOINT\_URL\_SWF  |
|  synthetics  |  synthetics  |  AWS\_ENDPOINT\_URL\_SYNTHETICS  |
|  Textract  |  textract  |  AWS\_ENDPOINT\_URL\_TEXTRACT  |
|  Timestream InfluxDB  |  timestream\_influxdb  |  AWS\_ENDPOINT\_URL\_TIMESTREAM\_INFLUXDB  |
|  Timestream Query  |  timestream\_query  |  AWS\_ENDPOINT\_URL\_TIMESTREAM\_QUERY  |
|  Timestream Write  |  timestream\_write  |  AWS\_ENDPOINT\_URL\_TIMESTREAM\_WRITE  |
|  tnb  |  tnb  |  AWS\_ENDPOINT\_URL\_TNB  |
|  Transcribe  |  transcribe  |  AWS\_ENDPOINT\_URL\_TRANSCRIBE  |
|  Transfer  |  transfer  |  AWS\_ENDPOINT\_URL\_TRANSFER  |
|  Translate  |  translate  |  AWS\_ENDPOINT\_URL\_TRANSLATE  |
|  TrustedAdvisor  |  trustedadvisor  |  AWS\_ENDPOINT\_URL\_TRUSTEDADVISOR  |
|  VerifiedPermissions  |  verifiedpermissions  |  AWS\_ENDPOINT\_URL\_VERIFIEDPERMISSIONS  |
|  Voice ID  |  voice\_id  |  AWS\_ENDPOINT\_URL\_VOICE\_ID  |
|  VPC Lattice  |  vpc\_lattice  |  AWS\_ENDPOINT\_URL\_VPC\_LATTICE  |
|  WAF  |  waf  |  AWS\_ENDPOINT\_URL\_WAF  |
|  WAF Regional  |  waf\_regional  |  AWS\_ENDPOINT\_URL\_WAF\_REGIONAL  |
|  WAFV2  |  wafv2  |  AWS\_ENDPOINT\_URL\_WAFV2  |
|  WellArchitected  |  wellarchitected  |  AWS\_ENDPOINT\_URL\_WELLARCHITECTED  |
|  Wisdom  |  wisdom  |  AWS\_ENDPOINT\_URL\_WISDOM  |
|  WorkDocs  |  workdocs  |  AWS\_ENDPOINT\_URL\_WORKDOCS  |
|  WorkLink  |  worklink  |  AWS\_ENDPOINT\_URL\_WORKLINK  |
|  WorkMail  |  workmail  |  AWS\_ENDPOINT\_URL\_WORKMAIL  |
|  WorkMailMessageFlow  |  workmailmessageflow  |  AWS\_ENDPOINT\_URL\_WORKMAILMESSAGEFLOW  |
|  WorkSpaces  |  workspaces  |  AWS\_ENDPOINT\_URL\_WORKSPACES  |
|  WorkSpaces Thin Client  |  workspaces\_thin\_client  |  AWS\_ENDPOINT\_URL\_WORKSPACES\_THIN\_CLIENT  |
|  WorkSpaces Web  |  workspaces\_web  |  AWS\_ENDPOINT\_URL\_WORKSPACES\_WEB  |
|  XRay  |  xray  |  AWS\_ENDPOINT\_URL\_XRAY  |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-endpoints.html (Markdown twin https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-endpoints.md; retrieved 2026-12-02; guide Document history latest entry 2025-03-20)
- Dropped languages: PowerShell (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Mechanical change: the source's tabbed sections are written as headings (the separator lines `------` and the tab markers are removed); the text under each tab is unchanged.
- Mechanical change: the page-internal links are written as absolute URLs of this page, list-marker and link-text spacing is normalized to satisfy markdownlint, and the Topics list is omitted; the text is unchanged.
- Mechanical change: the table "Service-specific endpoints: List of service-specific identifiers" is placed under Options / Props, after the account-based endpoint and precedence sections that follow it in the source; the text is unchanged.
- Corrected from the official docs: the source writes the `config` file setting as `ignore_configure_endpoint_urls`, but the valid name is `ignore_configured_endpoint_urls` (matching `AWS_IGNORE_CONFIGURED_ENDPOINT_URLS`); the setting name is corrected in the description and example.
- Corrected from the official docs: the source says the `ignore_configured_endpoint_urls` config setting ignores configured endpoint URLs unless specified using environment variables or on the command line; the setting also ignores `AWS_ENDPOINT_URL` and `AWS_ENDPOINT_URL_<SERVICE>`, and only an explicit `--endpoint-url` is an exception. The environment-variable exception is removed to match the precedence list.
- Adapted from the official docs: in the first `services` example the profile referenced `s3-specific` while the section was defined as `[services testing-s3]`; the reference is changed to `testing-s3`.
- Mechanical change: the backslash escapes that the Markdown twin puts inside code spans (a backslash before `_`) are removed, because a code span shows them literally (the rendered page has none); the text is unchanged.

## Related

- [configure-the-aws-cli](./README.md)
- [Configuration and credential file settings in the AWS CLI](./cli-configure-files.md)
- [Configuring environment variables for the AWS CLI](./cli-configure-envvars.md)
- [Command line options in the AWS CLI](./cli-configure-options.md)
- [Configuring command completion in the AWS CLI](./cli-configure-completion.md)
- [AWS CLI retries in the AWS CLI](./cli-configure-retries.md)
- [Using an HTTP proxy for the AWS CLI](./cli-configure-proxy.md)
