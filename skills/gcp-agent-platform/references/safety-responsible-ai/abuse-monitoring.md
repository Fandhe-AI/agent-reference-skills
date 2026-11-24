---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring
---

# Abuse Monitoring and the safety_identifier Label

How Google monitors generative AI traffic on Gemini Enterprise Agent Platform (formerly Vertex AI) for Acceptable Use Policy (AUP) and Prohibited Use Policy violations, what is logged and for how long for Google models, Google Frontier Models and non-Google "Advanced AI" models, and how to pass an anonymized end-user `safety_identifier` label so enforcement targets specific end users instead of the whole project.

## Signature / Usage

### REST (Gemini) with `safety_identifier`

Replace `PROJECT_ID`, and replace `user_session_001` in `labels.safety_identifier` with your anonymized end-user identifier.

```text
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.5-flash:generateContent
```

```json
{
  "contents": [
    {
      "role": "user",
      "parts": [
        {
          "text": "Summarize the key responsibilities of an API gateway."
        }
      ]
    }
  ],
  "labels": {
    "safety_identifier": "user_session_001"
  }
}
```

Save the body as `abuse-monitoring-request.json`. The source notes this command uses `gcloud auth print-access-token` with user credentials for local testing; in production use Application Default Credentials (ADC) with an attached service account.

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell. The body file has a page-specific name (Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @abuse-monitoring-request.json \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-3.5-flash:generateContent" )
```

### Python (Gemini), `google-genai >= 1.0.0`

```python
from google import genai
from google.genai import types

client = genai.Client(
    vertexai=True,
    project="PROJECT_ID",
    location="global",
)

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Summarize the key responsibilities of an API gateway.",
    config=types.GenerateContentConfig(
        labels={"safety_identifier": "user_session_001"},
    ),
)
print(response.text)
```

### Python (Veo), `google-genai >= 1.69.0`

```python
from google import genai
from google.genai import types

client = genai.Client(
    vertexai=True,
    project="PROJECT_ID",
    location="us-central1",
)

operation = client.models.generate_videos(
    model="veo-3.1-generate-001",
    prompt="A slow aerial pan over a coastal lighthouse at sunrise.",
    config=types.GenerateVideosConfig(
        aspect_ratio="16:9",
        labels={"safety_identifier": "user_session_001"},
    ),
)
print(operation.name)
```

### REST (Veo)

```text
POST https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/veo-3.1-generate-001:predictLongRunning
```

```json
{
  "instances": [
    {
      "prompt": "A slow aerial pan over a coastal lighthouse at sunrise."
    }
  ],
  "parameters": {
    "aspectRatio": "16:9",
    "sampleCount": 1
  },
  "labels": {
    "safety_identifier": "user_session_001"
  }
}
```

This request only starts a long-running operation and returns its `name`: poll it with `fetchPredictOperation` (Notes), and read the result only after `done` is `true` with no `error`.

## Options / Props

### Models in scope

| Category | Models |
|---|---|
| Google Frontier Model | Gemini 4 Carbon |
| Google Frontier Cyber Model | Gemini 4 Carbon for cyber; Gemini 4 Argon Cyber Permissive |
| Anthropic Advanced AI | Claude Mythos (all versions); Claude Fable (all versions); Claude Opus \>=4.7 and Sonnet \>=5 when `advanced_ai_enabled` is set to `true` for use within Anthropic's Cyber Verification Program (CVP); all other usage of these models is out of scope of the Advanced AI Safety Addendum |
| OpenAI Advanced AI | GPT Astra, GPT Sol, GPT Terra, GPT Luna (all versions); all other OpenAI models on the platform are not designated "Advanced AI" |

### `safety_identifier` requirements

| Requirement | Detail |
|---|---|
| Format and length | Unique string of 1 to 63 characters containing only lowercase letters, digits, underscores (`_`), or hyphens (`-`). Values over 63 characters or containing uppercase letters or symbols such as `@` or `.` fail with HTTP `400 INVALID_ARGUMENT`. If you hash user IDs with SHA-256, truncate the lowercase hex digest to 63 characters or fewer. |
| Privacy | No personally identifiable information (PII) such as email addresses or full names; use anonymized usernames or truncated hashes. |
| Supported models and endpoints | Gemini `generateContent` and `streamGenerateContent` requests (`global`, multi-region, and regional endpoints) and Veo `predictLongRunning` requests (regional endpoints such as `us-central1`). |
| Access and billing | Requires no extra IAM permissions beyond `aiplatform.endpoints.predict` and adds no extra API charges. Keys with more than 1,000 unique values per Cloud Billing account might be omitted from cost reports without affecting abuse attribution. |

## Notes

- Google models not designated as "Google Frontier Models" or "Advanced AI" (Section 4.3 of the Google Cloud Platform Terms of Service): Google uses automated safety classifiers; if they detect suspicious activity, Google may log customer prompts solely to examine whether an AUP or Prohibited Use Policy violation occurred. This data won't be used to train or fine-tune any AI/ML models, is stored for up to 90 days in the same region or multi-region selected for the project, and adheres to Data Residency, Access Transparency and VPC Service Controls. Prompt logs for abuse monitoring are not encrypted by CMEK. Authorized Google employees may assess flagged prompts and reach out to the customer. Customers in scope: only customers governed by the Google Cloud Platform Terms of Service; customers with a Google Cloud Master Agreement are exempt from prompt logging for this abuse monitoring by default.
- Google Frontier Models (Section 34 of the Service Specific Terms): Google may log customer prompts and responses solely for ensuring safe use and compliance, including automated processing to create anonymized shingles; not used to train or fine-tune any AI/ML models. These logs are stored inside the customer's environment for up to 30 days, are not encrypted by CMEK, and customers are not charged for this logging. For customers with Cloud Master Agreements the logs adhere to ZDR standards and are exempt from human review; customers covered under the Google Cloud online terms may have prompts flagged by abuse classifiers reviewed by humans.
- Non-Google Advanced AI models (Advanced AI Safety Addendum): all prompts and responses are logged and stored for up to 30 days solely for abuse monitoring, in the same region or multi-region selected for the project (Data Residency, Access Transparency and VPC Service Controls apply), not used to train or fine-tune models, and not encrypted by CMEK. Google and Model Providers deploy automated investigative tools; authorized Google employees may assess flagged prompts. It may not be possible to opt out of prompt-response logging when using some Advanced AI features.
- Consent to the Advanced AI Safety Addendum is required once per project before Advanced AI models can be enabled; it is done in Model Garden through the Google Cloud console. The user needs the `aiplatform.consents.update` permission, which is included in the `aiplatform.admin` role, and must act on behalf of their organization with authority to bind the customer. Admins can prevent consent by enforcing least privilege for `aiplatform.consents.update` in IAM and by disabling access to the in-scope Model Garden models.
- Customer opt-out: some model providers offer Zero Data Retention (ZDR) for specific models, which exempts approved projects from the Advanced AI Safety Addendum; access is not guaranteed and requires provider approval (contact your Google Cloud account team).
- Failure to address flagged behavior, or recurring or severe abuse, may result in suspension or termination of access to Agent Platform or Google Cloud services.
- Anthropic models on Agent Platform are governed by Anthropic's Commercial Terms of Service or another applicable agreement with Anthropic; use of Anthropic Advanced AI is governed by Section F of Anthropic's Service Specific Terms. Data retention, as written in the source: "For Anthropic Anthropic's Claude Fable 5 on Google Cloud and Mythos 5, prompts and responses are retained for up to 30 days. To use Anthropic's Claude Fable 5 on Google Cloud and Mythos 5, as required by Anthropic, you must enable sharing this data with Anthropic for abuse monitoring."
- The Veo samples only start a long-running operation and print or return its `name`. In google-genai 3.6.1, `client.operations.get(operation)` returns the updated operation with its latest status or result (`GenerateVideosOperation.response`); poll it before reading the video.
- General label limits: see the "Requirements for labels" section of the add-labels-to-api-calls page (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/add-labels-to-api-calls#requirements).
- The source also shows PowerShell variants and the example `200 OK` responses (`candidates` and `usageMetadata` for Gemini; a long-running operation `name` for Veo).
- Not on this official page: the REST poll is `POST https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/publishers/google/models/veo-3.1-generate-001:fetchPredictOperation` with the body `{"operationName": "OPERATION_NAME"}` (Discovery `aiplatform.v1`, `publishers.models.fetchPredictOperation`, which returns `GoogleLongrunningOperation`).
- Adapted from the official docs: the source uses `request.json`; `abuse-monitoring-request.json` keeps a body saved for another page from being sent.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs. Measured on gcloud 593.0.0 only: `log_http=false` still logged the token.

## Related

- [responsible-ai.md](./responsible-ai.md)
- [configure-safety-filters.md](./configure-safety-filters.md)
