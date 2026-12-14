---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rum/service/2018-05-10/rum-2018-05-10.json
---

# CloudWatch RUM data types (rum)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `rum`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rum/service/2018-05-10/rum-2018-05-10.json#L891-L904 (shape `CustomEvents`, lines 891-904 of the model file, verbatim):

```json
    "com.amazonaws.rum#CustomEvents": {
      "type": "structure",
      "members": {
        "Status": {
          "target": "com.amazonaws.rum#CustomEventsStatus",
          "traits": {
            "smithy.api#documentation": "<p>Specifies whether this app monitor allows the web client to define and send custom events. The default is for custom events to be <code>DISABLED</code>.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>A structure that contains information about custom events for this app monitor.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have sufficient permissions to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### AppMonitor

- Kind: structure
- A RUM app monitor collects telemetry data from your application and sends that data to RUM. The data includes performance and reliability information such as page load time, client-side errors, and user behavior.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..255; pattern `^(?!\.)[\.\-_#A-Za-z0-9]+$` | The name of the app monitor. |
| `Domain` | string | no | length 1..253; pattern `^(localhost)$\|^((25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?)\.){3}(25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?)$\|(?=^[a-zA-Z0-9\.\*-]{4,253}$)(?!.*\.-)(?!.*-\.)(?!.*\.\.)(?!.*[^\.]{64,})^(\*\.)?(?![-\.\*])[^\*]{1,}\.(\*\|(?!.*--)(?=.*[a-zA-Z])[^\*]{1,}[^\*-])$` | The top-level internet domain name for which your application has administrative authority. |
| `DomainList` | list<string> | no | length 1..5 | List the domain names for which your application has administrative authority. |
| `Id` | string | no | length 36..36; pattern `^[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}$` | The unique ID of this app monitor. |
| `Created` | string | no | length 19..19 | The date and time that this app monitor was created. |
| `LastModified` | string | no | length 19..19 | The date and time of the most recent changes to this app monitor's configuration. |
| `Tags` | map<string, string> | no |  | The list of tag keys and values associated with this app monitor. |
| `State` | string | no |  | The current state of the app monitor. |
| `AppMonitorConfiguration` | [AppMonitorConfiguration](shapes-1.md#appmonitorconfiguration) | no |  | A structure that contains much of the configuration data for the app monitor. |
| `DataStorage` | [DataStorage](shapes-1.md#datastorage) | no |  | A structure that contains information about whether this app monitor stores a copy of the telemetry data that RUM collects using CloudWatch Logs. |
| `CustomEvents` | [CustomEvents](shapes-1.md#customevents) | no |  | Specifies whether this app monitor allows the web client to define and send custom events.<br>For more information about custom events, see [Send custom events](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-RUM-custom-events.html). |
| `DeobfuscationConfiguration` | [DeobfuscationConfiguration](shapes-1.md#deobfuscationconfiguration) | no |  | A structure that contains the configuration for how an app monitor can deobfuscate stack traces. |
| `Platform` | string | no |  | The platform type for this app monitor. Valid values are `Web` for web applications , `Android` for Android applications, and `iOS` for IOS applications. |

### AppMonitorConfiguration

- Kind: structure
- This structure contains much of the configuration data for the app monitor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityPoolId` | string | no | length 1..55; pattern `[\w-]+:[0-9a-f-]+` | The ID of the Amazon Cognito identity pool that is used to authorize the sending of data to RUM. |
| `ExcludedPages` | list<string> | no | length 0..50 | A list of URLs in your website or application to exclude from RUM data collection.<br>You can't include both `ExcludedPages` and `IncludedPages` in the same operation. |
| `IncludedPages` | list<string> | no | length 0..50 | If this app monitor is to collect data from only certain pages in your application, this structure lists those pages.<br>You can't include both `ExcludedPages` and `IncludedPages` in the same operation. |
| `FavoritePages` | list<string> | no | length 0..50 | A list of pages in your application that are to be displayed with a "favorite" icon in the CloudWatch RUM console. |
| `SessionSampleRate` | double | no | range 0..1; model default `0` | Specifies the portion of user sessions to use for RUM data collection. Choosing a higher portion gives you more data but also incurs more costs.<br>The range for this value is 0 to 1 inclusive. Setting this to 1 means that 100% of user sessions are sampled, and setting it to 0.1 means that 10% of user sessions are sampled.<br>If you omit this parameter, the default of 0.1 is used, and 10% of sessions will be sampled. |
| `GuestRoleArn` | string | no | pattern `arn:[^:]*:[^:]*:[^:]*:[^:]*:.*` | The ARN of the guest IAM role that is attached to the Amazon Cognito identity pool that is used to authorize the sending of data to RUM.<br>Note:<br>It is possible that an app monitor does not have a value for `GuestRoleArn`. For example, this can happen when you use the console to create an app monitor and you allow CloudWatch RUM to create a new identity pool for Authorization. In this case, `GuestRoleArn` is not present in the [GetAppMonitor](https://docs.aws.amazon.com/cloudwatchrum/latest/APIReference/API_GetAppMonitor.html) response because it is not stored by the service.<br>If this issue affects you, you can take one of the following steps:<br>- Use the Cloud Development Kit (CDK) to create an identity pool and the associated IAM role, and use that for your app monitor.<br>- Make a separate [GetIdentityPoolRoles](https://docs.aws.amazon.com/cognitoidentity/latest/APIReference/API_GetIdentityPoolRoles.html) call to Amazon Cognito to retrieve the `GuestRoleArn`. |
| `AllowCookies` | boolean | no |  | If you set this to `true`, the RUM web client sets two cookies, a session cookie and a user cookie. The cookies allow the RUM web client to collect data relating to the number of users an application has and the behavior of the application across a sequence of events. Cookies are stored in the top-level domain of the current page. |
| `Telemetries` | list<string> | no |  | An array that lists the types of telemetry data that this app monitor is to collect.<br>- `errors` indicates that RUM collects data about unhandled JavaScript errors raised by your application.<br>- `performance` indicates that RUM collects performance data about how your application and its resources are loaded and rendered. This includes Core Web Vitals.<br>- `http` indicates that RUM collects data about HTTP errors thrown by your application. |
| `EnableXRay` | boolean | no |  | If you set this to `true`, RUM enables X-Ray tracing for the user sessions that RUM samples. RUM adds an X-Ray trace header to allowed HTTP requests. It also records an X-Ray segment for allowed HTTP requests. You can see traces and segments from these user sessions in the X-Ray console and the CloudWatch ServiceLens console. For more information, see [What is X-Ray?](https://docs.aws.amazon.com/xray/latest/devguide/aws-xray.html) |

### AppMonitorDetails

- Kind: structure
- A structure that contains information about the RUM app monitor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the app monitor. |
| `id` | string | no |  | The unique ID of the app monitor. |
| `version` | string | no |  | The version of the app monitor. |

### AppMonitorSummary

- Kind: structure
- A structure that includes some data about app monitors and their settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..255; pattern `^(?!\.)[\.\-_#A-Za-z0-9]+$` | The name of this app monitor. |
| `Id` | string | no | length 36..36; pattern `^[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}$` | The unique ID of this app monitor. |
| `Created` | string | no | length 19..19 | The date and time that the app monitor was created. |
| `LastModified` | string | no | length 19..19 | The date and time of the most recent changes to this app monitor's configuration. |
| `State` | string | no |  | The current state of this app monitor. |
| `Platform` | string | no |  | The platform type for this app monitor. Valid values are `Web` for web applications, `Android` for Android applications, and `iOS` for IOS applications. |

### BatchCreateRumMetricDefinitionsError

- Kind: structure
- A structure that defines one error caused by a [BatchCreateRumMetricsDefinitions](https://docs.aws.amazon.com/cloudwatchrum/latest/APIReference/API_BatchCreateRumMetricsDefinitions.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricDefinition` | [MetricDefinitionRequest](shapes-1.md#metricdefinitionrequest) | yes |  | The metric definition that caused this error. |
| `ErrorCode` | string | yes |  | The error code. |
| `ErrorMessage` | string | yes |  | The error message for this metric definition. |

### BatchDeleteRumMetricDefinitionsError

- Kind: structure
- A structure that defines one error caused by a [BatchCreateRumMetricsDefinitions](https://docs.aws.amazon.com/cloudwatchrum/latest/APIReference/API_BatchDeleteRumMetricsDefinitions.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricDefinitionId` | string | yes | length 1..255 | The ID of the metric definition that caused this error. |
| `ErrorCode` | string | yes |  | The error code. |
| `ErrorMessage` | string | yes |  | The error message for this metric definition. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- This operation attempted to create a resource that already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceName` | string | yes |  | The name of the resource that is associated with the error. |
| `resourceType` | string | no |  | The type of the resource that is associated with the error. |

### CustomEvents

- Kind: structure
- A structure that contains information about custom events for this app monitor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | no |  | Specifies whether this app monitor allows the web client to define and send custom events. The default is for custom events to be `DISABLED`. |

### CwLog

- Kind: structure
- A structure that contains the information about whether the app monitor stores copies of the data that RUM collects in CloudWatch Logs. If it does, this structure also contains the name of the log group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CwLogEnabled` | boolean | no |  | Indicated whether the app monitor stores copies of the data that RUM collects in CloudWatch Logs. |
| `CwLogGroup` | string | no |  | The name of the log group where the copies are stored. |

### DataStorage

- Kind: structure
- A structure that contains information about whether this app monitor stores a copy of the telemetry data that RUM collects using CloudWatch Logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CwLog` | [CwLog](shapes-1.md#cwlog) | no |  | A structure that contains the information about whether the app monitor stores copies of the data that RUM collects in CloudWatch Logs. If it does, this structure also contains the name of the log group. |

### DeobfuscationConfiguration

- Kind: structure
- A structure that contains the configuration for how an app monitor can deobfuscate stack traces.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JavaScriptSourceMaps` | [JavaScriptSourceMaps](shapes-1.md#javascriptsourcemaps) | no |  | A structure that contains the configuration for how an app monitor can unminify JavaScript error stack traces using source maps. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- Internal service exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `retryAfterSeconds` | integer | no |  | The value of a parameter in the request caused an error. |

### InvalidPolicyRevisionIdException

- Kind: structure (error, client, HTTP 400)
- The policy revision ID that you provided doeesn't match the latest policy revision ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### JavaScriptSourceMaps

- Kind: structure
- A structure that contains the configuration for how an app monitor can unminify JavaScript error stack traces using source maps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | string | yes |  | Specifies whether JavaScript error stack traces should be unminified for this app monitor. The default is for JavaScript error stack trace unminification to be `DISABLED`. |
| `S3Uri` | string | no | length 1..1024; pattern `^s3://[a-z0-9][-.a-z0-9]{1,62}(?:/[-!_*'().a-z0-9A-Z]+(?:/[-!_*'().a-z0-9A-Z]+)*)?/?$` | The S3Uri of the bucket or folder that stores the source map files. It is required if status is ENABLED. |

### MalformedPolicyDocumentException

- Kind: structure (error, client, HTTP 400)
- The policy document that you specified is not formatted correctly.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### MetricDefinition

- Kind: structure
- A structure that displays the definition of one extended metric that RUM sends to CloudWatch or CloudWatch Evidently. For more information, see [Additional metrics that you can send to CloudWatch and CloudWatch Evidently](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-RUM-vended-metrics.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricDefinitionId` | string | yes | length 1..255 | The ID of this metric definition. |
| `Name` | string | yes | length 1..255 | The name of the metric that is defined in this structure. |
| `ValueKey` | string | no | length 1..280 | The field within the event object that the metric value is sourced from. |
| `UnitLabel` | string | no | length 1..256 | Use this field only if you are sending this metric to CloudWatch. It defines the CloudWatch metric unit that this metric is measured in. |
| `DimensionKeys` | map<string, string> | no | length 0..29 | This field is a map of field paths to dimension names. It defines the dimensions to associate with this metric in CloudWatch The value of this field is used only if the metric destination is `CloudWatch`. If the metric destination is `Evidently`, the value of `DimensionKeys` is ignored. |
| `EventPattern` | string | no | length 0..4000 | The pattern that defines the metric. RUM checks events that happen in a user's session against the pattern, and events that match the pattern are sent to the metric destination.<br>If the metrics destination is `CloudWatch` and the event also matches a value in `DimensionKeys`, then the metric is published with the specified dimensions. |
| `Namespace` | string | no | length 1..237; pattern `[a-zA-Z0-9-._/#:]+$` | If this metric definition is for a custom metric instead of an extended metric, this field displays the metric namespace that the custom metric is published to. |

### MetricDefinitionRequest

- Kind: structure
- Use this structure to define one extended metric or custom metric that RUM will send to CloudWatch or CloudWatch Evidently. For more information, see [Custom metrics and extended metrics that you can send to CloudWatch and CloudWatch Evidently](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-RUM-custom-and-extended-metrics.html).<br>This structure is validated differently for extended metrics and custom metrics. For extended metrics that are sent to the `AWS/RUM` namespace, the following validations apply:<br>- The `Namespace` parameter must be omitted or set to `AWS/RUM`.<br>- Only certain combinations of values for `Name`, `ValueKey`, and `EventPattern` are valid. In addition to what is displayed in the following list, the `EventPattern` can also include information used by the `DimensionKeys` field.<br>- If `Name` is `PerformanceNavigationDuration`, then `ValueKey`must be `event_details.duration` and the `EventPattern` must include `{"event_type":["com.amazon.rum.performance_navigation_event"]}`<br>- If `Name` is `PerformanceResourceDuration`, then `ValueKey`must be `event_details.duration` and the `EventPattern` must include `{"event_type":["com.amazon.rum.performance_resource_event"]}`<br>- If `Name` is `NavigationSatisfiedTransaction`, then `ValueKey`must be null and the `EventPattern` must include `{ "event_type": ["com.amazon.rum.performance_navigation_event"], "event_details": { "duration": [{ "numeric": [">",2000] }] } }`<br>- If `Name` is `NavigationToleratedTransaction`, then `ValueKey`must be null and the `EventPattern` must include `{ "event_type": ["com.amazon.rum.performance_navigation_event"], "event_details": { "duration": [{ "numeric": [">=",2000,"<"8000] }] } }`<br>- If `Name` is `NavigationFrustratedTransaction`, then `ValueKey`must be null and the `EventPattern` must include `{ "event_type": ["com.amazon.rum.performance_navigation_event"], "event_details": { "duration": [{ "numeric": [">=",8000] }] } }`<br>- If `Name` is `WebVitalsCumulativeLayoutShift`, then `ValueKey`must be `event_details.value` and the `EventPattern` must include `{"event_type":["com.amazon.rum.cumulative_layout_shift_event"]}`<br>- If `Name` is `WebVitalsFirstInputDelay`, then `ValueKey`must be `event_details.value` and the `EventPattern` must include `{"event_type":["com.amazon.rum.first_input_delay_event"]}`<br>- If `Name` is `WebVitalsLargestContentfulPaint`, then `ValueKey`must be `event_details.value` and the `EventPattern` must include `{"event_type":["com.amazon.rum.largest_contentful_paint_event"]}`<br>- If `Name` is `JsErrorCount`, then `ValueKey`must be null and the `EventPattern` must include `{"event_type":["com.amazon.rum.js_error_event"]}`<br>- If `Name` is `HttpErrorCount`, then `ValueKey`must be null and the `EventPattern` must include `{"event_type":["com.amazon.rum.http_event"]}`<br>- If `Name` is `SessionCount`, then `ValueKey`must be null and the `EventPattern` must include `{"event_type":["com.amazon.rum.session_start_event"]}`<br>- If `Name` is `PageViewCount`, then `ValueKey`must be null and the `EventPattern` must include `{"event_type":["com.amazon.rum.page_view_event"]}`<br>- If `Name` is `Http4xxCount`, then `ValueKey`must be null and the `EventPattern` must include `{"event_type": ["com.amazon.rum.http_event"],"event_details":{"response":{"status":[{"numeric":[">=",400,"<",500]}]}}} }`<br>- If `Name` is `Http5xxCount`, then `ValueKey`must be null and the `EventPattern` must include `{"event_type": ["com.amazon.rum.http_event"],"event_details":{"response":{"status":[{"numeric":[">=",500,"<=",599]}]}}} }`<br>For custom metrics, the following validation rules apply:<br>- The namespace can't be omitted and can't be `AWS/RUM`. You can use the `AWS/RUM` namespace only for extended metrics.<br>- All dimensions listed in the `DimensionKeys` field must be present in the value of `EventPattern`.<br>- The values that you specify for `ValueKey`, `EventPattern`, and `DimensionKeys` must be fields in RUM events, so all first-level keys in these fields must be one of the keys in the list later in this section.<br>- If you set a value for `EventPattern`, it must be a JSON object.<br>- For every non-empty `event_details`, there must be a non-empty `event_type`.<br>- If `EventPattern` contains an `event_details` field, it must also contain an `event_type`. For every built-in `event_type` that you use, you must use a value for `event_details` that corresponds to that `event_type`. For information about event details that correspond to event types, see [RUM event details](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-RUM-datacollected.html#CloudWatch-RUM-datacollected-eventDetails).<br>- In `EventPattern`, any JSON array must contain only one value.<br>Valid key values for first-level keys in the `ValueKey`, `EventPattern`, and `DimensionKeys` fields:<br>- `account_id`<br>- `application_Id`<br>- `application_version`<br>- `application_name`<br>- `batch_id`<br>- `event_details`<br>- `event_id`<br>- `event_interaction`<br>- `event_timestamp`<br>- `event_type`<br>- `event_version`<br>- `log_stream`<br>- `metadata`<br>- `sessionId`<br>- `user_details`<br>- `userId`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255 | The name for the metric that is defined in this structure. For custom metrics, you can specify any name that you like. For extended metrics, valid values are the following:<br>- `PerformanceNavigationDuration`<br>- `PerformanceResourceDuration`<br>- `NavigationSatisfiedTransaction`<br>- `NavigationToleratedTransaction`<br>- `NavigationFrustratedTransaction`<br>- `WebVitalsCumulativeLayoutShift`<br>- `WebVitalsFirstInputDelay`<br>- `WebVitalsLargestContentfulPaint`<br>- `JsErrorCount`<br>- `HttpErrorCount`<br>- `SessionCount` |
| `ValueKey` | string | no | length 1..280 | The field within the event object that the metric value is sourced from.<br>If you omit this field, a hardcoded value of 1 is pushed as the metric value. This is useful if you want to count the number of events that the filter catches.<br>If this metric is sent to CloudWatch Evidently, this field will be passed to Evidently raw. Evidently will handle data extraction from the event. |
| `UnitLabel` | string | no | length 1..256 | The CloudWatch metric unit to use for this metric. If you omit this field, the metric is recorded with no unit. |
| `DimensionKeys` | map<string, string> | no | length 0..29 | Use this field only if you are sending the metric to CloudWatch.<br>This field is a map of field paths to dimension names. It defines the dimensions to associate with this metric in CloudWatch. For extended metrics, valid values for the entries in this field are the following:<br>- `"metadata.pageId": "PageId"`<br>- `"metadata.browserName": "BrowserName"`<br>- `"metadata.deviceType": "DeviceType"`<br>- `"metadata.osName": "OSName"`<br>- `"metadata.countryCode": "CountryCode"`<br>- `"event_details.fileType": "FileType"`<br>For both extended metrics and custom metrics, all dimensions listed in this field must also be included in `EventPattern`. |
| `EventPattern` | string | no | length 0..4000 | The pattern that defines the metric, specified as a JSON object. RUM checks events that happen in a user's session against the pattern, and events that match the pattern are sent to the metric destination.<br>When you define extended metrics, the metric definition is not valid if `EventPattern` is omitted.<br>Example event patterns:<br>- `'{ "event_type": ["com.amazon.rum.js_error_event"], "metadata": { "browserName": [ "Chrome", "Safari" ], } }'`<br>- `'{ "event_type": ["com.amazon.rum.performance_navigation_event"], "metadata": { "browserName": [ "Chrome", "Firefox" ] }, "event_details": { "duration": [{ "numeric": [ "<", 2000 ] }] } }'`<br>- `'{ "event_type": ["com.amazon.rum.performance_navigation_event"], "metadata": { "browserName": [ "Chrome", "Safari" ], "countryCode": [ "US" ] }, "event_details": { "duration": [{ "numeric": [ ">=", 2000, "<", 8000 ] }] } }'`<br>If the metrics destination is `CloudWatch` and the event also matches a value in `DimensionKeys`, then the metric is published with the specified dimensions. |
| `Namespace` | string | no | length 1..237; pattern `[a-zA-Z0-9-._/#:]+$` | If this structure is for a custom metric instead of an extended metrics, use this parameter to define the metric namespace for that custom metric. Do not specify this parameter if this structure is for an extended metric.<br>You cannot use any string that starts with `AWS/` for your namespace. |

### MetricDestinationSummary

- Kind: structure
- A structure that displays information about one destination that CloudWatch RUM sends extended metrics to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Destination` | string | no |  | Specifies whether the destination is `CloudWatch` or `Evidently`. |
| `DestinationArn` | string | no | length 0..2048; pattern `arn:[^:]*:[^:]*:[^:]*:[^:]*:.*` | If the destination is `Evidently`, this specifies the ARN of the Evidently experiment that receives the metrics. |
| `IamRoleArn` | string | no | pattern `arn:[^:]*:[^:]*:[^:]*:[^:]*:.*` | This field appears only when the destination is `Evidently`. It specifies the ARN of the IAM role that is used to write to the Evidently experiment that receives the metrics. |

### PolicyNotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource-based policy doesn't exist on this app monitor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### PolicySizeLimitExceededException

- Kind: structure (error, client, HTTP 400)
- The policy document is too large. The limit is 4 KB.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### QueryFilter

- Kind: structure
- A structure that defines a key and values that you can use to filter the results. The only performance events that are returned are those that have values matching the ones that you specify in one of your `QueryFilter` structures.<br>For example, you could specify `Browser` as the `Name` and specify `Chrome,Firefox` as the `Values` to return events generated only from those browsers.<br>Specifying `Invert` as the `Name` works as a "not equal to" filter. For example, specify `Invert` as the `Name` and specify `Chrome` as the value to return all events except events from user sessions with the Chrome browser.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of a key to search for. The filter returns only the events that match the `Name` and `Values` that you specify.<br>Valid values for `Name` are `Browser` \| `Device` \| `Country` \| `Page` \| `OS` \| `EventType` \| `Invert` |
| `Values` | list<string> | no |  | The values of the `Name` that are to be be included in the returned results. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- Resource not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceName` | string | yes |  | The name of the resource that is associated with the error. |
| `resourceType` | string | no |  | The type of the resource that is associated with the error. |

### RumEvent

- Kind: structure
- A structure that contains the information for one performance event that RUM collects from a user session with your application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 36..36; pattern `^[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}$` | A unique ID for this event. |
| `timestamp` | timestamp | yes |  | The exact time that this event occurred. |
| `type` | string | yes |  | The JSON schema that denotes the type of event this is, such as a page load or a new session. |
| `metadata` | string | no |  | Metadata about this event, which contains a JSON serialization of the identity of the user for this session. The user information comes from information such as the HTTP user-agent request header and document interface. |
| `details` | string | yes |  | A string containing details about the event. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- This request exceeds a service quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was throttled because of quota limits.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `serviceCode` | string | no |  | The ID of the service that is associated with the error. |
| `quotaCode` | string | no |  | The ID of the service quota that was exceeded. |
| `retryAfterSeconds` | integer | no |  | The value of a parameter in the request caused an error. |

### TimeRange

- Kind: structure
- A structure that defines the time range that you want to retrieve results from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `After` | long | yes | model default `0` | The beginning of the time range to retrieve performance events from. |
| `Before` | long | no | model default `0` | The end of the time range to retrieve performance events from. If you omit this, the time range extends to the time that this operation is performed. |

### UserDetails

- Kind: structure
- A structure that contains information about the user session that this batch of events was collected from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userId` | string | no | length 36..36; pattern `^[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}$` | The ID of the user for this user session. This ID is generated by RUM and does not include any personally identifiable information about the user. |
| `sessionId` | string | no | length 36..36; pattern `^[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}$` | The session ID that the performance events are from. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- One of the arguments for the request is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/rum/service/2018-05-10/rum-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
