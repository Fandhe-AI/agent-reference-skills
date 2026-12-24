---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-ai-ml-sdk/overview
---

# BigQuery AI and ML SDK for ABAP: overview, installation and configuration

The BigQuery AI and ML SDK for ABAP streamlines the integration of AI and ML capabilities on BigQuery from ABAP applications and ABAP based AI Agents. It is built on top of the ABAP SDK for Google Cloud and is available only with the on-premises or any cloud edition of ABAP SDK for Google Cloud (this page covers on-premises or any cloud edition v1.16; the SDK is not available in the SAP BTP edition).

## Signature / Usage

The SDK provides dedicated toolsets to use the following capabilities from your ABAP environment:

- Use Gemini to analyze your enterprise data in BigQuery.
- Generate and manage embeddings for enterprise data in BigQuery to make BigQuery as your low-cost vector database.
- Perform vector search on your enterprise data in BigQuery for similarity search or to RAG your model.

User flow with the SDK:

1. The user invokes an ABAP AI application or an AI agent with an input prompt.
2. The AI agent uses the BigQuery AI and ML SDK for ABAP to use the AI and ML capabilities on source data in BigQuery.
3. The SDK generates Gemini-driven insight on enterprise data stored in BigQuery, delivers ML model-driven predictions on enterprise data stored in BigQuery, generates and manages embeddings in BigQuery, and performs vector similarity search in BigQuery.
4. The SDK responds to the AI agent with the AI and ML insights based on the invoked BigQuery module and the user prompt.

Every module is entered through a client key configured for authentication. Example of instantiating the Gemini invoker class:

```abap
TRY.
    DATA(lo_bq_generative_model) = NEW /goog/cl_bq_generative_model( iv_key = 'CLIENT_KEY' ).
CATCH /goog/cx_sdk INTO DATA(lo_cx_sdk).
    cl_demo_output=>display( lo_cx_sdk->get_text( ) ).

ENDTRY.
```

### Installation

This applies to an SAP host system on Compute Engine, any cloud virtual machines, RISE with S/4HANA Cloud Private edition, or on-premise instances.

When you install the latest version of the on-premises or any cloud edition of ABAP SDK for Google Cloud, the BigQuery AI and ML SDK for ABAP is installed for you. If you are using version 1.9 or earlier of the on-premises or any cloud edition, update your SDK to the latest version to get the BigQuery AI and ML SDK for ABAP. Before you update to version 1.16 or later, remove any `cl_http_utility=>escape_url` calls on SDK path or query parameters (the SDK now encodes them, and double encoding causes HTTP 400 or 404 errors). If you use RFC destinations, also grant `S_RFC_ADM` with `ACTVT = 03` on each configured RFC destination to the dialog and background users who call Google Cloud APIs.

### Enable Google Cloud APIs

| API | Why |
| --- | --- |
| BigQuery Connection API (`bigqueryconnection.googleapis.com`) | Create remote connections in BigQuery for Gemini and embeddings models |
| Agent Platform API (`aiplatform.googleapis.com`) | Invoke Gemini and Agent Platform embeddings models; enable it before you register BigQuery ML models with the Model Registry |

### Authentication

The SDK uses the same authentication method that you set up for accessing Google Cloud APIs in the on-premises or any cloud edition of ABAP SDK for Google Cloud. Ensure that the dedicated service account for API access that you configured for authentication has access to the BigQuery and Agent Platform resources.

## Options / Props

### Modules

| Module | Purpose | Page |
| --- | --- | --- |
| Store and manage enterprise queries | Store, manage, and share frequently used enterprise queries centrally within BigQuery | [store-manage-enterprise-queries.md](./store-manage-enterprise-queries.md) |
| Get Gemini insights on BigQuery data | Use Gemini to analyze your enterprise data stored in BigQuery | [get-gemini-insights.md](./get-gemini-insights.md) |
| Generate and manage embeddings | Generate and manage embeddings for your enterprise data stored in BigQuery | [generate-manage-embeddings.md](./generate-manage-embeddings.md) |
| Perform vector similarity search | Perform vector similarity search on your enterprise data stored in BigQuery | [perform-vector-search.md](./perform-vector-search.md) |

### Pricing and regions

| Item | Value |
| --- | --- |
| SDK cost | Offered at no cost |
| Charged to you | Compute resources used to train models and to run queries against models |
| Queries against models | Always run in BigQuery and use BigQuery compute pricing; queries against remote models also incur Agent Platform charges because remote models call Agent Platform models |
| Storage | Storage used by trained models is charged at BigQuery storage pricing |
| Supported regions | BigQuery ML is supported in the same regions as BigQuery |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-ai-ml-sdk/overview (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-ai-ml-sdk/install-configure-bq-ai-ml-sdk-abap (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config (update cautions, v1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/bq-ai-ml-sdk/get-gemini-insights (the overview and installation twins have no code).
- Edition: the SDK is available only with the on-premises or any cloud edition of ABAP SDK for Google Cloud. The corresponding SAP BTP edition URLs redirect to https://docs.cloud.google.com/sap/docs/abap-sdk/btp/feature-not-available.
- Installation, authentication and the ABAP SDK itself: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config and https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication (other categories of this skill).
- Pricing: BigQuery compute pricing https://cloud.google.com/bigquery/pricing#analysis_pricing_models, storage https://cloud.google.com/bigquery/pricing#storage, BigQuery ML https://cloud.google.com/bigquery/pricing#bqml.
- Supported regions: BigQuery ML models locations https://docs.cloud.google.com/bigquery/docs/locations#bqml-loc.
- Support: troubleshooting guide https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/troubleshooting; diagnostic information https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/getting-support-diag-info; Cloud Customer Care https://docs.cloud.google.com/sap/docs/getting-support; community https://discuss.google.dev/tags/c/google-cloud/14/abap-sdk.
- The twin names the Agent Platform API and Agent Platform models; BigQuery itself is covered by the gcp-bigquery skill and Agent Platform itself by the gcp-agent-platform skill.

## Related

- [store-manage-enterprise-queries.md](./store-manage-enterprise-queries.md)
- [get-gemini-insights.md](./get-gemini-insights.md)
- [generate-manage-embeddings.md](./generate-manage-embeddings.md)
- [perform-vector-search.md](./perform-vector-search.md)
