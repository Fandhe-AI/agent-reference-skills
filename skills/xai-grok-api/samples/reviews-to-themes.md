---
source: https://docs.grok.com/cookbook/examples/reviews-to-themes
---

# Reviews to Themes

Cookbook map-reduce over more text than fits in one request: find candidate themes in a sample, label every review through the Batch API, then merge and name the themes.

## Signature / Usage

Run the web app (Node.js 22.13 or later; `XAI_API_KEY` in `.env` at the repo root or exported):

```bash
cd examples/reviews-to-themes/typescript
npm install
npm run web
```

Analyze a CSV from the terminal:

```bash
npm start -- reviews.csv
```

## Notes

- Paths are relative to the root of the official cookbook repository, xai-cookbook (https://github.com/xai-org/xai-cookbook); `cd examples/reviews-to-themes/typescript` assumes you start there.
- `submitBatch()` writes requests to a JSONL file (one per line with a `custom_id` and the `/v1/responses` body), uploads it with `client.files.upload()`, and starts a batch with `client.batches.create({ input_file_id })`. The file goes to the API as is, so each body sets `store: false` itself.
- `waitForBatch()` polls `client.batches.get()` every three seconds and reads new results with `client.batches.results()`; each result has a cost in `cost_in_usd_ticks`. `client.batches.cancel()` cancels a batch, and a saved batch ID is enough to resume.
- The labeling schema has one required property per review with an `enum` of theme IDs; sharing parts through `$defs` and `$ref` cut each request from about 3,900 to 1,600 input tokens.
- Batch is used with `grok-4.3` by default (`grok-4.20-0309-non-reasoning` and `grok-4.20-0309-reasoning` also work). `grok-4.7` is not accepted in a batch; choosing it sends live requests, eight at a time. Batch requests do not count toward rate limits.
- Add `--model`, `--live`, or `--new` to the terminal command to choose the labeling model, skip the batch, or start over.
- Source: https://docs.grok.com/cookbook/examples/reviews-to-themes (retrieved 2026-12-07)

## Related

- [Batch operations](../references/advanced/batch-operations.md)
- [Batch JSONL upload](../references/advanced/batch-jsonl-upload.md)
- [JSON Schema support](../references/text/json-schema-support.md)
