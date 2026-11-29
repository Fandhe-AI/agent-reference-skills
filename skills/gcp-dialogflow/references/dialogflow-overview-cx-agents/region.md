---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/region
---

# Dialogflow CX Regions and Location Settings

When you create an agent you must specify a region as its location. Requests are handled by Google services in this region and data-at-rest stays physically within it. The location cannot change after creation.

## Signature / Usage

### Specify a region with the API

You must specify a region for all API requests. For REST calls provide the region ID in the `location` URL path parameter and use the matching hostname: `dialogflow.googleapis.com` for `global`, `[region-id]-dialogflow.googleapis.com` for all other regions. For the `us` multi-region you can also use the US multi-regional endpoint.

Adapted (not in the official docs): the `/v3` API version segment, missing after the hostname in the source, is added.

```text
dialogflow.googleapis.com/v3/projects/{PROJECT_ID}/locations/global/agents/{AGENT_ID}
us-central1-dialogflow.googleapis.com/v3/projects/{PROJECT_ID}/locations/us-central1/agents/{AGENT_ID}
```

### Credentials for regionalized endpoints

Use `GOOGLE_APPLICATION_CREDENTIALS` as in the setup documentation. If you must provide a credentials file in code, set the scope to `https://www.googleapis.com/auth/cloud-platform`. In Java, when creating a `GoogleCredentials` object (the source shows only this expression, without the surrounding statement):

```java
GoogleCredentials.fromStream(new FileInputStream("credential_file"))
  .createScoped("https://www.googleapis.com/auth/cloud-platform")
```

### US multi-regional endpoint

If your agents are in the `us` multi-region, you can send API requests to `dialogflow.us.rep.googleapis.com`: use it as the hostname and set the `location` URL path parameter to `us`.

Example: `dialogflow.us.rep.googleapis.com/v3/projects/{PROJECT_ID}/locations/us/agents/{AGENT_ID}`

- Client libraries: set the API endpoint option to `dialogflow.us.rep.googleapis.com`; in Python pass `client_options={"api_endpoint": "dialogflow.us.rep.googleapis.com"}`.
- Terraform: set `dialogflow_cx_custom_endpoint` of the Google provider to `https://dialogflow.us.rep.googleapis.com/v3/`; this sends all of the provider's Dialogflow CX requests there, so use it only for `us` resources.

## Options / Props

### Available regions

| Country grouping | Geographical location | Agent region ID | Data store region ID |
|------------------|-----------------------|-----------------|----------------------|
| Americas | Iowa | `us-central1` | `us` (multi-region) |
| Americas | Montréal | `northamerica-northeast1` | `global` (multi-region) |
| Americas | South Carolina | `us-east1` | `us` (multi-region) |
| Americas | Oregon | `us-west1` | `us` (multi-region) |
| Americas | United States multi-region | `us` \* | `us` (multi-region) |
| Europe | Belgium | `europe-west1` | `eu` (multi-region) |
| Europe | London | `europe-west2` | `eu` (multi-region) |
| Europe | Frankfurt | `europe-west3` | `eu` (multi-region) |
| Europe | Netherlands | `europe-west4` | `eu` (multi-region) |
| Europe | Zurich | `europe-west6` | `eu` (multi-region) |
| Asia Pacific | Sydney | `australia-southeast1` | `global` (multi-region) |
| Asia Pacific | Tokyo | `asia-northeast1` | `global` (multi-region) |
| Asia Pacific | Mumbai | `asia-south1` | `global` (multi-region) |
| Asia Pacific | Singapore | `asia-southeast1` | `global` (multi-region) |
| Asia Pacific | Jakarta | `asia-southeast2` | `global` (multi-region) |
| Global | Global multi-region (global serving, data-at-rest in United States) | `global` (preferred) or no region (default) ¶ | `global` (multi-region) ¶ |

| Symbol | Description |
|--------|-------------|
| \* | For Gemini 2.x models, Vertex AI doesn't support the `us` or `eu` multi-region locations, so generative AI features in the `us` or `eu` multi-regions rely on the respective existing US or EU single-region endpoints. For Gemini 3 and later models (such as `gemini-3.1-flash-lite`), the `us` and `eu` multi-region locations are supported and used. See Generative quotas (https://docs.cloud.google.com/dialogflow/quotas#generative). |
| ¶ | Calls to the `global` region may have higher latency from outside the US; prefer a closer region. |

## Notes

- Limitations: region support for telephony integrations may vary; system entity support differs per language; the APIs Explorer on REST reference pages only supports the `global` region.
- "AI/ML Data Location" (Data Residency for ML Processing) is only supported in locations within the US and EU. ML processing for generative models may occur within any location in the multi-regions when requests are made to regional APIs included within a multi-region.
- Data store agents are supported in the listed regions, but data store region IDs differ from agent regions.
- Location setting Encryption: Google-managed (default) or customer-managed encryption keys; you must request access (by contacting your Google representative) to the customer-managed encryption keys feature.
- Location settings are shared across the project and each unique location has its own. Once configured, an immutable `dialogflow.googleapis.com/LocationSettings` resource is created and cannot change; to change or delete it you must create a new project. Default settings are applied if you create an agent without editing them. You cannot update location settings with the API.
- Configure location settings via Location settings in the agent selector, or the Edit button next to Location when creating an agent. An organization policy with a resource locations constraint can restrict where developers configure agents.
- To change an agent's location, export and restore to a new agent in the other location. Try this in a disposable project first.
- The US multi-regional endpoint terminates TLS and processes requests within the multi-region; it does not change where agent data is stored. Use it only for resources in `us`; for `us-central1`, `us-east1`, `us-west1` and other locations use their own hostname.
- Cloud Logging: see the Cloud logging guide to control the region where logs are stored. CMEK keys are managed in Cloud KMS (`gcp-security`).
- Corrected from the official docs: the source's examples are "`dialogflow.googleapis.com/projects/{PROJECT_ID}/locations/global/agents/{AGENT_ID}`" and "`us-central1-dialogflow.googleapis.com/projects/{PROJECT_ID}/locations/us-central1/agents/{AGENT_ID}`", without an API version. In the local `dialogflow.v3.json` Discovery document the method `dialogflow.projects.locations.agents.get` has the path `v3/projects/{projectsId}/locations/{locationsId}/agents/{agentsId}` (`rootUrl` `https://dialogflow.googleapis.com/`), and the source's own US multi-regional example ("`dialogflow.us.rep.googleapis.com/v3/projects/{PROJECT_ID}/locations/us/agents/{AGENT_ID}`") includes `/v3`.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/region (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [agent.md](./agent.md)
- [basics.md](./basics.md)
- [agent-settings.md](./agent-settings.md)
