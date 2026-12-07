---
source: https://docs.grok.com/developers/sdk/typescript/files-and-batch
---

# Batch API

Process large volumes of requests asynchronously at reduced cost using `client.batches`. Most batch requests complete within 24 hours.

## Signature / Usage

```typescript
const batch = await client.batches.create({ name: 'feedback_sentiment' });

const feedback = [
  { id: 'feedback_001', text: 'The product exceeded my expectations!' },
  { id: 'feedback_002', text: 'Shipping took way too long.' },
];

await client.batches.requests.add(batch.batch_id, {
  batch_requests: feedback.map(item => ({
    batch_request_id: item.id,
    batch_request: {
      responses: {
        model: 'grok-4.7',
        input: [
          {
            role: 'system',
            content: 'Classify the sentiment as positive, negative, or neutral.',
          },
          { role: 'user', content: item.text },
        ],
      },
    },
  })),
});
```

```typescript
await client.batches.wait(batch.batch_id);

for await (const { batch_request_id, batch_result } of client.batches.results(batch.batch_id)) {
  if ('error' in batch_result) {
    console.error(batch_request_id, batch_result.error);
  } else {
    console.log(batch_request_id, batch_result.response);
  }
}
```

## Notes

- Each `batch_request` wraps one request: `responses` accepts the same `CreateParams` as `client.responses.create()` (including the `store: false` default) and returns a `chat_get_completion` result, while `image_generation`, `image_edit`, `video_generation`, and `video_extension` match their REST endpoint bodies.
- Results arrive in any order, so assign each request a unique `batch_request_id` within the batch. Check https://docs.grok.com/developers/models to confirm Batch API support for a given model.
- `wait()` polls every 5 seconds and rejects with `TimeoutError` after 24 hours (override with `interval`, `timeout`, or `signal`; durations capped at 24 hours). For batches created from `input_file_id`, `wait()` keeps polling while the file loads until requests appear or the batch is cancelled or expires. Results become readable as individual requests finish.
- Inspect requests with `client.batches.requests.list()`, list team batches with `client.batches.list()`, or stop pending work with `client.batches.cancel()` (finished results remain available).
- Source inconsistency: this page's example puts `grok-4.7` in a batch request, while the cookbook examples (for example https://docs.grok.com/cookbook/examples/reviews-to-themes, retrieved 2026-12-07) say `grok-4.7` does not take batch requests and that such a batch is cancelled with "Model grok-4.7 is not supported for batch processing"; they use `grok-4.3` for batches. Check https://docs.grok.com/developers/models before choosing a batch model.
- Pricing and quotas: https://docs.grok.com/developers/advanced-api-usage/batch-api
- Source: https://docs.grok.com/developers/sdk/typescript/files-and-batch (retrieved 2026-12-07)

## Related

- [Files](https://docs.grok.com/developers/sdk/typescript/files-and-batch)
- [Retries, timeouts, pagination](https://docs.grok.com/developers/sdk/typescript/configuration)
