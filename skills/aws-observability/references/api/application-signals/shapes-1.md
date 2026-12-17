---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/application-signals/service/2024-04-15/application-signals-2024-04-15.json
---

# Amazon CloudWatch Application Signals data types (application-signals)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `application-signals`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/application-signals/service/2024-04-15/application-signals-2024-04-15.json#L1319-L1332 (shape `CaptureConfiguration`, lines 1319-1332 of the model file, verbatim):

```json
    "com.amazonaws.applicationsignals#CaptureConfiguration": {
      "type": "union",
      "members": {
        "CodeCapture": {
          "target": "com.amazonaws.applicationsignals#CodeCaptureConfiguration",
          "traits": {
            "smithy.api#documentation": "<p>Capture settings for code-level instrumentation, including arguments, return values, stack traces, local variables, and safety limits.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>A union that defines what data to capture when the instrumentation point is hit. Specify <code>CodeCapture</code> for code-level capture settings.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have sufficient permissions to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AttributeFilter

- Kind: structure
- A structure that defines a filter for narrowing down results based on specific attribute values. This can be used to filter services by platform, environment, or other service characteristics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeFilterName` | string | yes | pattern `^[A-Za-z0-9 :/-]+$` | The name of the attribute to filter by, such as `Platform`, `Environment`, or `BusinessUnit`. |
| `AttributeFilterValues` | list<string> | yes | length ..20 | An array of values to match for the specified attribute. Services that have any of these values for the attribute will be included in the results. |

### AuditFinding

- Kind: structure
- A structure that contains information about an audit finding, which represents an automated analysis result about service behavior, performance issues, or potential problems identified through heuristic algorithms.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyAttributes` | map<string, string> | yes | length 1..4 | The key attributes that identify the service or entity this audit finding relates to. This is a string-to-string map that includes fields like Type, Name, and Environment. |
| `AuditorResults` | list<[AuditorResult](shapes-1.md#auditorresult)> | no | length ..5 | An array of auditor results that contain the specific findings, descriptions, and severity levels identified by different auditing algorithms. |
| `Operation` | string | no |  | The name of the operation associated with this audit finding, if the finding is specific to a particular service operation. |
| `MetricGraph` | [MetricGraph](shapes-1.md#metricgraph) | no |  | A structure containing metric data queries and time range information that provides context for the audit finding through relevant performance metrics. |
| `DependencyGraph` | [DependencyGraph](shapes-1.md#dependencygraph) | no |  | A structure containing nodes and edges that represent the dependency relationships relevant to this audit finding, helping to understand the context and potential impact. |
| `Type` | string | no |  | The type of audit finding. |

### AuditTarget

- Kind: structure
- A structure that specifies the target entity for audit analysis, such as a `service`, `SLO`, `service_operation`, or `canary`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | yes |  | The type of entity being audited, such as `service`, `SLO`, `service_operation`, or `canary`. |
| `Data` | [AuditTargetEntity](shapes-1.md#audittargetentity) | yes |  | The specific data identifying the audit target entity. |

### AuditTargetEntity

- Kind: union
- A union structure that contains the specific entity information for different types of audit targets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Service` | [ServiceEntity](shapes-1.md#serviceentity) | no |  | Service entity information when the audit target is a service. |
| `Slo` | [ServiceLevelObjectiveEntity](shapes-1.md#servicelevelobjectiveentity) | no |  | SLO entity information when the audit target is a service level objective. |
| `ServiceOperation` | [ServiceOperationEntity](shapes-1.md#serviceoperationentity) | no |  | Service operation entity information when the audit target is a specific service operation. |
| `Canary` | [CanaryEntity](shapes-1.md#canaryentity) | no |  | Canary entity information when the audit target is a CloudWatch Synthetics canary. |

### AuditorResult

- Kind: structure
- A structure that contains the result of an automated audit analysis, including the auditor name, description of findings, additional data, and severity level.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Auditor` | string | no |  | The name of the auditor algorithm that generated this result. |
| `Description` | string | no | length ..10240 | A detailed description of the audit finding, explaining what was observed and potential implications. |
| `Data` | map<string, string> | no |  | This is a string-to-string map. It contains additional data about the result of an automated audit analysis. |
| `Severity` | [Severity](shapes-1.md#severity) | no |  | The severity level of this audit finding, indicating the importance and potential impact of the issue. |

### BatchDeleteByResourceArns

- Kind: structure
- Parameters for targeted delete by ARN list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArns` | list<string> | yes | length 1..50 | List of resource ARNs to delete. |
| `InstrumentationType` | [InstrumentationType](shapes-1.md#instrumentationtype) | yes |  | Instrumentation type: BREAKPOINT or PROBE. |

### BatchDeleteDeletionTarget

- Kind: union
- Union type for batch delete target selection. Exactly one of the two modes must be specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | [BatchDeleteScope](shapes-1.md#batchdeletescope) | no |  | Delete all configurations matching the specified scope. |
| `ResourceArns` | [BatchDeleteByResourceArns](shapes-1.md#batchdeletebyresourcearns) | no |  | Delete specific configurations by ARN list. |

### BatchDeleteError

- Kind: structure
- Represents an error that occurred when attempting to delete a configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes |  | ARN of the configuration that failed to delete. |
| `Code` | [BatchDeleteErrorCode](shapes-1.md#batchdeleteerrorcode) | yes |  | Error code indicating the type of failure. |
| `Message` | string | yes |  | Descriptive error message. |

### BatchDeleteErrorCode

- Kind: enum
- Error codes for batch delete item-level failures.

| Value | Description |
|---|---|
| `ResourceNotFoundException` | Configuration already deleted or expired. |
| `AccessDeniedException` | Insufficient permissions to delete the configuration. |
| `InternalServiceException` | Internal service error for this item. |

### BatchDeleteScope

- Kind: structure
- Scope parameters for bulk delete by scope.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Service` | string | yes | length 1..255; pattern `^[A-Za-z0-9:/+=,.@_-]+$` | Service name for the instrumentation configurations. |
| `Environment` | string | yes | length 1..255; pattern `^[A-Za-z0-9:/+=,.@_-]+$` | Environment identifier for the instrumentation configurations. |
| `InstrumentationType` | [InstrumentationType](shapes-1.md#instrumentationtype) | yes |  | Instrumentation type: BREAKPOINT or PROBE. |

### BatchDeleteSuccessfulDeletion

- Kind: structure
- Represents a successfully deleted instrumentation configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | no |  | ARN of the deleted configuration (populated only when deleting by ARN list). |
| `SignalType` | string | no |  | Signal type of the deleted configuration (populated only when deleting by scope). |
| `LocationHash` | string | no |  | Location hash of the deleted configuration (populated only when deleting by scope). |

### BatchUpdateExclusionWindowsError

- Kind: structure
- An array of structures, where each structure includes an error indicating that one of the requests in the array was not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SloId` | string | yes | pattern `^[0-9A-Za-z][-._0-9A-Za-z ]{0,126}[0-9A-Za-z]$\|^arn:(aws\|aws-us-gov):application-signals:[^:]*:[^:]*:slo/[0-9A-Za-z][-._0-9A-Za-z ]{0,126}[0-9A-Za-z]$` | The SLO ID in the error. |
| `ErrorCode` | string | yes |  | The error code. |
| `ErrorMessage` | string | yes |  | The error message. |

### BurnRateConfiguration

- Kind: structure
- This object defines the length of the look-back window used to calculate one burn rate metric for this SLO. The burn rate measures how fast the service is consuming the error budget, relative to the attainment goal of the SLO. A burn rate of exactly 1 indicates that the SLO goal will be met exactly.<br>For example, if you specify 60 as the number of minutes in the look-back window, the burn rate is calculated as the following:<br>burn rate = error rate over the look-back window / (100% - attainment goal percentage)<br>For more information about burn rates, see [Calculate burn rates](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-ServiceLevelObjectives.html#CloudWatch-ServiceLevelObjectives-burn).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LookBackWindowMinutes` | integer | yes | range 1..10080 | The number of minutes to use as the look-back window. |

### CalendarInterval

- Kind: structure
- If the interval for this service level objective is a calendar interval, this structure contains the interval specifications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | yes |  | The date and time when you want the first interval to start. Be sure to choose a time that configures the intervals the way that you want. For example, if you want weekly intervals starting on Mondays at 6 a.m., be sure to specify a start time that is a Monday at 6 a.m.<br>When used in a raw HTTP Query API, it is formatted as be epoch time in seconds. For example: `1698778057`<br>As soon as one calendar interval ends, another automatically begins. |
| `DurationUnit` | [DurationUnit](shapes-1.md#durationunit) | yes |  | Specifies the calendar interval unit. |
| `Duration` | integer | yes | range 1.. | Specifies the duration of each calendar interval. For example, if `Duration` is `1` and `DurationUnit` is `MONTH`, each interval is one month, aligned with the calendar. |

### CanaryEntity

- Kind: structure
- A structure that contains identifying information for a CloudWatch Synthetics canary entity used in audit targeting.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CanaryName` | string | yes |  | The name of the CloudWatch Synthetics canary. |

### CaptureConfiguration

- Kind: union
- A union that defines what data to capture when the instrumentation point is hit. Specify `CodeCapture` for code-level capture settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CodeCapture` | [CodeCaptureConfiguration](shapes-1.md#codecaptureconfiguration) | no |  | Capture settings for code-level instrumentation, including arguments, return values, stack traces, local variables, and safety limits. |

### CaptureLimitsConfig

- Kind: structure
- Guardrails that prevent instrumentation from impacting application performance by limiting how much data is captured.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxHits` | integer | no | range 1..1000 | The maximum number of times the instrumentation point can be hit before it is automatically disabled. Defaults to 100. |
| `MaxStringLength` | integer | no | range 1..255 | The maximum length of captured string values in characters. Strings longer than this are truncated. Defaults to 128. |
| `MaxCollectionWidth` | integer | no | range 1..20 | The maximum number of items to capture from any collection to prevent large payloads. Defaults to 10. |
| `MaxCollectionDepth` | integer | no | range 1..5 | The maximum nesting depth to traverse inside collections. Defaults to 3. |
| `MaxStackFrames` | integer | no | range 1..20 | The maximum number of stack frames to capture in stack traces. Defaults to 2. |
| `MaxStackTraceSize` | integer | no | range 1..1000 | The maximum total size, in bytes, of a captured stack trace. Defaults to 1000. |
| `MaxObjectDepth` | integer | no | range 1..5 | The maximum depth for nested object traversal when capturing structured data. Defaults to 3. |
| `MaxFieldsPerObject` | integer | no | range 1..20 | The maximum number of fields to capture for any object. Defaults to 10. |

### ChangeEvent

- Kind: structure
- A structure that contains information about a change event that occurred for a service, such as a deployment or configuration change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Timestamp` | timestamp | yes |  | The timestamp when this change event occurred. When used in a raw HTTP Query API, it is formatted as epoch time in seconds. |
| `AccountId` | string | yes | pattern `^[0-9]{12}$` | The Amazon Web Services account ID where this change event occurred. |
| `Region` | string | yes |  | The Amazon Web Services region where this change event occurred. |
| `Entity` | map<string, string> | yes | length 1..4 | The entity (service or resource) that was affected by this change event, including its key attributes.<br>This is a string-to-string map. It can include the following fields.<br>- `Type` designates the type of object this is.<br>- `ResourceType` specifies the type of the resource. This field is used only when the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Name` specifies the name of the object. This is used only if the value of the `Type` field is `Service`, `RemoteService`, or `AWS::Service`.<br>- `Identifier` identifies the resource objects of this resource. This is used only if the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Environment` specifies the location where this object is hosted, or what it belongs to.<br>- `AwsAccountId` specifies the account where this object is in.<br>Below is an example of a service.<br>`{ "Type": "Service", "Name": "visits-service", "Environment": "petclinic-test" }`<br>Below is an example of a resource.<br>`{ "Type": "AWS::Resource", "ResourceType": "AWS::DynamoDB::Table", "Identifier": "Customers" }` |
| `ChangeEventType` | [ChangeEventType](shapes-1.md#changeeventtype) | yes |  | The type of change event that occurred, such as `DEPLOYMENT`. |
| `EventId` | string | yes |  | A unique identifier for this change event. For CloudTrail-based events, this is the CloudTrail event id. For other events, this will be `Unknown`. |
| `UserName` | string | no |  | The name of the user who initiated this change event, if available. |
| `EventName` | string | no |  | The name or description of this change event. |

### ChangeEventType

- Kind: enum

| Value | Description |
|---|---|
| `DEPLOYMENT` |  |
| `CONFIGURATION` |  |

### CodeCaptureConfiguration

- Kind: structure
- Defines what data to capture for code-level instrumentation, including arguments, return values, stack traces, local variables, and safety limits.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CaptureArguments` | list<string> | no | length ..10 | The function arguments to capture. Omit to capture defaults, use an empty list to capture none, use `["*"]` to capture all arguments, or specify argument names to capture selectively (up to 10 entries). |
| `CaptureReturn` | boolean | no |  | Whether to capture the return value. Defaults to false. |
| `CaptureStackTrace` | boolean | no |  | Whether to capture a stack trace when the instrumentation point is hit. Defaults to true. |
| `CaptureLocals` | list<string> | no | length ..20; length ..10 | The local variables to capture by name. Omit or pass an empty list to capture none. You can specify up to 20 names. |
| `CaptureLimits` | [CaptureLimitsConfig](shapes-1.md#capturelimitsconfig) | yes |  | Safety limits that bound what is captured, including hit counts, string length, collection depth, and stack trace size. |

### CodeLocation

- Kind: structure
- Identifies a code location to instrument, including the programming language, code unit, class, method, file path, and optional line number.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Language` | [ProgrammingLanguage](shapes-1.md#programminglanguage) | yes |  | The programming language for this instrumentation point, such as Java, Python, or JavaScript. |
| `CodeUnit` | string | no | length 1..128 | The package, module, or namespace that contains the target code, for example `com.amazon.payment` or `payment_service`. |
| `ClassName` | string | no | length 1..128 | The class or type name that contains the method. This is required for Java and optional for Python module-level functions. |
| `MethodName` | string | no | length 1..80 | The method or function name to instrument, such as `validateCreditCard` or `__init__`. |
| `FilePath` | string | yes | length 1..1024 | The source file path relative to the project or source root, such as `src/payment/PaymentProcessor.java` or `src/payment/PaymentProcessor.py`. |
| `LineNumber` | integer | no | range 1.. | The line number to instrument. Provide this to disambiguate overloaded methods and to target a specific line when needed. |

### CompositeSliComponent

- Kind: union
- Identifies a single operation to include in a composite SLI for a service-level SLO. Used as an element of the `Components` list in `CompositeSliConfig`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OperationName` | string | no | length 1..255 | The name of the operation to include in the composite SLI. |

### CompositeSliConfig

- Kind: structure
- This structure contains the configuration for a composite service level indicator (SLI) that aggregates metrics across multiple operations of a service for service-level SLOs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SelectionConfig` | [SelectionConfig](shapes-1.md#selectionconfig) | yes |  | Specifies how operations are selected for this service-level SLO. Operations can be selected explicitly by listing them, by specifying a prefix to match operation names, or by providing a regular expression pattern. |
| `Components` | list<[CompositeSliComponent](shapes-1.md#compositeslicomponent)> | no | length 2..20 | The list of operations included in this composite SLI. You must specify between 2 and 20 components. Each component is a `CompositeSliComponent` that identifies a single operation by its `OperationName`. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- This operation attempted to create a resource that already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### ConnectionType

- Kind: enum

| Value | Description |
|---|---|
| `INDIRECT` |  |
| `DIRECT` |  |

### DependencyConfig

- Kind: structure
- Identifies the dependency using the `DependencyKeyAttributes` and `DependencyOperationName`.<br>When creating a service dependency SLO, you must specify the `KeyAttributes` of the service, and the `DependencyConfig` for the dependency. You can specify the `OperationName` of the service, from which it calls the dependency. Alternatively, you can exclude `OperationName` and the SLO will monitor all of the service's operations that call the dependency.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DependencyKeyAttributes` | map<string, string> | yes | length 1..4 | This is a string-to-string map. It can include the following fields.<br>- `Type` designates the type of object this is.<br>- `ResourceType` specifies the type of the resource. This field is used only when the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Name` specifies the name of the object. This is used only if the value of the `Type` field is `Service`, `RemoteService`, or `AWS::Service`.<br>- `Identifier` identifies the resource objects of this resource. This is used only if the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Environment` specifies the location where this object is hosted, or what it belongs to. |
| `DependencyOperationName` | string | yes | length 1..255 | The name of the called operation in the dependency. |

### DependencyGraph

- Kind: structure
- A structure that represents the dependency relationships relevant to an audit finding, containing nodes and edges that show how services and resources are connected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Nodes` | list<[Node](shapes-1.md#node)> | no | length ..4 | An array of nodes representing the services, resources, or other entities in the dependency graph. |
| `Edges` | list<[Edge](shapes-1.md#edge)> | no |  | An array of edges representing the connections and relationships between the nodes in the dependency graph. |

### DetailLevel

- Kind: enum

| Value | Description |
|---|---|
| `BRIEF` |  |
| `DETAILED` |  |

### Dimension

- Kind: structure
- A dimension is a name/value pair that is part of the identity of a metric. Because dimensions are part of the unique identifier for a metric, whenever you add a unique name/value pair to one of your metrics, you are creating a new variation of that metric. For example, many Amazon EC2 metrics publish `InstanceId` as a dimension name, and the actual instance ID as the value for that dimension.<br>You can assign up to 30 dimensions to a metric.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255 | The name of the dimension. Dimension names must contain only ASCII characters, must include at least one non-whitespace character, and cannot start with a colon (`:`). ASCII control characters are not supported as part of dimension names. |
| `Value` | string | yes | length 1..1024 | The value of the dimension. Dimension values must contain only ASCII characters and must include at least one non-whitespace character. ASCII control characters are not supported as part of dimension values. |

### DurationUnit

- Kind: enum

| Value | Description |
|---|---|
| `MINUTE` |  |
| `HOUR` |  |
| `DAY` |  |
| `MONTH` |  |

### DynamicInstrumentationDeletionStatus

- Kind: enum
- The status of a delete request for an instrumentation configuration. The value is `DELETED` after a successful deletion.

| Value | Description |
|---|---|
| `DELETED` |  |

### DynamicInstrumentationSignalType

- Kind: enum
- The telemetry signal type for instrumentation.<br>- `SNAPSHOT` - Captures a snapshot of the instrumentation point.

| Value | Description |
|---|---|
| `SNAPSHOT` |  |

### Edge

- Kind: structure
- A structure that represents a connection between two nodes in a dependency graph, showing the relationship and characteristics of the connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceNodeId` | string | no |  | The identifier of the source node in this edge connection. |
| `DestinationNodeId` | string | no |  | The identifier of the destination node in this edge connection. |
| `Duration` | double | no |  | The duration or latency associated with this connection, if applicable. |
| `ConnectionType` | [ConnectionType](shapes-1.md#connectiontype) | no |  | The type of connection between the nodes, indicating the nature of the relationship. |

### EvaluationType

- Kind: enum

| Value | Description |
|---|---|
| `PeriodBased` |  |
| `RequestBased` |  |

### ExclusionWindow

- Kind: structure
- The core SLO time window exclusion object that includes Window, StartTime, RecurrenceRule, and Reason.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Window` | [Window](shapes-1.md#window) | yes |  | The SLO time window exclusion . |
| `StartTime` | timestamp | no |  | The start of the SLO time window exclusion. Defaults to current time if not specified. |
| `RecurrenceRule` | [RecurrenceRule](shapes-1.md#recurrencerule) | no |  | The recurrence rule for the SLO time window exclusion. Supports both cron and rate expressions. |
| `Reason` | string | no | length 1..1024 | A description explaining why this time period should be excluded from SLO calculations. |

### Goal

- Kind: structure
- This structure contains the attributes that determine the goal of an SLO. This includes the time period for evaluation and the attainment threshold.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Interval` | [Interval](shapes-1.md#interval) | no |  | The time period used to evaluate the SLO. It can be either a calendar interval or rolling interval.<br>If you omit this parameter, a rolling interval of 7 days is used. |
| `AttainmentGoal` | double | no |  | The threshold that determines if the goal is being met.<br>If this is a period-based SLO, the attainment goal is the percentage of good periods that meet the threshold requirements to the total periods within the interval. For example, an attainment goal of 99.9% means that within your interval, you are targeting 99.9% of the periods to be in healthy state.<br>If this is a request-based SLO, the attainment goal is the percentage of requests that must be successful to meet the attainment goal.<br>If you omit this parameter, 99 is used to represent 99% as the attainment goal. |
| `WarningThreshold` | double | no |  | The percentage of remaining budget over total budget that you want to get warnings for. If you omit this parameter, the default of 50.0 is used. |

### GroupingAttributeDefinition

- Kind: structure
- A structure that defines how services should be grouped based on specific attributes. This includes the friendly name for the grouping, the source keys to derive values from, and an optional default value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupingName` | string | yes | length 1..128; pattern `^[a-zA-Z0-9\s+\-=\._:/@]*$` | The friendly name for this grouping attribute, such as `BusinessUnit` or `Environment`. This name is used to identify the grouping in the console and APIs. |
| `GroupingSourceKeys` | list<string> | no |  | An array of source keys used to derive the grouping attribute value from telemetry data, Amazon Web Services tags, or other sources. For example, ["business_unit", "team"] would look for values in those fields. |
| `DefaultGroupingValue` | string | no | length 1..128; pattern `^[a-zA-Z0-9\s+\-=\._:/@]*$` | The default value to use for this grouping attribute when no value can be derived from the source keys. This ensures all services have a grouping value even if the source data is missing. |

### GroupingConfiguration

- Kind: structure
- A structure that contains the complete grouping configuration for an account, including all defined grouping attributes and metadata about when it was last updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupingAttributeDefinitions` | list<[GroupingAttributeDefinition](shapes-1.md#groupingattributedefinition)> | yes |  | An array of grouping attribute definitions that specify how services should be grouped based on various attributes and source keys. |
| `UpdatedAt` | timestamp | yes |  | The timestamp when this grouping configuration was last updated. When used in a raw HTTP Query API, it is formatted as epoch time in seconds. |

### InstrumentationConfiguration

- Kind: structure
- The full instrumentation configuration, including the instrumentation type, service, environment, signal type, location details, stable location hash, capture settings, filters, expiration, creation time, and ARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstrumentationType` | [InstrumentationType](shapes-1.md#instrumentationtype) | yes |  | The type of instrumentation for this configuration. |
| `Service` | string | yes | length 1..255 | The service that this instrumentation configuration targets. |
| `Environment` | string | yes | length 1..255 | The environment where the service is running. |
| `SignalType` | [DynamicInstrumentationSignalType](shapes-1.md#dynamicinstrumentationsignaltype) | yes |  | The telemetry signal type for this instrumentation configuration. |
| `Location` | [Location](shapes-1.md#location) | yes |  | The location where this instrumentation is applied. |
| `LocationHash` | string | yes | length 16..16 | The stable hash derived from the location that uniquely identifies this instrumentation point within the service and environment. |
| `Description` | string | no | length 1..50 | An optional short description of the instrumentation configuration. |
| `ExpiresAt` | timestamp | no |  | The timestamp when this configuration expires. |
| `AttributeFilters` | list<map<string, string>> | no | length 1..10 | Client-side filters that determine which instances apply this instrumentation. |
| `CaptureConfiguration` | [CaptureConfiguration](shapes-1.md#captureconfiguration) | yes |  | The capture settings for this instrumentation configuration. |
| `CreatedAt` | timestamp | yes |  | The timestamp when this instrumentation configuration was created. |
| `ARN` | string | yes | pattern `^arn:[^:]+:application-signals:[^:]+:[0-9]{12}:instrumentationConfig/.+/[0-9a-f]{16}$` | ARN for the instrumentation configuration |

### InstrumentationConfigurationStatus

- Kind: enum
- The status of an instrumentation configuration on a host.<br>- `READY` - The configuration has been applied but has not been hit yet.<br>- `ERROR` - Applying the configuration failed; see the error cause.<br>- `ACTIVE` - The configuration has been hit and is capturing data.<br>- `DISABLED` - The configuration was disabled, for example because a limit was reached.

| Value | Description |
|---|---|
| `READY` |  |
| `ERROR` |  |
| `ACTIVE` |  |
| `DISABLED` |  |

### InstrumentationConfigurationStatusReport

- Kind: structure
- The status of a single instrumentation configuration reported by an SDK instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstrumentationType` | [InstrumentationType](shapes-1.md#instrumentationtype) | yes |  | The type of instrumentation configuration being reported. |
| `SignalType` | [DynamicInstrumentationSignalType](shapes-1.md#dynamicinstrumentationsignaltype) | yes |  | The telemetry signal type for this instrumentation configuration. |
| `LocationHash` | string | yes | length 16..16 | The stable hash of the instrumentation location that identifies the configuration being reported. |
| `Status` | [InstrumentationConfigurationStatus](shapes-1.md#instrumentationconfigurationstatus) | yes |  | The status of the instrumentation configuration: `READY`, `ERROR`, `ACTIVE`, or `DISABLED`. |
| `Time` | timestamp | yes |  | The timestamp when the status event occurred. |
| `ErrorCause` | [InstrumentationErrorCause](shapes-1.md#instrumentationerrorcause) | no |  | The error cause when the status is `ERROR`, such as the file or method not being found. |

### InstrumentationConfigurationWithoutServiceEnv

- Kind: structure
- An instrumentation configuration that omits service and environment because they are provided at a higher level, such as in a list response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstrumentationType` | [InstrumentationType](shapes-1.md#instrumentationtype) | yes |  | The type of instrumentation for this configuration. |
| `SignalType` | [DynamicInstrumentationSignalType](shapes-1.md#dynamicinstrumentationsignaltype) | yes |  | The telemetry signal type for this instrumentation configuration. |
| `Location` | [Location](shapes-1.md#location) | yes |  | The location where this instrumentation is applied. |
| `LocationHash` | string | yes | length 16..16 | The stable hash derived from the location that identifies this instrumentation point. |
| `Description` | string | no | length 1..50 | An optional short description of the instrumentation configuration. |
| `ExpiresAt` | timestamp | no |  | The timestamp when this configuration expires. |
| `AttributeFilters` | list<map<string, string>> | no | length 1..10 | Client-side filters that determine which instances apply this instrumentation. |
| `CaptureConfiguration` | [CaptureConfiguration](shapes-1.md#captureconfiguration) | yes |  | The capture settings for this instrumentation configuration. |
| `CreatedAt` | timestamp | yes |  | The timestamp when this instrumentation configuration was created. |
| `ARN` | string | yes | pattern `^arn:[^:]+:application-signals:[^:]+:[0-9]{12}:instrumentationConfig/.+/[0-9a-f]{16}$` | ARN for the instrumentation configuration |

### InstrumentationErrorCause

- Kind: enum
- The reason why applying an instrumentation configuration failed.<br>- `FILE_NOT_FOUND` - The specified file or file location could not be located.<br>- `METHOD_NOT_FOUND` - The specified method or function does not exist.<br>- `LINE_NOT_EXECUTABLE` - The specified line does not contain executable code.<br>- `OVERLOADED_METHODS` - Multiple overloaded methods were found; provide a line number to disambiguate.<br>- `LANGUAGE_MISMATCH` - The language specified in the configuration does not match the service.<br>- `RUNTIME_ERROR` - A runtime error occurred while applying the instrumentation.

| Value | Description |
|---|---|
| `FILE_NOT_FOUND` |  |
| `METHOD_NOT_FOUND` |  |
| `LINE_NOT_EXECUTABLE` |  |
| `OVERLOADED_METHODS` |  |
| `LANGUAGE_MISMATCH` |  |
| `RUNTIME_ERROR` |  |

### InstrumentationStatusEvent

- Kind: structure
- A status event for an instrumentation configuration returned by `GetInstrumentationConfigurationStatus`. Events include the timestamp and, for errors, an error cause.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Time` | timestamp | yes |  | The time when the status was reported, rounded to the nearest minute. |
| `ErrorCause` | [InstrumentationErrorCause](shapes-1.md#instrumentationerrorcause) | no |  | The error cause when the status is `ERROR`. |

### InstrumentationType

- Kind: enum
- Type of instrumentation configuration

| Value | Description |
|---|---|
| `BREAKPOINT` | Temporary instrumentation that expires automatically (default 24 hours) |
| `PROBE` | Permanent instrumentation that persists until explicitly deleted |

### Interval

- Kind: union
- The time period used to evaluate the SLO. It can be either a calendar interval or rolling interval.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RollingInterval` | [RollingInterval](shapes-1.md#rollinginterval) | no |  | If the interval is a rolling interval, this structure contains the interval specifications. |
| `CalendarInterval` | [CalendarInterval](shapes-1.md#calendarinterval) | no |  | If the interval is a calendar interval, this structure contains the interval specifications. |

### Location

- Kind: union
- A union that identifies the location to instrument. Specify a `CodeLocation` for code-level instrumentation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CodeLocation` | [CodeLocation](shapes-1.md#codelocation) | no |  | A code location for code-level instrumentation, including language, code unit, class, method, file path, and optional line number. |

### LocationIdentifier

- Kind: union
- Union type for identifying an instrumentation configuration by code location or locationHash. Used in Get/Delete/GetStatus operations to allow flexible identification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CodeLocation` | [CodeLocation](shapes-1.md#codelocation) | no |  | The full code location specification (will be hashed internally) |
| `LocationHash` | string | no | length 16..16 | The pre-computed location hash (16-character hex string) |

### Metric

- Kind: structure
- This structure defines the metric used for a service level indicator, including the metric name, namespace, and dimensions

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Namespace` | string | no | length 1..255; pattern `[^:].*` | The namespace of the metric. For more information, see [Namespaces](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html#Namespace). |
| `MetricName` | string | no | length 1..255 | The name of the metric to use. |
| `Dimensions` | list<[Dimension](shapes-1.md#dimension)> | no | length ..30 | An array of one or more dimensions to use to define the metric that you want to use. For more information, see [Dimensions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html#Dimension). |

### MetricDataQuery

- Kind: structure
- Use this structure to define a metric or metric math expression that you want to use as for a service level objective.<br>Each `MetricDataQuery` in the `MetricDataQueries` array specifies either a metric to retrieve, or a metric math expression to be performed on retrieved metrics. A single `MetricDataQueries` array can include as many as 20 `MetricDataQuery` structures in the array. The 20 structures can include as many as 10 structures that contain a `MetricStat` parameter to retrieve a metric, and as many as 10 structures that contain the `Expression` parameter to perform a math expression. Of those `Expression` structures, exactly one must have true as the value for `ReturnData`. The result of this expression used for the SLO.<br>For more information about metric math expressions, see [CloudWatchUse metric math](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/using-metric-math.html).<br>Within each `MetricDataQuery` object, you must specify either `Expression` or `MetricStat` but not both.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..255 | A short name used to tie this object to the results in the response. This `Id` must be unique within a `MetricDataQueries` array. If you are performing math expressions on this set of data, this name represents that data and can serve as a variable in the metric math expression. The valid characters are letters, numbers, and underscore. The first character must be a lowercase letter. |
| `MetricStat` | [MetricStat](shapes-1.md#metricstat) | no |  | A metric to be used directly for the SLO, or to be used in the math expression that will be used for the SLO.<br>Within one `MetricDataQuery` object, you must specify either `Expression` or `MetricStat` but not both. |
| `Expression` | string | no | length 1..2048 | This field can contain a metric math expression to be performed on the other metrics that you are retrieving within this `MetricDataQueries` structure.<br>A math expression can use the `Id` of the other metrics or queries to refer to those metrics, and can also use the `Id` of other expressions to use the result of those expressions. For more information about metric math expressions, see [Metric Math Syntax and Functions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/using-metric-math.html#metric-math-syntax) in the Amazon CloudWatch User Guide.<br>Within each `MetricDataQuery` object, you must specify either `Expression` or `MetricStat` but not both. |
| `Label` | string | no |  | A human-readable label for this metric or expression. This is especially useful if this is an expression, so that you know what the value represents. If the metric or expression is shown in a CloudWatch dashboard widget, the label is shown. If `Label` is omitted, CloudWatch generates a default.<br>You can put dynamic expressions into a label, so that it is more descriptive. For more information, see [Using Dynamic Labels](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/graph-dynamic-labels.html). |
| `ReturnData` | boolean | no |  | Use this only if you are using a metric math expression for the SLO. Specify `true` for `ReturnData` for only the one expression result to use as the alarm. For all other metrics and expressions in the same `CreateServiceLevelObjective` operation, specify `ReturnData` as `false`. |
| `Period` | integer | no | range 1.. | The granularity, in seconds, of the returned data points for this metric. For metrics with regular resolution, a period can be as short as one minute (60 seconds) and must be a multiple of 60. For high-resolution metrics that are collected at intervals of less than one minute, the period can be 1, 5, 10, 30, 60, or any multiple of 60. High-resolution metrics are those metrics stored by a `PutMetricData` call that includes a `StorageResolution` of 1 second.<br>If the `StartTime` parameter specifies a time stamp that is greater than 3 hours ago, you must specify the period as follows or no data points in that time range is returned:<br>- Start time between 3 hours and 15 days ago - Use a multiple of 60 seconds (1 minute).<br>- Start time between 15 and 63 days ago - Use a multiple of 300 seconds (5 minutes).<br>- Start time greater than 63 days ago - Use a multiple of 3600 seconds (1 hour). |
| `AccountId` | string | no | length 1..255 | The ID of the account where this metric is located. If you are performing this operation in a monitoring account, use this to specify which source account to retrieve this metric from. |

### MetricGraph

- Kind: structure
- A structure that contains metric data queries and time range information that provides context for audit findings through relevant performance metrics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricDataQueries` | list<[MetricDataQuery](shapes-1.md#metricdataquery)> | no |  | An array of metric data queries that define the metrics to be retrieved and analyzed as part of the audit finding context. |
| `StartTime` | timestamp | no |  | The start time for the metric data included in this graph. When used in a raw HTTP Query API, it is formatted as epoch time in seconds. |
| `EndTime` | timestamp | no |  | The end time for the metric data included in this graph. When used in a raw HTTP Query API, it is formatted as epoch time in seconds. |

### MetricReference

- Kind: structure
- This structure contains information about one CloudWatch metric associated with this entity discovered by Application Signals.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Namespace` | string | yes | length 1..255; pattern `[^:].*` | The namespace of the metric. For more information, see [CloudWatchNamespaces](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html#Namespace). |
| `MetricType` | string | yes | pattern `^[A-Za-z0-9 -]+$` | Used to display the appropriate statistics in the CloudWatch console. |
| `Dimensions` | list<[Dimension](shapes-1.md#dimension)> | no | length ..30 | An array of one or more dimensions that further define the metric. For more information, see [CloudWatchDimensions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch_concepts.html#Dimension). |
| `MetricName` | string | yes | length 1..255 | The name of the metric. |
| `AccountId` | string | no | pattern `^[0-9]{12}$` | Amazon Web Services account ID. |

### MetricSource

- Kind: structure
- Identifies the metric source for SLOs on resources other than Application Signals services.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricSourceKeyAttributes` | map<string, string> | yes | length 1..4 | Key attributes that identify the metric source. |
| `MetricSourceAttributes` | map<string, string> | no | length 1..4 | Additional attributes for the metric source. |

### MetricSourceType

- Kind: enum

| Value | Description |
|---|---|
| `ServiceOperation` |  |
| `CloudWatchMetric` |  |
| `ServiceDependency` |  |
| `AppMonitor` |  |
| `Canary` |  |
| `Service` |  |

### MetricStat

- Kind: structure
- This structure defines the metric to be used as the service level indicator, along with the statistics, period, and unit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Metric` | [Metric](shapes-1.md#metric) | yes |  | The metric to use as the service level indicator, including the metric name, namespace, and dimensions. |
| `Period` | integer | yes | range 1.. | The granularity, in seconds, to be used for the metric. For metrics with regular resolution, a period can be as short as one minute (60 seconds) and must be a multiple of 60. For high-resolution metrics that are collected at intervals of less than one minute, the period can be 1, 5, 10, 30, 60, or any multiple of 60. High-resolution metrics are those metrics stored by a `PutMetricData` call that includes a `StorageResolution` of 1 second. |
| `Stat` | string | yes |  | The statistic to use for comparison to the threshold. It can be any CloudWatch statistic or extended statistic. For more information about statistics, see [CloudWatch statistics definitions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Statistics-definitions.html). |
| `Unit` | [StandardUnit](shapes-1.md#standardunit) | no |  | If you omit `Unit` then all data that was collected with any unit is returned, along with the corresponding units that were specified when the data was reported to CloudWatch. If you specify a unit, the operation returns only data that was collected with that unit specified. If you specify a unit that does not match the data collected, the results of the operation are null. CloudWatch does not perform unit conversions. |

### MonitoredRequestCountMetricDataQueries

- Kind: union
- This structure defines the metric that is used as the "good request" or "bad request" value for a request-based SLO. This value observed for the metric defined in `TotalRequestCountMetric` is divided by the number found for `MonitoredRequestCountMetric` to determine the percentage of successful requests that this SLO tracks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GoodCountMetric` | list<[MetricDataQuery](shapes-1.md#metricdataquery)> | no |  | If you want to count "good requests" to determine the percentage of successful requests for this request-based SLO, specify the metric to use as "good requests" in this structure. |
| `BadCountMetric` | list<[MetricDataQuery](shapes-1.md#metricdataquery)> | no |  | If you want to count "bad requests" to determine the percentage of successful requests for this request-based SLO, specify the metric to use as "bad requests" in this structure. |

### Node

- Kind: structure
- A structure that represents a node in a dependency graph, containing information about a service, resource, or other entity and its characteristics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyAttributes` | map<string, string> | yes | length 1..4 | The key attributes that identify this node, including Type, Name, and Environment information. |
| `Name` | string | yes |  | The name of the entity represented by this node. |
| `NodeId` | string | yes |  | A unique identifier for this node within the dependency graph. |
| `Operation` | string | no |  | The operation associated with this node, if applicable. |
| `Type` | string | no |  | The type of entity represented by this node, such as `Service` or `Resource`. |
| `Duration` | double | no |  | The duration or processing time associated with this node, if applicable. |
| `Status` | string | no |  | The status of the entity represented by this node. |

### ProgrammingLanguage

- Kind: enum
- The programming language of the instrumentation point. Java, Python, and JavaScript are currently supported.

| Value | Description |
|---|---|
| `Java` |  |
| `Python` |  |
| `Javascript` |  |

### RecurrenceRule

- Kind: structure
- The recurrence rule for the SLO time window exclusion .

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Expression` | string | yes | length 1..1024 | A cron or rate expression that specifies the schedule for the exclusion window. |

### RequestBasedServiceLevelIndicator

- Kind: structure
- This structure contains information about the performance metric that a request-based SLO monitors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RequestBasedSliMetric` | [RequestBasedServiceLevelIndicatorMetric](shapes-1.md#requestbasedservicelevelindicatormetric) | yes |  | A structure that contains information about the metric that the SLO monitors. |
| `MetricThreshold` | double | no |  | This value is the threshold that the observed metric values of the SLI metric are compared to. |
| `ComparisonOperator` | [ServiceLevelIndicatorComparisonOperator](shapes-1.md#servicelevelindicatorcomparisonoperator) | no |  | The arithmetic operation used when comparing the specified metric to the threshold. |

### RequestBasedServiceLevelIndicatorConfig

- Kind: structure
- This structure specifies the information about the service and the performance metric that a request-based SLO is to monitor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RequestBasedSliMetricConfig` | [RequestBasedServiceLevelIndicatorMetricConfig](shapes-1.md#requestbasedservicelevelindicatormetricconfig) | yes |  | Use this structure to specify the metric to be used for the SLO. |
| `MetricThreshold` | double | no |  | The value that the SLI metric is compared to. This parameter is required if this SLO is tracking the `Latency` metric. |
| `ComparisonOperator` | [ServiceLevelIndicatorComparisonOperator](shapes-1.md#servicelevelindicatorcomparisonoperator) | no |  | The arithmetic operation to use when comparing the specified metric to the threshold. This parameter is required if this SLO is tracking the `Latency` metric. |

### RequestBasedServiceLevelIndicatorMetric

- Kind: structure
- This structure contains the information about the metric that is used for a request-based SLO.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyAttributes` | map<string, string> | no | length 1..4 | This is a string-to-string map that contains information about the type of object that this SLO is related to. It can include the following fields.<br>- `Type` designates the type of object that this SLO is related to.<br>- `ResourceType` specifies the type of the resource. This field is used only when the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Name` specifies the name of the object. This is used only if the value of the `Type` field is `Service`, `RemoteService`, or `AWS::Service`.<br>- `Identifier` identifies the resource objects of this resource. This is used only if the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Environment` specifies the location where this object is hosted, or what it belongs to. |
| `OperationName` | string | no | length 1..255 | If the SLO monitors a specific operation of the service, this field displays that operation name. |
| `MetricType` | [ServiceLevelIndicatorMetricType](shapes-1.md#servicelevelindicatormetrictype) | no |  | If the SLO monitors either the `LATENCY` or `AVAILABILITY` metric that Application Signals collects, this field displays which of those metrics is used. |
| `TotalRequestCountMetric` | list<[MetricDataQuery](shapes-1.md#metricdataquery)> | yes |  | This structure defines the metric that is used as the "total requests" number for a request-based SLO. The number observed for this metric is divided by the number of "good requests" or "bad requests" that is observed for the metric defined in `MonitoredRequestCountMetric`. |
| `MonitoredRequestCountMetric` | [MonitoredRequestCountMetricDataQueries](shapes-1.md#monitoredrequestcountmetricdataqueries) | yes |  | This structure defines the metric that is used as the "good request" or "bad request" value for a request-based SLO. This value observed for the metric defined in `TotalRequestCountMetric` is divided by the number found for `MonitoredRequestCountMetric` to determine the percentage of successful requests that this SLO tracks. |
| `DependencyConfig` | [DependencyConfig](shapes-1.md#dependencyconfig) | no |  | Identifies the dependency using the `DependencyKeyAttributes` and `DependencyOperationName`. |
| `MetricSource` | [MetricSource](shapes-1.md#metricsource) | no |  | Identifies the metric source for SLOs on resources other than Application Signals services. |
| `CompositeSliConfig` | [CompositeSliConfig](shapes-1.md#compositesliconfig) | no |  | The composite SLI configuration for service-level SLOs that monitor multiple operations of a service. |

### RequestBasedServiceLevelIndicatorMetricConfig

- Kind: structure
- Use this structure to specify the information for the metric that a period-based SLO will monitor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyAttributes` | map<string, string> | no | length 1..4 | If this SLO is related to a metric collected by Application Signals, you must use this field to specify which service the SLO metric is related to. To do so, you must specify at least the `Type`, `Name`, and `Environment` attributes.<br>This is a string-to-string map. It can include the following fields.<br>- `Type` designates the type of object this is.<br>- `ResourceType` specifies the type of the resource. This field is used only when the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Name` specifies the name of the object. This is used only if the value of the `Type` field is `Service`, `RemoteService`, or `AWS::Service`.<br>- `Identifier` identifies the resource objects of this resource. This is used only if the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Environment` specifies the location where this object is hosted, or what it belongs to. |
| `OperationName` | string | no | length 1..255 | If the SLO is to monitor a specific operation of the service, use this field to specify the name of that operation. |
| `MetricType` | [ServiceLevelIndicatorMetricType](shapes-1.md#servicelevelindicatormetrictype) | no |  | If the SLO is to monitor either the `LATENCY` or `AVAILABILITY` metric that Application Signals collects, use this field to specify which of those metrics is used. |
| `TotalRequestCountMetric` | list<[MetricDataQuery](shapes-1.md#metricdataquery)> | no |  | Use this structure to define the metric that you want to use as the "total requests" number for a request-based SLO. This result will be divided by the "good request" or "bad request" value defined in `MonitoredRequestCountMetric`. |
| `MonitoredRequestCountMetric` | [MonitoredRequestCountMetricDataQueries](shapes-1.md#monitoredrequestcountmetricdataqueries) | no |  | Use this structure to define the metric that you want to use as the "good request" or "bad request" value for a request-based SLO. This value observed for the metric defined in `TotalRequestCountMetric` will be divided by the number found for `MonitoredRequestCountMetric` to determine the percentage of successful requests that this SLO tracks. |
| `DependencyConfig` | [DependencyConfig](shapes-1.md#dependencyconfig) | no |  | Identifies the dependency using the `DependencyKeyAttributes` and `DependencyOperationName`. |
| `MetricSource` | [MetricSource](shapes-1.md#metricsource) | no |  | Identifies the metric source for SLOs on resources other than Application Signals services. |
| `MetricName` | string | no | length 1..255 | The name of the metric for SLOs on resources other than Application Signals services. |
| `CompositeSliConfig` | [CompositeSliConfig](shapes-1.md#compositesliconfig) | no |  | The composite SLI configuration for service-level SLOs that monitor multiple operations of a service. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- Resource not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | string | yes |  | The resource type is not valid. |
| `ResourceId` | string | yes |  | Can't find the resource id. |
| `Message` | string | yes |  |  |

### RollingInterval

- Kind: structure
- If the interval for this SLO is a rolling interval, this structure contains the interval specifications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DurationUnit` | [DurationUnit](shapes-1.md#durationunit) | yes |  | Specifies the rolling interval unit. |
| `Duration` | integer | yes | range 1.. | Specifies the duration of each rolling interval. For example, if `Duration` is `7` and `DurationUnit` is `DAY`, each rolling interval is seven days. |

### SelectionConfig

- Kind: structure
- Defines how operations are selected for a service-level SLO.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [SelectionType](shapes-1.md#selectiontype) | yes |  |  |
| `Pattern` | string | no | pattern `^.+$` | A prefix string or regular expression that specifies which operations to include in a service-level SLO. When `SelectionType` is `PREFIX`, this value is a prefix string that matches the beginning of operation names. When `SelectionType` is `REGEX`, this value is a regular expression that matches operation names. |

### SelectionType

- Kind: enum
- The strategy for selecting operations to include in a service-level SLO.<br>- `EXPLICIT` — You provide a specific list of operations in the `Components` field of `CompositeSliConfig`.<br>- `PREFIX` — You provide a prefix string in the `Pattern` field of `SelectionConfig`, and all operations whose names start with the prefix are included.<br>- `REGEX` — You provide a regular expression in the `Pattern` field of `SelectionConfig`, and all operations whose names match the pattern are included.

| Value | Description |
|---|---|
| `EXPLICIT` |  |
| `PREFIX` |  |
| `REGEX` |  |

### Service

- Kind: structure
- This structure contains information about one of your services that was discovered by Application Signals.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyAttributes` | map<string, string> | yes | length 1..4 | This is a string-to-string map. It can include the following fields.<br>- `Type` designates the type of object this is.<br>- `ResourceType` specifies the type of the resource. This field is used only when the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Name` specifies the name of the object. This is used only if the value of the `Type` field is `Service`, `RemoteService`, or `AWS::Service`.<br>- `Identifier` identifies the resource objects of this resource. This is used only if the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Environment` specifies the location where this object is hosted, or what it belongs to. |
| `AttributeMaps` | list<map<string, string>> | no |  | This structure contains one or more string-to-string maps that help identify this service. It can include platform attributes, application attributes, and telemetry attributes.<br>Platform attributes contain information the service's platform.<br>- `PlatformType` defines the hosted-in platform.<br>- `EKS.Cluster` is the name of the Amazon EKS cluster.<br>- `K8s.Cluster` is the name of the self-hosted Kubernetes cluster.<br>- `K8s.Namespace` is the name of the Kubernetes namespace in either Amazon EKS or Kubernetes clusters.<br>- `K8s.Workload` is the name of the Kubernetes workload in either Amazon EKS or Kubernetes clusters.<br>- `K8s.Node` is the name of the Kubernetes node in either Amazon EKS or Kubernetes clusters.<br>- `K8s.Pod` is the name of the Kubernetes pod in either Amazon EKS or Kubernetes clusters.<br>- `EC2.AutoScalingGroup` is the name of the Amazon EC2 Auto Scaling group.<br>- `EC2.InstanceId` is the ID of the Amazon EC2 instance.<br>- `Host` is the name of the host, for all platform types.<br>Application attributes contain information about the application.<br>- `AWS.Application` is the application's name in Amazon Web Services Service Catalog AppRegistry.<br>- `AWS.Application.ARN` is the application's ARN in Amazon Web Services Service Catalog AppRegistry.<br>Telemetry attributes contain telemetry information.<br>- `Telemetry.SDK` is the fingerprint of the OpenTelemetry SDK version for instrumented services.<br>- `Telemetry.Agent` is the fingerprint of the agent used to collect and send telemetry data.<br>- `Telemetry.Source` Specifies the point of application where the telemetry was collected or specifies what was used for the source of telemetry data. |
| `ServiceGroups` | list<[ServiceGroup](shapes-1.md#servicegroup)> | no |  | An array of service groups that this service belongs to, based on the configured grouping attributes. |
| `MetricReferences` | list<[MetricReference](shapes-1.md#metricreference)> | yes |  | An array of structures that each contain information about one metric associated with this service. |
| `LogGroupReferences` | list<map<string, string>> | no |  | An array of string-to-string maps that each contain information about one log group associated with this service. Each string-to-string map includes the following fields:<br>- `"Type": "AWS::Resource"`<br>- `"ResourceType": "AWS::Logs::LogGroup"`<br>- `"Identifier": "name-of-log-group"` |

### ServiceDependency

- Kind: structure
- This structure contains information about one dependency of this service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OperationName` | string | yes | length 1..255 | The name of the operation in this service that calls the dependency. |
| `DependencyKeyAttributes` | map<string, string> | yes | length 1..4 | This is a string-to-string map. It can include the following fields.<br>- `Type` designates the type of object this is.<br>- `ResourceType` specifies the type of the resource. This field is used only when the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Name` specifies the name of the object. This is used only if the value of the `Type` field is `Service`, `RemoteService`, or `AWS::Service`.<br>- `Identifier` identifies the resource objects of this resource. This is used only if the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Environment` specifies the location where this object is hosted, or what it belongs to. |
| `DependencyOperationName` | string | yes | length 1..255 | The name of the called operation in the dependency. |
| `MetricReferences` | list<[MetricReference](shapes-1.md#metricreference)> | yes |  | An array of structures that each contain information about one metric associated with this service dependency that was discovered by Application Signals. |

### ServiceDependent

- Kind: structure
- This structure contains information about a service dependent that was discovered by Application Signals. A dependent is an entity that invoked the specified service during the provided time range. Dependents include other services, CloudWatch Synthetics canaries, and clients that are instrumented with CloudWatch RUM app monitors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OperationName` | string | no | length 1..255 | If the invoked entity is an operation on an entity, the name of that dependent operation is displayed here. |
| `DependentKeyAttributes` | map<string, string> | yes | length 1..4 | This is a string-to-string map. It can include the following fields.<br>- `Type` designates the type of object this is.<br>- `ResourceType` specifies the type of the resource. This field is used only when the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Name` specifies the name of the object. This is used only if the value of the `Type` field is `Service`, `RemoteService`, or `AWS::Service`.<br>- `Identifier` identifies the resource objects of this resource. This is used only if the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Environment` specifies the location where this object is hosted, or what it belongs to. |
| `DependentOperationName` | string | no | length 1..255 | If the dependent invoker was a service that invoked it from an operation, the name of that dependent operation is displayed here. |
| `MetricReferences` | list<[MetricReference](shapes-1.md#metricreference)> | yes |  | An array of structures that each contain information about one metric associated with this service dependent that was discovered by Application Signals. |

### ServiceEntity

- Kind: structure
- A structure that contains identifying information for a service entity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The type of the service entity. |
| `Name` | string | no |  | The name of the service. |
| `Environment` | string | no |  | The environment where the service is deployed. |
| `AwsAccountId` | string | no |  | The Amazon Web Services account ID where the service is located. Provide this value only for cross-account access. |

### ServiceGroup

- Kind: structure
- A structure that represents a logical grouping of services based on shared attributes such as business unit, environment, or entry point.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupName` | string | yes | length 1..255 | The name of the grouping attribute, such as `BusinessUnit` or `Environment`. |
| `GroupValue` | string | yes | length 1..255 | The value of the grouping attribute for this service, such as `Payments` or `Production`. |
| `GroupSource` | string | yes | length 1..255 | The source of the grouping attribute, such as `TAG`, `OTEL`, or `DEFAULT`. |
| `GroupIdentifier` | string | yes | length 1..1024 | A unique identifier for this grouping attribute value, used for filtering and API operations. |

### ServiceLevelIndicator

- Kind: structure
- This structure contains information about the performance metric that a period-based SLO monitors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SliMetric` | [ServiceLevelIndicatorMetric](shapes-1.md#servicelevelindicatormetric) | yes |  | A structure that contains information about the metric that the SLO monitors. |
| `MetricThreshold` | double | yes |  | The value that the SLI metric is compared to. |
| `ComparisonOperator` | [ServiceLevelIndicatorComparisonOperator](shapes-1.md#servicelevelindicatorcomparisonoperator) | yes |  | The arithmetic operation used when comparing the specified metric to the threshold. |

### ServiceLevelIndicatorComparisonOperator

- Kind: enum

| Value | Description |
|---|---|
| `GreaterThanOrEqualTo` |  |
| `GreaterThan` |  |
| `LessThan` |  |
| `LessThanOrEqualTo` |  |

### ServiceLevelIndicatorConfig

- Kind: structure
- This structure specifies the information about the service and the performance metric that a period-based SLO is to monitor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SliMetricConfig` | [ServiceLevelIndicatorMetricConfig](shapes-1.md#servicelevelindicatormetricconfig) | yes |  | Use this structure to specify the metric to be used for the SLO. |
| `MetricThreshold` | double | no | model default `0` | This parameter is used only when a request-based SLO tracks the `Latency` metric. Specify the threshold value that the observed `Latency` metric values are to be compared to.<br>This is not required if `CreateRecommendedSlo` is set to `true`. |
| `ComparisonOperator` | [ServiceLevelIndicatorComparisonOperator](shapes-1.md#servicelevelindicatorcomparisonoperator) | no | model default `"LessThan"` | The arithmetic operation to use when comparing the specified metric to the threshold.<br>This is not required if `CreateRecommendedSlo` is set to `true`. |

### ServiceLevelIndicatorMetric

- Kind: structure
- This structure contains the information about the metric that is used for a period-based SLO.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyAttributes` | map<string, string> | no | length 1..4 | This is a string-to-string map that contains information about the type of object that this SLO is related to. It can include the following fields.<br>- `Type` designates the type of object that this SLO is related to.<br>- `ResourceType` specifies the type of the resource. This field is used only when the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Name` specifies the name of the object. This is used only if the value of the `Type` field is `Service`, `RemoteService`, or `AWS::Service`.<br>- `Identifier` identifies the resource objects of this resource. This is used only if the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Environment` specifies the location where this object is hosted, or what it belongs to. |
| `OperationName` | string | no | length 1..255 | If the SLO monitors a specific operation of the service, this field displays that operation name. |
| `MetricType` | [ServiceLevelIndicatorMetricType](shapes-1.md#servicelevelindicatormetrictype) | no |  | If the SLO monitors either the `LATENCY` or `AVAILABILITY` metric that Application Signals collects, this field displays which of those metrics is used. |
| `MetricDataQueries` | list<[MetricDataQuery](shapes-1.md#metricdataquery)> | yes |  | If this SLO monitors a CloudWatch metric or the result of a CloudWatch metric math expression, this structure includes the information about that metric or expression. |
| `DependencyConfig` | [DependencyConfig](shapes-1.md#dependencyconfig) | no |  | Identifies the dependency using the `DependencyKeyAttributes` and `DependencyOperationName`. |
| `MetricSource` | [MetricSource](shapes-1.md#metricsource) | no |  | Identifies the metric source for SLOs on resources other than Application Signals services. |
| `CompositeSliConfig` | [CompositeSliConfig](shapes-1.md#compositesliconfig) | no |  | The composite SLI configuration for service-level SLOs that monitor multiple operations of a service. |

### ServiceLevelIndicatorMetricConfig

- Kind: structure
- Use this structure to specify the information for the metric that a period-based SLO will monitor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyAttributes` | map<string, string> | no | length 1..4 | If this SLO is related to a metric collected by Application Signals, you must use this field to specify which service the SLO metric is related to. To do so, you must specify at least the `Type`, `Name`, and `Environment` attributes.<br>This is a string-to-string map. It can include the following fields.<br>- `Type` designates the type of object this is.<br>- `ResourceType` specifies the type of the resource. This field is used only when the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Name` specifies the name of the object. This is used only if the value of the `Type` field is `Service`, `RemoteService`, or `AWS::Service`.<br>- `Identifier` identifies the resource objects of this resource. This is used only if the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Environment` specifies the location where this object is hosted, or what it belongs to. |
| `OperationName` | string | no | length 1..255 | If the SLO is to monitor a specific operation of the service, use this field to specify the name of that operation. |
| `MetricType` | [ServiceLevelIndicatorMetricType](shapes-1.md#servicelevelindicatormetrictype) | no |  | If the SLO is to monitor either the `LATENCY` or `AVAILABILITY` metric that Application Signals collects, use this field to specify which of those metrics is used. |
| `MetricName` | string | no | length 1..255 | The name of the CloudWatch metric to use for the SLO, when using a custom metric rather than Application Signals standard metrics. |
| `Statistic` | string | no | length 1..20; pattern `^[a-zA-Z0-9.]+$` | The statistic to use for comparison to the threshold. It can be any CloudWatch statistic or extended statistic. For more information about statistics, see [CloudWatch statistics definitions](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Statistics-definitions.html). |
| `PeriodSeconds` | integer | no | range 60..900 | The number of seconds to use as the period for SLO evaluation. Your application's performance is compared to the SLI during each period. For each period, the application is determined to have either achieved or not achieved the necessary performance. |
| `MetricSource` | [MetricSource](shapes-1.md#metricsource) | no |  | Identifies the metric source for SLOs on resources other than Application Signals services. |
| `MetricDataQueries` | list<[MetricDataQuery](shapes-1.md#metricdataquery)> | no |  | If this SLO monitors a CloudWatch metric or the result of a CloudWatch metric math expression, use this structure to specify that metric or expression. |
| `DependencyConfig` | [DependencyConfig](shapes-1.md#dependencyconfig) | no |  | Identifies the dependency using the `DependencyKeyAttributes` and `DependencyOperationName`. |
| `CompositeSliConfig` | [CompositeSliConfig](shapes-1.md#compositesliconfig) | no |  | The composite SLI configuration for service-level SLOs that monitor multiple operations of a service. |

### ServiceLevelIndicatorMetricType

- Kind: enum

| Value | Description |
|---|---|
| `LATENCY` |  |
| `AVAILABILITY` |  |

### ServiceLevelObjective

- Kind: structure
- A structure containing information about one service level objective (SLO) that has been created in Application Signals. Creating SLOs can help you ensure your services are performing to the level that you expect. SLOs help you set and track a specific target level for the reliability and availability of your applications and services. Each SLO uses a service level indicator (SLI), which is a key performance metric, to calculate how much underperformance can be tolerated before the goal that you set for the SLO is not achieved.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-us-gov):application-signals:[^:]*:[^:]*:slo/[0-9A-Za-z][-._0-9A-Za-z ]{0,126}[0-9A-Za-z]$` | The ARN of this SLO. |
| `Name` | string | yes | pattern `^[0-9A-Za-z][-._0-9A-Za-z ]{0,126}[0-9A-Za-z]$` | The name of this SLO. |
| `Description` | string | no | length 1..1024 | The description that you created for this SLO. |
| `CreatedTime` | timestamp | yes |  | The date and time that this SLO was created. When used in a raw HTTP Query API, it is formatted as `yyyy-MM-dd'T'HH:mm:ss`. For example, `2019-07-01T23:59:59`. |
| `LastUpdatedTime` | timestamp | yes |  | The time that this SLO was most recently updated. When used in a raw HTTP Query API, it is formatted as `yyyy-MM-dd'T'HH:mm:ss`. For example, `2019-07-01T23:59:59`. |
| `Sli` | [ServiceLevelIndicator](shapes-1.md#servicelevelindicator) | no |  | A structure containing information about the performance metric that this SLO monitors, if this is a period-based SLO. |
| `RequestBasedSli` | [RequestBasedServiceLevelIndicator](shapes-1.md#requestbasedservicelevelindicator) | no |  | A structure containing information about the performance metric that this SLO monitors, if this is a request-based SLO. |
| `EvaluationType` | [EvaluationType](shapes-1.md#evaluationtype) | no |  | Displays whether this is a period-based SLO or a request-based SLO. |
| `Goal` | [Goal](shapes-1.md#goal) | yes |  |  |
| `BurnRateConfigurations` | list<[BurnRateConfiguration](shapes-1.md#burnrateconfiguration)> | no | length ..10 | Each object in this array defines the length of the look-back window used to calculate one burn rate metric for this SLO. The burn rate measures how fast the service is consuming the error budget, relative to the attainment goal of the SLO. |
| `MetricSourceType` | [MetricSourceType](shapes-1.md#metricsourcetype) | no |  | Displays the SLI metric source type for this SLO. Supported types are:<br>- Service operation<br>- Service dependency<br>- Service<br>- CloudWatch metric<br>- AppMonitor<br>- Canary |
| `AutoInvestigationEnabled` | boolean | no |  | Indicates whether DevOps Agent will automatically investigate this SLO when it is breached |

### ServiceLevelObjectiveBudgetReport

- Kind: structure
- A structure containing an SLO budget report that you have requested.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-us-gov):application-signals:[^:]*:[^:]*:slo/[0-9A-Za-z][-._0-9A-Za-z ]{0,126}[0-9A-Za-z]$` | The ARN of the SLO that this report is for. |
| `Name` | string | yes | pattern `^[0-9A-Za-z][-._0-9A-Za-z ]{0,126}[0-9A-Za-z]$` | The name of the SLO that this report is for. |
| `EvaluationType` | [EvaluationType](shapes-1.md#evaluationtype) | no |  | Displays whether this budget report is for a period-based SLO or a request-based SLO. |
| `BudgetStatus` | [ServiceLevelObjectiveBudgetStatus](shapes-1.md#servicelevelobjectivebudgetstatus) | yes |  | The status of this SLO, as it relates to the error budget for the entire time interval.<br>- `OK` means that the SLO had remaining budget above the warning threshold, as of the time that you specified in `TimeStamp`.<br>- `WARNING` means that the SLO's remaining budget was below the warning threshold, as of the time that you specified in `TimeStamp`.<br>- `BREACHED` means that the SLO's budget was exhausted, as of the time that you specified in `TimeStamp`.<br>- `INSUFFICIENT_DATA` means that the specified start and end times were before the SLO was created, or that attainment data is missing. |
| `Attainment` | double | no |  | A number between 0 and 100 that represents the success percentage of your application compared to the goal set by the SLO.<br>If this is a period-based SLO, the number is the percentage of time periods that the service has attained the SLO's attainment goal, as of the time of the request.<br>If this is a request-based SLO, the number is the number of successful requests divided by the number of total requests, multiplied by 100, during the time range that you specified in your request. |
| `TotalBudgetSeconds` | integer | no |  | The total number of seconds in the error budget for the interval. This field is included only if the SLO is a period-based SLO. |
| `BudgetSecondsRemaining` | integer | no |  | The budget amount remaining before the SLO status becomes `BREACHING`, at the time specified in the `Timestemp` parameter of the request. If this value is negative, then the SLO is already in `BREACHING` status.<br>This field is included only if the SLO is a period-based SLO. |
| `TotalBudgetRequests` | integer | no |  | This field is displayed only for request-based SLOs. It displays the total number of failed requests that can be tolerated during the time range between the start of the interval and the time stamp supplied in the budget report request. It is based on the total number of requests that occurred, and the percentage specified in the attainment goal. If the number of failed requests matches this number or is higher, then this SLO is currently breaching.<br>This number can go up and down between reports with different time stamps, based on both how many total requests occur. |
| `BudgetRequestsRemaining` | integer | no |  | This field is displayed only for request-based SLOs. It displays the number of failed requests that can be tolerated before any more successful requests occur, and still have the application meet its SLO goal.<br>This number can go up and down between different reports, based on both how many successful requests and how many failed requests occur in that time. |
| `Sli` | [ServiceLevelIndicator](shapes-1.md#servicelevelindicator) | no |  | A structure that contains information about the performance metric that this SLO monitors. |
| `RequestBasedSli` | [RequestBasedServiceLevelIndicator](shapes-1.md#requestbasedservicelevelindicator) | no |  |  |
| `Goal` | [Goal](shapes-1.md#goal) | no |  |  |

### ServiceLevelObjectiveBudgetReportError

- Kind: structure
- A structure containing information about one error that occurred during a [BatchGetServiceLevelObjectiveBudgetReport](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_BatchGetServiceLevelObjectiveBudgetReport.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^[0-9A-Za-z][-._0-9A-Za-z ]{0,126}[0-9A-Za-z]$` | The name of the SLO that this error is related to. |
| `Arn` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-us-gov):application-signals:[^:]*:[^:]*:slo/[0-9A-Za-z][-._0-9A-Za-z ]{0,126}[0-9A-Za-z]$` | The ARN of the SLO that this error is related to. |
| `ErrorCode` | string | yes |  | The error code for this error. |
| `ErrorMessage` | string | yes |  | The message for this error. |

### ServiceLevelObjectiveBudgetStatus

- Kind: enum

| Value | Description |
|---|---|
| `OK` |  |
| `WARNING` |  |
| `BREACHED` |  |
| `INSUFFICIENT_DATA` |  |

### ServiceLevelObjectiveEntity

- Kind: structure
- A structure that contains identifying information for a service level objective entity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SloName` | string | no |  | The name of the service level objective. |
| `SloArn` | string | no |  | The ARN of the service level objective. The SLO must be provided with ARN for cross-account access. |

### ServiceLevelObjectiveSummary

- Kind: structure
- A structure that contains information about one service level objective (SLO) created in Application Signals.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..2048; pattern `^arn:(aws\|aws-us-gov):application-signals:[^:]*:[^:]*:slo/[0-9A-Za-z][-._0-9A-Za-z ]{0,126}[0-9A-Za-z]$` | The ARN of this service level objective. |
| `Name` | string | yes | pattern `^[0-9A-Za-z][-._0-9A-Za-z ]{0,126}[0-9A-Za-z]$` | The name of the service level objective. |
| `KeyAttributes` | map<string, string> | no | length 1..4 | This is a string-to-string map. It can include the following fields.<br>- `Type` designates the type of object this service level objective is for.<br>- `ResourceType` specifies the type of the resource. This field is used only when the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Name` specifies the name of the object. This is used only if the value of the `Type` field is `Service`, `RemoteService`, or `AWS::Service`.<br>- `Identifier` identifies the resource objects of this resource. This is used only if the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Environment` specifies the location where this object is hosted, or what it belongs to. |
| `OperationName` | string | no | length 1..255 | If this service level objective is specific to a single operation, this field displays the name of that operation. |
| `DependencyConfig` | [DependencyConfig](shapes-1.md#dependencyconfig) | no |  | Identifies the dependency using the `DependencyKeyAttributes` and `DependencyOperationName`. |
| `CreatedTime` | timestamp | no |  | The date and time that this service level objective was created. It is expressed as the number of milliseconds since Jan 1, 1970 00:00:00 UTC. |
| `EvaluationType` | [EvaluationType](shapes-1.md#evaluationtype) | no |  | Displays whether this is a period-based SLO or a request-based SLO. |
| `MetricSourceType` | [MetricSourceType](shapes-1.md#metricsourcetype) | no |  | Displays the SLI metric source type for this SLO. Supported types are:<br>- Service operation<br>- Service dependency<br>- Service<br>- CloudWatch metric<br>- AppMonitor<br>- Canary |
| `MetricSource` | [MetricSource](shapes-1.md#metricsource) | no |  | Identifies the metric source for SLOs on resources other than Application Signals services. |
| `CompositeSliConfig` | [CompositeSliConfig](shapes-1.md#compositesliconfig) | no |  | The composite SLI configuration for service-level SLOs that monitor multiple operations of a service. |

### ServiceOperation

- Kind: structure
- This structure contains information about an operation discovered by Application Signals. An operation is a specific function performed by a service that was discovered by Application Signals, and is often an API that is called by an upstream dependent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255 | The name of the operation, discovered by Application Signals. |
| `MetricReferences` | list<[MetricReference](shapes-1.md#metricreference)> | yes |  | An array of structures that each contain information about one metric associated with this service operation that was discovered by Application Signals. |

### ServiceOperationEntity

- Kind: structure
- A structure that contains identifying information for a service operation entity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Service` | [ServiceEntity](shapes-1.md#serviceentity) | no |  | The service entity that contains this operation. |
| `Operation` | string | no |  | The name of the operation. |
| `MetricType` | string | no |  | The type of metric associated with this service operation. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- This request exceeds a service quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### ServiceState

- Kind: structure
- A structure that contains information about the current state of a service, including its latest change events such as deployments and other state-changing activities.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeFilters` | list<[AttributeFilter](shapes-1.md#attributefilter)> | no | length ..20 | The attribute filters that were applied when retrieving this service state information. |
| `Service` | map<string, string> | yes | length 1..4 | The key attributes that identify this service, including Type, Name, and Environment information. |
| `LatestChangeEvents` | list<[ChangeEvent](shapes-1.md#changeevent)> | yes | length 1..1 | An array containing the most recent change events for this service, such as deployments, with information about when they occurred and who initiated them. |

### ServiceSummary

- Kind: structure
- This structure contains information about one of your services that was discovered by Application Signals

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyAttributes` | map<string, string> | yes | length 1..4 | This is a string-to-string map that help identify the objects discovered by Application Signals. It can include the following fields.<br>- `Type` designates the type of object this is.<br>- `ResourceType` specifies the type of the resource. This field is used only when the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Name` specifies the name of the object. This is used only if the value of the `Type` field is `Service`, `RemoteService`, or `AWS::Service`.<br>- `Identifier` identifies the resource objects of this resource. This is used only if the value of the `Type` field is `Resource` or `AWS::Resource`.<br>- `Environment` specifies the location where this object is hosted, or what it belongs to. |
| `AttributeMaps` | list<map<string, string>> | no |  | This structure contains one or more string-to-string maps that help identify this service. It can include platform attributes, application attributes, and telemetry attributes.<br>Platform attributes contain information the service's platform.<br>- `PlatformType` defines the hosted-in platform.<br>- `EKS.Cluster` is the name of the Amazon EKS cluster.<br>- `K8s.Cluster` is the name of the self-hosted Kubernetes cluster.<br>- `K8s.Namespace` is the name of the Kubernetes namespace in either Amazon EKS or Kubernetes clusters.<br>- `K8s.Workload` is the name of the Kubernetes workload in either Amazon EKS or Kubernetes clusters.<br>- `K8s.Node` is the name of the Kubernetes node in either Amazon EKS or Kubernetes clusters.<br>- `K8s.Pod` is the name of the Kubernetes pod in either Amazon EKS or Kubernetes clusters.<br>- `EC2.AutoScalingGroup` is the name of the Amazon EC2 Auto Scaling group.<br>- `EC2.InstanceId` is the ID of the Amazon EC2 instance.<br>- `Host` is the name of the host, for all platform types.<br>Application attributes contain information about the application.<br>- `AWS.Application` is the application's name in Amazon Web Services Service Catalog AppRegistry.<br>- `AWS.Application.ARN` is the application's ARN in Amazon Web Services Service Catalog AppRegistry.<br>Telemetry attributes contain telemetry information.<br>- `Telemetry.SDK` is the fingerprint of the OpenTelemetry SDK version for instrumented services.<br>- `Telemetry.Agent` is the fingerprint of the agent used to collect and send telemetry data.<br>- `Telemetry.Source` Specifies the point of application where the telemetry was collected or specifies what was used for the source of telemetry data. |
| `MetricReferences` | list<[MetricReference](shapes-1.md#metricreference)> | yes |  | An array of structures that each contain information about one metric associated with this service. |
| `ServiceGroups` | list<[ServiceGroup](shapes-1.md#servicegroup)> | no |  | An array of service groups that this service belongs to, based on the configured grouping attributes. |

### Severity

- Kind: enum

| Value | Description |
|---|---|
| `CRITICAL` |  |
| `HIGH` |  |
| `MEDIUM` |  |
| `LOW` |  |
| `NONE` |  |

### StandardUnit

- Kind: enum

| Value | Description |
|---|---|
| `Microseconds` |  |
| `Milliseconds` |  |
| `Seconds` |  |
| `Bytes` |  |
| `Kilobytes` |  |
| `Megabytes` |  |
| `Gigabytes` |  |
| `Terabytes` |  |
| `Bits` |  |
| `Kilobits` |  |
| `Megabits` |  |
| `Gigabits` |  |
| `Terabits` |  |
| `Percent` |  |
| `Count` |  |
| `Bytes/Second` |  |
| `Kilobytes/Second` |  |
| `Megabytes/Second` |  |
| `Gigabytes/Second` |  |
| `Terabytes/Second` |  |
| `Bits/Second` |  |
| `Kilobits/Second` |  |
| `Megabits/Second` |  |
| `Gigabits/Second` |  |
| `Terabits/Second` |  |
| `Count/Second` |  |
| `None` |  |

### Tag

- Kind: structure
- A key-value pair associated with a resource. Tags can help you organize and categorize your resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | A string that you can use to assign a value. The combination of tag keys and values can help you organize and categorize your resources. |
| `Value` | string | yes | length 0..256 | The value for the specified tag key. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was throttled because of quota limits.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### UnprocessedStatusEvent

- Kind: structure
- A status event that could not be processed by the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstrumentationType` | [InstrumentationType](shapes-1.md#instrumentationtype) | yes |  | The type of instrumentation configuration for the unprocessed status event. |
| `SignalType` | [DynamicInstrumentationSignalType](shapes-1.md#dynamicinstrumentationsignaltype) | yes |  | The telemetry signal type for the unprocessed status event. |
| `LocationHash` | string | yes | length 16..16 | The stable hash of the instrumentation location for the unprocessed event. |
| `Status` | [InstrumentationConfigurationStatus](shapes-1.md#instrumentationconfigurationstatus) | yes |  | The status that failed to be processed. |
| `Time` | timestamp | yes |  | The timestamp of the status event that failed to be processed. |
| `FailedReason` | [UnprocessedStatusEventFailureReason](shapes-1.md#unprocessedstatuseventfailurereason) | yes |  | The reason why this status event could not be processed, such as throttling or validation errors. |

### UnprocessedStatusEventFailureReason

- Kind: enum
- The reason an instrumentation status event could not be processed.<br>- `THROTTLED` - The request exceeded allowed throughput.<br>- `INTERNAL_ERROR` - An internal server error occurred while processing the event.<br>- `VALIDATION_ERROR` - The event failed validation.

| Value | Description |
|---|---|
| `THROTTLED` |  |
| `INTERNAL_ERROR` |  |
| `VALIDATION_ERROR` |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The resource is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Window

- Kind: structure
- The object that defines the time length of an exclusion window.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DurationUnit` | [DurationUnit](shapes-1.md#durationunit) | yes |  | The unit of time for the exclusion window duration. Valid values: MINUTE, HOUR, DAY, MONTH. |
| `Duration` | integer | yes | range 1.. | The number of time units for the exclusion window length. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/application-signals/service/2024-04-15/application-signals-2024-04-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
