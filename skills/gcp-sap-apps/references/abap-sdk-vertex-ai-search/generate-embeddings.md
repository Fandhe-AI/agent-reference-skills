---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/generate-embeddings
---

# Generate text, image and video embeddings (Agent Platform SDK for ABAP)

The Agent Platform SDK for ABAP (on-premises or any cloud edition v1.15; SAP BTP edition v1.1) invokes Agent Platform embedding models from ABAP application logic through the class `/GOOG/CL_EMBEDDINGS_MODEL`. Embeddings are numerical vectors that capture how text, images or videos are related. Common text-embedding use cases listed by the source: semantic search, classification, clustering, outlier detection and conversational interfaces. The same text and code apply to both editions.

## Signature / Usage

### Instantiate the multimodal embeddings class

Pass the model key configured in the model generation parameters.

```abap
DATA(lo_embeddings_model) = NEW /goog/cl_embeddings_model( iv_model_key = 'MODEL_KEY' ).
```

### Generate text embeddings

`GEN_TEXT_EMBEDDINGS` of `/GOOG/CL_EMBEDDINGS_MODEL`; the output dimension is optional.

```abap
DATA(ls_addln_params) = VALUE /goog/cl_embeddings_model=>ty_addln_params(
                                output_dimensionality = 'DIMENSION' ).
DATA(lt_embeddings) = lo_embeddings_model->gen_text_embeddings(
                                             iv_content      = 'INPUT_TEXT'
                                             is_addln_params = ls_addln_params
                                        )->get_vector( ).
```

To capture enterprise-specific schematic information in the generated embeddings file along with the embeddings, use the template `/GOOG/CL_EMBEDDINGS_MODEL=>TY_EMBEDDINGS_TEMPLATE` with `GEN_TEXT_EMBEDDINGS_BY_STRUCT`.

```abap
DATA(ls_embedding_template) = VALUE /goog/cl_embeddings_model=>ty_embeddings_template(
                                      id      = ENTITY_ID
                                      content = INPUT_TEXT
                                      source  = SOURCE_MODULE ).
DATA(ls_addln_params) = VALUE /goog/cl_embeddings_model=>ty_addln_params(
                          output_dimensionality = 'DIMENSION' ).
DATA(lt_embeddings) = lo_embeddings_model->gen_text_embeddings_by_struct(
                                             is_input        = ls_embedding_template
                                             is_addln_params = ls_addln_params
                                        )->get_vector_by_struct( ).
```

### Generate image embeddings

`GEN_IMAGE_EMBEDDINGS` accepts either the raw data of an image or the Cloud Storage URI of an image file, with optional contextual text.

```abap
DATA(ls_image) = VALUE /goog/cl_embeddings_model=>ty_image( gcs_uri = 'IMAGE_URI' ).
DATA(lt_embeddings) = lo_embeddings_model->gen_image_embeddings( iv_image           = ls_image
                                                                 iv_contextual_text = 'CONTEXTUAL_TEXT'
                                        )->get_vector( ).
```

With the template, use `GEN_IMAGE_EMBEDDINGS_BY_STRUCT`.

```abap
DATA(ls_image) = VALUE /goog/cl_embeddings_model=>ty_image( gcs_uri = 'IMAGE_URI' ).
DATA(ls_embedding_template) = VALUE /goog/cl_embeddings_model=>ty_embeddings_template(
                                      id      = ENTITY_ID
                                      content = INPUT_TEXT
                                      source  = SOURCE_MODULE ).
DATA(lt_embeddings) = lo_embeddings_model->gen_image_embeddings_by_struct(
                                             iv_image = ls_image
                                             is_input = ls_embedding_template
                                        )->get_vector_by_struct( ).
```

To retrieve embeddings for a contextual text (available only for single image embedding creation):

```abap
DATA(lt_context_embeddings) = lo_embeddings_model->get_context_text_vector( ).
```

### Generate video embeddings

Pass the Cloud Storage URI of a video file along with optional start and end offset time in seconds, optional contextual text and optional dimension.

```abap
DATA(ls_video) = VALUE /goog/cl_embeddings_model=>ty_video( gcs_uri = 'VIDEO_URI' ).
DATA(lt_embeddings) = lo_embeddings_model->gen_video_embeddings( iv_video           = ls_video
                                                                 iv_contextual_text = 'CONTEXTUAL_TEXT'
                                                                 iv_dimension       = 'DIMENSION'
                                        )->get_vector( ).
```

To retrieve the embedding for contextual text (available only for single video embedding creation):

```abap
DATA(lt_context_embeddings) = lo_embeddings_model->get_context_text_vector( ).
```

### Collect all generated embeddings

`COLLECT` combined with `GEN_TEXT_EMBEDDINGS_BY_STRUCT` and `GEN_IMAGE_EMBEDDINGS_BY_STRUCT` collects embeddings for an array of items (`text/image`) into an internal table of type `/GOOG/CL_EMBEDDINGS_MODEL=>TY_T_EMBEDDINGS_TEMPLATE`. `GET_VECTOR_BY_TABLE` returns the final table.

```abap
LOOP AT ....
lo_embeddings_model->gen_text_embeddings_by_struct( is_input        = ls_embedding_template
                                                    is_addln_params = ls_addln_params
                  )->collect( ).

ENDLOOP.

DATA(lt_embeddings) = lo_embeddings_model->get_vector_by_table( ).
```

## Options / Props

### Prerequisites

| Item | Requirement |
| --- | --- |
| Agent Platform API | Enabled in the Google Cloud project |
| SDK | Agent Platform SDK for ABAP installed in the SAP environment |
| Authentication | Set up to access the Agent Platform API |
| Model generation parameters | Configured. For generating embeddings only these are required: Model Key, Model ID, Google Cloud Key Name, Google Cloud Region Location ID and Publisher ID of the LLM |

### Placeholders

| Placeholder | Description |
| --- | --- |
| `MODEL_KEY` | Model key name configured in the model generation parameters |
| `INPUT_TEXT` | The input text to generate embeddings for |
| `DIMENSION` (text) | Optional. Dimensionality of the output embeddings. The default dimension is `768` |
| `DIMENSION` (video) | Optional. The available dimensions are `128`, `256`, `512`, and `1408` (default) |
| `ENTITY_ID` | Entity ID for the embeddings record |
| `SOURCE_MODULE` | Source module of the embeddings content |
| `IMAGE_URI` | Cloud Storage URI of the target image |
| `VIDEO_URI` | Cloud Storage URI of the target video |
| `CONTEXTUAL_TEXT` | Optional. Additional context and meaning to the content of an image or video for the embeddings model |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/generate-embeddings (on-premises or any cloud edition v1.15) and https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/vertex-ai-sdk/generate-embeddings (SAP BTP edition v1.1); retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0.
- Edition differences: none in text or code; only the links to the install and configure guide point to each edition's own copy.
- The source says the video method is `GET_VIDEO_EMBEDDINGS` while its sample calls `gen_video_embeddings`. Source inconsistency left verbatim.
- For video, "the `GET_VECTOR` method returns the embeddings only for the first segment of the video."
- `LOOP AT ....` is the source's own elision and is kept verbatim.
- Install, authentication and model generation parameters are covered by the category abap-sdk-vertex-ai-setup (https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/install-configure-vertex-ai-sdk-abap); model invocation by abap-sdk-vertex-ai-models. Embedding models and Agent Platform themselves are covered by the gcp-agent-platform skill.
- The class reference is not collected: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/reference/overview (BTP: https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/reference/overview).

## Related

- [generate-embeddings-send-to-datastores.md](./generate-embeddings-send-to-datastores.md)
- [vector-search-index-create-and-deploy.md](./vector-search-index-create-and-deploy.md)
- [feature-store-instantiate-and-sync.md](./feature-store-instantiate-and-sync.md)
