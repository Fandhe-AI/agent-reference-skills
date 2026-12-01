---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/generate-embeddings
---

# Send embeddings to Cloud Storage, BigQuery or Pub/Sub (Agent Platform SDK for ABAP)

`/GOOG/CL_EMBEDDINGS_MODEL` (on-premises or any cloud edition v1.15; SAP BTP edition v1.1) pushes generated embeddings to a Cloud Storage bucket (`SEND_STRUCT_TO_GCS`), a BigQuery dataset (`SEND_STRUCT_TO_BQ`) or a Pub/Sub topic (`SEND_STRUCT_TO_PUBSUB`). Embeddings in Cloud Storage can be used to build vector indexes and perform Vector Search; embeddings in BigQuery can serve as a vector database for enterprise data; Pub/Sub can route them to a BigQuery dataset or a subscriber system, for example for custom pipelines. Each target has an individual and a collected variant. Both editions use the same code.

## Signature / Usage

### Cloud Storage: individual embeddings

A Cloud Storage bucket must already exist.

```abap
DATA(ls_image) = VALUE /goog/cl_embeddings_model=>ty_image( gcs_uri = 'IMAGE_URI' ).
lo_embeddings_model->gen_image_embeddings_by_struct( iv_image        = ls_image
                                                     is_input        = ls_embedding_template
                                                     is_addln_params = ls_addln_params
                  )->send_struct_to_gcs( iv_key         = 'CLIENT_KEY'
                                         iv_bucket_name = 'BUCKET_NAME'
                                         iv_file_name   = 'FILE_NAME' ).
```

### Cloud Storage: collected embeddings

```abap
LOOP AT ....
lo_embeddings_model->gen_text_embeddings_by_struct( is_input        = ls_embedding_template
                                                    is_addln_params = ls_addln_params
                  )->collect( ).

ENDLOOP.

lo_embeddings_model->send_struct_to_gcs( iv_key         = 'CLIENT_KEY'
                                         iv_bucket_name = 'BUCKET_NAME'
                                         iv_file_name   = 'FILE_NAME' ).
```

### BigQuery: individual embeddings

A BigQuery dataset and table must already exist.

```abap
lo_embeddings_model->gen_image_embeddings_by_struct( iv_image        = ls_image
                                                     is_input        = ls_embedding_template
                                                     is_addln_params = ls_addln_params
                  )->send_struct_to_bq( iv_key        = 'CLIENT_KEY'
                                        iv_dataset_id = 'DATASET_ID'
                                        iv_table_id   = 'TABLE_ID' ).
```

### BigQuery: collected embeddings

```abap
LOOP AT ....
lo_embeddings_model->gen_text_embeddings_by_struct( is_input        = ls_embedding_template
                                                    is_addln_params = ls_addln_params
                  )->collect( ).

ENDLOOP.

lo_embeddings_model->send_struct_to_bq( iv_key        = 'CLIENT_KEY'
                                        iv_dataset_id = 'DATASET_ID'
                                        iv_table_id   = 'TABLE_ID' ).
```

### Pub/Sub: individual embeddings

A Pub/Sub topic must already exist.

```abap
lo_embeddings_model->gen_image_embeddings_by_struct( iv_image        = ls_image
                                                     is_input        = ls_embedding_template
                                                     is_addln_params = ls_addln_params
                  )->send_struct_to_pubsub( iv_key      = 'CLIENT_KEY'
                                            iv_topic_id = 'TOPIC_ID' ).
```

### Pub/Sub: collected embeddings

```abap
LOOP AT ....
lo_embeddings_model->gen_text_embeddings_by_struct( is_input        = ls_embedding_template
                                                    is_addln_params = ls_addln_params
                  )->collect( ).

ENDLOOP.

lo_embeddings_model->send_struct_to_pubsub( iv_key      = 'CLIENT_KEY'
                                            iv_topic_id = 'TOPIC_ID' ).
```

## Options / Props

| Method | Placeholders |
| --- | --- |
| `SEND_STRUCT_TO_GCS` | `CLIENT_KEY` (client key for invoking the Cloud Storage API), `BUCKET_NAME` (target Cloud Storage bucket name), `FILE_NAME` (embeddings filename) |
| `SEND_STRUCT_TO_BQ` | `CLIENT_KEY` (client key for invoking the BigQuery API), `DATASET_ID` (BigQuery dataset ID), `TABLE_ID` (BigQuery table ID) |
| `SEND_STRUCT_TO_PUBSUB` | `CLIENT_KEY` (client key for invoking the Pub/Sub API), `TOPIC_ID` (Pub/Sub topic ID) |

`IMAGE_URI` is the Cloud Storage URI of the target image to get embeddings for.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/generate-embeddings (on-premises or any cloud edition v1.15) and https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/vertex-ai-sdk/generate-embeddings (SAP BTP edition v1.1); retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0.
- Edition differences: none in code or text.
- `lo_embeddings_model`, `ls_embedding_template`, `ls_addln_params` and the `LOOP AT ....` elision are those of the previous page; the samples reuse them without redefining. `ls_image` is defined in the first sample (Cloud Storage: individual embeddings) and reused by the BigQuery and Pub/Sub individual samples.
- Parameter conflict: the reference architecture page data-ingestion-subsystem-sap (abap-sdk-reference-architectures) calls the same `send_struct_to_*` methods without `iv_key` / `iv_file_name`; this guide passes them. The sources do not say whether they are optional.
- Pub/Sub topics: https://docs.cloud.google.com/pubsub/docs/create-topic#create_a_topic; BigQuery datasets: https://docs.cloud.google.com/bigquery/docs/datasets; tables: https://docs.cloud.google.com/bigquery/docs/tables#create-table; Cloud Storage buckets: https://docs.cloud.google.com/storage/docs/creating-buckets. BigQuery itself is covered by the gcp-bigquery skill, Cloud Storage by gcp-storage, Pub/Sub by gcp-messaging-workflows.
- Embeddings kept in BigQuery can also be handled with the BigQuery AI and ML SDK for ABAP (category abap-sdk-bigquery-ai-ml).

## Related

- [generate-embeddings.md](./generate-embeddings.md)
- [vector-search-index-create-and-deploy.md](./vector-search-index-create-and-deploy.md)
