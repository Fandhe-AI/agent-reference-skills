---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/personalize/service/2018-05-22/personalize-2018-05-22.json
---

# Amazon Personalize data types (personalize)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `personalize`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/personalize/service/2018-05-22/personalize-2018-05-22.json#L8196-L8206 (shape `RecipeProvider`, lines 8196-8206 of the model file, verbatim):

```json
    "com.amazonaws.personalize#RecipeProvider": {
      "type": "enum",
      "members": {
        "SERVICE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "SERVICE"
          }
        }
      }
    },
```

## Options / Props

### Algorithm

- Kind: structure
- Describes a custom algorithm.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the algorithm. |
| `algorithmArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the algorithm. |
| `algorithmImage` | [AlgorithmImage](shapes-1.md#algorithmimage) | no |  | The URI of the Docker container for the algorithm image. |
| `defaultHyperParameters` | map<string, string> | no | length 0..100 | Specifies the default hyperparameters. |
| `defaultHyperParameterRanges` | [DefaultHyperParameterRanges](shapes-1.md#defaulthyperparameterranges) | no |  | Specifies the default hyperparameters, their ranges, and whether they are tunable. A tunable hyperparameter can have its value determined during hyperparameter optimization (HPO). |
| `defaultResourceConfig` | map<string, string> | no | length 0..100 | Specifies the default maximum number of training jobs and parallel training jobs. |
| `trainingInputMode` | string | no | length 0..256 | The training input mode. |
| `roleArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the role. |
| `creationDateTime` | timestamp | no |  | The date and time (in Unix time) that the algorithm was created. |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time (in Unix time) that the algorithm was last updated. |

### AlgorithmImage

- Kind: structure
- Describes an algorithm image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the algorithm image. |
| `dockerURI` | string | yes | length 0..256 | The URI of the Docker container for the algorithm image. |

### AutoMLConfig

- Kind: structure
- When the solution performs AutoML (`performAutoML` is true in [CreateSolution](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateSolution.html)), Amazon Personalize determines which recipe, from the specified list, optimizes the given metric. Amazon Personalize then uses that recipe for the solution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metricName` | string | no | length 0..256 | The metric to optimize. |
| `recipeList` | list<string> | no | length 0..100 | The list of candidate recipes. |

### AutoMLResult

- Kind: structure
- When the solution performs AutoML (`performAutoML` is true in [CreateSolution](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateSolution.html)), specifies the recipe that best optimized the specified metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bestRecipeArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the best recipe. |

### AutoTrainingConfig

- Kind: structure
- The automatic training configuration to use when `performAutoTraining` is true.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `schedulingExpression` | string | no | length 1..16; pattern `^rate\(\d+ days?\)$` | Specifies how often to automatically train new solution versions. Specify a rate expression in rate(value unit) format. For value, specify a number between 1 and 30. For unit, specify `day` or `days`. For example, to automatically create a new solution version every 5 days, specify `rate(5 days)`. The default is every 7 days.<br>For more information about auto training, see [Creating and configuring a solution](https://docs.aws.amazon.com/personalize/latest/dg/customizing-solution-config.html). |

### BatchInferenceJob

- Kind: structure
- Contains information on a batch inference job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobName` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the batch inference job. |
| `batchInferenceJobArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the batch inference job. |
| `filterArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the filter used on the batch inference job. |
| `failureReason` | string | no |  | If the batch inference job failed, the reason for the failure. |
| `solutionVersionArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the solution version from which the batch inference job was created. |
| `numResults` | integer | no |  | The number of recommendations generated by the batch inference job. This number includes the error messages generated for failed input records. |
| `jobInput` | [BatchInferenceJobInput](shapes-1.md#batchinferencejobinput) | no |  | The Amazon S3 path that leads to the input data used to generate the batch inference job. |
| `jobOutput` | [BatchInferenceJobOutput](shapes-1.md#batchinferencejoboutput) | no |  | The Amazon S3 bucket that contains the output data generated by the batch inference job. |
| `batchInferenceJobConfig` | [BatchInferenceJobConfig](shapes-1.md#batchinferencejobconfig) | no |  | A string to string map of the configuration details of a batch inference job. |
| `roleArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the Amazon Identity and Access Management (IAM) role that requested the batch inference job. |
| `batchInferenceJobMode` | [BatchInferenceJobMode](shapes-1.md#batchinferencejobmode) | no |  | The job's mode. |
| `themeGenerationConfig` | [ThemeGenerationConfig](shapes-1.md#themegenerationconfig) | no |  | The job's theme generation settings. |
| `status` | string | no | length 0..256 | The status of the batch inference job. The status is one of the following values:<br>- PENDING<br>- IN PROGRESS<br>- ACTIVE<br>- CREATE FAILED |
| `creationDateTime` | timestamp | no |  | The time at which the batch inference job was created. |
| `lastUpdatedDateTime` | timestamp | no |  | The time at which the batch inference job was last updated. |

### BatchInferenceJobConfig

- Kind: structure
- The configuration details of a batch inference job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `itemExplorationConfig` | map<string, string> | no | length 0..100 | A string to string map specifying the exploration configuration hyperparameters, including `explorationWeight` and `explorationItemAgeCutOff`, you want to use to configure the amount of item exploration Amazon Personalize uses when recommending items. See [User-Personalization](https://docs.aws.amazon.com/personalize/latest/dg/native-recipe-new-item-USER_PERSONALIZATION.html). |
| `rankingInfluence` | map<[RankingInfluenceType](shapes-1.md#rankinginfluencetype), double> | no |  | A map of ranking influence values for POPULARITY and FRESHNESS. For each key, specify a numerical value between 0.0 and 1.0 that determines how much influence that ranking factor has on the final recommendations. A value closer to 1.0 gives more weight to the factor, while a value closer to 0.0 reduces its influence. |

### BatchInferenceJobInput

- Kind: structure
- The input configuration of a batch inference job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3DataSource` | [S3DataConfig](shapes-1.md#s3dataconfig) | yes |  | The URI of the Amazon S3 location that contains your input data. The Amazon S3 bucket must be in the same region as the API endpoint you are calling. |

### BatchInferenceJobMode

- Kind: enum

| Value | Description |
|---|---|
| `BATCH_INFERENCE` |  |
| `THEME_GENERATION` |  |

### BatchInferenceJobOutput

- Kind: structure
- The output configuration parameters of a batch inference job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3DataDestination` | [S3DataConfig](shapes-1.md#s3dataconfig) | yes |  | Information on the Amazon S3 bucket in which the batch inference job's output is stored. |

### BatchInferenceJobSummary

- Kind: structure
- A truncated version of the [BatchInferenceJob](https://docs.aws.amazon.com/personalize/latest/dg/API_BatchInferenceJob.html). The [ListBatchInferenceJobs](https://docs.aws.amazon.com/personalize/latest/dg/API_ListBatchInferenceJobs.html) operation returns a list of batch inference job summaries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `batchInferenceJobArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the batch inference job. |
| `jobName` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the batch inference job. |
| `status` | string | no | length 0..256 | The status of the batch inference job. The status is one of the following values:<br>- PENDING<br>- IN PROGRESS<br>- ACTIVE<br>- CREATE FAILED |
| `creationDateTime` | timestamp | no |  | The time at which the batch inference job was created. |
| `lastUpdatedDateTime` | timestamp | no |  | The time at which the batch inference job was last updated. |
| `failureReason` | string | no |  | If the batch inference job failed, the reason for the failure. |
| `solutionVersionArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the solution version used by the batch inference job. |
| `batchInferenceJobMode` | [BatchInferenceJobMode](shapes-1.md#batchinferencejobmode) | no |  | The job's mode. |

### BatchSegmentJob

- Kind: structure
- Contains information on a batch segment job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobName` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the batch segment job. |
| `batchSegmentJobArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the batch segment job. |
| `filterArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the filter used on the batch segment job. |
| `failureReason` | string | no |  | If the batch segment job failed, the reason for the failure. |
| `solutionVersionArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the solution version used by the batch segment job to generate batch segments. |
| `numResults` | integer | no |  | The number of predicted users generated by the batch segment job for each line of input data. The maximum number of users per segment is 5 million. |
| `jobInput` | [BatchSegmentJobInput](shapes-1.md#batchsegmentjobinput) | no |  | The Amazon S3 path that leads to the input data used to generate the batch segment job. |
| `jobOutput` | [BatchSegmentJobOutput](shapes-1.md#batchsegmentjoboutput) | no |  | The Amazon S3 bucket that contains the output data generated by the batch segment job. |
| `roleArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the Amazon Identity and Access Management (IAM) role that requested the batch segment job. |
| `status` | string | no | length 0..256 | The status of the batch segment job. The status is one of the following values:<br>- PENDING<br>- IN PROGRESS<br>- ACTIVE<br>- CREATE FAILED |
| `creationDateTime` | timestamp | no |  | The time at which the batch segment job was created. |
| `lastUpdatedDateTime` | timestamp | no |  | The time at which the batch segment job last updated. |

### BatchSegmentJobInput

- Kind: structure
- The input configuration of a batch segment job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3DataSource` | [S3DataConfig](shapes-1.md#s3dataconfig) | yes |  |  |

### BatchSegmentJobOutput

- Kind: structure
- The output configuration parameters of a batch segment job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3DataDestination` | [S3DataConfig](shapes-1.md#s3dataconfig) | yes |  |  |

### BatchSegmentJobSummary

- Kind: structure
- A truncated version of the [BatchSegmentJob](https://docs.aws.amazon.com/personalize/latest/dg/API_BatchSegmentJob.html) datatype. [ListBatchSegmentJobs](https://docs.aws.amazon.com/personalize/latest/dg/API_ListBatchSegmentJobs.html) operation returns a list of batch segment job summaries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `batchSegmentJobArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the batch segment job. |
| `jobName` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the batch segment job. |
| `status` | string | no | length 0..256 | The status of the batch segment job. The status is one of the following values:<br>- PENDING<br>- IN PROGRESS<br>- ACTIVE<br>- CREATE FAILED |
| `creationDateTime` | timestamp | no |  | The time at which the batch segment job was created. |
| `lastUpdatedDateTime` | timestamp | no |  | The time at which the batch segment job was last updated. |
| `failureReason` | string | no |  | If the batch segment job failed, the reason for the failure. |
| `solutionVersionArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the solution version used by the batch segment job to generate batch segments. |

### Campaign

- Kind: structure
- An object that describes the deployment of a solution version. For more information on campaigns, see [CreateCampaign](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateCampaign.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the campaign. |
| `campaignArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the campaign. |
| `solutionVersionArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the solution version the campaign uses. |
| `minProvisionedTPS` | integer | no | range 1.. | Specifies the requested minimum provisioned transactions (recommendations) per second. A high `minProvisionedTPS` will increase your bill. We recommend starting with 1 for `minProvisionedTPS` (the default). Track your usage using Amazon CloudWatch metrics, and increase the `minProvisionedTPS` as necessary. |
| `campaignConfig` | [CampaignConfig](shapes-1.md#campaignconfig) | no |  | The configuration details of a campaign. |
| `status` | string | no | length 0..256 | The status of the campaign.<br>A campaign can be in one of the following states:<br>- CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED<br>- DELETE PENDING > DELETE IN_PROGRESS |
| `failureReason` | string | no |  | If a campaign fails, the reason behind the failure. |
| `creationDateTime` | timestamp | no |  | The date and time (in Unix format) that the campaign was created. |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time (in Unix format) that the campaign was last updated. |
| `latestCampaignUpdate` | [CampaignUpdateSummary](shapes-1.md#campaignupdatesummary) | no |  | Provides a summary of the properties of a campaign update. For a complete listing, call the [DescribeCampaign](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeCampaign.html) API.<br>Note:<br>The `latestCampaignUpdate` field is only returned when the campaign has had at least one `UpdateCampaign` call. |

### CampaignConfig

- Kind: structure
- The configuration details of a campaign.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `itemExplorationConfig` | map<string, string> | no | length 0..100 | Specifies the exploration configuration hyperparameters, including `explorationWeight` and `explorationItemAgeCutOff`, you want to use to configure the amount of item exploration Amazon Personalize uses when recommending items. Provide `itemExplorationConfig` data only if your solution uses the [User-Personalization](https://docs.aws.amazon.com/personalize/latest/dg/native-recipe-new-item-USER_PERSONALIZATION.html) recipe. |
| `enableMetadataWithRecommendations` | boolean | no |  | Whether metadata with recommendations is enabled for the campaign. If enabled, you can specify the columns from your Items dataset in your request for recommendations. Amazon Personalize returns this data for each item in the recommendation response. For information about enabling metadata for a campaign, see [Enabling metadata in recommendations for a campaign](https://docs.aws.amazon.com/personalize/latest/dg/campaigns.html#create-campaign-return-metadata).<br>If you enable metadata in recommendations, you will incur additional costs. For more information, see [Amazon Personalize pricing](https://aws.amazon.com/personalize/pricing/). |
| `syncWithLatestSolutionVersion` | boolean | no |  | Whether the campaign automatically updates to use the latest solution version (trained model) of a solution. If you specify `True`, you must specify the ARN of your solution for the `SolutionVersionArn` parameter. It must be in `SolutionArn/$LATEST` format. The default is `False` and you must manually update the campaign to deploy the latest solution version.<br>For more information about automatic campaign updates, see [Enabling automatic campaign updates](https://docs.aws.amazon.com/personalize/latest/dg/campaigns.html#create-campaign-automatic-latest-sv-update). |
| `rankingInfluence` | map<[RankingInfluenceType](shapes-1.md#rankinginfluencetype), double> | no |  | A map of ranking influence values for POPULARITY and FRESHNESS. For each key, specify a numerical value between 0.0 and 1.0 that determines how much influence that ranking factor has on the final recommendations. A value closer to 1.0 gives more weight to the factor, while a value closer to 0.0 reduces its influence. |

### CampaignSummary

- Kind: structure
- Provides a summary of the properties of a campaign. For a complete listing, call the [DescribeCampaign](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeCampaign.html) API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the campaign. |
| `campaignArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the campaign. |
| `status` | string | no | length 0..256 | The status of the campaign.<br>A campaign can be in one of the following states:<br>- CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED<br>- DELETE PENDING > DELETE IN_PROGRESS |
| `creationDateTime` | timestamp | no |  | The date and time (in Unix time) that the campaign was created. |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time (in Unix time) that the campaign was last updated. |
| `failureReason` | string | no |  | If a campaign fails, the reason behind the failure. |

### CampaignUpdateSummary

- Kind: structure
- Provides a summary of the properties of a campaign update. For a complete listing, call the [DescribeCampaign](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeCampaign.html) API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `solutionVersionArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the deployed solution version. |
| `minProvisionedTPS` | integer | no | range 1.. | Specifies the requested minimum provisioned transactions (recommendations) per second that Amazon Personalize will support. |
| `campaignConfig` | [CampaignConfig](shapes-1.md#campaignconfig) | no |  |  |
| `status` | string | no | length 0..256 | The status of the campaign update.<br>A campaign update can be in one of the following states:<br>- CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED<br>- DELETE PENDING > DELETE IN_PROGRESS |
| `failureReason` | string | no |  | If a campaign update fails, the reason behind the failure. |
| `creationDateTime` | timestamp | no |  | The date and time (in Unix time) that the campaign update was created. |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time (in Unix time) that the campaign update was last updated. |

### CategoricalHyperParameterRange

- Kind: structure
- Provides the name and range of a categorical hyperparameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 0..256 | The name of the hyperparameter. |
| `values` | list<string> | no | length 0..100 | A list of the categories for the hyperparameter. |

### ContinuousHyperParameterRange

- Kind: structure
- Provides the name and range of a continuous hyperparameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 0..256 | The name of the hyperparameter. |
| `minValue` | double | no | range -1000000..; model default `0` | The minimum allowable value for the hyperparameter. |
| `maxValue` | double | no | range -1000000..; model default `0` | The maximum allowable value for the hyperparameter. |

### DataDeletionJob

- Kind: structure
- Describes a job that deletes all references to specific users from an Amazon Personalize dataset group in batches. For information about creating a data deletion job, see [Deleting users](https://docs.aws.amazon.com/personalize/latest/dg/delete-records.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobName` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the data deletion job. |
| `dataDeletionJobArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the data deletion job. |
| `datasetGroupArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset group the job deletes records from. |
| `dataSource` | [DataSource](shapes-1.md#datasource) | no |  |  |
| `roleArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role that has permissions to read from the Amazon S3 data source. |
| `status` | string | no | length 0..256 | The status of the data deletion job.<br>A data deletion job can have one of the following statuses:<br>- PENDING > IN_PROGRESS > COMPLETED -or- FAILED |
| `numDeleted` | integer | no |  | The number of records deleted by a COMPLETED job. |
| `creationDateTime` | timestamp | no |  | The creation date and time (in Unix time) of the data deletion job. |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time (in Unix time) the data deletion job was last updated. |
| `failureReason` | string | no |  | If a data deletion job fails, provides the reason why. |

### DataDeletionJobSummary

- Kind: structure
- Provides a summary of the properties of a data deletion job. For a complete listing, call the [DescribeDataDeletionJob](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeDataDeletionJob.html) API operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataDeletionJobArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the data deletion job. |
| `datasetGroupArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset group the job deleted records from. |
| `jobName` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the data deletion job. |
| `status` | string | no | length 0..256 | The status of the data deletion job.<br>A data deletion job can have one of the following statuses:<br>- PENDING > IN_PROGRESS > COMPLETED -or- FAILED |
| `creationDateTime` | timestamp | no |  | The creation date and time (in Unix time) of the data deletion job. |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time (in Unix time) the data deletion job was last updated. |
| `failureReason` | string | no |  | If a data deletion job fails, provides the reason why. |

### DataSource

- Kind: structure
- Describes the data source that contains the data to upload to a dataset, or the list of records to delete from Amazon Personalize.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataLocation` | string | no | length 0..256; pattern `^(s3\|http\|https)://.+$` | For dataset import jobs, the path to the Amazon S3 bucket where the data that you want to upload to your dataset is stored. For data deletion jobs, the path to the Amazon S3 bucket that stores the list of records to delete.<br>For example:<br>`s3://bucket-name/folder-name/fileName.csv`<br>If your CSV files are in a folder in your Amazon S3 bucket and you want your import job or data deletion job to consider multiple files, you can specify the path to the folder. With a data deletion job, Amazon Personalize uses all files in the folder and any sub folder. Use the following syntax with a `/` after the folder name:<br>`s3://bucket-name/folder-name/` |

### Dataset

- Kind: structure
- Provides metadata for a dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the dataset. |
| `datasetArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset that you want metadata for. |
| `datasetGroupArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset group. |
| `datasetType` | string | no | length 0..256; pattern `^[A-Za-z_]+$` | One of the following values:<br>- Interactions<br>- Items<br>- Users<br>- Actions<br>- Action_Interactions |
| `schemaArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the associated schema. |
| `status` | string | no | length 0..256 | The status of the dataset.<br>A dataset can be in one of the following states:<br>- CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED<br>- DELETE PENDING > DELETE IN_PROGRESS |
| `creationDateTime` | timestamp | no |  | The creation date and time (in Unix time) of the dataset. |
| `lastUpdatedDateTime` | timestamp | no |  | A time stamp that shows when the dataset was updated. |
| `latestDatasetUpdate` | [DatasetUpdateSummary](shapes-1.md#datasetupdatesummary) | no |  | Describes the latest update to the dataset. |
| `trackingId` | string | no | length 0..256 | The ID of the event tracker for an Action interactions dataset. You specify the tracker's ID in the `PutActionInteractions` API operation. Amazon Personalize uses it to direct new data to the Action interactions dataset in your dataset group. |

### DatasetExportJob

- Kind: structure
- Describes a job that exports a dataset to an Amazon S3 bucket. For more information, see [CreateDatasetExportJob](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateDatasetExportJob.html).<br>A dataset export job can be in one of the following states:<br>- CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobName` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the export job. |
| `datasetExportJobArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset export job. |
| `datasetArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset to export. |
| `ingestionMode` | [IngestionMode](shapes-1.md#ingestionmode) | no |  | The data to export, based on how you imported the data. You can choose to export `BULK` data that you imported using a dataset import job, `PUT` data that you imported incrementally (using the console, PutEvents, PutUsers and PutItems operations), or `ALL` for both types. The default value is `PUT`. |
| `roleArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the IAM service role that has permissions to add data to your output Amazon S3 bucket. |
| `status` | string | no | length 0..256 | The status of the dataset export job.<br>A dataset export job can be in one of the following states:<br>- CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED |
| `jobOutput` | [DatasetExportJobOutput](shapes-1.md#datasetexportjoboutput) | no |  | The path to the Amazon S3 bucket where the job's output is stored. For example:<br>`s3://bucket-name/folder-name/` |
| `creationDateTime` | timestamp | no |  | The creation date and time (in Unix time) of the dataset export job. |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time (in Unix time) the status of the dataset export job was last updated. |
| `failureReason` | string | no |  | If a dataset export job fails, provides the reason why. |

### DatasetExportJobOutput

- Kind: structure
- The output configuration parameters of a dataset export job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3DataDestination` | [S3DataConfig](shapes-1.md#s3dataconfig) | yes |  |  |

### DatasetExportJobSummary

- Kind: structure
- Provides a summary of the properties of a dataset export job. For a complete listing, call the [DescribeDatasetExportJob](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeDatasetExportJob.html) API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `datasetExportJobArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset export job. |
| `jobName` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the dataset export job. |
| `status` | string | no | length 0..256 | The status of the dataset export job.<br>A dataset export job can be in one of the following states:<br>- CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED |
| `creationDateTime` | timestamp | no |  | The date and time (in Unix time) that the dataset export job was created. |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time (in Unix time) that the dataset export job status was last updated. |
| `failureReason` | string | no |  | If a dataset export job fails, the reason behind the failure. |

### DatasetGroup

- Kind: structure
- A dataset group is a collection of related datasets (Item interactions, Users, Items, Actions, Action interactions). You create a dataset group by calling [CreateDatasetGroup](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateDatasetGroup.html). You then create a dataset and add it to a dataset group by calling [CreateDataset](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateDataset.html). The dataset group is used to create and train a solution by calling [CreateSolution](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateSolution.html). A dataset group can contain only one of each type of dataset.<br>You can specify an Key Management Service (KMS) key to encrypt the datasets in the group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the dataset group. |
| `datasetGroupArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset group. |
| `status` | string | no | length 0..256 | The current status of the dataset group.<br>A dataset group can be in one of the following states:<br>- CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED<br>- DELETE PENDING |
| `roleArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the Identity and Access Management (IAM) role that has permissions to access the Key Management Service (KMS) key. Supplying an IAM role is only valid when also specifying a KMS key. |
| `kmsKeyArn` | string | no | length 0..2048; pattern `^arn:aws.*:kms:.*:[0-9]{12}:key/` | The Amazon Resource Name (ARN) of the Key Management Service (KMS) key used to encrypt the datasets. |
| `creationDateTime` | timestamp | no |  | The creation date and time (in Unix time) of the dataset group. |
| `lastUpdatedDateTime` | timestamp | no |  | The last update date and time (in Unix time) of the dataset group. |
| `failureReason` | string | no |  | If creating a dataset group fails, provides the reason why. |
| `domain` | [Domain](shapes-1.md#domain) | no |  | The domain of a Domain dataset group. |

### DatasetGroupSummary

- Kind: structure
- Provides a summary of the properties of a dataset group. For a complete listing, call the [DescribeDatasetGroup](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeDatasetGroup.html) API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the dataset group. |
| `datasetGroupArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset group. |
| `status` | string | no | length 0..256 | The status of the dataset group.<br>A dataset group can be in one of the following states:<br>- CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED<br>- DELETE PENDING |
| `creationDateTime` | timestamp | no |  | The date and time (in Unix time) that the dataset group was created. |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time (in Unix time) that the dataset group was last updated. |
| `failureReason` | string | no |  | If creating a dataset group fails, the reason behind the failure. |
| `domain` | [Domain](shapes-1.md#domain) | no |  | The domain of a Domain dataset group. |

### DatasetImportJob

- Kind: structure
- Describes a job that imports training data from a data source (Amazon S3 bucket) to an Amazon Personalize dataset. For more information, see [CreateDatasetImportJob](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateDatasetImportJob.html).<br>A dataset import job can be in one of the following states:<br>- CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobName` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the import job. |
| `datasetImportJobArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the dataset import job. |
| `datasetArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset that receives the imported data. |
| `dataSource` | [DataSource](shapes-1.md#datasource) | no |  | The Amazon S3 bucket that contains the training data to import. |
| `roleArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the IAM role that has permissions to read from the Amazon S3 data source. |
| `status` | string | no | length 0..256 | The status of the dataset import job.<br>A dataset import job can be in one of the following states:<br>- CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED |
| `creationDateTime` | timestamp | no |  | The creation date and time (in Unix time) of the dataset import job. |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time (in Unix time) the dataset was last updated. |
| `failureReason` | string | no |  | If a dataset import job fails, provides the reason why. |
| `importMode` | [ImportMode](shapes-1.md#importmode) | no |  | The import mode used by the dataset import job to import new records. |
| `publishAttributionMetricsToS3` | boolean | no |  | Whether the job publishes metrics to Amazon S3 for a metric attribution. |

### DatasetImportJobSummary

- Kind: structure
- Provides a summary of the properties of a dataset import job. For a complete listing, call the [DescribeDatasetImportJob](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeDatasetImportJob.html) API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `datasetImportJobArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset import job. |
| `jobName` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the dataset import job. |
| `status` | string | no | length 0..256 | The status of the dataset import job.<br>A dataset import job can be in one of the following states:<br>- CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED |
| `creationDateTime` | timestamp | no |  | The date and time (in Unix time) that the dataset import job was created. |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time (in Unix time) that the dataset import job status was last updated. |
| `failureReason` | string | no |  | If a dataset import job fails, the reason behind the failure. |
| `importMode` | [ImportMode](shapes-1.md#importmode) | no |  | The import mode the dataset import job used to update the data in the dataset. For more information see [Updating existing bulk data](https://docs.aws.amazon.com/personalize/latest/dg/updating-existing-bulk-data.html). |

### DatasetSchema

- Kind: structure
- Describes the schema for a dataset. For more information on schemas, see [CreateSchema](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateSchema.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the schema. |
| `schemaArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the schema. |
| `schema` | string | no | length 0..20000 | The schema. |
| `creationDateTime` | timestamp | no |  | The date and time (in Unix time) that the schema was created. |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time (in Unix time) that the schema was last updated. |
| `domain` | [Domain](shapes-1.md#domain) | no |  | The domain of a schema that you created for a dataset in a Domain dataset group. |

### DatasetSchemaSummary

- Kind: structure
- Provides a summary of the properties of a dataset schema. For a complete listing, call the [DescribeSchema](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeSchema.html) API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the schema. |
| `schemaArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the schema. |
| `creationDateTime` | timestamp | no |  | The date and time (in Unix time) that the schema was created. |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time (in Unix time) that the schema was last updated. |
| `domain` | [Domain](shapes-1.md#domain) | no |  | The domain of a schema that you created for a dataset in a Domain dataset group. |

### DatasetSummary

- Kind: structure
- Provides a summary of the properties of a dataset. For a complete listing, call the [DescribeDataset](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeDataset.html) API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the dataset. |
| `datasetArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset. |
| `datasetType` | string | no | length 0..256; pattern `^[A-Za-z_]+$` | The dataset type. One of the following values:<br>- Interactions<br>- Items<br>- Users<br>- Event-Interactions |
| `status` | string | no | length 0..256 | The status of the dataset.<br>A dataset can be in one of the following states:<br>- CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED<br>- DELETE PENDING > DELETE IN_PROGRESS |
| `creationDateTime` | timestamp | no |  | The date and time (in Unix time) that the dataset was created. |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time (in Unix time) that the dataset was last updated. |

### DatasetUpdateSummary

- Kind: structure
- Describes an update to a dataset.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `schemaArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the schema that replaced the previous schema of the dataset. |
| `status` | string | no | length 0..256 | The status of the dataset update. |
| `failureReason` | string | no |  | If updating a dataset fails, provides the reason why. |
| `creationDateTime` | timestamp | no |  | The creation date and time (in Unix time) of the dataset update. |
| `lastUpdatedDateTime` | timestamp | no |  | The last update date and time (in Unix time) of the dataset. |

### DefaultCategoricalHyperParameterRange

- Kind: structure
- Provides the name and default range of a categorical hyperparameter and whether the hyperparameter is tunable. A tunable hyperparameter can have its value determined during hyperparameter optimization (HPO).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 0..256 | The name of the hyperparameter. |
| `values` | list<string> | no | length 0..100 | A list of the categories for the hyperparameter. |
| `isTunable` | boolean | no | model default `false` | Whether the hyperparameter is tunable. |

### DefaultContinuousHyperParameterRange

- Kind: structure
- Provides the name and default range of a continuous hyperparameter and whether the hyperparameter is tunable. A tunable hyperparameter can have its value determined during hyperparameter optimization (HPO).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 0..256 | The name of the hyperparameter. |
| `minValue` | double | no | range -1000000..; model default `0` | The minimum allowable value for the hyperparameter. |
| `maxValue` | double | no | range -1000000..; model default `0` | The maximum allowable value for the hyperparameter. |
| `isTunable` | boolean | no | model default `false` | Whether the hyperparameter is tunable. |

### DefaultHyperParameterRanges

- Kind: structure
- Specifies the hyperparameters and their default ranges. Hyperparameters can be categorical, continuous, or integer-valued.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `integerHyperParameterRanges` | list<[DefaultIntegerHyperParameterRange](shapes-1.md#defaultintegerhyperparameterrange)> | no | length 0..100 | The integer-valued hyperparameters and their default ranges. |
| `continuousHyperParameterRanges` | list<[DefaultContinuousHyperParameterRange](shapes-1.md#defaultcontinuoushyperparameterrange)> | no | length 0..100 | The continuous hyperparameters and their default ranges. |
| `categoricalHyperParameterRanges` | list<[DefaultCategoricalHyperParameterRange](shapes-1.md#defaultcategoricalhyperparameterrange)> | no | length 0..100 | The categorical hyperparameters and their default ranges. |

### DefaultIntegerHyperParameterRange

- Kind: structure
- Provides the name and default range of a integer-valued hyperparameter and whether the hyperparameter is tunable. A tunable hyperparameter can have its value determined during hyperparameter optimization (HPO).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 0..256 | The name of the hyperparameter. |
| `minValue` | integer | no | range -1000000..; model default `0` | The minimum allowable value for the hyperparameter. |
| `maxValue` | integer | no | range ..1000000; model default `0` | The maximum allowable value for the hyperparameter. |
| `isTunable` | boolean | no | model default `false` | Indicates whether the hyperparameter is tunable. |

### Domain

- Kind: enum

| Value | Description |
|---|---|
| `ECOMMERCE` |  |
| `VIDEO_ON_DEMAND` |  |

### EventParameters

- Kind: structure
- Describes the parameters of events, which are used in solution creation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventType` | string | no | length 0..256 | The name of the event type to be considered for solution creation. |
| `eventValueThreshold` | double | no |  | The threshold of the event type. Only events with a value greater or equal to this threshold will be considered for solution creation. |
| `weight` | double | no | range 0..1 | The weight of the event type. A higher weight means higher importance of the event type for the created solution. |

### EventTracker

- Kind: structure
- Provides information about an event tracker.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the event tracker. |
| `eventTrackerArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the event tracker. |
| `accountId` | string | no | length 0..256 | The Amazon Web Services account that owns the event tracker. |
| `trackingId` | string | no | length 0..256 | The ID of the event tracker. Include this ID in requests to the [PutEvents](https://docs.aws.amazon.com/personalize/latest/dg/API_UBS_PutEvents.html) API. |
| `datasetGroupArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset group that receives the event data. |
| `status` | string | no | length 0..256 | The status of the event tracker.<br>An event tracker can be in one of the following states:<br>- CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED<br>- DELETE PENDING > DELETE IN_PROGRESS |
| `creationDateTime` | timestamp | no |  | The date and time (in Unix format) that the event tracker was created. |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time (in Unix time) that the event tracker was last updated. |

### EventTrackerSummary

- Kind: structure
- Provides a summary of the properties of an event tracker. For a complete listing, call the [DescribeEventTracker](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeEventTracker.html) API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the event tracker. |
| `eventTrackerArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the event tracker. |
| `status` | string | no | length 0..256 | The status of the event tracker.<br>An event tracker can be in one of the following states:<br>- CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED<br>- DELETE PENDING > DELETE IN_PROGRESS |
| `creationDateTime` | timestamp | no |  | The date and time (in Unix time) that the event tracker was created. |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time (in Unix time) that the event tracker was last updated. |

### EventsConfig

- Kind: structure
- Describes the configuration of events, which are used in solution creation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventParametersList` | list<[EventParameters](shapes-1.md#eventparameters)> | no | length 0..10 | A list of event parameters, which includes event types and their event value thresholds and weights. |

### FeatureTransformation

- Kind: structure
- Provides feature transformation information. Feature transformation is the process of modifying raw input data into a form more suitable for model training.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the feature transformation. |
| `featureTransformationArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the FeatureTransformation object. |
| `defaultParameters` | map<string, string> | no | length 0..100 | Provides the default parameters for feature transformation. |
| `creationDateTime` | timestamp | no |  | The creation date and time (in Unix time) of the feature transformation. |
| `lastUpdatedDateTime` | timestamp | no |  | The last update date and time (in Unix time) of the feature transformation. |
| `status` | string | no | length 0..256 | The status of the feature transformation.<br>A feature transformation can be in one of the following states:<br>- CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED |

### FieldsForThemeGeneration

- Kind: structure
- A string to string map of the configuration details for theme generation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `itemName` | string | yes | length 0..150; pattern `^[A-Za-z_][A-Za-z\d_]*$` | The name of the Items dataset column that stores the name of each item in the dataset. |

### Filter

- Kind: structure
- Contains information on a recommendation filter, including its ARN, status, and filter expression.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the filter. |
| `filterArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the filter. |
| `creationDateTime` | timestamp | no |  | The time at which the filter was created. |
| `lastUpdatedDateTime` | timestamp | no |  | The time at which the filter was last updated. |
| `datasetGroupArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the dataset group to which the filter belongs. |
| `failureReason` | string | no |  | If the filter failed, the reason for its failure. |
| `filterExpression` | string | no | length 1..2500; sensitive | Specifies the type of item interactions to filter out of recommendation results. The filter expression must follow specific format rules. For information about filter expression structure and syntax, see [Filter expressions](https://docs.aws.amazon.com/personalize/latest/dg/filter-expressions.html). |
| `status` | string | no | length 0..256 | The status of the filter. |

### FilterSummary

- Kind: structure
- A short summary of a filter's attributes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the filter. |
| `filterArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the filter. |
| `creationDateTime` | timestamp | no |  | The time at which the filter was created. |
| `lastUpdatedDateTime` | timestamp | no |  | The time at which the filter was last updated. |
| `datasetGroupArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the dataset group to which the filter belongs. |
| `failureReason` | string | no |  | If the filter failed, the reason for the failure. |
| `status` | string | no | length 0..256 | The status of the filter. |

### HPOConfig

- Kind: structure
- Describes the properties for hyperparameter optimization (HPO).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `hpoObjective` | [HPOObjective](shapes-1.md#hpoobjective) | no |  | The metric to optimize during HPO.<br>Note:<br>Amazon Personalize doesn't support configuring the `hpoObjective` at this time. |
| `hpoResourceConfig` | [HPOResourceConfig](shapes-1.md#hporesourceconfig) | no |  | Describes the resource configuration for HPO. |
| `algorithmHyperParameterRanges` | [HyperParameterRanges](shapes-1.md#hyperparameterranges) | no |  | The hyperparameters and their allowable ranges. |

### HPOObjective

- Kind: structure
- The metric to optimize during hyperparameter optimization (HPO).<br>Note:<br>Amazon Personalize doesn't support configuring the `hpoObjective` at this time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no | length 0..256 | The type of the metric. Valid values are `Maximize` and `Minimize`. |
| `metricName` | string | no | length 0..256 | The name of the metric. |
| `metricRegex` | string | no | length 0..256 | A regular expression for finding the metric in the training job logs. |

### HPOResourceConfig

- Kind: structure
- Describes the resource configuration for hyperparameter optimization (HPO).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxNumberOfTrainingJobs` | string | no | length 0..256 | The maximum number of training jobs when you create a solution version. The maximum value for `maxNumberOfTrainingJobs` is `40`. |
| `maxParallelTrainingJobs` | string | no | length 0..256 | The maximum number of parallel training jobs when you create a solution version. The maximum value for `maxParallelTrainingJobs` is `10`. |

### HyperParameterRanges

- Kind: structure
- Specifies the hyperparameters and their ranges. Hyperparameters can be categorical, continuous, or integer-valued.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `integerHyperParameterRanges` | list<[IntegerHyperParameterRange](shapes-1.md#integerhyperparameterrange)> | no | length 0..100 | The integer-valued hyperparameters and their ranges. |
| `continuousHyperParameterRanges` | list<[ContinuousHyperParameterRange](shapes-1.md#continuoushyperparameterrange)> | no | length 0..100 | The continuous hyperparameters and their ranges. |
| `categoricalHyperParameterRanges` | list<[CategoricalHyperParameterRange](shapes-1.md#categoricalhyperparameterrange)> | no | length 0..100 | The categorical hyperparameters and their ranges. |

### ImportMode

- Kind: enum

| Value | Description |
|---|---|
| `FULL` |  |
| `INCREMENTAL` |  |

### IngestionMode

- Kind: enum

| Value | Description |
|---|---|
| `BULK` |  |
| `PUT` |  |
| `ALL` |  |

### IntegerHyperParameterRange

- Kind: structure
- Provides the name and range of an integer-valued hyperparameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 0..256 | The name of the hyperparameter. |
| `minValue` | integer | no | range -1000000..; model default `0` | The minimum allowable value for the hyperparameter. |
| `maxValue` | integer | no | range ..1000000; model default `0` | The maximum allowable value for the hyperparameter. |

### InvalidInputException

- Kind: structure (error, client, HTTP 400)
- Provide a valid value for the field or parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidNextTokenException

- Kind: structure (error, client, HTTP 400)
- The token is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LimitExceededException

- Kind: structure (error, client, HTTP 409)
- The limit on the number of requests per second has been exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### MetricAttribute

- Kind: structure
- Contains information on a metric that a metric attribution reports on. For more information, see [Measuring impact of recommendations](https://docs.aws.amazon.com/personalize/latest/dg/measuring-recommendation-impact.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventType` | string | yes | length 0..256 | The metric's event type. |
| `metricName` | string | yes | length 0..256 | The metric's name. The name helps you identify the metric in Amazon CloudWatch or Amazon S3. |
| `expression` | string | yes | length 0..256 | The attribute's expression. Available functions are `SUM()` or `SAMPLECOUNT()`. For SUM() functions, provide the dataset type (either Interactions or Items) and column to sum as a parameter. For example SUM(Items.PRICE). |

### MetricAttribution

- Kind: structure
- Contains information on a metric attribution. A metric attribution creates reports on the data that you import into Amazon Personalize. Depending on how you import the data, you can view reports in Amazon CloudWatch or Amazon S3. For more information, see [Measuring impact of recommendations](https://docs.aws.amazon.com/personalize/latest/dg/measuring-recommendation-impact.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The metric attribution's name. |
| `metricAttributionArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The metric attribution's Amazon Resource Name (ARN). |
| `datasetGroupArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The metric attribution's dataset group Amazon Resource Name (ARN). |
| `metricsOutputConfig` | [MetricAttributionOutput](shapes-1.md#metricattributionoutput) | no |  | The metric attribution's output configuration. |
| `status` | string | no | length 0..256 | The metric attribution's status. |
| `creationDateTime` | timestamp | no |  | The metric attribution's creation date time. |
| `lastUpdatedDateTime` | timestamp | no |  | The metric attribution's last updated date time. |
| `failureReason` | string | no |  | The metric attribution's failure reason. |

### MetricAttributionOutput

- Kind: structure
- The output configuration details for a metric attribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3DataDestination` | [S3DataConfig](shapes-1.md#s3dataconfig) | no |  |  |
| `roleArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM service role that has permissions to add data to your output Amazon S3 bucket and add metrics to Amazon CloudWatch. For more information, see [Measuring impact of recommendations](https://docs.aws.amazon.com/personalize/latest/dg/measuring-recommendation-impact.html). |

### MetricAttributionSummary

- Kind: structure
- Provides a summary of the properties of a metric attribution. For a complete listing, call the [DescribeMetricAttribution](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeMetricAttribution.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the metric attribution. |
| `metricAttributionArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The metric attribution's Amazon Resource Name (ARN). |
| `status` | string | no | length 0..256 | The metric attribution's status. |
| `creationDateTime` | timestamp | no |  | The metric attribution's creation date time. |
| `lastUpdatedDateTime` | timestamp | no |  | The metric attribution's last updated date time. |
| `failureReason` | string | no |  | The metric attribution's failure reason. |

### ObjectiveSensitivity

- Kind: enum

| Value | Description |
|---|---|
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |
| `OFF` |  |

### OptimizationObjective

- Kind: structure
- Describes the additional objective for the solution, such as maximizing streaming minutes or increasing revenue. For more information see [Optimizing a solution](https://docs.aws.amazon.com/personalize/latest/dg/optimizing-solution-for-objective.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `itemAttribute` | string | no | length 1..150 | The numerical metadata column in an Items dataset related to the optimization objective. For example, VIDEO_LENGTH (to maximize streaming minutes), or PRICE (to maximize revenue). |
| `objectiveSensitivity` | [ObjectiveSensitivity](shapes-1.md#objectivesensitivity) | no |  | Specifies how Amazon Personalize balances the importance of your optimization objective versus relevance. |

### RankingInfluenceType

- Kind: enum

| Value | Description |
|---|---|
| `POPULARITY` |  |
| `FRESHNESS` |  |

### Recipe

- Kind: structure
- Provides information about a recipe. Each recipe provides an algorithm that Amazon Personalize uses in model training when you use the [CreateSolution](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateSolution.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the recipe. |
| `recipeArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the recipe. |
| `algorithmArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the algorithm that Amazon Personalize uses to train the model. |
| `featureTransformationArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the FeatureTransformation object. |
| `status` | string | no | length 0..256 | The status of the recipe. |
| `description` | string | no |  | The description of the recipe. |
| `creationDateTime` | timestamp | no |  | The date and time (in Unix format) that the recipe was created. |
| `recipeType` | string | no | length 0..256 | One of the following values:<br>- PERSONALIZED_RANKING<br>- RELATED_ITEMS<br>- USER_PERSONALIZATION |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time (in Unix format) that the recipe was last updated. |

### RecipeProvider

- Kind: enum

| Value | Description |
|---|---|
| `SERVICE` |  |

### RecipeSummary

- Kind: structure
- Provides a summary of the properties of a recipe. For a complete listing, call the [DescribeRecipe](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeRecipe.html) API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the recipe. |
| `recipeArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the recipe. |
| `status` | string | no | length 0..256 | The status of the recipe. |
| `creationDateTime` | timestamp | no |  | The date and time (in Unix time) that the recipe was created. |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time (in Unix time) that the recipe was last updated. |
| `domain` | [Domain](shapes-1.md#domain) | no |  | The domain of the recipe (if the recipe is a Domain dataset group use case). |

### Recommender

- Kind: structure
- Describes a recommendation generator for a Domain dataset group. You create a recommender in a Domain dataset group for a specific domain use case (domain recipe), and specify the recommender in a [GetRecommendations](https://docs.aws.amazon.com/personalize/latest/dg/API_RS_GetRecommendations.html) request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recommenderArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the recommender. |
| `datasetGroupArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the Domain dataset group that contains the recommender. |
| `name` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the recommender. |
| `recipeArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the recipe (Domain dataset group use case) that the recommender was created for. |
| `recommenderConfig` | [RecommenderConfig](shapes-1.md#recommenderconfig) | no |  | The configuration details of the recommender. |
| `creationDateTime` | timestamp | no |  | The date and time (in Unix format) that the recommender was created. |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time (in Unix format) that the recommender was last updated. |
| `status` | string | no | length 0..256 | The status of the recommender.<br>A recommender can be in one of the following states:<br>- CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED<br>- STOP PENDING > STOP IN_PROGRESS > INACTIVE > START PENDING > START IN_PROGRESS > ACTIVE<br>- DELETE PENDING > DELETE IN_PROGRESS |
| `failureReason` | string | no |  | If a recommender fails, the reason behind the failure. |
| `latestRecommenderUpdate` | [RecommenderUpdateSummary](shapes-1.md#recommenderupdatesummary) | no |  | Provides a summary of the latest updates to the recommender. |
| `modelMetrics` | map<string, double> | no | length 0..100 | Provides evaluation metrics that help you determine the performance of a recommender. For more information, see [Evaluating a recommender](https://docs.aws.amazon.com/personalize/latest/dg/evaluating-recommenders.html). |

### RecommenderConfig

- Kind: structure
- The configuration details of the recommender.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `itemExplorationConfig` | map<string, string> | no | length 0..100 | Specifies the exploration configuration hyperparameters, including `explorationWeight` and `explorationItemAgeCutOff`, you want to use to configure the amount of item exploration Amazon Personalize uses when recommending items. Provide `itemExplorationConfig` data only if your recommenders generate personalized recommendations for a user (not popular items or similar items). |
| `minRecommendationRequestsPerSecond` | integer | no | range 1.. | Specifies the requested minimum provisioned recommendation requests per second that Amazon Personalize will support. A high `minRecommendationRequestsPerSecond` will increase your bill. We recommend starting with 1 for `minRecommendationRequestsPerSecond` (the default). Track your usage using Amazon CloudWatch metrics, and increase the `minRecommendationRequestsPerSecond` as necessary. |
| `trainingDataConfig` | [TrainingDataConfig](shapes-1.md#trainingdataconfig) | no |  | Specifies the training data configuration to use when creating a domain recommender. |
| `enableMetadataWithRecommendations` | boolean | no |  | Whether metadata with recommendations is enabled for the recommender. If enabled, you can specify the columns from your Items dataset in your request for recommendations. Amazon Personalize returns this data for each item in the recommendation response. For information about enabling metadata for a recommender, see [Enabling metadata in recommendations for a recommender](https://docs.aws.amazon.com/personalize/latest/dg/creating-recommenders.html#create-recommender-return-metadata).<br>If you enable metadata in recommendations, you will incur additional costs. For more information, see [Amazon Personalize pricing](https://aws.amazon.com/personalize/pricing/). |

### RecommenderSummary

- Kind: structure
- Provides a summary of the properties of the recommender.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the recommender. |
| `recommenderArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the recommender. |
| `datasetGroupArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the Domain dataset group that contains the recommender. |
| `recipeArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the recipe (Domain dataset group use case) that the recommender was created for. |
| `recommenderConfig` | [RecommenderConfig](shapes-1.md#recommenderconfig) | no |  | The configuration details of the recommender. |
| `status` | string | no | length 0..256 | The status of the recommender. A recommender can be in one of the following states:<br>- CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED<br>- STOP PENDING > STOP IN_PROGRESS > INACTIVE > START PENDING > START IN_PROGRESS > ACTIVE<br>- DELETE PENDING > DELETE IN_PROGRESS |
| `creationDateTime` | timestamp | no |  | The date and time (in Unix format) that the recommender was created. |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time (in Unix format) that the recommender was last updated. |

### RecommenderUpdateSummary

- Kind: structure
- Provides a summary of the properties of a recommender update. For a complete listing, call the [DescribeRecommender](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeRecommender.html) API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recommenderConfig` | [RecommenderConfig](shapes-1.md#recommenderconfig) | no |  | The configuration details of the recommender update. |
| `creationDateTime` | timestamp | no |  | The date and time (in Unix format) that the recommender update was created. |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time (in Unix time) that the recommender update was last updated. |
| `status` | string | no | length 0..256 | The status of the recommender update. A recommender update can be in one of the following states:<br>CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED |
| `failureReason` | string | no |  | If a recommender update fails, the reason behind the failure. |

### ResourceAlreadyExistsException

- Kind: structure (error, client, HTTP 403)
- The specified resource already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourceInUseException

- Kind: structure (error, client, HTTP 409)
- The specified resource is in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- Could not find the specified resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### S3DataConfig

- Kind: structure
- The configuration details of an Amazon S3 input or output bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | yes | length 0..256; pattern `^(s3\|http\|https)://.+$` | The file path of the Amazon S3 bucket. |
| `kmsKeyArn` | string | no | length 0..2048; pattern `^arn:aws.*:kms:.*:[0-9]{12}:key/` | The Amazon Resource Name (ARN) of the Key Management Service (KMS) key that Amazon Personalize uses to encrypt or decrypt the input and output files. |

### Solution

- Kind: structure
- Important:<br>By default, all new solutions use automatic training. With automatic training, you incur training costs while your solution is active. To avoid unnecessary costs, when you are finished you can [update the solution](https://docs.aws.amazon.com/personalize/latest/dg/API_UpdateSolution.html) to turn off automatic training. For information about training costs, see [Amazon Personalize pricing](https://aws.amazon.com/personalize/pricing/).<br>An object that provides information about a solution. A solution includes the custom recipe, customized parameters, and trained models (Solution Versions) that Amazon Personalize uses to generate recommendations.<br>After you create a solution, you can’t change its configuration. If you need to make changes, you can [clone the solution](https://docs.aws.amazon.com/personalize/latest/dg/cloning-solution.html) with the Amazon Personalize console or create a new one.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the solution. |
| `solutionArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the solution. |
| `performHPO` | boolean | no | model default `false` | Whether to perform hyperparameter optimization (HPO) on the chosen recipe. The default is `false`. |
| `performAutoML` | boolean | no | model default `false` | Important:<br>We don't recommend enabling automated machine learning. Instead, match your use case to the available Amazon Personalize recipes. For more information, see [Determining your use case.](https://docs.aws.amazon.com/personalize/latest/dg/determining-use-case.html)<br>When true, Amazon Personalize performs a search for the best USER_PERSONALIZATION recipe from the list specified in the solution configuration (`recipeArn` must not be specified). When false (the default), Amazon Personalize uses `recipeArn` for training. |
| `performAutoTraining` | boolean | no |  | Specifies whether the solution automatically creates solution versions. The default is `True` and the solution automatically creates new solution versions every 7 days.<br>For more information about auto training, see [Creating and configuring a solution](https://docs.aws.amazon.com/personalize/latest/dg/customizing-solution-config.html). |
| `performIncrementalUpdate` | boolean | no |  | A Boolean value that indicates whether incremental training updates are performed on the model. When enabled, this allows the model to learn from new data more frequently without requiring full retraining, which enables near real-time personalization. This parameter is supported only for solutions that use the semantic-similarity recipe |
| `recipeArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the recipe used to create the solution. This is required when `performAutoML` is false. |
| `datasetGroupArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset group that provides the training data. |
| `eventType` | string | no | length 0..256 | The event type (for example, 'click' or 'like') that is used for training the model. If no `eventType` is provided, Amazon Personalize uses all interactions for training with equal weight regardless of type. |
| `solutionConfig` | [SolutionConfig](shapes-1.md#solutionconfig) | no |  | Describes the configuration properties for the solution. |
| `autoMLResult` | [AutoMLResult](shapes-1.md#automlresult) | no |  | When `performAutoML` is true, specifies the best recipe found. |
| `status` | string | no | length 0..256 | The status of the solution.<br>A solution can be in one of the following states:<br>- CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED<br>- DELETE PENDING > DELETE IN_PROGRESS |
| `creationDateTime` | timestamp | no |  | The creation date and time (in Unix time) of the solution. |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time (in Unix time) that the solution was last updated. |
| `latestSolutionVersion` | [SolutionVersionSummary](shapes-1.md#solutionversionsummary) | no |  | Describes the latest version of the solution, including the status and the ARN. |
| `latestSolutionUpdate` | [SolutionUpdateSummary](shapes-1.md#solutionupdatesummary) | no |  | Provides a summary of the latest updates to the solution. |

### SolutionConfig

- Kind: structure
- Describes the configuration properties for the solution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventValueThreshold` | string | no | length 0..256 | Only events with a value greater than or equal to this threshold are used for training a model. |
| `hpoConfig` | [HPOConfig](shapes-1.md#hpoconfig) | no |  | Describes the properties for hyperparameter optimization (HPO). |
| `algorithmHyperParameters` | map<string, string> | no | length 0..100 | Lists the algorithm hyperparameters and their values. |
| `featureTransformationParameters` | map<string, string> | no | length 0..100 | Lists the feature transformation parameters. |
| `autoMLConfig` | [AutoMLConfig](shapes-1.md#automlconfig) | no |  | The [AutoMLConfig](https://docs.aws.amazon.com/personalize/latest/dg/API_AutoMLConfig.html) object containing a list of recipes to search when AutoML is performed. |
| `eventsConfig` | [EventsConfig](shapes-1.md#eventsconfig) | no |  | Describes the configuration of an event, which includes a list of event parameters. You can specify up to 10 event parameters. Events are used in solution creation. |
| `optimizationObjective` | [OptimizationObjective](shapes-1.md#optimizationobjective) | no |  | Describes the additional objective for the solution, such as maximizing streaming minutes or increasing revenue. For more information see [Optimizing a solution](https://docs.aws.amazon.com/personalize/latest/dg/optimizing-solution-for-objective.html). |
| `trainingDataConfig` | [TrainingDataConfig](shapes-1.md#trainingdataconfig) | no |  | Specifies the training data configuration to use when creating a custom solution version (trained model). |
| `autoTrainingConfig` | [AutoTrainingConfig](shapes-1.md#autotrainingconfig) | no |  | Specifies the automatic training configuration to use. |

### SolutionSummary

- Kind: structure
- Provides a summary of the properties of a solution. For a complete listing, call the [DescribeSolution](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeSolution.html) API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the solution. |
| `solutionArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the solution. |
| `status` | string | no | length 0..256 | The status of the solution.<br>A solution can be in one of the following states:<br>- CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED<br>- DELETE PENDING > DELETE IN_PROGRESS |
| `creationDateTime` | timestamp | no |  | The date and time (in Unix time) that the solution was created. |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time (in Unix time) that the solution was last updated. |
| `recipeArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the recipe used by the solution. |

### SolutionUpdateConfig

- Kind: structure
- The configuration details of the solution update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `autoTrainingConfig` | [AutoTrainingConfig](shapes-1.md#autotrainingconfig) | no |  |  |
| `eventsConfig` | [EventsConfig](shapes-1.md#eventsconfig) | no |  | Describes the configuration of an event, which includes a list of event parameters. You can specify up to 10 event parameters. Events are used in solution creation. |

### SolutionUpdateSummary

- Kind: structure
- Provides a summary of the properties of a solution update. For a complete listing, call the [DescribeSolution](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeSolution.html) API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `solutionUpdateConfig` | [SolutionUpdateConfig](shapes-1.md#solutionupdateconfig) | no |  | The configuration details of the solution. |
| `status` | string | no | length 0..256 | The status of the solution update. A solution update can be in one of the following states:<br>CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED |
| `performAutoTraining` | boolean | no |  | Whether the solution automatically creates solution versions. |
| `performIncrementalUpdate` | boolean | no |  | A Boolean value that indicates whether incremental training updates are performed on the model. When enabled, this allows the model to learn from new data more frequently without requiring full retraining, which enables near real-time personalization. This parameter is supported only for solutions that use the semantic-similarity recipe. |
| `creationDateTime` | timestamp | no |  | The date and time (in Unix format) that the solution update was created. |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time (in Unix time) that the solution update was last updated. |
| `failureReason` | string | no |  | If a solution update fails, the reason behind the failure. |

### SolutionVersion

- Kind: structure
- An object that provides information about a specific version of a [Solution](https://docs.aws.amazon.com/personalize/latest/dg/API_Solution.html) in a Custom dataset group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the solution version. |
| `solutionVersionArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the solution version. |
| `solutionArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the solution. |
| `performHPO` | boolean | no | model default `false` | Whether to perform hyperparameter optimization (HPO) on the chosen recipe. The default is `false`. |
| `performAutoML` | boolean | no | model default `false` | When true, Amazon Personalize searches for the most optimal recipe according to the solution configuration. When false (the default), Amazon Personalize uses `recipeArn`. |
| `performIncrementalUpdate` | boolean | no |  | Whether the solution version should perform an incremental update. When set to true, the training will process only the data that has changed since the latest training, similar to when trainingMode is set to UPDATE. This can only be used with solution versions that use the User-Personalization recipe. |
| `recipeArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the recipe used in the solution. |
| `eventType` | string | no | length 0..256 | The event type (for example, 'click' or 'like') that is used for training the model. |
| `datasetGroupArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset group providing the training data. |
| `solutionConfig` | [SolutionConfig](shapes-1.md#solutionconfig) | no |  | Describes the configuration properties for the solution. |
| `trainingHours` | double | no | range 0.. | The time used to train the model. You are billed for the time it takes to train a model. This field is visible only after Amazon Personalize successfully trains a model. |
| `trainingMode` | [TrainingMode](shapes-1.md#trainingmode) | no |  | The scope of training to be performed when creating the solution version. A `FULL` training considers all of the data in your dataset group. An `UPDATE` processes only the data that has changed since the latest training. Only solution versions created with the User-Personalization recipe can use `UPDATE`. |
| `tunedHPOParams` | [TunedHPOParams](shapes-1.md#tunedhpoparams) | no |  | If hyperparameter optimization was performed, contains the hyperparameter values of the best performing model. |
| `status` | string | no | length 0..256 | The status of the solution version.<br>A solution version can be in one of the following states:<br>- CREATE PENDING<br>- CREATE IN_PROGRESS<br>- ACTIVE<br>- CREATE FAILED<br>- CREATE STOPPING<br>- CREATE STOPPED |
| `failureReason` | string | no |  | If training a solution version fails, the reason for the failure. |
| `creationDateTime` | timestamp | no |  | The date and time (in Unix time) that this version of the solution was created. |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time (in Unix time) that the solution was last updated. |
| `trainingType` | [TrainingType](shapes-1.md#trainingtype) | no |  | Whether the solution version was created automatically or manually. |

### SolutionVersionSummary

- Kind: structure
- Provides a summary of the properties of a solution version. For a complete listing, call the [DescribeSolutionVersion](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeSolutionVersion.html) API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `solutionVersionArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the solution version. |
| `status` | string | no | length 0..256 | The status of the solution version.<br>A solution version can be in one of the following states:<br>- CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED |
| `trainingMode` | [TrainingMode](shapes-1.md#trainingmode) | no |  | The scope of training to be performed when creating the solution version. A `FULL` training considers all of the data in your dataset group. An `UPDATE` processes only the data that has changed since the latest training. Only solution versions created with the User-Personalization recipe can use `UPDATE`. |
| `trainingType` | [TrainingType](shapes-1.md#trainingtype) | no |  | Whether the solution version was created automatically or manually. |
| `creationDateTime` | timestamp | no |  | The date and time (in Unix time) that this version of a solution was created. |
| `lastUpdatedDateTime` | timestamp | no |  | The date and time (in Unix time) that the solution version was last updated. |
| `failureReason` | string | no |  | If a solution version fails, the reason behind the failure. |

### Tag

- Kind: structure
- The optional metadata that you apply to resources to help you categorize and organize them. Each tag consists of a key and an optional value, both of which you define. For more information see [Tagging Amazon Personalize resources](https://docs.aws.amazon.com/personalize/latest/dg/tagging-resources.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tagKey` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$`; sensitive | One part of a key-value pair that makes up a tag. A key is a general label that acts like a category for more specific tag values. |
| `tagValue` | string | yes | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$`; sensitive | The optional part of a key-value pair that makes up a tag. A value acts as a descriptor within a tag category (key). |

### ThemeGenerationConfig

- Kind: structure
- The configuration details for generating themes with a batch inference job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fieldsForThemeGeneration` | [FieldsForThemeGeneration](shapes-1.md#fieldsforthemegeneration) | yes |  | Fields used to generate descriptive themes for a batch inference job. |

### TooManyTagKeysException

- Kind: structure (error, client, HTTP 400)
- The request contains more tag keys than can be associated with a resource (50 tag keys per resource).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TooManyTagsException

- Kind: structure (error, client, HTTP 400)
- You have exceeded the maximum number of tags you can apply to this resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### TrainingDataConfig

- Kind: structure
- The training data configuration to use when creating a domain recommender or custom solution version (trained model).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `excludedDatasetColumns` | map<string, list<string>> | no | length 0..3 | Specifies the columns to exclude from training. Each key is a dataset type, and each value is a list of columns. Exclude columns to control what data Amazon Personalize uses to generate recommendations.<br>For example, you might have a column that you want to use only to filter recommendations. You can exclude this column from training and Amazon Personalize considers it only when filtering. |
| `includedDatasetColumns` | map<string, list<string>> | no | length 0..3 | A map that specifies which columns to include from each dataset during training. The map can contain up to 3 entries, where each key is a dataset name (maximum length of 256 characters, must contain only letters and underscores) and each value is an array of up to 50 column names. Column names can be up to 150 characters long, must start with a letter or underscore, and can contain only letters, numbers, and underscores. |

### TrainingMode

- Kind: enum

| Value | Description |
|---|---|
| `FULL` |  |
| `UPDATE` |  |
| `AUTOTRAIN` |  |

### TrainingType

- Kind: enum

| Value | Description |
|---|---|
| `AUTOMATIC` |  |
| `MANUAL` |  |

### TunedHPOParams

- Kind: structure
- If hyperparameter optimization (HPO) was performed, contains the hyperparameter values of the best performing model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `algorithmHyperParameters` | map<string, string> | no | length 0..100 | A list of the hyperparameter values of the best performing model. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/personalize/service/2018-05-22/personalize-2018-05-22.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
