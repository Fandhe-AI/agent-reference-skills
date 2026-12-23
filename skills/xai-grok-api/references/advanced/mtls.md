---
source: https://docs.grok.com/developers/advanced-api-usage/mtls
---

# mTLS authentication

Mutual TLS lets only machines presenting a valid client certificate call the API on behalf of your team, via `https://mtls.api.x.ai`.

## Signature / Usage

Setup: contact support@x.ai with your team ID, your CA certificate in PEM format, and the Common Name (CN) of the client certificates. Then use `https://mtls.api.x.ai` instead of `https://api.x.ai` and attach your client certificate and private key to every request.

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

### OpenAI SDK (Python)

```python
import os
import httpx
from openai import OpenAI

# Attach your client certificate to the HTTP transport
http_client = httpx.Client(
    cert=("/path/to/client-cert.pem", "/path/to/client-key.pem")
)

client = OpenAI(
    api_key=os.getenv("XAI_API_KEY"),
    base_url="https://mtls.api.x.ai/v1",
    http_client=http_client,
)

completion = client.chat.completions.create(
    model="grok-4.7",
    messages=[
        {"role": "user", "content": "Hello, world!"}
    ]
)
print(completion.choices[0].message.content)
```

### OpenAI SDK (JavaScript)

```javascript
import OpenAI from 'openai';
import https from 'https';
import fs from 'fs';

const client = new OpenAI({
    apiKey: process.env.XAI_API_KEY,
    baseURL: 'https://mtls.api.x.ai/v1',
    httpAgent: new https.Agent({
        cert: fs.readFileSync('/path/to/client-cert.pem'),
        key: fs.readFileSync('/path/to/client-key.pem'),
    }),
});

const completion = await client.chat.completions.create({
    model: 'grok-4.7',
    messages: [
        { role: 'user', content: 'Hello, world!' }
    ],
});

console.log(completion.choices[0].message.content);
```

### Testing the setup

Adapted (not in the official docs): dropped `-v` so the `Authorization` header (the API key) is not echoed to stderr, and added `--write-out '%{http_code}\n'` to print the status code (`403` = certificate not accepted).

```bash
curl --write-out '%{http_code}\n' https://mtls.api.x.ai/v1/api-key \
  --cert /path/to/client-cert.pem \
  --key /path/to/client-key.pem \
  -H "Authorization: Bearer $XAI_API_KEY"
```

## Options / Props

### Rotating certificates

| Scenario | What to Do |
|----------|------------|
| **Renewing a client certificate** (same CA, same CN) | Nothing. Just start using the new certificate. |
| **Updating your CA** (e.g., new intermediate) | Contact support@x.ai to upload the updated CA bundle. |
| **Switching to a different CA entirely** | Contact support@x.ai to register the new CA certificate. |

## Notes

- As of 2026-12-23 the examples on the official page use `mtls.api.grok.com`. This skill keeps `api.x.ai`: no official announcement of a host change, switch date or status of the old host was found in the release notes. Source: https://docs.grok.com/developers/advanced-api-usage/mtls.md
- mTLS is an enterprise feature; contact support@x.ai to enable it.
- You still need a valid API key on every request. mTLS is an additional layer, not a replacement.
- Every request passes two checks: certificate verification (invalid or missing certificate: `403 Forbidden`) and API key verification (invalid or missing key: `401 Unauthorized`). Rate limits, billing and model access are identical to the standard endpoint.
- If mTLS is enabled as required for your team, requests to `api.x.ai` are rejected because no client certificate is presented.
- mTLS is available on the global `mtls.api.x.ai` endpoint; for regional endpoints, contact support.
- X.509 certificates in PEM format are required for both the CA certificate and client certificates.
- mTLS is configured at the team level; all API keys in the team share it.
- A successful test response confirms both certificate and API key; on `403 Forbidden`, check that your certificate is signed by the CA you provided.
- Adapted from the official docs: the mTLS test drops `curl -v`, which prints the request headers including `Authorization: Bearer $XAI_API_KEY` to stderr, and prints only the HTTP status code with `--write-out`.
- Source: https://docs.grok.com/developers/advanced-api-usage/mtls (retrieved 2026-12-07)

## Related

- [Regional endpoints](./regions.md)
