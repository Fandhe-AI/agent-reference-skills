---
source: https://docs.grok.com/developers/advanced-api-usage/batch-api
---

# Batch API

Process large volumes of requests asynchronously at reduced pricing and without per-minute rate limits: create a batch, add requests, poll, and fetch results.

## Signature / Usage

### Real-time API vs Batch API

| | Real-time API | Batch API |
|---|---|---|
| **Response time** | Immediate (seconds) | Typically within 24 hours\* |
| **Cost** | Standard pricing | Reduced pricing |
| **Rate limits** | Per-minute limits apply | Requests don't count towards rate limits |
| **Use case** | Interactive, real-time | Background processing, bulk jobs |

\* Most batch requests complete within 24 hours; completion time is best effort and not guaranteed.

### Step 1: Create a batch

```bash
curl -X POST https://api.x.ai/v1/batches \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "name": "customer_feedback_analysis"
  }'
```

```python
from xai_sdk import Client

client = Client()

# Create a batch with a descriptive name
batch = client.batch.create(batch_name="customer_feedback_analysis")
print(f"Created batch: {batch.batch_id}")

# Store the batch_id for later use
batch_id = batch.batch_id
```

### Step 2: Add requests

With the xAI SDK, build each request with the method for its type, then pass them as a list:

| Request type | SDK method |
|---|---|
| Text | `chat.create()` |
| Image | `image.prepare()` |
| Video | `video.prepare()` |
| Video extension | `video.prepare_extension()` |

Assign a unique `batch_request_id` to each request. The ID lets you match results back to requests; if omitted a UUID is generated; your own IDs are useful for idempotency and for linking to records in your system.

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

```python
from xai_sdk import Client
from xai_sdk.chat import system, user
from xai_sdk.tools import web_search, x_search, mcp

client = Client()

batch_requests = []

# Chat completion with tools
chat = client.chat.create(
    model="grok-4.3",
    batch_request_id="chat_001",
    tools=[web_search(), x_search()],
)
chat.append(system("Analyze market sentiment from recent news and posts."))
chat.append(user("What is the current sentiment around TSLA stock?"))
batch_requests.append(chat)

# Image generation
image_req = client.image.prepare(
    prompt="A sleek modern laptop on a minimalist desk",
    model="grok-imagine-image-2.0",
    batch_request_id="img_001",
)
batch_requests.append(image_req)

# Image edit
image_edit_req = client.image.prepare(
    prompt="Add a rainbow in the background",
    model="grok-imagine-image-2.0",
    image_url="https://picsum.photos/800",
    batch_request_id="img_edit_001",
)
batch_requests.append(image_edit_req)

# Video generation
video_req = client.video.prepare(
    prompt="A product rotating on a turntable with dramatic lighting",
    model="grok-imagine-video-1.5",
    batch_request_id="vid_001",
)
batch_requests.append(video_req)

# Video edit
video_edit_req = client.video.prepare(
    prompt="Make it slow motion",
    model="grok-imagine-video",
    video_url="https://lorem.video/cat_360p_3s",
    batch_request_id="vid_edit_001",
)
batch_requests.append(video_edit_req)

# Video extension
video_ext_req = client.video.prepare_extension(
    prompt="The camera slowly pans to reveal a sunset behind the mountains",
    model="grok-imagine-video",
    video_url="https://lorem.video/cat_360p_3s",
    duration=6,
    batch_request_id="vid_ext_001",
)
batch_requests.append(video_ext_req)

# Remote MCP
mcp_chat = client.chat.create(
    model="grok-4.3",
    batch_request_id="mcp_001",
    tools=[mcp(server_url="https://mcp.deepwiki.com/mcp")],
)
mcp_chat.append(user("What does the xai-sdk-python repo do?"))
batch_requests.append(mcp_chat)

# Add all requests to the batch
client.batch.add(batch_id=batch.batch_id, batch_requests=batch_requests)
print(f"Added {len(batch_requests)} requests to batch")
```

### Step 3: Monitor progress

Poll until `num_pending` reaches zero.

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

```python
import time
from xai_sdk import Client

client = Client()

# Poll until all requests are processed
print("Waiting for batch to complete...")
while True:
    batch = client.batch.get(batch_id=batch.batch_id)
    
    pending = batch.state.num_pending
    completed = batch.state.num_success + batch.state.num_error
    total = batch.state.num_requests
    
    print(f"Progress: {completed}/{total} complete, {pending} pending")
    
    if pending == 0:
        print("Batch processing complete!")
        break
    
    # Wait before polling again (avoid hammering the API)
    time.sleep(5)
```

### Step 4: Retrieve results

Results can be retrieved at any time, even before the batch completes. Results are paginated: use `limit` for page size and `pagination_token` for subsequent pages; `pagination_token` is `None` at the end.

```bash
# Fetch first page
curl "https://api.x.ai/v1/batches/{batch_id}/results?limit=100" \
  -H "Authorization: Bearer $XAI_API_KEY"

# Use pagination_token from response to fetch next page
curl "https://api.x.ai/v1/batches/{batch_id}/results?limit=100&pagination_token={token}" \
  -H "Authorization: Bearer $XAI_API_KEY"
```

```python
from xai_sdk import Client

client = Client()

# Paginate through all results
all_succeeded = []
all_failed = []
pagination_token = None

while True:
    # Fetch a page of results (limit controls page size)
    page = client.batch.list_batch_results(
        batch_id=batch.batch_id,
        limit=100,
        pagination_token=pagination_token,
    )
    
    # Collect results from this page
    all_succeeded.extend(page.succeeded)
    all_failed.extend(page.failed)
    
    # Check if there are more pages
    if page.pagination_token is None:
        break
    pagination_token = page.pagination_token
```

| Request type | Accessor | Fields |
|---|---|---|
| Chat completion | `result.response` | `.content`, `.usage`, `.finish_reason`, and more |
| Image | `result.image_response` | `.url`, `.base64`, `.usage`, `.model` |
| Video | `result.video_response` | `.url`, `.duration`, `.usage`, `.model` |

The SDK provides `.succeeded` and `.failed` properties to separate successful responses from errors.

## Options / Props

### Batch-level state (`batch.state`)

| Counter | Description |
|---|---|
| `num_requests` | Total number of requests added to the batch |
| `num_pending` | Requests waiting to be processed |
| `num_success` | Requests that completed successfully |
| `num_error` | Requests that failed with an error |
| `num_cancelled` | Requests that were cancelled |

### Individual request states (`batch_request_metadata`)

| State | Description |
|---|---|
| `pending` | Request is queued and waiting to be processed |
| `succeeded` | Request completed successfully, result is available |
| `failed` | Request encountered an error during processing |
| `cancelled` | Request was cancelled (e.g., when the batch was cancelled before this request was processed) |

## Notes

- Not every model accepts Batch API requests; unsupported models reject batch requests.
- A batch can be cancelled or expire. After `expires_at`, results are no longer accessible.
- Batches can also be created and managed through the Grok Console.
- Both server-side tools (web search, code execution, MCP, etc.) and client-side function tools are supported. For function tools the model returns `tool_calls`; multi-turn tool calling requires submitting a new batch request with the tool result messages included.
- Image and video results contain signed URLs that expire after 1 hour.
- The xAI Batch API is separate from the OpenAI Batch API and the Anthropic Message Batches API; those are covered by the openai-api-core and anthropic-api-core skills and are different products with different endpoints.
- Source: https://docs.grok.com/developers/advanced-api-usage/batch-api (retrieved 2026-12-07)

## Related

- [Batch operations](./batch-operations.md)
- [Batch JSONL upload and limits](./batch-jsonl-upload.md)
- [Priority processing](./priority-processing.md)
