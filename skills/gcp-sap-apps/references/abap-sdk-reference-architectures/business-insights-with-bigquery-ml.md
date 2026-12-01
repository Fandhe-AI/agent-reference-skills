---
source: https://docs.cloud.google.com/sap/docs/architectures/abap-sdk/business-insights-with-bigquery-ml
---

# Business insights with BigQuery ML (ABAP SDK reference architecture)

Reference architecture for building a machine learning solution on SAP ERP data with BigQuery ML and the on-premises or any cloud edition of ABAP SDK for Google Cloud. Audience: ABAP developers, SAP solution architects and cloud architects who know BigQuery and SQL. SAP data is loaded into BigQuery with `INSERT_ALL_TABLEDATA` of `/GOOG/CL_BIGQUERY_V2`, a model is trained with `CREATE MODEL`, and insights are served back to SAP with `QUERY_JOBS`.

## Signature / Usage

### Components

| Component | Subsystem | Details |
| --- | --- | --- |
| 1 | Data source | An SAP ERP system such as SAP S/4HANA, the source of enterprise data |
| 2 | Data warehouse | BigQuery: stores raw data from source systems and ML generated insights |
| 3 | Machine learning: Training | ML models trained on source data to generate business insights |
| 4 | Machine learning: Serve Insights | Components that return ML generated business insights to SAP |

Products used: ABAP SDK for Google Cloud (ABAP applications that connect SAP systems to Google Cloud services such as BigQuery) and BigQuery.

### Use cases for BigQuery ML

- Forecasting: analyze historical time series data to predict future trends (for example future sales per store location) with the `ML.FORECAST` function and an `ARIMA_PLUS` or `ARIMA_PLUS_XREG` model.
- Anomaly detection: with labeled data, use supervised models: linear and logistic regression, boosted trees, random forests, deep neural networks, wide-and-deep models or AutoML models.
- Recommendation systems: content-based filtering (recommends items based on similarity) and collaborative filtering (uses similarities between users and their preferences).

### Before you begin

- A Google Cloud account and project with billing enabled.
- The on-premises or any cloud edition of ABAP SDK for Google Cloud is installed and configured, and authentication to the Google Cloud APIs is set up.
- The BigQuery API is enabled in the project.
- A BigQuery dataset and a table to store the data.

### Load data from SAP into BigQuery

The following code sample loads data from an SAP source system into a BigQuery table. Replace `CLIENT_KEY` (the client key configured for authentication), `BIGQUERY_DATASET` and `BIGQUERY_TABLE`.

Adapted (not in the official docs): `LOOP AT lt_data INTO FIELD-SYMBOL(<ls_data>)` is not valid ABAP; the loop uses `ASSIGNING FIELD-SYMBOL(<ls_data>)`.

```abap
TRY.
    DATA(lo_client) = NEW /goog/cl_bigquery_v2( iv_key_name = 'CLIENT_KEY' ).

    TYPES:
      BEGIN OF t_timeseries,
        date  TYPE string,   "YYYY-MM-DD
        value TYPE string,   "Numeric value
      END OF t_timeseries.

    DATA: lt_data TYPE STANDARD TABLE OF t_timeseries.
    "Developer TODO - populate lt_data

    DATA: ls_input        TYPE /goog/cl_bigquery_v2=>ty_133.

    LOOP AT lt_data ASSIGNING FIELD-SYMBOL(<ls_data>).
      APPEND INITIAL LINE TO ls_input-rows ASSIGNING FIELD-SYMBOL(<ls_row>).
      CREATE DATA <ls_row>-json TYPE t_timeseries.
      FIELD-SYMBOLS: <lfs_json> TYPE t_timeseries.
      ASSIGN <ls_row>-json->* TO <lfs_json> CASTING.
      <lfs_json> = <ls_data>.
    ENDLOOP.

    "Call API method: bigquery.tabledata.insertAll
    CALL METHOD lo_client->insert_all_tabledata
      EXPORTING
        iv_p_dataset_id = 'BIGQUERY_DATASET'
        iv_p_project_id = CONV #( lo_client->gv_project_id )
        iv_p_table_id   = 'BIGQUERY_TABLE'
        is_input        = ls_input
      IMPORTING
        es_output       = DATA(ls_output)
        ev_ret_code     = DATA(lv_ret_code)
        ev_err_text     = DATA(lv_err_text).

    lo_client->close( ).

  CATCH cx_root.
    "handle error
ENDTRY.
```

For a no-code ingestion solution that handles both the initial load and delta (CDC) handling, the source points to BigQuery Connector for SAP, Cloud Data Fusion or SAP Datasphere.

### Create a machine learning model

`ARIMA_PLUS` forecasts future time series values from historical data (for example future sales volumes). Training can take minutes or hours depending on data size; the model then shows in BigQuery Studio. In the Query editor of the Google Cloud console, run the following GoogleSQL, replacing `MODEL_NAME`, `TIME_SERIES_TIMESTAMP_COL` (column with the time points) and `TIME_SERIES_DATA_COL` (column with the data to forecast). The statement also contains three brace placeholders that the source's replace list does not cover: `{timestamp_column_name}`, `{timeseries_data_column_name}` (the columns to select; by their names these are the same two columns as the options above, which the source does not state) and `{BigQuery_table}` (the BigQuery table that holds the historical data). Replace them too, without the braces, or the statement will not run.

```sql
   CREATE OR REPLACE MODEL `MODEL_NAME`
       OPTIONS
       (model_type = 'ARIMA_PLUS',
       time_series_timestamp_col = 'TIME_SERIES_TIMESTAMP_COL',
       time_series_data_col = 'TIME_SERIES_DATA_COL',
       auto_arima = TRUE,
       data_frequency = 'AUTO_FREQUENCY',
       decompose_time_series = TRUE
         ) AS
     SELECT
       {timestamp_column_name},
       {timeseries_data_column_name}
     FROM
       `{BigQuery_table}`
```

### Generate and serve insights

Generate a forecast with `ML.FORECAST`. Replace `MODEL_NAME`, `HORIZON` (an `INT64`: number of time points to forecast) and `CONFIDENCE_LEVEL` (a `FLOAT64`: percentage of future values that fall in the prediction interval).

```sql
SELECT
*
FROM
ML.FORECAST(MODEL `MODEL_NAME`,
STRUCT(HORIZON AS horizon, CONFIDENCE_LEVEL AS confidence_level));
```

To serve the predictions to an SAP application, use the `QUERY_JOBS` method of the `/GOOG/CL_BIGQUERY_V2` class. An end-to-end recipe for `ARIMA_PLUS` forecasting with the on-premises or any cloud edition is in the GitHub sample `GoogleCloudPlatform/google-cloud-abap` under `abap-sdk/ZGOOG_SDK_RECIPES/ZGOOG_SDK_BQML_RECIPE`.

## Options / Props

### Design considerations

| Area | Guidance |
| --- | --- |
| Security, privacy, compliance | Implement data governance policies with BigQuery features (see "Introduction to data governance in BigQuery") |
| Cost | Estimate with the Google Cloud Pricing Calculator |
| Performance | Change how data is physically stored, modify SQL queries, use slot reservations |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/architectures/abap-sdk/business-insights-with-bigquery-ml (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Edition: the page targets the on-premises or any cloud edition. Design alternative: similar results are possible with the SAP BTP edition of ABAP SDK for Google Cloud (https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/all-guides) by adapting the resources.
- Source inconsistency: the `CREATE MODEL` statement uses the placeholders `{timestamp_column_name}`, `{timeseries_data_column_name}` and `{BigQuery_table}`, which its "Replace the following" list does not mention (it lists `MODEL_NAME`, `TIME_SERIES_TIMESTAMP_COL`, `TIME_SERIES_DATA_COL`).
- The class reference for `/GOOG/CL_BIGQUERY_V2` (`INSERT_ALL_TABLEDATA`, `QUERY_JOBS`) is not collected; see https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/reference/googcl_bigquery_v2.
- Corrected from the official docs: the load sample writes `LOOP AT lt_data INTO FIELD-SYMBOL(<ls_data>)`; a field symbol is declared inline with `ASSIGNING`, so the loop uses `ASSIGNING FIELD-SYMBOL(<ls_data>)`.
- The source also shows the Console steps for `CREATE MODEL` and `ML.FORECAST`, and the diagrams, which are omitted. The BigQuery ML syntax and BigQuery itself are covered by the gcp-bigquery skill; BigQuery Connector for SAP, Cloud Data Fusion and SAP Datasphere ingestion are in the other gcp-sap-apps categories.
- "What's next" in the source suggests Cloud Run to generate insights automatically for new or changed data in BigQuery (written to a temporary BigQuery table, then retrieved by SAP; Cloud Run is covered by the gcp-run skill) and Cortex Data Foundation (https://github.com/GoogleCloudPlatform/cortex-data-foundation) for prebuilt SAP data models and pipelines.

## Related

- [data-ingestion-subsystem-sap.md](./data-ingestion-subsystem-sap.md)
- [serving-subsystem-sap.md](./serving-subsystem-sap.md)
