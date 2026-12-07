---
source: https://docs.grok.com/developers/advanced-api-usage/batch-api
---

# Batch JSONL file upload and limits

Create a batch from an uploaded JSONL file instead of adding requests one by one, plus batch limitations.

## Signature / Usage

Each line of the file is a JSON object. You can mix different endpoints in the same file; each request is routed independently.

```json
{"custom_id": "chat-1", "method": "POST", "url": "/v1/chat/completions", "body": {"model": "grok-4.3", "messages": [{"role": "user", "content": "Classify this as positive, negative, or neutral: The product exceeded my expectations!"}]}}
{"custom_id": "search-1", "method": "POST", "url": "/v1/responses", "body": {"model": "grok-4.3", "tools": [{"type": "web_search"}, {"type": "x_search"}], "input": [{"role": "user", "content": "What are the latest SpaceX launches?"}]}}
{"custom_id": "mcp-1", "method": "POST", "url": "/v1/responses", "body": {"model": "grok-4.3", "tools": [{"type": "mcp", "server_label": "deepwiki", "server_url": "https://mcp.deepwiki.com/mcp"}], "input": [{"role": "user", "content": "What does the xai-sdk-python repo do?"}]}}
{"custom_id": "img-1", "method": "POST", "url": "/v1/images/generations", "body": {"model": "grok-imagine-image-2.0", "prompt": "A futuristic city skyline at sunset"}}
{"custom_id": "img-edit-1", "method": "POST", "url": "/v1/images/edits", "body": {"model": "grok-imagine-image-2.0", "prompt": "Add a rainbow", "image": {"url": "https://picsum.photos/800"}}}
{"custom_id": "vid-1", "method": "POST", "url": "/v1/videos/generations", "body": {"model": "grok-imagine-video-1.5", "prompt": "A rocket launching from Mars", "duration": 8}}
{"custom_id": "vid-edit-1", "method": "POST", "url": "/v1/videos/edits", "body": {"model": "grok-imagine-video", "prompt": "Make it slow motion", "video": {"url": "https://lorem.video/cat_360p_3s"}}}
{"custom_id": "vid-ext-1", "method": "POST", "url": "/v1/videos/extensions", "body": {"model": "grok-imagine-video", "prompt": "The camera slowly pans to reveal a sunset", "video": {"url": "https://lorem.video/cat_360p_3s"}, "duration": 6}}
```

Upload via the Files API, then create a batch referencing it:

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

```python
from xai_sdk import Client

client = Client()

# Upload the JSONL file
file = client.files.upload(
    file=open("batch_requests.jsonl", "rb"),
)

# Create a batch with the file ID
batch = client.batch.create(
    batch_name="sentiment_analysis",
    input_file_id=file.id,
)
print(f"Created batch: {batch.batch_id}")
```

## Options / Props

### JSONL line fields

| Field | Description |
|---|---|
| `custom_id` | Unique identifier. Maps to `batch_request_id`. |
| `method` | Always `"POST"`. |
| `url` | API endpoint path. |
| `body` | The JSON request payload, matching the REST API reference for that endpoint. |

### Supported `url` values

| URL | Description |
|---|---|
| `/v1/chat/completions` | Chat completions |
| `/v1/responses` | Model responses |
| `/v1/images/generations` | Image generation |
| `/v1/images/edits` | Image editing |
| `/v1/videos/generations` or `/v1/videos` | Video generation |
| `/v1/videos/edits` | Video editing |
| `/v1/videos/extensions` | Video extension |

### File-based batch limits

- The batch is sealed after creation. You cannot add more requests via `AddBatchRequests`.
- Maximum file size is 200 MB.
- A file can hold up to 50,000 requests.
- Each `custom_id` must be unique within the file.

### General limitations

- A team can have an unlimited number of batches.
- Maximum batch creation rate: 2 batch creations per second per team.
- A batch can contain an unlimited number of requests in theory, but extremely large batches (>100,000 requests) may be throttled for processing stability.
- Each individual request that can be added to a batch has a maximum payload size of 25MB.
- A team can send up to 1000 add-batch-requests API calls every 30 seconds (rolling limit shared across all batches in the team).
- Image and video results contain signed URLs that expire after 1 hour.

## Notes

- The file is processed asynchronously. If any line is invalid, the batch is cancelled with an error message. Monitor and retrieve results the same way as inline batches.
- Only batch-enabled models are accepted; others are rejected with `not supported for batch processing`.
- This is the xAI Batch API; OpenAI / Anthropic batch features are covered by the openai-api-core / anthropic-api-core skills and are different products.
- Source: https://docs.grok.com/developers/advanced-api-usage/batch-api (retrieved 2026-12-07)

## Related

- [Batch API](./batch-api.md)
- [Batch operations](./batch-operations.md)
