---
source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/understanding-handling-request-response-data
---

# Understanding and Handling Request and Response Data

How request data (headers, query params, form data, XML or JSON payloads, resource URIs) flows from the ProxyEndpoint to the TargetEndpoint and back, and how policies access it through flow variables. By default all data in a request is passed unchanged to the backend, and all data in the response is passed unchanged to the requesting app. Applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### How request data reaches the backend

For an API proxy with virtual host `default`, domain `http://www.example.com` (from the environment group host names), proxy base path `/v1/weather`, TargetEndpoint `default` (route rule) and target URL `http://weather.yahooapis.com`, a client sends:

```bash
curl -X GET http://www.example.com/v1/weather/forecastrss?w=12797282
```

Apigee parses the request as follows and assigns the parts to flow variables:

```text
{request.verb} {proxy.basepath}/{proxy.pathsuffix}?{request.querystring}
```

The TargetEndpoint then makes the backend request:

```text
{request.verb} {target.basepath}/{proxy.pathsuffix}?{request.querystring}
```

The resource and query params are included automatically, so the backend request has the form:

```bash
curl -X GET http://weather.yahooapis.com/forecastrss?w=12797282
```

Headers and form params are also passed on:

```bash
curl -X GET -H 'Content-type:application/xml' http://www.example.com/v1/weather/forecastrss?w=12797282
```

```bash
curl -X POST -H "Content-type:application/json" -d \
  '{"email" : "janetutorialxml@example.com",
    "firstName" : "Jane",
    "lastName" : "Tutorial",
    "userName" : "jtutorialxml"
  }' \
  http://www.example.com/v1/register/user
```

### Reconstruct the incoming request URL

A JavaScript policy can assemble the request URL from its parts:

```javascript
var req_verb = context.getVariable('request.verb');
var req_scheme = context.getVariable('client.scheme');
var req_host = context.getVariable('request.header.host');
var req_request_uri = context.getVariable('request.uri');
var req_url = req_scheme + "://" + req_host + req_request_uri;
```

The result might look like `https://www.example.com/sample`.

## Options / Props

### Flow variables set for the example request

| Flow variable | Value |
|---|---|
| `request.verb` | `GET` |
| `proxy.basepath` | `/v1/weather` |
| `proxy.pathsuffix` | `forecastrss` |
| `request.querystring` | `w=12797282` |

### Variables for headers and form data

| Variables | Represent |
|---|---|
| `request.headers.count`, `request.headers.names` | Request headers |
| `request.formparams.count`, `request.formparams.names` | Form data |

### Parts of a message policies can access

| Message | Parts |
|---|---|
| Request | Headers, query parameters, form parameters, source IP address, HTTP message body |
| Response | Header, query parameters, form parameters, source IP address, HTTP message body, and so on |

### Common policies to access flow variables

| Policy | Purpose |
|---|---|
| AssignMessage | Creates or modifies HTTP request or response messages during an API proxy flow; also creates and populates new flow variables |
| ExtractVariables | Extracts content from messages (headers, URI paths, payloads, query parameters) using text patterns and sets a designated variable |
| JSONtoXML, XMLtoJSON | Convert messages between JSON and XML |
| JavaCallout, JavaScript, PythonScript, RegularExpressionProtection | Let you write a script to access flow variables holding request and response data |

## Notes

- Applies to Apigee and Apigee hybrid. There are many flow variables created during request and response processing; see the Flow variables reference (https://docs.cloud.google.com/apigee/docs/api-platform/reference/variables-reference).
- Typical reasons to modify request data: remove security information used by Apigee to validate requests, add data for tracking or analytics, and conditionally process the request based on request data (for example choosing among several TargetEndpoints, then stripping that data before the backend call).
- Policies transform a message by setting the appropriate variables (for example variables corresponding to headers) and can reject a request based on variable contents.
- The curl commands use plain `http://` against example hosts, as the source writes them.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/understanding-handling-request-response-data (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source lists the form-data variables as `request.formparam.count` and `request.formparam.names`; the Flow variables reference names them `request.formparams.count` and `request.formparams.names` (see [variables-reference.md](../apigee-reference-proxy-config/variables-reference.md)).

## Related

- [introduction-flow-variables.md](./introduction-flow-variables.md)
- [best-practices-api-proxy-design-and-development.md](./best-practices-api-proxy-design-and-development.md)
