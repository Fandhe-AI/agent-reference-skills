---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-ai-ml-sdk/get-gemini-insights
---

# Get Gemini insights on BigQuery data (BigQuery AI and ML SDK for ABAP)

The BigQuery AI and ML SDK for ABAP (on-premises or any cloud edition v1.16) lets ABAP agents or applications run Gemini queries on enterprise data stored in BigQuery and bring back the results: insights from text data and from image or video data. Queries run through the BigQuery function `ML.GENERATE_TEXT` against a remote model over an Agent Platform Gemini model, using the ABAP class `/GOOG/CL_BQ_GENERATIVE_MODEL`.

## Signature / Usage

### Prerequisites

- BigQuery API, BigQuery Connection API and Agent Platform API enabled in your Google Cloud project.
- Billing enabled for your Google Cloud project.
- The service account configured in the client key for authentication has the required permissions (https://docs.cloud.google.com/bigquery/docs/generate-text-tutorial-gemini#required_permissions).
- The BigQuery AI and ML SDK for ABAP installed in your SAP environment.
- A remote model created for the supported Gemini models (https://docs.cloud.google.com/bigquery/docs/generative-ai-overview#supported_models).

### Set the Gemini query

Run Gemini queries either from a query saved in BigQuery (class `/GOOG/CL_BQ_QUERY` with the saved query name):

```abap
TRY.
    DATA(lo_bq_query) = NEW /goog/cl_bq_query( iv_key         = 'CLIENT_KEY'
                                              iv_location_id = 'QUERY_LOCATION_ID'
      iv_query_name  = 'SAVED_QUERY_NAME' ).
CATCH /goog/cx_sdk INTO DATA(lo_cx_sdk).
    cl_demo_output=>display( lo_cx_sdk->get_text( ) ).

ENDTRY.
```

or by passing the query text:

```abap
TRY.
    DATA(lo_bq_query) = NEW /goog/cl_bq_query( iv_key         = 'CLIENT_KEY'
                                              iv_location_id = 'QUERY_LOCATION_ID'
      iv_query_text  = 'QUERY_TEXT' ).
CATCH /goog/cx_sdk INTO DATA(lo_cx_sdk).
    cl_demo_output=>display( lo_cx_sdk->get_text( ) ).

ENDTRY.
```

The class reference can then be passed as input to `/GOOG/CL_BQ_GENERATIVE_MODEL`.

### Instantiate the invoker class and run the query

```abap
TRY.
    DATA(lo_bq_generative_model) = NEW /goog/cl_bq_generative_model( iv_key = 'CLIENT_KEY' ).
CATCH /goog/cx_sdk INTO DATA(lo_cx_sdk).
    cl_demo_output=>display( lo_cx_sdk->get_text( ) ).

ENDTRY.
```

```abap
lo_bq_generative_model->execute_query( io_query = lo_bq_query ).
```

### Override model generation parameters

Generation parameters can be defined in a saved query or passed query text. `SET_GENERATION_CONFIG` overrides them from ABAP application logic: the parameters in the initial query are overridden with the parameters passed through this method.

```abap
DATA lt_stop_sequences TYPE /goog/cl_bigquery_v2=>ty_t_string.
DATA lt_safety_settings TYPE /goog/cl_bq_generative_model=>ty_t_safety_settings.
DATA ls_safety_settings TYPE /goog/cl_bq_generative_model=>ty_safety_setting.

APPEND 'STOP_SEQUENCE' TO lt_stop_sequences.

ls_safety_settings-category = 'CATEGORY'.
ls_safety_settings-threshold = 'THRESHOLD'.

APPEND ls_safety_settings TO lt_safety_settings.

lo_bq_generative_model->set_generation_config( iv_temperature               = 'TEMPERATURE'
                               iv_top_p                     = 'TOP_P'
       iv_top_k                     = 'TOP_K'
       iv_max_output_tokens         = 'MAX_OUTPUT_TOKENS'
       iv_flatten_json_output       = 'IS_FLATTEN_JSON_OUTPUT'
       iv_ground_with_google_search = 'IS_GROUND_WITH_GOOGLE_SEARCH'
it_stop_sequences            = lt_stop_sequences
it_safety_settings           = lt_safety_settings ).
```

### Get query results

The response is captured by the class `/GOOG/CL_BQ_MODEL_RESPONSE` and chained to the requests made through the methods of `/GOOG/CL_BQ_GENERATIVE_MODEL`, so you can access it in a single statement.

Text response (`GET_TEXT_RESPONSE`):

```abap
DATA(lt_bq_response) = lo_bq_generative_model->execute_query( io_query = lo_bq_query
                                            )->get_text_response( ).
```

Query job status (each query in BigQuery runs as a query job):

```abap
lo_bq_generative_model->execute_query( io_query = lo_bq_query
                     )->get_query_job_status(
IMPORTING ev_job_complete          = DATA(lv_job_complete)
  ev_job_creation_reason   = DATA(lv_job_creation_reason)
  ev_job_id                = DATA(lv_job_id)
  ev_query_id              = DATA(lv_query_id)
  ev_total_bytes_processed = DATA(lv_total_bytes_processed)
  ev_total_rows            = DATA(lv_total_rows) ).
```

Query job errors (if any):

```abap
DATA(lt_query_job_errors) = lo_bq_generative_model->execute_query( io_query = lo_bq_query
                                                 )->get_query_job_errors( ).
```

Finish reason for each row (the reason why the model stopped generating tokens):

```abap
DATA(lt_finish_reason) = lo_bq_generative_model->execute_query( io_query = lo_bq_query
                                              )->get_finish_reason( ).
```

Usage metadata for each row:

```abap
DATA(lt_usage_metadata) = lo_bq_generative_model->execute_query( io_query = lo_bq_query
                                               )->get_usage_metadata( ).
```

Safety rating (safety ratings must be set as model generation parameters in the input query):

```abap
DATA(lt_safety_ratings) = lo_bq_generative_model->execute_query( io_query = lo_bq_query
                                               )->get_safety_rating( ).
```

Overall response table:

```abap
lo_bq_model_response->get_response_table(
IMPORTING et_bqml_response              = DATA(lt_bqml_response)
                  et_bqml_response_flatten_json = DATA(lt_bqml_response_flatten_json)
                  et_bqml_response_grounding    = DATA(lt_bqml_response_grounding) ).
```

Grounding sources used by the model:

```abap
DATA(lt_query_grounding_sources) = lo_bq_generative_model->execute_query( io_query = lo_bq_query
                                                        )->get_grounding_source( ).
```

## Options / Props

### Placeholders

| Placeholder | Meaning |
| --- | --- |
| `CLIENT_KEY` | The client key configured for authentication to Google Cloud during the authentication setup |
| `QUERY_LOCATION_ID` | The Google Cloud location under which the query is saved |
| `SAVED_QUERY_NAME` | The name of the query with which the query is saved in BigQuery |
| `QUERY_TEXT` | The query text that you want to run with Gemini |

### `SET_GENERATION_CONFIG` parameters

| Placeholder | Description |
| --- | --- |
| `STOP_SEQUENCE` | The value that removes the specified strings if they are included in responses from the model |
| `CATEGORY` | The content safety category to filter responses; probable values are under the safety settings argument in the input syntax for `ML.GENERATE_TEXT` (https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-generate-text#syntax) |
| `THRESHOLD` | The corresponding blocking threshold to filter responses; see the same safety settings argument |
| `TEMPERATURE` | Controls the degree of randomness in token selection |
| `TOP_P` | Changes how the model selects tokens for output |
| `TOP_K` | Changes how the model selects tokens for output |
| `MAX_OUTPUT_TOKENS` | Sets the maximum number of tokens that can be generated in the response |
| `IS_FLATTEN_JSON_OUTPUT` | Boolean; whether the JSON content returned by the function is parsed into separate columns |
| `IS_GROUND_WITH_GOOGLE_SEARCH` | Boolean; whether the Agent Platform model uses Grounding with Google Search when generating responses |

### Response methods

| Method | Returns |
| --- | --- |
| `GET_TEXT_RESPONSE` | Text response from the model |
| `GET_QUERY_JOB_STATUS` | Whether the query completed, the reason a job was created, reference to the job, auto-generated query ID, total bytes processed, total rows in the complete result set |
| `GET_QUERY_JOB_ERRORS` | Errors, if any |
| `GET_FINISH_REASON` | Why the model stopped generating tokens for each row |
| `GET_USAGE_METADATA` | Total token count in the response for a row, token count in the input prompt, total token count |
| `GET_SAFETY_RATING` | Safety rating for the response |
| `GET_RESPONSE_TABLE` | Overall response table (see below) |
| `GET_GROUNDING_SOURCE` | Grounding sources used to generate the responses |

### Response table population (`GET_RESPONSE_TABLE`)

Only one response table is populated based on the generation parameter set in the query.

| Table | Populated when |
| --- | --- |
| `ET_BQML_RESPONSE` | `FLATTEN_JSON_OUTPUT` is not set to `TRUE` in the input query |
| `ET_BQML_RESPONSE_FLATTEN_JSON` | `FLATTEN_JSON_OUTPUT` is set to `TRUE` in the input query |
| `ET_BQML_RESPONSE_GROUNDING` | `FLATTEN_JSON_OUTPUT` is set to `TRUE` and `GROUNDING_WITH_GOOGLE_SEARCH` is also set to `TRUE` in the input query |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-ai-ml-sdk/get-gemini-insights (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Edition: on-premises or any cloud edition v1.16 only; not available in the SAP BTP edition (the SAP BTP URL redirects to https://docs.cloud.google.com/sap/docs/abap-sdk/btp/feature-not-available).
- Pricing: the SDK is offered at no cost; you pay for BigQuery ML (data processed in BigQuery) and for Agent Platform calls made by the remote model. Cost estimate: https://cloud.google.com/products/calculator.
- Source inconsistency: the prose names the parameter `GROUNDING_WITH_GOOGLE_SEARCH` while the SQL sample and the method parameter use `ground_with_google_search` / `IV_GROUND_WITH_GOOGLE_SEARCH`.
- Suspected source error left verbatim: the `GET_RESPONSE_TABLE` example calls `lo_bq_model_response`, a variable not declared elsewhere on the page.
- Remote models: https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model; finish reasons: https://docs.cloud.google.com/vertex-ai/generative-ai/docs/reference/rest/v1/GenerateContentResponse#FinishReason. BigQuery itself is covered by the gcp-bigquery skill and Agent Platform by the gcp-agent-platform skill.

## Related

- [bq-ai-ml-sdk-overview.md](./bq-ai-ml-sdk-overview.md)
- [store-manage-enterprise-queries.md](./store-manage-enterprise-queries.md)
- [generate-manage-embeddings.md](./generate-manage-embeddings.md)
- [perform-vector-search.md](./perform-vector-search.md)
