---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/javascript-object-model
---

# JavaScript Object Model

The Apigee JavaScript object model defines the objects available to JavaScript code that runs in an API proxy flow through the JavaScript policy. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). Objects are scoped to the flow, so some objects and properties exist only at specific points of the flow.

## Signature / Usage

### Use context and flow variables

```javascript
if (context.flow=="PROXY_REQ_FLOW") {
     var username = context.getVariable("request.formparam.user");
     context.setVariable("USER.name", username);
}
```

### Read policy properties through the properties object

Configuration of a JavaScript policy with `Properties`:

```xml
<Javascript name='JS-1' >
  <Properties>
    <Property name="number">8675309</Property>
    <Property name="firstname">Jenny</Property>
  </Properties>
  <ResourceURL>jsc://my-code.js</ResourceURL>
</Javascript>
```

Reading the properties in `my-code.js`:

```javascript
  print(properties.firstname);  // prints Jenny
  print(properties.number);  // 8675309
```

Configuration that names the output variable and the output style:

```xml
<Javascript name='JS-2' >
  <Properties>
    <Property name="output">my_output_variable</Property>
    <Property name="prettyPrint">true</Property>
  </Properties>
  <ResourceURL>jsc://emit-results.js</ResourceURL>
</Javascript>
```

Code in `emit-results.js`:

```javascript
var result = { prop1: "something", prop2 : "something else" } ;
if (properties.prettyPrint == "true") {
  context.setVariable(properties.output, JSON.stringify(result, null, 2));
}
else {
  context.setVariable(properties.output, JSON.stringify(result));
}
```

### Debug with print()

The `print()` function writes debug information to the Apigee Debug tool. Select **Output from all transactions** at the bottom of the Debug window; the output is also in the Debug property `stepExecution-stdout`.

Adapted (not in the official docs): the user name is passed through `encodeURIComponent`, and the `user` query parameter is left out when the query parameter is missing.

```javascript
if (context.flow=="PROXY_REQ_FLOW") {
     print("In proxy request flow");
     var username = context.getVariable("request.queryparam.user");
     print("Got query param: " + username);
     context.setVariable("USER.name", username);
     print("Set query param: " + context.getVariable("USER.name"));
}


if (context.flow=="TARGET_REQ_FLOW") {
     print("In target request flow");
     var username = context.getVariable("USER.name");
     var url = "http://mocktarget.apigee.net/user?"
     context.setVariable("target.url", username ? url + "user=" + encodeURIComponent(username) : url);
     print("Callout to URL: ", context.getVariable("target.url"));
}
```

## Options / Props

### Objects created in the scope of each JavaScript execution

| Name | Description |
|------|-------------|
| `context` | Provides access to the message context. |
| `request` | Shorthand for the ambient request: `context.proxyRequest` in a proxy endpoint flow, `context.targetRequest` in a target flow. |
| `response` | Shorthand for the ambient response: `context.proxyResponse` in a proxy endpoint flow, `context.targetResponse` in a target flow. |
| `crypto` | Provides hash functions, date formatting (`crypto.dateFormat()`) and WS-Security signing and validation; no two-way encryption. The source describes it as hashing only. |
| `print` | A function that emits debug output. |
| `properties` | Read access to the `Properties` configured on the policy. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/javascript-object-model (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- `context` has global scope and is available everywhere in the proxy flow. Its four child objects are scoped to the ambient message: in a proxy endpoint flow `context.proxyRequest` and `context.proxyResponse` are in scope; in a target flow `context.targetRequest` and `context.targetResponse` are in scope.
- `context.flow` is set to `PROXY_REQ_FLOW` in the proxy request flow and to `TARGET_RESP_FLOW` in the target response flow; the getter and setter methods work directly on flow variables that other policies can consume.
- The JavaScript policy itself is documented in the `gcp-apigee` policy reference; the page links to https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/javascript-policy and to https://docs.cloud.google.com/apigee/docs/api-platform/reference/variables-reference for flow variables.
- Adapted from the official docs: the `print()` sample sets `target.url` to `url + "user=" + username`, which puts the raw query parameter value into the target URL (a value containing `&`, `#` or `=` changes the query string, and a missing parameter gives `user=null`). The sample encodes the value with `encodeURIComponent` and omits the parameter when the value is missing.
- The source marks the `<Javascript ...>` configuration blocks as JavaScript fences; they are XML policy configuration and are tagged `xml` here.

## Related

- [javascript-context-object.md](./javascript-context-object.md)
- [javascript-httpclient.md](./javascript-httpclient.md)
- [javascript-crypto-hash-date.md](./javascript-crypto-hash-date.md)
- [javascript-crypto-wssec.md](./javascript-crypto-wssec.md)
