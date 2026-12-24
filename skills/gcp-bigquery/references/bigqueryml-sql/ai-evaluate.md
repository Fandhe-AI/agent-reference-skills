---
source: https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-evaluate
---

# The AI.EVALUATE function

## Signature / Usage

This document describes the `AI.EVALUATE` function, which lets you
evaluate [TimesFM](https://docs.cloud.google.com/bigquery/docs/timesfm-model) forecasted data against a
reference time series based on historical data, or
[TabFM](https://docs.cloud.google.com/bigquery/docs/tabfm-model) predicted data against
ground truth data.

For example, suppose you have tables that contain data about car rentals each
day. The following query returns statistics about how well the model predicts
car rentals in the current year based on the previous year:

```googlesql
SELECT *
FROM
  AI.EVALUATE(
    TABLE rentals.last_year,
    TABLE rentals.this_year,
    data_col => 'num_rentals',
    timestamp_col => 'date');
```

### Syntax

Choose one of the following syntaxes based on whether you're evaluating TimesFM
or TabFM predictions:

#### TimesFM

```googlesql
SELECT
  *
FROM
  AI.EVALUATE(
    { TABLE HISTORY_TIME_SERIES_TABLE | (HISTORY_TIME_SERIES_QUERY_STATEMENT) },
    { TABLE ACTUAL_TIME_SERIES_TABLE | (ACTUAL_TIME_SERIES_QUERY_STATEMENT) },
    data_col => 'DATA_COL',
    timestamp_col => 'TIMESTAMP_COL',
    [, model => 'MODEL']
    [, id_cols => ID_COLS]
    [, horizon => HORIZON]
    [, context_window => CONTEXT_WINDOW]
  )
```

#### Arguments

`AI.EVALUATE` takes the following arguments:

- `HISTORY_TIME_SERIES_TABLE`: the name of the table
  that contains historical time series data, which is used to generate a
  forecast.
  For example, `` `mydataset.mytable` ``.
  The forecasted values are then evaluated against the data in the
  `ACTUAL_TIME_SERIES_TABLE` or `ACTUAL_TIME_SERIES_QUERY_STATEMENT` argument.

  If the table is in a different project, then you must prepend the
  project ID to the table name in the following format, including backticks:

  `` `[PROJECT_ID].[DATASET].[TABLE]` ``

  For example, `` `myproject.mydataset.mytable` ``.
- `HISTORY_TIME_SERIES_QUERY_STATEMENT`: the
  GoogleSQL query
  that generates historical time series data which is used to generate a
  forecast. The forecasted values are then evaluated against the data in the
  `ACTUAL_TIME_SERIES_TABLE` or `ACTUAL_TIME_SERIES_QUERY_STATEMENT`
  argument. See the
  [GoogleSQL query syntax](../googlesql-syntax/query-syntax-1.md#sql-syntax)
  page for the supported SQL syntax of the `HISTORY_TIME_SERIES_QUERY_STATEMENT`
  clause.

- `ACTUAL_TIME_SERIES_TABLE`: the name of the table that
  contains the actual time series data. For example,
  `` `mydataset.mytable` ``. The data in this table is evaluated
  against the forecasted values for the historical time series provided by the
  `HISTORY_TIME_SERIES_TABLE` or `HISTORY_TIME_SERIES_QUERY_STATEMENT`
  argument.

  If the table is in a different project, then you must prepend the
  project ID to the table name in the following format, including backticks:

  `` `[PROJECT_ID].[DATASET].[TABLE]` ``

  For example, `` `myproject.mydataset.mytable` ``.
- `ACTUAL_TIME_SERIES_QUERY_STATEMENT`: the GoogleSQL
  query that generates the actual time series data. The data from this
  query is evaluated against the forecasted values for the historical time
  series provided by the `HISTORY_TIME_SERIES_TABLE` or
  `HISTORY_TIME_SERIES_QUERY_STATEMENT` argument. See the
  [GoogleSQL query syntax](../googlesql-syntax/query-syntax-1.md#sql-syntax)
  page for the supported SQL syntax of the `ACTUAL_TIME_SERIES_QUERY_STATEMENT` clause.

- `DATA_COL`: a `STRING` value that specifies the name of
  the time series data column. The data column must use one of the following
  data types:

  - `INT64`
  - `NUMERIC`
  - `BIGNUMERIC`
  - `FLOAT64`
- `TIMESTAMP_COL`: a `STRING` value that specifies the
  name of the timestamp column. The timestamp column must use one of
  the following data types:

  - `TIMESTAMP`
  - `DATE`
  - `DATETIME`
- `MODEL`: a `STRING` value that specifies the name
  of the model to use. Supported models include `TimesFM 2.5`
  and `TimesFM 3.0` ([Preview](https://cloud.google.com/products#product-launch-stages)).
  The default value is `TimesFM 2.5`. For a comparison of TimesFM versions,
  see
  [Compare TimesFM versions](https://docs.cloud.google.com/bigquery/docs/timesfm-model#compare-timesfm-versions).

- `ID_COLS`: an `ARRAY<STRING>` value that specifies the
  names of one or more ID columns. Each unique combination of IDs identifies a
  unique time series to evaluate. Specify one or more values for this argument
  in order to evaluate multiple time series using a single query. The columns
  that you specify must use one of the following data types:

  - `STRING`
  - `INT64`
- `HORIZON`: an `INT64` value that specifies the number of
  forecasted time points to evaluate. The default value is `1024`. The valid
  input range is `[1, 10000]`.

- `CONTEXT_WINDOW`: an `INT64` value that specifies the
  context window length used by BigQuery ML's built-in TimesFM model.
  The context window length determines how many of the most recent data points
  from the input time series are used by the model. For example, if your time
  series date range is March 1 to April 15, data points are selected starting
  at April 15 and working backwards. Valid values for models are as follows:

  | **Model name** | **Supported context window length** |
  |---|---|
  | `TimesFM 2.5` | 64, 128, 256, 512, 1024, 2048, 4096, 8192, 15360 |
  | `TimesFM 3.0` | An integer in the range `[64, 14336]` |

  If you don't specify a `CONTEXT_WINDOW` value:
  - For `TimesFM 3.0`, `AI.EVALUATE` uses all available historical data points in each time series, up to 14,336 points.
  - For `TimesFM 2.5`, `AI.EVALUATE` automatically chooses the smallest supported length greater than or equal to the number of historical data points in each time series, up to 15,360 points. The following table shows the relationship between the number of time series data points and the selected context window length for `TimesFM 2.5`:

  | Number of time series data points | Context window length |
  |---|---|
  | `[3, 64]` | 64 |
  | `(64, 128]` | 128 |
  | `(128, 256]` | 256 |
  | `(256, 512]` | 512 |
  | `(512, 1024]` | 1,024 |
  | `(1024, 2048]` | 2,048 |
  | `(2048, 4096]` | 4,096 |
  | `(4096, 8192]` | 8,192 |
  | `(8192, 15360]` | 15,360 |
  | `> 15360` | 15,360 |

  For the `TimesFM 3.0` model, 14,336 is the maximum number of time series
  data points that are passed to the model. For the `TimesFM 2.5` model,
  15,360 is the maximum number of time series data points that are passed
  to the model. Any additional time series data points in the input data are
  ignored.

#### TabFM

> [!WARNING]
>
> **Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

<br />

```googlesql
SELECT
  *
FROM
  AI.EVALUATE(
  { TABLE TRAINING_TABLE | (TRAINING_QUERY)  },
  { TABLE PREDICTION_TABLE | (PREDICTION_QUERY)  },
  label_col => 'LABEL_COL'
  [, n_ensembles => NUM_ENSEMBLES]
  )
```

#### Arguments

`AI.EVALUATE` takes the following arguments:

- `TRAINING_TABLE | TRAINING_QUERY`: the table or
  query that contains the training data. All feature columns in
  `TRAINING_TABLE` (except `label_col`) must be present in
  `PREDICTION_TABLE` with the exact same data type. The table or query
  result must contain a column named `label` or the column that you specify
  in the `LABEL_COL` argument. Every other column is considered a feature
  column. The feature and label columns must be one of the following types:
  `STRING`, `BOOL`, `INT64`, `FLOAT64`, `NUMERIC` or `BIGNUMERIC`.

- `PREDICTION_TABLE | PREDICTION_QUERY`: the table or
  query that contains the data to evaluate. The table or query result
  must contain all of the feature columns in the training data and can
  optionally contain additional columns.

- `LABEL_COL`: a `STRING` value that specifies
  the name of the label column in the training data. You must provide this
  argument for TabFM evaluation. If the column is of type `STRING` or
  `BOOL`, then classification is evaluated. If the column is of type
  `INT64`, `FLOAT64`, `NUMERIC` or `BIGNUMERIC`, then regression is
  evaluated.

- `NUM_ENSEMBLES`: an `INT64` value
  between `1` and `32` that specifies the number of ensemble members to use
  for evaluation. The default value is `4`.

### Output

`AI.EVALUATE` returns the following columns based on whether you're evaluating
TimesFM or TabFM predictions:

#### TimesFM

The following columns are returned for TimesFM forecasted data:

- `id_cols`: one or more values that contain the identifiers of a time series. `id_cols` can be an `INT64`, `STRING`, `ARRAY<INT64>` or `ARRAY<STRING>` value. The column names and types are inherited from the `ID_COLS` argument value specified in the function input.
- `mean_absolute_error`: a `FLOAT64` value that contains the [mean absolute error](https://en.wikipedia.org/wiki/Mean_absolute_error) for the time series.
- `mean_squared_error`: a `FLOAT64` value that contains the [mean squared error](https://en.wikipedia.org/wiki/Mean_squared_error) for the time series.
- `root_mean_squared_error`: a `FLOAT64` value that contains the [root mean squared error](https://en.wikipedia.org/wiki/Root-mean-square_deviation) for the time series.
- `mean_absolute_percentage_error`: a `FLOAT64` value that contains the [mean absolute percentage error](https://en.wikipedia.org/wiki/Mean_absolute_percentage_error) for the time series.
- `symmetric_mean_absolute_percentage_error`: a `FLOAT64` value that contains the [symmetric mean absolute percentage error](https://en.wikipedia.org/wiki/Symmetric_mean_absolute_percentage_error) for the time series.
- `mean_absolute_scaled_error`: a `FLOAT64` value that contains the [mean absolute scaled error](https://en.wikipedia.org/wiki/Mean_absolute_scaled_error) for the time series.
- `ai_evaluate_status`: a `STRING` value that contains the evaluation status. The value is empty if the operation was successful. If the operation wasn't successful, the value is the error string. A common error is `The time series data is too short.` This error indicates that there wasn't enough historical data in the time series to generate forecasted data to evaluate. A minimum of 3 data points is required.

#### TabFM

The following columns are returned for TabFM regression predictions:

- `mean_absolute_error`: a `FLOAT64` value that contains the [mean absolute error](https://en.wikipedia.org/wiki/Mean_absolute_error) for the data.
- `mean_squared_error`: a `FLOAT64` value that contains the [mean squared error](https://en.wikipedia.org/wiki/Mean_squared_error) for the data.
- `mean_squared_log_error`: a `FLOAT64` value that contains the mean squared logarithmic error for the data.
- `median_absolute_error`: a `FLOAT64` value that contains the median absolute error for the data.
- `r2_score`: a `FLOAT64` value that contains the [coefficient of determination](https://en.wikipedia.org/wiki/Coefficient_of_determination) for the data.
- `explained_variance`: a `FLOAT64` value that contains the [explained variance](https://en.wikipedia.org/wiki/Explained_variation) for the data.

The following columns are returned for TabFM classification predictions:

- `precision`: a `FLOAT64` value that contains the [macro-average precision](https://www.evidentlyai.com/classification-metrics/multi-class-metrics#macro-averaging) across all classes.
- `recall`: a `FLOAT64` value that contains the [macro-average recall](https://www.evidentlyai.com/classification-metrics/multi-class-metrics#macro-averaging) across all classes.
- `accuracy`: a `FLOAT64` value that contains the accuracy of the prediction.
- `f1_score`: a `FLOAT64` value that contains the macro-average [`F1` score](https://en.wikipedia.org/wiki/F-score) across all classes.

### Examples

The following examples show how to use the `AI.EVALUATE` function.

#### Evaluate a single time series

The following example evaluates historical bike trips against actual bike trips
for a single time series:

```googlesql
WITH
  citibike_trips AS (
    SELECT EXTRACT(DATE FROM starttime) AS date, COUNT(*) AS num_trips
    FROM `bigquery-public-data.new_york.citibike_trips`
    GROUP BY date
  )
SELECT *
FROM
  AI.EVALUATE(
    (SELECT * FROM citibike_trips WHERE date < '2016-07-01'),
    (SELECT * FROM citibike_trips WHERE date >= '2016-07-01'),
    data_col => 'num_trips',
    timestamp_col => 'date');
```

The result is similar to the following:

```text
+---------------------+--------------------+-------------------------+--------------------------------+------------------------------------------+-----------------------------+--------------------+
| mean_absolute_error | mean_squared_error | root_mean_squared_error | mean_absolute_percentage_error | symmetric_mean_absolute_percentage_error | mean_absolute_scaled_error  | ai_evaluate_status |
+---------------------+--------------------+-------------------------+--------------------------------+------------------------------------------+-----------------------------+--------------------+
| 7512.2744140624982  | 88702684.834815472 | 9418.210277691589       | 16.068001108491149             | 15.740030591250889                       | 0.981234567                 | null               |
+---------------------+--------------------+-------------------------+--------------------------------+------------------------------------------+-----------------------------+--------------------+
```

#### Evaluate multiple time series

The following example evaluates historical bike trips against actual bike trips
for multiple time series:

```googlesql
WITH
  citibike_trips AS (
    SELECT EXTRACT(DATE FROM starttime) AS date, usertype, COUNT(*) AS num_trips
    FROM `bigquery-public-data.new_york.citibike_trips`
    GROUP BY date, usertype
  )
SELECT *
FROM
  AI.EVALUATE(
    (SELECT * FROM citibike_trips WHERE date < '2016-07-01'),
    (SELECT * FROM citibike_trips WHERE date >= '2016-07-01'),
    data_col => 'num_trips',
    timestamp_col => 'date',
    id_cols => ['usertype']);
```

#### Evaluate regression prediction

The following query evaluates the performance of TabFM regression to predict a
penguin's mass:

```googlesql
WITH prepared_data AS (
  SELECT
    *,
    ABS(MOD(FARM_FINGERPRINT(TO_JSON_STRING(t)), 10)) < 8 AS training
  FROM `bigquery-public-data.ml_datasets.penguins` AS t
  WHERE body_mass_g > 0
)
SELECT
 *
FROM
 AI.EVALUATE(
  # Training data
  (SELECT * EXCEPT(training) FROM prepared_data WHERE training),
  # Prediction data
  (SELECT * EXCEPT(training) FROM prepared_data WHERE NOT training),
  label_col => 'body_mass_g');
```

The result is similar to the following:

```text
+---------------------+--------------------+------------------------+-----------------------+--------------------+--------------------+
| mean_absolute_error | mean_squared_error | mean_squared_log_error | median_absolute_error | r2_score           | explained_variance |
+---------------------+--------------------+------------------------+-----------------------+--------------------+--------------------+
| 242.77805937500003  | 94772.03591076749  | 0.006140187282635809   | 194.39579999999978    | 0.8714974322070121 | 0.8715847148416938 |
+---------------------+--------------------+------------------------+-----------------------+--------------------+--------------------+
```

The following query evaluates the performance of TabFM regression to predict
a penguin's mass with the number of ensembles set to `8`:

```googlesql
WITH prepared_data AS (
  SELECT
    *,
    ABS(MOD(FARM_FINGERPRINT(TO_JSON_STRING(t)), 10)) < 8 AS training
  FROM `bigquery-public-data.ml_datasets.penguins` AS t
  WHERE body_mass_g > 0
)
SELECT
 *
FROM
 AI.EVALUATE(
  # Training data
  (SELECT * EXCEPT(training) FROM prepared_data WHERE training),
  # Prediction data
  (SELECT * EXCEPT(training) FROM prepared_data WHERE NOT training),
  label_col => 'body_mass_g',
  n_ensembles => 8);
```

The result is similar to the following:

```text
+---------------------+--------------------+------------------------+-----------------------+--------------------+--------------------+
| mean_absolute_error | mean_squared_error | mean_squared_log_error | median_absolute_error | r2_score           | explained_variance |
+---------------------+--------------------+------------------------+-----------------------+--------------------+--------------------+
| 242.914665625       | 95107.59655576438  | 0.006168449487243036   | 195.37739999999985    | 0.8710424414060023 | 0.8711281386543288 |
+---------------------+--------------------+------------------------+-----------------------+--------------------+--------------------+
```

#### Evaluate classification prediction

The following query evaluates the performance of TabFM classification to predict
a penguin's sex:

```googlesql
WITH prepared_data AS (
  SELECT
    *,
    ABS(MOD(FARM_FINGERPRINT(TO_JSON_STRING(t)), 10)) < 8 AS training
  FROM `bigquery-public-data.ml_datasets.penguins` AS t
  WHERE sex IS NOT NULL and sex != "."
)
SELECT
 *
FROM
 AI.EVALUATE(
  # Training data
  (SELECT * EXCEPT(training) FROM prepared_data WHERE training),
  # Prediction data
  (SELECT * EXCEPT(training) FROM prepared_data WHERE NOT training),
  label_col => 'sex');
```

The result is similar to the following:

```text
+-----------+--------------------+--------------------+--------------------+
| precision | recall             | accuracy           | f1_score           |
+-----------+--------------------+--------------------+--------------------+
| 0.953125  | 0.9558823529411764 | 0.9523809523809523 | 0.9523329129886506 |
+-----------+--------------------+--------------------+--------------------+
```

### Locations

`AI.EVALUATE` and the TimesFM and TabFM models are available in all
[supported BigQuery ML locations](https://docs.cloud.google.com/bigquery/docs/locations#locations-for-non-remote-models).

#### Data processing and residency

If you use the `TimesFM 3.0` or TabFM model, inference runs on
BigQuery-managed Tensor Processing Units (TPUs), and data
processing and residency depend on your query location:

- Queries run in the `us` multi-region or any US single region are processed in the US.
- Queries run in the `eu` multi-region or any EU single region other than `europe-west2` (London) and `europe-west6` (Switzerland) are processed in the EU.
- All other locations, including `europe-west2` (London) and `europe-west6` (Switzerland), have no data residency commitment, and data might be processed outside your query region.

Queries that use CPU-backed models, such as `TimesFM 2.5`, process and stage
data in the same location as the dataset that contains the data.

### Pricing

Pricing for `AI.EVALUATE` depends on whether you evaluate a TimesFM or TabFM
model.

#### TimesFM pricing

When you use the CPU-backed `TimesFM 2.5` model, `AI.EVALUATE` uses standard
[BigQuery compute pricing](https://cloud.google.com/bigquery/pricing#compute-pricing-models).
You are billed for slots used under Enterprise or
Enterprise Plus edition, or at the evaluation, inspection, and
prediction rate in the **BigQuery ML on-demand pricing** section of the
[BigQuery ML pricing](https://cloud.google.com/bigquery/pricing#bigquery-ml-pricing)
page.

BigQuery `TimesFM 3.0` uses token-based pricing in addition to
standard
[BigQuery compute pricing](https://cloud.google.com/bigquery/pricing#compute-pricing-models).
You are charged for two components:

- **`TimesFM 3.0` tokens** : tokens consumed by the `TimesFM 3.0` model in your query. For rates, see [BigQuery ML pricing](https://cloud.google.com/bigquery/pricing#bigquery-ml-pricing).
- **BigQuery compute**: slots used under Enterprise or Enterprise Plus edition, or bytes processed under on-demand pricing, for the rest of the query.

#### TabFM pricing

BigQuery TabFM uses token-based pricing in addition to standard
[BigQuery compute pricing](https://cloud.google.com/bigquery/pricing#compute-pricing-models).
You are charged for two components:

- **TabFM tokens** : tokens consumed by the TabFM model in your query. For rates, see [BigQuery ML pricing](https://cloud.google.com/bigquery/pricing#bigquery-ml-pricing).
- **BigQuery compute**: slots used under Enterprise or Enterprise Plus edition, or bytes processed under on-demand pricing, for the rest of the query.

### Limitations

The following limitations apply when using `AI.EVALUATE` with the `TimesFM 3.0`
model:

- `AI.EVALUATE` with the `TimesFM 3.0` model can't be used in [Assured Workloads](https://docs.cloud.google.com/assured-workloads/docs/overview) projects.

The following limitations apply when using `AI.EVALUATE` with the TabFM model:

- Your training data can include up to 80,000 sampled training rows.
- Your data can include up to 128 feature columns. If you need to use more than 128 feature columns, contact [bqml-feedback@google.com](mailto:bqml-feedback@google.com).
- You can classify data into at most 10 different categories.
- `AI.EVALUATE` with the TabFM model can't be used in [Assured Workloads](https://docs.cloud.google.com/assured-workloads/docs/overview) projects.

### What's next

- Try [using a TimesFM model with the `AI.FORECAST` function](https://docs.cloud.google.com/bigquery/docs/timesfm-time-series-forecasting-tutorial).
- Try performing regression or classification with the [`AI.PREDICT` function](ai-predict.md).
- For information about forecasting in BigQuery ML, see [Forecasting overview](https://docs.cloud.google.com/bigquery/docs/forecasting-overview).
- For more information about supported SQL statements and functions for time series forecasting models, see [End-to-end user journeys for time series forecasting models](https://docs.cloud.google.com/bigquery/docs/e2e-journey-forecast).

## Notes

- Source: https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-ai-evaluate (Markdown twin and rendered page fetched 2026-12-24).
- Converted mechanically from the official Markdown twin: headings are one level lower than on the page; indented code blocks are fenced; and the text of each code block is taken from the rendered page, because the twin shortens the dashes in result-table borders. The prose is otherwise unchanged.
- Links to other pages of this reference point to the local files when the target heading exists here; all other links point to the official docs.

## Related

- [Index of this directory](./README.md)
