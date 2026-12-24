---
source: https://docs.aws.amazon.com/lambda/latest/dg/runtimes-extensions-api.html
---

# Using the Lambda Extensions API to create extensions

## Signature / Usage

Lambda Event Function authors use extensions to integrate Lambda with their preferred tools for monitoring, observability, security, and governance. Event Function authors can use extensions from AWS, [AWS Partners](https://docs.aws.amazon.com/lambda/latest/dg/extensions-api-partners.html), and open-source projects. For more information on using extensions, see [Introducing AWS Lambda Extensions](https://aws.amazon.com/blogs/aws/getting-started-with-using-your-favorite-operational-tools-on-aws-lambda-extensions-are-now-generally-available/) on the AWS Compute Blog. This section describes how to use the Lambda Extensions API, the Lambda execution environment lifecycle, and the Lambda Extensions API reference.

![The Extensions API and the Telemetry API connect Lambda and external extensions.](https://docs.aws.amazon.com/lambda/latest/dg/images/telemetry-api-concept-diagram.png)

As an extension author, you can use the Lambda Extensions API to integrate deeply into the Lambda [execution environment](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html). Your extension can register for Event Function and execution environment lifecycle events. In response to these events, you can start new processes, run logic, and control and participate in all phases of the Lambda lifecycle: initialization, invocation, and shutdown. In addition, you can use the [Runtime Logs API](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-logs-api.html) to receive a stream of logs.

An extension runs as an independent process in the execution environment and can continue to run after the Event Function invocation is fully processed. Because extensions run as processes, you can write them in a different language than the Event Function. We recommend that you implement extensions using a compiled language.

In this case, the extension is a self-contained binary that is compatible with supported runtimes. All [Lambda Event Function runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html) support extensions. If you use a non-compiled language, ensure that you include a compatible runtime in the extension.

Lambda also supports *internal extensions*. An internal extension runs as a separate thread in the runtime process. The runtime starts and stops the internal extension. An alternative way to integrate with the Lambda environment is to use language-specific [environment variables and wrapper scripts](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-modify.html). You can use these to configure the runtime environment and modify the startup behavior of the runtime process.

You can add extensions to an Event Function in two ways. For an Event Function deployed as a [.zip file archive](https://docs.aws.amazon.com/lambda/latest/dg/configuration-function-zip.html), you deploy your extension as a [layer](https://docs.aws.amazon.com/lambda/latest/dg/chapter-layers.html). For an Event Function defined as a container image, you add [the extensions](https://docs.aws.amazon.com/lambda/latest/dg/extensions-configuration.html#invocation-extensions-images) to your container image.

> [!NOTE]
> For example extensions and wrapper scripts, see [AWS Lambda Extensions](https://github.com/aws-samples/aws-lambda-extensions) on the AWS Samples GitHub repository.

### Lambda execution environment lifecycle

The lifecycle of the execution environment includes the following phases:
- `Init`: In this phase, Lambda creates or unfreezes an execution environment with the configured resources, downloads the code for the Event Function and all layers, initializes any extensions, initializes the runtime, and then runs the Event Function's initialization code (the code outside the main handler). The `Init` phase happens either during the first invocation, or in advance of Event Function invocations if you have enabled [provisioned concurrency](https://docs.aws.amazon.com/lambda/latest/dg/provisioned-concurrency.html).

  The `Init` phase is split into three sub-phases: `Extension init`, `Runtime init`, and `Function init`. These sub-phases ensure that all extensions and the runtime complete their setup tasks before the Event Function code runs.
- `Invoke`: In this phase, Lambda invokes the Event Function handler. After the Event Function runs to completion, Lambda prepares to handle another Event Function invocation.
- `Shutdown`: This phase is triggered if the Lambda Event Function does not receive any invocations for a period of time. In the `Shutdown` phase, Lambda shuts down the runtime, alerts the extensions to let them stop cleanly, and then removes the environment. Lambda sends a `Shutdown` event to each extension, which tells the extension that the environment is about to be shut down.

Each phase starts with an event from Lambda to the runtime and to all registered extensions. The runtime and each extension signal completion by sending a `Next` API request. Lambda freezes the execution environment when each process has completed and there are no pending events.

![Lambda execution environment lifecycle for extensions.](https://docs.aws.amazon.com/lambda/latest/dg/images/Overview-Full-Sequence.png)

#### Init phase

During the `Extension init` phase, each extension needs to register with Lambda to receive events. Lambda uses the full file name of the extension to validate that the extension has completed the bootstrap sequence. Therefore, each `Register` API call must include the `Lambda-Extension-Name` header with the full file name of the extension.

You can register up to 10 extensions for an Event Function. This limit is enforced through the `Register` API call.

After each extension registers, Lambda starts the `Runtime init` phase. The runtime process calls `functionInit` to start the `Function init` phase.

The `Init` phase completes after the runtime and each registered extension indicate completion by sending a `Next` API request.

> [!NOTE]
> Extensions can complete their initialization at any point in the `Init` phase.

![Sequence of events in the Lambda Init phase.](https://docs.aws.amazon.com/lambda/latest/dg/images/Init-Phase.png)

#### Invoke phase

When a Lambda Event Function is invoked in response to a `Next` API request, Lambda sends an `Invoke` event to the runtime and to each extension that is registered for the `Invoke` event.

> [!NOTE]
> **Lambda Managed Instances:** Extensions for Lambda Managed Instances functions cannot register for the `Invoke` event. Because Lambda Managed Instances supports concurrent invocations within a single execution environment, the `Invoke` event is not supported. Extensions can only register for the `Shutdown` event. If you need to track when invocations start and finish, use the `platform.report` platform event through the [Telemetry API](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-api.html).

During the invocation, external extensions run in parallel with the Event Function. They also continue running after the Event Function has completed. You can use this to capture diagnostic information or to send logs, metrics, and traces to a location of your choice.

After receiving the Event Function response from the runtime, Lambda returns the response to the client, even if extensions are still running.

The `Invoke` phase ends after the runtime and all extensions signal that they are done by sending a `Next` API request.

![Sequence of events in the Lambda Invoke phase.](https://docs.aws.amazon.com/lambda/latest/dg/images/Invoke-Phase.png)

**Event payload**: The event sent to the runtime (and the Lambda Event Function) carries the entire request, headers (such as `RequestId`), and payload. The event sent to each extension contains metadata that describes the event content. This lifecycle event includes the type of the event, the time that the Event Function times out (`deadlineMs`), the `requestId`, the invoked Event Function's Amazon Resource Name (ARN), and tracing headers.

Extensions that want to access the Event Function event body can use an in-runtime SDK that communicates with the extension. Event Function developers use the in-runtime SDK to send the payload to the extension when the Event Function is invoked.

Here is an example payload:

```
{
    "eventType": "INVOKE",
    "deadlineMs": 676051,
    "requestId": "3da1f2dc-3222-475e-9205-e2e6c6318895",
    "invokedFunctionArn": "arn:aws:lambda:us-east-1:123456789012:function:ExtensionTest",
    "tracing": {
        "type": "X-Amzn-Trace-Id",
        "value": "Root=1-5f35ae12-0c0fec141ab77a00bc047aa2;Parent=2be948a625588e32;Sampled=1"
    }
 }
```

**Duration limit**: The Event Function's timeout setting limits the duration of the entire `Invoke` phase. For example, if you set the Event Function timeout as 360 seconds, the Event Function and all extensions need to complete within 360 seconds. Note that there is no independent post-invoke phase. The duration is the total time it takes for your runtime and all your extensions' invocations to complete and is not calculated until the Event Function and all extensions have finished running.

**Performance impact and extension overhead**: Extensions can impact Event Function performance. As an extension author, you have control over the performance impact of your extension. For example, if your extension performs compute-intensive operations, the Event Function's duration increases because the extension and the Event Function code share the same CPU resources. In addition, if your extension performs extensive operations after the Event Function invocation completes, the Event Function duration increases because the `Invoke` phase continues until all extensions signal that they are completed.

> [!NOTE]
> Lambda allocates CPU power in proportion to the Event Function's memory setting. You might see increased execution and initialization duration at lower memory settings because the Event Function and extension processes are competing for the same CPU resources. To reduce the execution and initialization duration, try increasing the memory setting.

To help identify the performance impact introduced by extensions on the `Invoke` phase, Lambda outputs the `PostRuntimeExtensionsDuration` metric. This metric measures the cumulative time spent between the runtime `Next` API request and the last extension `Next` API request. To measure the increase in memory used, use the `MaxMemoryUsed` metric. For more information about Event Function metrics, see [Using CloudWatch metrics with Lambda](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-metrics.html).

Event Function developers can run different versions of their Event Functions side by side to understand the impact of a specific extension. We recommend that extension authors publish expected resource consumption to make it easier for Event Function developers to choose a suitable extension.

#### Shutdown phase

When Lambda is about to shut down the runtime, it sends a `Shutdown` to each registered external extension. Extensions can use this time for final cleanup tasks. The `Shutdown` event is sent in response to a `Next` API request.

**Duration limit**: The maximum duration of the `Shutdown` phase depends on the configuration of registered extensions:
- 0 ms – A function with no registered extensions
- 500 ms – A function with a registered internal extension
- 2,000 ms – A function with one or more registered external extensions

If the runtime or an extension does not respond to the `Shutdown` event within the limit, Lambda ends the process using a `SIGKILL` signal.

![Sequence of events in the Lambda Shutdown phase.](https://docs.aws.amazon.com/lambda/latest/dg/images/Shutdown-Phase.png)

**Event payload**: The `Shutdown` event contains the reason for the shutdown and the time remaining in milliseconds.

 The `shutdownReason` includes the following values:
- `spindown` – Normal shutdown
- `timeout` – Duration limit timed out
- `failure` – Error condition, such as an `out-of-memory` event

```
{
  "eventType": "SHUTDOWN",
  "shutdownReason": "reason for shutdown",
  "deadlineMs": "the time and date that the function times out in Unix time milliseconds"
}
```

#### Permissions and configuration

Extensions run in the same execution environment as the Lambda Event Function. Extensions also share resources with the Event Function, such as CPU, memory, and `/tmp` disk storage. In addition, extensions use the same AWS Identity and Access Management (IAM) role and security context as the Event Function.

**File system and network access permissions**: Extensions run in the same file system and network name namespace as the Event Function runtime. This means that extensions need to be compatible with the associated operating system. If an extension requires any additional outbound network traffic rules, you must apply these rules to the Event Function configuration.

> [!NOTE]
> Because the Event Function code directory is read-only, extensions cannot modify the Event Function code.

**Environment variables**: Extensions can access the Event Function's [environment variables](https://docs.aws.amazon.com/lambda/latest/dg/configuration-envvars.html), except for the following variables that are specific to the runtime process:
- `AWS_EXECUTION_ENV`
- `AWS_LAMBDA_LOG_GROUP_NAME`
- `AWS_LAMBDA_LOG_STREAM_NAME`
- `AWS_XRAY_CONTEXT_MISSING`
- `AWS_XRAY_DAEMON_ADDRESS`
- `LAMBDA_RUNTIME_DIR`
- `LAMBDA_TASK_ROOT`
- `_AWS_XRAY_DAEMON_ADDRESS`
- `_AWS_XRAY_DAEMON_PORT`
- `_HANDLER`

> [!NOTE]
> **Detecting Lambda Managed Instances:** Extensions can check the `AWS_LAMBDA_INITIALIZATION_TYPE` environment variable to determine if they are running on Lambda Managed Instances versus Lambda (default) functions. This is the recommended method for extensions to adapt their behavior based on the execution environment type.

#### Failure handling

**Initialization failures**: If an extension fails, Lambda restarts the execution environment to enforce consistent behavior and to encourage fail fast for extensions. Also, for some customers, the extensions must meet mission-critical needs such as logging, security, governance, and telemetry collection.

**Invoke failures** (such as out of memory, Event Function timeout): Because extensions share resources with the runtime, memory exhaustion affects them. When the runtime fails, all extensions and the runtime itself participate in the `Shutdown` phase. In addition, the runtime is restarted—either automatically as part of the current invocation, or through a deferred re-initialization mechanism.

If there is a failure (such as an Event Function timeout or runtime error) during `Invoke`, the Lambda service performs a reset. The reset behaves like a `Shutdown` event. First, Lambda shuts down the runtime, then it sends a `Shutdown` event to each registered external extension. The event includes the reason for the shutdown. If this environment is used for a new invocation, the extension and runtime are re-initialized as part of the next invocation.

![Execution environment example: Init, Invoke, Invoke with Error, Invoke, Shutdown.](https://docs.aws.amazon.com/lambda/latest/dg/images/Overview-Invoke-with-Error.png)

For a more detailed explanation of the previous diagram, see [Failures during the invoke phase](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html#runtimes-lifecycle-invoke-with-errors).

**Extension logs**: Lambda sends the log output of extensions to CloudWatch Logs. Lambda also generates an additional log event for each extension during `Init`. The log event records the name and registration preference (event, config) on success, or the failure reason on failure.

#### Troubleshooting extensions

- If a `Register` request fails, make sure that the `Lambda-Extension-Name` header in the `Register` API call contains the full file name of the extension.
- If the `Register` request fails for an internal extension, make sure that the request does not register for the `Shutdown` event.

### Extensions API reference

The OpenAPI specification for the extensions API version **2020-01-01** is available here: [extensions-api.zip](https://docs.aws.amazon.com/lambda/latest/dg/samples/extensions-api.zip)

You can retrieve the value of the API endpoint from the `AWS_LAMBDA_RUNTIME_API` environment variable. To send a `Register` request, use the prefix `2020-01-01/` before each API path. For example:

```
http://${AWS_LAMBDA_RUNTIME_API}/2020-01-01/extension/register
```

#### Register

During `Extension init`, all extensions need to register with Lambda to receive events. Lambda uses the full file name of the extension to validate that the extension has completed the bootstrap sequence. Therefore, each `Register` API call must include the `Lambda-Extension-Name` header with the full file name of the extension.

Internal extensions are started and stopped by the runtime process, so they are not permitted to register for the `Shutdown` event.

**Path** – `/extension/register`

**Method** – **POST**

**Request headers**
- `Lambda-Extension-Name` – The full file name of the extension. Required: yes. Type: string.
- `Lambda-Extension-Accept-Feature` – Use this to specify optional Extensions features during registration. Required: no. Type: comma separated string. Features available to specify using this setting:
  - `accountId` – If specified, the Extension registration response contains the account ID associated with the Lambda Event Function that you're registering the Extension for.

**Request body parameters**
- `events` – Array of the events to register for. Required: no. Type: array of strings. Valid strings: `INVOKE`, `SHUTDOWN`.
> [!NOTE]
> **Lambda Managed Instances:** Extensions for Lambda Managed Instances functions can only register for the `SHUTDOWN` event. Attempting to register for the `INVOKE` event results in an error. This is because Lambda Managed Instances supports concurrent invocations within a single execution environment.

**Response headers**
- `Lambda-Extension-Identifier` – Generated unique agent identifier (UUID string) that is required for all subsequent requests.

**Response codes**
- 200 – Response body contains the function name, function version, and handler name.
- 400 – Bad Request
- 403 – Forbidden
- 500 – Container error. Non-recoverable state. Extension should exit promptly.

**Example request body**

Adapted (not in the official docs): the single quotes of the request body are changed to double quotes so that the body is valid JSON.

```
{
    "events": [ "INVOKE", "SHUTDOWN"]
}
```

**Example response body**

```
{
    "functionName": "helloWorld",
    "functionVersion": "$LATEST",
    "handler": "lambda_function.lambda_handler"
}
```

**Example response body with optional accountId feature**

```
{
    "functionName": "helloWorld",
    "functionVersion": "$LATEST",
    "handler": "lambda_function.lambda_handler",
    "accountId": "123456789012"
}
```

#### Next

Extensions send a `Next` API request to receive the next event, which can be an `Invoke` event or a `Shutdown` event. The response body contains the payload, which is a JSON document that contains event data.

The extension sends a `Next` API request to signal that it is ready to receive new events. This is a blocking call.

Do not set a timeout on the GET call, as the extension can be suspended for a period of time until there is an event to return.

**Path** – `/extension/event/next`

**Method** – **GET**

**Request headers**
- `Lambda-Extension-Identifier` – Unique identifier for extension (UUID string). Required: yes. Type: UUID string.

**Response headers**
- `Lambda-Extension-Event-Identifier` – Unique identifier for the event (UUID string).

**Response codes**
- 200 – Response contains information about the next event (`EventInvoke` or `EventShutdown`).
- 403 – Forbidden
- 500 – Container error. Non-recoverable state. Extension should exit promptly.

#### Init error

The extension uses this method to report an initialization error to Lambda. Call it when the extension fails to initialize after it has registered. After Lambda receives the error, no further API calls succeed. The extension should exit after it receives the response from Lambda.

**Path** – `/extension/init/error`

**Method** – **POST**

**Request headers**
- `Lambda-Extension-Identifier` – Unique identifier for extension. Required: yes. Type: UUID string.
- `Lambda-Extension-Function-Error-Type` – Error type that the extension encountered. Required: yes. This header consists of a string value. Lambda accepts any string, but we recommend a format of <category.reason>. For example:
  - Extension.NoSuchHandler
  - Extension.APIKeyNotFound
  - Extension.ConfigInvalid
  - Extension.UnknownReason

**Request body parameters**
- `ErrorRequest` – Information about the error. Required: no.

This field is a JSON object with the following structure:

```
{
      errorMessage: string (text description of the error),
      errorType: string,
      stackTrace: array of strings
}
```

Note that Lambda accepts any value for `errorType`.

The following example shows a Lambda function error message in which the function could not parse the event data provided in the invocation.

**Example Function error**

```
{
      "errorMessage" : "Error parsing event data.",
      "errorType" : "InvalidEventDataException",
      "stackTrace": [ ]
}
```

**Response codes**
- 202 – Accepted
- 400 – Bad Request
- 403 – Forbidden
- 500 – Container error. Non-recoverable state. Extension should exit promptly.

#### Exit error

The extension uses this method to report an error to Lambda before exiting. Call it when you encounter an unexpected failure. After Lambda receives the error, no further API calls succeed. The extension should exit after it receives the response from Lambda.

**Path** – `/extension/exit/error`

**Method** – **POST**

**Request headers**
- `Lambda-Extension-Identifier` – Unique identifier for extension. Required: yes. Type: UUID string.
- `Lambda-Extension-Function-Error-Type` – Error type that the extension encountered. Required: yes. This header consists of a string value. Lambda accepts any string, but we recommend a format of <category.reason>. For example:
  - Extension.NoSuchHandler
  - Extension.APIKeyNotFound
  - Extension.ConfigInvalid
  - Extension.UnknownReason

**Request body parameters**
- `ErrorRequest` – Information about the error. Required: no.

This field is a JSON object with the following structure:

```
{
      errorMessage: string (text description of the error),
      errorType: string,
      stackTrace: array of strings
}
```

Note that Lambda accepts any value for `errorType`.

The following example shows a Lambda function error message in which the function could not parse the event data provided in the invocation.

**Example Function error**

```
{
      "errorMessage" : "Error parsing event data.",
      "errorType" : "InvalidEventDataException",
      "stackTrace": [ ]
}
```

**Response codes**
- 202 – Accepted
- 400 – Bad Request
- 403 – Forbidden
- 500 – Container error. Non-recoverable state. Extension should exit promptly.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/runtimes-extensions-api.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/runtimes-extensions-api.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-17)
- Corrected from the official docs: the source says "samples/extensions-api.zip"; the link is relative to the guide directory and does not resolve inside this skill, so it is expanded to https://docs.aws.amazon.com/lambda/latest/dg/samples/extensions-api.zip (HTTP 200 on 2026-12-07).
- Adapted (not in the official docs): the source request body `'events': [ 'INVOKE', 'SHUTDOWN']` uses single quotes, which is not valid JSON; double quotes are used here.

## Related

- [extensions](./README.md)
- [extensions-api-partners](./extensions-api-partners.md)
- [telemetry-api](./telemetry-api.md)
