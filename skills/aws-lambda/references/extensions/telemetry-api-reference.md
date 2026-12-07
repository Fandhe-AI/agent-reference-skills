---
source: https://docs.aws.amazon.com/lambda/latest/dg/telemetry-api-reference.html
---

# Lambda Telemetry API reference

## Signature / Usage

Use the Lambda Telemetry API endpoint to subscribe extensions to telemetry streams. You can retrieve the Telemetry API endpoint from the `AWS_LAMBDA_RUNTIME_API` environment variable. To send an API request, append the API version (`2022-07-01/`) and `telemetry/`. For example:

```
http://${AWS_LAMBDA_RUNTIME_API}/2022-07-01/telemetry/
```

For the OpenAPI Specification (OAS) definition of the subscription responses version `2025-01-29`, see the following:
- **HTTP** – [telemetry-api-http-schema.zip](https://docs.aws.amazon.com/lambda/latest/dg/samples/events_http_schema_v2025_01_29.zip)
- **TCP** – [telemetry-api-tcp-schema.zip](https://docs.aws.amazon.com/lambda/latest/dg/samples/events_tcp_schema_v2025_01_29.zip)

### Subscribe

To subscribe to a telemetry stream, a Lambda extension can send a Subscribe API request.
- **Path** – `/telemetry`
- **Method** – `PUT`
- **Headers**
  - `Content-Type`: `application/json`
  - `Lambda-Extension-Identifier`: the extension identifier (UUID string) returned when the extension registered with the Extensions API (required)
- **Request body parameters**
  - **schemaVersion**
    - Required: Yes
    - Type: String
    - Valid values: `"2025-01-29"`, `"2022-12-13"`, or `"2022-07-01"`
    - **Note:** Lambda Managed Instances require `"2025-01-29"`. This version is backward compatible with Lambda (default) functions.
  - **destination** – The configuration settings that define the telemetry event destination and the protocol for event delivery.
    - Required: Yes
    - Type: Object

      ```
      {
          "protocol": "HTTP",
          "URI": "http://sandbox.localdomain:8080"
      }
      ```

    - **protocol** – The protocol that Lambda uses to send telemetry data.
      - Required: Yes
      - Type: String
      - Valid values: `"HTTP"`\|`"TCP"`
    - **URI** – The URI to send telemetry data to.
      - Required: Yes
      - Type: String
    - For more information, see [Specifying a destination protocol](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-api.html#telemetry-api-destination).
  - **types** – The types of telemetry that you want the extension to subscribe to.
    - Required: Yes
    - Type: Array of strings
    - Valid values: `"platform"`\|`"function"`\|`"extension"`
  - **buffering** – The configuration settings for event buffering.
    - Required: No
    - Type: Object

      ```
      {
         "buffering": {
              "maxItems": 1000,
              "maxBytes": 262144,
              "timeoutMs": 100
         }
      }
      ```

    - **maxItems** – The maximum number of events to buffer in memory.
      - Required: No
      - Type: Integer
      - Default: unconfirmed (the official pages disagree (1,000 on telemetry-api-reference.html, 10,000 on telemetry-api.html); not confirmed, so set `maxItems` explicitly)
      - Minimum: 1,000
      - Maximum: 10,000
    - **maxBytes** – The maximum volume of telemetry (in bytes) to buffer in memory.
      - Required: No
      - Type: Integer
      - Default: 262,144
      - Minimum: 262,144
      - Maximum: 1,048,576
    - **timeoutMs** – The maximum time (in milliseconds) to buffer a batch.
      - Required: No
      - Type: Integer
      - Default: 1,000
      - Minimum: 25
      - Maximum: 30,000
    - For more information, see [Configuring memory usage and buffering](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-api.html#telemetry-api-buffering).

#### Example Subscribe API request

```
PUT http://${AWS_LAMBDA_RUNTIME_API}/2022-07-01/telemetry HTTP/1.1
Lambda-Extension-Identifier: a1b2c3d4-5678-90ab-cdef-EXAMPLE11111
{
   "schemaVersion": "2025-01-29",
   "types": [
        "platform",
        "function",
        "extension"
   ],
   "buffering": {
        "maxItems": 1000,
        "maxBytes": 262144,
        "timeoutMs": 100
   },
   "destination": {
        "protocol": "HTTP",
        "URI": "http://sandbox.localdomain:8080"
   }
}
```

If the Subscribe request succeeds, the extension receives an HTTP 200 success response:

```
HTTP/1.1 200 OK
"OK"
```

If the Subscribe request fails, the extension receives an error response. For example:

```
HTTP/1.1 400 OK
{
    "errorType": "ValidationError",
    "errorMessage": "URI port is not provided; types should not be empty"
}
```

Here are some additional response codes that the extension can receive:
- 200 – Request completed successfully
- 202 – Request accepted. Subscription request response in local testing environment
- 400 – Bad request
- 500 – Service error

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/telemetry-api-reference.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/telemetry-api-reference.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Corrected from the official docs: the source says "samples/events_http_schema_v2025_01_29.zip"; the link is relative to the guide directory and does not resolve inside this skill, so it is expanded to https://docs.aws.amazon.com/lambda/latest/dg/samples/events_http_schema_v2025_01_29.zip (HTTP 200 on 2026-12-07).
- Corrected from the official docs: the source says "samples/events_tcp_schema_v2025_01_29.zip"; the link is relative to the guide directory and does not resolve inside this skill, so it is expanded to https://docs.aws.amazon.com/lambda/latest/dg/samples/events_tcp_schema_v2025_01_29.zip (HTTP 200 on 2026-12-07).
- Corrected from the official docs: the source shows `"maxBytes": 256*1024`, which is not valid JSON; the bodies here use the integer `262144` (256 x 1024, the documented default and minimum).
- Corrected from the official docs: the source subscription request example omits the `Lambda-Extension-Identifier` header, but the request needs the identifier obtained at registration; the header is added to the Headers list and the example.
- Source inconsistency: telemetry-api-reference.html (retrieved 2026-12-07) says `maxItems` "Default: 1,000" while telemetry-api.html says "Default: 10,000" (both Minimum 1,000, Maximum 10,000). The default is not confirmed, so both pages mark it unconfirmed in the body; always set `maxItems` explicitly in the subscription request. The `"maxItems": 1000` in the request examples is an example value, not the default.

## Related

- [extensions](./README.md)
- [telemetry-api](./telemetry-api.md)
- [telemetry-schema-reference](./telemetry-schema-reference.md)
