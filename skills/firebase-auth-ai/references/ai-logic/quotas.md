---
source: https://firebase.google.com/docs/ai-logic/quotas
---

# Rate limits and quotas

Rate limits (quotas) regulate how many Gemini API requests you can make in a given timeframe. They depend on your Gemini API provider, and Firebase AI Logic also lets you set "per user" rate limits.

## Signature / Usage

For the Agent Platform Gemini API, capacity is per model and per region, so you might consider setting the location to avoid hitting capacity limits unexpectedly ([Locations](./locations.md)).

Snippet taken from <https://firebase.google.com/docs/ai-logic/locations>

```javascript
// ...

// Initialize FirebaseApp

// Initialize the Agent Platform Gemini API backend service (formerly branded Vertex AI).
// For the `AgentPlatformBackend` syntax, the default location is `global`, so
// specifying a location is usually optional since most models are supported in `global`.
const ai = getAI(firebaseApp, { backend: new AgentPlatformBackend('LOCATION') });

// ...
```

## Options / Props

| | Gemini Developer API | Agent Platform Gemini API |
| --- | --- | --- |
| Limit model | Rate limits measured in RPM, RPD, TPM, TPD | No preset rate limit for Gemini models: [dynamic shared quota (DSQ)](https://cloud.google.com/vertex-ai/generative-ai/docs/dynamic-shared-quota) |
| 429 cause | Exceeding any of your limits, or exhausted model capacity | Exhausted capacity: `Vertex AI is overloaded. Please try again later.` |
| Getting more | On a "paid tier", [request a rate limit increase](https://ai.google.dev/gemini-api/docs/rate-limits#request-rate-limit-increase) | No quota increase request for traffic growth; consider [provisioned throughput](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/provisioned-throughput) |

| Firebase AI Logic API "per user" limit | Value |
| --- | --- |
| Unit | "Generate content requests" per user, per region, per minute (RPM); **not** per model |
| Default | 100 RPM per user |
| Scope | All users, at project level, across all applications and IP addresses of the Firebase project |
| Applies to | Any call that specifically comes from a Firebase AI Logic SDK |
| Permission to change | `serviceusage.quotas.update` (included by default in the Owner and Editor roles) |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/quotas (retrieved 2026-12-23)
- Snippet note: the snippet shows the location setting that the quotas page suggests for Agent Platform; it is not a rate limit API.

### Gemini Developer API rate limits

- See the [rate limits for the Gemini Developer API](https://ai.google.dev/gemini-api/docs/rate-limits).
- **Caution:** the listed limits are the *maximum* the API supports. The actual maximum quota for your project and model depends on several factors (for example, the standing of your linked Cloud Billing account and overall system capacity).
- Exceeding any one dimension triggers a 429 quota-exceeded error: with an RPM limit of 20, a 21st request within a minute fails even if TPM and other limits are not exceeded.
- Limits apply at the project level, to all applications and IP addresses of the Firebase project. They vary by model, some apply only to specific models, and experimental and preview models are more restricted.

### Agent Platform capacity

- DSQ distributes available capacity among all customers using that model and region. Requests are served as long as capacity is available. See [error code 429](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/deploy/error-code-429).
- For high availability and predictable service levels in production, consider provisioned throughput.

### "Per user" limit

- Besides your Gemini API provider, your project needs the [Firebase AI Logic API](https://console.cloud.google.com/apis/library/firebasevertexai.googleapis.com?project=_) enabled (a gateway between the client SDKs and the provider); it is enabled when you first set up Firebase AI Logic.
- Use its rate limit as your app's per-user limit: high enough for one user of your AI features, without letting a single user overwhelm the provider limits that all users share.
- The default 100 RPM is set quite high; adjust it to your app's actual needs.
- You cannot set a limit for a specific user or group of users. Exception noted by the official page: with Agent Platform, if your app directs users to different regions (for example with [Remote Config](./solutions-remote-config.md)), you could set a specific limit for users in a region.
- The limits of your Gemini API provider take precedence over the Firebase AI Logic API.

### Adjust the per-user limit

1. In the Google Cloud console, open the [Firebase AI Logic API](https://console.cloud.google.com/apis/library/firebasevertexai.googleapis.com?project=_) page and click **Manage**.
2. Lower on the page, click the **Quotas & System Limits** tab.
3. Filter to the quotas of interest, such as capability and region, for example `Generate content requests` + `Dimension:region:asia`. Create the `Dimension` filter with the filter tooling, not by copy-pasting. The `(default)` quota row does not apply to Firebase AI Logic.
4. Select the checkbox of each quota, then use the menu at the end of the row and select **Edit quota**.
5. In the **Quota changes** form, enter the increased quota in **New value** (project level, shared by all applications and IP addresses), complete other fields, click **Done**, then **Submit request**.

## Related

- [Pricing](./pricing.md)
- [Locations](./locations.md)
- [Production checklist](./production-checklist.md)
