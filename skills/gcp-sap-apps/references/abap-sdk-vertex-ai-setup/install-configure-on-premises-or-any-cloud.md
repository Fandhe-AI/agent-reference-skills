---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/install-configure-vertex-ai-sdk-abap
---

# Install and configure the Agent Platform SDK for ABAP (on-premises or any cloud edition v1.16)

The Agent Platform SDK for ABAP is installed on an SAP host system that can run on Compute Engine, other cloud virtual machines, SAP RISE with S/4HANA Cloud Private Edition, or an on-premises instance. This page covers the on-premises or any cloud edition v1.16; the SAP BTP edition v1.1 has its own page. After installation you enable the Agent Platform API, deploy models in Model Garden when needed, set up authentication and IAM roles, and fill two configuration tables: `/GOOG/AI_CONFIG` (model generation parameters) and `/GOOG/SEARCHCONF` (Vector Search parameters).

## Signature / Usage

### Installation

- When you install the latest version of the on-premises or any cloud edition of ABAP SDK for Google Cloud, the Agent Platform SDK for ABAP is installed for you.
- If you use version 1.7 or earlier of the on-premises or any cloud edition, update your SDK to the latest version to get the Agent Platform SDK for ABAP (update steps: `#abap-sdk-update` on https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config). Before you update to version 1.16 or later, remove any `cl_http_utility=>escape_url` calls on SDK path or query parameters (the SDK now encodes them, and double encoding causes HTTP 400 or 404 errors). If you use RFC destinations, also grant `S_RFC_ADM` with `ACTVT = 03` on each configured RFC destination to the dialog and background users who call Google Cloud APIs.
- For prototyping with minimal setup, see the quick prototyping page of this category.

### Enable APIs

Enable the Agent Platform API (`aiplatform.googleapis.com`) in your Google Cloud project. To use Gemma models on Cloud Run, also enable the Gemini API (`generativelanguage.googleapis.com`) and Cloud Run (`run.googleapis.com`).

Adapted (not in the official docs): the gcloud help example's placeholder `my-consumed-service` is replaced with the service names from the source's API library links. Run the first command always; run the second only for Gemma on Cloud Run.

```bash
gcloud services enable aiplatform.googleapis.com
gcloud services enable generativelanguage.googleapis.com run.googleapis.com
```

### Deploy models in Model Garden

To use an open model or a partner model, deploy the required model in Agent Platform Model Garden (Google Cloud console, **Model Garden** page).

- Gemma: find a supported Gemma model and deploy it.
- Claude (the only partner models the SDK supports): find a supported Claude model and click **Enable**.

### Configure the model generation parameters (`/GOOG/AI_CONFIG`)

1. In SAP GUI, execute transaction `/GOOG/SDK_IMG` (alternatively `SPRO`, then **SAP Reference IMG**).
2. Click **ABAP SDK for Google Cloud > Basic Settings > Agent Platform SDK: Configure Model Generation Parameters**.
3. Click **New Entries**, choose your model family, enter values (see the tables below), and save the entry.

For embeddings models populate only **Model Key**, **Model ID**, **Google Cloud Key Name**, **Google Cloud Region Location ID** and **Publisher ID of the LLM**; leave all other fields blank.

### Configure the Vector Search parameters (`/GOOG/SEARCHCONF`)

1. In SAP GUI, execute transaction `/GOOG/SDK_IMG` (alternatively `SPRO`, then **SAP Reference IMG**).
2. Click **ABAP SDK for Google Cloud > Basic Settings > Agent Platform SDK: Configure Vector Search Parameters**.
3. Click **New Entries**, enter the values in the Vector Search table below, and save the entry.

## Options / Props

### Authentication by model and platform

Once authentication is set up for Google Cloud APIs in the on-premises or any cloud edition, the SDK uses the same method for the Agent Platform API. Note the client key you create; you use it in the configuration tables.

| Models and services | Required credential | Description |
| --- | --- | --- |
| Gemini, Claude, Gemma (deployed on Agent Platform Model Garden), embeddings, Vector Search, Agent Platform Feature Store | JWT or Access Token | Standard IAM authentication with Agent Platform's managed services (Authentication overview: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication) |
| Gemma (deployed on Cloud Run) | ID Token | Required to authenticate with the deployed Cloud Run endpoint (https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication-cloud-functions) |
| Gemma (accessed through Gemini API) | API Key | Required when using the Gemini API path for this model (https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication-api-keys) |

### IAM roles for the client key's service account

| Use | Role |
| --- | --- |
| Agent Platform resources | Agent Platform User (`roles/aiplatform.user`); grant specific Agent Platform IAM permissions instead if you must create, modify or deploy artifacts |
| Agent Platform Feature Store | Agent Platform Feature Store Admin (`roles/aiplatform.featurestoreAdmin`) and Agent Platform Feature Store Data Viewer (`roles/aiplatform.featurestoreDataViewer`) |
| Gemma on Agent Platform Model Garden | Agent Platform User (`roles/aiplatform.user`) |
| Gemma on Cloud Run | Cloud Run Invoker (`roles/run.invoker`) |

### `/GOOG/AI_CONFIG` fields (Gemini, Claude, Gemma)

| Field | Data type | Description |
| --- | --- | --- |
| Model Key | String | Unique name of the model configuration (for example `Gemini`, `Claude`, `Gemma`); used when instantiating the generative model class (or the embeddings class, for Gemini and Gemma) |
| Model ID | String | Gemini and embedding model IDs: see Model versions and lifecycle (https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/model-versions). Claude: a supported Claude model ID such as `claude-sonnet-4@20250514`. Gemma: the Model Garden version name such as `gemma-3n-e4b-it` |
| Google Cloud Key Name | String | The client key configured during authentication setup |
| Google Cloud Region Location ID | String | Location ID of the region where the Agent Platform features, the Claude model, or the deployed Gemma model are available; typically the region closest to you or your users |
| Publisher ID of the LLM | String | Publisher of the LLM: `google` (Gemini, Gemma) or `anthropic` (Claude) |
| Response MIME type | String | Optional. `text/plain` (default) or `application/json`; the model must be prompted to output the matching response type, otherwise the behavior is undefined |
| Randomness temperature | String | Optional. Range [0.0, 1.0] |
| Top-K Sampling | Float | Optional. Range [1, 40] |
| Top-P Sampling | Float | Optional. Range [0.0, 1.0] |
| Maximum number of output tokens per msg | Integer | Optional. A token is approximately four characters; 100 tokens correspond to roughly 60-80 words |
| Positive Penalties | Float | Optional (Gemini, Gemma), range [-2.0, 2.0]; Claude: Not applicable |
| Frequency Penalties | Float | Optional (Gemini, Gemma), range [-2.0, 2.0]; Claude: Not applicable |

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

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/install-configure-vertex-ai-sdk-abap (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config (update cautions, v1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/services/enable (gcloud 593.0.0 help, first EXAMPLES block; the install twin has no code). Adapted: the placeholder `my-consumed-service` is replaced with `aiplatform.googleapis.com`, and for Gemma on Cloud Run `generativelanguage.googleapis.com` and `run.googleapis.com` (the service names in the twin's API library links; the multi-service form is the `SERVICE [SERVICE ...]` synopsis).
- Edition: on-premises or any cloud edition v1.16. Gemma, Claude, Cloud Run deployment and the SPRO / `/GOOG/SDK_IMG` configuration are on this page; the SAP BTP edition v1.1 uses SAP Fiori apps and lists only Gemini models (see install-configure-btp.md).
- Source inconsistency: the authentication row for "Gemma (Accessed through Gemini API)" says "For information about setting up authentication to invoke Cloud Run" but links to the API keys page; it is kept as meaning API key setup.
- The Model Garden steps, API enabling and Console navigation are written as short steps; the source's Console screens are not reproduced.
- IAM roles `roles/aiplatform.*` belong to the gcp-agent-platform skill and `roles/run.invoker` to the gcp-run skill. `roles/aiplatform.featurestoreAdmin` grants administration of Feature Store resources; the source requires it for Feature Store use, so grant it only to the dedicated service account of the client key.
- Agent Platform itself (Model Garden, partner models, locations https://docs.cloud.google.com/vertex-ai/docs/general/locations, IAM permissions https://docs.cloud.google.com/vertex-ai/docs/general/iam-permissions) is covered by the gcp-agent-platform skill. Gemma deployment: https://docs.cloud.google.com/vertex-ai/generative-ai/docs/model-garden/use-models#deploy_an_open_model; Claude: https://docs.cloud.google.com/vertex-ai/generative-ai/docs/partner-models/claude; Gemma models: https://docs.cloud.google.com/vertex-ai/generative-ai/docs/open-models/use-gemma.
- Authentication setup itself is in the abap-sdk-authentication category of this skill (https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication); installing the ABAP SDK is in the abap-sdk-install-config category.
- Vector index deployment steps are in the abap-sdk-vertex-ai-search category (https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/use-vector-search#deploy-index).

## Related

- [install-configure-btp.md](./install-configure-btp.md)
- [vertex-ai-sdk-overview.md](./vertex-ai-sdk-overview.md)
- [vertex-ai-sdk-quick-prototyping.md](./vertex-ai-sdk-quick-prototyping.md)
- [vertex-ai-sdk-demos.md](./vertex-ai-sdk-demos.md)
