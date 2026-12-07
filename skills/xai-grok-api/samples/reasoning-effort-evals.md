---
source: https://docs.grok.com/cookbook/examples/reasoning-effort-evals
---

# Reasoning Effort Evals

Cookbook eval harness that runs your test cases through `grok-4.7` at low, medium, high, and xhigh reasoning effort, grades them, and names the cheapest effort within 5 points of the best.

## Signature / Usage

Run the web app (Node.js 22.13 or later; `XAI_API_KEY` in `.env` at the repo root or exported):

```bash
cd examples/reasoning-effort-evals/typescript
npm install
npm run web
```

Score your own prompt from the terminal by passing a task file:

```bash
npm start -- your-task.json
```

A task is a JSON file like `sample-task.json`:

```json
{
  "name": "Support ticket triage",
  "prompt": "You triage support tickets for Fernbill...",
  "fields": {
    "category": { "options": ["billing", "payments", "bug"] },
    "priority": { "options": ["urgent", "high", "normal", "low"] },
    "reply": { "max_words": 80 }
  },
  "rubric": {
    "accurate": "Everything it says about Fernbill matches the facts in the instructions."
  },
  "cases": [
    {
      "id": "t01",
      "input": "Plan: Pro\n\nI was charged twice this month.",
      "expected": { "category": "billing", "priority": "high" },
      "notes": "Says the duplicate charge will be refunded within 5 to 10 business days."
    }
  ]
}
```

Send every answer request through the Batch API:

```bash
npm start -- --batch
```

## Notes

- Paths are relative to the root of the official cookbook repository, xai-cookbook (https://github.com/xai-org/xai-cookbook); `cd examples/reasoning-effort-evals/typescript` assumes you start there.
- `prompt` is the system prompt (one string or an array of lines). A field with `options` is a choice; any other field is free text, and `max_words` caps its length. `expected` is checked by code; `rubric` and `notes` are for the LLM judge. Leave out the rubric to grade with code checks only.
- Code checks run first; only answers that pass go to the judge, which returns structured verdicts and never sees which effort wrote an answer.
- One Zod schema per task is used twice: `z.toJSONSchema()` builds the JSON Schema for `text.format`, and `response.toJson(schema)` validates the answer.
- Batch mode scores `grok-4.3`, because the Batch API does not accept `grok-4.7` yet; batch requests do not count toward rate limits. Batch results come back in the Chat Completions format with cost in `cost_in_usd_ticks` (ten billion to the dollar).
- On the sample's short tickets, low used about 140 reasoning tokens and cost half as much; medium, high, and xhigh used about 600 each.
- Source: https://docs.grok.com/cookbook/examples/reasoning-effort-evals (retrieved 2026-12-07)

## Related

- [Reasoning](../references/text/reasoning.md)
- [JSON Schema support](../references/text/json-schema-support.md)
- [Batch operations](../references/advanced/batch-operations.md)
- [Evaluation](../references/text/evaluation.md)
