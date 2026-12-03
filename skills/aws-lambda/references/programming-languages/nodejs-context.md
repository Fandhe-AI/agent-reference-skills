---
source: https://docs.aws.amazon.com/lambda/latest/dg/nodejs-context.html
---

# Using the Lambda context object to retrieve Node.js Event Function information

## Signature / Usage

When Lambda runs your function, it passes a context object to the [handler](https://docs.aws.amazon.com/lambda/latest/dg/nodejs-handler.html). This object provides methods and properties that provide information about the invocation, function, and execution environment.

**Context methods**
- `getRemainingTimeInMillis()` – Returns the number of milliseconds left before the execution times out.

**Context properties**
- `functionName` – The name of the Lambda function.
- `functionVersion` – The [version](https://docs.aws.amazon.com/lambda/latest/dg/configuration-versions.html) of the function.
- `invokedFunctionArn` – The Amazon Resource Name (ARN) that's used to invoke the function. Indicates if the invoker specified a version number or alias.
- `memoryLimitInMB` – The amount of memory that's allocated for the function.
- `awsRequestId` – The identifier of the invocation request.
- `logGroupName` – The log group for the function.
- `logStreamName` – The log stream for the function instance.
- `identity` – (mobile apps) Information about the Amazon Cognito identity that authorized the request.
  - `cognitoIdentityId` – The authenticated Amazon Cognito identity.
  - `cognitoIdentityPoolId` – The Amazon Cognito identity pool that authorized the invocation.
- `clientContext` – (mobile apps) Client context that's provided to Lambda by the client application.
  - `client.installation_id`
  - `client.app_title`
  - `client.app_version_name`
  - `client.app_version_code`
  - `client.app_package_name`
  - `env.platform_version`
  - `env.platform`
  - `env.make`
  - `env.model`
  - `env.locale`
  - `custom` – Custom values that are set by the client application. 
- `callbackWaitsForEmptyEventLoop` – By default (`true`), when using a callback-based function handler, Lambda waits for the event loop to be empty after the callback runs before ending the function invoke. Set to `false` to send the response and end the invoke immediately after the callback runs instead of waiting for the event loop to be empty. Outstanding events continue to run during the next invocation. Note that Lambda supports callback-based function handlers for Node.js 22 and earlier runtimes only.

The following example function logs context information and returns the location of the logs.

**Example index.js file**  

```javascript
exports.handler = async function(event, context) {
  console.log('Remaining time: ', context.getRemainingTimeInMillis())
  console.log('Function name: ', context.functionName)
  return context.logStreamName
}
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/nodejs-context.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/nodejs-context.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)

## Related

- [programming-languages](./README.md)
- [lambda-nodejs](./lambda-nodejs.md)
- [nodejs-handler](./nodejs-handler.md)
- [nodejs-package](./nodejs-package.md)
- [nodejs-image](./nodejs-image.md)
- [nodejs-layers](./nodejs-layers.md)
- [nodejs-logging](./nodejs-logging.md)
- [nodejs-tracing](./nodejs-tracing.md)
- [lambda-typescript](./lambda-typescript.md)
- [lambda-python](./lambda-python.md)
