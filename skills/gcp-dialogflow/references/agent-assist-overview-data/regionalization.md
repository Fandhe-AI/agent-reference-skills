---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/regionalization
---

# Agent Assist regionalization

Agent Assist provides data residency to keep your data-at-rest physically within a specified geographical region or location. When you specify a region, your data-at-rest is not stored outside that region. Pricing is the same for all regions. To use regionalization you must specify a region for every API request.

## Signature / Usage

### Specify a region using the API

Provide the region ID for the `location` URL path parameter. For the `global` region use `dialogflow.googleapis.com` as the hostname; for all other regions use `[region-id]-dialogflow.googleapis.com`. Examples from the source:

- `dialogflow.googleapis.com/v2/projects/project_id/locations/global/knowledgeBases/knowledge_base_id`
- `us-central1-dialogflow.googleapis.com/v2/projects/project_id/locations/us-central1/knowledgeBases/knowledge_base_id`

For client libraries, set the service endpoint to `REGION_ID-dialogflow.googleapis.com` and set the resource name with the correct location:

```text
projects/project_id/locations/region_id/knowledgeBases/knowledge_base_id
```

### Credentials with a regionalized endpoint (Java)

If you provide manual credentials in code (instead of `GOOGLE_APPLICATION_CREDENTIALS`), set the scope to `https://www.googleapis.com/auth/cloud-platform` before calling a regionalized endpoint:

```text
GoogleCredentials.fromStream(new FileInputStream("credential_file"))
  .createScoped("https://www.googleapis.com/auth/cloud-platform")
```

## Options / Props

### Available regions

| Country grouping | Geographical location | Region ID | Data store region ID |
|---|---|---|---|
| Americas | Iowa | `us-central1` | `us` (multi-region) |
| Americas | South Carolina | `us-east1` |   |
| Americas | Oregon | `us-west1` |   |
| Americas | Montreal | `northamerica-northeast1` | `global` (multi-region) |
| Americas | United States multi-region | `us` \* | `us` (multi-region) \* |
| Europe | Belgium | `europe-west1` | `eu` (multi-region) |
| Europe | London | `europe-west2` |   |
| Europe | Frankfurt | `europe-west3` |   |
| Europe | Eemshaven | `europe-west4` | `eu` (multi-region) |
| Europe | Zurich | `europe-west6` | `eu` (multi-region) |
| Asia Pacific | Singapore | `asia-southeast1` |   |
| Asia Pacific | Jakarta | `asia-southeast2` | `global` (multi-region) |
| Asia Pacific | Tokyo | `asia-northeast1` |   |
| Asia Pacific | Mumbai | `asia-south1` |   |
| Asia Pacific | Sydney | `australia-southeast1` |   |
| Global | Global multi-region (global serving, data-at-rest in United States) | `global` (preferred) or no region (default) ¶ | `global` (multi-region) ¶ |

| Symbol | Description |
|---|---|
| \* | Vertex AI does not support the 'us' multi-region location. As a result, using Agent Assist's Generative AI features in 'us' multi-region will rely on the respective existing US single region endpoints. |
| ¶ | Calls to the `global` region might have higher latency when called from outside of the US. Prefer a more specific region that is closer to your services and users, if possible. |

### Available features for regional serving

| Region ID | Companion Agent | Summarization with custom sections v6.0/5.0/4.0 | Summarization automatic evaluation | Sentiment analysis (v3) | (Proactive) Generative Knowledge Assist | Build your own assist (Preview) | AI coach |
|---|---|---|---|---|---|---|---|
| `us-central1` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `us-east1` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `us-west1` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `us` | ✓ | ✓ |   | ✓ | ✓ | ✓ | ✓ |
| `northamerica-northeast1` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `europe-west1` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `europe-west2` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `europe-west3` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `europe-west4` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `europe-west6` | ✓ | ✓ |   | ✓ | ✓ | ✓ | ✓ |
| `asia-southeast1` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `asia-southeast2` | ✓ | ✓ |   | ✓ | ✓ | ✓ | ✓ |
| `asia-northeast1` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `asia-south1` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `australia-southeast1` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| `global` | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

## Notes

- Specifying a region helps when your system has regulatory or policy requirements that govern where data must reside, or when network latencies improve with data in the same region as your customers (for example, Belgium customers using `europe-west1`).
- The AI/ML data location (data residency for ML processing, DRZ) commitment is only supported in locations in the US and EU. When requests are made to multi-region APIs, ML processing for generative models may occur in any of those regions. For non-AI/ML data (in use or transit) or data outside US and EU multi-regions, the DRZ commitment doesn't apply.
- Limitations: the Agent Assist console doesn't support regionalization (implement it by calling the API directly); model training does not support regionalization (your data may get routed outside the region); API Explorer only supports the `global` region; CCAI Transcription only supports multi-region data in use and data at rest (if not using the Speech Adaptation feature) in EU, US, North America (Canada); data stores used by (Proactive) Generative Knowledge Assist are supported only in `global`, `us` multi-region and `eu` multi-region; Grounding with Google Search (GWGS) does not support Data Residency (DRZ), and when enabled this control does not apply to search requests.
- Credentials: use the `GOOGLE_APPLICATION_CREDENTIALS` environment variable; see the Dialogflow setup instructions.
- Cloud Logging: see https://docs.cloud.google.com/dialogflow/es/docs/logging to control the region where your logs are stored.
- The credentials example is the source's Java `GoogleCredentials` expression (no trailing semicolon), shown in a `text` fence; the source shows no other languages.
- Data-at-rest: all Agent Assist developer user and end-user data is included in data-at-rest, for example knowledge bases and knowledge documents, conversation profiles, conversation and message histories, conversation participants (the source writes "Conversion participants"), suggestions returned by Agent Assist, and feedbacks.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/regionalization (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [cmek.md](./cmek.md)
- [transcription-with-chirp3.md](./transcription-with-chirp3.md)
- [languages.md](./languages.md)
