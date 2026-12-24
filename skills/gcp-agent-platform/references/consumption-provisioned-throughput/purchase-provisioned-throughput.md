---
source: https://docs.cloud.google.com/gemini/platform/models/consumption-options/provisioned-throughput/purchase-provisioned-throughput
---

# Purchase and manage Provisioned Throughput orders

What to consider before subscribing to standard Provisioned Throughput, the permissions to place or view an order, and how to place, view, change, restructure and check the status of orders in the Google Cloud console. Single Zone Provisioned Throughput is purchased through your Google Cloud account representative.

## Signature / Usage

Ordering is done in the Google Cloud console (Provisioned Throughput page, **New order**). Once the order is Active, requests in the ordered region consume it by default. The following request pins a call to Provisioned Throughput.

Host and path (not in the official docs): the REST URLs on this page use the regional host `LOCATION-aiplatform.googleapis.com` with the same region in the path (`locations/LOCATION`); use the region of your order for both. For `global`, use the host with no prefix (see the locations page quote below); for `us` or `eu` the multi-region host with `locations/us` or `locations/eu` (the Priority PayGo page: "For REST requests, you must also replace the `aiplatform.googleapis.com` hostname with `aiplatform.us.rep.googleapis.com` or `aiplatform.eu.rep.googleapis.com`"). The locations page says "When using the global endpoint, use `https://aiplatform.googleapis.com/v1/projects/${GOOGLE_CLOUD_PROJECT}/locations/global/publishers/google/models/${MODEL_ID}:generateContent` instead of a service endpoint prepended with `https://${GOOGLE_CLOUD_LOCATION}-aiplatform.googleapis.com`." (https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations).

Adapted (not in the official docs): the trailing `# Options: dedicated, shared` comment after the `\` continuation broke the command, and the undefined `$URL` is replaced by the path of the API-key example on the use-provisioned-throughput page with the regional host (`https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent`; for `global`, see the line above), so the token goes only to that Google Cloud API host; replace `PROJECT_ID`, `LOCATION` and `MODEL_ID`. The block is borrowed from the use-provisioned-throughput page. Also added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "Content-Type: application/json" \
  -H "X-Vertex-AI-LLM-Request-Type: dedicated" \
  "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent" \
  -d '{"contents": [{"role": "user", "parts": [{"text": "Hello."}]}]}' )
```

### Place a standard order (console steps)

To only review the steps, stop at the estimate or confirmation screen, and submit only if the cost is approved: "you can't cancel the order in the middle of your term", and "term fees are not cancelable for the duration of the term and will apply regardless of actual usage or if the model is discontinued".

1. Provisioned Throughput page, **New order**; enter an **Order name**, select the **Model** and **Region**.
2. **Estimation tool**: select the model, enter the model-specific inputs, review the estimated GSUs and monthly prices, then **Use calculated**; optionally modify **Number of generative AI scale units (GSUs) per month**.
3. Select the **Term**, optionally a **Start date and time**, and a **Renewal** option; **Continue**.
4. Review price and throughput, enter `CONFIRM` in **Purchase confirmation**, then **Submit order**.

## Options / Props

### Role and permissions

| Role / permission | Description |
|---|---|
| `roles/aiplatform.provisionedThroughputAdmin` | Full access to manage Agent Platform Provisioned Throughput |
| `aiplatform.provisionedThroughputs.create` | Submit a new Provisioned Throughput order |
| `aiplatform.provisionedThroughputs.get` | View a specific Provisioned Throughput order |
| `aiplatform.provisionedThroughputs.list` | View all Provisioned Throughput orders |
| `aiplatform.provisionedThroughputs.update` | Modify a Provisioned Throughput order |
| `aiplatform.provisionedThroughputs.cancel` | Cancel a pending order or pending update |

### Terms

| Term | Notes |
|---|---|
| 1 week | Available only for Google models; no automatic renewal (the renewal option is available only for the terms below) |
| 1 month | Renewal option available |
| 3 months | Renewal option available |
| 1 year | Renewal option available |

### Estimation tool inputs

| Model | Inputs |
|---|---|
| Gemini 3 Pro, Gemini 2.5 Pro, Gemini 2.5 Flash, and Gemini 2.5 Flash-Lite | Estimated queries per second requiring assurance; Input tokens per query; Input image tokens per query; Input video tokens per query; Input audio tokens per query; Average cache hit %; Output response text tokens per query; Output reasoning text tokens per query |
| Gemini 3 Pro Image | Estimated queries per second requiring assurance; Input tokens per query; Input image tokens per query; Output response text tokens per query; Output reasoning text tokens per query; Output image tokens per query |
| Gemini 2.5 Flash Image | Estimated queries per second requiring assurance; Input tokens per query; Input image tokens per query; Output response text tokens per query; Output image tokens per query |
| Gemini 3.8 Live | Expected number of concurrent sessions; Expected session duration (seconds); Average number of turns per session; Maximum context length (tokens); Average input text tokens per turn; Average input audio tokens per turn; Average input image/video tokens per turn; Average output text tokens per turn; Average output audio tokens per turn; Output video avatar enabled |
| Gemini 2.5 Flash with Gemini Live API native audio | Estimated queries per second requiring assurance; Input tokens per query; Input image tokens per query; Input video tokens per query; Input audio tokens per query; Session memory (cached) tokens per query; Output response text tokens per query; Output audio tokens per query |
| Gemini 2.5 Flash with Gemini Live API | Estimated queries per second requiring assurance; Input tokens per query; Input image tokens per query; Input video tokens per query; Input audio tokens per query; Session memory (cached) tokens per query; Output response text tokens per query; Output audio tokens per query |
| Veo 3.1 and Veo 3.1 Fast | Frequency: specify how often outputs are generated, in seconds. This isn't the latency.; Output video seconds per query: enter the total requested video seconds. For example, 12 seconds represents the sum of `3x4` or `2x6` video seconds.; Output video+audio seconds per query: enter the total requested video and audio seconds. For example, 12 seconds represents the sum of `3x4` or `2x6` video and audio seconds. |
| Open models | Estimated queries per second requiring assurance; Input tokens per query; Input image tokens per query (for open models that support image input); Output response text tokens per query |

### Order change rules by status

| Order status | Action | Note |
|---|---|---|
| Pending review | You can cancel your order. | If you have additional changes to your order, then cancel the pending order, and place a new order. |
| Approved | You can't modify your order. | The order is awaiting activation. You can't make changes to your order at this time. |
| Active | You can make the following changes only if the order doesn't expire in the next five days or renews automatically: (1) Increase GSUs on existing orders. An increase in GSUs is applied immediately upon approval, regardless of the auto-renewal schedule. (2) Decrease GSUs on existing orders. A decrease in GSUs is applied during auto-renewal for the next term. (3) Enable or disable automatic renewals. (4) Change the model or model version. (5) Change the region. | You can't change an active order if it expires in less than five days and isn't set up to renew automatically. Other conditions: Notes (not in the official docs). |

### Restructure an active Google model order (console: Order details, **Restructure**)

| Action | Result |
|---|---|
| Split Order | Divides one order into two with the same model, region, term, expiration time and renewal policy; the split order is Approved, then Active within 10 minutes; the original order's GSUs are reduced; no loss in service or increase in billing |
| Change scope | Moves the order to another project in the same organization (same model, GSUs, region, renewal policy, term, end date); the new order is Approved, becomes Active within 15 minutes and the original becomes Cancelled |
| Increase term | Supersedes the order with a longer-term new order (same model, GSUs, region, renewal policy); the new order starts in Pending review, and after capacity approval the original becomes Cancelled; no loss of service or double billing |

### Order statuses

| Status | Meaning |
|---|---|
| Pending review | Awaits capacity review; no quota or billing yet; can be cancelled |
| Approved | Approved, shown as `Approved (Awaiting Activation)`; quota and billing start only at Active; can't be modified or cancelled |
| Declined | Couldn't be approved (for example capacity or potentially suspicious activity); never activates, not billed |
| Active | Quota and billing active for the term; can be modified or restructured subject to the change rules |
| Cancelled | User-initiated stop (such as cancelling Pending review) or superseded through Change scope / Increase term; cancelled-before-activation orders aren't billed |
| Terminated | Google halted the active order before term end (for example suspicious activity or policy violation); quota and billing stop |
| Expired | Active order reached term end without renewing; partner model orders, open model orders and Google model orders ended before November 2026 also show Expired when they end |

### Quota adjustment when expecting more than 30,000 QPM

| Field | Value |
|---|---|
| Service | The Agent Platform API |
| Name | `Online prediction requests per minute per region` |
| Service type | A quota |
| Dimensions | The region where you ordered Provisioned Throughput |
| Value | Your chosen online-prediction traffic limit |

## Notes

- Commitment: you can't cancel your order in the middle of your term (you can increase GSUs). If you purchased by mistake or the configuration is wrong, contact your Google Cloud account representative. An active order is billed for its term in whatever project it is in (not in the official docs); Google won't proactively cancel auto-renewal for discontinued models (change the assigned model before the model's discontinuation date).
- Auto-renew: choose at order time; monthly subscriptions can renew automatically each month; weekly terms don't support automatic renewal. The renewal option is available only for 1 month, 3 months or 1 year.
- Changes to auto-renewal, model, model version or region are processed on commercially reasonable efforts, typically within 10 business days. Model changes are limited to a specific publisher (for example Gemini 2.5 Flash to Gemini 2.5 Flash-Lite, but not to Anthropic's Claude 3.5 Sonnet v2). Changing model or version keeps the subscription end date. Changes are available only for online orders for Google models placed through the console; offline orders and open model orders need your account representative; Google model orders can't be changed to open models.
- By default overage is billed as Standard pay-as-you-go; control it per request (see use-provisioned-throughput).
- Start date and time: within two weeks into the future, Google models only (not open models); if omitted the order is processed as soon as capacity is available. If the requested start is too close, the order can be activated after it and the end date is adjusted from the activation date. It isn't guaranteed until the status is Approved.
- Order processing takes from a few minutes to a few weeks depending on size and capacity; you're billed only after the order becomes Active. You can submit multiple Google model orders for the same model and region even when a prior order is Approved or pending.
- Preview models (Pre-GA Offerings Terms): you can purchase Provisioned Throughput for Google preview models only while no GA version has been released. When a GA version appears you can move the order to it (you can't switch back to the preview model) or keep the preview version as long as it is stable.
- Changing an order: in the console you can change an order only while it is `Active`, for a model that supports modifications, not expiring within five days without auto-renewal, and with no pending or approved change request (the source's "When you can't change an order" conditions).
- Cancelling by state: a `Pending review` order can be cancelled (state table: "You can cancel your order."; status list: "You can cancel a pending order in the Google Cloud console"); for an `Approved` order "you can't modify or cancel an approved order in the Google Cloud console"; an `Active` order can't be cancelled in the middle of its term ("you can't cancel the order in the middle of your term").
- Source inconsistency, kept as written: "When you can't change an order" says "You can't change or cancel a Provisioned Throughput order from the Google Cloud console if any of the following conditions apply", including "The order status isn't `Active`.", which would also cover `Pending review`; the state table and the status list allow cancelling a `Pending review` order, and the `aiplatform.provisionedThroughputs.cancel` permission is to "Cancel a pending order or pending update."
- Model IDs and per-model change-time rules are on Supported models and Model versions pages (outside this category). Prices are not copied; see the Provisioned Throughput section of the pricing page.
- Snippet taken from https://docs.cloud.google.com/gemini/platform/models/consumption-options/provisioned-throughput/use-provisioned-throughput (the source page itself has Console steps only).
- Adapted from the official docs: the original line was `-H "X-Vertex-AI-LLM-Request-Type: dedicated" \ # Options: dedicated, shared` followed by `$URL \`; a comment after a line continuation breaks the shell command, and `$URL` is not defined in the source, so the example uses the `generateContent` path of the API-key example on the use-provisioned-throughput page; the source's API-key example uses `https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent`; the examples use that path with the regional host, `https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent`, and the prose gives the `global` URL.
- Source: https://docs.cloud.google.com/gemini/platform/models/consumption-options/provisioned-throughput/purchase-provisioned-throughput (retrieved 2026-11-21; Gemini Embedding order inputs rechecked 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell.
- Role scope (not in the official docs): the roles on this page are granted on the project unless stated otherwise, and project-level grants apply to all resources in the project.
- Active order changes, five-day boundary in the source's words (the Order change rules table cells are the source's): the Active row's Action says "You can make the following changes only if the order doesn't expire in the next five days or renews automatically", its Note says "You can't change an active order if it expires in less than five days and isn't set up to renew automatically.", and "When you can't change an order" says "The order status is `Active`, but it expires in less than five days and isn't configured for auto-renewal." The source doesn't say whether an order that expires in exactly five days can be changed ("in the next five days" versus "in less than five days"), so this page doesn't decide it.
- Change order history (2026-12-11 release note): the **Amendments** tab of the **Order details** page shows when changes were requested, what changed, and the status of each change.
- Order inputs for Gemini Embedding (source, retrieved 2026-12-24): `gemini-embedding-2` (`us` and `eu`) takes queries per second and, per query, input text (0 to 8,192), image (0 to 1,548; PDF pages count here), video (0 to 7,920) and audio (0 to 4,500) tokens, with a total cap of 8,192 input tokens per request; `gemini-embedding-001` is ordered in `us-central1`, `us-east1`, `us-east4`, `europe-west1` or `europe-west4`.

## Related

- [provisioned-throughput.md](./provisioned-throughput.md)
- [use-provisioned-throughput.md](./use-provisioned-throughput.md)
- [error-code-429.md](./error-code-429.md)
