---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/javascript-object-model
---

# JavaScript context Object

A `context` object is created for each request/response transaction executed by an API proxy. It exposes methods to get, set and remove variables, plus the four message child objects. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately).

## Signature / Usage

### getVariable(), setVariable(), removeVariable()

`context.getVariable()` retrieves the value of a pre-defined or custom variable.

```javascript
context.getVariable("variable-name");
```

```javascript
var year = context.getVariable('system.time.year');
```

`context.setVariable()` sets a custom variable or any writable pre-defined variable.

```javascript
context.setVariable("variable-name", value);
```

Example that writes the pre-defined `target.url` from the variable `USER.name`:

Adapted (not in the official docs): the value of `USER.name` is passed through `encodeURIComponent`, and the `user` query parameter is left out when the variable is missing.

```javascript
var user = context.getVariable("USER.name");
context.setVariable("target.url", "http://mocktarget.apigee.net/user" + (user ? "?user=" + encodeURIComponent(user) : ""));
```

`context.removeVariable()` removes a variable from the context.

```javascript
context.removeVariable('variable-name');
```

### context.flow

Set an HTTP header only on the targetRequest flow:

```javascript
if (context.flow=="TARGET_REQ_FLOW") {
     context.targetRequest.headers['TARGET-HEADER-X']='foo';
}
```

Set the content only on the proxyResponse flow:

```javascript
if (context.flow=="PROXY_RESP_FLOW") {
     context.proxyResponse.content='bar';
}
```

### context.session

```javascript
context.session['key']  = 123;
```

```javascript
var value = context.session['key']; // 123
```

### The .asXML notation

`*.content` and `*.content.asXML` can both be used in a string context. With `*.content` the string includes all declarations and XML comments; with `*.content.asXML` the string is cleaned of declarations and comments. Only the `.asXML` form lets you traverse the XML hierarchy by element and attribute names.

`msg.content`:

```text
<?xml version="1.0" encoding="UTF-8"?>
<yahoo:error xmlns:yahoo="http://yahooapis.com/v1/base.rng" xml:lang="en-US">
   <yahoo:description>Please provide valid credentials. OAuth oauth_problem="unable_to_determine_oauth_type", realm="yahooapis.com"
   </yahoo:description>
</yahoo:error>
<!-- mg023.mail.gq1.yahoo.com uncompressed/chunked Sat Dec 14 01:23:35 UTC 2013 -->
```

`msg.content.asXML`:

```text
<?xml version="1.0" encoding="UTF-8"?>
<yahoo:error xmlns:yahoo="http://yahooapis.com/v1/base.rng" xml:lang="en-US">
   <yahoo:description>Please provide valid credentials. OAuth oauth_problem="unable_to_determine_oauth_type", realm="yahooapis.com"
   </yahoo:description>
</yahoo:error>
```

## Options / Props

### context object summary

| Name | Description | Properties |
|------|-------------|------------|
| `context` | A wrapper for the message processing pipeline context and the request and response flows executed by the ProxyEndpoint and TargetEndpoint. | flow, session |
| `context.proxyRequest` | The inbound request message to the ProxyEndpoint (from the requesting app to the API proxy). | headers, query parameters, method, body, url |
| `context.targetRequest` | The outbound request message from the TargetEndpoint (from the API proxy to the backend service). | headers, query parameters, method, body, url |
| `context.targetResponse` | The inbound target response message (from the backend service to the API proxy). | headers, content, status |
| `context.proxyResponse` | The outbound proxy response message (from the API proxy to the requesting app). | headers, content, status |
| `context.flow` | The name of the current flow. | `PROXY_REQ_FLOW`, `PROXY_RESP_FLOW`, `TARGET_REQ_FLOW`, `TARGET_RESP_FLOW` |
| `context.session` | A map of name/value pairs used to pass objects between two steps executing in the same context, for example `context.session['key'] = 123`. | - |

### context.\*Request properties (`context.proxyRequest`, `context.targetRequest`)

The shorthand object `request` refers to either one, depending on where the code executes.

| Property | Description | Examples |
|----------|-------------|----------|
| `url` | Read/write convenience property combining scheme, host, port, path and query parameters. Composed from `protocol` (for example HTTP, HTTPS), `port` (for example :80, :443), `host` (for example www.example.com) and `path` (for example /v1/mocktarget). Getting `url` returns `protocol://host:port/path?queryParams`. | `context.targetRequest.url = 'http://www.example.com/path?q1=1'` and `context.targetRequest.protocol ='https';` |
| `headers` | HTTP request headers as a mapping of `String => List`. | `context.proxyRequest.headers['Content-Type']` returns `application/json` for a request with that header. |
| `queryParams` | The request query parameters as a mapping of `String => List`. | For `?city=PaloAlto&city=NewYork`: `context.proxyRequest.queryParams['city'];` is `PaloAlto`, `[0]` is `PaloAlto`, `[1]` is `NewYork`, `context.proxyRequest.queryParams['city'].length();` is `2`. |
| `method` | The HTTP verb (GET, POST, PUT, DELETE, PATCH, and so on). | `context.proxyRequest.method;` returns `POST` for a `POST /v1/blogs` request. |
| `body` | The message body of the request, with the members `context.targetRequest.body.asXML;`, `context.targetRequest.body.asJSON;` and `context.targetRequest.body.asForm;`. | XML: `var name = context.targetRequest.body.asXML.name;`; XML attribute (`@` notation): `var number = context.targetRequest.body.asXML.@number;`; JSON: `var a = context.proxyRequest.body.asJSON.a;`; form (`vehicle=Car&vehicle=Truck`): `v0 = context.proxyRequest.body.asForm['vehicle'][0];` |

### context.\*Response properties (`context.proxyResponse`, `context.targetResponse`)

The shorthand object `response` refers to either one, depending on where the code executes.

| Property | Description | Examples |
|----------|-------------|----------|
| `headers` | The HTTP headers of the response as a mapping of `String => List`. | `var cookie = context.targetResponse.headers['Set-Cookie'];` |
| `status` | The status code with the status message; both are available as properties. | `var status = context.targetResponse.status.code;` is `200`; `var msg = context.targetResponse.status.message;` is `"OK"`. |
| `content` | The HTTP body of the response, with the members `context.targetResponse.content.asXML;` and `context.targetResponse.content.asJSON;`. | - |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/javascript-object-model (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- A complete proxy flow has four phases, each with a message object that is a child of `context`: `context.proxyRequest` (inbound request from the client), `context.targetRequest` (outbound request to the backend), `context.proxyResponse` (outbound response to the client) and `context.targetResponse` (the inbound response from the backend service; the source text calls it the "inbound request message received from the backend service").
- Each flow name encompasses the PreFlow, PostFlow and any conditional flows defined in the ProxyEndpoint(s) or TargetEndpoint(s). `context.flow` is useful for reusable JavaScript that must check the current flow before running its logic.
- `context.session` and `context.getVariable()` / `context.setVariable()` are not interchangeable; the source points to an Apigee Community discussion (https://discuss.google.dev/t/what-is-the-difference-between-context-session-hello-and-context-setvaraible-hello/11150). A working sample that uses `context.session` is the Asynchronous callout sample proxy (https://github.com/apigee/api-platform-samples/tree/master/sample-proxies/async-callout).
- The `setVariable()` example builds a `target.url` with a plain `http://` URL to the Apigee mock target, as the source writes it.
- Adapted from the official docs: the source writes `context.setVariable("target.url", "http://mocktarget.apigee.net/user?user="+context.getVariable("USER.name"));`, which puts the raw value into the query string (a value containing `&`, `#` or `=` changes the target URL, and a missing variable gives `?user=null`). The sample encodes the value with `encodeURIComponent` and omits the parameter when the variable is missing.
- The source shows the request and response examples as code blocks inside table cells; they are kept as inline code here. The `msg.content` samples are in `text` fences because they are XML documents with namespace prefixes shown as examples of output.
- Flow variables are listed in the Flow variables reference (https://docs.cloud.google.com/apigee/docs/api-platform/reference/variables-reference); ExtractVariables is documented at https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/extract-variables-policy.

## Related

- [javascript-object-model.md](./javascript-object-model.md)
- [javascript-httpclient.md](./javascript-httpclient.md)
