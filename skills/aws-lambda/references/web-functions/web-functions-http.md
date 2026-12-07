---
source: https://docs.aws.amazon.com/lambda/latest/dg/web-functions-http.html
---

# HTTP requests and responses

## Signature / Usage

A Web Function endpoint accepts HTTP/1.1 requests and forwards them to your application over HTTP/1.1. Lambda rejects HTTP/1.0 requests with HTTP 505 (HTTP Version Not Supported). Lambda preserves the request method, path, query string, body, and most headers. It removes or changes headers that describe the connection between the client and the endpoint. It also adds headers that provide request context.

### HTTP methods

Web Function endpoints support `GET`, `HEAD`, `POST`, `PUT`, `PATCH`, `OPTIONS`, and `DELETE`.

Lambda rejects an unsupported method with an HTTP 400 response before the request reaches your application.

### Request headers

Lambda removes the following headers before it forwards a request:
- `Connection`, `Keep-Alive`, `Upgrade`, `Expect`, `TE`, and `Trailer`
- `Proxy-Authenticate`, `Proxy-Authorization`, and `Proxy-Connection`
- `X-Real-IP`
- `X-HTTP-Method-Override`, `X-HTTP-Method`, and `X-Method-Override`
- Headers whose names begin with `lambda-web-`, and headers named in the `Connection` header

Lambda validates or changes the following headers:
- `Host` – Must be the Web Function endpoint domain name (for example, `bcdfghjklmnpqrst.b7t.lambda-web.us-east-1.on.aws`), in lowercase and without a port. Lambda routes on this value and returns HTTP 404 if it doesn't match an endpoint, or HTTP 400 if the header is missing. Your application receives the endpoint domain name.
- `X-Forwarded-For` – Lambda appends the IP address of the connecting client as the last value. Earlier values come from the client and aren't validated. When a Amazon CloudFront distribution is in front of the endpoint, the last value is a CloudFront address.

Lambda forwards `X-Forwarded-Host` from the client without validation. Don't use it to build redirects, absolute URLs, or host-based authorization unless a front door that you control sets it.

Lambda adds the following headers:
- `lambda-web-request-id` – The identifier that Lambda assigns to the request.
- `lambda-web-endpoint-name` – The name of the endpoint that received the request.

For endpoints that use IAM authorization, Lambda validates the signed request and removes the `Authorization` header before forwarding it. For more information, see [Using the `IamAuth` authentication type](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-endpoint-access-control.html#web-functions-endpoint-access-control-iam).

### Response headers

Lambda removes connection-scoped headers and HTTP trailers from your application's response. Depending on the result of the request, Lambda can add the following headers:
- `lambda-web-request-id` – The request identifier. Use it to correlate a response with application and system logs.
- `lambda-web-logstream` – The Amazon CloudWatch Logs log stream that contains logs for the execution environment that handled the request.
- `lambda-web-error-type` – The error type, in the format `<Prefix>.<ErrorReason>` (for example, `Platform.EndpointRequestThrottle` or `Runtime.RequestTimeout`). Lambda omits this header for internal service errors and authorization failures. For the list of values, see [Web Function error types](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-troubleshooting.html#web-functions-troubleshooting-error-types).

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/web-functions-create.html

```bash
curl https://{{your-endpoint-domain-name}}/
```

## Options / Props

### Header limits

| Item | Limit | Behavior |
| --- | --- | --- |
| Request line, request headers, and terminating blank line | Up to 128 KiB in total | Lambda rejects a request that exceeds this limit with HTTP 431 (Request Header Fields Too Large) before the request reaches your application. |

For troubleshooting, see [Request header limits](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-troubleshooting.html#web-functions-troubleshooting-header-limits).

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/web-functions-http.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/web-functions-http.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/web-functions-create.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because it sends an HTTP request to a Web Function endpoint, which is the traffic the page describes.

## Related

- [web-functions](./README.md)
- [Lambda Web Function endpoint access control](./web-functions-endpoint-access-control.md)
