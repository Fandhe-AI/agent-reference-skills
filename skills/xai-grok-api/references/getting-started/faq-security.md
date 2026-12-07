---
source: https://docs.grok.com/developers/faq/security
---

# FAQ - security

Data retention, `safety_identifier`, Zero Data Retention (ZDR), regional processing, watermarking, compliance, audit logs and API key hygiene.

## Signature / Usage

```bash
curl https://api.x.ai/v1/responses \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "grok-4.7",
    "input": "What is the meaning of life?",
    "safety_identifier": "a1b2c3d4e5f6..."
  }'
```

## Options / Props

### Features not supported with ZDR

| Feature | Why it is unavailable under ZDR |
| --- | --- |
| **Per-API-key request logging** | Recording the full request and response for each API key so you can review them in the Console. Under ZDR, request and response logs are not retained, and any existing per-key request-logging flags are cleared when ZDR is enabled. |
| **Stateful Responses API** | A mode where SpaceXSI stores your conversation server-side so you can continue it later by referencing a previous response. That history cannot be stored under ZDR (`store_messages`, `previous_response_id`), so the client must store conversation history on the client side instead. Please remember to enable `use_encrypted_content` for agentic tool-calling state. |
| **Files API** | Lets you upload a file to SpaceXSI once and reference it by `file_id` across later requests. Uploaded files are stored server-side, so under ZDR new uploads and `file_id` attachments are blocked. Existing files can still be viewed and deleted. |
| **Collections API** | Stores your documents on SpaceXSI so Grok can search and retrieve from them (RAG). Those documents must be stored to be retrieved, which ZDR does not allow. Existing collections can still be viewed and deleted. |
| **Batch API** | Processes large sets of requests asynchronously at a discounted price. Batched requests are stored until they are processed, so the Batch API is unavailable under ZDR. |
| **Deferred completions** | Return a request ID right away and let you fetch the result later instead of holding the connection open. That result is stored until you retrieve it, which ZDR does not permit. Concurrent client-side requests (for example via `AsyncClient`) are unaffected. |
| **Stored image and video outputs** | Image and video generation can have SpaceXSI host the generated media and return it as a `file_id` or URL. Under ZDR there is no SpaceXSI-side output storage: no `file_id` inputs and no stored outputs. For images, return base64 or supply your own pre-signed upload URLs in `output.upload_urls` (one per image, required for deferred image requests). For video, you must supply your own `output.upload_url`. In both cases SpaceXSI uploads the result to your URL via HTTP `PUT` and stores nothing itself. Image generation is also limited to `grok-imagine` models and excludes agentic image generation. The Console video playground asks for a pre-signed upload URL before each video it generates, plus an optional pre-signed view URL to watch the video. |
| **Voice Agent Builder call history** | Keeps a recording and transcript of each call so you can review it in the Grok Console. Under ZDR, neither is stored, and the Insights tab and post-call notifications are unavailable. Agents, tools, and connectors (including custom MCP servers) still work. |

## Notes

### Does SpaceXSI train on customers' API requests?

SpaceXSI never trains on your API inputs or outputs without your explicit permission. By default, all API requests and responses are stored on our servers (encrypted at rest) for 30 days for auditing purposes in the event of suspected abuse or misuse. SpaceXSI does not train on this data, and it is automatically deleted after 30 days.

### How do I identify which of my end users caused a policy violation?

Send a `safety_identifier` with each request. It is an opaque, stable string that your application assigns to the end user behind the request; end users never choose it themselves. When a request violates our usage policies, SpaceXSI can attribute it to that identifier instead of to your whole API key, and reference that identifier when it contacts you. The field is the same as OpenAI's `safety_identifier`.

Hash it: send a hash of your internal user ID or another opaque value, never an email address, phone number, or display name. SpaceXSI does not validate the format.

`safety_identifier` is accepted on Chat Completions, the Responses API (including streaming and WebSocket mode), deferred chat completions, the Batch API, and the gRPC `GetCompletionsRequest`. The legacy `user` field is still accepted for compatibility; `safety_identifier` is the documented field going forward.

If you run a gateway or platform that routes many end users through one API key (OpenRouter, Vercel AI Gateway, and similar), set `safety_identifier` per end user so an abuse report can be scoped to that user rather than to your key.

### What is zero data retention (ZDR)?

**For most customers, we do not recommend enabling ZDR**. ZDR disables important API features that depend on stored data, including the stateful Responses API, Files and Collections, and the Batch API. Because content deleted under ZDR can never be recovered or produced by SpaceXSI, only enable it when your compliance requirements truly demand it. For most teams, the default 30-day retention is the better choice.

- **No storage of prompts:** ZDR ensures that API request inputs and outputs are never persisted to disk. The 30-day audit retention does not apply to ZDR-enabled teams.
- **Applied at a team level:** If enabled, ZDR is team-wide. There is no ability to enable ZDR for specific API keys.
- **Self-serve:** Where available, a team admin can turn it on or off directly from the Grok Console. When enabled, it applies to every API key on the team.

How to enable ZDR (team admins):

1. Sign in to the Grok Console as a team admin and select the team you want to change in the team picker.
2. Delete any existing Files and Collections for that team. The Console blocks Enable while stored files or collections remain.
3. Open **Team Settings** and find the **Zero Data Retention (ZDR)** row, then click **Enable**.
4. Review the acknowledgments in the confirmation dialog, including that deleted User Content cannot be recovered, and accept the Enterprise Terms and Privacy Policy. Click **Enable** to confirm.

Once enabled, ZDR applies automatically to all API requests made with that team's API keys — no code changes are required. To turn it off later, use the same row and choose **Disable**. If you do not see the ZDR option, you may not be a team admin, self-serve ZDR may not be enabled for your environment yet, or your team may be on a negotiated Enterprise Customer Agreement that governs retention separately — contact sales@x.ai.

How to check that ZDR is enabled: the **Active** badge in Team Settings; a **ZDR** badge in the Grok Console team picker; an `x-zero-data-retention` response header set to `"true"` or `"false"`; administrative events still appear in the Console audit log but the content of API requests and responses does not.

### Grok Build TUI

If you are using the Grok Build TUI with ZDR enabled, no trace or code data is retained. Without ZDR, privacy settings are available as a slash command (`/privacy`) and in settings (`/settings`). You can disable code data retention with these settings, even if ZDR is not enabled. On using the Grok Build TUI, you will also see a screen to allow retention of data to improve the product and model, with a setting to change your choice.

### Grok.com build mode

In the Build mode in grok.com or via the mobile apps, chats and build sessions are retained for product functionality in order to allow developing and publishing apps across multiple sessions. Private Chats on grok.com and mobile are not available for Build mode currently. If the "improve the model" toggle is enabled from grok.com or mobile data controls settings, these chats and build sessions, including data from created apps, may be used for product and model improvements.

### Can I keep my data in the United States?

The default endpoint, `https://api.x.ai`, does not guarantee a processing region. To keep API request handling, model inference, moderation, and retained request data in the United States, use the US regional endpoint, `https://us.api.x.ai/v1`. It currently serves only `grok-4.7` and `grok-4.6`, with no image generation or video generation APIs, and its token prices are 10% higher than global rates. Files, Collections, server-side tools, and the network path from your systems to the endpoint are outside the guarantee. See Regional Endpoints (https://docs.grok.com/developers/advanced-api-usage/regions).

### Is audio from the voice APIs watermarked?

Yes. Audio generated by Text to Speech and Speech to Speech, including custom voices, is watermarked with AudioSeal (https://github.com/facebookresearch/audioseal), an inaudible watermark embedded directly in the audio to help identify it as synthetic speech.

### Compliance

- HIPAA: to inquire about a Business Associate Agreement (BAA), complete the BAA Questionnaire (https://x.ai/legal/baa).
- We are SOC 2 Type 2 compliant. Customers with a signed NDA can refer to the Trust Center (https://trust.x.ai/).

### Do you have audit logs?

Team admins are able to view an audit log of user interactions, listing all of the user interactions with the API server, at Grok Console -> Audit Log (https://console.x.ai/team/default/audit). The admin can search by Event ID, Description, or User, and filter by date range.

### How can I securely manage my API keys?

Treat your Grok API keys as sensitive information, like passwords or credit card details. Do not share keys between teammates. Store keys securely using environment variables or secret management tools. Avoid committing keys to public repositories or source code. Rotate keys regularly. If you suspect a compromise, log into the Grok Console, ensure you are viewing the correct team (API keys are tied to specific teams), open the "API Keys" section, click the vertical ellipsis next to the key, select "Disable key" or "Delete key", then click "Create API Key" and update your applications. SpaceXSI partners with GitHub's Secret Scanning program to detect leaked keys; if a leak is found, the key is disabled and you are notified via email.

- The Grok Build TUI mentioned here is xAI's coding agent (xai-grok-build skill), distinct from Claude Code, OpenAI Codex and OpenCode.
- Source: https://docs.grok.com/developers/faq/security (retrieved 2026-12-07)

## Related

- [FAQ - general](./faq-general.md)
- [Pricing](./pricing.md)
- [Debugging errors](./debugging.md)
