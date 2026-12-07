---
source: https://docs.grok.com/developers/advanced-api-usage/batch-api
---

# Batch operations (cancel, list, request status, cost)

Additional operations for managing batches: cancel, list, per-request metadata, and cost tracking.

## Signature / Usage

### Cancel a batch

Already-processed requests remain available; pending requests will not be processed. You cannot add more requests to a cancelled batch.

```bash
curl -X POST https://api.x.ai/v1/batches/{batch_id}:cancel \
  -H "Authorization: Bearer $XAI_API_KEY"
```

```python
from xai_sdk import Client

client = Client()

# Cancel processing
cancelled_batch = client.batch.cancel(batch_id=batch.batch_id)
print(f"Cancelled batch: {cancelled_batch.batch_id}")
print(f"Completed before cancellation: {cancelled_batch.state.num_success} requests")
```

### List all batches

Batches are retained until they expire (`expires_at`). Supports `limit` and `pagination_token`.

```bash
curl "https://api.x.ai/v1/batches?limit=20" \
  -H "Authorization: Bearer $XAI_API_KEY"
```

```python
from xai_sdk import Client

client = Client()

# List recent batches
response = client.batch.list(limit=20)

for batch in response.batches:
    status = "complete" if batch.state.num_pending == 0 else "processing"
    print(f"{batch.name} ({batch.batch_id}): {status}")
```

### Check individual request status

Supports `limit` and `pagination_token`.

```bash
curl "https://api.x.ai/v1/batches/{batch_id}/requests?limit=50" \
  -H "Authorization: Bearer $XAI_API_KEY"
```

```python
from xai_sdk import Client

client = Client()

# Get metadata for individual requests
metadata = client.batch.list_batch_requests(batch_id=batch.batch_id)

for request in metadata.batch_request_metadata:
    print(f"Request {request.batch_request_id}: {request.state}")
```

### Track costs

```bash
# Get batch with cost information
curl -s "https://api.x.ai/v1/batches/{batch_id}/results?limit=100" \
  -H "Authorization: Bearer $XAI_API_KEY"

# Cost per result can be found on response.results[].batch_result.response.chat_get_completion.usage.cost_in_usd_ticks
# Cost is returned in ticks (1e-10 USD) for precision
```

```python
from xai_sdk import Client

client = Client()

# Get batch with cost information
batch = client.batch.get(batch_id=batch.batch_id)

# Cost is returned in ticks (1e-10 USD) for precision
total_cost_usd = batch.cost_breakdown.total_cost_usd_ticks / 1e10
print("Total cost: $%.4f" % total_cost_usd)
```

## Notes

- Cost is returned in ticks (1e-10 USD).
- Source: https://docs.grok.com/developers/advanced-api-usage/batch-api (retrieved 2026-12-07)

## Related

- [Batch API](./batch-api.md)
- [Batch JSONL upload and limits](./batch-jsonl-upload.md)
