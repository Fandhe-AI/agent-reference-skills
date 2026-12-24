---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/vertex-ai-sdk-overview
---

# Agent Platform SDK for ABAP: overview and generative AI capabilities

The Agent Platform SDK for ABAP (formerly Vertex AI SDK for ABAP) lets ABAP programs call the Gemini Enterprise Agent Platform with ready-to-use ABAP classes and AI-centric data types, without custom API integration logic. It is built on the ABAP SDK for Google Cloud and ships with both the on-premises or any cloud edition (v1.16) and the SAP BTP edition (v1.1).

## Signature / Usage

Every Agent Platform feature is entered through a client key configured for authentication, and the generation parameters are configured once per model key. Instantiating an invoker class with a client key looks like this (this snippet is the Gemini API class `/GOOG/CL_GENERATIVELANG_V1BETA` used in quick prototyping):

```abap
    TRY.
            DATA(lo_llm_invoker) = NEW /goog/cl_generativelang_v1beta( iv_key_name = lv_client_key ).
        CATCH /goog/cx_sdk INTO lo_cx_sdk.
            lv_err_msg = lo_cx_sdk->get_text( ).
out->write( |Exception occurred, reason: { lv_err_msg }| ).
    ENDTRY.
```

### Why use the SDK

- Use ABAP classes and methods to call the Agent Platform APIs.
- Use AI-centric ABAP types for the input and output parameters of the methods.
- Receive responses in an ABAP-friendly format that you can use in SAP business logic.
- Configure the Agent Platform parameters once against a client key and large language model (LLM), and reuse them for subsequent API calls.

### Get started

| Edition | Start with |
| --- | --- |
| SAP BTP edition | Quick prototyping with Gemini; Generative AI on Agent Platform for SAP (the capability list below) |
| On-premises or any cloud edition | Quick prototyping with Gemini; Generative AI demos for SAP; Generative AI on Agent Platform for SAP |

## Options / Props

### Supported models and services

| Edition | Supported models and services |
| --- | --- |
| On-premises or any cloud edition (v1.16) | Gemini models, Embeddings, Vector Search, Feature Store; Anthropic Claude models (offered on Agent Platform as Model as a Service (MaaS)); Gemma models |
| SAP BTP edition (v1.1) | Gemini models, Embeddings, Vector Search, Feature Store |

### Capabilities by edition

| Capability | On-premises or any cloud edition v1.16 | SAP BTP edition v1.1 |
| --- | --- | --- |
| Invoke the Gemini models (text, image, video, audio, documents) | Yes | Yes |
| Invoke the Gemma models (text, image, video, audio, documents) | Yes | Not listed |
| Invoke the Anthropic Claude models (text, image, documents) | Yes | Not listed |
| Generate embeddings (search, classification, clustering, outlier detection) | Yes | Yes |
| Use Agent Platform Vector Search | Yes | Yes |
| Use Agent Platform Feature Store (sync online store with BigQuery feature data, serve features, search an online store by entity or embedding) | Yes | Yes |
| SAP function calling | "Use SAP function calling with Agent Platform hosted models" (the overview names Gemini and Claude; the function calling guide also covers Gemma, without chaining) | "Use SAP function calling with Gemini" |

### Pricing

| Item | Statement in the source |
| --- | --- |
| SDK | Offered at no cost |
| Your charges | Google Cloud services you use, such as the Gemini API or the Agent Platform API |
| Quick prototyping | Uses the Gemini API through Google AI Studio, which has free and paid tiers; the free tier is not available in all regions |
| Agent Platform | Pay-as-you-go, charged on consumed resources |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/vertex-ai-sdk-overview (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/vertex-ai-for-sap-overview (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/vertex-ai-sdk/vertex-ai-for-sap-overview (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Merged page: the SDK overview and the two edition-specific "Generative AI on Agent Platform for SAP" pages (on-premises v1.16 and SAP BTP v1.1) are one page here.
- Snippet taken from https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/vertex-ai-sdk/quick-prototyping-with-gemini (lines 220-225 of the sample class; the overview twins have no code).
- Names: the overview says "Agent Platform SDK for ABAP" (formerly "Vertex AI SDK for ABAP"). The SAP BTP Fiori apps and the quick-prototyping demo text still say "Vertex AI SDK" and the on-premises IMG nodes say "Agent Platform SDK"; names are copied as the twins write them.
- Capability details are in other categories of this skill: abap-sdk-vertex-ai-models (Gemini, Claude, Gemma, function calling) at https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/invoke-gemini-models and abap-sdk-vertex-ai-search (embeddings, Feature Store, Vector Search) at https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/generate-embeddings (SAP BTP: https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/vertex-ai-sdk/invoke-gemini-models).
- Community resources named in the source (no Google Cloud support for the Genie for SAP sample; "for reference only and isn't intended for direct use in a production environment"): RAG handbook https://github.com/google-cloud-abap/demo-hpro/tree/main, Genie for SAP https://github.com/google/genie-for-sap-abap-ai-assistant-sample/tree/main (issues: https://github.com/google/genie-for-sap-abap-ai-assistant-sample/issues), video https://www.youtube.com/watch?v=QkL4wrvnmyI, forum https://discuss.google.dev/tags/c/google-cloud/14/abap-sdk.
- Pricing links: Gemini API regions https://ai.google.dev/gemini-api/docs/available-regions, use restrictions https://ai.google.dev/gemini-api/terms#use-restrictions, rate limits https://ai.google.dev/pricing, Agent Platform https://docs.cloud.google.com/vertex-ai/generative-ai/pricing, Claude partner models https://docs.cloud.google.com/vertex-ai/generative-ai/pricing#partner-models-on-agent-platform, differences https://docs.cloud.google.com/vertex-ai/generative-ai/docs/migrate/migrate-google-ai#google-ai.
- Agent Platform itself (models, prompts, responsible AI) is covered by the gcp-agent-platform skill.
- The ABAP SDK class reference is not collected; these twins do not link a reference index.

## Related

- [install-configure-on-premises-or-any-cloud.md](./install-configure-on-premises-or-any-cloud.md)
- [install-configure-btp.md](./install-configure-btp.md)
- [vertex-ai-sdk-quick-prototyping.md](./vertex-ai-sdk-quick-prototyping.md)
- [vertex-ai-sdk-demos.md](./vertex-ai-sdk-demos.md)
- [quickstart-call-vertex-ai-agent.md](./quickstart-call-vertex-ai-agent.md)
