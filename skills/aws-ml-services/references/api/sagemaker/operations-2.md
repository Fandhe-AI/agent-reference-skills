---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json
---

# Amazon SageMaker Service operations (sagemaker) (part 2/9)

## Signature / Usage

Operations of `sagemaker` (sdkId `SageMaker`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateJob`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: SageMaker.CreateJob
```

## Options / Props

### `CreateJob`

- Creates a model customization job in Amazon SageMaker. A job runs a workload based on the job category and configuration you provide. You specify the job category, a schema-versioned configuration document, and an IAM role that grants Amazon SageMaker permission to access resources on your behalf.<br>Specify one of the following job categories, which determines the type of workload that the job runs:<br>AgentRFT<br>Fine-tune a model using multi-turn reinforcement learning with reward signals.<br>AgentRFTEvaluation<br>Evaluate a fine-tuned or base model by running multi-turn rollouts against a held-out prompt dataset. This category computes metrics such as pass@k and mean reward.<br>DataQualityEvaluation<br>Evaluate the quality of a generated or bring-your-own dataset using quality metrics or your own specification.<br>DataTransformation<br>Transform datasets into the format you need, for example for model customization.<br>GapAnalysis<br>Run a gap analysis job. Analyze completed model evaluation results against your evaluation criteria to find the records that fail and categorize the failures behind model underperformance in your domain.<br>GenAIEvaluation<br>Evaluate models against evaluation criteria, such as large language model (LLM)-as-a-judge evaluators, or score your own pre-generated responses. Use this category to check response quality before you deploy.<br>SyntheticDataGeneration<br>Generate synthetic training and testing datasets from your context data and specifications.<br>Before creating a job, call `ListJobSchemaVersions` and `DescribeJobSchemaVersion` to retrieve the configuration schema for your job category. The `JobConfigDocument` must conform to the schema specified by `JobConfigSchemaVersion`.<br>The following operations are related to `CreateJob`:<br>- `DescribeJob`<br>- `ListJobs`<br>- `StopJob`<br>- `DeleteJob`<br>- `ListJobSchemaVersions`<br>- `DescribeJobSchemaVersion`
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateJob`
- CLI: `aws sagemaker create-job`
- boto3: `create_job` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateJob`, `sagemaker:ImportHubContent`, `sagemaker:UpdateHubContent`, `iam:PassRole`

Request (`CreateJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the job. The name must be unique within your account and Amazon Web Services Region. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role that Amazon SageMaker assumes to perform the job. The role must have the necessary permissions to access the resources required by the job configuration. |
| `JobCategory` | [JobCategory](shapes-5.md#jobcategory) | yes |  | The category of the job. The category determines the type of workload that the job runs. |
| `JobConfigSchemaVersion` | string | yes | length 5..16; pattern `^\d+\.\d+\.\d+$` | The version of the configuration schema to use for the job configuration document. Use `ListJobSchemaVersions` to get available schema versions for a job category. |
| `JobConfigDocument` | string | yes | length 1..262144 | The JSON configuration document for the job. The document must conform to the schema specified by `JobConfigSchemaVersion`. Use `DescribeJobSchemaVersion` to retrieve the schema for validation. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | An array of key-value pairs to apply to the job as tags. For more information, see [Tagging Amazon Web Services Resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html). |

Response (`CreateJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobArn` | string | length 0..256; pattern `^arn:(aws[a-z\-]*):sagemaker:[a-z0-9\-]+:[0-9]{12}:job/[a-zA-Z0-9]+/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the job. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `CreateLabelingJob`

- Creates a job that uses workers to label the data objects in your input dataset. You can use the labeled data to train machine learning models.<br>You can select your workforce from one of three providers:<br>- A private workforce that you create. It can include employees, contractors, and outside experts. Use a private workforce when want the data to stay within your organization or when a specific set of skills is required.<br>- One or more vendors that you select from the Amazon Web Services Marketplace. Vendors provide expertise in specific areas.<br>- The Amazon Mechanical Turk workforce. This is the largest workforce, but it should only be used for public data or data that has been stripped of any personally identifiable information.<br>You can also use automated data labeling to reduce the number of data objects that need to be labeled by a human. Automated data labeling uses active learning to determine if a data object can be labeled by machine or if it needs to be sent to a human worker. For more information, see [Using Automated Data Labeling](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-automated-labeling.html).<br>The data objects to be labeled are contained in an Amazon S3 bucket. You create a manifest file that describes the location of each object. For more information, see [Using Input and Output Data](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-data.html).<br>The output can be used as the manifest file for another labeling job or as training data for your machine learning models.<br>You can use this operation to create a static labeling job or a streaming labeling job. A static labeling job stops if all data objects in the input manifest file identified in `ManifestS3Uri` have been labeled. A streaming labeling job runs perpetually until it is manually stopped, or remains idle for 10 days. You can send new data objects to an active (`InProgress`) streaming labeling job in real time. To learn how to create a static labeling job, see [Create a Labeling Job (API)](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-create-labeling-job-api.html) in the Amazon SageMaker Developer Guide. To learn how to create a streaming labeling job, see [Create a Streaming Labeling Job](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-streaming-create-job.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateLabelingJob`
- CLI: `aws sagemaker create-labeling-job`
- boto3: `create_labeling_job` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateLabelingJob`, `iam:PassRole`

Request (`CreateLabelingJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LabelingJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the labeling job. This name is used to identify the job in a list of labeling jobs. Labeling job names must be unique within an Amazon Web Services account and region. `LabelingJobName` is not case sensitive. For example, Example-job and example-job are considered the same labeling job name by Ground Truth. |
| `LabelAttributeName` | string | yes | length 1..127; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,126}$` | The attribute name to use for the label in the output manifest file. This is the key for the key/value pair formed with the label that a worker assigns to the object. The `LabelAttributeName` must meet the following requirements.<br>- The name can't end with "-metadata".<br>- If you are using one of the [built-in task types](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-task-types.html) or one of the following, the attribute name must end with "-ref".<br>- Image semantic segmentation (`SemanticSegmentation)` and adjustment (`AdjustmentSemanticSegmentation`) labeling jobs for this task type. One exception is that verification (`VerificationSemanticSegmentation`) must not end with -"ref".<br>- Video frame object detection (`VideoObjectDetection`), and adjustment and verification (`AdjustmentVideoObjectDetection`) labeling jobs for this task type.<br>- Video frame object tracking (`VideoObjectTracking`), and adjustment and verification (`AdjustmentVideoObjectTracking`) labeling jobs for this task type.<br>- 3D point cloud semantic segmentation (`3DPointCloudSemanticSegmentation`), and adjustment and verification (`Adjustment3DPointCloudSemanticSegmentation`) labeling jobs for this task type.<br>- 3D point cloud object tracking (`3DPointCloudObjectTracking`), and adjustment and verification (`Adjustment3DPointCloudObjectTracking`) labeling jobs for this task type.<br>Important:<br>If you are creating an adjustment or verification labeling job, you must use a different `LabelAttributeName` than the one used in the original labeling job. The original labeling job is the Ground Truth labeling job that produced the labels that you want verified or adjusted. To learn more about adjustment and verification labeling jobs, see [Verify and Adjust Labels](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-verification-data.html). |
| `InputConfig` | [LabelingJobInputConfig](shapes-5.md#labelingjobinputconfig) | yes |  | Input data for the labeling job, such as the Amazon S3 location of the data objects and the location of the manifest file that describes the data objects.<br>You must specify at least one of the following: `S3DataSource` or `SnsDataSource`.<br>- Use `SnsDataSource` to specify an SNS input topic for a streaming labeling job. If you do not specify and SNS input topic ARN, Ground Truth will create a one-time labeling job that stops after all data objects in the input manifest file have been labeled.<br>- Use `S3DataSource` to specify an input manifest file for both streaming and one-time labeling jobs. Adding an `S3DataSource` is optional if you use `SnsDataSource` to create a streaming labeling job.<br>If you use the Amazon Mechanical Turk workforce, your input data should not include confidential information, personal information or protected health information. Use `ContentClassifiers` to specify that your data is free of personally identifiable information and adult content. |
| `OutputConfig` | [LabelingJobOutputConfig](shapes-5.md#labelingjoboutputconfig) | yes |  | The location of the output data and the Amazon Web Services Key Management Service key ID for the key used to encrypt the output data, if any. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Number (ARN) that Amazon SageMaker assumes to perform tasks on your behalf during data labeling. You must grant this role the necessary permissions so that Amazon SageMaker can successfully complete data labeling. |
| `LabelCategoryConfigS3Uri` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The S3 URI of the file, referred to as a label category configuration file, that defines the categories used to label the data objects.<br>For 3D point cloud and video frame task types, you can add label category attributes and frame attributes to your label category configuration file. To learn how, see [Create a Labeling Category Configuration File for 3D Point Cloud Labeling Jobs](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-point-cloud-label-category-config.html).<br>For named entity recognition jobs, in addition to `"labels"`, you must provide worker instructions in the label category configuration file using the `"instructions"` parameter: `"instructions": {"shortInstruction":"<h1>Add header</h1><p>Add Instructions</p>", "fullInstruction":"<p>Add additional instructions.</p>"}`. For details and an example, see [Create a Named Entity Recognition Labeling Job (API)](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-named-entity-recg.html#sms-creating-ner-api).<br>For all other [built-in task types](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-task-types.html) and [custom tasks](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-custom-templates.html), your label category configuration file must be a JSON file in the following format. Identify the labels you want to use by replacing `label_1`, `label_2`,`...`,`label_n` with your label categories.<br>`{`<br>`"document-version": "2018-11-28",`<br>`"labels": [{"label": "label_1"},{"label": "label_2"},...{"label": "label_n"}]`<br>`}`<br>Note the following about the label category configuration file:<br>- For image classification and text classification (single and multi-label) you must specify at least two label categories. For all other task types, the minimum number of label categories required is one.<br>- Each label category must be unique, you cannot specify duplicate label categories.<br>- If you create a 3D point cloud or video frame adjustment or verification labeling job, you must include `auditLabelAttributeName` in the label category configuration. Use this parameter to enter the [`LabelAttributeName`](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateLabelingJob.html#sagemaker-CreateLabelingJob-request-LabelAttributeName) of the labeling job you want to adjust or verify annotations of. |
| `StoppingConditions` | [LabelingJobStoppingConditions](shapes-5.md#labelingjobstoppingconditions) | no |  | A set of conditions for stopping the labeling job. If any of the conditions are met, the job is automatically stopped. You can use these conditions to control the cost of data labeling. |
| `LabelingJobAlgorithmsConfig` | [LabelingJobAlgorithmsConfig](shapes-12.md#labelingjobalgorithmsconfig) | no |  | Configures the information required to perform automated data labeling. |
| `HumanTaskConfig` | [HumanTaskConfig](shapes-11.md#humantaskconfig) | yes |  | Configures the labeling task and how it is presented to workers; including, but not limited to price, keywords, and batch size (task count). |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | An array of key/value pairs. For more information, see [Using Cost Allocation Tags](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html#allocation-what) in the Amazon Web Services Billing and Cost Management User Guide. |

Response (`CreateLabelingJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LabelingJobArn` | string | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:labeling-job/` | The Amazon Resource Name (ARN) of the labeling job. You use this ARN to identify the labeling job. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateLeaderboard`

- Creates a leaderboard. A leaderboard ranks candidates, such as your models, by the evaluation metrics that you add to it with `AddCandidate`.<br>The leaderboard name must be unique in your account in the current Region. If a leaderboard with the same name already exists, `CreateLeaderboard` returns a `ResourceAlreadyExists` error.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateLeaderboard`
- CLI: `aws sagemaker create-leaderboard`
- boto3: `create_leaderboard` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateLeaderboard`

Request (`CreateLeaderboardRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the leaderboard. The name must be unique in your account in the current Region. |
| `Type` | [LeaderboardType](shapes-5.md#leaderboardtype) | yes |  | The type of the leaderboard. The type determines what kind of candidates the leaderboard ranks. |
| `Description` | string | no | length ..1024; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | A description of the leaderboard. |
| `RequiredMetrics` | list<[LeaderboardRequiredMetric](shapes-5.md#leaderboardrequiredmetric)> | no | length 1..100 | The metrics that you expect each candidate on the leaderboard to report, grouped by evaluation criterion. SageMaker stores this list with the leaderboard and returns it in `GetLeaderboard`. `AddCandidate` doesn't check evaluation metrics against this list. You can't change the list after you create the leaderboard. |
| `ClientToken` | string | no | length 1..64; pattern `^[a-zA-Z0-9-]+$` | A unique, case-sensitive identifier for the request. If you don't specify a client token, the Amazon Web Services SDKs and the Amazon Web Services CLI generate one for you. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | Tags to apply to the leaderboard. You can add tags to your leaderboard in the same way you add them in other Amazon Web Services services that support tagging. For more information about tagging Amazon Web Services resources, see [Tagging your Amazon Web Services resources](https://docs.aws.amazon.com/tag-editor/latest/userguide/tagging.html) in the Tagging Amazon Web Services Resources User Guide. |

Response (`CreateLeaderboardResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):sagemaker:[a-z0-9-]+:[0-9]{12}:leaderboard/[a-zA-Z0-9/_-]+$` | The Amazon Resource Name (ARN) of the leaderboard. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceAlreadyExists`](shapes-8.md#resourcealreadyexists), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateMlflowApp`

- Creates an MLflow Tracking Server using a general purpose Amazon S3 bucket as the artifact store.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateMlflowApp`
- CLI: `aws sagemaker create-mlflow-app`
- boto3: `create_mlflow_app` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateMlflowApp`, `iam:PassRole`

Request (`CreateMlflowAppRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,255}$` | A string identifying the MLflow app name. This string is not part of the tracking server ARN. |
| `ArtifactStoreUri` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The S3 URI for a general purpose bucket to use as the MLflow App artifact store. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) for an IAM role in your account that the MLflow App uses to access the artifact store in Amazon S3. The role should have the `AmazonS3FullAccess` permission. |
| `KmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The ID of the Amazon Web Services KMS key used to encrypt the data at rest associated with the MLflow App. If you don't specify a value, the MLflow App is not encrypted with a customer-managed key. |
| `AccessControlConfiguration` | [AccessControlConfiguration](shapes-1.md#accesscontrolconfiguration) | no |  | Specifies the fine-grained access control (FGAC) configuration for the MLflow App, including whether FGAC is enabled and the Platform Admin. To enable FGAC when you create the app, set `Status` to `ENABLED` and specify an `AdminPrincipalArn`. If you don't specify this parameter, the app doesn't use FGAC. |
| `ModelRegistrationMode` | [ModelRegistrationMode](shapes-6.md#modelregistrationmode) | no |  | Whether to enable or disable automatic registration of new MLflow models to the SageMaker Model Registry. To enable automatic model registration, set this value to `AutoModelRegistrationEnabled`. To disable automatic model registration, set this value to `AutoModelRegistrationDisabled`. If not specified, `AutomaticModelRegistration` defaults to `AutoModelRegistrationDisabled`. |
| `WeeklyMaintenanceWindowStart` | string | no | length 0..9; pattern `^(Mon\|Tue\|Wed\|Thu\|Fri\|Sat\|Sun):([01]\d\|2[0-3]):([0-5]\d)$` | The day and time of the week in Coordinated Universal Time (UTC) 24-hour standard time that weekly maintenance updates are scheduled. For example: TUE:03:30. |
| `AccountDefaultStatus` | [AccountDefaultStatus](shapes-1.md#accountdefaultstatus) | no |  | Indicates whether this MLflow app is the default for the entire account. |
| `DefaultDomainIdList` | list<string> | no |  | List of SageMaker domain IDs for which this MLflow App is used as the default. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | Tags consisting of key-value pairs used to manage metadata for the MLflow App. |

Response (`CreateMlflowAppResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string | length 1..128; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:mlflow-app/` | The ARN of the MLflow App. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateMlflowTrackingServer`

- Creates an MLflow Tracking Server using a general purpose Amazon S3 bucket as the artifact store. For more information, see [Create an MLflow Tracking Server](https://docs.aws.amazon.com/sagemaker/latest/dg/mlflow-create-tracking-server.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateMlflowTrackingServer`
- CLI: `aws sagemaker create-mlflow-tracking-server`
- boto3: `create_mlflow_tracking_server` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateMlflowTrackingServer`, `iam:PassRole`

Request (`CreateMlflowTrackingServerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrackingServerName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,255}$` | A unique string identifying the tracking server name. This string is part of the tracking server ARN. |
| `ArtifactStoreUri` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The S3 URI for a general purpose bucket to use as the MLflow Tracking Server artifact store. |
| `TrackingServerSize` | [TrackingServerSize](shapes-10.md#trackingserversize) | no |  | The size of the tracking server you want to create. You can choose between `"Small"`, `"Medium"`, and `"Large"`. The default MLflow Tracking Server configuration size is `"Small"`. You can choose a size depending on the projected use of the tracking server such as the volume of data logged, number of users, and frequency of use.<br>We recommend using a small tracking server for teams of up to 25 users, a medium tracking server for teams of up to 50 users, and a large tracking server for teams of up to 100 users. |
| `MlflowVersion` | string | no | length 0..16; pattern `^[0-9]*.[0-9]*.[0-9]*$` | The version of MLflow that the tracking server uses. To see which MLflow versions are available to use, see [How it works](https://docs.aws.amazon.com/sagemaker/latest/dg/mlflow.html#mlflow-create-tracking-server-how-it-works). |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) for an IAM role in your account that the MLflow Tracking Server uses to access the artifact store in Amazon S3. The role should have `AmazonS3FullAccess` permissions. For more information on IAM permissions for tracking server creation, see [Set up IAM permissions for MLflow](https://docs.aws.amazon.com/sagemaker/latest/dg/mlflow-create-tracking-server-iam.html). |
| `AutomaticModelRegistration` | boolean | no |  | Whether to enable or disable automatic registration of new MLflow models to the SageMaker Model Registry. To enable automatic model registration, set this value to `True`. To disable automatic model registration, set this value to `False`. If not specified, `AutomaticModelRegistration` defaults to `False`. |
| `WeeklyMaintenanceWindowStart` | string | no | length 0..9; pattern `^(Mon\|Tue\|Wed\|Thu\|Fri\|Sat\|Sun):([01]\d\|2[0-3]):([0-5]\d)$` | The day and time of the week in Coordinated Universal Time (UTC) 24-hour standard time that weekly maintenance updates are scheduled. For example: TUE:03:30. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | Tags consisting of key-value pairs used to manage metadata for the tracking server. |
| `S3BucketOwnerAccountId` | string | no | length 12..12; pattern `^\d+$` | Expected Amazon Web Services account ID that owns the Amazon S3 bucket for artifact storage. Defaults to caller's account ID if not provided. |
| `S3BucketOwnerVerification` | boolean | no |  | Enable Amazon S3 Ownership checks when interacting with Amazon S3 buckets from a SageMaker Managed MLflow Tracking Server. Defaults to `True` if not provided. |

Response (`CreateMlflowTrackingServerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrackingServerArn` | string | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:mlflow-tracking-server/` | The ARN of the tracking server. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateModel`

- Creates a model in SageMaker. In the request, you name the model and describe a primary container. For the primary container, you specify the Docker image that contains inference code, artifacts (from prior training), and a custom environment map that the inference code uses when you deploy the model for predictions.<br>Use this API to create a model if you want to use SageMaker hosting services or run a batch transform job.<br>To host your model, you create an endpoint configuration with the `CreateEndpointConfig` API, and then create an endpoint with the `CreateEndpoint` API. SageMaker then deploys all of the containers that you defined for the model in the hosting environment.<br>To run a batch transform using your model, you start a job with the `CreateTransformJob` API. SageMaker uses your model and your dataset to get inferences which are then saved to a specified S3 location.<br>In the request, you also provide an IAM role that SageMaker can assume to access model artifacts and docker image for deployment on ML compute hosting instances or for batch transform jobs. In addition, you also use the IAM role to manage permissions the inference code needs. For example, if the inference code access any other Amazon Web Services resources, you grant necessary permissions via this role.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateModel`
- CLI: `aws sagemaker create-model`
- boto3: `create_model` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateModel`, `iam:PassRole`

Request (`CreateModelInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | The name of the new model. |
| `PrimaryContainer` | [ContainerDefinition](shapes-9.md#containerdefinition) | no |  | The location of the primary docker image containing inference code, associated artifacts, and custom environment map that the inference code uses when the model is deployed for predictions. |
| `Containers` | list<[ContainerDefinition](shapes-9.md#containerdefinition)> | no | length 0..15 | Specifies the containers in the inference pipeline. |
| `InferenceExecutionConfig` | [InferenceExecutionConfig](shapes-5.md#inferenceexecutionconfig) | no |  | Specifies details of how containers in a multi-container endpoint are called. |
| `ExecutionRoleArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role that SageMaker can assume to access model artifacts and docker image for deployment on ML compute instances or for batch transform jobs. Deploying on ML compute instances is part of model hosting. For more information, see [SageMaker Roles](https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-roles.html).<br>Note:<br>To be able to pass this role to SageMaker, the caller of this API must have the `iam:PassRole` permission. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | An array of key-value pairs. You can use tags to categorize your Amazon Web Services resources in different ways, for example, by purpose, owner, or environment. For more information, see [Tagging Amazon Web Services Resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html). |
| `VpcConfig` | [VpcConfig](shapes-12.md#vpcconfig) | no |  | A [VpcConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_VpcConfig.html) object that specifies the VPC that you want your model to connect to. Control access to and from your model container by configuring the VPC. `VpcConfig` is used in hosting services and in batch transform. For more information, see [Protect Endpoints by Using an Amazon Virtual Private Cloud](https://docs.aws.amazon.com/sagemaker/latest/dg/host-vpc.html) and [Protect Data in Batch Transform Jobs by Using an Amazon Virtual Private Cloud](https://docs.aws.amazon.com/sagemaker/latest/dg/batch-vpc.html). |
| `EnableNetworkIsolation` | boolean | no |  | Isolates the model container. No inbound or outbound network calls can be made to or from the model container. |

Response (`CreateModelOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:model/` | The ARN of the model created in SageMaker. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateModelBiasJobDefinition`

- Creates the definition for a model bias job.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateModelBiasJobDefinition`
- CLI: `aws sagemaker create-model-bias-job-definition`
- boto3: `create_model_bias_job_definition` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateModelBiasJobDefinition`, `iam:PassRole`

Request (`CreateModelBiasJobDefinitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobDefinitionName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the bias job definition. The name must be unique within an Amazon Web Services Region in the Amazon Web Services account. |
| `ModelBiasBaselineConfig` | [ModelBiasBaselineConfig](shapes-6.md#modelbiasbaselineconfig) | no |  | The baseline configuration for a model bias job. |
| `ModelBiasAppSpecification` | [ModelBiasAppSpecification](shapes-6.md#modelbiasappspecification) | yes |  | Configures the model bias job to run a specified Docker container image. |
| `ModelBiasJobInput` | [ModelBiasJobInput](shapes-7.md#modelbiasjobinput) | yes |  | Inputs for the model bias job. |
| `ModelBiasJobOutputConfig` | [MonitoringOutputConfig](shapes-7.md#monitoringoutputconfig) | yes |  |  |
| `JobResources` | [MonitoringResources](shapes-7.md#monitoringresources) | yes |  |  |
| `NetworkConfig` | [MonitoringNetworkConfig](shapes-12.md#monitoringnetworkconfig) | no |  | Networking options for a model bias job. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of an IAM role that Amazon SageMaker AI can assume to perform tasks on your behalf. |
| `StoppingCondition` | [MonitoringStoppingCondition](shapes-6.md#monitoringstoppingcondition) | no |  |  |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | (Optional) An array of key-value pairs. For more information, see [Using Cost Allocation Tags](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html#allocation-whatURL) in the Amazon Web Services Billing and Cost Management User Guide. |

Response (`CreateModelBiasJobDefinitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobDefinitionArn` | string | length 0..256; pattern `.*` | The Amazon Resource Name (ARN) of the model bias job. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateModelCard`

- Creates an Amazon SageMaker Model Card.<br>For information about how to use model cards, see [Amazon SageMaker Model Card](https://docs.aws.amazon.com/sagemaker/latest/dg/model-cards.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateModelCard`
- CLI: `aws sagemaker create-model-card`
- boto3: `create_model_card` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateModelCard`

Request (`CreateModelCardRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelCardName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The unique name of the model card. |
| `SecurityConfig` | [ModelCardSecurityConfig](shapes-6.md#modelcardsecurityconfig) | no |  | An optional Key Management Service key to encrypt, decrypt, and re-encrypt model card content for regulated workloads with highly sensitive data. |
| `Content` | string | yes | length 0..100000; pattern `.*`; sensitive | The content of the model card. Content must be in [model card JSON schema](https://docs.aws.amazon.com/sagemaker/latest/dg/model-cards.html#model-cards-json-schema) and provided as a string. |
| `ModelCardStatus` | [ModelCardStatus](shapes-6.md#modelcardstatus) | yes |  | The approval status of the model card within your organization. Different organizations might have different criteria for model card review and approval.<br>- `Draft`: The model card is a work in progress.<br>- `PendingReview`: The model card is pending review.<br>- `Approved`: The model card is approved.<br>- `Archived`: The model card is archived. No more updates should be made to the model card, but it can still be exported. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | Key-value pairs used to manage metadata for model cards. |

Response (`CreateModelCardResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelCardArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-card/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the successfully created model card. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateModelCardExportJob`

- Creates an Amazon SageMaker Model Card export job.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateModelCardExportJob`
- CLI: `aws sagemaker create-model-card-export-job`
- boto3: `create_model_card_export_job` (client `sagemaker`)
- IAM actions: `sagemaker:CreateModelCardExportJob`

Request (`CreateModelCardExportJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelCardName` | string | yes | length 1..256; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:model-card/.*)?([a-zA-Z0-9](-*[a-zA-Z0-9]){0,62})$` | The name or Amazon Resource Name (ARN) of the model card to export. |
| `ModelCardVersion` | integer | no |  | The version of the model card to export. If a version is not provided, then the latest version of the model card is exported. |
| `ModelCardExportJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model card export job. |
| `OutputConfig` | [ModelCardExportOutputConfig](shapes-6.md#modelcardexportoutputconfig) | yes |  | The model card output configuration that specifies the Amazon S3 path for exporting. |

Response (`CreateModelCardExportJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelCardExportJobArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-card/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}/export-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the model card export job. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `CreateModelExplainabilityJobDefinition`

- Creates the definition for a model explainability job.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateModelExplainabilityJobDefinition`
- CLI: `aws sagemaker create-model-explainability-job-definition`
- boto3: `create_model_explainability_job_definition` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateModelExplainabilityJobDefinition`, `iam:PassRole`

Request (`CreateModelExplainabilityJobDefinitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobDefinitionName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model explainability job definition. The name must be unique within an Amazon Web Services Region in the Amazon Web Services account. |
| `ModelExplainabilityBaselineConfig` | [ModelExplainabilityBaselineConfig](shapes-6.md#modelexplainabilitybaselineconfig) | no |  | The baseline configuration for a model explainability job. |
| `ModelExplainabilityAppSpecification` | [ModelExplainabilityAppSpecification](shapes-6.md#modelexplainabilityappspecification) | yes |  | Configures the model explainability job to run a specified Docker container image. |
| `ModelExplainabilityJobInput` | [ModelExplainabilityJobInput](shapes-7.md#modelexplainabilityjobinput) | yes |  | Inputs for the model explainability job. |
| `ModelExplainabilityJobOutputConfig` | [MonitoringOutputConfig](shapes-7.md#monitoringoutputconfig) | yes |  |  |
| `JobResources` | [MonitoringResources](shapes-7.md#monitoringresources) | yes |  |  |
| `NetworkConfig` | [MonitoringNetworkConfig](shapes-12.md#monitoringnetworkconfig) | no |  | Networking options for a model explainability job. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of an IAM role that Amazon SageMaker AI can assume to perform tasks on your behalf. |
| `StoppingCondition` | [MonitoringStoppingCondition](shapes-6.md#monitoringstoppingcondition) | no |  |  |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | (Optional) An array of key-value pairs. For more information, see [Using Cost Allocation Tags](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html#allocation-whatURL) in the Amazon Web Services Billing and Cost Management User Guide. |

Response (`CreateModelExplainabilityJobDefinitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobDefinitionArn` | string | length 0..256; pattern `.*` | The Amazon Resource Name (ARN) of the model explainability job. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateModelMonitorConfig`

- Creates a model monitor configuration.<br>The operation runs synchronously and is idempotent. If you retry the request with the same `ClientToken`, you get the result of the original request.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateModelMonitorConfig`
- CLI: `aws sagemaker create-model-monitor-config`
- boto3: `create_model_monitor_config` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateModelMonitorConfig`, `iam:PassRole`

Request (`CreateModelMonitorConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelMonitorConfigName` | string | yes | length 1..128; pattern `^[a-zA-Z][a-zA-Z0-9-_]{0,127}$` | The name of the model monitor configuration. |
| `MonitoringSource` | [MonitoringSource](shapes-9.md#monitoringsource) | yes |  | The source that the model monitor configuration monitors. |
| `EvaluationConfig` | [EvaluationConfig](shapes-6.md#evaluationconfig) | no |  | The evaluation monitoring settings. Specify `EvaluationConfig`. |
| `ScheduleConfig` | [ModelMonitorScheduleConfig](shapes-6.md#modelmonitorscheduleconfig) | yes |  | The schedule on which the model monitor configuration runs. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role that the model monitor configuration uses. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | A list of key-value pairs to apply to the model monitor configuration. For information about tagging, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in the Amazon Web Services General Reference. |
| `ClientToken` | string | no | length 1..64; pattern `^[\x21-\x7E]+$` | A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same client token, you get the result of the original request and no error. |

Response (`CreateModelMonitorConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelMonitorConfigArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:model-monitor-config/\S+$` | The Amazon Resource Name (ARN) of the model monitor configuration. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `CreateModelPackage`

- Creates a model package that you can use to create SageMaker models or list on Amazon Web Services Marketplace, or a versioned model that is part of a model group. Buyers can subscribe to model packages listed on Amazon Web Services Marketplace to create models in SageMaker.<br>To create a model package by specifying a Docker container that contains your inference code and the Amazon S3 location of your model artifacts, provide values for `InferenceSpecification`. To create a model from an algorithm resource that you created or subscribed to in Amazon Web Services Marketplace, provide a value for `SourceAlgorithmSpecification`.<br>Note:<br>There are two types of model packages:<br>- Versioned - a model that is part of a model group in the model registry.<br>- Unversioned - a model package that is not part of a model group.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateModelPackage`
- CLI: `aws sagemaker create-model-package`
- boto3: `create_model_package` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateModelPackage`, `iam:PassRole`

Request (`CreateModelPackageInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelPackageName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model package. The name must have 1 to 63 characters. Valid characters are a-z, A-Z, 0-9, and - (hyphen).<br>This parameter is required for unversioned models. It is not applicable to versioned models. |
| `ModelPackageGroupName` | string | no | length 1..170; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:[a-z\-]*\/)?([a-zA-Z0-9]([a-zA-Z0-9-]){0,62})(?<!-)$` | The name or Amazon Resource Name (ARN) of the model package group that this model version belongs to.<br>This parameter is required for versioned models, and does not apply to unversioned models. |
| `ModelPackageDescription` | string | no | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | A description of the model package. |
| `ModelPackageRegistrationType` | [ModelPackageRegistrationType](shapes-6.md#modelpackageregistrationtype) | no |  | The package registration type of the model package input. |
| `InferenceSpecification` | [InferenceSpecification](shapes-11.md#inferencespecification) | no |  | Specifies details about inference jobs that you can run with models based on this model package, including the following information:<br>- The Amazon ECR paths of containers that contain the inference code and model artifacts.<br>- The instance types that the model package supports for transform jobs and real-time endpoints used for inference.<br>- The input and output content formats that the model package supports for inference. |
| `ValidationSpecification` | [ModelPackageValidationSpecification](shapes-11.md#modelpackagevalidationspecification) | no |  | Specifies configurations for one or more transform jobs that SageMaker runs to test the model package. |
| `SourceAlgorithmSpecification` | [SourceAlgorithmSpecification](shapes-9.md#sourcealgorithmspecification) | no |  | Details about the algorithm that was used to create the model package. |
| `CertifyForMarketplace` | boolean | no |  | Whether to certify the model package for listing on Amazon Web Services Marketplace.<br>This parameter is optional for unversioned models, and does not apply to versioned models. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | A list of key value pairs associated with the model. For more information, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in the Amazon Web Services General Reference Guide.<br>If you supply `ModelPackageGroupName`, your model package belongs to the model group you specify and uses the tags associated with the model group. In this case, you cannot supply a `tag` argument. |
| `ModelApprovalStatus` | [ModelApprovalStatus](shapes-6.md#modelapprovalstatus) | no |  | Whether the model is approved for deployment.<br>This parameter is optional for versioned models, and does not apply to unversioned models.<br>For versioned models, the value of this parameter must be set to `Approved` to deploy the model. |
| `MetadataProperties` | [MetadataProperties](shapes-5.md#metadataproperties) | no |  |  |
| `ModelMetrics` | [ModelMetrics](shapes-6.md#modelmetrics) | no |  | A structure that contains model metrics reports. |
| `ClientToken` | string | no | length 1..36; pattern `^[a-zA-Z0-9-]+$` | A unique token that guarantees that the call to this API is idempotent. |
| `Domain` | string | no |  | The machine learning domain of your model package and its components. Common machine learning domains include computer vision and natural language processing. |
| `Task` | string | no |  | The machine learning task your model package accomplishes. Common machine learning tasks include object detection and image classification. The following tasks are supported by Inference Recommender: `"IMAGE_CLASSIFICATION"` \| `"OBJECT_DETECTION"` \| `"TEXT_GENERATION"` \|`"IMAGE_SEGMENTATION"` \| `"FILL_MASK"` \| `"CLASSIFICATION"` \| `"REGRESSION"` \| `"OTHER"`.<br>Specify "OTHER" if none of the tasks listed fit your use case. |
| `SamplePayloadUrl` | string | no | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon Simple Storage Service (Amazon S3) path where the sample payload is stored. This path must point to a single gzip compressed tar archive (.tar.gz suffix). This archive can hold multiple files that are all equally used in the load test. Each file in the archive must satisfy the size constraints of the [InvokeEndpoint](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_runtime_InvokeEndpoint.html#API_runtime_InvokeEndpoint_RequestSyntax) call. |
| `CustomerMetadataProperties` | map<string, string> | no | length 1..50 | The metadata properties associated with the model package versions. |
| `DriftCheckBaselines` | [DriftCheckBaselines](shapes-6.md#driftcheckbaselines) | no |  | Represents the drift check baselines that can be used when the model monitor is set using the model package. For more information, see the topic on [Drift Detection against Previous Baselines in SageMaker Pipelines](https://docs.aws.amazon.com/sagemaker/latest/dg/pipelines-quality-clarify-baseline-lifecycle.html#pipelines-quality-clarify-baseline-drift-detection) in the Amazon SageMaker Developer Guide. |
| `AdditionalInferenceSpecifications` | list<[AdditionalInferenceSpecificationDefinition](shapes-11.md#additionalinferencespecificationdefinition)> | no | length 1..15 | An array of additional Inference Specification objects. Each additional Inference Specification specifies artifacts based on this model package that can be used on inference endpoints. Generally used with SageMaker Neo to store the compiled artifacts. |
| `SkipModelValidation` | [SkipModelValidation](shapes-9.md#skipmodelvalidation) | no |  | Indicates if you want to skip model validation. |
| `SourceUri` | string | no | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{N}\p{P}]{0,1024}$` | The URI of the source for the model package. If you want to clone a model package, set it to the model package Amazon Resource Name (ARN). If you want to register a model, set it to the model ARN. |
| `SecurityConfig` | [ModelPackageSecurityConfig](shapes-6.md#modelpackagesecurityconfig) | no |  | The KMS Key ID (`KMSKeyId`) used for encryption of model package information. |
| `ModelCard` | [ModelPackageModelCard](shapes-6.md#modelpackagemodelcard) | no |  | The model card associated with the model package. Since `ModelPackageModelCard` is tied to a model package, it is a specific usage of a model card and its schema is simplified compared to the schema of `ModelCard`. The `ModelPackageModelCard` schema does not include `model_package_details`, and `model_overview` is composed of the `model_creator` and `model_artifact` properties. For more information about the model package model card schema, see [Model package model card schema](https://docs.aws.amazon.com/sagemaker/latest/dg/model-registry-details.html#model-card-schema). For more information about the model card associated with the model package, see [View the Details of a Model Version](https://docs.aws.amazon.com/sagemaker/latest/dg/model-registry-details.html). |
| `ModelLifeCycle` | [ModelLifeCycle](shapes-6.md#modellifecycle) | no |  | A structure describing the current state of the model in its life cycle. |
| `ManagedStorageType` | [ManagedStorageType](shapes-5.md#managedstoragetype) | no |  | The storage type of the model package. |

Response (`CreateModelPackageOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelPackageArn` | string | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-package/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the new model package. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateModelPackageGroup`

- Creates a model group. A model group contains a group of model versions.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateModelPackageGroup`
- CLI: `aws sagemaker create-model-package-group`
- boto3: `create_model_package_group` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateModelPackageGroup`

Request (`CreateModelPackageGroupInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelPackageGroupName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model group. |
| `ModelPackageGroupDescription` | string | no | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | A description for the model group. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | A list of key value pairs associated with the model group. For more information, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in the Amazon Web Services General Reference Guide. |
| `ManagedConfiguration` | [ManagedConfiguration](shapes-5.md#managedconfiguration) | no |  | The managed configuration of the model package group. |

Response (`CreateModelPackageGroupOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ModelPackageGroupArn` | string | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-package-group/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the model group. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateModelQualityJobDefinition`

- Creates a definition for a job that monitors model quality and drift. For information about model monitor, see [Amazon SageMaker AI Model Monitor](https://docs.aws.amazon.com/sagemaker/latest/dg/model-monitor.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateModelQualityJobDefinition`
- CLI: `aws sagemaker create-model-quality-job-definition`
- boto3: `create_model_quality_job_definition` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateModelQualityJobDefinition`, `iam:PassRole`

Request (`CreateModelQualityJobDefinitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobDefinitionName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the monitoring job definition. |
| `ModelQualityBaselineConfig` | [ModelQualityBaselineConfig](shapes-6.md#modelqualitybaselineconfig) | no |  | Specifies the constraints and baselines for the monitoring job. |
| `ModelQualityAppSpecification` | [ModelQualityAppSpecification](shapes-6.md#modelqualityappspecification) | yes |  | The container that runs the monitoring job. |
| `ModelQualityJobInput` | [ModelQualityJobInput](shapes-7.md#modelqualityjobinput) | yes |  | A list of the inputs that are monitored. Currently endpoints are supported. |
| `ModelQualityJobOutputConfig` | [MonitoringOutputConfig](shapes-7.md#monitoringoutputconfig) | yes |  |  |
| `JobResources` | [MonitoringResources](shapes-7.md#monitoringresources) | yes |  |  |
| `NetworkConfig` | [MonitoringNetworkConfig](shapes-12.md#monitoringnetworkconfig) | no |  | Specifies the network configuration for the monitoring job. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of an IAM role that Amazon SageMaker AI can assume to perform tasks on your behalf. |
| `StoppingCondition` | [MonitoringStoppingCondition](shapes-6.md#monitoringstoppingcondition) | no |  |  |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | (Optional) An array of key-value pairs. For more information, see [Using Cost Allocation Tags](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html#allocation-whatURL) in the Amazon Web Services Billing and Cost Management User Guide. |

Response (`CreateModelQualityJobDefinitionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `JobDefinitionArn` | string | length 0..256; pattern `.*` | The Amazon Resource Name (ARN) of the model quality monitoring job. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateMonitoringSchedule`

- Creates a schedule that regularly starts Amazon SageMaker AI Processing Jobs to monitor the data captured for an Amazon SageMaker AI Endpoint.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateMonitoringSchedule`
- CLI: `aws sagemaker create-monitoring-schedule`
- boto3: `create_monitoring_schedule` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateMonitoringSchedule`, `iam:PassRole`

Request (`CreateMonitoringScheduleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitoringScheduleName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the monitoring schedule. The name must be unique within an Amazon Web Services Region within an Amazon Web Services account. |
| `MonitoringScheduleConfig` | [MonitoringScheduleConfig](shapes-12.md#monitoringscheduleconfig) | yes |  | The configuration object that specifies the monitoring schedule and defines the monitoring job. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | (Optional) An array of key-value pairs. For more information, see Using Cost Allocation Tags in the Amazon Web Services Billing and Cost Management User Guide. |

Response (`CreateMonitoringScheduleResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MonitoringScheduleArn` | string | length 0..256; pattern `.*` | The Amazon Resource Name (ARN) of the monitoring schedule. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateNotebookInstance`

- Creates an SageMaker AI notebook instance. A notebook instance is a machine learning (ML) compute instance running on a Jupyter notebook.<br>In a `CreateNotebookInstance` request, specify the type of ML compute instance that you want to run. SageMaker AI launches the instance, installs common libraries that you can use to explore datasets for model training, and attaches an ML storage volume to the notebook instance.<br>SageMaker AI also provides a set of example notebooks. Each notebook demonstrates how to use SageMaker AI with a specific algorithm or with a machine learning framework.<br>After receiving the request, SageMaker AI does the following:<br>- Creates a network interface in the SageMaker AI VPC.<br>- (Option) If you specified `SubnetId`, SageMaker AI creates a network interface in your own VPC, which is inferred from the subnet ID that you provide in the input. When creating this network interface, SageMaker AI attaches the security group that you specified in the request to the network interface that it creates in your VPC.<br>- Launches an EC2 instance of the type specified in the request in the SageMaker AI VPC. If you specified `SubnetId` of your VPC, SageMaker AI specifies both network interfaces when launching this instance. This enables inbound traffic from your own VPC to the notebook instance, assuming that the security groups allow it.<br>After creating the notebook instance, SageMaker AI returns its Amazon Resource Name (ARN). You can't change the name of a notebook instance after you create it.<br>After SageMaker AI creates the notebook instance, you can connect to the Jupyter server and work in Jupyter notebooks. For example, you can write code to explore a dataset that you can use for model training, train a model, host models by creating SageMaker AI endpoints, and validate hosted models.<br>For more information, see [How It Works](https://docs.aws.amazon.com/sagemaker/latest/dg/how-it-works.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateNotebookInstance`
- CLI: `aws sagemaker create-notebook-instance`
- boto3: `create_notebook_instance` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateNotebookInstance`, `iam:PassRole`

Request (`CreateNotebookInstanceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NotebookInstanceName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the new notebook instance. |
| `InstanceType` | [InstanceType](shapes-5.md#instancetype) | yes |  | The type of ML compute instance to launch for the notebook instance. |
| `SubnetId` | string | no | length 0..32; pattern `^[-0-9a-zA-Z]+$` | The ID of the subnet in a VPC to which you would like to have a connectivity from your ML compute instance. |
| `SecurityGroupIds` | list<string> | no | length 0..5 | The VPC security group IDs, in the form sg-xxxxxxxx. The security groups must be for the same VPC as specified in the subnet. |
| `IpAddressType` | [IPAddressType](shapes-4.md#ipaddresstype) | no |  | The IP address type for the notebook instance. Specify `ipv4` for IPv4-only connectivity or `dualstack` for both IPv4 and IPv6 connectivity. When you specify `dualstack`, the subnet must support IPv6 CIDR blocks. If not specified, defaults to `ipv4`. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | When you send any requests to Amazon Web Services resources from the notebook instance, SageMaker AI assumes this role to perform tasks on your behalf. You must grant this role necessary permissions so SageMaker AI can perform these tasks. The policy must allow the SageMaker AI service principal (sagemaker.amazonaws.com) permissions to assume this role. For more information, see [SageMaker AI Roles](https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-roles.html).<br>Note:<br>To be able to pass this role to SageMaker AI, the caller of this API must have the `iam:PassRole` permission. |
| `KmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Resource Name (ARN) of a Amazon Web Services Key Management Service key that SageMaker AI uses to encrypt data on the storage volume attached to your notebook instance. The KMS key you provide must be enabled. For information, see [Enabling and Disabling Keys](https://docs.aws.amazon.com/kms/latest/developerguide/enabling-keys.html) in the Amazon Web Services Key Management Service Developer Guide. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | An array of key-value pairs. You can use tags to categorize your Amazon Web Services resources in different ways, for example, by purpose, owner, or environment. For more information, see [Tagging Amazon Web Services Resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html). |
| `LifecycleConfigName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of a lifecycle configuration to associate with the notebook instance. For information about lifestyle configurations, see [Step 2.1: (Optional) Customize a Notebook Instance](https://docs.aws.amazon.com/sagemaker/latest/dg/notebook-lifecycle-config.html). |
| `DirectInternetAccess` | [DirectInternetAccess](shapes-3.md#directinternetaccess) | no |  | Sets whether SageMaker AI provides internet access to the notebook instance. If you set this to `Disabled` this notebook instance is able to access resources only in your VPC, and is not be able to connect to SageMaker AI training and endpoint services unless you configure a NAT Gateway in your VPC.<br>For more information, see [Notebook Instances Are Internet-Enabled by Default](https://docs.aws.amazon.com/sagemaker/latest/dg/appendix-additional-considerations.html#appendix-notebook-and-internet-access). You can set the value of this parameter to `Disabled` only if you set a value for the `SubnetId` parameter. |
| `VolumeSizeInGB` | integer | no | range 5..16384 | The size, in GB, of the ML storage volume to attach to the notebook instance. The default value is 5 GB. |
| `AcceleratorTypes` | list<[NotebookInstanceAcceleratorType](shapes-7.md#notebookinstanceacceleratortype)> | no |  | This parameter is no longer supported. Elastic Inference (EI) is no longer available.<br>This parameter was used to specify a list of EI instance types to associate with this notebook instance. |
| `DefaultCodeRepository` | string | no | length 1..1024; pattern `^https://([^/]+)/?(.*)$\|^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | A Git repository to associate with the notebook instance as its default code repository. This can be either the name of a Git repository stored as a resource in your account, or the URL of a Git repository in [Amazon Web Services CodeCommit](https://docs.aws.amazon.com/codecommit/latest/userguide/welcome.html) or in any other Git repository. When you open a notebook instance, it opens in the directory that contains this repository. For more information, see [Associating Git Repositories with SageMaker AI Notebook Instances](https://docs.aws.amazon.com/sagemaker/latest/dg/nbi-git-repo.html). |
| `AdditionalCodeRepositories` | list<string> | no | length 0..3 | An array of up to three Git repositories to associate with the notebook instance. These can be either the names of Git repositories stored as resources in your account, or the URL of Git repositories in [Amazon Web Services CodeCommit](https://docs.aws.amazon.com/codecommit/latest/userguide/welcome.html) or in any other Git repository. These repositories are cloned at the same level as the default repository of your notebook instance. For more information, see [Associating Git Repositories with SageMaker AI Notebook Instances](https://docs.aws.amazon.com/sagemaker/latest/dg/nbi-git-repo.html). |
| `RootAccess` | [RootAccess](shapes-9.md#rootaccess) | no |  | Whether root access is enabled or disabled for users of the notebook instance. The default value is `Enabled`.<br>Note:<br>Lifecycle configurations need root access to be able to set up a notebook instance. Because of this, lifecycle configurations associated with a notebook instance always run with root access even if you disable root access for users. |
| `PlatformIdentifier` | string | no | length 0..20; pattern `^(notebook-al1-v1\|notebook-al2-v1\|notebook-al2-v2\|notebook-al2-v3\|notebook-al2023-v1\|notebook-al2023-v2)$` | The platform identifier of the notebook instance runtime environment. The default value is `notebook-al2023-v1`. |
| `InstanceMetadataServiceConfiguration` | [InstanceMetadataServiceConfiguration](shapes-5.md#instancemetadataserviceconfiguration) | no |  | Information on the IMDS configuration of the notebook instance |

Response (`CreateNotebookInstanceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NotebookInstanceArn` | string | length 0..256 | The Amazon Resource Name (ARN) of the notebook instance. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateNotebookInstanceLifecycleConfig`

- Creates a lifecycle configuration that you can associate with a notebook instance. A lifecycle configuration is a collection of shell scripts that run when you create or start a notebook instance.<br>Each lifecycle configuration script has a limit of 16384 characters.<br>The value of the `$PATH` environment variable that is available to both scripts is `/sbin:bin:/usr/sbin:/usr/bin`.<br>View Amazon CloudWatch Logs for notebook instance lifecycle configurations in log group `/aws/sagemaker/NotebookInstances` in log stream `[notebook-instance-name]/[LifecycleConfigHook]`.<br>Lifecycle configuration scripts cannot run for longer than 5 minutes. If a script runs for longer than 5 minutes, it fails and the notebook instance is not created or started.<br>For information about notebook instance lifestyle configurations, see [Step 2.1: (Optional) Customize a Notebook Instance](https://docs.aws.amazon.com/sagemaker/latest/dg/notebook-lifecycle-config.html).<br>Note:<br>Lifecycle configuration scripts execute with root access and the notebook instance's IAM execution role privileges. Grant this permission only to trusted principals. See [Customize a Notebook Instance Using a Lifecycle Configuration Script](https://docs.aws.amazon.com/sagemaker/latest/dg/notebook-lifecycle-config.html) for security best practices.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateNotebookInstanceLifecycleConfig`
- CLI: `aws sagemaker create-notebook-instance-lifecycle-config`
- boto3: `create_notebook_instance_lifecycle_config` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateNotebookInstanceLifecycleConfig`

Request (`CreateNotebookInstanceLifecycleConfigInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NotebookInstanceLifecycleConfigName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the lifecycle configuration. |
| `OnCreate` | list<[NotebookInstanceLifecycleHook](shapes-7.md#notebookinstancelifecyclehook)> | no | length 0..1 | A shell script that runs only once, when you create a notebook instance. The shell script must be a base64-encoded string. |
| `OnStart` | list<[NotebookInstanceLifecycleHook](shapes-7.md#notebookinstancelifecyclehook)> | no | length 0..1 | A shell script that runs every time you start a notebook instance, including when you create the notebook instance. The shell script must be a base64-encoded string. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | An array of key-value pairs. You can use tags to categorize your Amazon Web Services resources in different ways, for example, by purpose, owner, or environment. For more information, see [Tagging Amazon Web Services Resources](https://docs.aws.amazon.com/tag-editor/latest/userguide/tagging.html). |

Response (`CreateNotebookInstanceLifecycleConfigOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NotebookInstanceLifecycleConfigArn` | string | length 0..256 | The Amazon Resource Name (ARN) of the lifecycle configuration. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateOptimizationJob`

- Creates a job that optimizes a model for inference performance. To create the job, you provide the location of a source model, and you provide the settings for the optimization techniques that you want the job to apply. When the job completes successfully, SageMaker uploads the new optimized model to the output destination that you specify.<br>For more information about how to use this action, and about the supported optimization techniques, see [Optimize model inference with Amazon SageMaker](https://docs.aws.amazon.com/sagemaker/latest/dg/model-optimize.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateOptimizationJob`
- CLI: `aws sagemaker create-optimization-job`
- boto3: `create_optimization_job` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateOptimizationJob`, `iam:PassRole`

Request (`CreateOptimizationJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OptimizationJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | A custom name for the new optimization job. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of an IAM role that enables Amazon SageMaker AI to perform tasks on your behalf.<br>During model optimization, Amazon SageMaker AI needs your permission to:<br>- Read input data from an S3 bucket<br>- Write model artifacts to an S3 bucket<br>- Write logs to Amazon CloudWatch Logs<br>- Publish metrics to Amazon CloudWatch<br>You grant permissions for all of these tasks to an IAM role. To pass this role to Amazon SageMaker AI, the caller of this API must have the `iam:PassRole` permission. For more information, see [Amazon SageMaker AI Roles.](https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-roles.html) |
| `ModelSource` | [OptimizationJobModelSource](shapes-7.md#optimizationjobmodelsource) | yes |  | The location of the source model to optimize with an optimization job. |
| `DeploymentInstanceType` | [OptimizationJobDeploymentInstanceType](shapes-7.md#optimizationjobdeploymentinstancetype) | yes |  | The type of instance that hosts the optimized model that you create with the optimization job. |
| `MaxInstanceCount` | integer | no | range 1.. | The maximum number of instances to use for the optimization job. |
| `OptimizationEnvironment` | map<string, string> | no | length 0..25 | The environment variables to set in the model container. |
| `OptimizationConfigs` | list<[OptimizationConfig](shapes-7.md#optimizationconfig)> | yes | length 0..10 | Settings for each of the optimization techniques that the job applies. |
| `OutputConfig` | [OptimizationJobOutputConfig](shapes-7.md#optimizationjoboutputconfig) | yes |  | Details for where to store the optimized model that you create with the optimization job. |
| `StoppingCondition` | [StoppingCondition](shapes-10.md#stoppingcondition) | yes |  |  |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | A list of key-value pairs associated with the optimization job. For more information, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in the Amazon Web Services General Reference Guide. |
| `VpcConfig` | [OptimizationVpcConfig](shapes-7.md#optimizationvpcconfig) | no |  | A VPC in Amazon VPC that your optimized model has access to. |
| `TrainingPlanArns` | list<string> | no | length 0..1 | The Amazon Resource Name (ARN) of the training plan to use for this optimization job.<br>When you use reserved capacity from a training plan, the optimization job runs on that reserved capacity instead of on-demand capacity. If you omit this field, the job uses on-demand capacity. You can specify at most one training plan.<br>For more information about how to reserve GPU capacity for your optimization jobs using Amazon SageMaker Training Plans, see [Reserve capacity with training plans](https://docs.aws.amazon.com/sagemaker/latest/dg/reserve-capacity-with-training-plans.html). |

Response (`CreateOptimizationJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OptimizationJobArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:optimization-job/` | The Amazon Resource Name (ARN) of the optimization job. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreatePartnerApp`

- Creates an Amazon SageMaker Partner AI App.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreatePartnerApp`
- CLI: `aws sagemaker create-partner-app`
- boto3: `create_partner_app` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreatePartnerApp`, `iam:PassRole`

Request (`CreatePartnerAppRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..256; pattern `^[a-zA-Z0-9]+$` | The name to give the SageMaker Partner AI App. |
| `Type` | [PartnerAppType](shapes-7.md#partnerapptype) | yes |  | The type of SageMaker Partner AI App to create. Must be one of the following: `lakera-guard`, `comet`, `deepchecks-llm-evaluation`, or `fiddler`. |
| `ExecutionRoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role that the partner application uses. |
| `KmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | SageMaker Partner AI Apps uses Amazon Web Services KMS to encrypt data at rest using an Amazon Web Services managed key by default. For more control, specify a customer managed key. |
| `MaintenanceConfig` | [PartnerAppMaintenanceConfig](shapes-7.md#partnerappmaintenanceconfig) | no |  | Maintenance configuration settings for the SageMaker Partner AI App. |
| `Tier` | string | yes | length 0..64; pattern `^(?!\s*$).+$` | Indicates the instance type and size of the cluster attached to the SageMaker Partner AI App. |
| `ApplicationConfig` | [PartnerAppConfig](shapes-9.md#partnerappconfig) | no |  | Configuration settings for the SageMaker Partner AI App. |
| `IdcConfig` | [IdcConfigInput](shapes-4.md#idcconfiginput) | no |  | Specifies the Amazon Web Services IAM Identity Center configuration for the SageMaker Partner AI App. Specify this parameter when `AuthType` is `IDC`. Apps that use `IAM` authorization don't use this parameter. |
| `AuthType` | [PartnerAppAuthType](shapes-7.md#partnerappauthtype) | yes |  | The authorization type that users use to access the SageMaker Partner AI App. Valid values:<br>- `IAM`: Users access the SageMaker Partner AI App with their Amazon Web Services IAM identity.<br>- `IDC`: Users access the SageMaker Partner AI App with their Amazon Web Services IAM Identity Center identity. Specify the Identity Center instance to use in `IdcConfig`. |
| `EnableIamSessionBasedIdentity` | boolean | no |  | When set to `TRUE`, the SageMaker Partner AI App sets the Amazon Web Services IAM session name or the authenticated IAM user as the identity of the SageMaker Partner AI App user. |
| `EnableAutoMinorVersionUpgrade` | boolean | no |  | When set to `TRUE`, the SageMaker Partner AI App is automatically upgraded to the latest minor version during the next scheduled maintenance window, if one is available. Default is `FALSE`. |
| `ClientToken` | string | no | length 1..36; pattern `^[a-zA-Z0-9-]+$` | A unique token that guarantees that the call to this API is idempotent. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | Each tag consists of a key and an optional value. Tag keys must be unique per resource. |

Response (`CreatePartnerAppResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string | length 1..128; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:partner-app\/app-[A-Z0-9]{12}$` | The ARN of the SageMaker Partner AI App. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreatePartnerAppPresignedUrl`

- Creates a presigned URL to access an Amazon SageMaker Partner AI App.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreatePartnerAppPresignedUrl`
- CLI: `aws sagemaker create-partner-app-presigned-url`
- boto3: `create_partner_app_presigned_url` (client `sagemaker`)
- IAM actions: `sagemaker:CreatePartnerAppPresignedUrl`

Request (`CreatePartnerAppPresignedUrlRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..128; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:partner-app\/app-[A-Z0-9]{12}$` | The ARN of the SageMaker Partner AI App to create the presigned URL for. |
| `ExpiresInSeconds` | integer | no | range 5..300 | The time that will pass before the presigned URL expires. |
| `SessionExpirationDurationInSeconds` | integer | no | range 1800..43200 | Indicates how long the Amazon SageMaker Partner AI App session can be accessed for after logging in. |

Response (`CreatePartnerAppPresignedUrlResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Url` | string | length 0..2048 | The presigned URL that you can use to access the SageMaker Partner AI App. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `CreatePipeline`

- Creates a pipeline using a JSON pipeline definition.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreatePipeline`
- CLI: `aws sagemaker create-pipeline`
- boto3: `create_pipeline` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreatePipeline`, `iam:PassRole`

Request (`CreatePipelineRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PipelineName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,255}$` | The name of the pipeline. |
| `PipelineDisplayName` | string | no | length 1..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,255}$` | The display name of the pipeline. |
| `PipelineDefinition` | string | no | length 1..1048576; pattern `(?:[ \r\n\t].*)*$` | The [JSON pipeline definition](https://aws-sagemaker-mlops.github.io/sagemaker-model-building-pipeline-definition-JSON-schema/) of the pipeline. |
| `PipelineDefinitionS3Location` | [PipelineDefinitionS3Location](shapes-7.md#pipelinedefinitions3location) | no |  | The location of the pipeline definition stored in Amazon S3. If specified, SageMaker will retrieve the pipeline definition from this location. |
| `PipelineDescription` | string | no | length 0..3072; pattern `.*` | A description of the pipeline. |
| `ClientRequestToken` | string | yes | length 32..128 | A unique, case-sensitive identifier that you provide to ensure the idempotency of the operation. An idempotent operation completes no more than one time. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the role used by the pipeline to access and create resources. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | A list of tags to apply to the created pipeline. |
| `ParallelismConfiguration` | [ParallelismConfiguration](shapes-7.md#parallelismconfiguration) | no |  | This is the configuration that controls the parallelism of the pipeline. If specified, it applies to all runs of this pipeline by default. |
| `PipelineVersionAliases` | list<string> | no | length 0..10 | The aliases to assign to the first version of the pipeline. You can use an alias instead of a pipeline version ID to start an execution, describe the pipeline, or list its executions. Each alias can contain 1-128 letters, numbers, periods (.), hyphens (-), and underscores (\_), and can't consist of numbers only. An alias must be unique within the pipeline, and a version can have up to 10 aliases. |

Response (`CreatePipelineResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PipelineArn` | string | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:([0-9]{12}\|aws):pipeline/` | The Amazon Resource Name (ARN) of the created pipeline. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `CreatePresignedDomainUrl`

- Creates a URL for a specified UserProfile in a Domain. When accessed in a web browser, the user will be automatically signed in to the domain, and granted access to all of the Apps and files associated with the Domain's Amazon Elastic File System volume. This operation can only be called when the authentication mode equals IAM.<br>The IAM role or user passed to this API defines the permissions to access the app. Once the presigned URL is created, no additional permission is required to access this URL. IAM authorization policies for this API are also enforced for every HTTP request and WebSocket frame that attempts to connect to the app.<br>You can restrict access to this API and to the URL that it returns to a list of IP addresses, Amazon VPCs or Amazon VPC Endpoints that you specify. For more information, see [Connect to Amazon SageMaker AI Studio Through an Interface VPC Endpoint](https://docs.aws.amazon.com/sagemaker/latest/dg/studio-interface-endpoint.html) .<br>Note:<br>- The URL that you get from a call to `CreatePresignedDomainUrl` has a default timeout of 5 minutes. You can configure this value using `ExpiresInSeconds`. If you try to use the URL after the timeout limit expires, you are directed to the Amazon Web Services console sign-in page.<br>- The JupyterLab session default expiration time is 12 hours. You can configure this value using SessionExpirationDurationInSeconds.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreatePresignedDomainUrl`
- CLI: `aws sagemaker create-presigned-domain-url`
- boto3: `create_presigned_domain_url` (client `sagemaker`)
- IAM actions: `sagemaker:CreatePresignedDomainUrl`

Request (`CreatePresignedDomainUrlRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainId` | string | yes | length 0..63; pattern `^d-(-*[a-z0-9]){1,61}$` | The domain ID. |
| `UserProfileName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the UserProfile to sign-in as. |
| `SessionExpirationDurationInSeconds` | integer | no | range 1800..43200 | The session expiration duration in seconds. This value defaults to 43200. |
| `ExpiresInSeconds` | integer | no | range 5..300 | The number of seconds until the pre-signed URL expires. This value defaults to 300. |
| `SpaceName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the space. |
| `LandingUri` | string | no | length 0..1023 | The landing page that the user is directed to when accessing the presigned URL. Using this value, users can access Studio or Studio Classic, even if it is not the default experience for the domain. The supported values are:<br>- `studio::relative/path`: Directs users to the relative path in Studio.<br>- `app:JupyterServer:relative/path`: Directs users to the relative path in the Studio Classic application.<br>- `app:JupyterLab:relative/path`: Directs users to the relative path in the JupyterLab application.<br>- `app:RStudioServerPro:relative/path`: Directs users to the relative path in the RStudio application.<br>- `app:CodeEditor:relative/path`: Directs users to the relative path in the Code Editor, based on Code-OSS, Visual Studio Code - Open Source application.<br>- `app:Canvas:relative/path`: Directs users to the relative path in the Canvas application. |

Response (`CreatePresignedDomainUrlResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AuthorizedUrl` | string |  | The presigned URL. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `CreatePresignedMlflowAppUrl`

- Returns a presigned URL that you can use to connect to the MLflow UI attached to your MLflow App. For more information, see [Launch the MLflow UI using a presigned URL](https://docs.aws.amazon.com/sagemaker/latest/dg/mlflow-launch-ui.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreatePresignedMlflowAppUrl`
- CLI: `aws sagemaker create-presigned-mlflow-app-url`
- boto3: `create_presigned_mlflow_app_url` (client `sagemaker`)
- IAM actions: `sagemaker:CreatePresignedMlflowAppUrl`

Request (`CreatePresignedMlflowAppUrlRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..128; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:mlflow-app/` | The ARN of the MLflow App to connect to your MLflow UI. |
| `ExpiresInSeconds` | integer | no | range 5..300 | The duration in seconds that your presigned URL is valid. The presigned URL can be used only once. |
| `SessionExpirationDurationInSeconds` | integer | no | range 1800..43200 | The duration in seconds that your presigned URL is valid. The presigned URL can be used only once. |

Response (`CreatePresignedMlflowAppUrlResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AuthorizedUrl` | string | length 0..2048 | A presigned URL with an authorization token. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `CreatePresignedMlflowTrackingServerUrl`

- Returns a presigned URL that you can use to connect to the MLflow UI attached to your tracking server. For more information, see [Launch the MLflow UI using a presigned URL](https://docs.aws.amazon.com/sagemaker/latest/dg/mlflow-launch-ui.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreatePresignedMlflowTrackingServerUrl`
- CLI: `aws sagemaker create-presigned-mlflow-tracking-server-url`
- boto3: `create_presigned_mlflow_tracking_server_url` (client `sagemaker`)
- IAM actions: `sagemaker:CreatePresignedMlflowTrackingServerUrl`

Request (`CreatePresignedMlflowTrackingServerUrlRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrackingServerName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,255}$` | The name of the tracking server to connect to your MLflow UI. |
| `ExpiresInSeconds` | integer | no | range 5..300 | The duration in seconds that your presigned URL is valid. The presigned URL can be used only once. |
| `SessionExpirationDurationInSeconds` | integer | no | range 1800..43200 | The duration in seconds that your MLflow UI session is valid. |

Response (`CreatePresignedMlflowTrackingServerUrlResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AuthorizedUrl` | string | length 0..2048 | A presigned URL with an authorization token. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `CreatePresignedNotebookInstanceUrl`

- Returns a URL that you can use to connect to the Jupyter server from a notebook instance. In the SageMaker AI console, when you choose `Open` next to a notebook instance, SageMaker AI opens a new tab showing the Jupyter server home page from the notebook instance. The console uses this API to get the URL and show the page.<br>The IAM role or user used to call this API defines the permissions to access the notebook instance. Once the presigned URL is created, no additional permission is required to access this URL. IAM authorization policies for this API are also enforced for every HTTP request and WebSocket frame that attempts to connect to the notebook instance.<br>You can restrict access to this API and to the URL that it returns to a list of IP addresses that you specify. Use the `NotIpAddress` condition operator and the `aws:SourceIP` condition context key to specify the list of IP addresses that you want to have access to the notebook instance. For more information, see [Limit Access to a Notebook Instance by IP Address](https://docs.aws.amazon.com/sagemaker/latest/dg/security_iam_id-based-policy-examples.html#nbi-ip-filter).<br>Note:<br>The URL that you get from a call to [CreatePresignedNotebookInstanceUrl](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreatePresignedNotebookInstanceUrl.html) is valid only for 5 minutes. If you try to use the URL after the 5-minute limit expires, you are directed to the Amazon Web Services console sign-in page.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreatePresignedNotebookInstanceUrl`
- CLI: `aws sagemaker create-presigned-notebook-instance-url`
- boto3: `create_presigned_notebook_instance_url` (client `sagemaker`)
- IAM actions: `sagemaker:CreatePresignedNotebookInstanceUrl`

Request (`CreatePresignedNotebookInstanceUrlInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NotebookInstanceName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the notebook instance. |
| `SessionExpirationDurationInSeconds` | integer | no | range 1800..43200 | The duration of the session, in seconds. The default is 12 hours. |

Response (`CreatePresignedNotebookInstanceUrlOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AuthorizedUrl` | string |  | A JSON object that contains the URL string. |

### `CreateProcessingJob`

- Creates a processing job.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateProcessingJob`
- CLI: `aws sagemaker create-processing-job`
- boto3: `create_processing_job` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateProcessingJob`, `iam:PassRole`

Request (`CreateProcessingJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProcessingInputs` | list<[ProcessingInput](shapes-8.md#processinginput)> | no | length 0..10 | An array of inputs configuring the data to download into the processing container. |
| `ProcessingOutputConfig` | [ProcessingOutputConfig](shapes-8.md#processingoutputconfig) | no |  | Output configuration for the processing job. |
| `ProcessingJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the processing job. The name must be unique within an Amazon Web Services Region in the Amazon Web Services account. |
| `ProcessingResources` | [ProcessingResources](shapes-7.md#processingresources) | yes |  | Identifies the resources, ML compute instances, and ML storage volumes to deploy for a processing job. In distributed training, you specify more than one instance. |
| `StoppingCondition` | [ProcessingStoppingCondition](shapes-8.md#processingstoppingcondition) | no |  | The time limit for how long the processing job is allowed to run. |
| `AppSpecification` | [AppSpecification](shapes-1.md#appspecification) | yes |  | Configures the processing job to run a specified Docker container image. |
| `Environment` | map<string, string> | no | length 0..100 | The environment variables to set in the Docker container. Up to 100 key and values entries in the map are supported.<br>Important:<br>Do not include any security-sensitive information including account access IDs, secrets, or tokens in any environment fields. As part of the shared responsibility model, you are responsible for any potential exposure, unauthorized access, or compromise of your sensitive data if caused by security-sensitive information included in the request environment variable or plain text fields. |
| `NetworkConfig` | [NetworkConfig](shapes-12.md#networkconfig) | no |  | Networking options for a processing job, such as whether to allow inbound and outbound network calls to and from processing containers, and the VPC subnets and security groups to use for VPC-enabled processing jobs. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of an IAM role that Amazon SageMaker can assume to perform tasks on your behalf. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | (Optional) An array of key-value pairs. For more information, see [Using Cost Allocation Tags](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html#allocation-whatURL) in the Amazon Web Services Billing and Cost Management User Guide.<br>Important:<br>Do not include any security-sensitive information including account access IDs, secrets, or tokens in any tags. As part of the shared responsibility model, you are responsible for any potential exposure, unauthorized access, or compromise of your sensitive data if caused by security-sensitive information included in the request tag variable or plain text fields. |
| `ExperimentConfig` | [ExperimentConfig](shapes-4.md#experimentconfig) | no |  |  |

Response (`CreateProcessingJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProcessingJobArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:processing-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the processing job. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `CreateProject`

- Creates a machine learning (ML) project. You can create the following types of projects:<br>- `CLASSIC` - A project that contains one or more templates that set up an ML pipeline from training to deploying an approved model. To create a `CLASSIC` project, specify `ServiceCatalogProvisioningDetails` or `TemplateProviders`.<br>- `STANDARD` - A project that SageMaker sets up with an Amazon Web Services CodeCommit repository and a leaderboard. To create a `STANDARD` project, specify `ProjectConfig`.<br>`STANDARD` projects are available only in the US East (N. Virginia) and US West (Oregon) Regions.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateProject`
- CLI: `aws sagemaker create-project`
- boto3: `create_project` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateProject`, `iam:PassRole`

Request (`CreateProjectInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectName` | string | yes | length 1..32; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,31}$` | The name of the project. |
| `ProjectDescription` | string | no | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | A description for the project. |
| `ServiceCatalogProvisioningDetails` | [ServiceCatalogProvisioningDetails](shapes-9.md#servicecatalogprovisioningdetails) | no |  | The product ID and provisioning artifact ID to provision a service catalog. The provisioning artifact ID will default to the latest provisioning artifact ID of the product, if you don't provide the provisioning artifact ID. For more information, see [What is Amazon Web Services Service Catalog](https://docs.aws.amazon.com/servicecatalog/latest/adminguide/introduction.html). |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | An array of key-value pairs that you want to use to organize and track your Amazon Web Services resource costs. For more information, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in the Amazon Web Services General Reference Guide. |
| `TemplateProviders` | list<[CreateTemplateProvider](shapes-3.md#createtemplateprovider)> | no | length 1..1 | An array of template provider configurations for creating infrastructure resources for the project. |
| `ProjectConfig` | [ProjectConfig](shapes-8.md#projectconfig) | no |  | The configuration for a `STANDARD` project. Specify this to create a `STANDARD` project. You can't specify `ProjectConfig` together with `ServiceCatalogProvisioningDetails` or `TemplateProviders`. |

Response (`CreateProjectOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProjectArn` | string | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:project/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the project. |
| `ProjectId` | string | length 1..20; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The ID of the new project. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateSpace`

- Creates a private space or a space used for real time collaboration in a domain.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateSpace`
- CLI: `aws sagemaker create-space`
- boto3: `create_space` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateSpace`

Request (`CreateSpaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainId` | string | yes | length 0..63; pattern `^d-(-*[a-z0-9]){1,61}$` | The ID of the associated domain. |
| `SpaceName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the space. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | Tags to associated with the space. Each tag consists of a key and an optional value. Tag keys must be unique for each resource. Tags are searchable using the `Search` API. |
| `SpaceSettings` | [SpaceSettings](shapes-9.md#spacesettings) | no |  | A collection of space settings. |
| `OwnershipSettings` | [OwnershipSettings](shapes-7.md#ownershipsettings) | no |  | A collection of ownership settings. |
| `SpaceSharingSettings` | [SpaceSharingSettings](shapes-9.md#spacesharingsettings) | no |  | A collection of space sharing settings. |
| `SpaceDisplayName` | string | no | length 0..64; pattern `^(?!\s*$).+$` | The name of the space that appears in the SageMaker Studio UI. |

Response (`CreateSpaceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SpaceArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:space/` | The space's Amazon Resource Name (ARN). |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateStudioLifecycleConfig`

- Creates a new Amazon SageMaker AI Studio Lifecycle Configuration.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateStudioLifecycleConfig`
- CLI: `aws sagemaker create-studio-lifecycle-config`
- boto3: `create_studio_lifecycle_config` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateStudioLifecycleConfig`

Request (`CreateStudioLifecycleConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StudioLifecycleConfigName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the Amazon SageMaker AI Studio Lifecycle Configuration to create. |
| `StudioLifecycleConfigContent` | string | yes | length 1..16384; pattern `^[\S\s]+$` | The content of your Amazon SageMaker AI Studio Lifecycle Configuration script. This content must be base64 encoded. |
| `StudioLifecycleConfigAppType` | [StudioLifecycleConfigAppType](shapes-10.md#studiolifecycleconfigapptype) | yes |  | The App type that the Lifecycle Configuration is attached to. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | Tags to be associated with the Lifecycle Configuration. Each tag consists of a key and an optional value. Tag keys must be unique per resource. Tags are searchable using the Search API. |

Response (`CreateStudioLifecycleConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `StudioLifecycleConfigArn` | string | length 0..256; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:studio-lifecycle-config/.*\|None)$` | The ARN of your created Lifecycle Configuration. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse)

### `CreateTrainingJob`

- Starts a model training job. After training completes, SageMaker saves the resulting model artifacts to an Amazon S3 location that you specify.<br>If you choose to host your model using SageMaker hosting services, you can use the resulting model artifacts as part of the model. You can also use the artifacts in a machine learning service other than SageMaker, provided that you know how to use them for inference.<br>In the request body, you provide the following:<br>- `AlgorithmSpecification` - Identifies the training algorithm to use.<br>- `HyperParameters` - Specify these algorithm-specific parameters to enable the estimation of model parameters during training. Hyperparameters can be tuned to optimize this learning process. For a list of hyperparameters for each training algorithm provided by SageMaker, see [Algorithms](https://docs.aws.amazon.com/sagemaker/latest/dg/algos.html).<br>Important:<br>Do not include any security-sensitive information including account access IDs, secrets, or tokens in any hyperparameter fields. As part of the shared responsibility model, you are responsible for any potential exposure, unauthorized access, or compromise of your sensitive data if caused by security-sensitive information included in the request hyperparameter variable or plain text fields.<br>- `InputDataConfig` - Describes the input required by the training job and the Amazon S3, EFS, or FSx location where it is stored.<br>- `OutputDataConfig` - Identifies the Amazon S3 bucket where you want SageMaker to save the results of model training.<br>- `ResourceConfig` - Identifies the resources, ML compute instances, and ML storage volumes to deploy for model training. In distributed training, you specify more than one instance.<br>- `EnableManagedSpotTraining` - Optimize the cost of training machine learning models by up to 80% by using Amazon EC2 Spot instances. For more information, see [Managed Spot Training](https://docs.aws.amazon.com/sagemaker/latest/dg/model-managed-spot-training.html).<br>- `RoleArn` - The Amazon Resource Name (ARN) that SageMaker assumes to perform tasks on your behalf during model training. You must grant this role the necessary permissions so that SageMaker can successfully complete model training.<br>- `StoppingCondition` - To help cap training costs, use `MaxRuntimeInSeconds` to set a time limit for training. Use `MaxWaitTimeInSeconds` to specify how long a managed spot training job has to complete.<br>- `Environment` - The environment variables to set in the Docker container.<br>Important:<br>Do not include any security-sensitive information including account access IDs, secrets, or tokens in any environment fields. As part of the shared responsibility model, you are responsible for any potential exposure, unauthorized access, or compromise of your sensitive data if caused by security-sensitive information included in the request environment variable or plain text fields.<br>- `RetryStrategy` - The number of times to retry the job when the job fails due to an `InternalServerError`.<br>For more information about SageMaker, see [How It Works](https://docs.aws.amazon.com/sagemaker/latest/dg/how-it-works.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateTrainingJob`
- CLI: `aws sagemaker create-training-job`
- boto3: `create_training_job` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateTrainingJob`, `iam:PassRole`

Request (`CreateTrainingJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrainingJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the training job. The name must be unique within an Amazon Web Services Region in an Amazon Web Services account. |
| `HyperParameters` | map<string, string> | no | length 0..100 | Algorithm-specific parameters that influence the quality of the model. You set hyperparameters before you start the learning process. For a list of hyperparameters for each training algorithm provided by SageMaker, see [Algorithms](https://docs.aws.amazon.com/sagemaker/latest/dg/algos.html).<br>You can specify a maximum of 100 hyperparameters. Each hyperparameter is a key-value pair. Each key and value is limited to 256 characters, as specified by the `Length Constraint`.<br>Important:<br>Do not include any security-sensitive information including account access IDs, secrets, or tokens in any hyperparameter fields. As part of the shared responsibility model, you are responsible for any potential exposure, unauthorized access, or compromise of your sensitive data if caused by any security-sensitive information included in the request hyperparameter variable or plain text fields. |
| `AlgorithmSpecification` | [AlgorithmSpecification](shapes-10.md#algorithmspecification) | no |  | The registry path of the Docker image that contains the training algorithm and algorithm-specific metadata, including the input mode. For more information about algorithms provided by SageMaker, see [Algorithms](https://docs.aws.amazon.com/sagemaker/latest/dg/algos.html). For information about providing your own algorithms, see [Using Your Own Algorithms with Amazon SageMaker](https://docs.aws.amazon.com/sagemaker/latest/dg/your-algorithms.html). |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of an IAM role that SageMaker can assume to perform tasks on your behalf.<br>During model training, SageMaker needs your permission to read input data from an S3 bucket, download a Docker image that contains training code, write model artifacts to an S3 bucket, write logs to Amazon CloudWatch Logs, and publish metrics to Amazon CloudWatch. You grant permissions for all of these tasks to an IAM role. For more information, see [SageMaker Roles](https://docs.aws.amazon.com/sagemaker/latest/dg/sagemaker-roles.html).<br>Note:<br>To be able to pass this role to SageMaker, the caller of this API must have the `iam:PassRole` permission. |
| `InputDataConfig` | list<[Channel](shapes-10.md#channel)> | no | length 1..20 | An array of `Channel` objects. Each channel is a named input source. `InputDataConfig` describes the input data and its location.<br>Algorithms can accept input data from one or more channels. For example, an algorithm might have two channels of input data, `training_data` and `validation_data`. The configuration for each channel provides the S3, EFS, or FSx location where the input data is stored. It also provides information about the stored data: the MIME type, compression method, and whether the data is wrapped in RecordIO format.<br>Depending on the input mode that the algorithm supports, SageMaker either copies input data files from an S3 bucket to a local directory in the Docker container, or makes it available as input streams. For example, if you specify an EFS location, input data files are available as input streams. They do not need to be downloaded.<br>Your input must be in the same Amazon Web Services region as your training job. |
| `OutputDataConfig` | [OutputDataConfig](shapes-7.md#outputdataconfig) | yes |  | Specifies the path to the S3 location where you want to store model artifacts. SageMaker creates subfolders for the artifacts. |
| `ResourceConfig` | [ResourceConfig](shapes-10.md#resourceconfig) | no |  | The resources, including the ML compute instances and ML storage volumes, to use for model training.<br>ML storage volumes store model artifacts and incremental states. Training algorithms might also use ML storage volumes for scratch space. If you want SageMaker to use the ML storage volume to store the training data, choose `File` as the `TrainingInputMode` in the algorithm specification. For distributed training algorithms, specify an instance count greater than 1. |
| `VpcConfig` | [VpcConfig](shapes-12.md#vpcconfig) | no |  | A [VpcConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_VpcConfig.html) object that specifies the VPC that you want your training job to connect to. Control access to and from your training container by configuring the VPC. For more information, see [Protect Training Jobs by Using an Amazon Virtual Private Cloud](https://docs.aws.amazon.com/sagemaker/latest/dg/train-vpc.html). |
| `StoppingCondition` | [StoppingCondition](shapes-10.md#stoppingcondition) | no |  | Specifies a limit to how long a model training job can run. It also specifies how long a managed Spot training job has to complete. When the job reaches the time limit, SageMaker ends the training job. Use this API to cap model training costs.<br>To stop a job, SageMaker sends the algorithm the `SIGTERM` signal, which delays job termination for 120 seconds. Algorithms can use this 120-second window to save the model artifacts, so the results of training are not lost. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | An array of key-value pairs. You can use tags to categorize your Amazon Web Services resources in different ways, for example, by purpose, owner, or environment. For more information, see [Tagging Amazon Web Services Resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html).<br>Important:<br>Do not include any security-sensitive information including account access IDs, secrets, or tokens in any tags. As part of the shared responsibility model, you are responsible for any potential exposure, unauthorized access, or compromise of your sensitive data if caused by any security-sensitive information included in the request tag variable or plain text fields. |
| `EnableNetworkIsolation` | boolean | no |  | Isolates the training container. No inbound or outbound network calls can be made, except for calls between peers within a training cluster for distributed training. If you enable network isolation for training jobs that are configured to use a VPC, SageMaker downloads and uploads customer data and model artifacts through the specified VPC, but the training container does not have network access. |
| `EnableInterContainerTrafficEncryption` | boolean | no |  | To encrypt all communications between ML compute instances in distributed training, choose `True`. Encryption provides greater security for distributed training, but training might take longer. How long it takes depends on the amount of communication between compute instances, especially if you use a deep learning algorithm in distributed training. For more information, see [Protect Communications Between ML Compute Instances in a Distributed Training Job](https://docs.aws.amazon.com/sagemaker/latest/dg/train-encrypt.html). |
| `EnableManagedSpotTraining` | boolean | no |  | To train models using managed spot training, choose `True`. Managed spot training provides a fully managed and scalable infrastructure for training machine learning models. this option is useful when training jobs can be interrupted and when there is flexibility when the training job is run.<br>The complete and intermediate results of jobs are stored in an Amazon S3 bucket, and can be used as a starting point to train models incrementally. Amazon SageMaker provides metrics and logs in CloudWatch. They can be used to see when managed spot training jobs are running, interrupted, resumed, or completed. |
| `CheckpointConfig` | [CheckpointConfig](shapes-2.md#checkpointconfig) | no |  | Contains information about the output location for managed spot training checkpoint data. |
| `DebugHookConfig` | [DebugHookConfig](shapes-3.md#debughookconfig) | no |  |  |
| `DebugRuleConfigurations` | list<[DebugRuleConfiguration](shapes-7.md#debugruleconfiguration)> | no | length 0..20 | Configuration information for Amazon SageMaker Debugger rules for debugging output tensors. |
| `TensorBoardOutputConfig` | [TensorBoardOutputConfig](shapes-10.md#tensorboardoutputconfig) | no |  |  |
| `ExperimentConfig` | [ExperimentConfig](shapes-4.md#experimentconfig) | no |  |  |
| `ProfilerConfig` | [ProfilerConfig](shapes-8.md#profilerconfig) | no |  |  |
| `ProfilerRuleConfigurations` | list<[ProfilerRuleConfiguration](shapes-8.md#profilerruleconfiguration)> | no | length 0..20 | Configuration information for Amazon SageMaker Debugger rules for profiling system and framework metrics. |
| `Environment` | map<string, string> | no | length 0..100 | The environment variables to set in the Docker container.<br>Important:<br>Do not include any security-sensitive information including account access IDs, secrets, or tokens in any environment fields. As part of the shared responsibility model, you are responsible for any potential exposure, unauthorized access, or compromise of your sensitive data if caused by security-sensitive information included in the request environment variable or plain text fields. |
| `RetryStrategy` | [RetryStrategy](shapes-9.md#retrystrategy) | no |  | The number of times to retry the job when the job fails due to an `InternalServerError`. |
| `RemoteDebugConfig` | [RemoteDebugConfig](shapes-8.md#remotedebugconfig) | no |  | Configuration for remote debugging. To learn more about the remote debugging functionality of SageMaker, see [Access a training container through Amazon Web Services Systems Manager (SSM) for remote debugging](https://docs.aws.amazon.com/sagemaker/latest/dg/train-remote-debugging.html). |
| `InfraCheckConfig` | [InfraCheckConfig](shapes-5.md#infracheckconfig) | no |  | Contains information about the infrastructure health check configuration for the training job. |
| `SessionChainingConfig` | [SessionChainingConfig](shapes-9.md#sessionchainingconfig) | no |  | Contains information about attribute-based access control (ABAC) for the training job. |
| `ServerlessJobConfig` | [ServerlessJobConfig](shapes-9.md#serverlessjobconfig) | no |  | The configuration for serverless training jobs. |
| `MlflowConfig` | [MlflowConfig](shapes-6.md#mlflowconfig) | no |  | The MLflow configuration using SageMaker managed MLflow. |
| `ModelPackageConfig` | [ModelPackageConfig](shapes-6.md#modelpackageconfig) | no |  | The configuration for the model package. |
| `DetailedObservabilityConfig` | [DetailedObservabilityConfig](shapes-12.md#detailedobservabilityconfig) | no |  | The configuration for detailed metrics that SageMaker collects from the instances of the training job and publishes to Amazon CloudWatch as OpenTelemetry metrics. SageMaker collects only the metric groups that you specify. |

Response (`CreateTrainingJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrainingJobArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:training-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the training job. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `CreateTrainingPlan`

- Creates a new training plan in SageMaker to reserve compute capacity.<br>Amazon SageMaker Training Plan is a capability within SageMaker that allows customers to reserve and manage GPU capacity for large-scale AI model training. It provides a way to secure predictable access to computational resources within specific timelines and budgets, without the need to manage underlying infrastructure.<br>How it works<br>Plans can be created for specific resources such as SageMaker Training Jobs or SageMaker HyperPod clusters, automatically provisioning resources, setting up infrastructure, executing workloads, and handling infrastructure failures.<br>After you create a plan, you can associate it with more target resources by using [UpdateTrainingPlan](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_UpdateTrainingPlan.html), so that several types of workloads can use one plan's capacity.<br>Plan creation workflow<br>- Users search for available plan offerings based on their requirements (e.g., instance type, count, start time, duration) using the `[SearchTrainingPlanOfferings](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_SearchTrainingPlanOfferings.html)` API operation.<br>- They create a plan that best matches their needs using the ID of the plan offering they want to use.<br>- After successful upfront payment, the plan's status becomes `Scheduled`.<br>- The plan can be used to:<br>- Queue training jobs.<br>- Allocate to an instance group of a SageMaker HyperPod cluster.<br>- When the plan start date arrives, it becomes `Active`. Based on available reserved capacity:<br>- Training jobs are launched.<br>- Instance groups are provisioned.<br>Plan composition<br>A plan can consist of one or more Reserved Capacities, each defined by a specific instance type, quantity, Availability Zone, duration, and start and end times. For more information about Reserved Capacity, see `[ReservedCapacitySummary](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ReservedCapacitySummary.html)`.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateTrainingPlan`
- CLI: `aws sagemaker create-training-plan`
- boto3: `create_training_plan` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateReservedCapacity`, `sagemaker:CreateTrainingPlan`

Request (`CreateTrainingPlanRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrainingPlanName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,63}$` | The name of the training plan to create. |
| `TrainingPlanOfferingId` | string | yes | length 1..256; pattern `^[a-z0-9\-]+$` | The unique identifier of the training plan offering to use for creating this plan. |
| `SpareInstanceCountPerUltraServer` | integer | no | range 0.. | Number of spare instances to reserve per UltraServer for enhanced resiliency. Default is 1. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | An array of key-value pairs to apply to this training plan. |

Response (`CreateTrainingPlanResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrainingPlanArn` | string | length 50..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:training-plan/` | The Amazon Resource Name (ARN); of the created training plan. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `CreateTrainingSession`

- Creates a training session in Amazon SageMaker. A training session provisions compute resources for fine-tuning a foundation model using Low-Rank Adaptation (LoRA). After the session is created, you can submit training operations and sample inference requests through the Amazon SageMaker Training Session Runtime API.<br>The following operations are related to `CreateTrainingSession`:<br>- `DescribeTrainingSession`<br>- `ListTrainingSessions`<br>- `StopTrainingSession`<br>- `DeleteTrainingSession`
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateTrainingSession`
- CLI: `aws sagemaker create-training-session`
- boto3: `create_training_session` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateTrainingSession`, `iam:PassRole`

Request (`CreateTrainingSessionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrainingSessionName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the training session. |
| `ModelPackageGroupArn` | string | no | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:model-package-group/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the model package group where checkpoints and fine-tuned model artifacts are published. |
| `LoraConfig` | [LoraConfig](shapes-5.md#loraconfig) | yes |  | The Low-Rank Adaptation (LoRA) configuration for the training session, including the rank and alpha parameters. |
| `RoleArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role that Amazon SageMaker assumes to access resources on your behalf. The role must have permissions to access the output S3 path and model package group. |
| `VpcConfig` | [VpcConfig](shapes-12.md#vpcconfig) | no |  | The Virtual Private Cloud (VPC) configuration for the training session. Specify subnets and security groups to run the training session in your VPC. |
| `ModelConfig` | [TrainingSessionModelConfig](shapes-10.md#trainingsessionmodelconfig) | yes |  | The configuration for the base model, including the model ARN and end-user license agreement (EULA) acceptance. |
| `OutputConfig` | [TrainingSessionOutputConfig](shapes-11.md#trainingsessionoutputconfig) | yes |  | The output configuration for the training session, including the S3 location and optional encryption settings. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | An array of key-value pairs to apply to the training session as tags. For more information, see [Tagging Amazon Web Services Resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html). |

Response (`CreateTrainingSessionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrainingSessionArn` | string | length 0..256; pattern `^arn:(aws[a-z\-]*):sagemaker:[a-z0-9\-]+:[0-9]{12}:training-session/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the training session. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `CreateTransformJob`

- Starts a transform job. A transform job uses a trained model to get inferences on a dataset and saves these results to an Amazon S3 location that you specify.<br>To perform batch transformations, you create a transform job and use the data that you have readily available.<br>In the request body, you provide the following:<br>- `TransformJobName` - Identifies the transform job. The name must be unique within an Amazon Web Services Region in an Amazon Web Services account.<br>- `ModelName` - Identifies the model to use. `ModelName` must be the name of an existing Amazon SageMaker model in the same Amazon Web Services Region and Amazon Web Services account. For information on creating a model, see [CreateModel](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateModel.html).<br>- `TransformInput` - Describes the dataset to be transformed and the Amazon S3 location where it is stored.<br>- `TransformOutput` - Identifies the Amazon S3 location where you want Amazon SageMaker to save the results from the transform job.<br>- `TransformResources` - Identifies the ML compute instances and AMI image versions for the transform job.<br>For more information about how batch transformation works, see [Batch Transform](https://docs.aws.amazon.com/sagemaker/latest/dg/batch-transform.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateTransformJob`
- CLI: `aws sagemaker create-transform-job`
- boto3: `create_transform_job` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateTransformJob`, `iam:PassRole`

Request (`CreateTransformJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TransformJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the transform job. The name must be unique within an Amazon Web Services Region in an Amazon Web Services account. |
| `ModelName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | The name of the model that you want to use for the transform job. `ModelName` must be the name of an existing Amazon SageMaker model within an Amazon Web Services Region in an Amazon Web Services account. |
| `MaxConcurrentTransforms` | integer | no | range 0.. | The maximum number of parallel requests that can be sent to each instance in a transform job. If `MaxConcurrentTransforms` is set to `0` or left unset, Amazon SageMaker checks the optional execution-parameters to determine the settings for your chosen algorithm. If the execution-parameters endpoint is not enabled, the default value is `1`. For more information on execution-parameters, see [How Containers Serve Requests](https://docs.aws.amazon.com/sagemaker/latest/dg/your-algorithms-batch-code.html#your-algorithms-batch-code-how-containe-serves-requests). For built-in algorithms, you don't need to set a value for `MaxConcurrentTransforms`. |
| `ModelClientConfig` | [ModelClientConfig](shapes-6.md#modelclientconfig) | no |  | Configures the timeout and maximum number of retries for processing a transform job invocation. |
| `MaxPayloadInMB` | integer | no | range 0.. | The maximum allowed size of the payload, in MB. A payload is the data portion of a record (without metadata). The value in `MaxPayloadInMB` must be greater than, or equal to, the size of a single record. To estimate the size of a record in MB, divide the size of your dataset by the number of records. To ensure that the records fit within the maximum payload size, we recommend using a slightly larger value. The default value is `6` MB.<br>The value of `MaxPayloadInMB` cannot be greater than 100 MB. If you specify the `MaxConcurrentTransforms` parameter, the value of `(MaxConcurrentTransforms * MaxPayloadInMB)` also cannot exceed 100 MB.<br>For cases where the payload might be arbitrarily large and is transmitted using HTTP chunked encoding, set the value to `0`. This feature works only in supported algorithms. Currently, Amazon SageMaker built-in algorithms do not support HTTP chunked encoding. |
| `BatchStrategy` | [BatchStrategy](shapes-2.md#batchstrategy) | no |  | Specifies the number of records to include in a mini-batch for an HTTP inference request. A record is a single unit of input data that inference can be made on. For example, a single line in a CSV file is a record.<br>To enable the batch strategy, you must set the `SplitType` property to `Line`, `RecordIO`, or `TFRecord`.<br>To use only one record when making an HTTP invocation request to a container, set `BatchStrategy` to `SingleRecord` and `SplitType` to `Line`.<br>To fit as many records in a mini-batch as can fit within the `MaxPayloadInMB` limit, set `BatchStrategy` to `MultiRecord` and `SplitType` to `Line`. |
| `Environment` | map<string, string> | no | length 0..16 | The environment variables to set in the Docker container. Don't include any sensitive data in your environment variables. We support up to 16 key and values entries in the map. |
| `TransformInput` | [TransformInput](shapes-11.md#transforminput) | yes |  | Describes the input source and the way the transform job consumes it. |
| `TransformOutput` | [TransformOutput](shapes-11.md#transformoutput) | yes |  | Describes the results of the transform job. |
| `DataCaptureConfig` | [BatchDataCaptureConfig](shapes-2.md#batchdatacaptureconfig) | no |  | Configuration to control how SageMaker captures inference data. |
| `TransformResources` | [TransformResources](shapes-11.md#transformresources) | yes |  | Describes the resources, including ML instance types and ML instance count, to use for the transform job. |
| `DataProcessing` | [DataProcessing](shapes-5.md#dataprocessing) | no |  | The data structure used to specify the data to be used for inference in a batch transform job and to associate the data that is relevant to the prediction results in the output. The input filter provided allows you to exclude input data that is not needed for inference in a batch transform job. The output filter provided allows you to include input data relevant to interpreting the predictions in the output from the job. For more information, see [Associate Prediction Results with their Corresponding Input Records](https://docs.aws.amazon.com/sagemaker/latest/dg/batch-transform-data-processing.html). |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | (Optional) An array of key-value pairs. For more information, see [Using Cost Allocation Tags](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html#allocation-what) in the Amazon Web Services Billing and Cost Management User Guide. |
| `ExperimentConfig` | [ExperimentConfig](shapes-4.md#experimentconfig) | no |  |  |

Response (`CreateTransformJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TransformJobArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:transform-job/` | The Amazon Resource Name (ARN) of the transform job. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `CreateTrial`

- Creates an SageMaker trial. A trial is a set of steps called trial components that produce a machine learning model. A trial is part of a single SageMaker experiment.<br>When you use SageMaker Studio or the SageMaker Python SDK, all experiments, trials, and trial components are automatically tracked, logged, and indexed. When you use the Amazon Web Services SDK for Python (Boto), you must use the logging APIs provided by the SDK.<br>You can add tags to a trial and then use the [Search](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_Search.html) API to search for the tags.<br>To get a list of all your trials, call the [ListTrials](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ListTrials.html) API. To view a trial's properties, call the [DescribeTrial](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeTrial.html) API. To create a trial component, call the [CreateTrialComponent](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateTrialComponent.html) API.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateTrial`
- CLI: `aws sagemaker create-trial`
- boto3: `create_trial` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateTrial`

Request (`CreateTrialRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrialName` | string | yes | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the trial. The name must be unique in your Amazon Web Services account and is not case-sensitive. |
| `DisplayName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the trial as displayed. The name doesn't need to be unique. If `DisplayName` isn't specified, `TrialName` is displayed. |
| `ExperimentName` | string | yes | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the experiment to associate the trial with. |
| `MetadataProperties` | [MetadataProperties](shapes-5.md#metadataproperties) | no |  |  |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | A list of tags to associate with the trial. You can use [Search](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_Search.html) API to search on the tags. |

Response (`CreateTrialResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrialArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:experiment-trial/` | The Amazon Resource Name (ARN) of the trial. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `CreateTrialComponent`

- Creates a trial component, which is a stage of a machine learning trial. A trial is composed of one or more trial components. A trial component can be used in multiple trials.<br>Trial components include pre-processing jobs, training jobs, and batch transform jobs.<br>When you use SageMaker Studio or the SageMaker Python SDK, all experiments, trials, and trial components are automatically tracked, logged, and indexed. When you use the Amazon Web Services SDK for Python (Boto), you must use the logging APIs provided by the SDK.<br>You can add tags to a trial component and then use the [Search](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_Search.html) API to search for the tags.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateTrialComponent`
- CLI: `aws sagemaker create-trial-component`
- boto3: `create_trial_component` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateTrialComponent`

Request (`CreateTrialComponentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrialComponentName` | string | yes | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the component. The name must be unique in your Amazon Web Services account and is not case-sensitive. |
| `DisplayName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the component as displayed. The name doesn't need to be unique. If `DisplayName` isn't specified, `TrialComponentName` is displayed. |
| `Status` | [TrialComponentStatus](shapes-11.md#trialcomponentstatus) | no |  | The status of the component. States include:<br>- InProgress<br>- Completed<br>- Failed |
| `StartTime` | timestamp | no |  | When the component started. |
| `EndTime` | timestamp | no |  | When the component ended. |
| `Parameters` | map<string, [TrialComponentParameterValue](shapes-11.md#trialcomponentparametervalue)> | no | length 0..300 | The hyperparameters for the component. |
| `InputArtifacts` | map<string, [TrialComponentArtifact](shapes-11.md#trialcomponentartifact)> | no | length 0..60 | The input artifacts for the component. Examples of input artifacts are datasets, algorithms, hyperparameters, source code, and instance types. |
| `OutputArtifacts` | map<string, [TrialComponentArtifact](shapes-11.md#trialcomponentartifact)> | no | length 0..60 | The output artifacts for the component. Examples of output artifacts are metrics, snapshots, logs, and images. |
| `MetadataProperties` | [MetadataProperties](shapes-5.md#metadataproperties) | no |  |  |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | A list of tags to associate with the component. You can use [Search](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_Search.html) API to search on the tags. |

Response (`CreateTrialComponentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrialComponentArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:experiment-trial-component/` | The Amazon Resource Name (ARN) of the trial component. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateUserProfile`

- Creates a user profile. A user profile represents a single user within a domain, and is the main way to reference a "person" for the purposes of sharing, reporting, and other user-oriented features. This entity is created when a user onboards to a domain. If an administrator invites a person by email or imports them from IAM Identity Center, a user profile is automatically created. A user profile is the primary holder of settings for an individual user and has a reference to the user's private Amazon Elastic File System home directory.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateUserProfile`
- CLI: `aws sagemaker create-user-profile`
- boto3: `create_user_profile` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateUserProfile`, `iam:PassRole`

Request (`CreateUserProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainId` | string | yes | length 0..63; pattern `^d-(-*[a-z0-9]){1,61}$` | The ID of the associated Domain. |
| `UserProfileName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | A name for the UserProfile. This value is not case sensitive. |
| `SingleSignOnUserIdentifier` | string | no | pattern `^UserName$` | A specifier for the type of value specified in SingleSignOnUserValue. Currently, the only supported value is "UserName". If the Domain's AuthMode is IAM Identity Center, this field is required. If the Domain's AuthMode is not IAM Identity Center, this field cannot be specified. |
| `SingleSignOnUserValue` | string | no | length 0..256 | The username of the associated Amazon Web Services Single Sign-On User for this UserProfile. If the Domain's AuthMode is IAM Identity Center, this field is required, and must match a valid username of a user in your directory. If the Domain's AuthMode is not IAM Identity Center, this field cannot be specified. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | Each tag consists of a key and an optional value. Tag keys must be unique per resource.<br>Tags that you specify for the User Profile are also added to all Apps that the User Profile launches. |
| `UserSettings` | [UserSettings](shapes-12.md#usersettings) | no |  | A collection of settings. |

Response (`CreateUserProfileResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UserProfileArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:user-profile/` | The user profile Amazon Resource Name (ARN). |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `CreateWorkforce`

- Use this operation to create a workforce. This operation will return an error if a workforce already exists in the Amazon Web Services Region that you specify. You can only create one workforce in each Amazon Web Services Region per Amazon Web Services account.<br>If you want to create a new workforce in an Amazon Web Services Region where a workforce already exists, use the [DeleteWorkforce](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DeleteWorkforce.html) API operation to delete the existing workforce and then use `CreateWorkforce` to create a new workforce.<br>To create a private workforce using Amazon Cognito, you must specify a Cognito user pool in `CognitoConfig`. You can also create an Amazon Cognito workforce using the Amazon SageMaker console. For more information, see [Create a Private Workforce (Amazon Cognito)](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-workforce-create-private.html).<br>To create a private workforce using your own OIDC Identity Provider (IdP), specify your IdP configuration in `OidcConfig`. Your OIDC IdP must support groups because groups are used by Ground Truth and Amazon A2I to create work teams. For more information, see [Create a Private Workforce (OIDC IdP)](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-workforce-create-private-oidc.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateWorkforce`
- CLI: `aws sagemaker create-workforce`
- boto3: `create_workforce` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateWorkforce`

Request (`CreateWorkforceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CognitoConfig` | [CognitoConfig](shapes-3.md#cognitoconfig) | no |  | Use this parameter to configure an Amazon Cognito private workforce. A single Cognito workforce is created using and corresponds to a single [Amazon Cognito user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-identity-pools.html).<br>Do not use `OidcConfig` if you specify values for `CognitoConfig`. |
| `OidcConfig` | [OidcConfig](shapes-7.md#oidcconfig) | no |  | Use this parameter to configure a private workforce using your own OIDC Identity Provider.<br>Do not use `CognitoConfig` if you specify values for `OidcConfig`. |
| `SourceIpConfig` | [SourceIpConfig](shapes-9.md#sourceipconfig) | no |  |  |
| `WorkforceName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9]([a-zA-Z0-9\-]){0,62}$` | The name of the private workforce. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | An array of key-value pairs that contain metadata to help you categorize and organize our workforce. Each tag consists of a key and a value, both of which you define. |
| `WorkforceVpcConfig` | [WorkforceVpcConfigRequest](shapes-12.md#workforcevpcconfigrequest) | no |  | Use this parameter to configure a workforce using VPC. |
| `IpAddressType` | [WorkforceIpAddressType](shapes-12.md#workforceipaddresstype) | no |  | Use this parameter to specify whether you want `IPv4` only or `dualstack` (`IPv4` and `IPv6`) to support your labeling workforce. |

Response (`CreateWorkforceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WorkforceArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:workforce/` | The Amazon Resource Name (ARN) of the workforce. |

### `CreateWorkteam`

- Creates a new work team for labeling your data. A work team is defined by one or more Amazon Cognito user pools. You must first create the user pools before you can create a work team.<br>You cannot create more than 25 work teams in an account and region.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.CreateWorkteam`
- CLI: `aws sagemaker create-workteam`
- boto3: `create_workteam` (client `sagemaker`)
- IAM actions: `sagemaker:AddTags`, `sagemaker:CreateWorkteam`

Request (`CreateWorkteamRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkteamName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the work team. Use this name to identify the work team. |
| `WorkforceName` | string | no | length 1..63; pattern `^[a-zA-Z0-9]([a-zA-Z0-9\-]){0,62}$` | The name of the workforce. |
| `MemberDefinitions` | list<[MemberDefinition](shapes-7.md#memberdefinition)> | yes | length 1..10 | A list of `MemberDefinition` objects that contains objects that identify the workers that make up the work team.<br>Workforces can be created using Amazon Cognito or your own OIDC Identity Provider (IdP). For private workforces created using Amazon Cognito use `CognitoMemberDefinition`. For workforces created using your own OIDC identity provider (IdP) use `OidcMemberDefinition`. Do not provide input for both of these parameters in a single request.<br>For workforces created using Amazon Cognito, private work teams correspond to Amazon Cognito user groups within the user pool used to create a workforce. All of the `CognitoMemberDefinition` objects that make up the member definition must have the same `ClientId` and `UserPool` values. To add a Amazon Cognito user group to an existing worker pool, see Adding groups to a User Pool. For more information about user pools, see [Amazon Cognito User Pools](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-identity-pools.html).<br>For workforces created using your own OIDC IdP, specify the user groups that you want to include in your private work team in `OidcMemberDefinition` by listing those groups in `Groups`. |
| `Description` | string | yes | length 1..200; pattern `^.+$` | A description of the work team. |
| `NotificationConfiguration` | [NotificationConfiguration](shapes-7.md#notificationconfiguration) | no |  | Configures notification of workers regarding available or expiring work items. |
| `WorkerAccessConfiguration` | [WorkerAccessConfiguration](shapes-12.md#workeraccessconfiguration) | no |  | Use this optional parameter to constrain access to an Amazon S3 resource based on the IP address using supported IAM global condition keys. The Amazon S3 resource is accessed in the worker portal using a Amazon S3 presigned URL. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | no | length 0..50 | An array of key-value pairs.<br>For more information, see [Resource Tag](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-resource-tags.html) and [Using Cost Allocation Tags](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html#allocation-what) in the Amazon Web Services Billing and Cost Management User Guide. |

Response (`CreateWorkteamResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WorkteamArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:workteam/` | The Amazon Resource Name (ARN) of the work team. You can use this ARN to identify the work team. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `DeleteAIBenchmarkJob`

- Deletes the specified AI benchmark job.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteAIBenchmarkJob`
- CLI: `aws sagemaker delete-ai-benchmark-job`
- boto3: `delete_ai_benchmark_job` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteAIBenchmarkJob`

Request (`DeleteAIBenchmarkJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AIBenchmarkJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the AI benchmark job to delete. |

Response (`DeleteAIBenchmarkJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AIBenchmarkJobArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:ai-benchmark-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the deleted benchmark job. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteAIRecommendationJob`

- Deletes the specified AI recommendation job.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteAIRecommendationJob`
- CLI: `aws sagemaker delete-ai-recommendation-job`
- boto3: `delete_ai_recommendation_job` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteAIRecommendationJob`

Request (`DeleteAIRecommendationJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AIRecommendationJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the AI recommendation job to delete. |

Response (`DeleteAIRecommendationJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AIRecommendationJobArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:ai-recommendation-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the deleted recommendation job. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteAIWorkloadConfig`

- Deletes the specified AI workload configuration. You cannot delete a configuration that is referenced by an active benchmark job.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteAIWorkloadConfig`
- CLI: `aws sagemaker delete-ai-workload-config`
- boto3: `delete_ai_workload_config` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteAIWorkloadConfig`

Request (`DeleteAIWorkloadConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AIWorkloadConfigName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the AI workload configuration to delete. |

Response (`DeleteAIWorkloadConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AIWorkloadConfigArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:ai-workload-config/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the deleted AI workload configuration. |

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteAction`

- Deletes an action.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteAction`
- CLI: `aws sagemaker delete-action`
- boto3: `delete_action` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteAction`

Request (`DeleteActionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionName` | string | yes | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the action to delete. |

Response (`DeleteActionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ActionArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:action/` | The Amazon Resource Name (ARN) of the action. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteAlgorithm`

- Removes the specified algorithm from your account.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteAlgorithm`
- CLI: `aws sagemaker delete-algorithm`
- boto3: `delete_algorithm` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteAlgorithm`

Request (`DeleteAlgorithmInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlgorithmName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the algorithm to delete. |

Response: none

Errors: [`ConflictException`](shapes-3.md#conflictexception)

### `DeleteApp`

- Used to stop and delete an app.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteApp`
- CLI: `aws sagemaker delete-app`
- boto3: `delete_app` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteApp`

Request (`DeleteAppRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainId` | string | yes | length 0..63; pattern `^d-(-*[a-z0-9]){1,61}$` | The domain ID. |
| `UserProfileName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The user profile name. If this value is not set, then `SpaceName` must be set. |
| `SpaceName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the space. If this value is not set, then `UserProfileName` must be set. |
| `AppType` | [AppType](shapes-1.md#apptype) | yes |  | The type of app. |
| `AppName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the app. |

Response: none

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteAppImageConfig`

- Deletes an AppImageConfig.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteAppImageConfig`
- CLI: `aws sagemaker delete-app-image-config`
- boto3: `delete_app_image_config` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteAppImageConfig`

Request (`DeleteAppImageConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AppImageConfigName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the AppImageConfig to delete. |

Response: none

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteArtifact`

- Deletes an artifact. Either `ArtifactArn` or `Source` must be specified.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteArtifact`
- CLI: `aws sagemaker delete-artifact`
- boto3: `delete_artifact` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteArtifact`

Request (`DeleteArtifactRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArtifactArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:artifact/` | The Amazon Resource Name (ARN) of the artifact to delete. |
| `Source` | [ArtifactSource](shapes-1.md#artifactsource) | no |  | The URI of the source. |

Response (`DeleteArtifactResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ArtifactArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:artifact/` | The Amazon Resource Name (ARN) of the artifact. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteAssociation`

- Deletes an association.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteAssociation`
- CLI: `aws sagemaker delete-association`
- boto3: `delete_association` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteAssociation`

Request (`DeleteAssociationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:(experiment\|experiment-trial-component\|artifact\|action\|context)/` | The ARN of the source. |
| `DestinationArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:(experiment\|experiment-trial-component\|artifact\|action\|context)/` | The Amazon Resource Name (ARN) of the destination. |

Response (`DeleteAssociationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SourceArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:(experiment\|experiment-trial-component\|artifact\|action\|context)/` | The ARN of the source. |
| `DestinationArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:(experiment\|experiment-trial-component\|artifact\|action\|context)/` | The Amazon Resource Name (ARN) of the destination. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteCandidate`

- Deletes a candidate and all of its evaluation metrics from a leaderboard.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteCandidate`
- CLI: `aws sagemaker delete-candidate`
- boto3: `delete_candidate` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteCandidate`

Request (`DeleteCandidateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LeaderboardArn` | string | yes | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):sagemaker:[a-z0-9-]+:[0-9]{12}:leaderboard/[a-zA-Z0-9/_-]+$` | The Amazon Resource Name (ARN) of the leaderboard that the candidate belongs to. |
| `CandidateId` | string | yes | length 1..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-]{0,63}$` | The ID of the candidate to delete. |

Response (`DeleteCandidateResponse`):

(no members)

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteCluster`

- Delete a SageMaker HyperPod cluster.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteCluster`
- CLI: `aws sagemaker delete-cluster`
- boto3: `delete_cluster` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteCluster`

Request (`DeleteClusterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | yes | length 0..256; pattern `^((arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12})\|([a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}))$` | The string name or the Amazon Resource Name (ARN) of the SageMaker HyperPod cluster to delete. |

Response (`DeleteClusterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClusterArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the SageMaker HyperPod cluster to delete. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteClusterExtension`

- Deletes an extension from a SageMaker HyperPod cluster. SageMaker HyperPod removes the extension's software from every node in the cluster. While SageMaker HyperPod removes the extension, its status is `Deleting`. After SageMaker HyperPod removes the extension from all nodes, it no longer appears in `ListClusterExtensions`, and `DescribeClusterExtension` returns a `ResourceNotFound` error.<br>Deleting an extension doesn't delete data that the extension sent to other Amazon Web Services services, such as metrics in Amazon CloudWatch or Amazon Managed Service for Prometheus.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteClusterExtension`
- CLI: `aws sagemaker delete-cluster-extension`
- boto3: `delete_cluster_extension` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteClusterExtension`

Request (`DeleteClusterExtensionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:cluster/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the SageMaker HyperPod cluster on which the extension is installed. |
| `ExtensionArn` | string | yes | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:extension/(sagemaker\|eks\|pcs)-[a-z0-9-]+/[a-z0-9-]+/[a-z0-9]+$` | The Amazon Resource Name (ARN) of the extension to delete. |

Response (`DeleteClusterExtensionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExtensionArn` | string | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:extension/(sagemaker\|eks\|pcs)-[a-z0-9-]+/[a-z0-9-]+/[a-z0-9]+$` | The Amazon Resource Name (ARN) of the extension that is being deleted. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteClusterSchedulerConfig`

- Deletes the cluster policy of the cluster.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteClusterSchedulerConfig`
- CLI: `aws sagemaker delete-cluster-scheduler-config`
- boto3: `delete_cluster_scheduler_config` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteClusterSchedulerConfig`

Request (`DeleteClusterSchedulerConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterSchedulerConfigId` | string | yes | length 0..12; pattern `^[a-z0-9]{12}$` | ID of the cluster policy. |

Response: none

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteCodeRepository`

- Deletes the specified Git repository from your account.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteCodeRepository`
- CLI: `aws sagemaker delete-code-repository`
- boto3: `delete_code_repository` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteCodeRepository`

Request (`DeleteCodeRepositoryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CodeRepositoryName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the Git repository to delete. |

Response: none

### `DeleteCompilationJob`

- Deletes the specified compilation job. This action deletes only the compilation job resource in Amazon SageMaker AI. It doesn't delete other resources that are related to that job, such as the model artifacts that the job creates, the compilation logs in CloudWatch, the compiled model, or the IAM role.<br>You can delete a compilation job only if its current status is `COMPLETED`, `FAILED`, or `STOPPED`. If the job status is `STARTING` or `INPROGRESS`, stop the job, and then delete it after its status becomes `STOPPED`.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteCompilationJob`
- CLI: `aws sagemaker delete-compilation-job`
- boto3: `delete_compilation_job` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteCompilationJob`

Request (`DeleteCompilationJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CompilationJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the compilation job to delete. |

Response: none

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteComputeQuota`

- Deletes the compute allocation from the cluster.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteComputeQuota`
- CLI: `aws sagemaker delete-compute-quota`
- boto3: `delete_compute_quota` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteComputeQuota`

Request (`DeleteComputeQuotaRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComputeQuotaId` | string | yes | pattern `^[a-z0-9]{12}$` | ID of the compute allocation definition. |

Response: none

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `CreateNotebookInstance`: the model description of `AcceleratorTypes` says "This parameter is no longer supported. Elastic Inference (EI) is no longer available.".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker.html (Service Authorization Reference, retrieved 2026-12-26 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/93adfcc4416bbc214dd719b54710844bd8b16394/botocore/data/sagemaker/2017-07-24/service-2.json (botocore 1.45.8: tag object `8b3527426eb0010989a84c5932a38b68700aa79c`, commit `93adfcc4416bbc214dd719b54710844bd8b16394`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker/index.html (AWS CLI v2 command reference 2.44.8, retrieved 2026-12-26). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
