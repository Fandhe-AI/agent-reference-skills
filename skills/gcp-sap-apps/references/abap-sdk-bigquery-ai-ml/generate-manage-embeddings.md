---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-ai-ml-sdk/generate-manage-embeddings
---

# Generate and manage embeddings (BigQuery AI and ML SDK for ABAP)

The BigQuery AI and ML SDK for ABAP (on-premises or any cloud edition v1.16) generates and manages embeddings on enterprise data at source in BigQuery, so BigQuery can serve as a cost-effective vector database. Embeddings are generated with the BigQuery function `ML.GENERATE_EMBEDDING` against a remote model over an Agent Platform embedding model. You can generate and store embeddings for text and multimodal data and keep the BigQuery vector database updated with recent enterprise data.

## Signature / Usage

### Prerequisites

- BigQuery API, BigQuery Connection API and Agent Platform API enabled; billing enabled.
- The service account in the client key has the required permissions (https://docs.cloud.google.com/bigquery/docs/generate-text-tutorial-gemini#required_permissions).
- The SDK installed in your SAP environment.
- A remote model created for the supported embedding models (https://docs.cloud.google.com/bigquery/docs/generative-ai-overview#supported_models_2).

### Instantiate the embeddings invoker class

The source text says to instantiate `/GOOG/CL_BQ_GENERATIVE_MODEL`, while the sample instantiates `/goog/cl_bq_embeddings_model`.

```abap
TRY.
    DATA(lo_bqml_embeddings_model) = NEW /goog/cl_bq_embeddings_model( iv_key = 'CLIENT_KEY' ).
CATCH /goog/cx_sdk INTO DATA(lo_cx_sdk).
    cl_demo_output=>display( lo_cx_sdk->get_text( ) ).

ENDTRY.
```

### Generate embeddings

Use `GENERATE_EMBEDDINGS` of `/GOOG/CL_BQ_EMBEDDINGS_MODEL`, passing an object of `/GOOG/CL_BQ_QUERY` set with the query (`LO_BQ_QUERY`, see the Gemini page for setting the query).

```abap
lo_bqml_embeddings_model->generate_embeddings( io_query = lo_bq_query ).
```

### Override model generation parameters

Generation parameters can be defined in the saved query or the passed query text. `SET_GENERATION_CONFIG` of `/GOOG/CL_BQ_EMBEDDINGS_MODEL` overrides them from ABAP logic.

```abap
lo_bqml_embeddings_model->set_generation_config( iv_flatten_json_output   = 'IS_FLATTEN_JSON_OUTPUT'
                                 iv_task_type             = 'TASK_TYPE'
         iv_output_dimensionality = 'OUTPUT_DIMENSIONALITY' ).
```

### Get query results

Chained methods let you read the response in a single statement. Text embedding vectors for each row:

```abap
DATA(lt_embeddings) = lo_bqml_embeddings_model->generate_embeddings( io_query = lo_bq_query
                                             )->get_text_embedding_vectors( ).
```

Status of each text embeddings generation (empty if the operation was successful):

```abap
DATA(lt_embeddings_status) = lo_bqml_embeddings_model->generate_embeddings( io_query = lo_bq_query
                                                    )->get_text_embedding_status( ).
```

Query job status (each BigQuery query runs as a query job):

```abap
lo_bqml_embeddings_model->generate_embeddings( io_query = lo_bq_query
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
DATA(lt_query_job_errors) = lo_bqml_embeddings_model->execute_query( io_query = lo_bq_query
                                                   )->get_query_job_errors( ).
```

Overall response table (populated only when the model generation parameter `FLATTEN_JSON_OUTPUT` is set to `TRUE` in the query):

```abap
DATA(lt_text_embeddings_response) = lo_bqml_embeddings_model->execute_query( io_query = lo_bq_query
                                                           )->get_text_embedding_response( ).
```

## Options / Props

### `SET_GENERATION_CONFIG` parameters

| Placeholder | Description |
| --- | --- |
| `CLIENT_KEY` | The client key configured for authentication to Google Cloud during the authentication setup |
| `IS_FLATTEN_JSON_OUTPUT` | Boolean; whether the JSON content returned by the function is parsed into separate columns |
| `TASK_TYPE` | The intended downstream application, to help the model produce better quality embeddings; probable values are under the `task_type` argument in the input syntax for `ML.GENERATE_EMBEDDING` (https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-generate-embedding#syntax) |
| `OUTPUT_DIMENSIONALITY` | The number of dimensions to use when generating embeddings; probable values are under the `output_dimensionality` argument in the same input syntax |

### Result methods

| Method | Returns |
| --- | --- |
| `GET_TEXT_EMBEDDING_VECTORS` | Text embedding vectors for each row |
| `GET_TEXT_EMBEDDING_STATUS` | Status of each text embeddings generation for each row; empty on success |
| `GET_QUERY_JOB_STATUS` | Whether the query completed, reason a job was created, reference to the job, auto-generated query ID, total bytes processed, total rows in the result set |
| `GET_QUERY_JOB_ERRORS` | Query job errors, if any |
| `GET_TEXT_EMBEDDING_RESPONSE` | Overall response table for the text embeddings query |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-ai-ml-sdk/generate-manage-embeddings (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Edition: on-premises or any cloud edition v1.16 only; not available in the SAP BTP edition (the SAP BTP URL redirects to https://docs.cloud.google.com/sap/docs/abap-sdk/btp/feature-not-available).
- Pricing: the SDK is offered at no cost; you pay for BigQuery ML (data processed) and Agent Platform (calls to the service represented by the remote model). Pricing calculator https://cloud.google.com/products/calculator, BigQuery https://cloud.google.com/bigquery/pricing.
- Source inconsistency: the source says to instantiate the class `/GOOG/CL_BQ_GENERATIVE_MODEL` for embeddings, but its sample code instantiates `/goog/cl_bq_embeddings_model`, and the following sections name `/GOOG/CL_BQ_EMBEDDINGS_MODEL`.
- Suspected source errors left verbatim: the last two samples call `execute_query` on the embeddings model whereas the generation example uses `generate_embeddings`; the source introduces chained methods "in the class `/GOOG/CL_BQ_GENERATIVE_MODEL`".
- Remote models: https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-remote-model. BigQuery itself is covered by the gcp-bigquery skill and Agent Platform by the gcp-agent-platform skill.

## Related

- [bq-ai-ml-sdk-overview.md](./bq-ai-ml-sdk-overview.md)
- [get-gemini-insights.md](./get-gemini-insights.md)
- [perform-vector-search.md](./perform-vector-search.md)
- [store-manage-enterprise-queries.md](./store-manage-enterprise-queries.md)
