---
source: https://docs.cloud.google.com/sap/docs/architectures/abap-sdk/serving-subsystem-sap
---

# Serving subsystem in SAP for RAG-capable generative AI applications

Reference architecture for the serving subsystem of a retrieval-augmented generation (RAG) capable generative AI application in SAP, built with the on-premises or any cloud edition of ABAP SDK for Google Cloud. The serving subsystem manages the flow of requests and responses between the application and its users: it retrieves information from data sources, augments the prompt with it, invokes Gemini models and returns the response. The source lists improved accuracy (decisions grounded in enterprise data) and enhanced user experience (personalized, contextually relevant information) as the benefits. Audience: ABAP developers, SAP solution architects and cloud architects familiar with Vector Search terminology and RAG.

## Signature / Usage

### Components

| Number | Component | Details |
| --- | --- | --- |
| 1 | Serving subsystem | Retrieves relevant information from data sources, augments it with a prompt, interacts with the generative AI models and delivers the final response to the user |
| 2 | ABAP SDK for Google Cloud | Handles communication between the serving subsystem and Google Cloud services |
| 3 | SAP function module | For a small dataset that resides in SAP: `SELECT` queries, BAPI calls, or SAP function calling with Gemini |
| 4 | Vector Search products | For large enterprise data and minimal latency: semantic search on embeddings in a vector database such as Cloud Storage, Agent Platform Feature Store or BigQuery |
| 5 | Agent Platform Gemini models | Generate responses grounded in enterprise data |

### Subcomponents

- Information retrieval: with Vector Search, which the source recommends when enterprise data (structured or unstructured) is large and you want minimal latency (text and multimodal search on billions of records within milliseconds; the data must first be ingested as embeddings, see the data ingestion subsystem page); or without Vector Search, for a small dataset in SAP, with `SELECT` queries, `SAP BAPI` calls or SAP function calling with Gemini to augment the model's context.
- Information augmentation: enrich prompts with relevant information from SAP by appending or concatenating the retrieved data to the input prompt, optionally with a prefix or suffix that marks it as additional context.
- Response generation: invoke a Gemini model with the augmented prompt through the generative model invoker component of the Agent Platform SDK for ABAP.

### Use case: warehouse stock

Warehouse employees of a company that manufactures and ships home furniture, decor and accessories ask natural language questions through an SAP web application, for example the current inventory count of a material. Answers must be grounded in the SAP systems (the single source of truth). Typical questions: Is a material in stock, how many units are available, what should the manufacturing target be to fulfill the next inbound order.

Stock is linked to a unique material ID per product, and the textual descriptions of materials are converted to embeddings in a vector database, each linked to its material ID. To answer "what is the current inventory count for a product": run a vector search with the query to retrieve the material ID, query SAP tables and call a BAPI to get the stock quantity for that material ID, and augment the stock quantity to the model's context. If the vector database is a vector index, the Agent Platform SDK for ABAP can invoke the vector search directly from ABAP.

### Step 1: retrieve the material ID and stock with Vector Search

Replace `SEARCH_KEY`, `EMBEDDINGS_MODEL_KEY` and `<SAP_PLANT_ID>` (the SAP plant ID, as the source writes it).

Parameter name conflict: this sample instantiates `/goog/cl_vector_search` with `iv_search_key`, while the Vector Search guide (category abap-sdk-vertex-ai-search, page vector-search-query) instantiates the same class with `iv_search_name` (both the on-premises or any cloud edition v1.15 and the SAP BTP edition v1.1 guide). No source settles which name the constructor takes; if `iv_search_key` does not compile in your system, use `iv_search_name`.

Adapted (not in the official docs): the source continues to the answer generation when no unit of measure is found in `MARM` or `BAPI_MATERIAL_AVAILABILITY` returns an error; here both paths end the program with `EXIT` (as the source does after a failed search), so the model only answers with a stock value read from SAP.

```abap
DATA:
lv_prompt              TYPE string,
lv_available_quantity  TYPE mng01,
ls_return              TYPE bapireturn,
lv_available_inventory TYPE string,
lt_wmdvsx              TYPE STANDARD TABLE OF bapiwmdvs,
lt_wmdvex              TYPE STANDARD TABLE OF bapiwmdve.

lv_prompt = 'What is the current inventory count for Cymbal Emerald Flower Vase'.

* Get material id based on the prompt through vector search
TRY.
  DATA(lo_vector_index) = NEW /goog/cl_vector_search( iv_search_key = 'SEARCH_KEY' ).
  DATA(ls_material) = lo_vector_index->find_neighbors_by_string(
                                          iv_search_string        = lv_prompt
                                          iv_embeddings_model_key = 'EMBEDDINGS_MODEL_KEY'
                                      )->get_nearest_neighbor( ).
CATCH /goog/cx_sdk INTO DATA(lo_cx_sdk).
  cl_demo_output=>display( 'Search not successful.' && lo_cx_sdk->get_text( ) ).
  EXIT.

ENDTRY.

DATA(lv_material_id) = ls_material-datapoint_id.

* Get base unit of measure for the material
SELECT SINGLE meinh
FROM marm
INTO @DATA(lv_meinh)
WHERE matnr = @lv_material_id.
IF sy-subrc = 0.
* Get available stock for the material
CALL FUNCTION 'BAPI_MATERIAL_AVAILABILITY'
  EXPORTING
    plant      = <SAP_PLANT_ID>
    material   = CONV matnr18( lv_material_id )
    unit       = lv_meinh
  IMPORTING
    av_qty_plt = lv_available_quantity
    return     = ls_return
  TABLES
    wmdvsx     = lt_wmdvsx
    wmdvex     = lt_wmdvex.
IF ls_return-type = 'S' OR
    ls_return-type IS INITIAL.
* Prepare available stock value in base unit of measure
  lv_available_inventory = |{ 'Avaiblable Stock = ' } | &&
                              lv_available_quantity && | { lv_meinh }|.
ELSE.
  cl_demo_output=>display( 'Material availability lookup not successful:' && ls_return-message ).
  EXIT.
ENDIF.
ELSE.
  cl_demo_output=>display( 'Base unit of measure not found for the material.' ).
  EXIT.
ENDIF.
```

### Step 2: augment the prompt

Concatenate the available stock for the material to the prompt with the prefix "Available stock" (the sample code uses the text `Additional Context`).

```abap
* Augment retrieved data to the input prompt
lv_prompt = lv_prompt && 'Additional Context' && lv_available_inventory.
```

### Step 3: invoke the Gemini model

Use the generative model invoker of the Agent Platform SDK for ABAP. Replace `MODEL_KEY`.

Warning: the first statement in the `TRY` block below repeats the concatenation of step 2. If you run step 2 and this sample in sequence, `'Additional Context'` and the stock text are appended to `lv_prompt` twice. Run only one of the two concatenations (for example, delete the first line inside `TRY` here, or skip step 2).

Adapted (not in the official docs): the source declares `DATA(lo_cx_sdk)` again in this `CATCH`, which is a duplicate declaration when the steps run in one program after step 1; the existing variable is reused.

```abap
TRY.
  lv_prompt = lv_prompt && 'Additional Context' && lv_available_inventory.
  DATA(lo_model_key) = NEW /goog/cl_generative_model( iv_model_key = 'MODEL_KEY' ).
   DATA(lv_model_response) = lo_model_key->generate_content( lv_prompt
                                          )->get_text( ).
  IF lv_model_response IS NOT INITIAL.
      cl_demo_output=>display( lv_model_response ).

  ENDIF.
CATCH /goog/cx_sdk INTO lo_cx_sdk.
  cl_demo_output=>display( lo_cx_sdk->get_text( ) ).

ENDTRY.
```

## Options / Props

### Design considerations

| Area | Guidance |
| --- | --- |
| Security, privacy, compliance | Shared responsibility (see Gemini Enterprise Agent Platform shared responsibility); Google Cloud's data privacy commitment is in the Privacy Resource Center |
| Cost optimization (Vector Search) | Choose lower shard sizes and lower-dimensional embeddings for the indexes, which lets you deploy them on a smaller compute machine |
| Performance optimization (Vector Search) | Choose higher shard sizes when creating the index and high performance compute machines when deploying it; generate embeddings of enterprise data in higher dimensions to increase relevance; machines and higher dimensions are cost intensive |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/architectures/abap-sdk/serving-subsystem-sap (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Edition: the page targets the on-premises or any cloud edition of ABAP SDK for Google Cloud; the Agent Platform SDK for ABAP is embedded in the latest version of the SDK.
- The ABAP samples are indented code blocks inside numbered steps in the source (not fenced); they are fenced here with the 7-space indent removed. The alternative step 1 sample (retrieve the material ID with a `SELECT` on `MAKT` with a range on `MAKT-MAKTX` when the dataset is small and in SAP, then the same `BAPI_MATERIAL_AVAILABILITY` call) is omitted.
- Source inconsistency: the text says to prefix the stock with "Available stock", while the sample code concatenates `'Additional Context'`; the step 3 sample repeats the same concatenation of step 2, so running both appends the context twice. Both are kept as written.
- Source inconsistency: `iv_search_key` (this page) vs `iv_search_name` (the Vector Search guide, vector-search-query page of abap-sdk-vertex-ai-search, twins `use-vector-search` for both editions). Both are kept as the sources write them.
- The sample `lv_available_inventory` text is spelled `Avaiblable Stock = ` in the source and the placeholder `<SAP_PLANT_ID>` is written in ABAP source; both are kept verbatim.
- Boundaries: Vector Search, Feature Store and Gemini models are covered by the gcp-agent-platform skill; BigQuery by gcp-bigquery; Cloud Storage by gcp-storage.
- Adapted from the official docs: the step 3 sample catches into the `lo_cx_sdk` declared in step 1 (`CATCH /goog/cx_sdk INTO lo_cx_sdk`) instead of declaring `DATA(lo_cx_sdk)` a second time.
- The source also shows a diagram, which is omitted.
- Corrected from the official docs: in the stock lookup the source only displays a message when `BAPI_MATERIAL_AVAILABILITY` fails and has no `ELSE` for a missing `MARM` entry, so an empty stock text would still be added to the prompt; the sample above ends with `EXIT` on both paths.

## Related

- [data-ingestion-subsystem-sap.md](./data-ingestion-subsystem-sap.md)
- [vector-search-for-intelligent-sap-applications.md](./vector-search-for-intelligent-sap-applications.md)
- [gemini-powered-business-rule-engine.md](./gemini-powered-business-rule-engine.md)
