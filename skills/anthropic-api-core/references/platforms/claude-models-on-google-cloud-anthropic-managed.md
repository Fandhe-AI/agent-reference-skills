<!-- source: https://platform.claude.com/docs/en/build-with-claude/claude-models-on-google-cloud/anthropic-managed / last verified: 2026-12-23 -->

# Claude Models on Google Cloud (Anthropic managed)

The Claude API operated by Anthropic and reached through a Google Cloud project. Google Cloud IAM controls access and Google Cloud Marketplace handles billing. Launched 2026-10-22. Distinct from Claude Models on Google Cloud (Google managed), which is the Agent Platform (Vertex AI) offering covered in `claude-on-vertex-ai.md`.

## Signature / Usage

```bash
gcloud services enable claude.googleapis.com \
  anthropic-managed-claude.cloudpartnerservices.goog \
  --project=my-project-id
```

```bash
export ANTHROPIC_GOOGLE_CLOUD_PROJECT="my-project-id"
export ANTHROPIC_GOOGLE_CLOUD_WORKSPACE_ID="wrkspc_01AbCdEf23GhIj"
```

```python
from anthropic import AnthropicGoogleCloud

client = AnthropicGoogleCloud()

message = client.messages.create(
    model="claude-opus-5-6",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello, Claude"}],
)
print(message)
```

Setup: subscribe in Google Cloud Marketplace, enable the two services above on every calling project, click **Activate** on the Claude page of the Google Cloud console to create a new Anthropic organization for the project (separate from any existing organization), then **Open Claude Console** and copy the workspace ID (`wrkspc_...`, Settings > Workspaces).

## Options / Props

| Item | Value |
|---|---|
| Base URL (workspace routes) | `https://claude.googleapis.com/v1/projects/{project}/locations/global/workspaces/{workspace}/invoke` + Claude API path (e.g. `/v1/messages`) |
| Base URL (organization routes, `/v1/organizations/`, `/v1/user_profiles`) | `https://claude.googleapis.com/v1/projects/{project}/locations/global/claudeOrganization/invoke` |
| Authentication | `Authorization: Bearer` with a Google access token (Application Default Credentials); no `x-api-key`, no `anthropic-workspace-id` header |
| IAM roles | `roles/claude.viewer` (read-only), `roles/claude.user` (create/change workspace resources, send messages, batches, files, skills, Managed Agents), `roles/claude.admin` (plus organization-level routes; the only role that opens the Claude Console) |
| Project ID | `ANTHROPIC_GOOGLE_CLOUD_PROJECT`, then `GOOGLE_CLOUD_PROJECT`; else the ADC project |
| Workspace ID | `ANTHROPIC_GOOGLE_CLOUD_WORKSPACE_ID` (required unless the base URL is set) |
| Location | `ANTHROPIC_GOOGLE_CLOUD_LOCATION`, default `global` (use `inference_geo: "us"` per request for US-only inference) |
| Base URL override | `ANTHROPIC_GOOGLE_CLOUD_BASE_URL` |
| `ant` CLI flags | `--google-cloud-project`, `--google-cloud-workspace-id`, `--google-cloud-location`, `--google-cloud-base-url` |

SDK client (beta): `AnthropicGoogleCloud` (csharp: `AnthropicGoogleCloudClient`; go: `googlecloud.NewClient()`; java: `GoogleCloudBackend`; php: `Anthropic\GoogleCloud\Client`; ruby: `Anthropic::GoogleCloudClient`). Install: `pip install -U "anthropic[google_cloud]"` / `npm install @anthropic-ai/google-cloud-sdk` / `dotnet add package Anthropic.GoogleCloud` / `go get github.com/anthropics/anthropic-sdk-go/v2/googlecloud` / `composer require anthropic-ai/sdk google/auth` / `gem install anthropic googleauth`.

## Notes

- Models include Claude Opus 5.6 (`claude-opus-5-6`) and Claude Sonnet 5.6 (`claude-sonnet-5-6`). Covered Models, including Opus 5.6, require 30-day data retention unless the organization qualifies to use them under ZDR; a ZDR arrangement on another organization does not carry over.
- Spend limits: set organization and workspace limits in the Claude Console; recent usage can take a few hours to count, so requests can keep succeeding (and be billed) after a limit.
- Everything except base URL, auth, and workspace is the same as the Claude API: `anthropic-version` / `anthropic-beta` headers, request body, streaming, response, model IDs (Claude 4.6 and later use Claude API IDs). Messages and Token Counting requests have a lower size limit than the first-party API (see the API overview "Request size limits").
- Enabling `claude.googleapis.com` creates a service agent for the project; do not remove its role grants.
- IAM roles apply per project to every workspace in it; give teams separate projects when they need separate access. Each project has its own Anthropic organization.
- Feature support on this offering includes Messages API, Models API, batches, Files API, prompt caching, citations, effort (incl. per-message beta), fast mode, message threads (beta), on-demand compaction (beta), context editing (beta), Agent Skills, MCP connector (beta), Managed Agents; the official page lists unsupported features and per-model availability under "Feature support" and "Features not supported".
- Billing through Google Cloud Marketplace; rate limits and data retention are managed by Anthropic.
- Differs from Google managed: model in the request body (not URL), `anthropic-version` header (not body field), `"stream": true` (no separate `:streamRawPredict`), billing, rate limits, and an Anthropic organization exist only here. To tell which one you use, check the host (`claude.googleapis.com` vs `aiplatform.googleapis.com`) or the SDK client (`AnthropicGoogleCloud` vs `AnthropicVertex`).
- Source: https://platform.claude.com/docs/en/build-with-claude/claude-models-on-google-cloud/anthropic-managed and https://platform.claude.com/docs/en/build-with-claude/claude-models-on-google-cloud/overview (retrieved 2026-12-23)

## Related

- [claude-on-vertex-ai.md](./claude-on-vertex-ai.md)
- [claude-platform-on-aws.md](./claude-platform-on-aws.md)
- [claude-in-microsoft-foundry.md](./claude-in-microsoft-foundry.md)
