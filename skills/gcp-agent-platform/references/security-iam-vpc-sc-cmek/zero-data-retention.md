---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention
---

# Zero data retention and data caching on Agent Platform

Google won't use your data to train or fine-tune AI/ML models without your prior permission or instruction (all managed models on Agent Platform, GA and pre-GA). Customer data is retained for limited periods in several scenarios; to achieve zero data retention (ZDR) you must take specific actions in each; some (Grounding with Google Maps, CodeMender, Deep Research) have no action that prevents storage (Notes). This page lists those scenarios, Google-model caching behaviour and the `cacheConfig` REST calls to inspect or change it, and ZDR for OpenAI flagship partner models.

## Signature / Usage

### Get the current caching setting

Requires `roles/aiplatform.viewer`, `roles/aiplatform.user` or `roles/aiplatform.admin`, and Application Default Credentials (gcp-auth.md in overview-setup-sdk).

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments, trace and environment (Notes). Removed the shell prompt `$ `, the unused `PROJECT_ID` variable and `gcloud config set project PROJECT_ID` (the URL names the project); the responses are shown in a separate block (Notes).

```bash
( set +x; set +a; unset TOKEN
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth application-default print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X GET \
    -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
    -H "Content-Type: application/json" \
    "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/cacheConfig" )
```

The response, as shown in the source:

```text
# Response if durable caching and in-memory caching are enabled (default).
{
  "name": "projects/PROJECT_ID/cacheConfig",
  "retentionConfig": {
    "retentionType": "DURABLE"
  }
}

# Response if durable caching is turned off and in-memory caching is enabled.
{
  "name": "projects/PROJECT_ID/cacheConfig",
  "retentionConfig": {
    "retentionType": "EPHEMERAL"
  }
}

# Response if all caching is turned off.
{
  "name": "projects/PROJECT_ID/cacheConfig",
  "disableCache": true
}
```

### Turn off implicit caching

Disables implicit caching (both in-memory and durable) for the whole project, in all Google Cloud regions; explicit caches (`cachedContents`) are not covered (Notes); requires `roles/aiplatform.admin`. Try it in a disposable project first.

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero) and `--globoff`. The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments, trace and environment (Notes). Removed the shell prompt `$ `, the unused `PROJECT_ID` variable and `gcloud config set project PROJECT_ID` (the URL names the project); the response is shown in a separate block (Notes).

```bash
( set +x; set +a; unset TOKEN
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth application-default print-access-token) && [ -n "$TOKEN" ] &&
curl -q --globoff --fail-with-body -X PATCH \
    -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
    -H "Content-Type: application/json" \
    "https://us-central1-aiplatform.googleapis.com/v1/projects/PROJECT_ID/cacheConfig" \
    -d '{
      "name": "projects/PROJECT_ID/cacheConfig",
      "disableCache": true
    }' )
```

The response, as shown in the source (it is an operation: check that it is `done` without `error`, then get the setting again):

```text
# A successful response confirms that caching is turned off for the project.
{
  "name": "projects/PROJECT_ID/locations/us-central1/projects/PROJECT_ID/cacheConfig/operations/${OPERATION_ID}",
  "done": true,
  "response": {
    "@type": "type.googleapis.com/google.protobuf.Empty"
  }
}
```

### Turn durable caching off or on

The same `PATCH` request with another body, sent to `.../cacheConfig?updateMask=retention_config` so that only the retention setting changes and `disableCache` keeps its stored value (Notes). While `disableCache` is `true` caching stays off ("If set to true, disables GenAI caching.", Discovery `aiplatform.v1`, `CacheConfig`), so neither body turns caching on; to do that, re-enable implicit caching first (Notes, "Re-enabling implicit caching").

Turn off durable caching (in-memory caching stays on only if implicit caching is on):

Adapted (not in the official docs): `"disableCache": false` is removed from the body, and the request uses `updateMask=retention_config` (Notes).

```json
{
  "name": "projects/PROJECT_ID/cacheConfig",
  "retentionConfig": {
    "retentionType": "EPHEMERAL"
  }
}
```

Turn on durable caching:

Adapted (not in the official docs): `"disableCache": false` is removed from the body, and the request uses `updateMask=retention_config` (Notes).

```json
{
  "name": "projects/PROJECT_ID/cacheConfig",
  "retentionConfig": {
    "retentionType": "DURABLE"
  }
}
```

## Options / Props

### `cacheConfig` fields

| Name | Type | Default | Description |
|---|---|---|---|
| `retentionConfig.retentionType` | string | `DURABLE` | `DURABLE`: Durable and in-memory caching enabled (default); `EPHEMERAL`: Durable caching off, in-memory caching on. Applies only while `disableCache` isn't `true`. |
| `disableCache` | boolean | — | `true`: implicit caching (in-memory and durable) off, whatever `retentionConfig` says; explicit caches are not covered. |

## Notes

- Retention scenarios and the action for zero data retention:
  - Prompt logging for abuse monitoring for Google models: Retention: Google may log prompts to detect potential abuse and violations of its Acceptable Use Policy and Prohibited Use Policy (Section 4.3 "Generative AI Safety and Abuse" of the Google Cloud Platform Terms of Service); only customers whose use of Google Cloud is governed by the Google Cloud Platform Terms of Service are subject to it (the source lists no ZDR action for this item). The abuse monitoring page (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring, retrieved 2026-11-26) gives this Section 4.3 process only for Google models not designated as Google Frontier Models or Advanced AI (flagged prompts kept for up to 90 days; customers with a Google Cloud Master Agreement exempt by default); Google Frontier Models follow Section 34 of the Service Specific Terms (prompts and responses logged inside the customer's environment for up to 30 days). See the abuse monitoring page in the safety-responsible-ai category and check which applies under your contract
  - Prompt and response logging for abuse monitoring for Advanced AI models: Retention: Certain models or features may be subject to additional prompt and response logging (Advanced AI Safety Addendum); Action for ZDR: Zero data retention may not be possible when using some Advanced AI features; contact your account team
  - Grounding with Google Search: Retention: Queries derived from End User prompts and contextual information stored for up to three (3) days; Action for ZDR: No way to disable the storage; for ZDR the source recommends Web Grounding for Enterprise (not in the official docs: that covers the grounding service; the model's items in this list and caching still apply)
  - Grounding with Google Maps: Retention: Prompts, contextual information and generated output stored for thirty (30) days; Action for ZDR: No way to disable the storage (not in the official docs: don't use it for workloads that require ZDR)
  - Request-response logging: Retention: Disabled by default; enabled per model, per project; writes certain requests and responses to a designated BigQuery table; Action for ZDR: Do not enable it
  - Interactions API: Retention: With `store = true`, stores user data (prompts, responses, conversation state); `store` defaults to `true` for all models; Action for ZDR: Set `store = false` explicitly in your API requests
  - CodeMender session data: Retention: Session state stored encrypted in Spanner for up to seven (7) days from session creation; cleared within seconds at a terminal state, the remaining session record is deleted at the seven-day TTL; Source: "Customers can delete a session (removing all associated data) before the TTL expires." Not in the official docs: the session data has been stored by then, so deleting it shortens retention and isn't zero data retention; don't use it for workloads that require ZDR
  - Deep Research agent session data: Retention: Prompts and session data (search results, generated images) stored via the Interactions API for seven (7) days, encrypted at rest; Source: "Customers can delete a session (removing all associated data) before the TTL expires. This feature cannot be disabled when using the Deep Research agent." Not in the official docs: storage can't be turned off, and deleting shortens retention and isn't zero data retention; don't use this agent for workloads that require ZDR
  - Agent Platform Sandbox Snapshots: Retention: Snapshots stored only for the duration of the Sandbox TTL; Action for ZDR: Don't use the Sandbox API
  - Explicit context caches (`cachedContents`): Retention: until the cache expires (60 minutes by default, no maximum) or is deleted; Action for ZDR: don't create explicit caches, and list the existing `cachedContents` in each location you use and delete them. The context caching overview page (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-overview, retrieved 2026-11-25): "To prevent cache data retention, disable implicit caching and avoid creating explicit caches."
  - Session resumption for Gemini Live API: Retention: Disabled by default; when enabled in the API request, cached text, video and audio prompt data and model outputs stored for up to 24 hours (reconnect within 24 hours); Action for ZDR: Do not enable it
- Implicit data caching tiers (Google models):
  - In-memory caching: Default: Enabled by default for supported Gemini models; Storage and lifetime: Stored only in memory, not at rest; scoped to your project and never served to another project; deleted no later than 24 hours after it's written; processed in the region that serves the request
  - Durable caching: Default: Enabled by default for supported Gemini models; Storage and lifetime: Stored at rest and encrypted with Google default encryption; scoped to your project; deleted no later than 24 hours after it's written, often sooner; stays within the selected location and its Data Residency requirements with a regional or multi-regional endpoint; with the global endpoint, requests and cached data can be served from any region
- Cached data (both tiers) is used only to serve your requests faster and is never used to train or fine-tune models. CMEK isn't supported for durable caching (so the CMEK "Yes" of a Context caching row in [security-controls.md](./security-controls.md) doesn't cover it).
- To disable durable caching across your organization rather than per project, contact your account team. Disabling or re-enabling caching applies to all Google Cloud regions.
- Re-enabling implicit caching: the source shows a `PATCH` to `.../cacheConfig` with `"disableCache": false`; that block is not repeated here. Adapted from the official docs: the source's bodies for turning durable caching off or on also send `"disableCache": false` without an update mask, which turns implicit caching back on if it was off; here they omit it and use `updateMask=retention_config` ("Fields not covered by the mask keep their stored value", Discovery `aiplatform.v1`, `projects.updateCacheConfig`). Try cache setting changes in a disposable project first, because they change project-wide behaviour.
- OpenAI flagship models (OpenAI GPT Astra, Sol, Terra and Luna families, designated Advanced AI under the Advanced AI Safety Addendum): ZDR is available on an approved project basis but is off by default and configured at the Google Cloud project level. Existing ZDR approvals for the direct OpenAI API don't apply to Agent Platform, and `store: false` in Responses API requests doesn't enable ZDR on Agent Platform. The source (this page, specific to OpenAI flagship models): "By default, Google Cloud logs prompts, file inputs, and responses for up to 30 days in Google-owned storage in the `us` multi-region for safety and abuse monitoring." Source inconsistency: the abuse monitoring page's general rule for "Non-Google Advanced AI models" says this data "is stored in the same region or multi-region selected by the customer for their project" (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/abuse-monitoring, retrieved 2026-11-26), while this page gives the `us` multi-region for OpenAI flagship models; so don't assume either location: confirm the one that applies under your contract (the abuse monitoring page in the safety-responsible-ai category). When ZDR is approved, requests are processed in real time without writing prompts, file inputs or responses to persistent disk, volatile RAM-only prompt caching is evicted within 24 hours, and operational and billing metadata (such as token counts and latency telemetry) are still recorded.
- Request and verify OpenAI ZDR: contact your Google Cloud account team with the project IDs and numbers; after OpenAI approves, the configuration is distributed to all serving infrastructure within 24 hours. In Model Garden, the model page for an enabled OpenAI model in the approved project shows a **Zero Data Retention active** banner; then 30-day safety logging is disabled and acceptance of the Advanced AI Safety Addendum is no longer required.
- Source inconsistency: the source introduces the agent products with "To achieve zero data retention for agent products, customers must adhere to the following conditions and retention schedules for each product", but for CodeMender and Deep Research it gives only deletion of data that is already stored.
- The source states that the retention scenarios above apply to all managed models on Agent Platform, including GA and pre-GA models.
- Adapted from the official docs: the source writes the get-config and turn-off-all-caching commands with a shell prompt (`$ curl -X GET \`) and puts the JSON responses in the same `bash` block, runs `gcloud config set project PROJECT_ID`, which changes the active gcloud configuration, and repeats the `curl` command for durable caching; here the prompt and the `config set` are removed, each response is a separate `text` block, and the durable caching requests are shown as bodies.
- Discovery (`aiplatform.v1`, `projects.updateCacheConfig`, `updateMask`): if the mask is omitted, "`disable_cache` is always covered: it is a bare `bool`, so the server cannot tell a request that omits it from one that sets it to `false`". `retentionConfig` "is covered only when the request carries it".
- Roles required: viewer, user or admin to read the cache setting; `roles/aiplatform.admin` to change it.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body` or `--globoff` (no `{}[]` globbing).
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth application-default print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs.
- Role scope (not in the official docs): the roles on this page are granted on the project unless stated otherwise, and project-level grants apply to all resources in the project.

## Related

- [data-residency.md](./data-residency.md)
- [security-controls.md](./security-controls.md)
- [cmek.md](./cmek.md)
