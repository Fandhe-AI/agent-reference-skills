---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/personalize/service/2018-05-22/personalize-2018-05-22.json
---

# Amazon Personalize operations (personalize) (part 1/2)

## Signature / Usage

Operations of `personalize` (sdkId `Personalize`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateBatchInferenceJob`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AmazonPersonalize.CreateBatchInferenceJob
```

## Options / Props

### `CreateBatchInferenceJob`

- Generates batch recommendations based on a list of items or users stored in Amazon S3 and exports the recommendations to an Amazon S3 bucket.<br>To generate batch recommendations, specify the ARN of a solution version and an Amazon S3 URI for the input and output data. For user personalization, popular items, and personalized ranking solutions, the batch inference job generates a list of recommended items for each user ID in the input file. For related items solutions, the job generates a list of recommended items for each item ID in the input file.<br>For more information, see [Creating a batch inference job](https://docs.aws.amazon.com/personalize/latest/dg/getting-batch-recommendations.html).<br>If you use the Similar-Items recipe, Amazon Personalize can add descriptive themes to batch recommendations. To generate themes, set the job's mode to `THEME_GENERATION` and specify the name of the field that contains item names in the input data.<br>For more information about generating themes, see [Batch recommendations with themes from Content Generator](https://docs.aws.amazon.com/personalize/latest/dg/themed-batch-recommendations.html).<br>You can't get batch recommendations with the Trending-Now or Next-Best-Action recipes.
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.CreateBatchInferenceJob`
- CLI: `aws personalize create-batch-inference-job`
- boto3: `create_batch_inference_job` (client `personalize`)
- IAM actions: `personalize:CreateBatchInferenceJob`, `personalize:TagResource`, `iam:PassRole`

Request (`CreateBatchInferenceJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the batch inference job to create. |
| `solutionVersionArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the solution version that will be used to generate the batch inference recommendations. |
| `filterArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the filter to apply to the batch inference job. For more information on using filters, see [Filtering batch recommendations](https://docs.aws.amazon.com/personalize/latest/dg/filter-batch.html). |
| `numResults` | integer | no |  | The number of recommendations to retrieve. |
| `jobInput` | [BatchInferenceJobInput](shapes-1.md#batchinferencejobinput) | yes |  | The Amazon S3 path that leads to the input file to base your recommendations on. The input material must be in JSON format. |
| `jobOutput` | [BatchInferenceJobOutput](shapes-1.md#batchinferencejoboutput) | yes |  | The path to the Amazon S3 bucket where the job's output will be stored. |
| `roleArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the Amazon Identity and Access Management role that has permissions to read and write to your input and output Amazon S3 buckets respectively. |
| `batchInferenceJobConfig` | [BatchInferenceJobConfig](shapes-1.md#batchinferencejobconfig) | no |  | The configuration details of a batch inference job. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of [tags](https://docs.aws.amazon.com/personalize/latest/dg/tagging-resources.html) to apply to the batch inference job. |
| `batchInferenceJobMode` | [BatchInferenceJobMode](shapes-1.md#batchinferencejobmode) | no |  | The mode of the batch inference job. To generate descriptive themes for groups of similar items, set the job mode to `THEME_GENERATION`. If you don't want to generate themes, use the default `BATCH_INFERENCE`.<br>When you get batch recommendations with themes, you will incur additional costs. For more information, see [Amazon Personalize pricing](https://aws.amazon.com/personalize/pricing/). |
| `themeGenerationConfig` | [ThemeGenerationConfig](shapes-1.md#themegenerationconfig) | no |  | For theme generation jobs, specify the name of the column in your Items dataset that contains each item's name. |

Response (`CreateBatchInferenceJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `batchInferenceJobArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the batch inference job. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `CreateBatchSegmentJob`

- Creates a batch segment job. The operation can handle up to 50 million records and the input file must be in JSON format. For more information, see [Getting batch recommendations and user segments](https://docs.aws.amazon.com/personalize/latest/dg/recommendations-batch.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.CreateBatchSegmentJob`
- CLI: `aws personalize create-batch-segment-job`
- boto3: `create_batch_segment_job` (client `personalize`)
- IAM actions: `personalize:CreateBatchSegmentJob`, `personalize:TagResource`, `iam:PassRole`

Request (`CreateBatchSegmentJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the batch segment job to create. |
| `solutionVersionArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the solution version you want the batch segment job to use to generate batch segments. |
| `filterArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the filter to apply to the batch segment job. For more information on using filters, see [Filtering batch recommendations](https://docs.aws.amazon.com/personalize/latest/dg/filter-batch.html). |
| `numResults` | integer | no |  | The number of predicted users generated by the batch segment job for each line of input data. The maximum number of users per segment is 5 million. |
| `jobInput` | [BatchSegmentJobInput](shapes-1.md#batchsegmentjobinput) | yes |  | The Amazon S3 path for the input data used to generate the batch segment job. |
| `jobOutput` | [BatchSegmentJobOutput](shapes-1.md#batchsegmentjoboutput) | yes |  | The Amazon S3 path for the bucket where the job's output will be stored. |
| `roleArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the Amazon Identity and Access Management role that has permissions to read and write to your input and output Amazon S3 buckets respectively. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of [tags](https://docs.aws.amazon.com/personalize/latest/dg/tagging-resources.html) to apply to the batch segment job. |

Response (`CreateBatchSegmentJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `batchSegmentJobArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the batch segment job. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `CreateCampaign`

- Important:<br>You incur campaign costs while it is active. To avoid unnecessary costs, make sure to delete the campaign when you are finished. For information about campaign costs, see [Amazon Personalize pricing](https://aws.amazon.com/personalize/pricing/).<br>Creates a campaign that deploys a solution version. When a client calls the [GetRecommendations](https://docs.aws.amazon.com/personalize/latest/dg/API_RS_GetRecommendations.html) and [GetPersonalizedRanking](https://docs.aws.amazon.com/personalize/latest/dg/API_RS_GetPersonalizedRanking.html) APIs, a campaign is specified in the request.<br>Minimum Provisioned TPS and Auto-Scaling<br>Important:<br>A high `minProvisionedTPS` will increase your cost. We recommend starting with 1 for `minProvisionedTPS` (the default). Track your usage using Amazon CloudWatch metrics, and increase the `minProvisionedTPS` as necessary.<br>When you create an Amazon Personalize campaign, you can specify the minimum provisioned transactions per second (`minProvisionedTPS`) for the campaign. This is the baseline transaction throughput for the campaign provisioned by Amazon Personalize. It sets the minimum billing charge for the campaign while it is active. A transaction is a single `GetRecommendations` or `GetPersonalizedRanking` request. The default `minProvisionedTPS` is 1.<br>If your TPS increases beyond the `minProvisionedTPS`, Amazon Personalize auto-scales the provisioned capacity up and down, but never below `minProvisionedTPS`. There's a short time delay while the capacity is increased that might cause loss of transactions. When your traffic reduces, capacity returns to the `minProvisionedTPS`.<br>You are charged for the the minimum provisioned TPS or, if your requests exceed the `minProvisionedTPS`, the actual TPS. The actual TPS is the total number of recommendation requests you make. We recommend starting with a low `minProvisionedTPS`, track your usage using Amazon CloudWatch metrics, and then increase the `minProvisionedTPS` as necessary.<br>For more information about campaign costs, see [Amazon Personalize pricing](https://aws.amazon.com/personalize/pricing/).<br>Status<br>A campaign can be in one of the following states:<br>- CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED<br>- DELETE PENDING > DELETE IN_PROGRESS<br>To get the campaign status, call [DescribeCampaign](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeCampaign.html).<br>Note:<br>Wait until the `status` of the campaign is `ACTIVE` before asking the campaign for recommendations.<br>Related APIs<br>- [ListCampaigns](https://docs.aws.amazon.com/personalize/latest/dg/API_ListCampaigns.html)<br>- [DescribeCampaign](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeCampaign.html)<br>- [UpdateCampaign](https://docs.aws.amazon.com/personalize/latest/dg/API_UpdateCampaign.html)<br>- [DeleteCampaign](https://docs.aws.amazon.com/personalize/latest/dg/API_DeleteCampaign.html)
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.CreateCampaign`
- CLI: `aws personalize create-campaign`
- boto3: `create_campaign` (client `personalize`)
- IAM actions: `personalize:CreateCampaign`, `personalize:TagResource`
- Idempotent

Request (`CreateCampaignRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | A name for the new campaign. The campaign name must be unique within your account. |
| `solutionVersionArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the trained model to deploy with the campaign. To specify the latest solution version of your solution, specify the ARN of your solution in `SolutionArn/$LATEST` format. You must use this format if you set `syncWithLatestSolutionVersion` to `True` in the [CampaignConfig](https://docs.aws.amazon.com/personalize/latest/dg/API_CampaignConfig.html).<br>To deploy a model that isn't the latest solution version of your solution, specify the ARN of the solution version.<br>For more information about automatic campaign updates, see [Enabling automatic campaign updates](https://docs.aws.amazon.com/personalize/latest/dg/campaigns.html#create-campaign-automatic-latest-sv-update). |
| `minProvisionedTPS` | integer | no | range 1.. | Specifies the requested minimum provisioned transactions (recommendations) per second that Amazon Personalize will support. A high `minProvisionedTPS` will increase your bill. We recommend starting with 1 for `minProvisionedTPS` (the default). Track your usage using Amazon CloudWatch metrics, and increase the `minProvisionedTPS` as necessary. |
| `campaignConfig` | [CampaignConfig](shapes-1.md#campaignconfig) | no |  | The configuration details of a campaign. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of [tags](https://docs.aws.amazon.com/personalize/latest/dg/tagging-resources.html) to apply to the campaign. |

Response (`CreateCampaignResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `campaignArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the campaign. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `CreateDataDeletionJob`

- Creates a batch job that deletes all references to specific users from an Amazon Personalize dataset group in batches. You specify the users to delete in a CSV file of userIds in an Amazon S3 bucket. After a job completes, Amazon Personalize no longer trains on the users’ data and no longer considers the users when generating user segments. For more information about creating a data deletion job, see [Deleting users](https://docs.aws.amazon.com/personalize/latest/dg/delete-records.html).<br>- Your input file must be a CSV file with a single USER_ID column that lists the users IDs. For more information about preparing the CSV file, see [Preparing your data deletion file and uploading it to Amazon S3](https://docs.aws.amazon.com/personalize/latest/dg/prepare-deletion-input-file.html).<br>- To give Amazon Personalize permission to access your input CSV file of userIds, you must specify an IAM service role that has permission to read from the data source. This role needs `GetObject` and `ListBucket` permissions for the bucket and its content. These permissions are the same as importing data. For information on granting access to your Amazon S3 bucket, see [Giving Amazon Personalize Access to Amazon S3 Resources](https://docs.aws.amazon.com/personalize/latest/dg/granting-personalize-s3-access.html).<br>After you create a job, it can take up to a day to delete all references to the users from datasets and models. Until the job completes, Amazon Personalize continues to use the data when training. And if you use a User Segmentation recipe, the users might appear in user segments.<br>Status<br>A data deletion job can have one of the following statuses:<br>- PENDING > IN_PROGRESS > COMPLETED -or- FAILED<br>To get the status of the data deletion job, call [DescribeDataDeletionJob](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeDataDeletionJob.html) API operation and specify the Amazon Resource Name (ARN) of the job. If the status is FAILED, the response includes a `failureReason` key, which describes why the job failed.<br>Related APIs<br>- [ListDataDeletionJobs](https://docs.aws.amazon.com/personalize/latest/dg/API_ListDataDeletionJobs.html)<br>- [DescribeDataDeletionJob](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeDataDeletionJob.html)
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.CreateDataDeletionJob`
- CLI: `aws personalize create-data-deletion-job`
- boto3: `create_data_deletion_job` (client `personalize`)
- IAM actions: `personalize:CreateDataDeletionJob`, `personalize:TagResource`, `iam:PassRole`

Request (`CreateDataDeletionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name for the data deletion job. |
| `datasetGroupArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset group that has the datasets you want to delete records from. |
| `dataSource` | [DataSource](shapes-1.md#datasource) | yes |  | The Amazon S3 bucket that contains the list of userIds of the users to delete. |
| `roleArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role that has permissions to read from the Amazon S3 data source. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of [tags](https://docs.aws.amazon.com/personalize/latest/dg/tagging-resources.html) to apply to the data deletion job. |

Response (`CreateDataDeletionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `dataDeletionJobArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the data deletion job. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `CreateDataset`

- Creates an empty dataset and adds it to the specified dataset group. Use [CreateDatasetImportJob](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateDatasetImportJob.html) to import your training data to a dataset.<br>There are 5 types of datasets:<br>- Item interactions<br>- Items<br>- Users<br>- Action interactions<br>- Actions<br>Each dataset type has an associated schema with required field types. Only the `Item interactions` dataset is required in order to train a model (also referred to as creating a solution).<br>A dataset can be in one of the following states:<br>- CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED<br>- DELETE PENDING > DELETE IN_PROGRESS<br>To get the status of the dataset, call [DescribeDataset](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeDataset.html).<br>Related APIs<br>- [CreateDatasetGroup](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateDatasetGroup.html)<br>- [ListDatasets](https://docs.aws.amazon.com/personalize/latest/dg/API_ListDatasets.html)<br>- [DescribeDataset](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeDataset.html)<br>- [DeleteDataset](https://docs.aws.amazon.com/personalize/latest/dg/API_DeleteDataset.html)
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.CreateDataset`
- CLI: `aws personalize create-dataset`
- boto3: `create_dataset` (client `personalize`)
- IAM actions: `personalize:CreateDataset`, `personalize:TagResource`
- Idempotent

Request (`CreateDatasetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name for the dataset. |
| `schemaArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the schema to associate with the dataset. The schema defines the dataset fields. |
| `datasetGroupArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset group to add the dataset to. |
| `datasetType` | string | yes | length 0..256; pattern `^[A-Za-z_]+$` | The type of dataset.<br>One of the following (case insensitive) values:<br>- Interactions<br>- Items<br>- Users<br>- Actions<br>- Action_Interactions |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of [tags](https://docs.aws.amazon.com/personalize/latest/dg/tagging-resources.html) to apply to the dataset. |

Response (`CreateDatasetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `datasetArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the dataset. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `CreateDatasetExportJob`

- Creates a job that exports data from your dataset to an Amazon S3 bucket. To allow Amazon Personalize to export the training data, you must specify an service-linked IAM role that gives Amazon Personalize `PutObject` permissions for your Amazon S3 bucket. For information, see [Exporting a dataset](https://docs.aws.amazon.com/personalize/latest/dg/export-data.html) in the Amazon Personalize developer guide.<br>Status<br>A dataset export job can be in one of the following states:<br>- CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED<br>To get the status of the export job, call [DescribeDatasetExportJob](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeDatasetExportJob.html), and specify the Amazon Resource Name (ARN) of the dataset export job. The dataset export is complete when the status shows as ACTIVE. If the status shows as CREATE FAILED, the response includes a `failureReason` key, which describes why the job failed.
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.CreateDatasetExportJob`
- CLI: `aws personalize create-dataset-export-job`
- boto3: `create_dataset_export_job` (client `personalize`)
- IAM actions: `personalize:CreateDatasetExportJob`, `personalize:TagResource`, `iam:PassRole`
- Idempotent

Request (`CreateDatasetExportJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name for the dataset export job. |
| `datasetArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset that contains the data to export. |
| `ingestionMode` | [IngestionMode](shapes-1.md#ingestionmode) | no |  | The data to export, based on how you imported the data. You can choose to export only `BULK` data that you imported using a dataset import job, only `PUT` data that you imported incrementally (using the console, PutEvents, PutUsers and PutItems operations), or `ALL` for both types. The default value is `PUT`. |
| `roleArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM service role that has permissions to add data to your output Amazon S3 bucket. |
| `jobOutput` | [DatasetExportJobOutput](shapes-1.md#datasetexportjoboutput) | yes |  | The path to the Amazon S3 bucket where the job's output is stored. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of [tags](https://docs.aws.amazon.com/personalize/latest/dg/tagging-resources.html) to apply to the dataset export job. |

Response (`CreateDatasetExportJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `datasetExportJobArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset export job. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `CreateDatasetGroup`

- Creates an empty dataset group. A dataset group is a container for Amazon Personalize resources. A dataset group can contain at most three datasets, one for each type of dataset:<br>- Item interactions<br>- Items<br>- Users<br>- Actions<br>- Action interactions<br>A dataset group can be a Domain dataset group, where you specify a domain and use pre-configured resources like recommenders, or a Custom dataset group, where you use custom resources, such as a solution with a solution version, that you deploy with a campaign. If you start with a Domain dataset group, you can still add custom resources such as solutions and solution versions trained with recipes for custom use cases and deployed with campaigns.<br>A dataset group can be in one of the following states:<br>- CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED<br>- DELETE PENDING<br>To get the status of the dataset group, call [DescribeDatasetGroup](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeDatasetGroup.html). If the status shows as CREATE FAILED, the response includes a `failureReason` key, which describes why the creation failed.<br>Note:<br>You must wait until the `status` of the dataset group is `ACTIVE` before adding a dataset to the group.<br>You can specify an Key Management Service (KMS) key to encrypt the datasets in the group. If you specify a KMS key, you must also include an Identity and Access Management (IAM) role that has permission to access the key.<br>APIs that require a dataset group ARN in the request<br>- [CreateDataset](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateDataset.html)<br>- [CreateEventTracker](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateEventTracker.html)<br>- [CreateSolution](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateSolution.html)<br>Related APIs<br>- [ListDatasetGroups](https://docs.aws.amazon.com/personalize/latest/dg/API_ListDatasetGroups.html)<br>- [DescribeDatasetGroup](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeDatasetGroup.html)<br>- [DeleteDatasetGroup](https://docs.aws.amazon.com/personalize/latest/dg/API_DeleteDatasetGroup.html)
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.CreateDatasetGroup`
- CLI: `aws personalize create-dataset-group`
- boto3: `create_dataset_group` (client `personalize`)
- IAM actions: `personalize:CreateDatasetGroup`, `personalize:TagResource`, `iam:PassRole`

Request (`CreateDatasetGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name for the new dataset group. |
| `roleArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the Identity and Access Management (IAM) role that has permissions to access the Key Management Service (KMS) key. Supplying an IAM role is only valid when also specifying a KMS key. |
| `kmsKeyArn` | string | no | length 0..2048; pattern `^arn:aws.*:kms:.*:[0-9]{12}:key/` | The Amazon Resource Name (ARN) of a Key Management Service (KMS) key used to encrypt the datasets. |
| `domain` | [Domain](shapes-1.md#domain) | no |  | The domain of the dataset group. Specify a domain to create a Domain dataset group. The domain you specify determines the default schemas for datasets and the use cases available for recommenders. If you don't specify a domain, you create a Custom dataset group with solution versions that you deploy with a campaign. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of [tags](https://docs.aws.amazon.com/personalize/latest/dg/tagging-resources.html) to apply to the dataset group. |

Response (`CreateDatasetGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `datasetGroupArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the new dataset group. |
| `domain` | [Domain](shapes-1.md#domain) |  | The domain for the new Domain dataset group. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `CreateDatasetImportJob`

- Creates a job that imports training data from your data source (an Amazon S3 bucket) to an Amazon Personalize dataset. To allow Amazon Personalize to import the training data, you must specify an IAM service role that has permission to read from the data source, as Amazon Personalize makes a copy of your data and processes it internally. For information on granting access to your Amazon S3 bucket, see [Giving Amazon Personalize Access to Amazon S3 Resources](https://docs.aws.amazon.com/personalize/latest/dg/granting-personalize-s3-access.html).<br>If you already created a recommender or deployed a custom solution version with a campaign, how new bulk records influence recommendations depends on the domain use case or recipe that you use. For more information, see [How new data influences real-time recommendations](https://docs.aws.amazon.com/personalize/latest/dg/how-new-data-influences-recommendations.html).<br>Important:<br>By default, a dataset import job replaces any existing data in the dataset that you imported in bulk. To add new records without replacing existing data, specify INCREMENTAL for the import mode in the CreateDatasetImportJob operation.<br>Status<br>A dataset import job can be in one of the following states:<br>- CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED<br>To get the status of the import job, call [DescribeDatasetImportJob](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeDatasetImportJob.html), providing the Amazon Resource Name (ARN) of the dataset import job. The dataset import is complete when the status shows as ACTIVE. If the status shows as CREATE FAILED, the response includes a `failureReason` key, which describes why the job failed.<br>Note:<br>Importing takes time. You must wait until the status shows as ACTIVE before training a model using the dataset.<br>Related APIs<br>- [ListDatasetImportJobs](https://docs.aws.amazon.com/personalize/latest/dg/API_ListDatasetImportJobs.html)<br>- [DescribeDatasetImportJob](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeDatasetImportJob.html)
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.CreateDatasetImportJob`
- CLI: `aws personalize create-dataset-import-job`
- boto3: `create_dataset_import_job` (client `personalize`)
- IAM actions: `personalize:CreateDatasetImportJob`, `personalize:TagResource`, `iam:PassRole`

Request (`CreateDatasetImportJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name for the dataset import job. |
| `datasetArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the dataset that receives the imported data. |
| `dataSource` | [DataSource](shapes-1.md#datasource) | yes |  | The Amazon S3 bucket that contains the training data to import. |
| `roleArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role that has permissions to read from the Amazon S3 data source. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of [tags](https://docs.aws.amazon.com/personalize/latest/dg/tagging-resources.html) to apply to the dataset import job. |
| `importMode` | [ImportMode](shapes-1.md#importmode) | no |  | Specify how to add the new records to an existing dataset. The default import mode is `FULL`. If you haven't imported bulk records into the dataset previously, you can only specify `FULL`.<br>- Specify `FULL` to overwrite all existing bulk data in your dataset. Data you imported individually is not replaced.<br>- Specify `INCREMENTAL` to append the new records to the existing data in your dataset. Amazon Personalize replaces any record with the same ID with the new one. |
| `publishAttributionMetricsToS3` | boolean | no |  | If you created a metric attribution, specify whether to publish metrics for this import job to Amazon S3 |

Response (`CreateDatasetImportJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `datasetImportJobArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the dataset import job. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `CreateEventTracker`

- Creates an event tracker that you use when adding event data to a specified dataset group using the [PutEvents](https://docs.aws.amazon.com/personalize/latest/dg/API_UBS_PutEvents.html) API.<br>Note:<br>Only one event tracker can be associated with a dataset group. You will get an error if you call `CreateEventTracker` using the same dataset group as an existing event tracker.<br>When you create an event tracker, the response includes a tracking ID, which you pass as a parameter when you use the [PutEvents](https://docs.aws.amazon.com/personalize/latest/dg/API_UBS_PutEvents.html) operation. Amazon Personalize then appends the event data to the Item interactions dataset of the dataset group you specify in your event tracker.<br>The event tracker can be in one of the following states:<br>- CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED<br>- DELETE PENDING > DELETE IN_PROGRESS<br>To get the status of the event tracker, call [DescribeEventTracker](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeEventTracker.html).<br>Note:<br>The event tracker must be in the ACTIVE state before using the tracking ID.<br>Related APIs<br>- [ListEventTrackers](https://docs.aws.amazon.com/personalize/latest/dg/API_ListEventTrackers.html)<br>- [DescribeEventTracker](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeEventTracker.html)<br>- [DeleteEventTracker](https://docs.aws.amazon.com/personalize/latest/dg/API_DeleteEventTracker.html)
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.CreateEventTracker`
- CLI: `aws personalize create-event-tracker`
- boto3: `create_event_tracker` (client `personalize`)
- IAM actions: `personalize:CreateEventTracker`, `personalize:TagResource`
- Idempotent

Request (`CreateEventTrackerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name for the event tracker. |
| `datasetGroupArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset group that receives the event data. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of [tags](https://docs.aws.amazon.com/personalize/latest/dg/tagging-resources.html) to apply to the event tracker. |

Response (`CreateEventTrackerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `eventTrackerArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the event tracker. |
| `trackingId` | string | length 0..256 | The ID of the event tracker. Include this ID in requests to the [PutEvents](https://docs.aws.amazon.com/personalize/latest/dg/API_UBS_PutEvents.html) API. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `CreateFilter`

- Creates a recommendation filter. For more information, see [Filtering recommendations and user segments](https://docs.aws.amazon.com/personalize/latest/dg/filter.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.CreateFilter`
- CLI: `aws personalize create-filter`
- boto3: `create_filter` (client `personalize`)
- IAM actions: `personalize:CreateFilter`, `personalize:TagResource`

Request (`CreateFilterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the filter to create. |
| `datasetGroupArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the dataset group that the filter will belong to. |
| `filterExpression` | string | yes | length 1..2500; sensitive | The filter expression defines which items are included or excluded from recommendations. Filter expression must follow specific format rules. For information about filter expression structure and syntax, see [Filter expressions](https://docs.aws.amazon.com/personalize/latest/dg/filter-expressions.html). |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of [tags](https://docs.aws.amazon.com/personalize/latest/dg/tagging-resources.html) to apply to the filter. |

Response (`CreateFilterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `filterArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the new filter. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `CreateMetricAttribution`

- Creates a metric attribution. A metric attribution creates reports on the data that you import into Amazon Personalize. Depending on how you imported the data, you can view reports in Amazon CloudWatch or Amazon S3. For more information, see [Measuring impact of recommendations](https://docs.aws.amazon.com/personalize/latest/dg/measuring-recommendation-impact.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.CreateMetricAttribution`
- CLI: `aws personalize create-metric-attribution`
- boto3: `create_metric_attribution` (client `personalize`)
- IAM actions: `personalize:CreateMetricAttribution`, `iam:PassRole`

Request (`CreateMetricAttributionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | A name for the metric attribution. |
| `datasetGroupArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the destination dataset group for the metric attribution. |
| `metrics` | list<[MetricAttribute](shapes-1.md#metricattribute)> | yes | length 0..10 | A list of metric attributes for the metric attribution. Each metric attribute specifies an event type to track and a function. Available functions are `SUM()` or `SAMPLECOUNT()`. For SUM() functions, provide the dataset type (either Interactions or Items) and column to sum as a parameter. For example SUM(Items.PRICE). |
| `metricsOutputConfig` | [MetricAttributionOutput](shapes-1.md#metricattributionoutput) | yes |  | The output configuration details for the metric attribution. |

Response (`CreateMetricAttributionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `metricAttributionArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) for the new metric attribution. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CreateRecommender`

- Creates a recommender with the recipe (a Domain dataset group use case) you specify. You create recommenders for a Domain dataset group and specify the recommender's Amazon Resource Name (ARN) when you make a [GetRecommendations](https://docs.aws.amazon.com/personalize/latest/dg/API_RS_GetRecommendations.html) request.<br>Minimum recommendation requests per second<br>Important:<br>A high `minRecommendationRequestsPerSecond` will increase your bill. We recommend starting with 1 for `minRecommendationRequestsPerSecond` (the default). Track your usage using Amazon CloudWatch metrics, and increase the `minRecommendationRequestsPerSecond` as necessary.<br>When you create a recommender, you can configure the recommender's minimum recommendation requests per second. The minimum recommendation requests per second (`minRecommendationRequestsPerSecond`) specifies the baseline recommendation request throughput provisioned by Amazon Personalize. The default minRecommendationRequestsPerSecond is `1`. A recommendation request is a single `GetRecommendations` operation. Request throughput is measured in requests per second and Amazon Personalize uses your requests per second to derive your requests per hour and the price of your recommender usage.<br>If your requests per second increases beyond `minRecommendationRequestsPerSecond`, Amazon Personalize auto-scales the provisioned capacity up and down, but never below `minRecommendationRequestsPerSecond`. There's a short time delay while the capacity is increased that might cause loss of requests.<br>Your bill is the greater of either the minimum requests per hour (based on minRecommendationRequestsPerSecond) or the actual number of requests. The actual request throughput used is calculated as the average requests/second within a one-hour window. We recommend starting with the default `minRecommendationRequestsPerSecond`, track your usage using Amazon CloudWatch metrics, and then increase the `minRecommendationRequestsPerSecond` as necessary.<br>Status<br>A recommender can be in one of the following states:<br>- CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED<br>- STOP PENDING > STOP IN_PROGRESS > INACTIVE > START PENDING > START IN_PROGRESS > ACTIVE<br>- DELETE PENDING > DELETE IN_PROGRESS<br>To get the recommender status, call [DescribeRecommender](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeRecommender.html).<br>Note:<br>Wait until the `status` of the recommender is `ACTIVE` before asking the recommender for recommendations.<br>Related APIs<br>- [ListRecommenders](https://docs.aws.amazon.com/personalize/latest/dg/API_ListRecommenders.html)<br>- [DescribeRecommender](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeRecommender.html)<br>- [UpdateRecommender](https://docs.aws.amazon.com/personalize/latest/dg/API_UpdateRecommender.html)<br>- [DeleteRecommender](https://docs.aws.amazon.com/personalize/latest/dg/API_DeleteRecommender.html)
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.CreateRecommender`
- CLI: `aws personalize create-recommender`
- boto3: `create_recommender` (client `personalize`)
- IAM actions: `personalize:CreateRecommender`, `personalize:TagResource`
- Idempotent

Request (`CreateRecommenderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the recommender. |
| `datasetGroupArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the destination domain dataset group for the recommender. |
| `recipeArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the recipe that the recommender will use. For a recommender, a recipe is a Domain dataset group use case. Only Domain dataset group use cases can be used to create a recommender. For information about use cases see [Choosing recommender use cases](https://docs.aws.amazon.com/personalize/latest/dg/domain-use-cases.html). |
| `recommenderConfig` | [RecommenderConfig](shapes-1.md#recommenderconfig) | no |  | The configuration details of the recommender. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of [tags](https://docs.aws.amazon.com/personalize/latest/dg/tagging-resources.html) to apply to the recommender. |

Response (`CreateRecommenderResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `recommenderArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the recommender. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `CreateSchema`

- Creates an Amazon Personalize schema from the specified schema string. The schema you create must be in Avro JSON format.<br>Amazon Personalize recognizes three schema variants. Each schema is associated with a dataset type and has a set of required field and keywords. If you are creating a schema for a dataset in a Domain dataset group, you provide the domain of the Domain dataset group. You specify a schema when you call [CreateDataset](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateDataset.html).<br>Related APIs<br>- [ListSchemas](https://docs.aws.amazon.com/personalize/latest/dg/API_ListSchemas.html)<br>- [DescribeSchema](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeSchema.html)<br>- [DeleteSchema](https://docs.aws.amazon.com/personalize/latest/dg/API_DeleteSchema.html)
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.CreateSchema`
- CLI: `aws personalize create-schema`
- boto3: `create_schema` (client `personalize`)
- IAM actions: `personalize:CreateSchema`
- Idempotent

Request (`CreateSchemaRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name for the schema. |
| `schema` | string | yes | length 0..20000 | A schema in Avro JSON format. |
| `domain` | [Domain](shapes-1.md#domain) | no |  | The domain for the schema. If you are creating a schema for a dataset in a Domain dataset group, specify the domain you chose when you created the Domain dataset group. |

Response (`CreateSchemaResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `schemaArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the created schema. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception)

### `CreateSolution`

- Important:<br>By default, all new solutions use automatic training. With automatic training, you incur training costs while your solution is active. To avoid unnecessary costs, when you are finished you can [update the solution](https://docs.aws.amazon.com/personalize/latest/dg/API_UpdateSolution.html) to turn off automatic training. For information about training costs, see [Amazon Personalize pricing](https://aws.amazon.com/personalize/pricing/).<br>Creates the configuration for training a model (creating a solution version). This configuration includes the recipe to use for model training and optional training configuration, such as columns to use in training and feature transformation parameters. For more information about configuring a solution, see [Creating and configuring a solution](https://docs.aws.amazon.com/personalize/latest/dg/customizing-solution-config.html).<br>By default, new solutions use automatic training to create solution versions every 7 days. You can change the training frequency. Automatic solution version creation starts within one hour after the solution is ACTIVE. If you manually create a solution version within the hour, the solution skips the first automatic training. For more information, see [Configuring automatic training](https://docs.aws.amazon.com/personalize/latest/dg/solution-config-auto-training.html).<br>To turn off automatic training, set `performAutoTraining` to false. If you turn off automatic training, you must manually create a solution version by calling the [CreateSolutionVersion](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateSolutionVersion.html) operation.<br>After training starts, you can get the solution version's Amazon Resource Name (ARN) with the [ListSolutionVersions](https://docs.aws.amazon.com/personalize/latest/dg/API_ListSolutionVersions.html) API operation. To get its status, use the [DescribeSolutionVersion](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeSolutionVersion.html).<br>After training completes you can evaluate model accuracy by calling [GetSolutionMetrics](https://docs.aws.amazon.com/personalize/latest/dg/API_GetSolutionMetrics.html). When you are satisfied with the solution version, you deploy it using [CreateCampaign](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateCampaign.html). The campaign provides recommendations to a client through the [GetRecommendations](https://docs.aws.amazon.com/personalize/latest/dg/API_RS_GetRecommendations.html) API.<br>Note:<br>Amazon Personalize doesn't support configuring the `hpoObjective` for solution hyperparameter optimization at this time.<br>Status<br>A solution can be in one of the following states:<br>- CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED<br>- DELETE PENDING > DELETE IN_PROGRESS<br>To get the status of the solution, call [DescribeSolution](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeSolution.html). If you use manual training, the status must be ACTIVE before you call `CreateSolutionVersion`.<br>Related APIs<br>- [UpdateSolution](https://docs.aws.amazon.com/personalize/latest/dg/API_UpdateSolution.html)<br>- [ListSolutions](https://docs.aws.amazon.com/personalize/latest/dg/API_ListSolutions.html)<br>- [CreateSolutionVersion](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateSolutionVersion.html)<br>- [DescribeSolution](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeSolution.html)<br>- [DeleteSolution](https://docs.aws.amazon.com/personalize/latest/dg/API_DeleteSolution.html)<br>- [ListSolutionVersions](https://docs.aws.amazon.com/personalize/latest/dg/API_ListSolutionVersions.html)<br>- [DescribeSolutionVersion](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeSolutionVersion.html)
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.CreateSolution`
- CLI: `aws personalize create-solution`
- boto3: `create_solution` (client `personalize`)
- IAM actions: `personalize:CreateSolution`, `personalize:TagResource`

Request (`CreateSolutionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name for the solution. |
| `performHPO` | boolean | no |  | Whether to perform hyperparameter optimization (HPO) on the specified or selected recipe. The default is `false`.<br>When performing AutoML, this parameter is always `true` and you should not set it to `false`. |
| `performAutoML` | boolean | no | model default `false` | Important:<br>We don't recommend enabling automated machine learning. Instead, match your use case to the available Amazon Personalize recipes. For more information, see [Choosing a recipe](https://docs.aws.amazon.com/personalize/latest/dg/working-with-predefined-recipes.html).<br>Whether to perform automated machine learning (AutoML). The default is `false`. For this case, you must specify `recipeArn`.<br>When set to `true`, Amazon Personalize analyzes your training data and selects the optimal USER_PERSONALIZATION recipe and hyperparameters. In this case, you must omit `recipeArn`. Amazon Personalize determines the optimal recipe by running tests with different values for the hyperparameters. AutoML lengthens the training process as compared to selecting a specific recipe. |
| `performAutoTraining` | boolean | no |  | Whether the solution uses automatic training to create new solution versions (trained models). The default is `True` and the solution automatically creates new solution versions every 7 days. You can change the training frequency by specifying a `schedulingExpression` in the `AutoTrainingConfig` as part of solution configuration. For more information about automatic training, see [Configuring automatic training](https://docs.aws.amazon.com/personalize/latest/dg/solution-config-auto-training.html).<br>Automatic solution version creation starts within one hour after the solution is ACTIVE. If you manually create a solution version within the hour, the solution skips the first automatic training.<br>After training starts, you can get the solution version's Amazon Resource Name (ARN) with the [ListSolutionVersions](https://docs.aws.amazon.com/personalize/latest/dg/API_ListSolutionVersions.html) API operation. To get its status, use the [DescribeSolutionVersion](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeSolutionVersion.html). |
| `performIncrementalUpdate` | boolean | no |  | Whether to perform incremental training updates on your model. When enabled, this allows the model to learn from new data more frequently without requiring full retraining, which enables near real-time personalization. This parameter is supported only for solutions that use the semantic-similarity recipe. |
| `recipeArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the recipe to use for model training. This is required when `performAutoML` is false. For information about different Amazon Personalize recipes and their ARNs, see [Choosing a recipe](https://docs.aws.amazon.com/personalize/latest/dg/working-with-predefined-recipes.html). |
| `datasetGroupArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset group that provides the training data. |
| `eventType` | string | no | length 0..256 | When your have multiple event types (using an `EVENT_TYPE` schema field), this parameter specifies which event type (for example, 'click' or 'like') is used for training the model.<br>If you do not provide an `eventType`, Amazon Personalize will use all interactions for training with equal weight regardless of type. |
| `solutionConfig` | [SolutionConfig](shapes-1.md#solutionconfig) | no |  | The configuration properties for the solution. When `performAutoML` is set to true, Amazon Personalize only evaluates the `autoMLConfig` section of the solution configuration.<br>Note:<br>Amazon Personalize doesn't support configuring the `hpoObjective` at this time. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of [tags](https://docs.aws.amazon.com/personalize/latest/dg/tagging-resources.html) to apply to the solution. |

Response (`CreateSolutionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `solutionArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the solution. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `CreateSolutionVersion`

- Trains or retrains an active solution in a Custom dataset group. A solution is created using the [CreateSolution](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateSolution.html) operation and must be in the ACTIVE state before calling `CreateSolutionVersion`. A new version of the solution is created every time you call this operation.<br>Status<br>A solution version can be in one of the following states:<br>- CREATE PENDING<br>- CREATE IN_PROGRESS<br>- ACTIVE<br>- CREATE FAILED<br>- CREATE STOPPING<br>- CREATE STOPPED<br>To get the status of the version, call [DescribeSolutionVersion](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeSolutionVersion.html). Wait until the status shows as ACTIVE before calling `CreateCampaign`.<br>If the status shows as CREATE FAILED, the response includes a `failureReason` key, which describes why the job failed.<br>Related APIs<br>- [ListSolutionVersions](https://docs.aws.amazon.com/personalize/latest/dg/API_ListSolutionVersions.html)<br>- [DescribeSolutionVersion](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeSolutionVersion.html)<br>- [ListSolutions](https://docs.aws.amazon.com/personalize/latest/dg/API_ListSolutions.html)<br>- [CreateSolution](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateSolution.html)<br>- [DescribeSolution](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeSolution.html)<br>- [DeleteSolution](https://docs.aws.amazon.com/personalize/latest/dg/API_DeleteSolution.html)
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.CreateSolutionVersion`
- CLI: `aws personalize create-solution-version`
- boto3: `create_solution_version` (client `personalize`)
- IAM actions: `personalize:CreateSolutionVersion`, `personalize:TagResource`

Request (`CreateSolutionVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the solution version. |
| `solutionArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the solution containing the training configuration information. |
| `trainingMode` | [TrainingMode](shapes-1.md#trainingmode) | no |  | The scope of training to be performed when creating the solution version. The default is `FULL`. This creates a completely new model based on the entirety of the training data from the datasets in your dataset group.<br>If you use [User-Personalization](https://docs.aws.amazon.com/personalize/latest/dg/native-recipe-new-item-USER_PERSONALIZATION.html), you can specify a training mode of `UPDATE`. This updates the model to consider new items for recommendations. It is not a full retraining. You should still complete a full retraining weekly. If you specify `UPDATE`, Amazon Personalize will stop automatic updates for the solution version. To resume updates, create a new solution with training mode set to `FULL` and deploy it in a campaign. For more information about automatic updates, see [Automatic updates](https://docs.aws.amazon.com/personalize/latest/dg/use-case-recipe-features.html#maintaining-with-automatic-updates).<br>The `UPDATE` option can only be used when you already have an active solution version created from the input solution using the `FULL` option and the input solution was trained with the [User-Personalization](https://docs.aws.amazon.com/personalize/latest/dg/native-recipe-new-item-USER_PERSONALIZATION.html) recipe or the legacy [HRNN-Coldstart](https://docs.aws.amazon.com/personalize/latest/dg/native-recipe-hrnn-coldstart.html) recipe. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A list of [tags](https://docs.aws.amazon.com/personalize/latest/dg/tagging-resources.html) to apply to the solution version. |

Response (`CreateSolutionVersionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `solutionVersionArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the new solution version. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `DeleteCampaign`

- Removes a campaign by deleting the solution deployment. The solution that the campaign is based on is not deleted and can be redeployed when needed. A deleted campaign can no longer be specified in a [GetRecommendations](https://docs.aws.amazon.com/personalize/latest/dg/API_RS_GetRecommendations.html) request. For information on creating campaigns, see [CreateCampaign](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateCampaign.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.DeleteCampaign`
- CLI: `aws personalize delete-campaign`
- boto3: `delete_campaign` (client `personalize`)
- IAM actions: `personalize:DeleteCampaign`
- Idempotent

Request (`DeleteCampaignRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `campaignArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the campaign to delete. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteDataset`

- Deletes a dataset. You can't delete a dataset if an associated `DatasetImportJob` or `SolutionVersion` is in the CREATE PENDING or IN PROGRESS state. For more information about deleting datasets, see [Deleting a dataset](https://docs.aws.amazon.com/personalize/latest/dg/delete-dataset.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.DeleteDataset`
- CLI: `aws personalize delete-dataset`
- boto3: `delete_dataset` (client `personalize`)
- IAM actions: `personalize:DeleteDataset`
- Idempotent

Request (`DeleteDatasetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `datasetArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset to delete. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteDatasetGroup`

- Deletes a dataset group. Before you delete a dataset group, you must delete the following:<br>- All associated event trackers.<br>- All associated solutions.<br>- All datasets in the dataset group.
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.DeleteDatasetGroup`
- CLI: `aws personalize delete-dataset-group`
- boto3: `delete_dataset_group` (client `personalize`)
- IAM actions: `personalize:DeleteDatasetGroup`
- Idempotent

Request (`DeleteDatasetGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `datasetGroupArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the dataset group to delete. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteEventTracker`

- Deletes the event tracker. Does not delete the dataset from the dataset group. For more information on event trackers, see [CreateEventTracker](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateEventTracker.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.DeleteEventTracker`
- CLI: `aws personalize delete-event-tracker`
- boto3: `delete_event_tracker` (client `personalize`)
- IAM actions: `personalize:DeleteEventTracker`
- Idempotent

Request (`DeleteEventTrackerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventTrackerArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the event tracker to delete. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteFilter`

- Deletes a filter.
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.DeleteFilter`
- CLI: `aws personalize delete-filter`
- boto3: `delete_filter` (client `personalize`)
- IAM actions: `personalize:DeleteFilter`

Request (`DeleteFilterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filterArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the filter to delete. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteMetricAttribution`

- Deletes a metric attribution.
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.DeleteMetricAttribution`
- CLI: `aws personalize delete-metric-attribution`
- boto3: `delete_metric_attribution` (client `personalize`)
- IAM actions: `personalize:DeleteMetricAttribution`
- Idempotent

Request (`DeleteMetricAttributionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metricAttributionArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The metric attribution's Amazon Resource Name (ARN). |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteRecommender`

- Deactivates and removes a recommender. A deleted recommender can no longer be specified in a [GetRecommendations](https://docs.aws.amazon.com/personalize/latest/dg/API_RS_GetRecommendations.html) request.
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.DeleteRecommender`
- CLI: `aws personalize delete-recommender`
- boto3: `delete_recommender` (client `personalize`)
- IAM actions: `personalize:DeleteRecommender`
- Idempotent

Request (`DeleteRecommenderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recommenderArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the recommender to delete. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteSchema`

- Deletes a schema. Before deleting a schema, you must delete all datasets referencing the schema. For more information on schemas, see [CreateSchema](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateSchema.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.DeleteSchema`
- CLI: `aws personalize delete-schema`
- boto3: `delete_schema` (client `personalize`)
- IAM actions: `personalize:DeleteSchema`
- Idempotent

Request (`DeleteSchemaRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `schemaArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the schema to delete. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteSolution`

- Deletes all versions of a solution and the `Solution` object itself. Before deleting a solution, you must delete all campaigns based on the solution. To determine what campaigns are using the solution, call [ListCampaigns](https://docs.aws.amazon.com/personalize/latest/dg/API_ListCampaigns.html) and supply the Amazon Resource Name (ARN) of the solution. You can't delete a solution if an associated `SolutionVersion` is in the CREATE PENDING or IN PROGRESS state. For more information on solutions, see [CreateSolution](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateSolution.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.DeleteSolution`
- CLI: `aws personalize delete-solution`
- boto3: `delete_solution` (client `personalize`)
- IAM actions: `personalize:DeleteSolution`
- Idempotent

Request (`DeleteSolutionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `solutionArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the solution to delete. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeAlgorithm`

- Describes the given algorithm.
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.DescribeAlgorithm`
- CLI: `aws personalize describe-algorithm`
- boto3: `describe_algorithm` (client `personalize`)
- IAM actions: `personalize:DescribeAlgorithm`
- Idempotent

Request (`DescribeAlgorithmRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `algorithmArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the algorithm to describe. |

Response (`DescribeAlgorithmResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `algorithm` | [Algorithm](shapes-1.md#algorithm) |  | A listing of the properties of the algorithm. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeBatchInferenceJob`

- Gets the properties of a batch inference job including name, Amazon Resource Name (ARN), status, input and output configurations, and the ARN of the solution version used to generate the recommendations.
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.DescribeBatchInferenceJob`
- CLI: `aws personalize describe-batch-inference-job`
- boto3: `describe_batch_inference_job` (client `personalize`)
- IAM actions: `personalize:DescribeBatchInferenceJob`
- Idempotent

Request (`DescribeBatchInferenceJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `batchInferenceJobArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the batch inference job to describe. |

Response (`DescribeBatchInferenceJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `batchInferenceJob` | [BatchInferenceJob](shapes-1.md#batchinferencejob) |  | Information on the specified batch inference job. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeBatchSegmentJob`

- Gets the properties of a batch segment job including name, Amazon Resource Name (ARN), status, input and output configurations, and the ARN of the solution version used to generate segments.
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.DescribeBatchSegmentJob`
- CLI: `aws personalize describe-batch-segment-job`
- boto3: `describe_batch_segment_job` (client `personalize`)
- IAM actions: `personalize:DescribeBatchSegmentJob`
- Idempotent

Request (`DescribeBatchSegmentJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `batchSegmentJobArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the batch segment job to describe. |

Response (`DescribeBatchSegmentJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `batchSegmentJob` | [BatchSegmentJob](shapes-1.md#batchsegmentjob) |  | Information on the specified batch segment job. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeCampaign`

- Describes the given campaign, including its status.<br>A campaign can be in one of the following states:<br>- CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED<br>- DELETE PENDING > DELETE IN_PROGRESS<br>When the `status` is `CREATE FAILED`, the response includes the `failureReason` key, which describes why.<br>For more information on campaigns, see [CreateCampaign](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateCampaign.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.DescribeCampaign`
- CLI: `aws personalize describe-campaign`
- boto3: `describe_campaign` (client `personalize`)
- IAM actions: `personalize:DescribeCampaign`
- Idempotent

Request (`DescribeCampaignRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `campaignArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the campaign. |

Response (`DescribeCampaignResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `campaign` | [Campaign](shapes-1.md#campaign) |  | Note:<br>The `latestCampaignUpdate` field is only returned when the campaign has had at least one `UpdateCampaign` call.<br>The properties of the campaign.<br>Note:<br>The `latestCampaignUpdate` field is only returned when the campaign has had at least one `UpdateCampaign` call. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeDataDeletionJob`

- Describes the data deletion job created by [CreateDataDeletionJob](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateDataDeletionJob.html), including the job status.
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.DescribeDataDeletionJob`
- CLI: `aws personalize describe-data-deletion-job`
- boto3: `describe_data_deletion_job` (client `personalize`)
- IAM actions: `personalize:DescribeDataDeletionJob`
- Idempotent

Request (`DescribeDataDeletionJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataDeletionJobArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the data deletion job. |

Response (`DescribeDataDeletionJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `dataDeletionJob` | [DataDeletionJob](shapes-1.md#datadeletionjob) |  | Information about the data deletion job, including the status.<br>The status is one of the following values:<br>- PENDING<br>- IN_PROGRESS<br>- COMPLETED<br>- FAILED |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeDataset`

- Describes the given dataset. For more information on datasets, see [CreateDataset](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateDataset.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.DescribeDataset`
- CLI: `aws personalize describe-dataset`
- boto3: `describe_dataset` (client `personalize`)
- IAM actions: `personalize:DescribeDataset`
- Idempotent

Request (`DescribeDatasetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `datasetArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset to describe. |

Response (`DescribeDatasetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `dataset` | [Dataset](shapes-1.md#dataset) |  | A listing of the dataset's properties. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeDatasetExportJob`

- Describes the dataset export job created by [CreateDatasetExportJob](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateDatasetExportJob.html), including the export job status.
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.DescribeDatasetExportJob`
- CLI: `aws personalize describe-dataset-export-job`
- boto3: `describe_dataset_export_job` (client `personalize`)
- IAM actions: `personalize:DescribeDatasetExportJob`
- Idempotent

Request (`DescribeDatasetExportJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `datasetExportJobArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset export job to describe. |

Response (`DescribeDatasetExportJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `datasetExportJob` | [DatasetExportJob](shapes-1.md#datasetexportjob) |  | Information about the dataset export job, including the status.<br>The status is one of the following values:<br>- CREATE PENDING<br>- CREATE IN_PROGRESS<br>- ACTIVE<br>- CREATE FAILED |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeDatasetGroup`

- Describes the given dataset group. For more information on dataset groups, see [CreateDatasetGroup](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateDatasetGroup.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.DescribeDatasetGroup`
- CLI: `aws personalize describe-dataset-group`
- boto3: `describe_dataset_group` (client `personalize`)
- IAM actions: `personalize:DescribeDatasetGroup`
- Idempotent

Request (`DescribeDatasetGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `datasetGroupArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset group to describe. |

Response (`DescribeDatasetGroupResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `datasetGroup` | [DatasetGroup](shapes-1.md#datasetgroup) |  | A listing of the dataset group's properties. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeDatasetImportJob`

- Describes the dataset import job created by [CreateDatasetImportJob](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateDatasetImportJob.html), including the import job status.
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.DescribeDatasetImportJob`
- CLI: `aws personalize describe-dataset-import-job`
- boto3: `describe_dataset_import_job` (client `personalize`)
- IAM actions: `personalize:DescribeDatasetImportJob`
- Idempotent

Request (`DescribeDatasetImportJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `datasetImportJobArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset import job to describe. |

Response (`DescribeDatasetImportJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `datasetImportJob` | [DatasetImportJob](shapes-1.md#datasetimportjob) |  | Information about the dataset import job, including the status.<br>The status is one of the following values:<br>- CREATE PENDING<br>- CREATE IN_PROGRESS<br>- ACTIVE<br>- CREATE FAILED |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeEventTracker`

- Describes an event tracker. The response includes the `trackingId` and `status` of the event tracker. For more information on event trackers, see [CreateEventTracker](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateEventTracker.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.DescribeEventTracker`
- CLI: `aws personalize describe-event-tracker`
- boto3: `describe_event_tracker` (client `personalize`)
- IAM actions: `personalize:DescribeEventTracker`
- Idempotent

Request (`DescribeEventTrackerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventTrackerArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the event tracker to describe. |

Response (`DescribeEventTrackerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `eventTracker` | [EventTracker](shapes-1.md#eventtracker) |  | An object that describes the event tracker. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeFeatureTransformation`

- Describes the given feature transformation.
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.DescribeFeatureTransformation`
- CLI: `aws personalize describe-feature-transformation`
- boto3: `describe_feature_transformation` (client `personalize`)
- IAM actions: `personalize:DescribeFeatureTransformation`
- Idempotent

Request (`DescribeFeatureTransformationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `featureTransformationArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the feature transformation to describe. |

Response (`DescribeFeatureTransformationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `featureTransformation` | [FeatureTransformation](shapes-1.md#featuretransformation) |  | A listing of the FeatureTransformation properties. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeFilter`

- Describes a filter's properties.
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.DescribeFilter`
- CLI: `aws personalize describe-filter`
- boto3: `describe_filter` (client `personalize`)
- IAM actions: `personalize:DescribeFilter`
- Idempotent

Request (`DescribeFilterRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filterArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the filter to describe. |

Response (`DescribeFilterResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `filter` | [Filter](shapes-1.md#filter) |  | The filter's details. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeMetricAttribution`

- Describes a metric attribution.
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.DescribeMetricAttribution`
- CLI: `aws personalize describe-metric-attribution`
- boto3: `describe_metric_attribution` (client `personalize`)
- IAM actions: `personalize:DescribeMetricAttribution`

Request (`DescribeMetricAttributionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metricAttributionArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The metric attribution's Amazon Resource Name (ARN). |

Response (`DescribeMetricAttributionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `metricAttribution` | [MetricAttribution](shapes-1.md#metricattribution) |  | The details of the metric attribution. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeRecipe`

- Describes a recipe.<br>A recipe contains three items:<br>- An algorithm that trains a model.<br>- Hyperparameters that govern the training.<br>- Feature transformation information for modifying the input data before training.<br>Amazon Personalize provides a set of predefined recipes. You specify a recipe when you create a solution with the [CreateSolution](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateSolution.html) API. `CreateSolution` trains a model by using the algorithm in the specified recipe and a training dataset. The solution, when deployed as a campaign, can provide recommendations using the [GetRecommendations](https://docs.aws.amazon.com/personalize/latest/dg/API_RS_GetRecommendations.html) API.
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.DescribeRecipe`
- CLI: `aws personalize describe-recipe`
- boto3: `describe_recipe` (client `personalize`)
- IAM actions: `personalize:DescribeRecipe`
- Idempotent

Request (`DescribeRecipeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recipeArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the recipe to describe. |

Response (`DescribeRecipeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `recipe` | [Recipe](shapes-1.md#recipe) |  | An object that describes the recipe. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeRecommender`

- Describes the given recommender, including its status.<br>A recommender can be in one of the following states:<br>- CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED<br>- STOP PENDING > STOP IN_PROGRESS > INACTIVE > START PENDING > START IN_PROGRESS > ACTIVE<br>- DELETE PENDING > DELETE IN_PROGRESS<br>When the `status` is `CREATE FAILED`, the response includes the `failureReason` key, which describes why.<br>The `modelMetrics` key is null when the recommender is being created or deleted.<br>For more information on recommenders, see [CreateRecommender](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateRecommender.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.DescribeRecommender`
- CLI: `aws personalize describe-recommender`
- boto3: `describe_recommender` (client `personalize`)
- IAM actions: `personalize:DescribeRecommender`
- Idempotent

Request (`DescribeRecommenderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recommenderArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the recommender to describe. |

Response (`DescribeRecommenderResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `recommender` | [Recommender](shapes-1.md#recommender) |  | The properties of the recommender. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeSchema`

- Describes a schema. For more information on schemas, see [CreateSchema](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateSchema.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.DescribeSchema`
- CLI: `aws personalize describe-schema`
- boto3: `describe_schema` (client `personalize`)
- IAM actions: `personalize:DescribeSchema`
- Idempotent

Request (`DescribeSchemaRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `schemaArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the schema to retrieve. |

Response (`DescribeSchemaResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `schema` | [DatasetSchema](shapes-1.md#datasetschema) |  | The requested schema. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeSolution`

- Describes a solution. For more information on solutions, see [CreateSolution](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateSolution.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.DescribeSolution`
- CLI: `aws personalize describe-solution`
- boto3: `describe_solution` (client `personalize`)
- IAM actions: `personalize:DescribeSolution`
- Idempotent

Request (`DescribeSolutionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `solutionArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the solution to describe. |

Response (`DescribeSolutionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `solution` | [Solution](shapes-1.md#solution) |  | An object that describes the solution. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeSolutionVersion`

- Describes a specific version of a solution. For more information on solutions, see [CreateSolution](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateSolution.html)
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.DescribeSolutionVersion`
- CLI: `aws personalize describe-solution-version`
- boto3: `describe_solution_version` (client `personalize`)
- IAM actions: `personalize:DescribeSolutionVersion`
- Idempotent

Request (`DescribeSolutionVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `solutionVersionArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the solution version. |

Response (`DescribeSolutionVersionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `solutionVersion` | [SolutionVersion](shapes-1.md#solutionversion) |  | The solution version. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetSolutionMetrics`

- Gets the metrics for the specified solution version.
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.GetSolutionMetrics`
- CLI: `aws personalize get-solution-metrics`
- boto3: `get_solution_metrics` (client `personalize`)
- IAM actions: `personalize:GetSolutionMetrics`

Request (`GetSolutionMetricsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `solutionVersionArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the solution version for which to get metrics. |

Response (`GetSolutionMetricsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `solutionVersionArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The same solution version ARN as specified in the request. |
| `metrics` | map<string, double> | length 0..100 | The metrics for the solution version. For more information, see [Evaluating a solution version with metrics](https://docs.aws.amazon.com/personalize/latest/dg/working-with-training-metrics.html). |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListBatchInferenceJobs`

- Gets a list of the batch inference jobs that have been performed off of a solution version.
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.ListBatchInferenceJobs`
- CLI: `aws personalize list-batch-inference-jobs`
- boto3: `list_batch_inference_jobs` (client `personalize`)
- IAM actions: `personalize:ListBatchInferenceJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `batchInferenceJobs`, pageSize `maxResults`
- Idempotent

Request (`ListBatchInferenceJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `solutionVersionArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the solution version from which the batch inference jobs were created. |
| `nextToken` | string | no | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | The token to request the next page of results. |
| `maxResults` | integer | no | range 1..100 | The maximum number of batch inference job results to return in each page. The default value is 100. |

Response (`ListBatchInferenceJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `batchInferenceJobs` | list<[BatchInferenceJobSummary](shapes-1.md#batchinferencejobsummary)> | length 0..100 | A list containing information on each job that is returned. |
| `nextToken` | string | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | The token to use to retrieve the next page of results. The value is `null` when there are no more results to return. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListBatchSegmentJobs`

- Gets a list of the batch segment jobs that have been performed off of a solution version that you specify.
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.ListBatchSegmentJobs`
- CLI: `aws personalize list-batch-segment-jobs`
- boto3: `list_batch_segment_jobs` (client `personalize`)
- IAM actions: `personalize:ListBatchSegmentJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `batchSegmentJobs`, pageSize `maxResults`
- Idempotent

Request (`ListBatchSegmentJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `solutionVersionArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the solution version that the batch segment jobs used to generate batch segments. |
| `nextToken` | string | no | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | The token to request the next page of results. |
| `maxResults` | integer | no | range 1..100 | The maximum number of batch segment job results to return in each page. The default value is 100. |

Response (`ListBatchSegmentJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `batchSegmentJobs` | list<[BatchSegmentJobSummary](shapes-1.md#batchsegmentjobsummary)> | length 0..100 | A list containing information on each job that is returned. |
| `nextToken` | string | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | The token to use to retrieve the next page of results. The value is `null` when there are no more results to return. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListCampaigns`

- Returns a list of campaigns that use the given solution. When a solution is not specified, all the campaigns associated with the account are listed. The response provides the properties for each campaign, including the Amazon Resource Name (ARN). For more information on campaigns, see [CreateCampaign](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateCampaign.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.ListCampaigns`
- CLI: `aws personalize list-campaigns`
- boto3: `list_campaigns` (client `personalize`)
- IAM actions: `personalize:ListCampaigns`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `campaigns`, pageSize `maxResults`
- Idempotent

Request (`ListCampaignsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `solutionArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the solution to list the campaigns for. When a solution is not specified, all the campaigns associated with the account are listed. |
| `nextToken` | string | no | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | A token returned from the previous call to [ListCampaigns](https://docs.aws.amazon.com/personalize/latest/dg/API_ListCampaigns.html) for getting the next set of campaigns (if they exist). |
| `maxResults` | integer | no | range 1..100 | The maximum number of campaigns to return. |

Response (`ListCampaignsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `campaigns` | list<[CampaignSummary](shapes-1.md#campaignsummary)> | length 0..100 | A list of the campaigns. |
| `nextToken` | string | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | A token for getting the next set of campaigns (if they exist). |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListDataDeletionJobs`

- Returns a list of data deletion jobs for a dataset group ordered by creation time, with the most recent first. When a dataset group is not specified, all the data deletion jobs associated with the account are listed. The response provides the properties for each job, including the Amazon Resource Name (ARN). For more information on data deletion jobs, see [Deleting users](https://docs.aws.amazon.com/personalize/latest/dg/delete-records.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.ListDataDeletionJobs`
- CLI: `aws personalize list-data-deletion-jobs`
- boto3: `list_data_deletion_jobs` (client `personalize`)
- IAM actions: `personalize:ListDataDeletionJobs`
- Idempotent

Request (`ListDataDeletionJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `datasetGroupArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset group to list data deletion jobs for. |
| `nextToken` | string | no | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | A token returned from the previous call to `ListDataDeletionJobs` for getting the next set of jobs (if they exist). |
| `maxResults` | integer | no | range 1..100 | The maximum number of data deletion jobs to return. |

Response (`ListDataDeletionJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `dataDeletionJobs` | list<[DataDeletionJobSummary](shapes-1.md#datadeletionjobsummary)> | length 0..100 | The list of data deletion jobs. |
| `nextToken` | string | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | A token for getting the next set of data deletion jobs (if they exist). |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListDatasetExportJobs`

- Returns a list of dataset export jobs that use the given dataset. When a dataset is not specified, all the dataset export jobs associated with the account are listed. The response provides the properties for each dataset export job, including the Amazon Resource Name (ARN). For more information on dataset export jobs, see [CreateDatasetExportJob](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateDatasetExportJob.html). For more information on datasets, see [CreateDataset](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateDataset.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.ListDatasetExportJobs`
- CLI: `aws personalize list-dataset-export-jobs`
- boto3: `list_dataset_export_jobs` (client `personalize`)
- IAM actions: `personalize:ListDatasetExportJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `datasetExportJobs`, pageSize `maxResults`
- Idempotent

Request (`ListDatasetExportJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `datasetArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset to list the dataset export jobs for. |
| `nextToken` | string | no | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | A token returned from the previous call to `ListDatasetExportJobs` for getting the next set of dataset export jobs (if they exist). |
| `maxResults` | integer | no | range 1..100 | The maximum number of dataset export jobs to return. |

Response (`ListDatasetExportJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `datasetExportJobs` | list<[DatasetExportJobSummary](shapes-1.md#datasetexportjobsummary)> | length 0..100 | The list of dataset export jobs. |
| `nextToken` | string | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | A token for getting the next set of dataset export jobs (if they exist). |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListDatasetGroups`

- Returns a list of dataset groups. The response provides the properties for each dataset group, including the Amazon Resource Name (ARN). For more information on dataset groups, see [CreateDatasetGroup](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateDatasetGroup.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.ListDatasetGroups`
- CLI: `aws personalize list-dataset-groups`
- boto3: `list_dataset_groups` (client `personalize`)
- IAM actions: `personalize:ListDatasetGroups`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `datasetGroups`, pageSize `maxResults`
- Idempotent

Request (`ListDatasetGroupsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | A token returned from the previous call to `ListDatasetGroups` for getting the next set of dataset groups (if they exist). |
| `maxResults` | integer | no | range 1..100 | The maximum number of dataset groups to return. |

Response (`ListDatasetGroupsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `datasetGroups` | list<[DatasetGroupSummary](shapes-1.md#datasetgroupsummary)> | length 0..100 | The list of your dataset groups. |
| `nextToken` | string | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | A token for getting the next set of dataset groups (if they exist). |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListDatasetImportJobs`

- Returns a list of dataset import jobs that use the given dataset. When a dataset is not specified, all the dataset import jobs associated with the account are listed. The response provides the properties for each dataset import job, including the Amazon Resource Name (ARN). For more information on dataset import jobs, see [CreateDatasetImportJob](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateDatasetImportJob.html). For more information on datasets, see [CreateDataset](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateDataset.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.ListDatasetImportJobs`
- CLI: `aws personalize list-dataset-import-jobs`
- boto3: `list_dataset_import_jobs` (client `personalize`)
- IAM actions: `personalize:ListDatasetImportJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `datasetImportJobs`, pageSize `maxResults`
- Idempotent

Request (`ListDatasetImportJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `datasetArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset to list the dataset import jobs for. |
| `nextToken` | string | no | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | A token returned from the previous call to `ListDatasetImportJobs` for getting the next set of dataset import jobs (if they exist). |
| `maxResults` | integer | no | range 1..100 | The maximum number of dataset import jobs to return. |

Response (`ListDatasetImportJobsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `datasetImportJobs` | list<[DatasetImportJobSummary](shapes-1.md#datasetimportjobsummary)> | length 0..100 | The list of dataset import jobs. |
| `nextToken` | string | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | A token for getting the next set of dataset import jobs (if they exist). |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListDatasets`

- Returns the list of datasets contained in the given dataset group. The response provides the properties for each dataset, including the Amazon Resource Name (ARN). For more information on datasets, see [CreateDataset](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateDataset.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.ListDatasets`
- CLI: `aws personalize list-datasets`
- boto3: `list_datasets` (client `personalize`)
- IAM actions: `personalize:ListDatasets`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `datasets`, pageSize `maxResults`
- Idempotent

Request (`ListDatasetsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `datasetGroupArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset group that contains the datasets to list. |
| `nextToken` | string | no | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | A token returned from the previous call to `ListDatasets` for getting the next set of dataset import jobs (if they exist). |
| `maxResults` | integer | no | range 1..100 | The maximum number of datasets to return. |

Response (`ListDatasetsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `datasets` | list<[DatasetSummary](shapes-1.md#datasetsummary)> | length 0..100 | An array of `Dataset` objects. Each object provides metadata information. |
| `nextToken` | string | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | A token for getting the next set of datasets (if they exist). |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListEventTrackers`

- Returns the list of event trackers associated with the account. The response provides the properties for each event tracker, including the Amazon Resource Name (ARN) and tracking ID. For more information on event trackers, see [CreateEventTracker](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateEventTracker.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.ListEventTrackers`
- CLI: `aws personalize list-event-trackers`
- boto3: `list_event_trackers` (client `personalize`)
- IAM actions: `personalize:ListEventTrackers`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `eventTrackers`, pageSize `maxResults`
- Idempotent

Request (`ListEventTrackersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `datasetGroupArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of a dataset group used to filter the response. |
| `nextToken` | string | no | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | A token returned from the previous call to `ListEventTrackers` for getting the next set of event trackers (if they exist). |
| `maxResults` | integer | no | range 1..100 | The maximum number of event trackers to return. |

Response (`ListEventTrackersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `eventTrackers` | list<[EventTrackerSummary](shapes-1.md#eventtrackersummary)> | length 0..100 | A list of event trackers. |
| `nextToken` | string | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | A token for getting the next set of event trackers (if they exist). |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListFilters`

- Lists all filters that belong to a given dataset group.
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.ListFilters`
- CLI: `aws personalize list-filters`
- boto3: `list_filters` (client `personalize`)
- IAM actions: `personalize:ListFilters`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `Filters`, pageSize `maxResults`
- Idempotent

Request (`ListFiltersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `datasetGroupArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the dataset group that contains the filters. |
| `nextToken` | string | no | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | A token returned from the previous call to `ListFilters` for getting the next set of filters (if they exist). |
| `maxResults` | integer | no | range 1..100 | The maximum number of filters to return. |

Response (`ListFiltersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Filters` | list<[FilterSummary](shapes-1.md#filtersummary)> | length 0..100 | A list of returned filters. |
| `nextToken` | string | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | A token for getting the next set of filters (if they exist). |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListMetricAttributionMetrics`

- Lists the metrics for the metric attribution.
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.ListMetricAttributionMetrics`
- CLI: `aws personalize list-metric-attribution-metrics`
- boto3: `list_metric_attribution_metrics` (client `personalize`)
- IAM actions: `personalize:ListMetricAttributionMetrics`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `metrics`, pageSize `maxResults`
- Idempotent

Request (`ListMetricAttributionMetricsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metricAttributionArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the metric attribution to retrieve attributes for. |
| `nextToken` | string | no | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | Specify the pagination token from a previous request to retrieve the next page of results. |
| `maxResults` | integer | no | range 1..100 | The maximum number of metrics to return in one page of results. |

Response (`ListMetricAttributionMetricsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `metrics` | list<[MetricAttribute](shapes-1.md#metricattribute)> | length 0..10 | The metrics for the specified metric attribution. |
| `nextToken` | string | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | Specify the pagination token from a previous `ListMetricAttributionMetricsResponse` request to retrieve the next page of results. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListMetricAttributions`

- Lists metric attributions.
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.ListMetricAttributions`
- CLI: `aws personalize list-metric-attributions`
- boto3: `list_metric_attributions` (client `personalize`)
- IAM actions: `personalize:ListMetricAttributions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `metricAttributions`, pageSize `maxResults`
- Idempotent

Request (`ListMetricAttributionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `datasetGroupArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The metric attributions' dataset group Amazon Resource Name (ARN). |
| `nextToken` | string | no | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | Specify the pagination token from a previous request to retrieve the next page of results. |
| `maxResults` | integer | no | range 1..100 | The maximum number of metric attributions to return in one page of results. |

Response (`ListMetricAttributionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `metricAttributions` | list<[MetricAttributionSummary](shapes-1.md#metricattributionsummary)> | length 0..100 | The list of metric attributions. |
| `nextToken` | string | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | Specify the pagination token from a previous request to retrieve the next page of results. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListRecipes`

- Returns a list of available recipes. The response provides the properties for each recipe, including the recipe's Amazon Resource Name (ARN).
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.ListRecipes`
- CLI: `aws personalize list-recipes`
- boto3: `list_recipes` (client `personalize`)
- IAM actions: `personalize:ListRecipes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `recipes`, pageSize `maxResults`
- Idempotent

Request (`ListRecipesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recipeProvider` | [RecipeProvider](shapes-1.md#recipeprovider) | no |  | The default is `SERVICE`. |
| `nextToken` | string | no | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | A token returned from the previous call to `ListRecipes` for getting the next set of recipes (if they exist). |
| `maxResults` | integer | no | range 1..100 | The maximum number of recipes to return. |
| `domain` | [Domain](shapes-1.md#domain) | no |  | Filters returned recipes by domain for a Domain dataset group. Only recipes (Domain dataset group use cases) for this domain are included in the response. If you don't specify a domain, all recipes are returned. |

Response (`ListRecipesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `recipes` | list<[RecipeSummary](shapes-1.md#recipesummary)> | length 0..100 | The list of available recipes. |
| `nextToken` | string | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | A token for getting the next set of recipes. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListRecommenders`

- Returns a list of recommenders in a given Domain dataset group. When a Domain dataset group is not specified, all the recommenders associated with the account are listed. The response provides the properties for each recommender, including the Amazon Resource Name (ARN). For more information on recommenders, see [CreateRecommender](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateRecommender.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.ListRecommenders`
- CLI: `aws personalize list-recommenders`
- boto3: `list_recommenders` (client `personalize`)
- IAM actions: `personalize:ListRecommenders`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `recommenders`, pageSize `maxResults`
- Idempotent

Request (`ListRecommendersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `datasetGroupArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the Domain dataset group to list the recommenders for. When a Domain dataset group is not specified, all the recommenders associated with the account are listed. |
| `nextToken` | string | no | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | A token returned from the previous call to `ListRecommenders` for getting the next set of recommenders (if they exist). |
| `maxResults` | integer | no | range 1..100 | The maximum number of recommenders to return. |

Response (`ListRecommendersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `recommenders` | list<[RecommenderSummary](shapes-1.md#recommendersummary)> | length 0..100 | A list of the recommenders. |
| `nextToken` | string | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | A token for getting the next set of recommenders (if they exist). |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListSchemas`

- Returns the list of schemas associated with the account. The response provides the properties for each schema, including the Amazon Resource Name (ARN). For more information on schemas, see [CreateSchema](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateSchema.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.ListSchemas`
- CLI: `aws personalize list-schemas`
- boto3: `list_schemas` (client `personalize`)
- IAM actions: `personalize:ListSchemas`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `schemas`, pageSize `maxResults`
- Idempotent

Request (`ListSchemasRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | A token returned from the previous call to `ListSchemas` for getting the next set of schemas (if they exist). |
| `maxResults` | integer | no | range 1..100 | The maximum number of schemas to return. |

Response (`ListSchemasResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `schemas` | list<[DatasetSchemaSummary](shapes-1.md#datasetschemasummary)> | length 0..100 | A list of schemas. |
| `nextToken` | string | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | A token used to get the next set of schemas (if they exist). |

Errors: [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListSolutionVersions`

- Returns a list of solution versions for the given solution. When a solution is not specified, all the solution versions associated with the account are listed. The response provides the properties for each solution version, including the Amazon Resource Name (ARN).
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.ListSolutionVersions`
- CLI: `aws personalize list-solution-versions`
- boto3: `list_solution_versions` (client `personalize`)
- IAM actions: `personalize:ListSolutionVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `solutionVersions`, pageSize `maxResults`
- Idempotent

Request (`ListSolutionVersionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `solutionArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the solution. |
| `nextToken` | string | no | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | A token returned from the previous call to `ListSolutionVersions` for getting the next set of solution versions (if they exist). |
| `maxResults` | integer | no | range 1..100 | The maximum number of solution versions to return. |

Response (`ListSolutionVersionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `solutionVersions` | list<[SolutionVersionSummary](shapes-1.md#solutionversionsummary)> | length 0..100 | A list of solution versions describing the version properties. |
| `nextToken` | string | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | A token for getting the next set of solution versions (if they exist). |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/personalize/service/2018-05-22/personalize-2018-05-22.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_personalize.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/personalize/2018-05-22/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/personalize/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
