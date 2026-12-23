---
source: https://opencode.ai/docs/console/api/inference/
---

# Console API Requests

Copy-paste curl commands for the OpenCode Console Inference, Images, Providers, web search, Management, and Budget policies APIs, and the model list endpoints.

## Signature / Usage

### Authenticate with a key

Snippet taken from https://opencode.ai/docs/console/api/

```bash
curl --fail-with-body "https://opencode.ai/inference/v1/models" \
  --header "Authorization: Bearer oc_sk_..."
```

### Store a service account key

Snippet taken from https://opencode.ai/docs/console/api/

```bash
export SERVICE_API_KEY="oc_sk_..."
```

### List available models

```bash
curl https://opencode.ai/inference/v1/models
```

Go models:

```bash
curl https://opencode.ai/inference/go/v1/models
```

### OpenAI Chat Completions

```bash
curl -X POST "https://opencode.ai/inference/openai/v1/chat/completions" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "glm-5.3",
    "messages": [{ "role": "user", "content": "Say hi" }]
  }'
```

### OpenAI Responses

```bash
curl -X POST "https://opencode.ai/inference/openai/v1/responses" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-6.1-sol",
    "input": "Say hi"
  }'
```

### Anthropic Messages

`max_tokens` is required.

```bash
curl -X POST "https://opencode.ai/inference/anthropic/v1/messages" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-sonnet-5-5",
    "max_tokens": 1024,
    "messages": [{ "role": "user", "content": "Say hi" }]
  }'
```

### Gemini

Replace `:generateContent` with `:streamGenerateContent` to stream the response.

```bash
curl -X POST "https://opencode.ai/inference/google/v1beta/models/gemini-4-argon:generateContent" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "contents": [{ "parts": [{ "text": "Say hi" }] }]
  }'
```

### Providers API: Chat Completions

Source: https://opencode.ai/docs/console/api/providers/ (`conn_...` is the connection ID in the provider's **API URL** under **API › BYOK**).

```bash
curl -X POST "https://opencode.ai/inference/custom/conn_.../chat/completions" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "deepseek-v4.1-flash",
    "messages": [{ "role": "user", "content": "Say hi" }]
  }'
```

### Providers API: Responses

```bash
curl -X POST "https://opencode.ai/inference/custom/conn_.../responses" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-6.1-sol",
    "input": "Say hi"
  }'
```

### Providers API: Anthropic Compatible

`max_tokens` is required.

```bash
curl -X POST "https://opencode.ai/inference/custom/conn_.../messages" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-sonnet-5-5",
    "max_tokens": 1024,
    "messages": [{ "role": "user", "content": "Say hi" }]
  }'
```

### Providers API: Google Generative AI

```bash
curl -X POST "https://opencode.ai/inference/custom/conn_.../models/gemini-4-argon:generateContent" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "contents": [{ "parts": [{ "text": "Say hi" }] }]
  }'
```

### System One (Jev) request

Source: https://opencode.ai/docs/console/models/

```bash
curl https://opencode.ai/inference/systemone/v1/systemone \
  -H "Authorization: Bearer $OPENCODE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "jev-1.14",
    "state": "My payments have failed for three days and I am losing sales. Please help now.",
    "questions": {
      "is_urgent": {
        "type": "noul",
        "instructions": "Does this request require urgent attention?"
      }
    }
  }'
```

### Console model list

Source: https://opencode.ai/docs/console/api/models/

```bash
curl --fail-with-body "https://opencode.ai/console/api/v1/models" \
  --header "Authorization: Bearer oc_sk_..."
```

### Embeddings request

Source: https://opencode.ai/docs/console/models/#embedding-models

```bash
curl https://opencode.ai/inference/openai/v1/embeddings \
  -H "Authorization: Bearer $OPENCODE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "text-embedding-3-small",
    "input": ["hello world", "goodbye"]
  }'
```

### Speech to text

Source: https://opencode.ai/docs/console/api/inference/#speech-to-text

```bash
curl -X POST "https://opencode.ai/inference/openai/v1/audio/transcriptions" \
  -H "Authorization: Bearer <token>" \
  -F model=gpt-transcribe \
  -F file=@meeting.m4a
```

### Text to speech

Source: https://opencode.ai/docs/console/api/inference/#text-to-speech

```bash
curl -X POST "https://opencode.ai/inference/openai/v1/audio/speech" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "grok-voice-tts-1.0",
    "input": "Hello from Console",
    "voice": "eve",
    "response_format": "mp3"
  }' \
  --output speech.mp3
```

### Generate an image

Source: https://opencode.ai/docs/console/api/images/

```bash
curl https://opencode.ai/inference/openai/v1/images/generations \
  -H "Authorization: Bearer $OPENCODE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-image-2.5-sunburst",
    "prompt": "A red lighthouse on a rock at sunrise",
    "size": "1024x1024"
  }'
```

### Edit an image

Source: https://opencode.ai/docs/console/api/images/#edit-an-openai-image

```bash
curl -X POST "https://opencode.ai/inference/openai/v1/images/edits" \
  -H "Authorization: Bearer $OPENCODE_API_KEY" \
  -F model=gpt-image-2.5-sunburst \
  -F "image[]=@living-room.png" \
  -F "mask=@window-mask.png" \
  -F prompt="Replace the window with a view of the sea" \
  -F size=1024x1024
```

### Search the web

Source: https://opencode.ai/docs/console/websearch/#http-api

```bash
curl --fail-with-body "https://opencode.ai/console/api/websearch" \
  --header "Authorization: Bearer oc_sk_..." \
  --header "Content-Type: application/json" \
  --data '{"query": "latest Bun release notes"}'
```

### Inspect a key and list members

Source: https://opencode.ai/docs/console/api/management/

```bash
curl --fail-with-body "https://opencode.ai/console/api/v2/me" \
  --header "Authorization: Bearer oc_sk_..."
```

```bash
curl --fail-with-body "https://opencode.ai/console/api/v2/members?role=member&tag=design&limit=50" \
  --header "Authorization: Bearer oc_sk_..."
```

### List budget policies

Source: https://opencode.ai/docs/console/api/budget-policies/

```bash
curl --fail-with-body "https://opencode.ai/console/api/v2/budget-policies" \
  --header "Authorization: Bearer oc_sk_..."
```

### Export usage as CSV

Source: https://opencode.ai/docs/console/api/usage-export/

```bash
curl --fail-with-body "https://opencode.ai/console/api/v2/usage/export?range=30d" \
  --header "Authorization: Bearer oc_sk_..." \
  --output usage-30d.csv
```

### Check Go usage

Source: https://opencode.ai/docs/console/go/#usage

```bash
curl https://opencode.ai/inference/go/v1/usage \
  -H "Authorization: Bearer <token>"
```

## Notes

- Replace `<token>` and `oc_sk_...` with your own key. The full key is shown only once at creation; do not commit it.
- Free-tier chat models are only available from within OpenCode; other clients receive HTTP `403`, even with an API key.
- Requests outside a key's permissions return HTTP `403`; revoked and expired keys return HTTP `401`.
- Sources: https://opencode.ai/docs/console/api/, https://opencode.ai/docs/console/api/inference/, https://opencode.ai/docs/console/api/images/, https://opencode.ai/docs/console/api/management/, https://opencode.ai/docs/console/api/budget-policies/, https://opencode.ai/docs/console/websearch/, https://opencode.ai/docs/console/api/providers/, https://opencode.ai/docs/console/models/, https://opencode.ai/docs/console/go/.
- Image, audio and web search requests are billed to the workspace. Management and budget requests need the matching scopes (`members:read`, `budgets:read`).
- The Console API calls OpenCode's hosted gateway; the Claude / OpenAI / Gemini API specs themselves belong to anthropic-api-core / openai-api-core / google-gemini-api.

## Related

- [Harness setup commands](./harnesses.md)
