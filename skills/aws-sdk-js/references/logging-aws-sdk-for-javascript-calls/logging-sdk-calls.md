---
source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/logging-sdk-calls.html
---

# Logging AWS SDK for JavaScript Calls

## Signature / Usage

The AWS SDK for JavaScript is instrumented with a built-in logger so you can log API calls you make with the SDK for JavaScript.

To turn on the logger and print log entries in the console, configure the service client using the optional `logger` parameter. The example below enables client logging while ignoring trace and debug outputs.

```javascript
new S3Client({
  logger: {
    ...console,
    debug(...args) {},
    trace(...args) {},
  },
});
```

### Using middleware to log requests

The AWS SDK for JavaScript uses a middleware stack to control the lifecycle of an operation call. Each middleware in the stack calls the next middleware after making any changes to the request object. This also makes debugging issues in the stack much easier since you can see exactly which middleware have been called leading up to an error. Here is an example of logging requests using middleware:

```javascript
const client = new DynamoDB({ region: "us-west-2" });

client.middlewareStack.add(
  (next, context) => async (args) => {
    console.log("AWS SDK context", context.clientName, context.commandName);
    console.log("AWS SDK request input", args.input);
    const result = await next(args);
    console.log("AWS SDK request output:", result.output);
    return result;
  },
  {
    name: "MyMiddleware",
    step: "build",
    override: true,
  }
);

await client.listTables({});
```

In the example above, a middleware is added to the DynamoDB client’s middleware stack. The first argument is a function that accepts `next`, the next middleware in the stack to call, and `context`, an object that contains some information about the operation being called. It returns a function that accepts `args`, an object that contains the parameters passed to the operation and the request, and it returns the result from calling the next middleware with `args`.

## Notes

- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/logging-sdk-calls.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/logging-sdk-calls.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10)
- The middleware example prints the request input and the response output to the console as is; either can contain sensitive values, so outside debugging, restrict or mask what is logged.

## Related

- [logging-aws-sdk-for-javascript-calls](./README.md)
