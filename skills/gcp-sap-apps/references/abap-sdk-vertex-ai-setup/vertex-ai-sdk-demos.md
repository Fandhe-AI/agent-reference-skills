---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/demos/demos-overview
---

# Generative AI demo programs for SAP (Agent Platform SDK for ABAP)

The Agent Platform SDK for ABAP ships demo programs that let you practice with Google's generative AI services and reuse their code as a starting point. The demos are available only with the on-premises or any cloud edition of ABAP SDK for Google Cloud (v1.15); they are not available with the SAP BTP edition. This page covers the demo overview and the four demos: generate text content, generate multimodal content, generate text embeddings and generate multimodal embeddings. Vector Search and Agent Platform Feature Store demos also exist within the SDK.

## Signature / Usage

### Before you run a demo

Complete the prerequisites (see install-configure-on-premises-or-any-cloud.md):

- Enable the Agent Platform API in your Google Cloud project.
- Set up authentication to access the Agent Platform API.
- Configure the model generation parameters. For the embeddings demos only **Client Key**, **Model Key**, **Model ID**, **Google Cloud Region Location** and **Publisher** are required.

### Open a demo

For every demo: in SAP GUI execute transaction `/GOOG/SDK_IMG` (alternatively `SPRO`, then **SAP Reference IMG**) and go to **ABAP SDK for Google Cloud > Demos**. Then enter the **Client key** and the **Model key** (the model key configured in the model generation parameters) and run the program; the **Response from LLM** area shows the result.

| Demo | Open | Select | Fields to fill |
| --- | --- | --- | --- |
| Generate text content | **Agent Platform SDK: Demo: Invoke Text and Multimodal Gemini Models** | **Generate text content** | **Enter system instructions**, **Enter prompt** |
| Generate multimodal content | **Agent Platform SDK: Demo: Invoke Text and Multimodal Gemini Models** | **Generate multimodal content** | **MIME Type**, **GCS URI of file** or **Upload media**, **Enter system instructions**, **Enter prompt** |
| Generate text embeddings | **Demo: Invoke multimodal Embedding models** | **Generate text embeddings** | **Dimensions**, **Enter text** |
| Generate multimodal embeddings | **Demo: Invoke multimodal Embedding models** | **Generate multimodal embeddings** | **Dimensions**, **GCS URI of image** or **Upload image**, **GCS URI of video**, **Enter text** |

The demo twins show no code, and the demo programs' own source is not published in them. The excerpt below is not the demos' code: it is an unrelated example from the SAP BTP edition quick prototyping sample (Generative Language API class `/goog/cl_generativelang_v1beta`, not the Agent Platform model classes the demos use). It is an excerpt of `ZCL_INVOKE_LLM`, so `lo_llm_invoker`, `lv_model_id`, `ls_input`, `ls_raw`, `ls_output`, `lo_cx_sdk`, `lv_err_msg` and `out` are declared earlier in that class and are undeclared here:

```abap
    TRY.
            lo_llm_invoker->generate_content_models( EXPORTING iv_p_models_id = lv_model_id
                                                                                                                    is_input       = ls_input
                                                                                                IMPORTING es_raw         = ls_raw
                                                                                                                    es_output      = ls_output
                                                                                                                    ev_ret_code    = DATA(lv_ret_code)
                                                                                                                    ev_err_text    = DATA(lv_err_text)
                                                                                                                    es_err_resp    = DATA(ls_err_resp) ).
        CATCH /goog/cx_sdk INTO lo_cx_sdk.
            lv_err_msg = lo_cx_sdk->get_text( ).
            out->write( |Exception occurred, reason: { lv_err_msg }| ).
            RETURN.
    ENDTRY.
```

## Options / Props

### Demo field details

| Field | Demo | Description |
| --- | --- | --- |
| MIME Type | Generate multimodal content | IANA standard MIME type of the source data; default `application/pdf` |
| GCS URI of file | Generate multimodal content | Adds an image or other media from a Cloud Storage bucket |
| Upload media | Generate multimodal content | Adds an image or other media uploaded from your local system (use either the Cloud Storage URI or an upload) |
| Dimensions | Generate text embeddings | Number of dimensions of the output embeddings, such as `768` |
| Dimensions | Generate multimodal embeddings | Number of dimensions of the output embeddings, such as `1408`; available dimensions are `128`, `256`, `512` and `1408` |
| GCS URI of image | Generate multimodal embeddings | Image stored in a Cloud Storage bucket |
| Upload image | Generate multimodal embeddings | Image uploaded from your local system (use either the Cloud Storage URI or an upload) |
| GCS URI of video | Generate multimodal embeddings | Video stored in a Cloud Storage bucket |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/demos/demos-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/demos/generate-text-content (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/demos/generate-multimodal-content (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/demos/generate-text-embeddings (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/demos/generate-multimodal-embeddings (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Merged page: five demo twins with no code of their own are one page here. The BTP URLs listed in the twins' edition switcher (for example https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/vertex-ai-sdk/demos/demos-overview) carry the same note that demo programs are not available with the SAP BTP edition.
- Snippet taken from https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/vertex-ai-sdk/quick-prototyping-with-gemini (lines 226-238 of the `ZCL_INVOKE_LLM` sample class; it is the SAP BTP Gemini API sample, shown only as an unrelated example of a Gemini call from ABAP; the twins do not say the demos wrap it).
- The demo pages link their prerequisites to the edition-less path `https://docs.cloud.google.com/sap/docs/abap-sdk/vertex-ai-sdk/latest/install-configure-vertex-ai-sdk-abap`; on this page they point to install-configure-on-premises-or-any-cloud.md. The embeddings demos also name the output area **Response from LLM**, as written in the source.
- The demos call Agent Platform and bill like any other call (Gemini on Agent Platform and embeddings are pay-as-you-go; see vertex-ai-sdk-overview.md). Agent Platform itself is covered by the gcp-agent-platform skill.
- Model invocation methods and parameters are in the abap-sdk-vertex-ai-models category (https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/invoke-gemini-models); embeddings, Vector Search and Feature Store are in abap-sdk-vertex-ai-search (https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/generate-embeddings).

## Related

- [vertex-ai-sdk-overview.md](./vertex-ai-sdk-overview.md)
- [install-configure-on-premises-or-any-cloud.md](./install-configure-on-premises-or-any-cloud.md)
- [vertex-ai-sdk-quick-prototyping.md](./vertex-ai-sdk-quick-prototyping.md)
