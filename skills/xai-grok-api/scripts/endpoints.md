---
source: https://docs.grok.com/developers/advanced-api-usage/regions
---

# Regional and mTLS Endpoints

Call the Responses API through a regional endpoint, and test or use the mTLS endpoint.

## Signature / Usage

### Send a request to the US regional endpoint

```bash
curl https://us.api.x.ai/v1/responses \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "grok-4.7",
    "input": "Explain latency versus throughput in two sentences."
  }'
```

### Send a chat completion over mTLS

Requires mTLS to be enabled for your team.

```bash
curl https://mtls.api.x.ai/v1/chat/completions \
  --cert /path/to/client-cert.pem \
  --key /path/to/client-key.pem \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -d '{
    "messages": [
      {
        "role": "user",
        "content": "Hello, world!"
      }
    ],
    "model": "grok-4.7",
    "stream": false
  }'
```

### Test an mTLS setup

Adapted (not in the official docs): dropped `-v` so the `Authorization` header (the API key) is not echoed to stderr, and added `--write-out '%{http_code}\n'` to print the status code (`403` = certificate not accepted).

```bash
curl --write-out '%{http_code}\n' https://mtls.api.x.ai/v1/api-key \
  --cert /path/to/client-cert.pem \
  --key /path/to/client-key.pem \
  -H "Authorization: Bearer $XAI_API_KEY"
```

## Notes

- mTLS is an additional layer on top of API key authentication; a valid API key is still required on every request.
- mTLS is available on the global `mtls.api.x.ai` endpoint; for mTLS with regional endpoints the source says to contact support.
- A `403 Forbidden` on the test request means the certificate is not signed by the CA registered for the team.
- Adapted from the official docs: the mTLS test drops `curl -v`, which prints the request headers including `Authorization: Bearer $XAI_API_KEY` to stderr, and prints only the HTTP status code with `--write-out`.
- Source: https://docs.grok.com/developers/advanced-api-usage/regions (retrieved 2026-12-07)
- Source: https://docs.grok.com/developers/advanced-api-usage/mtls (retrieved 2026-12-07)

## Related

- [curl-quickstart](./curl-quickstart.md)
- [install-and-auth](./install-and-auth.md)
