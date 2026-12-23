---
source: https://firebase.google.com/docs/ai-logic/context-caching
---

# Context caching

Context (content) caching stores large repeated input such as long text, audio, or video so later requests can reuse it, reducing latency and cost. Implicit caching is automatic; explicit caching is created and managed by you and, with Firebase AI Logic, is used only through server prompt templates.

## Signature / Usage

| Mechanism | Behavior |
| --- | --- |
| Implicit | Enabled by default on most Gemini models; savings are passed on automatically on a cache hit, but not guaranteed |
| Explicit | Not enabled by default; optional and manual on most models, usually saves cost |

To improve implicit cache hits, put large, common content at the beginning of the prompt and send requests with a similar prefix close together.

### 1. Create the explicit cache (server side)

Use the [Agent Platform REST API](https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.cachedContents). The commands assume you are logged in to the `gcloud` CLI (`gcloud init` or `gcloud auth login`); Cloud Shell in the Firebase console is recommended.

Not in the official caching page: if the location is `global`, use the host `aiplatform.googleapis.com` instead of `${LOCATION}-aiplatform.googleapis.com` in every command on this page (see Notes).

Adapted (not in the official docs): the URL is quoted.

```bash
PROJECT_ID="PROJECT_ID"
MODEL_ID="GEMINI_MODEL"  # for example, gemini-3.8-flash
LOCATION="LOCATION"  # location for both the cache and the model
MIME_TYPE="MIME_TYPE"
CACHED_CONTENT_URI="CLOUD_STORAGE_FILE_URI"  # must be a Cloud Storage URI
CACHE_DISPLAY_NAME="CACHE_DISPLAY_NAME"  # optional
TTL="CACHE_TIME_TO_LIVE"  # optional (if not specified, defaults to 3600s)

curl \
-X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
"https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/cachedContents" \
-d @- <<EOF
{
  "model":"projects/${PROJECT_ID}/locations/${LOCATION}/publishers/google/models/${MODEL_ID}",
  "contents": [
    {
      "role": "user",
      "parts": [
        {
          "fileData": {
            "mimeType": "${MIME_TYPE}",
            "fileUri": "${CACHED_CONTENT_URI}"
          }
        }
      ]
    }
  ],
  "displayName": "${CACHE_DISPLAY_NAME}",
  "ttl": "${TTL}"
}
EOF
```

The response contains a fully qualified resource `name`, unique to the cache; its last segment is the cache ID.

### 2. Reference the cache in a server prompt template

Put the full `name` (not the optional display name) in the `cachedContent` property of a [server prompt template](./server-prompt-templates-get-started.md):

```handlebars
{{cachedContent name="YOUR_CACHE_RESOURCE_NAME"}}

{{role "user"}}
{{userPrompt}}
```

For example:

```handlebars
{{cachedContent name="projects/861083271981/locations/global/cachedContents/4545031458888089601"}}

{{role "user"}}
{{userPrompt}}
```

`name` can also be a [dynamic input variable](https://firebase.google.com/docs/ai-logic/server-prompt-templates/syntax-and-examples#gemini-input-variables), such as `{{cachedContent name=someVariable}}`, so your app passes the cache name in the request.

### 3. Use the template from your app

Adapted (not in the official docs): `userPrompt` is passed, because the template above uses it.

```javascript
// ...

// Initialize the Agent Platform Gemini API backend service (formerly Vertex AI).
// Make sure to specify the same location as the server prompt template and the cache.
const ai = getAI(app, { backend: new AgentPlatformBackend('LOCATION') });

// Create a `TemplateGenerativeModel` instance
const model = getTemplateGenerativeModel(ai);

const result = await model.generateContent({
  // Specify your template ID.
  templateId: 'TEMPLATE_ID',
  // Provide the values for any input variables required by your template.
  templateVariables: {
    userPrompt: 'YOUR_USER_PROMPT',
  },
});

const response = result.response;
const text = response.text();
```

The request fails with `Explicit content cache doesn't exist` if the cache `name` in the template is invalid, if the locations do not match across all components, or if the cache has expired.

### Manage explicit caches

Manage caches with the same Agent Platform REST API. List the caches in a location:

Adapted (not in the official docs): the URL is quoted.

```bash
PROJECT_ID="PROJECT_ID"
LOCATION="LOCATION"

curl \
-X GET \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
"https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/cachedContents"
```

Get a cache's metadata (`name`, `model`, `display_name`, `usage_metadata`, `create_time`, `update_time`, `expire_time`). The cached content itself cannot be retrieved or viewed.

Adapted (not in the official docs): the URL is quoted.

```bash
PROJECT_ID="PROJECT_ID"
LOCATION="LOCATION"
CACHE_ID="CACHE_ID"  # the final segment in the `name` of the cache

curl \
-X GET \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
"https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/cachedContents/${CACHE_ID}"
```

Update the TTL:

Adapted (not in the official docs): the URL and the variable in the request body are quoted.

```bash
PROJECT_ID="PROJECT_ID"
LOCATION="LOCATION"
CACHE_ID="CACHE_ID"  # the final segment in the `name` of the cache
TTL="CACHE_TIME_TO_LIVE"

curl \
-X PATCH \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json; charset=utf-8" \
"https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/cachedContents/${CACHE_ID}" -d \
'{
  "ttl": "'"${TTL}"'"
}'
```

Or set an absolute expiration time:

Adapted (not in the official docs): the URL and the variable in the request body are quoted.

```bash
PROJECT_ID="PROJECT_ID"
LOCATION="LOCATION"
CACHE_ID="CACHE_ID"  # the final segment in the `name` of the cache
EXPIRE_TIME="ABSOLUTE_TIME_CACHE_EXPIRES"

curl \
-X PATCH \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json; charset=utf-8" \
"https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/cachedContents/${CACHE_ID}" -d \
'{
  "expire_time": "'"${EXPIRE_TIME}"'"
}'
```

**Caution:** before deleting a cache, make sure no server prompt template or app request uses it. A deleted cache cannot be recovered. Deleting it does not delete the source content that was cached.

Adapted (not in the official docs): the URL is quoted.

```bash
PROJECT_ID="PROJECT_ID"
LOCATION="LOCATION"
CACHE_ID="CACHE_ID"  # the final segment in the `name` of the cache

curl \
-X DELETE \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
"https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/cachedContents/${CACHE_ID}"
```

## Options / Props

| Field | Description |
| --- | --- |
| `ttl` | Seconds and nanoseconds the cache lives after creation or after a `ttl` update, for example `7200s`. Updating it updates `expireTime`. Default 1 hour; no minimum or maximum |
| `expire_time` | Absolute expiration `Timestamp`, such as `2024-06-30T09:00:00.000000Z` |
| `cachedContentTokenCount` | In `response.usageMetadata`: number of input tokens served from the cache, for implicit and explicit caching |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/context-caching (retrieved 2026-12-23)
- Adapted: the official commands leave the URL, `$TTL`, and `$EXPIRE_TIME` unquoted, so the shell would split or expand unusual values. The official app example passes `templateVariables: {}` although its template contains `{{userPrompt}}`; the [templates syntax page](https://firebase.google.com/docs/ai-logic/server-prompt-templates/syntax-and-examples) says to provide the values for any input variables that the template requires.
- Host for `global`: the official caching page builds `${LOCATION}-aiplatform.googleapis.com` even in its `LOCATION="global"` example, but the [Agent Platform locations page](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations) says to use `https://aiplatform.googleapis.com` for the global endpoint.

### Supported models and size limits

- Implicit caching only (no explicit caching): `gemini-helium`, `gemini-4-hydrogen`, `gemini-4-neon`, `gemini-4-argon`, `gemini-4-carbon`.
- Also supported: `gemini-3.8-flash`, `gemini-3.5-flash-lite` (and the older `gemini-3.1-flash-lite`). Older general-use Gemini 3.x Flash models also support caching but are no longer recommended (upcoming shutdowns or automatic routing).
- Media-generating models, such as `gemini-nano-banana-3`, do not support context caching.
- Minimum cached tokens: Gemini Helium, 4 Hydrogen, 4 Neon, 4 Carbon, and 4 Argon need 4096 (Gemini Developer API) or 6144 (Agent Platform Gemini API); Gemini Pro models 4096; Gemini Flash models 1024. The maximum is set by the model's context window.
- The maximum content you can cache with a blob or text is 10 MB.

### Explicit cache requirements

- **Important:** Firebase AI Logic can access explicit caches only through [server prompt templates](./server-prompt-templates-get-started.md).
- **Important:** Firebase strongly recommends using explicit caches only with the Agent Platform Gemini API (formerly Vertex AI), so that you do not have to use, or accidentally expose, a Gemini API key when creating and managing them. Firebase states it is working on improving this workflow.
- A cache is specific to a Gemini API provider, a model, and (on Agent Platform) a location. The app request must use the same provider and model, and the cache location must match the [template location](./server-prompt-templates-advanced-workflows.md) and the [location where you access the model](https://firebase.google.com/docs/ai-logic/locations).
- After creation, only the TTL or expiration time can be changed.
- You can cache any [supported input file MIME type](./input-file-requirements.md), or just text in the creation request.
- A cached file must be given as a Cloud Storage URI, not a browser or YouTube URL.
- File access restrictions are checked only at cache creation, not again at request time. Make sure all cached data is suitable for any user whose request includes the cache.
- System instructions and tools (code execution, URL context, Grounding with Google Search or Google Maps) must be configured in the cache itself, not in the template or app request. This page says that server prompt templates do not yet support function calling or chat, but the official templates guide links to [multi-turn guidance](https://firebase.google.com/docs/ai-logic/server-prompt-templates/multi-turn-interactions) for both; check that page before you combine them with a cache.
- Explicit caches interact with implicit caching, which may cache more than the explicit content. To prevent cache data retention, disable implicit caching and do not create explicit caches; see [Enable and disable caching](https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention#enabling-disabling-caching).

### Pricing

- Explicit caching is a paid feature.
- For both implicit and explicit caching, input tokens used to create the cache are billed at the standard input price.
- Explicit caching also has storage costs based on how long caches are stored; implicit caching has none. See [context caching pricing](https://cloud.google.com/gemini-enterprise-agent-platform/generative-ai/pricing#context-caching).
- Referencing an existing explicit cache discounts those input tokens; for Gemini 2.5 and later models the discount is 90%.

## Related

- [Server prompt templates: get started](./server-prompt-templates-get-started.md)
- [Count tokens](./count-tokens.md)
- [Input file requirements](./input-file-requirements.md)
