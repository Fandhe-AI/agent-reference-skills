---
source: https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html
---

# Lambda Telemetry API `Event` schema reference

## Signature / Usage

Use the Lambda Telemetry API endpoint to subscribe extensions to telemetry streams. You can retrieve the Telemetry API endpoint from the `AWS_LAMBDA_RUNTIME_API` environment variable. To send an API request, append the API version (`2022-07-01/`) and `telemetry/`. For example:

```
http://${AWS_LAMBDA_RUNTIME_API}/2022-07-01/telemetry/
```

For the OpenAPI Specification (OAS) definition of the subscription responses version `2025-01-29`, see the following:
- **HTTP** – [telemetry-api-http-schema.zip](https://docs.aws.amazon.com/lambda/latest/dg/samples/events_http_schema_v2025_01_29.zip)
- **TCP** – [telemetry-api-tcp-schema.zip](https://docs.aws.amazon.com/lambda/latest/dg/samples/events_tcp_schema_v2025_01_29.zip)

The following table is a summary of all the types of `Event` objects that the Telemetry API supports.

| Category | Event type | Description | Event record schema |
| --- | --- | --- | --- |
| Platform event | `platform.initStart` | Function initialization started. | [`platform.initStart`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#platform-initStart) schema |
| Platform event | `platform.initRuntimeDone` | Function initialization completed. | [`platform.initRuntimeDone`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#platform-initRuntimeDone) schema |
| Platform event | `platform.initReport` | A report of function initialization. | [`platform.initReport`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#platform-initReport) schema |
| Platform event | `platform.start` | Function invocation started. | [`platform.start`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#platform-start) schema |
| Platform event | `platform.runtimeDone` | The runtime finished processing an event with either success or failure. | [`platform.runtimeDone`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#platform-runtimeDone) schema |
| Platform event | `platform.report` | A report of function invocation. | [`platform.report`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#platform-report) schema |
| Platform event | `platform.restoreStart` | Runtime restore started. | [`platform.restoreStart`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#platform-restoreStart) schema |
| Platform event | `platform.restoreRuntimeDone` | Runtime restore completed. | [`platform.restoreRuntimeDone`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#platform-restoreRuntimeDone) schema |
| Platform event | `platform.restoreReport` | Report of runtime restore. | [`platform.restoreReport`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#platform-restoreReport) schema |
| Platform event | `platform.telemetrySubscription` | The extension subscribed to the Telemetry API. | [`platform.telemetrySubscription`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#platform-telemetrySubscription) schema |
| Platform event | `platform.logsDropped` | Lambda dropped log entries. | [`platform.logsDropped`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#platform-logsDropped) schema |
| Function logs | `function` | A log line from function code. | [`function`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#telemetry-api-function) schema |
| Extension logs | `extension` | A log line from extension code. | [`extension`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#telemetry-api-extension) schema |

**Contents**
- [Telemetry API `Event` object types](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#telemetry-api-events)
  - [`platform.initStart`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#platform-initStart)
  - [`platform.initRuntimeDone`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#platform-initRuntimeDone)
  - [`platform.initReport`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#platform-initReport)
  - [`platform.start`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#platform-start)
  - [`platform.runtimeDone`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#platform-runtimeDone)
  - [`platform.report`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#platform-report)
  - [`platform.restoreStart`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#platform-restoreStart)
  - [`platform.restoreRuntimeDone`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#platform-restoreRuntimeDone)
  - [`platform.restoreReport`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#platform-restoreReport)
  - [`platform.extension`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#platform-extension)
  - [`platform.telemetrySubscription`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#platform-telemetrySubscription)
  - [`platform.logsDropped`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#platform-logsDropped)
  - [`function`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#telemetry-api-function)
  - [`extension`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#telemetry-api-extension)
- [Shared object types](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#telemetry-api-objects)
  - [`InitPhase`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#InitPhase)
  - [`InitReportMetrics`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#InitReportMetrics)
  - [`InitType`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#InitType)
  - [`ReportMetrics`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#ReportMetrics)
  - [`RestoreReportMetrics`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#RestoreReportMetrics)
  - [`RuntimeDoneMetrics`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#RuntimeDoneMetrics)
  - [`Span`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#Span)
  - [`Status`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#Status)
  - [`TraceContext`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#TraceContext)
  - [`TracingType`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#TracingType)

### Telemetry API `Event` object types

This section details the types of `Event` objects that the Lambda Telemetry API supports. In the event descriptions, a question mark (`?`) indicates that the attribute may not be present in the object.

#### `platform.initStart`

A `platform.initStart` event indicates that the Event Function initialization phase has started. A `platform.initStart` `Event` object has the following shape:

```
Event: Object
- time: String
- type: String = platform.initStart
- record: PlatformInitStart
```

The `PlatformInitStart` object has the following attributes:
- **functionName** – `String`
- **functionVersion** – `String`
- **initializationType** – ``InitType`` object
- **instanceId?** – `String`
- **instanceMaxMemory?** – `Integer`
- **phase** – ``InitPhase`` object
- **runtimeVersion?** – `String`
- **runtimeVersionArn?** – `String`

The following is an example `Event` of type `platform.initStart`:

```
{
    "time": "2022-10-12T00:00:15.064Z",
    "type": "platform.initStart",
    "record": {
        "initializationType": "on-demand",
        "phase": "init",
        "runtimeVersion": "nodejs-14.v3",
        "runtimeVersionArn": "arn",
        "functionName": "myFunction",
        "functionVersion": "$LATEST",
        "instanceId": "82561ce0-53dd-47d1-90e0-c8f5e063e62e",
        "instanceMaxMemory": 256
    }
}
```

#### `platform.initRuntimeDone`

A `platform.initRuntimeDone` event indicates that the Event Function initialization phase has completed. A `platform.initRuntimeDone` `Event` object has the following shape:

```
Event: Object
- time: String
- type: String = platform.initRuntimeDone
- record: PlatformInitRuntimeDone
```

The `PlatformInitRuntimeDone` object has the following attributes:
- **initializationType** – ``InitType`` object
- **phase** – ``InitPhase`` object
- **status** – ``Status`` object
- **spans?** – List of ``Span`` objects

The following is an example `Event` of type `platform.initRuntimeDone`:

Adapted (not in the official docs): added the missing comma after `"initializationType": "on-demand"` so the example is valid JSON.

```
{
    "time": "2022-10-12T00:01:15.000Z",
    "type": "platform.initRuntimeDone",
    "record": {
        "initializationType": "on-demand",
        "phase": "init",
        "status": "success",
        "spans": [
            {
                "name": "someTimeSpan",
                "start": "2022-06-02T12:02:33.913Z",
                "durationMs": 70.5
            }
        ]
    }
}
```

#### `platform.initReport`

A `platform.initReport` event contains an overall report of the Event Function initialization phase. A `platform.initReport` `Event` object has the following shape:

```
Event: Object
- time: String
- type: String = platform.initReport
- record: PlatformInitReport
```

The `PlatformInitReport` object has the following attributes:
- **errorType?** – string
- **initializationType** – ``InitType`` object
- **phase** – ``InitPhase`` object
- **metrics** – ``InitReportMetrics`` object
- **spans?** – List of ``Span`` objects
- **status** – ``Status`` object

The following is an example `Event` of type `platform.initReport`:

```
{
    "time": "2022-10-12T00:01:15.000Z",
    "type": "platform.initReport",
    "record": {
        "initializationType": "on-demand",
        "status": "success",
        "phase": "init",
        "metrics": {
            "durationMs": 125.33
        },
        "spans": [
            {
                "name": "someTimeSpan",
                "start": "2022-06-02T12:02:33.913Z",
                "durationMs": 90.1
            }
        ]
    }
}
```

#### `platform.start`

A `platform.start` event indicates that the Event Function invocation phase has started. A `platform.start` `Event` object has the following shape:

```
Event: Object
- time: String
- type: String = platform.start
- record: PlatformStart
```

The `PlatformStart` object has the following attributes:
- **requestId** – `String`
- **version?** – `String`
- **tracing?** – ``TraceContext``

The following is an example `Event` of type `platform.start`:

```
{
    "time": "2022-10-12T00:00:15.064Z",
    "type": "platform.start",
    "record": {
        "requestId": "6d68ca91-49c9-448d-89b8-7ca3e6dc66aa",
        "version": "$LATEST",
        "tracing": {
            "spanId": "54565fb41ac79632",
            "type": "X-Amzn-Trace-Id",
            "value": "Root=1-62e900b2-710d76f009d6e7785905449a;Parent=0efbd19962d95b05;Sampled=1"
        }
    }
}
```

#### `platform.runtimeDone`

A `platform.runtimeDone` event indicates that the Event Function invocation phase has completed. A `platform.runtimeDone` `Event` object has the following shape:

**Lambda Managed Instances**
The `platform.runtimeDone` event is not supported for Lambda Managed Instances. Extensions running on Managed Instances do not receive this event because extensions cannot subscribe to the `INVOKE` event on Managed Instances. Due to the concurrent execution model where multiple invocations can be processed simultaneously, extensions cannot perform post-invoke processing for individual invocations as they traditionally do on Lambda (default) functions.
For Managed Instances, the `responseLatency` and `responseDuration` spans that are normally included in `platform.runtimeDone` are instead available in the `platform.report` event. See [`platform.report`](https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html#platform-report) for details.

```
Event: Object
- time: String
- type: String = platform.runtimeDone
- record: PlatformRuntimeDone
```

The `PlatformRuntimeDone` object has the following attributes:
- **errorType?** – `String`
- **metrics?** – ``RuntimeDoneMetrics`` object
- **requestId** – `String`
- **status** – ``Status`` object
- **spans?** – List of ``Span`` objects
- **tracing?** – ``TraceContext`` object

The following is an example `Event` of type `platform.runtimeDone`:

Adapted (not in the official docs): changed the span start time `2022-08-02T12:01:23:521Z` to `2022-08-02T12:01:23.521Z`.

```
{
    "time": "2022-10-12T00:01:15.000Z",
    "type": "platform.runtimeDone",
    "record": {
        "requestId": "6d68ca91-49c9-448d-89b8-7ca3e6dc66aa",
        "status": "success",
        "tracing": {
            "spanId": "54565fb41ac79632",
            "type": "X-Amzn-Trace-Id",
            "value": "Root=1-62e900b2-710d76f009d6e7785905449a;Parent=0efbd19962d95b05;Sampled=1"
        },
        "spans": [
            {
                "name": "someTimeSpan",
                "start": "2022-08-02T12:01:23.521Z",
                "durationMs": 80.0
            }
        ],
        "metrics": {
            "durationMs": 140.0,
            "producedBytes": 16
        }
    }
}
```

#### `platform.report`

A `platform.report` event contains an overall report of the Event Function invoke phase. A `platform.report` `Event` object has the following shape:

**Lambda Managed Instances**
The `platform.report` event for Lambda Managed Instances has different metrics and spans compared to Lambda (default) functions. For Managed Instances:
**Spans**: Contains `responseLatency` and `responseDuration` instead of `extensionOverhead`. The `extensionOverhead` span is not available because extensions cannot subscribe to the `INVOKE` event on Managed Instances due to the concurrent execution model.
**Metrics**: Only includes `durationMs`. The following metrics are not included: `billedDurationMs`, `initDurationMs`, `maxMemoryUsedMB`, and `memorySizeMB`. These per-invoke metrics are not applicable in the concurrent execution environment. For resource utilization metrics, use [Monitoring Lambda Managed Instances](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances-monitoring.html) or [Lambda Insights](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-insights.html).

```
Event: Object
- time: String
- type: String = platform.report
- record: PlatformReport
```

The `PlatformReport` object has the following attributes:
- **metrics** – ``ReportMetrics`` object
- **requestId** – `String`
- **spans?** – List of ``Span`` objects
- **status** – ``Status`` object
- **tracing?** – ``TraceContext`` object

The following is an example `Event` of type `platform.report`:

Adapted (not in the official docs): removed the trailing comma after `"requestId"` so the example is valid JSON.

```
{
    "time": "2022-10-12T00:01:15.000Z",
    "type": "platform.report",
    "record": {
        "metrics": {
            "billedDurationMs": 694,
            "durationMs": 693.92,
            "initDurationMs": 397.68,
            "maxMemoryUsedMB": 84,
            "memorySizeMB": 128
        },
        "requestId": "6d68ca91-49c9-448d-89b8-7ca3e6dc66aa",
        "status": "success"
    }
}
```

#### `platform.restoreStart`

A `platform.restoreStart` event indicates that an Event Function environment restoration event started. In an environment restoration event, Lambda creates the environment from a cached snapshot rather than initializing it from scratch. For more information, see [SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html). A `platform.restoreStart` `Event` object has the following shape:

```
Event: Object
- time: String
- type: String = platform.restoreStart
- record: PlatformRestoreStart
```

The `PlatformRestoreStart` object has the following attributes:
- **functionName** – `String`
- **functionVersion** – `String`
- **instanceId?** – `String`
- **instanceMaxMemory?** – `Integer`
- **runtimeVersion?** – `String`
- **runtimeVersionArn?** – `String`

The following is an example `Event` of type `platform.restoreStart`:

```
{
    "time": "2022-10-12T00:00:15.064Z",
    "type": "platform.restoreStart",
    "record": {
        "runtimeVersion": "nodejs-14.v3",
        "runtimeVersionArn": "arn",
        "functionName": "myFunction",
        "functionVersion": "$LATEST",
        "instanceId": "82561ce0-53dd-47d1-90e0-c8f5e063e62e",
        "instanceMaxMemory": 256
    }
}
```

#### `platform.restoreRuntimeDone`

A `platform.restoreRuntimeDone` event indicates that an Event Function environment restoration event completed. In an environment restoration event, Lambda creates the environment from a cached snapshot rather than initializing it from scratch. For more information, see [SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html). A `platform.restoreRuntimeDone` `Event` object has the following shape:

```
Event: Object
- time: String
- type: String = platform.restoreRuntimeDone
- record: PlatformRestoreRuntimeDone
```

The `PlatformRestoreRuntimeDone` object has the following attributes:
- **errorType?** – `String`
- **spans?** – List of ``Span`` objects
- **status** – ``Status`` object

The following is an example `Event` of type `platform.restoreRuntimeDone`:

Adapted (not in the official docs): changed the span start time `2022-08-02T12:01:23:521Z` to `2022-08-02T12:01:23.521Z`.

```
{
    "time": "2022-10-12T00:00:15.064Z",
    "type": "platform.restoreRuntimeDone",
    "record": {
        "status": "success",
        "spans": [
            {
                "name": "someTimeSpan",
                "start": "2022-08-02T12:01:23.521Z",
                "durationMs": 80.0
            }
        ]
    }
}
```

#### `platform.restoreReport`

A `platform.restoreReport` event contains an overall report of an Event Function restoration event. A `platform.restoreReport` `Event` object has the following shape:

```
Event: Object
- time: String
- type: String = platform.restoreReport
- record: PlatformRestoreReport
```

The `PlatformRestoreReport` object has the following attributes:
- **errorType?** – string
- **metrics?** – ``RestoreReportMetrics`` object
- **spans?** – List of ``Span`` objects
- **status** – ``Status`` object

The following is an example `Event` of type `platform.restoreReport`:

Adapted (not in the official docs): changed the span start time `2022-08-02T12:01:23:521Z` to `2022-08-02T12:01:23.521Z`.

```
{
    "time": "2022-10-12T00:00:15.064Z",
    "type": "platform.restoreReport",
    "record": {
        "status": "success",
        "metrics": {
            "durationMs": 15.19
        },
        "spans": [
            {
                "name": "someTimeSpan",
                "start": "2022-08-02T12:01:23.521Z",
                "durationMs": 30.0
            }
        ]
    }
}
```

#### `platform.extension`

A `platform.extension` event contains the registration state of an extension. A `platform.extension` `Event` object has the following shape:

Adapted (not in the official docs): the shape names the event type `platform.extension` and the record `PlatformExtension`, matching the attributes and example below.

```
Event: Object
- time: String
- type: String = platform.extension
- record: PlatformExtension
```

The `PlatformExtension` object has the following attributes:
- **events** – List of `String`
- **name** – `String`
- **state** – `String`

The following is an example `Event` of type `platform.extension`:

```
{
    "time": "2022-10-12T00:02:15.000Z",
    "type": "platform.extension",
    "record": {
        "events": [ "INVOKE", "SHUTDOWN" ],
        "name": "my-telemetry-extension",
        "state": "Ready"
    }
}
```

#### `platform.telemetrySubscription`

A `platform.telemetrySubscription` event contains information about an extension subscription. A `platform.telemetrySubscription` `Event` object has the following shape:

```
Event: Object
- time: String
- type: String = platform.telemetrySubscription
- record: PlatformTelemetrySubscription
```

The `PlatformTelemetrySubscription` object has the following attributes:
- **name** – `String`
- **state** – `String`
- **types** – List of `String`

The following is an example `Event` of type `platform.telemetrySubscription`:

```
{
    "time": "2022-10-12T00:02:35.000Z",
    "type": "platform.telemetrySubscription",
    "record": {
        "name": "my-telemetry-extension",
        "state": "Subscribed",
        "types": [ "platform", "function" ]
    }
}
```

#### `platform.logsDropped`

A `platform.logsDropped` event contains information about dropped events. Lambda emits the `platform.logsDropped` event when an Event Function outputs logs at too high a rate for Lambda to process them. When Lambda can't send logs to CloudWatch or to the extension subscribed to Telemetry API at the rate the Event Function produces them, it drops logs to prevent the Event Function's execution from slowing down. A `platform.logsDropped` `Event` object has the following shape:

```
Event: Object
- time: String
- type: String = platform.logsDropped
- record: PlatformLogsDropped
```

The `PlatformLogsDropped` object has the following attributes:
- **droppedBytes** – `Integer`
- **droppedRecords** – `Integer`
- **reason** – `String`

The following is an example `Event` of type `platform.logsDropped`:

```
{
    "time": "2022-10-12T00:02:35.000Z",
    "type": "platform.logsDropped",
    "record": {
        "droppedBytes": 12345,
        "droppedRecords": 123,
        "reason": "Some logs were dropped because the downstream consumer is slower than the logs production rate"
    }
}
```

#### `function`

A `function` event contains logs from the Event Function code. A `function` `Event` object has the following shape:

```
Event: Object
- time: String
- type: String = function
- record: {}
```

The format of the `record` field depends on whether your Event Function's logs are formatted in plain text or JSON format. to learn more about log format configuration options, see [Configuring JSON and plain text log formats](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs-logformat.html)

The following is an example `Event` of type `function` where the log format is plain text:

```
{
    "time": "2022-10-12T00:03:50.000Z",
    "type": "function",
    "record": "[INFO] Hello world, I am a function!"
}
```

The following is an example `Event` of type `function` where the log format is JSON:

```
{
    "time": "2022-10-12T00:03:50.000Z",
    "type": "function",
    "record": {
        "timestamp": "2022-10-12T00:03:50.000Z",
        "level": "INFO",
        "requestId": "79b4f56e-95b1-4643-9700-2807f4e68189",
        "message": "Hello world, I am a function!"
    }
}
```

> [!NOTE]
> If the schema version you're using is older than the `2022-12-13` version, then the `"record"` is always rendered as a string even when your Event Function's logging format is configured as JSON. For Lambda Managed Instances, you must use schema version `2025-01-29`.

#### `extension`

A `extension` event contains logs from the extension code. A `extension` `Event` object has the following shape:

```
Event: Object
- time: String
- type: String = extension
- record: {}
```

The format of the `record` field depends on whether your Event Function's logs are formatted in plain text or JSON format. to learn more about log format configuration options, see [Configuring JSON and plain text log formats](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs-logformat.html)

The following is an example `Event` of type `extension` where the log format is plain text:

```
{
    "time": "2022-10-12T00:03:50.000Z",
    "type": "extension",
    "record": "[INFO] Hello world, I am an extension!"
}
```

The following is an example `Event` of type `extension` where the log format is JSON:

```
{
    "time": "2022-10-12T00:03:50.000Z",
    "type": "extension",
    "record": {
       "timestamp": "2022-10-12T00:03:50.000Z",
       "level": "INFO",
       "requestId": "79b4f56e-95b1-4643-9700-2807f4e68189",
       "message": "Hello world, I am an extension!"
    }
}
```

> [!NOTE]
> If the schema version you're using is older than the `2022-12-13` version, then the `"record"` is always rendered as a string even when your Event Function's logging format is configured as JSON. For Lambda Managed Instances, you must use schema version `2025-01-29`.

### Shared object types

This section details the types of shared objects that the Lambda Telemetry API supports.

#### `InitPhase`

A string enum that describes the phase when the initialization step occurs. In most cases, Lambda runs the Event Function initialization code during the `init` phase. However, in some error cases, Lambda may re-run the Event Function initialization code during the `invoke` phase. (This is called a *suppressed init*.)
- **Type** – `String`
- **Valid values** – `init`\|`invoke`

#### `InitReportMetrics`

An object that contains metrics about an initialization phase.
- **Type** – `Object`

An `InitReportMetrics` object has the following shape:

```
InitReportMetrics: Object
- durationMs: Double
```

The following is an example `InitReportMetrics` object:

```
{
    "durationMs": 247.88
}
```

#### `InitType`

A string enum that describes how Lambda initialized the environment.
- **Type** – `String`
- **Valid values** – `on-demand`\|`provisioned-concurrency`\|`snap-start`

#### `ReportMetrics`

An object that contains metrics about a completed phase.
- **Type** – `Object`

A `ReportMetrics` object has the following shape:

```
ReportMetrics: Object
- billedDurationMs: Integer
- durationMs: Double
- initDurationMs?: Double
- maxMemoryUsedMB: Integer
- memorySizeMB: Integer
- restoreDurationMs?: Double
```

The following is an example `ReportMetrics` object:

```
{
    "billedDurationMs": 694,
    "durationMs": 693.92,
    "initDurationMs": 397.68,
    "maxMemoryUsedMB": 84,
    "memorySizeMB": 128
}
```

#### `RestoreReportMetrics`

An object that contains metrics about a completed restoration phase.
- **Type** – `Object`

A `RestoreReportMetrics` object has the following shape:

```
RestoreReportMetrics: Object
- durationMs: Double
```

The following is an example `RestoreReportMetrics` object:

```
{
    "durationMs": 15.19
}
```

#### `RuntimeDoneMetrics`

An object that contains metrics about an invocation phase.
- **Type** – `Object`

A `RuntimeDoneMetrics` object has the following shape:

```
RuntimeDoneMetrics: Object
- durationMs: Double
- producedBytes?: Integer
```

The following is an example `RuntimeDoneMetrics` object:

```
{
    "durationMs": 200.0,
    "producedBytes": 15
}
```

#### `Span`

An object that contains details about a span. A span represents a unit of work or operation in a trace. For more information about spans, see [Span](https://opentelemetry.io/docs/reference/specification/trace/api/#span) on the **Tracing API** page of the OpenTelemetry Docs website.

Lambda supports the following spans for the `platform.RuntimeDone` event:
- The `responseLatency` span describes how long it took your Lambda Event Function to start sending the response.
- The `responseDuration` span describes how long it took your Lambda Event Function to finish sending the entire response.
- The `runtimeOverhead` span describes how long it took the Lambda runtime to signal that it is ready to process the next Event Function invoke. This is how long the runtime took to call the [next invocation](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-api.html#runtimes-api-next) API to get the next event after returning your Event Function response.

The following is an example `responseLatency` span object:

```
{
        "name": "responseLatency",
        "start": "2022-08-02T12:01:23.521Z",
        "durationMs": 23.02
      }
```

#### `Status`

A string enum that describes the status of an initialization or invocation phase. If the status is either `failure` or `error`, then the `record` also contains an `errorType` field describing the error.
- **Type** – `String`
- **Valid status values** – `success`\|`failure`\|`error`\|`timeout`

#### `TraceContext`

An object that describes the properties of a trace.
- **Type** – `Object`

A `TraceContext` object has the following shape:

```
TraceContext: Object
- spanId?: String
- type: TracingType enum
- value: String
```

The following is an example `TraceContext` object:

```
{
    "spanId": "073a49012f3c312e",
    "type": "X-Amzn-Trace-Id",
    "value": "Root=1-62e900b2-710d76f009d6e7785905449a;Parent=0efbd19962d95b05;Sampled=1"
}
```

#### `TracingType`

A string enum that describes the type of tracing in a ``TraceContext`` object.
- **Type** – `String`
- **Valid values** – `X-Amzn-Trace-Id`

## Notes

- Corrected from the official docs: the source lists `instanceMaxMemory?` of `PlatformRestoreStart` as `String`; the example event in the same section uses the integer `256` and the same attribute is `Integer` in `PlatformInitStart`, so it is `Integer` here.
- Corrected from the official docs: the source lists `InitType` valid values as `on-demand`\|`provisioned-concurrency` only, and `snap-start` is an initialization type rather than a phase (`InitPhase` is `init` or `invoke` only); the Logs API guide (https://docs.aws.amazon.com/lambda/latest/dg/runtimes-logs-api.html, retrieved 2026-12-07) shows `"initializationType":"snap-start"`; `snap-start` is added to `InitType`.
- Source: https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/telemetry-schema-reference.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Corrected from the official docs: the source says "samples/events_http_schema_v2025_01_29.zip"; the link is relative to the guide directory and does not resolve inside this skill, so it is expanded to https://docs.aws.amazon.com/lambda/latest/dg/samples/events_http_schema_v2025_01_29.zip (HTTP 200 on 2026-12-07).
- Corrected from the official docs: the source says "samples/events_tcp_schema_v2025_01_29.zip"; the link is relative to the guide directory and does not resolve inside this skill, so it is expanded to https://docs.aws.amazon.com/lambda/latest/dg/samples/events_tcp_schema_v2025_01_29.zip (HTTP 200 on 2026-12-07).
- Adapted (not in the official docs): the source example of `platform.initRuntimeDone` lacks the comma after `"initializationType": "on-demand"` and the `platform.report` example ends `"requestId"` with a trailing comma; both are invalid JSON and are fixed in the fences. The required `phase` (initRuntimeDone) and `status` (report) attributes, absent from the source examples, are also added.
- Adapted (not in the official docs): the source span start time `2022-08-02T12:01:23:521Z` (in the `platform.runtimeDone`, `platform.restoreRuntimeDone` and `platform.restoreReport` examples) is not a valid timestamp; changed to `2022-08-02T12:01:23.521Z`, the form used in the `responseLatency` span example of this page.
- Corrected from the official docs: the source says "An `extension` event contains logs from the extension code. An `extension` `Event` object has the following shape:"; the `PlatformExtension` attributes (`events`, `name`, `state`) and the example of this page describe a registration state record of type `platform.extension` (the `extension` log event is defined in its own section below), so the text and shape say `platform.extension` (this page, retrieved 2026-12-07).
- Corrected from the official docs: the source says "An object that describes the status of an initialization or invocation phase"; the same section lists the valid values `success`\|`failure`\|`error`\|`timeout` as a string and every record shape above carries `status` as a string next to a separate optional `errorType`, so `Status` is a string enum (this page, retrieved 2026-12-07).
- Corrected from the official docs: the source says "then the `Status` object also contains"; `errorType` is a separate attribute of the record (for example `PlatformRuntimeDone` lists `errorType?` and `status` as sibling attributes), so the text says "the `record` also contains" (this page, retrieved 2026-12-07).
- Corrected from the official docs: the source says "- **Type** – `Object`" for `Status`; changed to "- **Type** – `String`" (same section, retrieved 2026-12-07).

## Related

- [extensions](./README.md)
- [telemetry-api-reference](./telemetry-api-reference.md)
- [telemetry-otel-spans](./telemetry-otel-spans.md)
