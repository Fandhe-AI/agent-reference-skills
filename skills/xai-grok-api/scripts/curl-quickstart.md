---
source: https://docs.grok.com/developers/quickstart
---

# curl Quickstart

First requests to the Responses API and the image generation endpoint with curl.

## Signature / Usage

### Send a first Responses API request

```bash
curl https://api.x.ai/v1/responses \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "grok-4.7",
    "input": "Fix this function and explain the bug: function median(a){a.sort();return a[a.length/2]}"
  }'
```

### Generate an image

```bash
curl -X POST https://api.x.ai/v1/images/generations \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "model": "grok-imagine-image-2.0",
    "prompt": "A futuristic city skyline at sunset"
  }'
```

## Notes

- Requires `XAI_API_KEY` to be exported (see `install-and-auth.md`).
- Uses the OpenAI-compatible base URL `https://api.x.ai/v1`; the source also shows the OpenAI SDKs pointed at that base URL (`base_url` / `baseURL`).
- No dedicated migration page from the OpenAI or Anthropic SDKs exists in the downloaded sources; the `migration/` pages cover the May 15 retirement and the Imagine image-quality change only, and are not collected here.
- Source: https://docs.grok.com/developers/quickstart (retrieved 2026-12-07)

## Related

- [install-and-auth](./install-and-auth.md)
- [endpoints](./endpoints.md)
