---
source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/build-ai-gateway
---

# Build an AI Gateway with Apigee

Tutorial that configures Apigee as an AI gateway routing large language model (LLM) requests to different backend models by policy-driven rules, built in four stages from reusable Apigee Feature Template (AFT) files. Applies to Apigee and Apigee hybrid (Apigee Edge is documented separately). Adding a capability means appending a single line to the `features` block of the template. The complete example files and helper scripts are in the Apigee Template Repository on GitHub (`gcp-samples/apigee-template-repository`, `examples/ai-gateway-progressive`).

## Signature / Usage

### Stage 1: Hello LLM

A minimal proxy fronts one Gemini target through its OpenAI-compatible endpoint. `target-vertex-gemini.yaml` defines the Agent Platform target:

```yaml
gateway: apigee
schemaVersion: 1.0.0
name: target-vertex-gemini
type: feature
targets:
  - name: gemini-target
    httpTargetConnection:
      URL: https://aiplatform.googleapis.com/v1/projects/{organization.name}/locations/global/endpoints/openapi/chat/completions
      Authentication:
        GoogleAccessToken:
          Scopes:
            Scope: https://www.googleapis.com/auth/cloud-platform
```

The Stage 1 template `01-hello-llm.yaml` composes the feature files (`llm-base.yaml` is the base skeleton with `BASE_PATH` default `/v1/chat/completions`; `llm-openai-format.yaml` extracts `$.model` and `$.messages[-1].content` into the `llm.model` and `llm.prompt` flow variables):

```yaml
gateway: apigee
schemaVersion: 1.0.0
name: aft-demo-01-hello-llm
features:
  - llm-base.yaml
  - llm-openai-format.yaml
  - target-vertex-gemini.yaml
```

```bash
gcloud beta apigee apis import aft-demo-01-hello-llm \
  --from-template=01-hello-llm.yaml \
  --organization=APIGEE_ORG
```

Importing creates a new revision and does not deploy it. Deploy the revision printed by the import command to the Comprehensive environment with the runtime service account (the proxy calls the model with that account's token, so a deployment without a service account fails); the identity that deploys needs `iam.serviceAccounts.actAs` on that account. Each later stage is imported and deployed the same way under its own proxy name.

Adapted (not in the official docs): the deploy command was added; the source shows only the import.

```bash
gcloud beta apigee apis deploy REVISION \
  --api=aft-demo-01-hello-llm \
  --environment=APIGEE_ENV \
  --organization=APIGEE_ORG \
  --service-account=SA_EMAIL
```

```bash
curl -X POST https://APIGEE_HOSTNAME/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"google/gemini-2.5-flash",
       "messages":[{"role":"user","content":"Explain how AI works in a few words"}]}'
```

### Stage 2: Model Armor

Model Armor inspects the incoming prompt for prompt injection, disallowed content, and sensitive data before the target call, then scans the model response before it reaches the client. `llm-model-armor.yaml`:

```yaml
gateway: apigee
schemaVersion: 1.0.0
name: llm-model-armor
type: feature
parameters:
  - name: MA_TEMPLATE_PATH
    default: projects/{organization.name}/locations/us-central1/templates/apigee-aft-demo-ma
defaultEndpoint:
  name: default
  flows:
    - name: PreFlow
      mode: Request
      steps:
        - name: MA-SanitizeUserPrompt
    - name: PostFlow
      mode: Response
      steps:
        - name: MA-SanitizeModelResponse
policies:
  - name: MA-SanitizeUserPrompt
    type: SanitizeUserPrompt
    content:
      SanitizeUserPrompt:
        metadata:
          name: MA-SanitizeUserPrompt
        ModelArmor:
          TemplateName:
            _text: "{MA_TEMPLATE_PATH}"
        UserPromptSource:
          _text: "{llm.prompt}"
  - name: MA-SanitizeModelResponse
    type: SanitizeModelResponse
    content:
      SanitizeModelResponse:
        metadata:
          name: MA-SanitizeModelResponse
        ModelArmor:
          TemplateName:
            _text: "{MA_TEMPLATE_PATH}"
        UserPromptSource:
          _text: "{llm.prompt}"
        LLMResponseSource:
          _text: "{jsonPath('$.choices[-1].message.content',response.content,true)}"
```

The Stage 2 template adds one line (`llm-model-armor.yaml`) to the Stage 1 features and sets `BASE_PATH` to `/v1/chat/completions-stage2`.

### Stage 3: cross-provider routing and semantic cache

Adds `target-openai-gpt.yaml` (OpenAI as a secondary target), `llm-routing.yaml` (model-name routing), and `llm-semantic-cache.yaml` (semantic cache in front of both providers). Routing logic in `llm-routing.yaml`:

```yaml
gateway: apigee
schemaVersion: 1.0.0
name: llm-routing
type: feature
parameters:
  - name: BASE_PATH
    default: /v1/chat/completions
endpoints:
  - name: default
    basePath: "{BASE_PATH}"
    routes:
      - name: gemini
        condition: llm.model StartsWith "google/"
        target: gemini-target
      - name: openai
        target: openai-target      # default when the condition is false
```

The semantic cache runs `SemanticCacheLookup` in the request PreFlow and `SemanticCachePopulate` in the response PostFlow (on cache misses only), both using a Vector Search index endpoint that you provision separately.

### Stage 4: cross-provider fallback

`llm-fallback.yaml` attaches a `DefaultFaultRule` to both targets. On a `4xx` or `5xx` status from the primary target, the fault rule sends a `ServiceCallout` with the same prompt to the other provider and returns that response; the client receives a normal `200` completion. The Stage 4 template adds one line to the Stage 3 template:

```yaml
gateway: apigee
schemaVersion: 1.0.0
name: aft-demo-04-add-fallback
features:
  - llm-base.yaml
  - llm-openai-format.yaml
  - target-vertex-gemini.yaml
  - llm-model-armor.yaml
  - target-openai-gpt.yaml
  - llm-routing.yaml
  - llm-semantic-cache.yaml
  - llm-fallback.yaml              # <-- the change from Stage 3
parameters:
  - name: BASE_PATH
    default: /v1/chat/completions-stage4
  # ... Model Armor and Vector Search parameters as in Stage 3
```

```bash
gcloud beta apigee apis import aft-demo-04-add-fallback \
  --from-template=04-add-fallback.yaml \
  --organization=APIGEE_ORG
```

Adapted (not in the official docs): the deploy command was added; the source shows only the import.

```bash
gcloud beta apigee apis deploy REVISION \
  --api=aft-demo-04-add-fallback \
  --environment=APIGEE_ENV \
  --organization=APIGEE_ORG \
  --service-account=SA_EMAIL
```

### Verify with a debug session

Create an Apigee debug session against the deployed revision, then send a request that exercises the fallback. The source sends `"validity":600`; the Apigee API Discovery document gives the `validity` field (seconds the session stays valid after the control plane receives it) a range of 1 to 15 with a default of 10, the same range it gives `count`, so it may be a Discovery error. The request omits `validity` so that the default applies either way:

Adapted (not in the official docs): removed `"validity":600` from the request body.

```bash
DEBUG_URL="https://apigee.googleapis.com/v1/organizations/APIGEE_ORG/environments/APIGEE_ENV/apis/aft-demo-04-add-fallback/revisions/REVISION/debugsessions"
curl -X POST -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
  -H "Content-Type: application/json" \
  -d '{"filter":"","count":10,"timeout":"600"}' \
  "$DEBUG_URL"
```

## Options / Props

### Stages

| Stage | Capability added | Base path |
|---|---|---|
| 1 | Hello LLM (OpenAI-format request to Gemini on Agent Platform) | `/v1/chat/completions` |
| 2 | Model Armor (prompt injection, responsible AI, and Sensitive Data Protection filters) | `/v1/chat/completions-stage2` |
| 3 | Cross-provider routing and an Agent Platform Vector Search semantic cache | `/v1/chat/completions-stage3` |
| 4 | Cross-provider fallback (the complete AI gateway) | `/v1/chat/completions-stage4` |

### Prerequisites

| Requirement | Detail |
|---|---|
| Project | Active Google Cloud project with billing enabled |
| Environment | A Comprehensive environment; Model Armor, `SemanticCacheLookup`, and `SemanticCachePopulate` policies deploy only in Comprehensive environments |
| CLI | `gcloud` with Application Default Credentials (`gcloud auth application-default login`) |
| Runtime service account roles | `roles/aiplatform.user`, `roles/modelarmor.user`, plus access to any provider-specific credentials |
| Stages 2, 3, 4 | A Model Armor template resource path, for example `projects/YOUR_PROJECT/locations/us-central1/templates/apigee-aft-demo-ma` |
| Stages 3, 4 | An Apigee KVM named `openai-credentials` in the environment with an `api-key` entry holding a valid OpenAI API key; a deployed Vertex AI Vector Search index endpoint for the semantic cache |

### Placeholders

| Placeholder | Meaning |
|---|---|
| `APIGEE_ORG` | Apigee organization name |
| `APIGEE_HOSTNAME` | Hostname of the environment group, typically a Google Cloud load balancer |
| `APIGEE_ENV` | Environment where the proxy is deployed |
| `REVISION` | Revision number printed by the import command; in the debug session, the deployed revision of `aft-demo-04-add-fallback` |
| `SA_EMAIL` | Email of the runtime service account from the prerequisites, for example `SA_NAME@PROJECT_ID.iam.gserviceaccount.com` |

### Fallback settings

| Setting | Effect |
|---|---|
| `success.codes: 2XX` on both `httpTargetConnection` blocks | Apigee treats any non-`2xx` target response as a target failure and goes to the fault flow |
| `RaiseFault` policy in each target's response PostFlow, gated on `response.status.code >= 400` | Guarantees the `DefaultFaultRule` runs for every error response |

## Notes

- Routing: all four stages accept the OpenAI Chat Completions request shape at `/v1/chat/completions[-stageN]`. Models with the `google/` prefix route to Gemini on Agent Platform; every other request routes to OpenAI. This inverted default keeps new OpenAI families (`o1-*`, `o3-*`, `chatgpt-*`) from silently missing a `gpt-*` prefix match.
- `MA_TEMPLATE_PATH` defaults to the template `apigee-aft-demo-ma` in `us-central1`; override it in the template's `parameters` block to use your own Model Armor template (for example, per-tenant templates).
- Expected trace for a `gpt-4o-mini` request through Stage 4: extract `llm.model` / `llm.prompt`, Model Armor filtering, semantic cache miss, the condition `llm.model StartsWith "google/"` evaluates to `false`, route to `openai-target`, non-`2xx` target error, `DefaultFaultRule` runs `AM-BuildVertexFallbackRequest`, `SC-FallbackToVertex`, `AM-CopyVertexFallbackResponse`, client receives HTTP `200` with a Gemini payload. The repository's `routing-diagnostic.sh` (`STAGE=4 ./routing-diagnostic.sh`) exercises five routing and fallback paths; the semantic cache short-circuits similar prompts, so each test prompt must be worded distinctly.
- The OpenAI API key is read from the KVM `openai-credentials` (`api-key` entry) in the examples; the source does not describe further protection of it. The debug-session command uses `gcloud auth application-default print-access-token`.
- Omitted blocks (see the official page): `llm-base.yaml`, `llm-openai-format.yaml`, the Stage 2 and Stage 3 templates, the semantic cache policy excerpt, the abbreviated `llm-fallback.yaml`, the Stage 1/4 helper commands for the sample test requests and the final fallback `curl`. The semantic cache excerpt in the source includes a placeholder comment (`# ... (see the GitHub repository for the full definition)`).
- Try this in a disposable project first: it provisions Model Armor, Vector Search, and billed LLM calls.
- Renamed: Vertex AI is now Agent Platform (Gemini Enterprise Agent Platform), covered by `gcp-agent-platform` (see `gcp-services-index`), and `roles/aiplatform.user` is titled "Agent Platform User" on https://docs.cloud.google.com/iam/docs/roles-permissions/aiplatform (retrieved 2026-11-14): "Grants access to use all resource in Agent Platform." The "Vertex AI Vector Search" name in the prerequisites table is kept as in the source.
- Inbound authentication: the Stage 1 to 4 proxies on this page check no API key, OAuth token or JWT from the caller; they call the models with the runtime service account's token and the OpenAI key from the KVM, so anyone who can reach the hostname can send billed requests. The source lists this only under next steps: "**Configure authentication**: Implement federated JWT, OpenID Connect (OIDC), or Apigee API keys in front of the proxy to enforce tenant-specific token quotas and provider access controls." For an API key check in a YAML proxy template, see the `./features/verify-api-key.yaml` feature in [configure-proxy-with-yaml-example.md](./configure-proxy-with-yaml-example.md).
- Corrected from the official docs: the debug-session request sends `"validity":600`; the Apigee API Discovery document describes `GoogleCloudApigeeV1DebugSession.validity` as "Optional. The length of time, in seconds, that this debug session is valid, starting from when it's received in the control plane. Min = 1, Max = 15, Default = 10." That range matches the one given for `count`, so it may be a Discovery error; the request omits `validity`, so the default applies either way.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/build-ai-gateway (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Distance line: Model Armor and Vector Search live under `gcp-security-compliance` and `gcp-agent-platform`; `gcp-apigee` covers only their use as Apigee policies.
- Corrected from the official docs: each stage says "Deploy the template:" and shows only `gcloud beta apigee apis import`, which creates a revision without deploying it (gcloud 593.0.0 help: "Each import creates a new API proxy revision rather than overwriting an existing one. Deploy the new revision to an environment with gcloud apigee apis deploy."). A `gcloud beta apigee apis deploy` with `--service-account` follows the Stage 1 and Stage 4 imports; `--service-account` exists only in the beta track (see configure-proxy-with-yaml-example.md).

## Related

- [configure-proxy-with-yaml.md](./configure-proxy-with-yaml.md)
- [configure-proxy-with-yaml-example.md](./configure-proxy-with-yaml-example.md)
