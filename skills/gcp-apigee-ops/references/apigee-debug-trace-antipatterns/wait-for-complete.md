---
source: https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/wait-for-complete
---

# Antipattern: using waitForComplete() in JavaScript code

In a JavaScript policy, the `httpClient` object (methods `get` and `send`, both asynchronous) returns an `exchange` object before the HTTP request completes. Calling `exchange.waitForComplete()` blocks the executing thread until the request completes, which has performance implications. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately).

## Signature / Usage

### Antipattern

```javascript
// Send the HTTP request
var exchangeObj = httpClient.get("http://example.com");
// Wait until the request is completed
exchangeObj.waitForComplete();
// Check if the request was successful
if (exchangeObj.isSuccess())  {

    response = exchangeObj.getResponse();
    context.setVariable('example.status', response.status);
} else {
   error = exchangeObj.getError();
   context.setVariable('example.error', 'Woops: ' + error);
}
```

### Best practice: pass a callback to httpClient

When a callback is used, the thread sends the request and returns to the pool. When the request completes, a task is added to the task queue and a pool thread executes the callback by task priority.

```javascript
function onComplete(response,error) {
 // Check if the HTTP request was successful
    if (response) {
      context.setVariable('example.status', response.status);
     } else {
      context.setVariable('example.error', 'Woops: ' + error);
     }
}
// Specify the callback Function as an argument
httpClient.get("http://example.com", onComplete);
```

## Options / Props

| Item | Value in the source |
|------|---------------------|
| Thread limit | Up to 30% of threads on a Message Processor can concurrently execute JavaScript code |
| Failure when exceeded | Subsequent requests fail with `500 Internal Server Error` and a `Timed out` error message, even before the JavaScript policy itself times out |
| Typical trigger | A slow backend or high traffic with many concurrent `waitForComplete()` calls |

## Notes

- Diagnosing is tricky: the JavaScript fails with `Timed out` although the specific JavaScript policy's time limit has not elapsed.
- The source's other samples (the basic `httpClient.send(new Request(...))` call and the `waitForComplete()` token example) are omitted. The examples use `http://example.com` as a placeholder backend URL.
- The JavaScript policy and the JavaScript object model (`httpClient`) belong to `gcp-apigee`: https://docs.cloud.google.com/apigee/docs/api-platform/reference/javascript-object-model#makingjavascriptcalloutswithhttpclient
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/wait-for-complete (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [antipatterns-overview.md](./antipatterns-overview.md)
- [invoking-management.md](./invoking-management.md)
