---
source: https://docs.aws.amazon.com/lambda/latest/dg/config-rs-write-functions.html
---

# Writing response streaming-enabled Lambda functions

## Signature / Usage

Writing the handler for response streaming functions is different than typical handler patterns. When writing streaming functions, be sure to do the following:
- Wrap your function with the `awslambda.streamifyResponse()` decorator. The `awslambda` global object is provided by Lambda's Node.js runtime environment.
- End the stream gracefully to ensure that all data processing is complete.

### Configuring a handler function to stream responses

To indicate to the runtime that Lambda should stream your function's responses, you must wrap your function with the `streamifyResponse()` decorator. This tells the runtime to use the proper logic path for streaming responses and enables the function to stream responses.

The `streamifyResponse()` decorator accepts a function that accepts the following parameters:
- `event` – Provides information about the function URL's invocation event, such as the HTTP method, query parameters, and the request body.
- `responseStream` – Provides a writable stream.
- `context` – Provides methods and properties with information about the invocation, function, and execution environment.

The `responseStream` object is a [Node.js `writableStream`](https://nodesource.com/blog/understanding-streams-in-nodejs/). As with any such stream, you should use the `pipeline()` method.

> [!NOTE]
> The `awslambda` global object is automatically provided by Lambda's Node.js runtime and no import is required.

**Example response streaming-enabled handler**

```
import { pipeline } from 'node:stream/promises';
import { Readable } from 'node:stream';

export const echo = awslambda.streamifyResponse(async (event, responseStream, _context) => {
  // As an example, convert event to a readable stream.
  const requestStream = Readable.from(Buffer.from(JSON.stringify(event)));

  await pipeline(requestStream, responseStream);
});
```

While `responseStream` offers the `write()` method to write to the stream, we recommend that you use [`pipeline()`](https://nodejs.org/api/stream.html#streampipelinesource-transforms-destination-callback) wherever possible. Using `pipeline()` ensures that the writable stream is not overwhelmed by a faster readable stream.

### Ending the stream

Make sure that you properly end the stream before the handler returns. The `pipeline()` method handles this automatically.

For other use cases, call the `responseStream.end()` method to properly end a stream. This method signals that no more data should be written to the stream. This method isn't required if you write to the stream with `pipeline()` or `pipe()`.

Starting with Node.js 24, Lambda no longer waits for unresolved promises to complete after your handler returns or the response stream ends. If your function depends on additional asynchronous operations, such as timers or fetches, you should `await` them in your handler.

**Example ending a stream with pipeline()**

Adapted (not in the official docs): added the `Readable` import and the `requestStream` definition, taken from the preceding example, because the source example references `requestStream` without defining it.

```
import { pipeline } from 'node:stream/promises';
import { Readable } from 'node:stream';

export const handler = awslambda.streamifyResponse(async (event, responseStream, _context) => {
  // As an example, convert event to a readable stream.
  const requestStream = Readable.from(Buffer.from(JSON.stringify(event)));

  await pipeline(requestStream, responseStream);
});
```

**Example ending a stream without pipeline()**

```
export const handler = awslambda.streamifyResponse(async (event, responseStream, _context) => {
  responseStream.write("Hello ");
  responseStream.write("world ");
  responseStream.write("from ");
  responseStream.write("Lambda!");
  responseStream.end();
});
```

## Notes

- Adapted from the official docs: the "ending a stream with pipeline()" example uses `requestStream` without defining it; the definition and `Readable` import from the previous example were added.
- Source: https://docs.aws.amazon.com/lambda/latest/dg/config-rs-write-functions.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/config-rs-write-functions.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)

## Related

- [configuring-event-functions](./README.md)
- [configuration-response-streaming](./configuration-response-streaming.md)
- [config-rs-invoke-furls](./config-rs-invoke-furls.md)
