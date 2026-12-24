---
source: https://contactcenteraiplatform.googleapis.com/$discovery/rest?version=v1alpha1
---

# Contact Center AI Platform API message schemas (contactcenteraiplatform)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/contactcenteraiplatform/`.

### `AdminUser`

- Message storing info about the first admin user. Next ID: 3
- Version: v1alpha1

### `CancelOperationRequest`

- The request message for Operations.CancelOperation.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Component`

- Defines a logical CCAIP component that e.g. “EMAIL”, "CRM". For more information see (internal link). Each logical component is associated with a list of service attachments.
- Version: v1alpha1

### `ContactCenter`

- Message describing ContactCenter object
- Version: v1alpha1

### `ContactCenterQuota`

- Represents a quota for contact centers.
- Version: v1alpha1

### `Critical`

- Instances in this Channel will receive updates after all instances in `Normal` were updated. They also will only be updated outside of their peak hours.
- Version: v1alpha1

### `Date`

- Represents a whole or partial calendar date, such as a birthday. The time of day and time zone are either specified elsewhere or are insignificant. The date is relative to the Gregorian Calendar. This can represent one of the following: \* A full date, with non-zero year, month, and day values. \* A month and day, with a zero year (for example, an anniversary). \* A year on its own, with a zero month and a zero day. \* A year and month, with a zero day (for example, a credit card expiration date). Related types: \* google.type.TimeOfDay \* google.type.DateTime \* google.protobuf.Timestamp
- Version: v1alpha1

### `DateList`

- List of dates.
- Version: v1alpha1

### `DateTime`

- Represents civil time (or occasionally physical time). This type can represent a civil time in one of a few possible ways: \* When utc_offset is set and time_zone is unset: a civil time on a calendar day with a particular offset from UTC. \* When time_zone is set and utc_offset is unset: a civil time on a calendar day in a particular time zone. \* When neither time_zone nor utc_offset is set: a civil time on a calendar day in local time. The date is relative to the Proleptic Gregorian Calendar. If year, month, or day are 0, the DateTime is considered not to have a specific year, month, or day respectively. This type may also be used to represent a physical time if all the date and time fields are set and either case of the `time_offset` oneof is set. Consider using `Timestamp` message for physical time instead. If your use case also would like to store the user's timezone, that can be done in another field. This type is more flexible than some applications may want. Make sure to document and validate your application's limitations.
- Version: v1alpha1

### `Early`

- First Channel to receive the updates. Meant to dev/test instances
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `EmployeeInfo`

- Information about a particular employee for planning purposes.
- Version: v1alpha1

### `Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `EventTemplate`

- Template specifying rules for generating a single event that occurs during a shift. An event may represent a meeting, break, lunch, etc.
- Version: v1alpha1

### `FeatureConfig`

- Version: v1alpha1

### `GenerateShiftsRequest`

- Request with constraints for generating shifts. The shifts generated must adhere to these constraints.
- Version: v1alpha1

### `GoogleCloudCommonOperationMetadata`

- Represents the metadata of the long-running operation.
- Version: v1alpha1

### `InstanceConfig`

- Message storing the instance configuration.
- Version: v1alpha1

### `ListContactCentersResponse`

- Message for response to listing ContactCenters
- Version: v1alpha1

### `ListLocationsResponse`

- The response message for Locations.ListLocations.
- Version: v1alpha1

### `ListOperationsResponse`

- The response message for Operations.ListOperations.
- Version: v1alpha1

### `ListPhoneNumbersResponse`

- Response message for ListPhoneNumbers.
- Version: v1alpha1

### `Location`

- A resource that represents a Google Cloud location.
- Version: v1alpha1

### `Normal`

- Instances in this Channel will receive updates after all instances in `Early` were updated + 2 days.
- Version: v1alpha1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Operation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1alpha1

### `OperationMetadata`

- Represents the metadata of the long-running operation.
- Version: v1alpha1

### `PhoneNumber`

- Message describing a phone number allocated to a ContactCenter tenant.
- Version: v1alpha1

### `PlanningHorizon`

- Specifies the time interval during which the solver should generate shifts. The start time must be before the end time.
- Version: v1alpha1

### `PrivateAccess`

- Defines ingress and egress private traffic settings for CCAIP instances.
- Version: v1alpha1

### `PscSetting`

- Private service connect settings.
- Version: v1alpha1

### `Quota`

- Quota details.
- Version: v1alpha1

### `SAMLParams`

- Message storing SAML params to enable Google as IDP.
- Version: v1alpha1

### `ShiftTemplate`

- Template specifying rules for generating shifts. A shift is a unit of work that specifies a start time, end time, and may contain events (e.g. lunch, breaks etc.). Shifts will be assigned to specific dates in the response.
- Version: v1alpha1

### `SolverConfig`

- Specifies additional parameters for the solver generating shifts.
- Version: v1alpha1

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1alpha1

### `TimeOfDay`

- Represents a time of day. The date and time zone are either not significant or are specified elsewhere. An API may choose to allow leap seconds. Related types are google.type.Date and `google.protobuf.Timestamp`.
- Version: v1alpha1

### `TimeZone`

- Represents a time zone from the IANA Time Zone Database (https://www.iana.org/time-zones).
- Version: v1alpha1

### `URIs`

- Message storing the URIs of the ContactCenter.
- Version: v1alpha1

### `UnwantedEventInterval`

- Specifies a time interval during which the overlap with events (generated from event templates) should be minimal.
- Version: v1alpha1

### `WeeklySchedule`

- Message representing a weekly schedule.
- Version: v1alpha1

### `WorkforceDemand`

- Specifies the number of employees required to cover the demand in the given time interval. The length of the interval must be strictly positive.
- Version: v1alpha1

### `WorkforceDemandList`

- List of workforce demands.
- Version: v1alpha1

### Shape of `AdminUser`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "familyName": "string",
  "givenName": "string"
}
```

### Example `AdminUser` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "familyName": "",
  "givenName": ""
}
```

## Options / Props

### `AdminUser` fields

| Field | Type | Description |
|---|---|---|
| `familyName` | string | Optional. Last/family name of the first admin user. |
| `givenName` | string | Optional. First/given name of the first admin user. |

### `Component` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Name of the component. |
| `serviceAttachmentNames` | `array<string>` | Associated service attachments. The service attachment names that will be used for sending private traffic to the CCAIP tenant project. Example service attachment name: "projects/${TENANT_PROJECT_ID}/regions/${REGION}/serviceAttachments/ingress-default". |

### `ContactCenter` fields

| Field | Type | Description |
|---|---|---|
| `adminUser` | AdminUser | Optional. Info about the first admin user, such as given name and family name. |
| `advancedReportingEnabled` | boolean | Optional. Whether the advanced reporting feature is enabled. |
| `ccaipManagedUsers` | boolean | Optional. Whether to enable users to be created in the CCAIP-instance concurrently to having users in Cloud identity |
| `createTime` | string (google-datetime) | Output only. \[Output only\] Create time stamp |
| `critical` | Critical | Optional. Critical release channel. |
| `customerDomainPrefix` | string | Required. Immutable. At least 2 and max 16 char long, must conform to RFC 1035 (https://www.ietf.org/rfc/rfc1035.txt). |
| `deleteTime` | string (google-datetime) | Output only. Timestamp in UTC of when this resource was soft-deleted. |
| `displayName` | string | Required. A user friendly name for the ContactCenter. |
| `early` | Early | Optional. Early release channel. |
| `expireTime` | string (google-datetime) | Output only. Timestamp in UTC of when this resource is considered expired. |
| `featureConfig` | FeatureConfig | Optional. Feature configuration to populate the feature flags. |
| `instanceConfig` | InstanceConfig | The configuration of this instance, it is currently immutable once created. |
| `kmsKey` | string | Immutable. The KMS key name to encrypt the user input (`ContactCenter`). |
| `labels` | `map<string, string>` | Labels as key value pairs |
| `name` | string | name of resource |
| `normal` | Normal | Optional. Normal release channel. |
| `privateAccess` | PrivateAccess | Optional. VPC-SC related networking configuration. |
| `privateComponents` | `array<string>` | Output only. The Discovery text has an internal TODO about deprecating this field (see Notes). |
| `purgeTime` | string (google-datetime) | Output only. Timestamp in UTC of when this resource is going to be hard-deleted. |
| `releaseVersion` | string | Output only. UJET release version, unique for each new release. |
| `samlParams` | SAMLParams | Optional. Params that sets up Google as IdP. |
| `state` | string enum | Output only. The state of this contact center. Values: `STATE_UNSPECIFIED`, `STATE_DEPLOYING`, `STATE_DEPLOYED`, `STATE_TERMINATING`, `STATE_FAILED`, `STATE_TERMINATING_FAILED`, `STATE_TERMINATED`, `STATE_IN_GRACE_PERIOD`, `STATE_FAILING_OVER`, `STATE_DEGRADED`, `STATE_REPAIRING`, `STATE_EXPIRING`. |
| `updateTime` | string (google-datetime) | Output only. \[Output only\] Update time stamp |
| `uris` | URIs | Output only. URIs to access the deployed ContactCenters. |
| `userEmail` | string | Optional. Email address of the first admin user. |

### `ContactCenterQuota` fields

| Field | Type | Description |
|---|---|---|
| `contactCenterCountLimit` | integer (int32) | Deprecated: Use the Quota fields instead. Reflects the count limit of contact centers on a billing account. |
| `contactCenterCountSum` | integer (int32) | Deprecated: Use the Quota fields instead. Reflects the count sum of contact centers on a billing account. |
| `quotas` | `array<Quota>` | Quota details per contact center instance type. |

### `Critical` fields

| Field | Type | Description |
|---|---|---|
| `peakHours` | `array<WeeklySchedule>` | Required. Hours during which the instance should not be updated. |

### `Date` fields

| Field | Type | Description |
|---|---|---|
| `day` | integer (int32) | Day of a month. Must be from 1 to 31 and valid for the year and month, or 0 to specify a year by itself or a year and month where the day isn't significant. |
| `month` | integer (int32) | Month of a year. Must be from 1 to 12, or 0 to specify a year without a month and day. |
| `year` | integer (int32) | Year of the date. Must be from 1 to 9999, or 0 to specify a date without a year. |

### `DateList` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<Date>` | Optional. Values in the list. |

### `DateTime` fields

| Field | Type | Description |
|---|---|---|
| `day` | integer (int32) | Optional. Day of month. Must be from 1 to 31 and valid for the year and month, or 0 if specifying a datetime without a day. |
| `hours` | integer (int32) | Optional. Hours of day in 24 hour format. Should be from 0 to 23, defaults to 0 (midnight). An API may choose to allow the value "24:00:00" for scenarios like business closing time. |
| `minutes` | integer (int32) | Optional. Minutes of hour of day. Must be from 0 to 59, defaults to 0. |
| `month` | integer (int32) | Optional. Month of year. Must be from 1 to 12, or 0 if specifying a datetime without a month. |
| `nanos` | integer (int32) | Optional. Fractions of seconds in nanoseconds. Must be from 0 to 999,999,999, defaults to 0. |
| `seconds` | integer (int32) | Optional. Seconds of minutes of the time. Must normally be from 0 to 59, defaults to 0. An API may allow the value 60 if it allows leap-seconds. |
| `timeZone` | TimeZone | Time zone. |
| `utcOffset` | string (google-duration) | UTC offset. Must be whole seconds, between -18 hours and +18 hours. For example, a UTC offset of -4:00 would be represented as { seconds: -14400 } (in REST JSON, the string `"-14400s"`; see Notes). |
| `year` | integer (int32) | Optional. Year of date. Must be from 1 to 9999, or 0 if specifying a datetime without a year. |

### `EmployeeInfo` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Required. Unique ID of this employee. |
| `unwantedEventIntervals` | `array<UnwantedEventInterval>` | Optional. A list of unwanted event intervals for this employee. The start time of the interval must be in the planning horizon. |

### `EventTemplate` fields

| Field | Type | Description |
|---|---|---|
| `durationMinutes` | integer (int32) | Required. Fixed duration in minutes of this event. |
| `id` | string | Required. Unique ID of this template. |
| `maximumMinutesAfterShiftStart` | integer (int32) | Optional. Maximum number of minutes after the beginning of a shift that this event can start. |
| `minimumMinutesAfterShiftStart` | integer (int32) | Optional. Minimum number of minutes after the beginning of a shift that this event can start. |
| `startTimeIncrementMinutes` | integer (int32) | Required. The time increment (in minutes) used to generate the set of possible event start times between `minimum_minutes_after_shift_start` and `maximum_minutes_after_shift_start`. For example, if the minimum minutes after shift start are 30, maximum minutes after shift start are 45, and the start time increment is 5 minutes, the event can take place 30, 35, 40, or 45 minutes after the start of the shift. |

### `FeatureConfig` fields

| Field | Type | Description |
|---|---|---|
| `agentDesktopEnabled` | boolean | Optional. If true - enables the agent desktop feature. Default is false. |

### `GenerateShiftsRequest` fields

| Field | Type | Description |
|---|---|---|
| `employeeInfo` | `array<EmployeeInfo>` | Optional. Employee information that should be considered when generating shifts. |
| `planningHorizon` | PlanningHorizon | Required. The time interval (`startTime`, `endTime`) in which the solver should generate shifts, from the `PlanningHorizon` definition. The solver will generate the maximum number of shifts per shift template. See Notes for how this relates to `workforceDemands`. |
| `shiftTemplates` | `array<ShiftTemplate>` | Required. Set of shift templates specifying rules for generating shifts. A shift template can be used for generating multiple shifts. |
| `solverConfig` | SolverConfig | Required. Parameters for the solver. |
| `workforceDemands` | WorkforceDemandList | Required. All the workforce demands that the generated shifts need to cover. The planning horizon is defined between the earliest start time and the latest end time across all the entries. This field cannot be empty. |

### `GoogleCloudCommonOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `apiVersion` | string | Output only. API version used to start the operation. |
| `cancelRequested` | boolean | Output only. Identifies whether the user has requested cancellation of the operation. Operations that have been cancelled successfully have google.longrunning.Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `statusDetail` | string | Output only. Human-readable status of the operation, if any. |
| `target` | string | Output only. Server-defined resource path for the target of the operation. |
| `verb` | string | Output only. Name of the verb executed by the operation. |

### `InstanceConfig` fields

| Field | Type | Description |
|---|---|---|
| `instanceSize` | string enum | The instance size of this the instance configuration. Values: `INSTANCE_SIZE_UNSPECIFIED`, `STANDARD_SMALL`, `STANDARD_MEDIUM`, `STANDARD_LARGE`, `STANDARD_XLARGE`, `STANDARD_2XLARGE`, `STANDARD_3XLARGE`, `MULTIREGION_SMALL`, `MULTIREGION_MEDIUM`, `MULTIREGION_LARGE`, `MULTIREGION_XLARGE`, `MULTIREGION_2XLARGE`, `MULTIREGION_3XLARGE`, `DEV_SMALL`, `SANDBOX_SMALL`, `TRIAL_SMALL`, `TIME_LIMITED_TRIAL_SMALL`. |

### `ListContactCentersResponse` fields

| Field | Type | Description |
|---|---|---|
| `contactCenters` | `array<ContactCenter>` | The list of ContactCenter |
| `nextPageToken` | string | A token identifying a page of results the server should return. |
| `unreachable` | `array<string>` | Locations that could not be reached. |

### `ListLocationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `locations` | `array<Location>` | A list of locations that matches the specified filter in the request. |
| `nextPageToken` | string | The standard List next-page token. |

### `ListOperationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The standard List next-page token. |
| `operations` | `array<Operation>` | A list of operations that matches the specified filter in the request. |
| `unreachable` | `array<string>` | Unordered list. Unreachable resources. Populated when the request sets `ListOperationsRequest.return_partial_success` and reads across collections. The REST query parameter is `returnPartialSuccess` on `operations.list`; per its description, it is not supported by default and returns `UNIMPLEMENTED` unless the service documents support for it. For example, when attempting to list all resources across all supported locations. This example is common `google.longrunning` text; whether this API accepts `-` in place of a location is not confirmed. |

### `ListPhoneNumbersResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Token identifying the next page of results. |
| `phoneNumbers` | `array<PhoneNumber>` | The list of phone numbers allocated to the ContactCenter. |

### `Location` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The friendly name for this location, typically a nearby city name. For example, "Tokyo". |
| `labels` | `map<string, string>` | Cross-service attributes for the location. For example {"cloud.googleapis.com/region": "us-east1"} |
| `locationId` | string | The canonical id for this location. For example: `"us-east1"`. |
| `metadata` | `map<string, any>` | Service-specific metadata. For example the available capacity at the given location. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | Resource name for the location, which may vary between implementations. For example: `"projects/example-project/locations/us-east1"` |

### `Operation` fields

| Field | Type | Description |
|---|---|---|
| `done` | boolean | If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available. |
| `error` | Status | The error result of the operation in case of failure or cancellation. |
| `metadata` | `map<string, any>` | Service-specific metadata associated with the operation. It typically contains progress information and common metadata such as create time. Some services might not provide such metadata. Any method that returns a long-running operation should document the metadata type, if any. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | The server-assigned name, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the `name` should be a resource name ending with `operations/{unique_id}`. |
| `response` | `map<string, any>` | The normal, successful response of the operation. If the original method returns no data on success, such as `Delete`, the response is `google.protobuf.Empty`. If the original method is standard `Get`/`Create`/`Update`, the response should be the resource. For other methods, the response should have the type `XxxResponse`, where `Xxx` is the original method name. For example, if the original method name is `TakeSnapshot()`, the inferred response type is `TakeSnapshotResponse`. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |

### `OperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `apiVersion` | string | Output only. API version used to start the operation. |
| `contactCenter` | ContactCenter | Contact center information for this request |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `requestedCancellation` | boolean | Output only. Identifies whether the user has requested cancellation of the operation. Operations that have been cancelled successfully have Operation.error value with a google.rpc.Status.code of 1, corresponding to `Code.CANCELLED`. |
| `statusMessage` | string | Output only. Human-readable status of the operation, if any. |
| `target` | string | Output only. Server-defined resource path for the target of the operation. |
| `verb` | string | Output only. Name of the verb executed by the operation. |

### `PhoneNumber` fields

| Field | Type | Description |
|---|---|---|
| `assignmentState` | string enum | Output only. Current assignment and lifecycle state. Values: `ASSIGNMENT_STATE_UNSPECIFIED`, `ASSIGNMENT_STATE_UNASSIGNED`, `ASSIGNMENT_STATE_ASSIGNED`, `ASSIGNMENT_STATE_COOLING_OFF`, `ASSIGNMENT_STATE_PORTING_IN`, `ASSIGNMENT_STATE_RELEASED`. |
| `carrier` | string enum | Output only. Underlying carrier hosting the number. Values: `CARRIER_UNSPECIFIED`, `CARRIER_TWILIO`, `CARRIER_VONAGE`, `CARRIER_TELNYX`, `CARRIER_GTP`. |
| `complianceState` | string enum | Output only. Regulatory compliance state. Values: `COMPLIANCE_STATE_UNSPECIFIED`, `COMPLIANCE_STATE_VERIFIED`, `COMPLIANCE_STATE_LEGACY_VERIFIED`, `COMPLIANCE_STATE_PENDING`, `COMPLIANCE_STATE_REJECTED`. |
| `countryCode` | string | Output only. ISO 3166-1 alpha-2 country code (e.g., "US", "GB", "IT"). |
| `createTime` | string (google-datetime) | Output only. Timestamp when the phone number was added to the tenant. |
| `numberType` | string enum | Output only. Tariff and routing classification. Values: `NUMBER_TYPE_UNSPECIFIED`, `NUMBER_TYPE_LOCAL`, `NUMBER_TYPE_TOLL_FREE`, `NUMBER_TYPE_MOBILE`, `NUMBER_TYPE_NATIONAL`. |
| `phoneNumber` | string | Output only. E.164 formatted phone number (e.g., "+16502530000"). |
| `regulatoryBundleId` | string | Output only. Reference ID for the country-specific regulatory bundle, or "LEGACY_VERIFIED". |
| `smsState` | string enum | Output only. SMS capability state. Values: `SMS_STATE_UNSPECIFIED`, `SMS_STATE_DISABLED`, `SMS_STATE_ENABLED`, `SMS_STATE_PENDING_REGISTRATION`. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the phone number record was last modified. |
| `voiceEnabled` | boolean | Output only. Whether voice capabilities are enabled for this phone number. |

### `PlanningHorizon` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | DateTime | Required. End of the time interval for the given demand (exclusive). These values are read down to the minute; seconds and all smaller units are ignored. |
| `startTime` | DateTime | Required. Start of the time interval for the given demand (inclusive). These values are read down to the minute; seconds and all smaller units are ignored. |

### `PrivateAccess` fields

| Field | Type | Description |
|---|---|---|
| `egressSettings` | `array<Component>` | List of egress components that should not be accessed via the Internet. For more information see (internal link). |
| `ingressSettings` | `array<Component>` | List of ingress components that should not be accessed via the Internet. For more information see (internal link). |
| `pscSetting` | PscSetting | Private service connect settings. |

### `PscSetting` fields

| Field | Type | Description |
|---|---|---|
| `allowedConsumerProjectIds` | `array<string>` | The list of project ids that are allowed to send traffic to the service attachment. This field should be filled only for the ingress components. |
| `producerProjectIds` | `array<string>` | Output only. The CCAIP tenant project ids. |

### `Quota` fields

| Field | Type | Description |
|---|---|---|
| `contactCenterCountLimit` | integer (int32) | Reflects the count limit of contact centers on a billing account. |
| `contactCenterCountSum` | integer (int32) | Reflects the count sum of contact centers on a billing account. |
| `contactCenterInstanceSize` | string enum | Contact center instance type. Values: `INSTANCE_SIZE_UNSPECIFIED`, `STANDARD_SMALL`, `STANDARD_MEDIUM`, `STANDARD_LARGE`, `STANDARD_XLARGE`, `STANDARD_2XLARGE`, `STANDARD_3XLARGE`, `MULTIREGION_SMALL`, `MULTIREGION_MEDIUM`, `MULTIREGION_LARGE`, `MULTIREGION_XLARGE`, `MULTIREGION_2XLARGE`, `MULTIREGION_3XLARGE`, `DEV_SMALL`, `SANDBOX_SMALL`, `TRIAL_SMALL`, `TIME_LIMITED_TRIAL_SMALL`. |

### `SAMLParams` fields

| Field | Type | Description |
|---|---|---|
| `authenticationContexts` | `array<string enum>` | Additional contexts used for authentication. Values: `AUTHENTICATION_CONTEXT_UNSPECIFIED`, `INTERNET_PROTOCOL`, `INTERNET_PROTOCOL_PASSWORD`, `KERBEROS`, `MOBILE_ONE_FACTOR_UNREGISTERED`, `MOBILE_TWO_FACTOR_UNREGISTERED`, `MOBILE_ONE_FACTOR_CONTRACT`, `MOBILE_TWO_FACTOR_CONTRACT`, `PASSWORD`, `PASSWORD_PROTECTED_TRANSPORT`, `PREVIOUS_SESSION`, `PUBLIC_KEY_X509`, `PUBLIC_KEY_PGP`, `PUBLIC_KEY_SPKI`, `PUBLIC_KEY_XML_DIGITAL_SIGNATURE`, `SMARTCARD`, `SMARTCARD_PKI`, `SOFTWARE_PKI`, `TELEPHONY`, `TELEPHONY_NOMADIC`, `TELEPHONY_PERSONALIZED`, `TELEPHONY_AUTHENTICATED`, `SECURE_REMOTE_PASSWORD`, `SSL_TLS_CERTIFICATE_BASED`, `TIME_SYNC_TOKEN`. |
| `certificate` | string | SAML certificate |
| `emailMapping` | string | IdP field that maps to the user’s email address |
| `entityId` | string | Entity id URL |
| `ssoUri` | string | Single sign-on URL |
| `userEmail` | string | Email address of the first admin users. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `ShiftTemplate` fields

| Field | Type | Description |
|---|---|---|
| `assignableEmployeeIds` | `array<string>` | Optional. A list of specific employee IDs that can be assigned to shifts generated by this template. If this field is present, there will be `EmployeeSchedule`s in the response for which the `EmployeeSchedule.employee_id` field is set to one of the IDs in this list. The number of employee schedules with an assigned employee ID will be between `minimum_employee_count` and `maximum_employee_count`. If this field is empty, between `minimum_employee_count` and `maximum_employee_count` employees can be assigned to shifts generated by this template and the employee schedules won't have an assigned employee ID. Currently, only one assignable employee ID is supported. |
| `daysOffCountPerWeek` | integer (int32) | Optional. Fixed number of days off per week. An employee has a given day off if they are not assigned to a shift that starts on that day. A week is 7 days and begins on Sunday. |
| `daysOffDates` | DateList | Optional. Fixed dates when shifts from this template should not be generated. |
| `durationMinutes` | integer (int32) | Required. Fixed duration of a shift generated by this template. |
| `earliestStartTime` | TimeOfDay | Required. Earliest time in the day that a shift can start. This value is specified with hours and minutes; seconds and nanos are ignored. |
| `eventTemplates` | `array<EventTemplate>` | Optional. Rules for generating events for each shift. Exactly one event will be included in each shift for each `EventTemplate` specified. |
| `id` | string | Required. Unique ID of this template. |
| `latestStartTime` | TimeOfDay | Required. Latest time in the day that a shift can start. This value is specified with hours and minutes; seconds and nanos are ignored. If this value is less than the `earliest_start_time`, it may imply an overnight shift. |
| `maximumEmployeeCount` | integer (int32) | Required. Maximum number of employees that can be assigned to all shifts generated by this template on working days. |
| `minimumEmployeeCount` | integer (int32) | Optional. Minimum number of employees that can be assigned to all shifts generated by this template on working days. |
| `minimumIntereventGapMinutes` | integer (int32) | Optional. Minimum minutes between the end of one event and the start of the next. |
| `startTimeIncrementMinutes` | integer (int32) | Optional. The time increment (in minutes) used to generate the set of possible start times between `earliest_start_time` and `latest_start_time`. For example, if the earliest start time is 8:00, the latest start time is 8:30, and the start time increment is 10 minutes, then all possible start times for this shift template are: 8:00, 8:10, 8:20, and 8:30. |

### `SolverConfig` fields

| Field | Type | Description |
|---|---|---|
| `maximumProcessingDuration` | string (google-duration) | Optional. Maximum time the solver should spend on the problem. If not set, defaults to 1 minute. The choice of a time limit should depend on the size of the problem. To give an example, when solving a 7-day instance with 2 `ShiftTemplates`, each with ~20 possible start times and holding 2 events with ~30 possible start times, and two days off per week, recommended values are: <10s for fast solutions (and likely suboptimal), (10s, 300s) for good quality solutions, and >300s for an exhaustive search. Larger instances may require longer time limits. This value is not a hard limit and it does not account for the communication overhead. The expected latency to solve the problem may slightly exceed this value. |
| `scheduleType` | string enum | Required. Specifies the type of schedule to generate. Values: `SCHEDULE_TYPE_UNSPECIFIED`, `SINGLE_SHIFT`, `WEEKLY_WITH_FIXED_EVENTS`, `WEEKLY_WITH_VARIABLE_EVENTS`. |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `TimeOfDay` fields

| Field | Type | Description |
|---|---|---|
| `hours` | integer (int32) | Hours of a day in 24 hour format. Must be greater than or equal to 0 and typically must be less than or equal to 23. An API may choose to allow the value "24:00:00" for scenarios like business closing time. |
| `minutes` | integer (int32) | Minutes of an hour. Must be greater than or equal to 0 and less than or equal to 59. |
| `nanos` | integer (int32) | Fractions of seconds, in nanoseconds. Must be greater than or equal to 0 and less than or equal to 999,999,999. |
| `seconds` | integer (int32) | Seconds of a minute. Must be greater than or equal to 0 and typically must be less than or equal to 59. An API may allow the value 60 if it allows leap-seconds. |

### `TimeZone` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | IANA Time Zone Database time zone. For example "America/New_York". |
| `version` | string | Optional. IANA Time Zone Database version number. For example "2019a". |

### `URIs` fields

| Field | Type | Description |
|---|---|---|
| `chatBotUri` | string | Chat Bot Uri of the ContactCenter |
| `mediaUri` | string | Media Uri of the ContactCenter. |
| `rootUri` | string | Root Uri of the ContactCenter. |
| `virtualAgentStreamingServiceUri` | string | Virtual Agent Streaming Service Uri of the ContactCenter. |

### `UnwantedEventInterval` fields

| Field | Type | Description |
|---|---|---|
| `durationMinutes` | integer (int32) | Required. Duration of the event. |
| `startTime` | DateTime | Required. Start time of the event. |

### `WeeklySchedule` fields

| Field | Type | Description |
|---|---|---|
| `days` | `array<string enum>` | Required. Days of the week this schedule applies to. Values: `DAY_OF_WEEK_UNSPECIFIED`, `MONDAY`, `TUESDAY`, `WEDNESDAY`, `THURSDAY`, `FRIDAY`, `SATURDAY`, `SUNDAY`. |
| `duration` | string (google-duration) | Optional. Duration of the schedule. |
| `endTime` | TimeOfDay | Optional. Daily end time of the schedule. If `end_time` is before `start_time`, the schedule will be considered as ending on the next day. |
| `startTime` | TimeOfDay | Required. Daily start time of the schedule. |

### `WorkforceDemand` fields

| Field | Type | Description |
|---|---|---|
| `employeeCount` | integer (int32) | Optional. Number of employees needed to cover the demand for this interval. |
| `endTime` | DateTime | Required. End of the time interval for the given demand (exclusive). These values are read down to the minute; seconds and all smaller units are ignored. |
| `startTime` | DateTime | Required. Start of the time interval for the given demand (inclusive). These values are read down to the minute; seconds and all smaller units are ignored. |

### `WorkforceDemandList` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<WorkforceDemand>` | Optional. Values in the list. |

## Notes

- Generated from the Discovery document(s) v1alpha1 of `contactcenteraiplatform` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/contactcenteraiplatform.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1alpha1 (revision 20261104) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/contactcenteraiplatform.v1alpha1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Corrected from the Discovery document: the upstream tooling marker `LINT.IfChange` is removed from the start of the `Early` description; it is not part of the API contract.
- Corrected from the Discovery document: the `ContactCenter.privateComponents` description reads "Output only. TODO((internal link)) Deprecate this field.", an internal tracking note whose link is replaced with the `(internal link)` placeholder. The field has no `deprecated` flag in the Discovery document, so a published deprecation is not confirmed.
- Added to the Discovery description of `ListOperationsResponse.unreachable`: the REST name and conditions of `returnPartialSuccess`, from the `operations.list` parameter description.
- Source inconsistency: `GenerateShiftsRequest.planningHorizon` is a required interval, while `workforceDemands` says "The planning horizon is defined between the earliest start time and the latest end time across all the entries". The Discovery document does not say which applies when the two differ.
- Adapted from the Discovery document: `utcOffset` of `DateTime` is a `google.protobuf.Duration` (`format: google-duration`); the example `{ seconds: -14400 }` is the proto message form, and in REST JSON a Duration is a string of seconds ending in `s` (the protobuf JSON mapping, https://protobuf.dev/programming-guides/json/), so this page adds `"-14400s"`.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Google-internal links in the Discovery descriptions (short links `go/`, `b/`, `cs/`, `google3/` and `yaqs/`, their `http://` forms such as `http://go/...`, and links to Google-internal hosts such as `*.corp.google.com` and `*.googleplex.com`, with or without a scheme) are replaced with `(internal link)`; they are not reachable outside Google.
- Deprecated: `ContactCenterQuota.contactCenterCountLimit` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use the Quota fields instead."
- Deprecated: `ContactCenterQuota.contactCenterCountSum` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use the Quota fields instead."
- Deprecated: `SAMLParams.userEmail` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Source: https://contactcenteraiplatform.googleapis.com/$discovery/rest?version=v1alpha1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
