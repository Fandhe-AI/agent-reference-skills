---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/vertex-ai-sdk/install-configure-vertex-ai-sdk-abap
---

# Install and configure the Agent Platform SDK for ABAP (SAP BTP edition v1.1)

This page describes how to install and configure the Agent Platform SDK for ABAP in your SAP BTP, ABAP environment (SAP BTP edition v1.1). Configuration is done in SAP Fiori apps instead of the IMG: the model generation parameters are stored in the table `/GOOG/AI_CONFIG` and the Vector Search parameters in `/GOOG/SEARCHCONF`. Gemma, Claude and Cloud Run are not part of this edition's page.

## Signature / Usage

### Installation and API

- When you install the latest version of the SAP BTP edition of ABAP SDK for Google Cloud, the Agent Platform SDK for ABAP is installed for you.
- Enable the Agent Platform API (`aiplatform.googleapis.com`) in your Google Cloud project.

Adapted (not in the official docs): the gcloud help example's placeholder `my-consumed-service` is replaced with the service name `aiplatform.googleapis.com` named by the source.

```bash
gcloud services enable aiplatform.googleapis.com
```

- Authentication: the SDK uses the authentication you set up for Google Cloud APIs in the SAP BTP edition. Make a note of the client key; you use it in the configuration apps.
- Verify that the SAP Fiori apps for SDK configuration are in your launchpad (they are added while installing the SAP BTP edition; see https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/install-config#add_fiori_apps_to_the_launchpad). Display-only Fiori apps for the maintained parameters are also provided.

### Configure the model generation parameters (`/GOOG/AI_CONFIG`)

1. Access the SAP Fiori launchpad.
2. Go to the space that contains the Fiori apps for SDK configuration (https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/install-config#assign_space_to_the_business_role).
3. Open the **Vertex AI SDK: Configure Model Generation Parameters** app.
4. Click **Create**; in the **Create** dialog enter **Model Key** and click **Continue**.
5. Enter values for the fields that appear (table below) and click **Create** to save.

For embeddings models populate only **Model Key**, **Model ID**, **Google Cloud Key Name**, **Google Cloud Region Location ID** and **Publisher ID of the LLM**; leave all other fields blank.

### Configure the Vector Search parameters (`/GOOG/SEARCHCONF`)

1. Access the SAP Fiori launchpad and go to the space that contains the Fiori apps for SDK configuration.
2. Open the **Vertex AI SDK: Vector Search Configuration** app.
3. Click **Create**; in the **Create** dialog enter a value in the **Model Key** field and click **Continue**.
4. Enter values for the fields that appear (table below) and click **Create** to save.

## Options / Props

### IAM roles for the client key's service account

| Use | Role |
| --- | --- |
| Agent Platform resources | Agent Platform User (`roles/aiplatform.user`); grant specific Agent Platform IAM permissions instead if you must create, modify or deploy artifacts |
| Agent Platform Feature Store | Agent Platform Feature Store Admin (`roles/aiplatform.featurestoreAdmin`) and Agent Platform Feature Store Data Viewer (`roles/aiplatform.featurestoreDataViewer`) |

### `/GOOG/AI_CONFIG` fields

| Field | Data type | Description |
| --- | --- | --- |
| Model Key | String | Unique name of the model configuration, such as `Gemini`; used when instantiating the generative model class or the embeddings class |
| Model ID | String | Model ID of the LLM; Gemini and embedding model IDs: Model versions and lifecycle (https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/model-versions) |
| Google Cloud Key Name | String | The client key configured during authentication setup |
| Google Cloud Region Location ID | String | Location ID of the region where the Agent Platform features are available; typically the region closest to you or your users |
| Publisher ID of the LLM | String | Optional. Publisher of the LLM, such as `google` |
| Response MIME type | String | Optional. `text/plain` (default) or `application/json`; the model must be prompted to output the matching response type, otherwise the behavior is undefined |
| Randomness temperature | String | Optional. Range [0.0, 1.0] |
| Top-K Sampling | Float | Optional. Range [1, 40] |
| Top-P Sampling | Float | Optional. Range [0.0, 1.0] |
| Maximum number of output tokens per msg | Integer | Optional. A token is approximately four characters; 100 tokens correspond to roughly 60-80 words |
| Positive Penalties | Float | Optional. Range [-2.0, 2.0] |
| Frequency Penalties | Float | Optional. Range [-2.0, 2.0] |

If you do not provide a value for an optional parameter, the SDK uses the default of the model version configured in `Model ID`.

### `/GOOG/SEARCHCONF` fields (Vector Search)

| Field | Data type | Description |
| --- | --- | --- |
| Search Key | String | Unique name of the search configuration |
| Google Cloud Key Name | String | The client key configured during authentication setup |
| Google Cloud Region Location ID | String | Location ID of the region where the Agent Platform features are available |
| Deployment ID of Vector Index | String | Deployment ID assigned when you deploy an index to an endpoint |
| Vector Index Endpoint ID | String | ID of the index endpoint to which the index is deployed |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/vertex-ai-sdk/install-configure-vertex-ai-sdk-abap (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/services/enable (gcloud 593.0.0 help, first EXAMPLES block; the install twin has no code). Adapted: the placeholder `my-consumed-service` is replaced with `aiplatform.googleapis.com`, the service name in the twin's API library link.
- Edition: SAP BTP edition v1.1. The on-premises or any cloud edition v1.15 (IMG / SPRO configuration, Gemma, Claude, Cloud Run) is in install-configure-on-premises-or-any-cloud.md.
- Edition difference: in this edition **Publisher ID of the LLM** is marked "Optional"; in the on-premises edition it is not marked optional.
- Source inconsistency: step 3 of the Vector Search procedure says to enter a value in the **Model Key** field in the **Create** dialog, while the fields table lists **Search Key**.
- Source inconsistency: the Fiori app names say "Vertex AI SDK" while the page text says "Agent Platform SDK for ABAP"; app names are copied as written.
- Console clicks (enabling the API, Fiori launchpad steps) are summarised; no ABAP code exists in the twin.
- IAM roles `roles/aiplatform.*` belong to the gcp-agent-platform skill. `roles/aiplatform.featurestoreAdmin` grants administration of Feature Store resources; the source requires it for Feature Store use, so grant it only to the dedicated service account of the client key.
- Agent Platform itself (locations https://docs.cloud.google.com/vertex-ai/docs/general/locations, IAM permissions https://docs.cloud.google.com/vertex-ai/docs/general/iam-permissions) is covered by the gcp-agent-platform skill. Enabling APIs: https://docs.cloud.google.com/docs/getting-started#enabling_apis.
- Authentication setup is in the abap-sdk-authentication category of this skill (https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/authentication); installing the ABAP SDK is in the abap-sdk-install-config category; Vector Search index deployment is in abap-sdk-vertex-ai-search (https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/vertex-ai-sdk/use-vector-search#deploy-index).

## Related

- [install-configure-on-premises-or-any-cloud.md](./install-configure-on-premises-or-any-cloud.md)
- [vertex-ai-sdk-overview.md](./vertex-ai-sdk-overview.md)
- [vertex-ai-sdk-quick-prototyping.md](./vertex-ai-sdk-quick-prototyping.md)
