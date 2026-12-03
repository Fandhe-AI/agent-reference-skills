---
source: https://docs.aws.amazon.com/cli/latest/reference/machinelearning/wait/index.html
---

# aws machinelearning wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### batch-prediction-available

Wait until JMESPath query Results[].Status returns COMPLETED for all elements when polling with `describe-batch-predictions`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/machinelearning-2014-12-12/DescribeBatchPredictions)

`batch-prediction-available` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `Results`

#### Synopsis

```
  batch-prediction-available
[--filter-variable <value>]
[--eq <value>]
[--gt <value>]
[--lt <value>]
[--ge <value>]
[--le <value>]
[--ne <value>]
[--prefix <value>]
[--sort-order <value>]
[--starting-token <value>]
[--page-size <value>]
[--max-items <value>]
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Output

None

### data-source-available

Wait until JMESPath query Results[].Status returns COMPLETED for all elements when polling with `describe-data-sources`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/machinelearning-2014-12-12/DescribeDataSources)

`data-source-available` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `Results`

#### Synopsis

```
  data-source-available
[--filter-variable <value>]
[--eq <value>]
[--gt <value>]
[--lt <value>]
[--ge <value>]
[--le <value>]
[--ne <value>]
[--prefix <value>]
[--sort-order <value>]
[--starting-token <value>]
[--page-size <value>]
[--max-items <value>]
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Output

None

### evaluation-available

Wait until JMESPath query Results[].Status returns COMPLETED for all elements when polling with `describe-evaluations`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/machinelearning-2014-12-12/DescribeEvaluations)

`evaluation-available` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `Results`

#### Synopsis

```
  evaluation-available
[--filter-variable <value>]
[--eq <value>]
[--gt <value>]
[--lt <value>]
[--ge <value>]
[--le <value>]
[--ne <value>]
[--prefix <value>]
[--sort-order <value>]
[--starting-token <value>]
[--page-size <value>]
[--max-items <value>]
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Output

None

### ml-model-available

Wait until JMESPath query Results[].Status returns COMPLETED for all elements when polling with `describe-ml-models`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/machinelearning-2014-12-12/DescribeMLModels)

`ml-model-available` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `Results`

#### Synopsis

```
  ml-model-available
[--filter-variable <value>]
[--eq <value>]
[--gt <value>]
[--lt <value>]
[--ge <value>]
[--le <value>]
[--ne <value>]
[--prefix <value>]
[--sort-order <value>]
[--starting-token <value>]
[--page-size <value>]
[--max-items <value>]
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Output

None

## Options / Props

### batch-prediction-available

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--filter-variable` | string | no | Use one of the following variables to filter a list of `BatchPrediction` :<br>- `CreatedAt` - Sets the search criteria to the `BatchPrediction` creation date.<br>- `Status` - Sets the search criteria to the `BatchPrediction` status.<br>- `Name` - Sets the search criteria to the contents of the `BatchPrediction`  \*\*\*\*  `Name` .<br>- `IAMUser` - Sets the search criteria to the user account that invoked the `BatchPrediction` creation.<br>- `MLModelId` - Sets the search criteria to the `MLModel` used in the `BatchPrediction` .<br>- `DataSourceId` - Sets the search criteria to the `DataSource` used in the `BatchPrediction` .<br>- `DataURI` - Sets the search criteria to the data file(s) used in the `BatchPrediction` . The URL can identify either a file or an Amazon Simple Storage Solution (Amazon S3) bucket or directory.<br>Possible values:<br>- `CreatedAt`<br>- `LastUpdatedAt`<br>- `Status`<br>- `Name`<br>- `IAMUser`<br>- `MLModelId`<br>- `DataSourceId`<br>- `DataURI` |
| `--eq` | string | no | The equal to operator. The `BatchPrediction` results will have `FilterVariable` values that exactly match the value specified with `EQ` .<br>Constraints:<br>- max: `1024`<br>- pattern: `.*\S.*\|^$` |
| `--gt` | string | no | The greater than operator. The `BatchPrediction` results will have `FilterVariable` values that are greater than the value specified with `GT` .<br>Constraints:<br>- max: `1024`<br>- pattern: `.*\S.*\|^$` |
| `--lt` | string | no | The less than operator. The `BatchPrediction` results will have `FilterVariable` values that are less than the value specified with `LT` .<br>Constraints:<br>- max: `1024`<br>- pattern: `.*\S.*\|^$` |
| `--ge` | string | no | The greater than or equal to operator. The `BatchPrediction` results will have `FilterVariable` values that are greater than or equal to the value specified with `GE` .<br>Constraints:<br>- max: `1024`<br>- pattern: `.*\S.*\|^$` |
| `--le` | string | no | The less than or equal to operator. The `BatchPrediction` results will have `FilterVariable` values that are less than or equal to the value specified with `LE` .<br>Constraints:<br>- max: `1024`<br>- pattern: `.*\S.*\|^$` |
| `--ne` | string | no | The not equal to operator. The `BatchPrediction` results will have `FilterVariable` values not equal to the value specified with `NE` .<br>Constraints:<br>- max: `1024`<br>- pattern: `.*\S.*\|^$` |
| `--prefix` | string | no | A string that is found at the beginning of a variable, such as `Name` or `Id` .<br>For example, a `Batch Prediction` operation could have the `Name`  `2014-09-09-HolidayGiftMailer` . To search for this `BatchPrediction` , select `Name` for the `FilterVariable` and any of the following strings for the `Prefix` :<br>- 2014-09<br>- 2014-09-09<br>- 2014-09-09-Holiday<br>Constraints:<br>- max: `1024`<br>- pattern: `.*\S.*\|^$` |
| `--sort-order` | string | no | A two-value parameter that determines the sequence of the resulting list of `MLModel` s.<br>- `asc` - Arranges the list in ascending order (A-Z, 0-9).<br>- `dsc` - Arranges the list in descending order (Z-A, 9-0).<br>Results are sorted by `FilterVariable` .<br>Possible values:<br>- `asc`<br>- `dsc` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .<br>Constraints:<br>- min: `1`<br>- max: `100` |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### data-source-available

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--filter-variable` | string | no | Use one of the following variables to filter a list of `DataSource` :<br>- `CreatedAt` - Sets the search criteria to `DataSource` creation dates.<br>- `Status` - Sets the search criteria to `DataSource` statuses.<br>- `Name` - Sets the search criteria to the contents of `DataSource`  `Name` .<br>- `DataUri` - Sets the search criteria to the URI of data files used to create the `DataSource` . The URI can identify either a file or an Amazon Simple Storage Service (Amazon S3) bucket or directory.<br>- `IAMUser` - Sets the search criteria to the user account that invoked the `DataSource` creation.<br>Possible values:<br>- `CreatedAt`<br>- `LastUpdatedAt`<br>- `Status`<br>- `Name`<br>- `DataLocationS3`<br>- `IAMUser` |
| `--eq` | string | no | The equal to operator. The `DataSource` results will have `FilterVariable` values that exactly match the value specified with `EQ` .<br>Constraints:<br>- max: `1024`<br>- pattern: `.*\S.*\|^$` |
| `--gt` | string | no | The greater than operator. The `DataSource` results will have `FilterVariable` values that are greater than the value specified with `GT` .<br>Constraints:<br>- max: `1024`<br>- pattern: `.*\S.*\|^$` |
| `--lt` | string | no | The less than operator. The `DataSource` results will have `FilterVariable` values that are less than the value specified with `LT` .<br>Constraints:<br>- max: `1024`<br>- pattern: `.*\S.*\|^$` |
| `--ge` | string | no | The greater than or equal to operator. The `DataSource` results will have `FilterVariable` values that are greater than or equal to the value specified with `GE` .<br>Constraints:<br>- max: `1024`<br>- pattern: `.*\S.*\|^$` |
| `--le` | string | no | The less than or equal to operator. The `DataSource` results will have `FilterVariable` values that are less than or equal to the value specified with `LE` .<br>Constraints:<br>- max: `1024`<br>- pattern: `.*\S.*\|^$` |
| `--ne` | string | no | The not equal to operator. The `DataSource` results will have `FilterVariable` values not equal to the value specified with `NE` .<br>Constraints:<br>- max: `1024`<br>- pattern: `.*\S.*\|^$` |
| `--prefix` | string | no | A string that is found at the beginning of a variable, such as `Name` or `Id` .<br>For example, a `DataSource` could have the `Name`  `2014-09-09-HolidayGiftMailer` . To search for this `DataSource` , select `Name` for the `FilterVariable` and any of the following strings for the `Prefix` :<br>- 2014-09<br>- 2014-09-09<br>- 2014-09-09-Holiday<br>Constraints:<br>- max: `1024`<br>- pattern: `.*\S.*\|^$` |
| `--sort-order` | string | no | A two-value parameter that determines the sequence of the resulting list of `DataSource` .<br>- `asc` - Arranges the list in ascending order (A-Z, 0-9).<br>- `dsc` - Arranges the list in descending order (Z-A, 9-0).<br>Results are sorted by `FilterVariable` .<br>Possible values:<br>- `asc`<br>- `dsc` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .<br>Constraints:<br>- min: `1`<br>- max: `100` |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### evaluation-available

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--filter-variable` | string | no | Use one of the following variable to filter a list of `Evaluation` objects:<br>- `CreatedAt` - Sets the search criteria to the `Evaluation` creation date.<br>- `Status` - Sets the search criteria to the `Evaluation` status.<br>- `Name` - Sets the search criteria to the contents of `Evaluation`  \*\*\*\*  `Name` .<br>- `IAMUser` - Sets the search criteria to the user account that invoked an `Evaluation` .<br>- `MLModelId` - Sets the search criteria to the `MLModel` that was evaluated.<br>- `DataSourceId` - Sets the search criteria to the `DataSource` used in `Evaluation` .<br>- `DataUri` - Sets the search criteria to the data file(s) used in `Evaluation` . The URL can identify either a file or an Amazon Simple Storage Solution (Amazon S3) bucket or directory.<br>Possible values:<br>- `CreatedAt`<br>- `LastUpdatedAt`<br>- `Status`<br>- `Name`<br>- `IAMUser`<br>- `MLModelId`<br>- `DataSourceId`<br>- `DataURI` |
| `--eq` | string | no | The equal to operator. The `Evaluation` results will have `FilterVariable` values that exactly match the value specified with `EQ` .<br>Constraints:<br>- max: `1024`<br>- pattern: `.*\S.*\|^$` |
| `--gt` | string | no | The greater than operator. The `Evaluation` results will have `FilterVariable` values that are greater than the value specified with `GT` .<br>Constraints:<br>- max: `1024`<br>- pattern: `.*\S.*\|^$` |
| `--lt` | string | no | The less than operator. The `Evaluation` results will have `FilterVariable` values that are less than the value specified with `LT` .<br>Constraints:<br>- max: `1024`<br>- pattern: `.*\S.*\|^$` |
| `--ge` | string | no | The greater than or equal to operator. The `Evaluation` results will have `FilterVariable` values that are greater than or equal to the value specified with `GE` .<br>Constraints:<br>- max: `1024`<br>- pattern: `.*\S.*\|^$` |
| `--le` | string | no | The less than or equal to operator. The `Evaluation` results will have `FilterVariable` values that are less than or equal to the value specified with `LE` .<br>Constraints:<br>- max: `1024`<br>- pattern: `.*\S.*\|^$` |
| `--ne` | string | no | The not equal to operator. The `Evaluation` results will have `FilterVariable` values not equal to the value specified with `NE` .<br>Constraints:<br>- max: `1024`<br>- pattern: `.*\S.*\|^$` |
| `--prefix` | string | no | A string that is found at the beginning of a variable, such as `Name` or `Id` .<br>For example, an `Evaluation` could have the `Name`  `2014-09-09-HolidayGiftMailer` . To search for this `Evaluation` , select `Name` for the `FilterVariable` and any of the following strings for the `Prefix` :<br>- 2014-09<br>- 2014-09-09<br>- 2014-09-09-Holiday<br>Constraints:<br>- max: `1024`<br>- pattern: `.*\S.*\|^$` |
| `--sort-order` | string | no | A two-value parameter that determines the sequence of the resulting list of `Evaluation` .<br>- `asc` - Arranges the list in ascending order (A-Z, 0-9).<br>- `dsc` - Arranges the list in descending order (Z-A, 9-0).<br>Results are sorted by `FilterVariable` .<br>Possible values:<br>- `asc`<br>- `dsc` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .<br>Constraints:<br>- min: `1`<br>- max: `100` |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### ml-model-available

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--filter-variable` | string | no | Use one of the following variables to filter a list of `MLModel` :<br>- `CreatedAt` - Sets the search criteria to `MLModel` creation date.<br>- `Status` - Sets the search criteria to `MLModel` status.<br>- `Name` - Sets the search criteria to the contents of `MLModel`  \*\*\*\*  `Name` .<br>- `IAMUser` - Sets the search criteria to the user account that invoked the `MLModel` creation.<br>- `TrainingDataSourceId` - Sets the search criteria to the `DataSource` used to train one or more `MLModel` .<br>- `RealtimeEndpointStatus` - Sets the search criteria to the `MLModel` real-time endpoint status.<br>- `MLModelType` - Sets the search criteria to `MLModel` type: binary, regression, or multi-class.<br>- `Algorithm` - Sets the search criteria to the algorithm that the `MLModel` uses.<br>- `TrainingDataURI` - Sets the search criteria to the data file(s) used in training a `MLModel` . The URL can identify either a file or an Amazon Simple Storage Service (Amazon S3) bucket or directory.<br>Possible values:<br>- `CreatedAt`<br>- `LastUpdatedAt`<br>- `Status`<br>- `Name`<br>- `IAMUser`<br>- `TrainingDataSourceId`<br>- `RealtimeEndpointStatus`<br>- `MLModelType`<br>- `Algorithm`<br>- `TrainingDataURI` |
| `--eq` | string | no | The equal to operator. The `MLModel` results will have `FilterVariable` values that exactly match the value specified with `EQ` .<br>Constraints:<br>- max: `1024`<br>- pattern: `.*\S.*\|^$` |
| `--gt` | string | no | The greater than operator. The `MLModel` results will have `FilterVariable` values that are greater than the value specified with `GT` .<br>Constraints:<br>- max: `1024`<br>- pattern: `.*\S.*\|^$` |
| `--lt` | string | no | The less than operator. The `MLModel` results will have `FilterVariable` values that are less than the value specified with `LT` .<br>Constraints:<br>- max: `1024`<br>- pattern: `.*\S.*\|^$` |
| `--ge` | string | no | The greater than or equal to operator. The `MLModel` results will have `FilterVariable` values that are greater than or equal to the value specified with `GE` .<br>Constraints:<br>- max: `1024`<br>- pattern: `.*\S.*\|^$` |
| `--le` | string | no | The less than or equal to operator. The `MLModel` results will have `FilterVariable` values that are less than or equal to the value specified with `LE` .<br>Constraints:<br>- max: `1024`<br>- pattern: `.*\S.*\|^$` |
| `--ne` | string | no | The not equal to operator. The `MLModel` results will have `FilterVariable` values not equal to the value specified with `NE` .<br>Constraints:<br>- max: `1024`<br>- pattern: `.*\S.*\|^$` |
| `--prefix` | string | no | A string that is found at the beginning of a variable, such as `Name` or `Id` .<br>For example, an `MLModel` could have the `Name`  `2014-09-09-HolidayGiftMailer` . To search for this `MLModel` , select `Name` for the `FilterVariable` and any of the following strings for the `Prefix` :<br>- 2014-09<br>- 2014-09-09<br>- 2014-09-09-Holiday<br>Constraints:<br>- max: `1024`<br>- pattern: `.*\S.*\|^$` |
| `--sort-order` | string | no | A two-value parameter that determines the sequence of the resulting list of `MLModel` .<br>- `asc` - Arranges the list in ascending order (A-Z, 0-9).<br>- `dsc` - Arranges the list in descending order (Z-A, 9-0).<br>Results are sorted by `FilterVariable` .<br>Possible values:<br>- `asc`<br>- `dsc` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .<br>Constraints:<br>- min: `1`<br>- max: `100` |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/machinelearning/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/machinelearning/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/machinelearning/wait/batch-prediction-available.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/machinelearning/wait/batch-prediction-available.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/machinelearning/wait/data-source-available.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/machinelearning/wait/data-source-available.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/machinelearning/wait/evaluation-available.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/machinelearning/wait/evaluation-available.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/machinelearning/wait/ml-model-available.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/machinelearning/wait/ml-model-available.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/machinelearning/2014-12-12/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
