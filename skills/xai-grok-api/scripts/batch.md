---
source: https://docs.grok.com/developers/advanced-api-usage/batch-api
---

# Batch API

Create a batch, add requests, poll progress, and fetch results with curl.

## Signature / Usage

### Create a batch

```bash
curl -X POST https://api.x.ai/v1/batches \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "name": "customer_feedback_analysis"
  }'
```

### Add requests to a batch

```bash
curl -X POST https://api.x.ai/v1/batches/{batch_id}/requests \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "batch_requests": [
      {
        "batch_request_id": "feedback_001",
        "batch_request": {
          "responses": {
            "input": [
              {"role": "system", "content": "Classify the sentiment as positive, negative, or neutral."},
              {"role": "user", "content": "The product exceeded my expectations!"}
            ],
            "model": "grok-4.3"
          }
        }
      },
      {
        "batch_request_id": "feedback_002",
        "batch_request": {
          "responses": {
            "input": [
              {"role": "system", "content": "Classify the sentiment as positive, negative, or neutral."},
              {"role": "user", "content": "Shipping took way too long."}
            ],
            "model": "grok-4.3"
          }
        }
      }
    ]
  }'
```

### Check batch status

```bash
# Check batch status
curl https://api.x.ai/v1/batches/{batch_id} \
  -H "Authorization: Bearer $XAI_API_KEY"

# Response includes state with request counts:
# {
#   "state": {
#     "num_requests": 100,
#     "num_pending": 25,
#     "num_success": 70,
#     "num_error": 5
#   }
# }
```

### Fetch results

```bash
# Fetch first page
curl "https://api.x.ai/v1/batches/{batch_id}/results?limit=100" \
  -H "Authorization: Bearer $XAI_API_KEY"

# Use pagination_token from response to fetch next page
curl "https://api.x.ai/v1/batches/{batch_id}/results?limit=100&pagination_token={token}" \
  -H "Authorization: Bearer $XAI_API_KEY"
```

### Cancel a batch

> **Warning**: Pending requests are not processed after cancelling, and requests cannot be added to a cancelled batch.

```bash
curl -X POST https://api.x.ai/v1/batches/{batch_id}:cancel \
  -H "Authorization: Bearer $XAI_API_KEY"
```

### List batches

```bash
curl "https://api.x.ai/v1/batches?limit=20" \
  -H "Authorization: Bearer $XAI_API_KEY"
```

### Check individual request status

```bash
curl "https://api.x.ai/v1/batches/{batch_id}/requests?limit=50" \
  -H "Authorization: Bearer $XAI_API_KEY"
```

### Track costs

```bash
# Get batch with cost information
curl -s "https://api.x.ai/v1/batches/{batch_id}/results?limit=100" \
  -H "Authorization: Bearer $XAI_API_KEY"

# Cost per result can be found on response.results[].batch_result.response.chat_get_completion.usage.cost_in_usd_ticks
# Cost is returned in ticks (1e-10 USD) for precision
```

### Upload a JSONL file and create a batch from it

```bash
# Upload the JSONL file
curl -X POST https://api.x.ai/v1/files \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -F file="@batch_requests.jsonl"

# Create a batch with the file ID
curl -X POST https://api.x.ai/v1/batches \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "name": "sentiment_analysis",
    "input_file_id": "file-abc123"
  }'
```

## Notes

- Each JSONL line has `custom_id`, `method` (always `"POST"`), `url`, and `body`; file-based batches are limited to 200 MB and 50,000 requests and are sealed after creation.
- Image and video result URLs expire after 1 hour.
- `{batch_id}`, `{token}`, and `file-abc123` are placeholders from the source.
- Source: https://docs.grok.com/developers/advanced-api-usage/batch-api (retrieved 2026-12-07)

## Related

- [files](./files.md)
- [models-and-usage](./models-and-usage.md)
