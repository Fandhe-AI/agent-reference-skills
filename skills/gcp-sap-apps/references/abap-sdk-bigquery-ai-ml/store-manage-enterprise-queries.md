---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-ai-ml-sdk/store-manage-enterprise-queries
---

# Store and manage enterprise queries (BigQuery AI and ML SDK for ABAP)

The BigQuery AI and ML SDK for ABAP (on-premises or any cloud edition v1.16) lets you use BigQuery as a centralized query repository to store, maintain, and retrieve queries that you run from your ABAP applications. A centralized query repository provides a single source of truth for validated and optimized queries, and the other modules of the SDK use it to retrieve and run saved queries.

## Signature / Usage

### Prerequisites

- BigQuery API enabled in your Google Cloud project.
- BigQuery Studio enabled in your Google Cloud project.
- The required roles to create and save queries (https://docs.cloud.google.com/bigquery/docs/manage-saved-queries#required_roles).
- Billing enabled for your Google Cloud project.
- The BigQuery AI and ML SDK for ABAP installed in your SAP environment.

### Create enterprise queries in BigQuery

Draft, validate and save your queries in BigQuery Studio. The queries are saved in your Google Cloud project against a query name and a location. You can share saved queries with other users.

Query for invoking Gemini models:

```sql
SELECT *
  FROM ML.GENERATE_TEXT(MODEL `PROJECT_ID_DATASET_GEMINI_MODEL`,
    (SELECT `UNIQUE_TABLE_FIELD` AS id,
 'PROMPT_TEXT' AS prompt
   FROM `PROJECT_ID_DATASET_TABLE`),
 STRUCT( <Temperature> AS temperature,
  <Top_P> AS top_p,
  <Top_K> AS top_k,
            <Max Output Token> AS max_output_tokens,
               <Is Flatten JSON Output> AS flatten_json_output,
            <Stop Sequences[]> AS stop_sequences,
        <Ground with Google Search> AS ground_with_google_search,
        <Safety Settings[]> AS safety_settings ) );
```

Query for keeping the BigQuery vector database updated:

```sql
CREATE OR REPLACE TABLE `PROJECT_ID_DATASET_BQ_VECTOR_DB_TABLE` AS (
 SELECT id, content, ml_generate_embedding_result AS embedding
 FROM ML.GENERATE_EMBEDDING(
   MODEL `PROJECT_ID_DATASET_EMBEDDING_MODEL`,
   ( SELECT `TABLE_FIELD_NAME_WHICH_HAS_THE_TEXT` AS content,
            `<Unique Table Field>` as id
     FROM `PROJECT_ID_DATASET_TABLE` ),
   STRUCT( <Is Flatten JSON Output> AS flatten_json_output,
           <Task Type> as task_type,
           <Output Dimensionality> as output_dimensionality )));
```

Query for performing vector search:

```sql
DECLARE search_query STRING DEFAULT SEARCH_STRING;
SELECT *
  FROM VECTOR_SEARCH(
  TABLE `PROJECT_ID_DATASET_BQ_VECTOR_DB_TABLE`, 'embedding',
  (
    SELECT ml_generate_embedding_result, content AS query
    FROM ML.GENERATE_EMBEDDING(
      MODEL `PROJECT_ID_DATASET_EMBEDDING_MODEL`,
      (SELECT search_query AS content))
    ), top_k => <number of nearest neighbors to return> );
```

### Retrieve enterprise queries from BigQuery

The ABAP class `/GOOG/CL_BQ_QUERY` retrieves the saved queries. It internally uses the Dataform API (https://docs.cloud.google.com/dataform/reference/rest). Once instantiated, the class reference holds the saved query text and is used by the other modules of the SDK to refer to the saved query.

```abap
TRY.
    DATA(lo_bq_query) = NEW /goog/cl_bq_query( iv_key         = 'CLIENT_KEY'
                                               iv_location_id = 'QUERY_LOCATION_ID'
       iv_query_name  = 'SAVED_QUERY_NAME' ).
CATCH /goog/cx_sdk INTO DATA(lo_cx_sdk).
    cl_demo_output=>display( lo_cx_sdk->get_text( ) ).

ENDTRY.
```

You can also pass the query as query text from program logic under parameter `IV_QUERY_TEXT`:

```abap
TRY.
    DATA(lo_bq_query) = NEW /goog/cl_bq_query( iv_key         = 'CLIENT_KEY'
                                               iv_location_id = 'QUERY_LOCATION_ID'
       iv_query_text  = 'QUERY_TEXT' ).
CATCH /goog/cx_sdk INTO DATA(lo_cx_sdk).
    cl_demo_output=>display( lo_cx_sdk->get_text( ) ).

ENDTRY.
```

### Override a set query

`SET_QUERY` replaces the query set at the time of instantiation, either with a saved query name or with query text.

```abap
lo_bq_query->set_query( iv_query_name = 'QUERY_NAME' ).
```

```abap
lo_bq_query->set_query( iv_query_text = 'QUERY_TEXT' ).
```

### Set value based query parameters

`SET_QUERY_PARAMETERS` passes named parameters for a parameterized query saved in BigQuery. Parameter names are the same as defined in the saved queries; values are passed at runtime.

Adapted (not in the official docs): the source ends the first `DATA` statement with a comma and passes the misspelled `lt_query_patameters`, which does not compile; the statement ends with a period and the declared `lt_query_parameters` is passed.

```abap
DATA lt_query_parameters    TYPE /goog/cl_bq_query=>ty_t_query_parameters.
DATA ls_query_parameter     TYPE /goog/cl_bq_query=>ty_query_parameter.

ls_query_parameter-parameter_name  = 'PARAMETER_NAME'.
ls_query_parameter-parameter_type  = 'PARAMETER_TYPE'.
ls_query_parameter-parameter_value = 'PARAMETER_VALUE'.

APPEND ls_query_parameter TO lt_query_parameters.
CLEAR ls_query_parameter.

TRY.
    DATA(lo_bq_query) = NEW /goog/cl_bq_query( iv_key         = 'CLIENT_KEY'
                                               iv_location_id = 'QUERY_LOCATION_ID'
       iv_query_name  = 'SAVED_QUERY_NAME' ).
    lo_bq_query->set_query_parameters( it_query_parameters = lt_query_parameters ).
CATCH /goog/cx_sdk INTO DATA(lo_cx_sdk).
    cl_demo_output=>display( lo_cx_sdk->get_text( ) ).

ENDTRY.
```

### Get query text

```abap
TRY.
    DATA(lo_bq_query) = NEW /goog/cl_bq_query( iv_key         = 'CLIENT_KEY'
                                               iv_location_id = 'QUERY_LOCATION_ID'
       iv_query_name  = 'SAVED_QUERY_NAME' ).
    DATA(lv_query_text) = lo_bq_query->get_query_text( ).
CATCH /goog/cx_sdk INTO DATA(lo_cx_sdk).
    cl_demo_output=>display( lo_cx_sdk->get_text( ) ).

ENDTRY.
```

`LV_QUERY_TEXT` holds the query maintained against the `SAVED_QUERY_NAME`.

## Options / Props

### Placeholders in the SQL samples

| Placeholder | Meaning |
| --- | --- |
| `PROJECT_ID_DATASET_GEMINI_MODEL` | The Gemini remote model created in your Google Cloud project, prefixed with project ID and BigQuery dataset |
| `UNIQUE_TABLE_FIELD` | The unique table field in the BigQuery table against which you want to get the Gemini response (vector DB query: against which you want to save the embeddings) |
| `PROMPT_TEXT` | The prompt string that you want to provide Gemini |
| `PROJECT_ID_DATASET_TABLE` | The BigQuery table having the data to analyze with Gemini (vector DB query: the data for which you want to generate embeddings) |
| `PROJECT_ID_DATASET_BQ_VECTOR_DB_TABLE` | The BigQuery vector database table to store embeddings for your most recent enterprise data (vector search query: the table having the embeddings, prefixed with project ID and BigQuery dataset) |
| `PROJECT_ID_DATASET_EMBEDDING_MODEL` | The Gemini remote model created in your Google Cloud project, prefixed with project ID and BigQuery dataset |
| `TABLE_FIELD_NAME_WHICH_HAS_THE_TEXT` | The BigQuery table field name which has the data for which you want to generate embeddings |
| `SEARCH_STRING` | The natural language based search string against which you want to find similar items from the BigQuery vector database; you can also set a named parameter and pass the search string as a query parameter from ABAP application logic using the SDK |

### Placeholders in the ABAP samples

| Placeholder | Meaning |
| --- | --- |
| `CLIENT_KEY` | The client key that you configured for authentication to Google Cloud during the authentication setup |
| `QUERY_LOCATION_ID` | The Google Cloud location under which the query is saved |
| `SAVED_QUERY_NAME` | The name of the query with which the query is saved in BigQuery |
| `QUERY_NAME` / `QUERY_TEXT` | Saved query name / query text used to override the set query |
| `PARAMETER_NAME` | The name of the parameter defined in the saved query as named parameter |
| `PARAMETER_TYPE` | The valid data type of the parameter |
| `PARAMETER_VALUE` | The value in the form of a string |

### Methods of `/GOOG/CL_BQ_QUERY`

| Method | Purpose |
| --- | --- |
| `SET_QUERY` | Override the set query (`IV_QUERY_NAME` or `IV_QUERY_TEXT`) |
| `SET_QUERY_PARAMETERS` | Pass named parameters (`IT_QUERY_PARAMETERS`) for a parameterized saved query |
| `GET_QUERY_TEXT` | Fetch the query text for a query saved in BigQuery |
| `GET_QUERY_PARAMETERS` | Fetch the query parameters set through `SET_QUERY_PARAMETERS` |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-ai-ml-sdk/store-manage-enterprise-queries (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Edition: on-premises or any cloud edition v1.16 only; not available in the SAP BTP edition (the SAP BTP URL redirects to https://docs.cloud.google.com/sap/docs/abap-sdk/btp/feature-not-available).
- Omitted blocks: the source also shows array based parameters (`parameter_type = 'ARRAY'`, `array_type`, `array_values`), struct based parameters (`parameter_type = 'STRUCT'`, `ty_struct_values`) and a `GET_QUERY_PARAMETERS` example; they follow the same `SET_QUERY_PARAMETERS` pattern. For array parameters the placeholders are `ARRAY_TYPE` and `ARRAY_VALUE`; for struct parameters `STRUCT_FIELD_NAME`, `STRUCT_FIELD_TYPE` and `STRUCT_FIELD_VALUE`.
- Corrected from the official docs: the source's value based parameter sample writes `DATA lt_query_parameters    TYPE /goog/cl_bq_query=>ty_t_query_parameters,` followed by a second `DATA` statement, and declares `lt_query_parameters` but passes `it_query_parameters = lt_query_patameters`; neither compiles, so this page ends the statement with a period and passes `lt_query_parameters`. The source's other samples (omitted here) repeat the same misspelling. The source samples are templates (`<Prepare lt_query_parameters>` also appears in the source).
- The SQL samples contain `<...>` placeholders and are templates, not runnable SQL.
- Saved queries: https://docs.cloud.google.com/bigquery/docs/saved-queries-introduction, create https://docs.cloud.google.com/bigquery/docs/work-with-saved-queries, share https://docs.cloud.google.com/bigquery/docs/manage-saved-queries#share-saved-query. BigQuery itself is covered by the gcp-bigquery skill.
- The source also shows the BigQuery Studio steps for drafting queries; they are not reproduced.

## Related

- [bq-ai-ml-sdk-overview.md](./bq-ai-ml-sdk-overview.md)
- [get-gemini-insights.md](./get-gemini-insights.md)
- [generate-manage-embeddings.md](./generate-manage-embeddings.md)
- [perform-vector-search.md](./perform-vector-search.md)
