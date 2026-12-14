---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/synthetics/service/2017-10-11/synthetics-2017-10-11.json
---

# Synthetics data types (synthetics)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `synthetics`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/synthetics/service/2017-10-11/synthetics-2017-10-11.json#L1509-L1519 (shape `DependencyType`, lines 1509-1519 of the model file, verbatim):

```json
    "com.amazonaws.synthetics#DependencyType": {
      "type": "enum",
      "members": {
        "LambdaLayer": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "LambdaLayer"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have permission to perform this operation on this resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AddReplicaLocationInput

- Kind: structure
- A structure that specifies a replica location for a canary, including the Region and optional VPC configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Location` | string | yes | length 1..20; pattern `^[a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-{0,1}[0-9]{0,1}$` | The Amazon Web Services Region where the canary replica should be created, for example `us-east-1`. |
| `VpcConfig` | [VpcConfigInput](shapes-1.md#vpcconfiginput) | no |  | The VPC configuration to use for the canary replica in this location. If not specified, the replica runs without VPC connectivity. |
| `KmsKeyArn` | string | no | length 1..2048; pattern `^arn:(aws[a-zA-Z-]*)?:kms:[a-z]{2,4}(-[a-z]{2,4})?-[a-z]+-\d{1}:\d{12}:key/[\w\-\/]+$` | The Amazon Resource Name (ARN) of the customer-managed AWS Key Management Service (AWS KMS) key used to encrypt the canary replica's AWS Lambda function environment variables at rest. If you don't specify a value, the service uses an AWS-managed key. |

### ArtifactConfigInput

- Kind: structure
- A structure that contains the configuration for canary artifacts, including the encryption-at-rest settings for artifacts that the canary uploads to Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Encryption` | [S3EncryptionConfig](shapes-1.md#s3encryptionconfig) | no |  | A structure that contains the configuration of the encryption-at-rest settings for artifacts that the canary uploads to Amazon S3. Artifact encryption functionality is available only for canaries that use Synthetics runtime version syn-nodejs-puppeteer-3.3 or later. For more information, see [Encrypting canary artifacts](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_artifact_encryption.html) |

### ArtifactConfigOutput

- Kind: structure
- A structure that contains the configuration for canary artifacts, including the encryption-at-rest settings for artifacts that the canary uploads to Amazon S3.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Encryption` | [S3EncryptionConfig](shapes-1.md#s3encryptionconfig) | no |  | A structure that contains the configuration of encryption settings for canary artifacts that are stored in Amazon S3. |

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- The request was not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### BaseScreenshot

- Kind: structure
- A structure representing a screenshot that is used as a baseline during visual monitoring comparisons made by the canary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScreenshotName` | string | yes | length 1..1024 | The name of the screenshot. This is generated the first time the canary is run after the `UpdateCanary` operation that specified for this canary to perform visual monitoring. |
| `IgnoreCoordinates` | list<string> | no | length 0..20 | Coordinates that define the part of a screen to ignore during screenshot comparisons. To obtain the coordinates to use here, use the CloudWatch console to draw the boundaries on the screen. For more information, see [Editing or deleting a canary](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/synthetics_canaries_deletion.html) |

### BrowserConfig

- Kind: structure
- A structure that specifies the browser type to use for a canary run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BrowserType` | [BrowserType](shapes-1.md#browsertype) | no |  | The browser type associated with this browser configuration. |

### BrowserType

- Kind: enum

| Value | Description |
|---|---|
| `CHROME` |  |
| `FIREFOX` |  |

### Canary

- Kind: structure
- This structure contains all information about one canary in your account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique ID of this canary. |
| `Name` | string | no | length 1..255; pattern `^[0-9a-z_\-]+$` | The name of the canary. |
| `Code` | [CanaryCodeOutput](shapes-1.md#canarycodeoutput) | no |  |  |
| `ExecutionRoleArn` | string | no | length 1..2048; pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role used to run the canary. This role must include `lambda.amazonaws.com` as a principal in the trust policy. |
| `Schedule` | [CanaryScheduleOutput](shapes-1.md#canaryscheduleoutput) | no |  | A structure that contains information about how often the canary is to run, and when these runs are to stop. |
| `RunConfig` | [CanaryRunConfigOutput](shapes-1.md#canaryrunconfigoutput) | no |  |  |
| `SuccessRetentionPeriodInDays` | integer | no | range 1..1024 | The number of days to retain data about successful runs of this canary.<br>This setting affects the range of information returned by [GetCanaryRuns](https://docs.aws.amazon.com/AmazonSynthetics/latest/APIReference/API_GetCanaryRuns.html), as well as the range of information displayed in the Synthetics console. |
| `FailureRetentionPeriodInDays` | integer | no | range 1..1024 | The number of days to retain data about failed runs of this canary.<br>This setting affects the range of information returned by [GetCanaryRuns](https://docs.aws.amazon.com/AmazonSynthetics/latest/APIReference/API_GetCanaryRuns.html), as well as the range of information displayed in the Synthetics console. |
| `Status` | [CanaryStatus](shapes-1.md#canarystatus) | no |  | A structure that contains information about the canary's status. |
| `Timeline` | [CanaryTimeline](shapes-1.md#canarytimeline) | no |  | A structure that contains information about when the canary was created, modified, and most recently run. |
| `ArtifactS3Location` | string | no | length 1..1024 | The location in Amazon S3 where Synthetics stores artifacts from the runs of this canary. Artifacts include the log file, screenshots, and HAR files. |
| `EngineArn` | string | no | length 1..2048; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:[a-z]{2,4}(-[a-z]{2,4})?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The ARN of the Lambda function that is used as your canary's engine. For more information about Lambda ARN format, see [Resources and Conditions for Lambda Actions](https://docs.aws.amazon.com/lambda/latest/dg/lambda-api-permissions-ref.html). |
| `RuntimeVersion` | string | no | length 1..1024 | Specifies the runtime version to use for the canary. For more information about runtime versions, see [Canary Runtime Versions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries_Library.html). |
| `VpcConfig` | [VpcConfigOutput](shapes-1.md#vpcconfigoutput) | no |  |  |
| `VisualReference` | [VisualReferenceOutput](shapes-1.md#visualreferenceoutput) | no |  | If this canary performs visual monitoring by comparing screenshots, this structure contains the ID of the canary run to use as the baseline for screenshots, and the coordinates of any parts of the screen to ignore during the visual monitoring comparison. |
| `ProvisionedResourceCleanup` | [ProvisionedResourceCleanupSetting](shapes-1.md#provisionedresourcecleanupsetting) | no |  | Specifies whether to also delete the Lambda functions and layers used by this canary when the canary is deleted. If it is `AUTOMATIC`, the Lambda functions and layers will be deleted when the canary is deleted.<br>If the value of this parameter is `OFF`, then the value of the `DeleteLambda` parameter of the [DeleteCanary](https://docs.aws.amazon.com/AmazonSynthetics/latest/APIReference/API_DeleteCanary.html) operation determines whether the Lambda functions and layers will be deleted. |
| `BrowserConfigs` | list<[BrowserConfig](shapes-1.md#browserconfig)> | no | length 1..2 | A structure that specifies the browser type to use for a canary run. CloudWatch Synthetics supports running canaries on both `CHROME` and `FIREFOX` browsers.<br>Note:<br>If not specified, `browserConfigs` defaults to Chrome. |
| `EngineConfigs` | list<[EngineConfig](shapes-1.md#engineconfig)> | no |  | A list of engine configurations for the canary, one for each browser type that the canary is configured to run on.<br>All runtime versions `syn-nodejs-puppeteer-11.0` and above, and `syn-nodejs-playwright-3.0` and above, use `engineConfigs` only. You can no longer use `engineArn` in these versions.<br>Runtime versions older than `syn-nodejs-puppeteer-11.0` and `syn-nodejs-playwright-3.0` continue to support `engineArn` to ensure backward compatibility. |
| `VisualReferences` | list<[VisualReferenceOutput](shapes-1.md#visualreferenceoutput)> | no | length 1..2 | A list of visual reference configurations for the canary, one for each browser type that the canary is configured to run on. Visual references are used for visual monitoring comparisons.<br>`syn-nodejs-puppeteer-11.0` and above, and `syn-nodejs-playwright-3.0` and above, only supports `visualReferences`. `visualReference` field is not supported.<br>Versions older than `syn-nodejs-puppeteer-11.0` supports both `visualReference` and `visualReferences` for backward compatibility. It is recommended to use `visualReferences` for consistency and future compatibility. |
| `MultiLocationConfig` | [MultiLocationConfig](shapes-1.md#multilocationconfig) | no |  | If this canary is part of a multi-location configuration, this structure contains information about the canary's location type, primary location, and replicas. |
| `Tags` | map<string, string> | no | length 1..50 | The list of key-value pairs that are associated with the canary. |
| `ArtifactConfig` | [ArtifactConfigOutput](shapes-1.md#artifactconfigoutput) | no |  | A structure that contains the configuration for canary artifacts, including the encryption-at-rest settings for artifacts that the canary uploads to Amazon S3. |
| `KmsKeyArn` | string | no | length 1..2048; pattern `^arn:(aws[a-zA-Z-]*)?:kms:[a-z]{2,4}(-[a-z]{2,4})?-[a-z]+-\d{1}:\d{12}:key/[\w\-\/]+$` | The Amazon Resource Name (ARN) of the customer-managed AWS Key Management Service (AWS KMS) key used to encrypt the canary's AWS Lambda function environment variables at rest. If you don't specify a value, the service uses an AWS-managed key. |
| `DryRunConfig` | [DryRunConfigOutput](shapes-1.md#dryrunconfigoutput) | no |  | Returns the dry run configurations for a canary. |

### CanaryCodeInput

- Kind: structure
- Use this structure to input your script code for the canary. This structure contains the Lambda handler with the location where the canary should start running the script. If the script is stored in an Amazon S3 bucket, the bucket name, key, and version are also included. If the script was passed into the canary directly, the script code is contained in the value of `Zipfile`.<br>If you are uploading your canary scripts with an Amazon S3 bucket, your zip file should include your script in a certain folder structure.<br>- For Node.js canaries, the folder structure must be `nodejs/node_modules/myCanaryFilename.js` For more information, see [Packaging your Node.js canary files](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries_WritingCanary_Nodejs.html#CloudWatch_Synthetics_Canaries_package)<br>- For Python canaries, the folder structure must be `python/myCanaryFilename.py` or `python/myFolder/myCanaryFilename.py` For more information, see [Packaging your Python canary files](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries_WritingCanary_Python.html#CloudWatch_Synthetics_Canaries_WritingCanary_Python_package)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Bucket` | string | no | length 1..1024 | If your canary script is located in Amazon S3, specify the bucket name here. Do not include `s3://` as the start of the bucket name. |
| `S3Key` | string | no | length 1..1024 | The Amazon S3 key of your script. For more information, see [Working with Amazon S3 Objects](https://docs.aws.amazon.com/AmazonS3/latest/dev/UsingObjects.html). |
| `S3Version` | string | no | length 1..1024 | The Amazon S3 version ID of your script. |
| `ZipFile` | blob | no | length 1..10000000 | If you input your canary script directly into the canary instead of referring to an Amazon S3 location, the value of this parameter is the base64-encoded contents of the .zip file that contains the script. It must be smaller than 225 Kb.<br>For large canary scripts, we recommend that you use an Amazon S3 location instead of inputting it directly with this parameter. |
| `Handler` | string | no | length 0..128; pattern `^(([0-9a-zA-Z_-]+(\/\|\.))*[0-9A-Za-z_\\-]+(\.\|::)[A-Za-z_][A-Za-z0-9_]*)?$`; model default `""` | The entry point to use for the source code when running the canary. For canaries that use the `syn-python-selenium-1.0` runtime or a `syn-nodejs.puppeteer` runtime earlier than `syn-nodejs.puppeteer-3.4`, the handler must be specified as `fileName.handler`. For `syn-python-selenium-1.1`, `syn-nodejs.puppeteer-3.4`, and later runtimes, the handler can be specified as `fileName.functionName`, or you can specify a folder where canary scripts reside as `folder/fileName.functionName`.<br>This field is required when you don't specify `BlueprintTypes` and is not allowed when you specify `BlueprintTypes`. |
| `BlueprintTypes` | list<string> | no | length 0..1 | `BlueprintTypes` is a list of templates that enable simplified canary creation. You can create canaries for common monitoring scenarios by providing only a JSON configuration file instead of writing custom scripts. The only supported value is `multi-checks`.<br>Multi-checks monitors HTTP/DNS/SSL/TCP endpoints with built-in authentication schemes (Basic, API Key, OAuth, SigV4) and assertion capabilities. When you specify `BlueprintTypes`, the `Handler` field cannot be specified since the blueprint provides a pre-defined entry point.<br>`BlueprintTypes` is supported only on canaries for syn-nodejs-3.0 runtime or later. |
| `Dependencies` | list<[Dependency](shapes-1.md#dependency)> | no | length 0..1 | A list of dependencies that should be used for running this canary. Specify the dependencies as a key-value pair, where the key is the type of dependency and the value is the dependency reference. |

### CanaryCodeOutput

- Kind: structure
- This structure contains information about the canary's Lambda handler and where its code is stored by CloudWatch Synthetics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceLocationArn` | string | no | length 1..1024 | The ARN of the Lambda layer where Synthetics stores the canary script code. |
| `Handler` | string | no | length 1..1024 | The entry point to use for the source code when running the canary.<br>This field is required when you don't specify `BlueprintTypes` and is not allowed when you specify `BlueprintTypes`. |
| `BlueprintTypes` | list<string> | no | length 0..1 | `BlueprintTypes` is a list of templates that enable simplified canary creation. You can create canaries for common monitoring scenarios by providing only a JSON configuration file instead of writing custom scripts. The only supported value is `multi-checks`.<br>Multi-checks monitors HTTP/DNS/SSL/TCP endpoints with built-in authentication schemes (Basic, API Key, OAuth, SigV4) and assertion capabilities. When you specify `BlueprintTypes`, the `Handler` field cannot be specified since the blueprint provides a pre-defined entry point.<br>`BlueprintTypes` is supported only on canaries for syn-nodejs-3.0 runtime or later. |
| `Dependencies` | list<[Dependency](shapes-1.md#dependency)> | no | length 0..1 | A list of dependencies that are used for running this canary. The dependencies are specified as a key-value pair, where the key is the type of dependency and the value is the dependency reference. |

### CanaryDryRunConfigOutput

- Kind: structure
- Returns the dry run configurations set for a canary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRunId` | string | no | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The DryRunId associated with an existing canary’s dry run. You can use this DryRunId to retrieve information about the dry run. |

### CanaryLastRun

- Kind: structure
- This structure contains information about the most recent run of a single canary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CanaryName` | string | no | length 1..255; pattern `^[0-9a-z_\-]+$` | The name of the canary. |
| `LastRun` | [CanaryRun](shapes-1.md#canaryrun) | no |  | The results from this canary's most recent run. |

### CanaryRun

- Kind: structure
- This structure contains the details about one run of one canary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A unique ID that identifies this canary run. |
| `ScheduledRunId` | string | no | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The ID of the scheduled canary run. |
| `RetryAttempt` | integer | no | range 1..2 | The count in number of the retry attempt. |
| `Name` | string | no | length 1..255; pattern `^[0-9a-z_\-]+$` | The name of the canary. |
| `Status` | [CanaryRunStatus](shapes-1.md#canaryrunstatus) | no |  | The status of this run. |
| `Timeline` | [CanaryRunTimeline](shapes-1.md#canaryruntimeline) | no |  | A structure that contains the start and end times of this run. |
| `ArtifactS3Location` | string | no | length 1..1024 | The location where the canary stored artifacts from the run. Artifacts include the log file, screenshots, and HAR files. |
| `DryRunConfig` | [CanaryDryRunConfigOutput](shapes-1.md#canarydryrunconfigoutput) | no |  | Returns the dry run configurations for a canary. |
| `BrowserType` | [BrowserType](shapes-1.md#browsertype) | no |  | The browser type associated with this canary run. |
| `Location` | string | no | length 1..20; pattern `^[a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-{0,1}[0-9]{0,1}$` | The Amazon Web Services Region where this canary run was executed. |

### CanaryRunConfigInput

- Kind: structure
- A structure that contains input information for a canary run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimeoutInSeconds` | integer | no | range 3..840 | How long the canary is allowed to run before it must stop. You can't set this time to be longer than the frequency of the runs of this canary.<br>If you omit this field, the frequency of the canary is used as this value, up to a maximum of 14 minutes. |
| `MemoryInMB` | integer | no | range 960..3008 | The maximum amount of memory available to the canary while it is running, in MB. This value must be a multiple of 64. |
| `ActiveTracing` | boolean | no |  | Specifies whether this canary is to use active X-Ray tracing when it runs. Active tracing enables this canary run to be displayed in the ServiceLens and X-Ray service maps even if the canary does not hit an endpoint that has X-Ray tracing enabled. Using X-Ray tracing incurs charges. For more information, see [Canaries and X-Ray tracing](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries_tracing.html).<br>You can enable active tracing only for canaries that use version `syn-nodejs-2.0` or later for their canary runtime. |
| `EnvironmentVariables` | map<string, string> | no |  | Specifies the keys and values to use for any environment variables used in the canary script. Use the following format:<br>{ "key1" : "value1", "key2" : "value2", ...}<br>Keys must start with a letter and be at least two characters. The total size of your environment variables cannot exceed 4 KB. You can't specify any Lambda reserved environment variables as the keys for your environment variables. For more information about reserved keys, see [Runtime environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html#configuration-envvars-runtime).<br>Important:<br>Environment variable keys and values are encrypted at rest using Amazon Web Services owned KMS keys. However, the environment variables are not encrypted on the client side. Do not store sensitive information in them. |
| `EphemeralStorage` | integer | no | range 1024..10240 | Specifies the amount of ephemeral storage (in MB) to allocate for the canary run during execution. This temporary storage is used for storing canary run artifacts (which are uploaded to an Amazon S3 bucket at the end of the run), and any canary browser operations. This temporary storage is cleared after the run is completed. Default storage value is 1024 MB. |

### CanaryRunConfigOutput

- Kind: structure
- A structure that contains information about a canary run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimeoutInSeconds` | integer | no | range 3..840 | How long the canary is allowed to run before it must stop. |
| `MemoryInMB` | integer | no | range 960..3008 | The maximum amount of memory available to the canary while it is running, in MB. This value must be a multiple of 64. |
| `ActiveTracing` | boolean | no |  | Displays whether this canary run used active X-Ray tracing. |
| `EphemeralStorage` | integer | no | range 1024..10240 | Specifies the amount of ephemeral storage (in MB) to allocate for the canary run during execution. This temporary storage is used for storing canary run artifacts (which are uploaded to an Amazon S3 bucket at the end of the run), and any canary browser operations. This temporary storage is cleared after the run is completed. Default storage value is 1024 MB. |

### CanaryRunState

- Kind: enum

| Value | Description |
|---|---|
| `RUNNING` |  |
| `PASSED` |  |
| `FAILED` |  |

### CanaryRunStateReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `CANARY_FAILURE` |  |
| `EXECUTION_FAILURE` |  |

### CanaryRunStatus

- Kind: structure
- This structure contains the status information about a canary run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [CanaryRunState](shapes-1.md#canaryrunstate) | no |  | The current state of the run. |
| `StateReason` | string | no | length 1..1024 | If run of the canary failed, this field contains the reason for the error. |
| `StateReasonCode` | [CanaryRunStateReasonCode](shapes-1.md#canaryrunstatereasoncode) | no |  | If this value is `CANARY_FAILURE`, either the canary script failed or Synthetics ran into a fatal error when running the canary. For example, a canary timeout misconfiguration setting can cause the canary to timeout before Synthetics can evaluate its status.<br>If this value is `EXECUTION_FAILURE`, a non-critical failure occurred such as failing to save generated debug artifacts (for example, screenshots or har files).<br>If both types of failures occurred, the `CANARY_FAILURE` takes precedence. To understand the exact error, use the [StateReason](https://docs.aws.amazon.com/AmazonSynthetics/latest/APIReference/API_CanaryRunStatus.html) API. |
| `TestResult` | [CanaryRunTestResult](shapes-1.md#canaryruntestresult) | no |  | Specifies the status of canary script for this run. When Synthetics tries to determine the status but fails, the result is marked as `UNKNOWN`. For the overall status of canary run, see [State](https://docs.aws.amazon.com/AmazonSynthetics/latest/APIReference/API_CanaryRunStatus.html). |

### CanaryRunTestResult

- Kind: enum

| Value | Description |
|---|---|
| `PASSED` |  |
| `FAILED` |  |
| `UNKNOWN` |  |

### CanaryRunTimeline

- Kind: structure
- This structure contains the start and end times of a single canary run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Started` | timestamp | no |  | The start time of the run. |
| `Completed` | timestamp | no |  | The end time of the run. |
| `MetricTimestampForRunAndRetries` | timestamp | no |  | The time at which the metrics will be generated for this run or retries. |

### CanaryScheduleInput

- Kind: structure
- This structure specifies how often a canary is to make runs and the date and time when it should stop making runs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Expression` | string | yes | length 1..1024 | A `rate` expression or a `cron` expression that defines how often the canary is to run.<br>For a rate expression, The syntax is `rate(number unit)`. unit can be `minute`, `minutes`, or `hour`.<br>For example, `rate(1 minute)` runs the canary once a minute, `rate(10 minutes)` runs it once every 10 minutes, and `rate(1 hour)` runs it once every hour. You can specify a frequency between `rate(1 minute)` and `rate(1 hour)`.<br>Specifying `rate(0 minute)` or `rate(0 hour)` is a special value that causes the canary to run only once when it is started.<br>Use `cron(expression)` to specify a cron expression. You can't schedule a canary to wait for more than a year before running. For information about the syntax for cron expressions, see [Scheduling canary runs using cron](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries_cron.html). |
| `DurationInSeconds` | long | no | range 0..31622400 | How long, in seconds, for the canary to continue making regular runs according to the schedule in the `Expression` value. If you specify 0, the canary continues making runs until you stop it. If you omit this field, the default of 0 is used. |
| `RetryConfig` | [RetryConfigInput](shapes-1.md#retryconfiginput) | no |  | A structure that contains the retry configuration for a canary |

### CanaryScheduleOutput

- Kind: structure
- How long, in seconds, for the canary to continue making regular runs according to the schedule in the `Expression` value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Expression` | string | no | length 1..1024 | A `rate` expression or a `cron` expression that defines how often the canary is to run.<br>For a rate expression, The syntax is `rate(number unit)`. unit can be `minute`, `minutes`, or `hour`.<br>For example, `rate(1 minute)` runs the canary once a minute, `rate(10 minutes)` runs it once every 10 minutes, and `rate(1 hour)` runs it once every hour. You can specify a frequency between `rate(1 minute)` and `rate(1 hour)`.<br>Specifying `rate(0 minute)` or `rate(0 hour)` is a special value that causes the canary to run only once when it is started.<br>Use `cron(expression)` to specify a cron expression. For information about the syntax for cron expressions, see [Scheduling canary runs using cron](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries_cron.html). |
| `DurationInSeconds` | long | no | range 0..31622400 | How long, in seconds, for the canary to continue making regular runs after it was created. The runs are performed according to the schedule in the `Expression` value. |
| `RetryConfig` | [RetryConfigOutput](shapes-1.md#retryconfigoutput) | no |  | A structure that contains the retry configuration for a canary |

### CanaryState

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `READY` |  |
| `STARTING` |  |
| `RUNNING` |  |
| `UPDATING` |  |
| `STOPPING` |  |
| `STOPPED` |  |
| `ERROR` |  |
| `DELETING` |  |

### CanaryStateReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `INVALID_PERMISSIONS` |  |
| `CREATE_PENDING` |  |
| `CREATE_IN_PROGRESS` |  |
| `CREATE_FAILED` |  |
| `UPDATE_PENDING` |  |
| `UPDATE_IN_PROGRESS` |  |
| `UPDATE_COMPLETE` |  |
| `ROLLBACK_COMPLETE` |  |
| `ROLLBACK_FAILED` |  |
| `DELETE_IN_PROGRESS` |  |
| `DELETE_FAILED` |  |
| `SYNC_DELETE_IN_PROGRESS` |  |

### CanaryStatus

- Kind: structure
- A structure that contains the current state of the canary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [CanaryState](shapes-1.md#canarystate) | no |  | The current state of the canary. |
| `StateReason` | string | no | length 1..1024 | If the canary creation or update failed, this field provides details on the failure. |
| `StateReasonCode` | [CanaryStateReasonCode](shapes-1.md#canarystatereasoncode) | no |  | If the canary creation or update failed, this field displays the reason code. |

### CanaryTimeline

- Kind: structure
- This structure contains information about when the canary was created and modified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Created` | timestamp | no |  | The date and time the canary was created. |
| `LastModified` | timestamp | no |  | The date and time the canary was most recently modified. |
| `LastStarted` | timestamp | no |  | The date and time that the canary's most recent run started. |
| `LastStopped` | timestamp | no |  | The date and time that the canary's most recent run ended. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- A conflicting operation is already in progress.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Dependency

- Kind: structure
- A structure that contains information about a dependency for a canary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [DependencyType](shapes-1.md#dependencytype) | no |  | The type of dependency. Valid value is `LambdaLayer`. |
| `Reference` | string | yes | length 1..1024 | The dependency reference. For Lambda layers, this is the ARN of the Lambda layer. For more information about Lambda ARN format, see [Lambda](https://docs.aws.amazon.com/lambda/latest/api/API_Layer.html). |

### DependencyType

- Kind: enum

| Value | Description |
|---|---|
| `LambdaLayer` |  |

### DryRunConfigOutput

- Kind: structure
- Returns the dry run configurations set for a canary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRunId` | string | no | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The DryRunId associated with an existing canary’s dry run. You can use this DryRunId to retrieve information about the dry run. |
| `LastDryRunExecutionStatus` | string | no | length 1..1024 | Returns the last execution status for a canary's dry run. |

### EncryptionMode

- Kind: enum

| Value | Description |
|---|---|
| `SSE_S3` |  |
| `SSE_KMS` |  |

### EngineConfig

- Kind: structure
- A structure of engine configurations for the canary, one for each browser type that the canary is configured to run on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EngineArn` | string | no | length 1..2048; pattern `^arn:(aws[a-zA-Z-]*)?:lambda:[a-z]{2,4}(-[a-z]{2,4})?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | Each engine configuration contains the ARN of the Lambda function that is used as the canary's engine for a specific browser type. |
| `BrowserType` | [BrowserType](shapes-1.md#browsertype) | no |  | The browser type associated with this engine configuration. |

### Group

- Kind: structure
- This structure contains information about one group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..1024 | The unique ID of the group. |
| `Name` | string | no | length 1..64 | The name of the group. |
| `Arn` | string | no | length 1..128; pattern `^arn:(aws[a-zA-Z-]*)?:synthetics:[a-z]{2,4}(-[a-z]{2,4})?-[a-z]+-\d{1}:\d{12}:group:[0-9a-z]+$` | The ARN of the group. |
| `Tags` | map<string, string> | no | length 1..50 | The list of key-value pairs that are associated with the canary. |
| `CreatedTime` | timestamp | no |  | The date and time that the group was created. |
| `LastModifiedTime` | timestamp | no |  | The date and time that the group was most recently updated. |

### GroupSummary

- Kind: structure
- A structure containing some information about a group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..1024 | The unique ID of the group. |
| `Name` | string | no | length 1..64 | The name of the group. |
| `Arn` | string | no | length 1..128; pattern `^arn:(aws[a-zA-Z-]*)?:synthetics:[a-z]{2,4}(-[a-z]{2,4})?-[a-z]+-\d{1}:\d{12}:group:[0-9a-z]+$` | The ARN of the group. |

### InternalFailureException

- Kind: structure (error, server, HTTP 500)
- An internal failure occurred. Try the operation again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An unknown internal error occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### LocationType

- Kind: enum

| Value | Description |
|---|---|
| `Primary` |  |
| `Replica` |  |

### MultiLocationConfig

- Kind: structure
- A structure that contains information about the multi-location configuration of a canary, including whether it is a primary or replica, the primary location, and the list of replicas.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocationType` | [LocationType](shapes-1.md#locationtype) | no |  | Indicates whether this canary is the `Primary` or a `Replica` in the multi-location configuration. |
| `PrimaryLocation` | string | no | length 1..20; pattern `^[a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-{0,1}[0-9]{0,1}$` | The Amazon Web Services Region where the primary canary is located. |
| `Replicas` | list<[Replica](shapes-1.md#replica)> | no | length 1..50 | A list of replicas for this canary. This field is present only for the primary location canary. |
| `ReplicationState` | [ReplicationState](shapes-1.md#replicationstate) | no |  | The overall replication state of the canary across all replica locations. This field is present only for the primary location canary. Valid values are `InProgress`, `InSync`, and `Inconsistent`. |

### NotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ProvisionedResourceCleanupSetting

- Kind: enum

| Value | Description |
|---|---|
| `AUTOMATIC` |  |
| `OFF` |  |

### Replica

- Kind: structure
- A structure that contains information about a canary replica in a specific location.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Location` | string | no | length 1..20; pattern `^[a-z]{2}-((iso[a-z]{0,1}-)\|(gov-)){0,1}[a-z]+-{0,1}[0-9]{0,1}$` | The Amazon Web Services Region where this replica is located. |
| `ReplicationStatus` | [ReplicationStatus](shapes-1.md#replicationstatus) | no |  | A structure that contains information about the replication status of this replica. |
| `CanaryState` | [CanaryState](shapes-1.md#canarystate) | no |  | The current state of the canary in this replica location. |
| `LastModified` | timestamp | no |  | The date and time that the replica was last modified. |
| `VpcConfig` | [VpcConfigOutput](shapes-1.md#vpcconfigoutput) | no |  | The VPC configuration for the canary replica in this location. |

### ReplicationState

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `InSync` |  |
| `Inconsistent` |  |

### ReplicationStatus

- Kind: structure
- A structure that contains information about the replication status of a canary replica.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `State` | [ReplicationState](shapes-1.md#replicationstate) | no |  | The replication state of the replica. Valid values are `InProgress`, `InSync`, and `Inconsistent`. |
| `StateReason` | string | no | length 1..1024 | A description that provides more detail about the current replication state. |
| `StateReasonCode` | string | no | length 1..1024 | A code that provides more detail about the current replication state. |

### RequestEntityTooLargeException

- Kind: structure (error, client, HTTP 413)
- One of the input resources is larger than is allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- One of the specified resources was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceToTag

- Kind: enum

| Value | Description |
|---|---|
| `lambda-function` |  |

### RetryConfigInput

- Kind: structure
- This structure contains information about the canary's retry configuration.<br>Note:<br>The default account level concurrent execution limit from Lambda is 1000. When you have more than 1000 canaries, it's possible there are more than 1000 Lambda invocations due to retries and the console might hang. For more information on the Lambda execution limit, see [Understanding Lambda function scaling](https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.html#:~:text=As%20your%20functions%20receive%20more,functions%20in%20an%20AWS%20Region).<br>Note:<br>For canary with `MaxRetries = 2`, you need to set the `CanaryRunConfigInput.TimeoutInSeconds` to less than 600 seconds to avoid validation errors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxRetries` | integer | yes | range 0..2 | The maximum number of retries. The value must be less than or equal to 2. |

### RetryConfigOutput

- Kind: structure
- This structure contains information about the canary's retry configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxRetries` | integer | no | range 0..2 | The maximum number of retries. The value must be less than or equal to 2. |

### RunType

- Kind: enum

| Value | Description |
|---|---|
| `CANARY_RUN` |  |
| `DRY_RUN` |  |

### RuntimeVersion

- Kind: structure
- This structure contains information about one canary runtime version. For more information about runtime versions, see [Canary Runtime Versions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries_Library.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VersionName` | string | no | length 1..1024 | The name of the runtime version. For a list of valid runtime versions, see [Canary Runtime Versions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries_Library.html). |
| `Description` | string | no | length 1..1024 | A description of the runtime version, created by Amazon. |
| `ReleaseDate` | timestamp | no |  | The date that the runtime version was released. |
| `DeprecationDate` | timestamp | no |  | If this runtime version is deprecated, this value is the date of deprecation. |

### S3EncryptionConfig

- Kind: structure
- A structure that contains the configuration of encryption-at-rest settings for canary artifacts that the canary uploads to Amazon S3.<br>For more information, see [Encrypting canary artifacts](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_artifact_encryption.html)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EncryptionMode` | [EncryptionMode](shapes-1.md#encryptionmode) | no |  | The encryption method to use for artifacts created by this canary. Specify `SSE_S3` to use server-side encryption (SSE) with an Amazon S3-managed key. Specify `SSE-KMS` to use server-side encryption with a customer-managed KMS key.<br>If you omit this parameter, an Amazon Web Services-managed KMS key is used. |
| `KmsKeyArn` | string | no | length 1..2048; pattern `^arn:(aws[a-zA-Z-]*)?:kms:[a-z]{2,4}(-[a-z]{2,4})?-[a-z]+-\d{1}:\d{12}:key/[\w\-\/]+$` | The ARN of the customer-managed KMS key to use, if you specify `SSE-KMS` for `EncryptionMode` |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request exceeded a service quota value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TooManyRequestsException

- Kind: structure (error, client, HTTP 429)
- There were too many simultaneous requests. Try the operation again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- A parameter could not be validated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### VisualReferenceInput

- Kind: structure
- An object that specifies what screenshots to use as a baseline for visual monitoring by this canary. It can optionally also specify parts of the screenshots to ignore during the visual monitoring comparison.<br>Visual monitoring is supported only on canaries running the syn-puppeteer-node-3.2 runtime or later. For more information, see [Visual monitoring](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Library_SyntheticsLogger_VisualTesting.html) and [Visual monitoring blueprint](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries_Blueprints_VisualTesting.html)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaseScreenshots` | list<[BaseScreenshot](shapes-1.md#basescreenshot)> | no |  | An array of screenshots that will be used as the baseline for visual monitoring in future runs of this canary. If there is a screenshot that you don't want to be used for visual monitoring, remove it from this array. |
| `BaseCanaryRunId` | string | yes | length 1..1024 | Specifies which canary run to use the screenshots from as the baseline for future visual monitoring with this canary. Valid values are `nextrun` to use the screenshots from the next run after this update is made, `lastrun` to use the screenshots from the most recent run before this update was made, or the value of `Id` in the [CanaryRun](https://docs.aws.amazon.com/AmazonSynthetics/latest/APIReference/API_CanaryRun.html) from a run of this a canary in the past 31 days. If you specify the `Id` of a canary run older than 31 days, the operation returns a 400 validation exception error.. |
| `BrowserType` | [BrowserType](shapes-1.md#browsertype) | no |  | The browser type associated with this visual reference. |

### VisualReferenceOutput

- Kind: structure
- If this canary performs visual monitoring by comparing screenshots, this structure contains the ID of the canary run that is used as the baseline for screenshots, and the coordinates of any parts of those screenshots that are ignored during visual monitoring comparison.<br>Visual monitoring is supported only on canaries running the syn-puppeteer-node-3.2 runtime or later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaseScreenshots` | list<[BaseScreenshot](shapes-1.md#basescreenshot)> | no |  | An array of screenshots that are used as the baseline for comparisons during visual monitoring. |
| `BaseCanaryRunId` | string | no | length 1..1024 | The ID of the canary run that produced the baseline screenshots that are used for visual monitoring comparisons by this canary. |
| `BrowserType` | [BrowserType](shapes-1.md#browsertype) | no |  | The browser type associated with this visual reference. |

### VpcConfigInput

- Kind: structure
- If this canary is to test an endpoint in a VPC, this structure contains information about the subnets and security groups of the VPC endpoint. For more information, see [Running a Canary in a VPC](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries_VPC.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetIds` | list<string> | no | length 0..16 | The IDs of the subnets where this canary is to run. |
| `SecurityGroupIds` | list<string> | no | length 0..5 | The IDs of the security groups for this canary. |
| `Ipv6AllowedForDualStack` | boolean | no |  | Set this to `true` to allow outbound IPv6 traffic on VPC canaries that are connected to dual-stack subnets. The default is `false` |

### VpcConfigOutput

- Kind: structure
- If this canary is to test an endpoint in a VPC, this structure contains information about the subnets and security groups of the VPC endpoint. For more information, see [Running a Canary in a VPC](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries_VPC.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcId` | string | no |  | The IDs of the VPC where this canary is to run. |
| `SubnetIds` | list<string> | no | length 0..16 | The IDs of the subnets where this canary is to run. |
| `SecurityGroupIds` | list<string> | no | length 0..5 | The IDs of the security groups for this canary. |
| `Ipv6AllowedForDualStack` | boolean | no |  | Indicates whether this canary allows outbound IPv6 traffic if it is connected to dual-stack subnets. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/synthetics/service/2017-10-11/synthetics-2017-10-11.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
