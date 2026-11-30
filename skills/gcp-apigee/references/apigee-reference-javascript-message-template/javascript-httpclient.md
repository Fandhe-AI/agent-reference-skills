---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/javascript-object-model
---

# JavaScript httpClient

`httpClient` makes multiple, parallel, asynchronous HTTP requests to any URL from custom JavaScript running in an API proxy flow. It is exposed by the Apigee JavaScript object model and is useful for composite services or mashups, for example consolidating several backend calls into one API method. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately).

## Signature / Usage

### Basic pattern

Instantiate a `Request` object, assign it a URL, and call `httpClient.send` with it.

```javascript
var myRequest = new Request();
myRequest.url = "http://www.example.com";
var exchangeObj = httpClient.send(myRequest);
```

### httpClient.get()

A convenience method for simple HTTP `GET` requests, with no support for HTTP headers.

```javascript
var exchangeObj = httpClient.get(url);
```

### Request with headers and a non-blocking callback

The source's example below passes a `Request` object that carries headers to `httpClient.get()`, although the same source describes `get()` as a URL-only convenience method with no support for HTTP headers, and shows a callback only with `httpClient.get()`. Check in a test environment that the headers reach the backend before relying on this form.

```javascript
// Add the required the headers for making a specific API request
var headers = {'X-SOME-HEADER' : 'some value' };
// Make a GET API request along with headers
var myRequest = new Request("http://www.example.com","GET",headers);

// Define the callback function and process the response from the GET API request
function onComplete(response,error) {
 // Check if the HTTP request was successful
    if (response) {
      context.setVariable('example.status', response.status);
     } else {
      context.setVariable('example.error', 'Woops: ' + error);
     }
}

// Specify the callback Function as an argument
httpClient.get(myRequest, onComplete);
```

## Options / Props

### exchange object methods

`httpClient.get()` returns an `exchange` object. It has no properties and exposes these methods.

| Method | Returns | Description |
|--------|---------|-------------|
| `isError()` | Boolean | `true` if the httpClient was unable to connect to the server. HTTP status codes `4xx` and `5xx` result in `isError()` `false`, because the connection completed and a valid response code was returned. If `isError()` returns `true`, `getResponse()` returns the JavaScript `undefined`. |
| `isSuccess()` | Boolean | `true` if the send was complete and successful. |
| `isComplete()` | Boolean | `true` if the request is complete. |
| `waitForComplete()` | - | Pauses the thread until the request is complete (by success or error). Not recommended; an antipattern. |
| `getResponse()` | object | The response object if `httpClient.send()` was complete and successful. It has the same methods and properties as `context.proxyResponse`. |
| `getError()` | string | If the call to `httpClient.send()` resulted in an error, the error message as a string. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/javascript-object-model (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The `httpClient` object is exposed to custom JavaScript that you attach to a proxy with the JavaScript policy (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/javascript-policy).
- Antipattern: use of `waitForComplete()` "is not recommended and is considered to be an antipattern. We recommend using callbacks instead." See https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/wait-for-complete. Using callbacks to process responses asynchronously is the recommended best practice.
- Logging is not a recommended use of the JavaScript policy. The MessageLogging policy is better suited for third-party logging platforms such as Splunk, Sumo and Loggly, and running it in the PostClientFlow (which executes after the response is sent to the client) improves proxy performance.
- Source inconsistency: the text above describes `httpClient.get(url)` as taking a URL with no header support, while the last example passes a `Request` object that carries headers and a callback to `httpClient.get(myRequest, onComplete)`. Verify against a running Apigee environment before relying on either form.
- The examples call the mock target and example hosts over plain `http://`, as the source writes them.

## Related

- [javascript-object-model.md](./javascript-object-model.md)
- [javascript-context-object.md](./javascript-context-object.md)
