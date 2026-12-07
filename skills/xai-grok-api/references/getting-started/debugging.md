---
source: https://docs.grok.com/developers/debugging
---

# Debugging errors

HTTP status codes returned by the Grok API, their causes and solutions.

## Signature / Usage

Snippet taken from https://docs.grok.com/developers/quickstart

```bash
curl https://api.x.ai/v1/responses \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "grok-4.7",
    "input": "Fix this function and explain the bug: function median(a){a.sort();return a[a.length/2]}"
  }'
```

## Options / Props

### 4XX status codes

| Status | Endpoints | Cause | Solution |
| --- | --- | --- | --- |
| **400** Bad Request | All endpoints | • A `POST` request body specified an invalid argument, or a `GET` request with a dynamic route has an invalid URL param.<br>• An incorrect API key was supplied. | Check your request body or request URL. |
| **401** Unauthorized | All endpoints | No authorization header or an invalid authorization token was provided. | Supply an `Authorization: Bearer <XAI_API_KEY>` header. You can get a new API key on Grok Console (https://console.x.ai). |
| **403** Forbidden | All endpoints | • Your API key or team doesn't have permission to perform the action.<br>• Your API key or team is blocked. | Ask your team admin for permission. |
| **404** Not Found | All endpoints | • A model specified in a `POST` request body was not found.<br>• The endpoint URL is invalid (misspelled URL). | Check your request body and endpoint URL against the API Reference (https://docs.grok.com/developers/rest-api-reference). |
| **405** Method Not Allowed | All endpoints | The request method is not allowed. For example, sending a `POST` to an endpoint that only supports `GET`. | Check your request method against the API Reference. |
| **415** Unsupported Media Type | Endpoints supporting `POST` | • The `POST` request has an empty body.<br>• The `Content-Type: application/json` header is missing. | • Add a valid request body.<br>• Set the `Content-Type: application/json` header. |
| **422** Unprocessable Entity | Endpoints supporting `POST` | A field in the `POST` request body has an invalid format. | Check your request body against the API Reference. |
| **429** Too Many Requests | Inference endpoints | You are sending requests too frequently and have reached the rate limit. | Reduce your request rate or increase your rate limit on Grok Console (https://console.x.ai). |

### 2XX status codes

| Status | Endpoints | Cause | Solution |
| --- | --- | --- | --- |
| **202** Accepted | `/v1/chat/deferred-completion/{request_id}` | Your deferred chat completion request is queued for processing, but the response is not yet available. | Wait for the request to finish processing. |

## Notes

- If there is an ongoing service disruption, visit https://status.x.ai for the latest updates. The status is also available via RSS at https://status.x.ai/feed.xml. The service status is also indicated in the navigation bar of the docs site.
- Most of the errors will be accompanied by an error message that is self-explanatory. For typical status codes of each endpoint, visit the API Reference (https://docs.grok.com/developers/rest-api-reference).
- Bug report: if you believe you have encountered a bug, email support@x.ai (subject `API Bug Report`) with your API request and response and relevant logs. You can also chat in the `#help` channel of the xAI API Developer Discord (https://discord.gg/x-ai).
- Source: https://docs.grok.com/developers/debugging (retrieved 2026-12-07)

## Related

- [Rate limits](./rate-limits.md)
- [Quickstart](./quickstart.md)
