---
source: https://developers.cloudflare.com/workers-ai/models/clef-2/, https://developers.cloudflare.com/workers-ai/models/clef/, https://developers.cloudflare.com/workers-ai/models/clef-flash/, https://developers.cloudflare.com/workers-ai/models/clef-omni/, https://developers.cloudflare.com/workers-ai/models/clairic/
---

# Decision Models (Clef, Clef 2, and Clairic)

Cloudflare-authored "System One"-style models that take a `state` plus typed questions or fields and return probabilities and typed answers instead of free text. They are listed under Text Generation on the Workers AI site.

## Signature / Usage

Snippet taken from https://developers.cloudflare.com/workers-ai/models/clef/.

```ts
export interface Env {
	AI: Ai;
}

export default {
	async fetch(request, env): Promise<Response> {
		const response = await env.AI.run("@cf/cloudflare/clef", {
			model: "clef",
			state: "Checkout has been failing for every customer for the last hour.",
			questions: {
				urgent: {
					type: "noul",
					instructions: "Is this support request urgent?",
				},
				team: {
					type: "choice",
					instructions: "Which team should handle this request?",
					criteria: {
						billing: "Payments, invoices, and refunds",
						technical: "Outages, errors, and configuration",
						sales: "Plans and upgrades",
					},
				},
				severity: {
					type: "score",
					instructions: "How severe is the customer impact?",
					criteria: ["No impact", "Minor", "Major", "Critical"],
				},
			},
		});

		// response.answers.urgent   -> probability the request is urgent
		// response.answers.team     -> chosen team with per-option probabilities
		// response.answers.severity -> probability-weighted score (0 = lowest level)
		return Response.json(response);
	},
} satisfies ExportedHandler<Env>;
```

Snippet taken from https://developers.cloudflare.com/workers-ai/models/clairic/.

```ts
export interface Env {
	AI: Ai;
}

export default {
	async fetch(request, env): Promise<Response> {
		const response = await env.AI.run("@cf/cloudflare/clairic", {
			model: "clairic",
			state: "Invoice INV-2291 from Northwind Supply, issued 2026-09-02, net 30. 4 pallets at $250.00 each, shipping $80.00. Contact: Dana Ruiz, Priya Shah.",
			fields: {
				invoice_number: { type: "text" },
				due_date: {
					type: "date",
					instructions: "Issue date plus the net payment days",
				},
				total: {
					type: "number",
					decimals: 2,
					unit: "USD",
					instructions: "Amount due including shipping",
				},
				contacts: { type: "list", items: "text" },
				po_number: { type: "text", instructions: "Purchase order number" },
				days_to_pay: {
					type: "estimate",
					min: 0,
					max: 120,
					step: 1,
					instructions: "Days after issue until this invoice is paid",
				},
			},
		});

		// response.answers.invoice_number -> exact span of the state, with character offsets
		// response.answers.due_date       -> date worked out from the issue date and terms
		// response.answers.po_number      -> null: the invoice has no PO number
		// response.answers.days_to_pay    -> median and 80% interval (p10 to p90)
		return Response.json(response);
	},
} satisfies ExportedHandler<Env>;
```

## Options / Props

### Models

| Model ID | Provider | Context window | Properties as stated | Unit pricing |
|----------|----------|----------------|----------------------|--------------|
| `@cf/cloudflare/clef-2` | Cloudflare | 65,536 tokens | Vision, Zero data retention; second-generation mixture-of-experts; reads text, JSON, up to 32 images (no audio or video) | $0.24 per M input tokens |
| `@cf/cloudflare/clef` | Cloudflare | 65,536 tokens | Vision, Zero data retention; 27B multimodal | $0.24 per M input tokens |
| `@cf/cloudflare/clef-flash` | Cloudflare | 24,576 tokens | Vision, Zero data retention; fast 9B multimodal | $0.038 per M input tokens |
| `@cf/cloudflare/clef-omni` | Cloudflare | 64,000 tokens | Vision, Zero data retention; 30B mixture-of-experts (3B active); reads text, JSON, images, audio, video | $0.15 per M input tokens |
| `@cf/cloudflare/clairic` | Cloudflare | 65,536 tokens | Vision, Zero data retention; preview model | $0.24 per M input tokens |
| `@cf/cloudflare/clairic-flash` | Cloudflare | 65,536 tokens | Vision, Zero data retention; faster, lower-priced Clairic variant (early research preview); same input schema as Clairic with selector `clairic-flash` | $0.10 per M input tokens |

### Clef family input (`clef`, `clef-2`, `clef-flash`, `clef-omni`)

| Name | Type | Default | Description |
|------|------|---------|-------------|
| model | string | clef-omni (clef-omni page only) | Required. Selector. clef page: pattern `^\s*(clef\|clef-flash)\s*$`, "clef" for `@cf/cloudflare/clef`, "clef-flash" for `@cf/cloudflare/clef-flash`. clef-omni: pattern `^\s*clef-omni\s*$`. clef-2: pattern `^\s*clef-2\s*$`, default "clef-2". |
| state | string or object/array | — | Required. Content to evaluate: a string, or structured data such as records, chat logs, or application state. Long text state is truncated to fit the model's token limit. |
| questions | object | — | Required, 1 to 64 properties. Map of question id to a typed question (`noul`, `choice`, or `score`). Ids may use letters, digits, `_`, `.`, `-` (max 100 chars). Answers are returned under the same ids. |
| images | array | — | clef-2: maxItems 32, 16 MiB total decoded; audio and video are not supported (use clef-omni). clef, clef-flash, clef-omni: maxItems 4. Optional embedded PNG, JPEG, or WebP images placed before the state (clef, clef-flash, clef-omni: 4 MiB and 16 megapixels each, 8 MiB total decoded). Remote URLs are not accepted. Whole request body max 13 MiB (clef, clef-flash). |
| audio | array | — | clef-omni only. maxItems 4; 8 MiB and 300 seconds each. Audio and video together at most 16 MiB decoded. |
| videos | array | — | clef-omni only. maxItems 2; 16 MiB and 60 seconds each, sampled at 2 frames per second. |

Output: `model` (string), `answers` (object keyed by question id), `usage` (object).

### Clairic input (`clairic`, `clairic-flash`)

| Name | Type | Default | Description |
|------|------|---------|-------------|
| model | string | clairic | Required. Pattern `^(clairic\|@cf/cloudflare/clairic)$` (`^(clairic-flash\|@cf/cloudflare/clairic-flash)$`, default `clairic-flash`, for the flash model). |
| state | string | — | The text to read and predict from. Must be non-empty unless images or documents are sent. Text answers are spans of this string. |
| fields | object | — | Required, at least 1 property, no upper limit. Map of field name to a typed field spec. Each prompt (state plus fields) must fit in 65,273 input tokens; input is never truncated and oversized requests are rejected. Unknown keys for a field's type are rejected. |
| images | array | — | maxItems 32. Optional embedded PNG, JPEG or WebP images placed before the state (up to 32 images and PDF pages combined; 4 MiB each; request body max 16 MiB). Items are data URLs or `{ content_type, base64, rotation? }` (rotation 0, 90, 180, or 270 clockwise; detected automatically when omitted). Remote URLs are not accepted. |
| documents | array | — | maxItems 32. Optional embedded PDFs (4 MiB each) as `data:application/pdf;base64,` data URLs or `{ content_type: "application/pdf", base64 }`. Rendered pages plus images must total at most 32. Encrypted PDFs are rejected. |
| reference_date | string | — | ISO date that anchors dates written without a year. |
| options | object | — | `include_quantiles` (boolean, default false; adds 99 percentiles to estimates), `return_state_text` (boolean, default false; returns the text that spans index into). |

Output: `model`, `answers` (one per field; `value` is null when the input does not determine it), `truncated` (boolean), `state_text`, `usage`.

## Notes

- Clef models convert media inputs to input tokens and bill them at the model's input token rate; they do not charge for output tokens. Images: each side rounded to a multiple of 32 px, area scaled up to about 65,000 px (256x256) minimum and down to about 1 megapixel maximum, one token per 32x32 block, plus 3 marker tokens, capped at 1,024 tokens per image.
- clef-omni media tokens: audio about 780 tokens per minute; video up to about 15,400 tokens per minute at maximum resolution plus about 780 per minute if it has sound (about 8,600 frame tokens per minute for 480p). Each request accepts up to 4 audio clips and 2 videos.
- Media tokens count toward the context window together with the questions; if they exceed it the request fails, otherwise the text `state` is truncated.
- Clairic is described as in preview. Its page carries terms stating Cloudflare may cease providing the model without refund or credit and provides it "AS IS" and "AS AVAILABLE".
- The Clairic example response on its page returns per-field `value`, `confidence`, `p_null`, and for `estimate` fields `median`, `p10`, `p90`, plus `usage` with `state_tokens`, `image_tokens`, `schema_tokens`, `input_tokens`, `output_tokens`, `passes`.
- Source: https://developers.cloudflare.com/workers-ai/concepts/decision-models/ and the model catalog entries for `@cf/cloudflare/clairic` / `@cf/cloudflare/clairic-flash` (cloudflare-docs production e254aca, retrieved 2026-12-10). Changes since 2026-11-14: Clairic input price rose from $0.10 to $0.24 per M input tokens (21818 neurons) and `@cf/cloudflare/clairic-flash` was added at $0.10; Clairic accepts up to 32 images and PDF pages combined (previously 4 images, 8 MiB total) plus a `documents` array.
- Clairic field types now include `text`, `number`, `compute` (a number derived from the input), `date`, `time`, `datetime`, `duration`, `boolean`, `enum`, `object`, `list`, `estimate`, `forecast`. Field keys: `instructions`, `nullable` (default true; `compute` requires true), `unit`, `integer`, `decimals`, `knowledge` (text and number only; allows prior-knowledge answers; not with `source_only`), `source_only` (number and date only; not with `null_threshold` or `knowledge`), `minLength` / `maxLength` / `pattern` (text), `minimum` / `maximum` / `exclusiveMinimum` / `exclusiveMaximum` (number), `enum`, `properties` (object fields; property types text, number, boolean, enum), `items` (`text`, `number`, `date`, or an object item spec), `max_items`, `min` / `max` / `step` / `scale` / `null_threshold` / `horizon` / `interval`.
- Concepts: decision models evaluate supplied state against questions with predefined answer spaces (urgent or not, which team, how severe) and return typed answers with probabilities. `noul` returns a 0 to 1 probability (no `confidence` field; near 0.5 means uncertain). `choice` returns the top option, per-option probabilities, and confidence (include a fallback such as `other`, which does not guarantee safe abstention). `score` returns level probabilities (levels indexed from 0), confidence, and a probability-weighted, possibly fractional level; inspect the whole distribution because different distributions can give the same weighted score. Jev 1.14 adds a beta `box` question (not for production).
- Interpretation and limits: typed output does not guarantee correctness; probabilities and `confidence` (a statistic of the distribution shape) are estimates that need evaluation on your own labeled data; allowed options constrain output but may omit the right category; do not assume separate questions are statistically independent or multiply their probabilities; keep deterministic checks and business rules in application code; the model does not fetch external data or trigger side effects; choose human review for uncertain or irreversible decisions. Jev models (`typesafe/jev`, `typesafe/jev-1.14.0`, via AI Gateway `/ai/run`) are third-party decision models.
- `clef-2` values are from its model page and https://developers.cloudflare.com/changelog/post/2026-12-11-clef-2-workers-ai/ (pin 41582ade / fetched 2026-12-23); Clef 2 uses the same System One API as Clef and costs the same.

## Related

- [text-generation.md](./text-generation.md)
- [text-generation-parameters.md](./text-generation-parameters.md)
