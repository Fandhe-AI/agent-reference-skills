---
source: https://docs.grok.com/cookbook/examples/receipts-to-spreadsheet
---

# Receipts to Spreadsheet

Cookbook receipt scanner that extracts receipts and invoices into a spreadsheet, validates structured output with Zod, and flags cells where two independent reads disagree.

## Signature / Usage

Run the web app (Node.js 22.13 or later; `XAI_API_KEY` in `.env` at the repo root or exported):

```bash
cd examples/receipts-to-spreadsheet/typescript
npm install
npm run web
```

Read files from the terminal:

```bash
npm start -- ./receipt.jpg ./invoice.pdf
```

## Notes

- Paths are relative to the root of the official cookbook repository, xai-cookbook (https://github.com/xai-org/xai-cookbook); `cd examples/receipts-to-spreadsheet/typescript` assumes you start there.
- `Receipt` is a Zod schema; `z.toJSONSchema()` produces the JSON Schema the API holds the output to, while refinements (ISO 4217 currency, line items add up to the subtotal, subtotal plus tax and tip equals the total) are checked client-side with `response.toJson(Receipt)`. On failure the problems go back to Grok with the conversation from `response.toInput()` for a second look.
- Photos are sent as images at high detail; a PDF is uploaded with `client.files.upload()` (the upload deletes itself after an hour) and passed as an `input_file`.
- `grok-4.7` does not return logprobs, so two parallel reads stand in for confidence; fields where they differ are flagged.
- `--batch` (or **Batch API** on the page) uses `grok-4.3`, because `grok-4.7` does not take batch requests. Batch results come back in the Chat Completions format with cost in `cost_in_usd_ticks`.
- Source: https://docs.grok.com/cookbook/examples/receipts-to-spreadsheet (retrieved 2026-12-07)

## Related

- [Image understanding](../references/media/image-understanding.md)
- [Chat with files](../references/text/chat-with-files.md)
- [Batch operations](../references/advanced/batch-operations.md)
