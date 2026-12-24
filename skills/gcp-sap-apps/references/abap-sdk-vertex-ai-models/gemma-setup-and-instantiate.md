---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/invoke-gemma-models
---

# Invoke Gemma models: deployment options, RFC destinations, service map and model classes

The Agent Platform SDK for ABAP (on-premises or any cloud edition v1.15) can call Gemma models in three ways: deployed on Agent Platform, deployed on Cloud Run, or accessed directly through the Gemini API. Gemma is a family of lightweight open models from Google (creative text, summarizing, question answering, interpreting images, automating tasks through function calling). This page covers prerequisites, how to find the endpoint values, the RFC destination and service map setup, and how to instantiate the two Gemma classes.

Prerequisites (install guide in category `abap-sdk-vertex-ai-setup`, https://docs.cloud.google.com/sap/docs/abap-sdk/vertex-ai-sdk/latest/install-configure-vertex-ai-sdk-abap):

- Agent Platform API enabled in your Google Cloud project.
- Gemma on Agent Platform: Gemma models deployed in Agent Platform in your project.
- Gemma on Cloud Run: Gemini API and Cloud Run API enabled.
- Gemma with the Gemini API: Gemini API enabled.
- Agent Platform SDK for ABAP installed; authentication set up for the required APIs; model generation parameters for Gemma configured.

## Signature / Usage

### Choose how to run Gemma

| Option | What to do | Values to note |
| --- | --- | --- |
| Agent Platform | Deploy your Gemma model through the Agent Platform Model Garden, then in the Google Cloud console go to Model Garden > Endpoints and select your deployed model's endpoint | Project number, region, endpoint ID (used for `/GOOG/CL_GEMMA_ON_VERTEXAI`) |
| Cloud Run | Deploy your Gemma model to Cloud Run; in the console open Cloud Run, select the service and read the **Service details** page | The service URL |
| Gemini API | No deployment needed; the Gemini API provides hosted access to Gemma models | None |

### Create RFC destinations

If you run Gemma through the Gemini API, you do not need an RFC destination. For an endpoint on Agent Platform or Cloud Run, create one:

1. In SAP GUI, enter transaction `SM59` and create an RFC destination of type `G - HTTP connection to External Server`.
2. Go to the **Logon & Security** tab and activate SSL.

### Configure the service mapping

1. In SAP GUI, execute transaction `/GOOG/SDK_IMG` (or `SPRO`, then **SAP Reference IMG**).
2. Click **ABAP SDK for Google Cloud > Basic Settings > Configure Service Map**.
3. Create new entries in the `/GOOG/SERVIC_MAP` table linking the Google service name to the RFC destination.
4. Go to **ABAP SDK for Google Cloud > Utilities > Validate Authentication Configuration** and validate your configuration.

### Instantiate the Gemma model class

For Gemma models deployed on Agent Platform, use `/GOOG/CL_GEMMA_ON_VERTEXAI` (`VERTEX_ENDPOINT_ID` is the same value that function-calling-sap-function-modules.md calls `AGENT_PLATFORM_ENDPOINT_ID`: the ID of the endpoint where the Gemma model is deployed):

```abap
  TRY.
      DATA(lo_model) = NEW /goog/cl_gemma_on_vertexai(
        iv_model_key   = 'MODEL_KEY'
        iv_project_id  = 'PROJECT_NUMBER'
        iv_location_id = 'REGION'
        iv_endpoint_id = 'VERTEX_ENDPOINT_ID'
      ).
    CATCH /goog/cx_sdk INTO DATA(lo_exception).
      cl_demo_output=>display( lo_exception->get_text( ) ).
      RETURN.
  ENDTRY.
```

For Gemma models accessed through Cloud Run or the Gemini API, use `/GOOG/CL_GEMMA_ON_CLOUDRUN`:

```abap
  TRY.
      DATA(lo_model) = NEW /goog/cl_gemma_on_cloudrun(
        iv_model_key = 'MODEL_KEY'
      ).
    CATCH /goog/cx_sdk INTO DATA(lo_exception).
      cl_demo_output=>display( lo_exception->get_text( ) ).
      RETURN.
  ENDTRY.
```

## Options / Props

### RFC destination fields (`SM59`)

| Field | Gemma on Agent Platform | Gemma on Cloud Run |
| --- | --- | --- |
| RFC Destination | Name of the RFC destination, such as `GOOG_VERTEXAI_GEMMA` | Name of the RFC destination, such as `GOOG_GENLANG_GEMMA` |
| Target Host | Dedicated endpoint in the format `ENDPOINT_ID.REGION-PROJECT_NUMBER.prediction.vertexai.goog` | URL of the Cloud Run service |
| Service No. | The port no., `443` | The port no., `443` |
| Path Prefix | Leave this field blank | Leave this field blank |

### Service map entries (`/GOOG/SERVIC_MAP`)

| Field | Gemma on Agent Platform | Gemma on Cloud Run |
| --- | --- | --- |
| Google Cloud Key Name | Name of the client key, such as `GEMMA_VERTEXTAI` (the client key you create when you set up authentication) | Name of the client key, such as `GEMMA_CLOUDRUN` (the client key you create when you set up authentication) |
| Google Service Name | `aiplatform:v1` | `generativelanguage:v1beta` |
| RFC Destination | Name of the RFC destination, such as `GOOG_VERTEXAI_GEMMA` | Name of the RFC destination, such as `GOOG_GENLANG_GEMMA` |

### Placeholders

| Placeholder | Meaning |
| --- | --- |
| `MODEL_KEY` | Model key name configured in the model generation parameters |
| `PROJECT_NUMBER` | Your Google Cloud project number where the Gemma model is deployed |
| `REGION` | The Google Cloud region where your Agent Platform endpoint is deployed |
| `VERTEX_ENDPOINT_ID` | The ID of the Agent Platform endpoint to which your Gemma model is deployed |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/invoke-gemma-models (on-premises or any cloud edition v1.15; retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Edition: only the on-premises or any cloud edition v1.15 twin is collected. The twin links an SAP BTP edition v1.1 page at https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/vertex-ai-sdk/invoke-gemma-models (not collected). The RFC steps (`SM59`, `/GOOG/SDK_IMG`) are the on-premises or any cloud edition steps; the twin links https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config#create_rfc_destinations for creating RFC destinations.
- Omitted: the Console click-paths for finding the endpoint values and Cloud Run URL are reduced to the table above.
- Boundary: deploying Gemma on Agent Platform (Model Garden) is covered by the gcp-agent-platform skill; Cloud Run services by the gcp-run skill; the Gemini API itself by the google-gemini-api skill.
- Reference links in the twin: Use Gemma open models on Agent Platform https://docs.cloud.google.com/vertex-ai/generative-ai/docs/open-models/use-gemma; Run Gemma 3 on Cloud Run https://docs.cloud.google.com/run/docs/run-gemma-on-cloud-run.
- On-premises or any cloud edition 1.16 and later: dialog and background users who call Google Cloud APIs need authorization object `S_RFC_ADM` with `ACTVT = 03` (display) on each configured RFC destination. Only this point was added from the newer source; the rest of the page is as of its own retrieval date.
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config (RFC destination authorization, v1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0).

## Related

- [gemma-requests-and-responses.md](./gemma-requests-and-responses.md)
- [function-calling-sap-function-modules.md](./function-calling-sap-function-modules.md)
- [gemini-send-requests.md](./gemini-send-requests.md)
