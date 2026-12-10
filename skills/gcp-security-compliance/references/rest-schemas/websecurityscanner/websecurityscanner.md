---
source:
  - https://websecurityscanner.googleapis.com/$discovery/rest?version=v1
  - https://websecurityscanner.googleapis.com/$discovery/rest?version=v1beta
  - https://websecurityscanner.googleapis.com/$discovery/rest?version=v1alpha
---

# Web Security Scanner API message schemas (websecurityscanner)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/websecurityscanner/`.

### `Authentication`

- Scan authentication configuration.
- Version: v1 (same fields in v1beta)

### `Authentication` (v1alpha)

- Scan authentication configuration.
- Version: v1alpha

### `CrawledUrl`

- A CrawledUrl resource represents a URL that was crawled during a ScanRun. Web Security Scanner Service crawls the web applications, following all links within the scope of sites, to find the URLs to test against.
- Version: v1 (same fields in v1beta, v1alpha)

### `CustomAccount`

- Describes authentication configuration that uses a custom account.
- Version: v1 (same fields in v1beta, v1alpha)

### `Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1 (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Finding`

- A Finding resource represents a vulnerability instance identified during a ScanRun.
- Version: v1 (same fields in v1beta)

### `Finding` (v1alpha)

- A Finding resource represents a vulnerability instance identified during a ScanRun.
- Version: v1alpha

### `FindingTypeStats`

- A FindingTypeStats resource represents stats regarding a specific FindingType of Findings under a given ScanRun.
- Version: v1 (same fields in v1beta)

### `FindingTypeStats` (v1alpha)

- A FindingTypeStats resource represents stats regarding a specific FindingType of Findings under a given ScanRun.
- Version: v1alpha

### `Form`

- ! Information about a vulnerability with an HTML.
- Version: v1 (same fields in v1beta)

### `GoogleAccount`

- Describes authentication configuration that uses a Google account.
- Version: v1 (same fields in v1beta, v1alpha)

### `Header`

- Describes a HTTP Header.
- Version: v1 (same fields in v1beta, v1alpha)

### `IapCredential`

- Describes authentication configuration for Identity-Aware-Proxy (IAP).
- Version: v1 (same fields in v1beta)

### `IapTestServiceAccountInfo`

- Describes authentication configuration when Web-Security-Scanner service account is added in Identity-Aware-Proxy (IAP) access policies.
- Version: v1 (same fields in v1beta)

### `ListCrawledUrlsResponse`

- Response for the `ListCrawledUrls` method.
- Version: v1 (same fields in v1beta, v1alpha)

### `ListFindingTypeStatsResponse`

- Response for the `ListFindingTypeStats` method.
- Version: v1 (same fields in v1beta, v1alpha)

### `ListFindingsResponse`

- Response for the `ListFindings` method.
- Version: v1 (same fields in v1beta, v1alpha)

### `ListScanConfigsResponse`

- Response for the `ListScanConfigs` method.
- Version: v1 (same fields in v1beta, v1alpha)

### `ListScanRunsResponse`

- Response for the `ListScanRuns` method.
- Version: v1 (same fields in v1beta, v1alpha)

### `OutdatedLibrary`

- Information reported for an outdated library.
- Version: v1 (same fields in v1beta, v1alpha)

### `ScanConfig`

- A ScanConfig resource contains the configurations to launch a scan.
- Version: v1 (same fields in v1beta)

### `ScanConfig` (v1alpha)

- A ScanConfig resource contains the configurations to launch a scan. next id: 12
- Version: v1alpha

### `ScanConfigError`

- Defines a custom error message used by CreateScanConfig and UpdateScanConfig APIs when scan configuration validation fails. It is also reported as part of a ScanRunErrorTrace message if scan validation fails due to a scan configuration error.
- Version: v1 (same fields in v1beta)

### `ScanRun`

- A ScanRun is a output-only resource representing an actual run of the scan. Next id: 12
- Version: v1 (same fields in v1beta)

### `ScanRun` (v1alpha)

- A ScanRun is a output-only resource representing an actual run of the scan.
- Version: v1alpha

### `ScanRunErrorTrace`

- Output only. Defines an error trace message for a ScanRun.
- Version: v1 (same fields in v1beta)

### `ScanRunWarningTrace`

- Output only. Defines a warning trace message for ScanRun. Warning traces provide customers with useful information that helps make the scanning process more effective.
- Version: v1 (same fields in v1beta)

### `Schedule`

- Scan schedule configuration.
- Version: v1 (same fields in v1beta, v1alpha)

### `StartScanRunRequest`

- Request for the `StartScanRun` method.
- Version: v1 (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `StopScanRunRequest`

- Request for the `StopScanRun` method.
- Version: v1 (same fields in v1beta, v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `ViolatingResource`

- Information regarding any resource causing the vulnerability such as JavaScript sources, image, audio files, etc.
- Version: v1 (same fields in v1beta, v1alpha)

### `VulnerableHeaders`

- Information about vulnerable or missing HTTP Headers.
- Version: v1 (same fields in v1beta, v1alpha)

### `VulnerableParameters`

- Information about vulnerable request parameters.
- Version: v1 (same fields in v1beta, v1alpha)

### `Xss`

- Information reported for an XSS.
- Version: v1

### `Xss` (v1beta)

- Information reported for an XSS.
- Version: v1beta (same fields in v1alpha)

### `Xxe`

- Information reported for an XXE.
- Version: v1 (same fields in v1beta)

### Shape of `Authentication`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "customAccount": "CustomAccount",
  "googleAccount": "GoogleAccount",
  "iapCredential": "IapCredential"
}
```

### Example `Authentication` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests). Deprecated fields are left out (`googleAccount`; see the table and Notes).

```json
{
  "customAccount": {},
  "iapCredential": {}
}
```

## Options / Props

### `Authentication` fields

| Field | Type | Description |
|---|---|---|
| `customAccount` | CustomAccount | Authentication using a custom account. |
| `googleAccount` | GoogleAccount | Authentication using a Google account. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `iapCredential` | IapCredential | Authentication using Identity-Aware-Proxy (IAP). |

### `Authentication` (v1alpha) fields

| Field | Type | Description |
|---|---|---|
| `customAccount` | CustomAccount | Authentication using a custom account. |
| `googleAccount` | GoogleAccount | Authentication using a Google account. |

### `CrawledUrl` fields

| Field | Type | Description |
|---|---|---|
| `body` | string | Output only. The body of the request that was used to visit the URL. |
| `httpMethod` | string | Output only. The http method of the request that was used to visit the URL, in uppercase. |
| `url` | string | Output only. The URL that was crawled. |

### `CustomAccount` fields

| Field | Type | Description |
|---|---|---|
| `loginUrl` | string | Required. The login form URL of the website. |
| `password` | string | Required. Input only. The password of the custom account. The credential is stored encrypted and not returned in any response nor included in audit logs. |
| `username` | string | Required. The user name of the custom account. |

### `Finding` fields

| Field | Type | Description |
|---|---|---|
| `body` | string | Output only. The body of the request that triggered the vulnerability. |
| `description` | string | Output only. The description of the vulnerability. |
| `finalUrl` | string | Output only. The URL where the browser lands when the vulnerability is detected. |
| `findingType` | string | Output only. The type of the Finding. Detailed and up-to-date information on findings can be found here: https://cloud.google.com/security-command-center/docs/how-to-remediate-web-security-scanner-findings |
| `form` | Form | Output only. An addon containing information reported for a vulnerability with an HTML form, if any. |
| `frameUrl` | string | Output only. If the vulnerability was originated from nested IFrame, the immediate parent IFrame is reported. |
| `fuzzedUrl` | string | Output only. The URL produced by the server-side fuzzer and used in the request that triggered the vulnerability. |
| `httpMethod` | string | Output only. The http method of the request that triggered the vulnerability, in uppercase. |
| `name` | string | Output only. The resource name of the Finding. The name follows the format of 'projects/{projectId}/scanConfigs/{scanConfigId}/scanruns/{scanRunId}/findings/{findingId}'. The finding IDs are generated by the system. |
| `outdatedLibrary` | OutdatedLibrary | Output only. An addon containing information about outdated libraries. |
| `reproductionUrl` | string | Output only. The URL containing human-readable payload that user can leverage to reproduce the vulnerability. |
| `severity` | string enum | Output only. The severity level of the reported vulnerability. Values: `SEVERITY_UNSPECIFIED`, `CRITICAL`, `HIGH`, `MEDIUM`, `LOW`. |
| `trackingId` | string | Output only. The tracking ID uniquely identifies a vulnerability instance across multiple ScanRuns. |
| `violatingResource` | ViolatingResource | Output only. An addon containing detailed information regarding any resource causing the vulnerability such as JavaScript sources, image, audio files, etc. |
| `vulnerableHeaders` | VulnerableHeaders | Output only. An addon containing information about vulnerable or missing HTTP headers. |
| `vulnerableParameters` | VulnerableParameters | Output only. An addon containing information about request parameters which were found to be vulnerable. |
| `xss` | Xss (definitions by version: [`Xss` (v1)](#xss), [`Xss` (v1beta, v1alpha)](#xss-v1beta)) | Output only. An addon containing information reported for an XSS, if any. |
| `xxe` | Xxe | Output only. An addon containing information reported for an XXE, if any. |

### `Finding` (v1alpha) fields

| Field | Type | Description |
|---|---|---|
| `body` | string | The body of the request that triggered the vulnerability. |
| `description` | string | The description of the vulnerability. |
| `finalUrl` | string | The URL where the browser lands when the vulnerability is detected. |
| `findingType` | string enum | The type of the Finding. Values: `FINDING_TYPE_UNSPECIFIED`, `MIXED_CONTENT`, `OUTDATED_LIBRARY`, `ROSETTA_FLASH`, `XSS_CALLBACK`, `XSS_ERROR`, `CLEAR_TEXT_PASSWORD`, `INVALID_CONTENT_TYPE`, `XSS_ANGULAR_CALLBACK`, `INVALID_HEADER`, `MISSPELLED_SECURITY_HEADER_NAME`, `MISMATCHING_SECURITY_HEADER_VALUES`, `ACCESSIBLE_GIT_REPOSITORY`, `ACCESSIBLE_SVN_REPOSITORY`, `ACCESSIBLE_ENV_FILE`. |
| `frameUrl` | string | If the vulnerability was originated from nested IFrame, the immediate parent IFrame is reported. |
| `fuzzedUrl` | string | The URL produced by the server-side fuzzer and used in the request that triggered the vulnerability. |
| `httpMethod` | string | The http method of the request that triggered the vulnerability, in uppercase. |
| `name` | string | The resource name of the Finding. The name follows the format of 'projects/{projectId}/scanConfigs/{scanConfigId}/scanruns/{scanRunId}/findings/{findingId}'. The finding IDs are generated by the system. |
| `outdatedLibrary` | OutdatedLibrary | An addon containing information about outdated libraries. |
| `reproductionUrl` | string | The URL containing human-readable payload that user can leverage to reproduce the vulnerability. |
| `trackingId` | string | The tracking ID uniquely identifies a vulnerability instance across multiple ScanRuns. |
| `violatingResource` | ViolatingResource | An addon containing detailed information regarding any resource causing the vulnerability such as JavaScript sources, image, audio files, etc. |
| `vulnerableHeaders` | VulnerableHeaders | An addon containing information about vulnerable or missing HTTP headers. |
| `vulnerableParameters` | VulnerableParameters | An addon containing information about request parameters which were found to be vulnerable. |
| `xss` | Xss (definition for this version: [`Xss` (v1beta, v1alpha)](#xss-v1beta)) | An addon containing information reported for an XSS, if any. |

### `FindingTypeStats` fields

| Field | Type | Description |
|---|---|---|
| `findingCount` | integer (int32) | Output only. The count of findings belonging to this finding type. |
| `findingType` | string | Output only. The finding type associated with the stats. |

### `FindingTypeStats` (v1alpha) fields

| Field | Type | Description |
|---|---|---|
| `findingCount` | integer (int32) | The count of findings belonging to this finding type. |
| `findingType` | string enum | The finding type associated with the stats. Values: `FINDING_TYPE_UNSPECIFIED`, `MIXED_CONTENT`, `OUTDATED_LIBRARY`, `ROSETTA_FLASH`, `XSS_CALLBACK`, `XSS_ERROR`, `CLEAR_TEXT_PASSWORD`, `INVALID_CONTENT_TYPE`, `XSS_ANGULAR_CALLBACK`, `INVALID_HEADER`, `MISSPELLED_SECURITY_HEADER_NAME`, `MISMATCHING_SECURITY_HEADER_VALUES`, `ACCESSIBLE_GIT_REPOSITORY`, `ACCESSIBLE_SVN_REPOSITORY`, `ACCESSIBLE_ENV_FILE`. |

### `Form` fields

| Field | Type | Description |
|---|---|---|
| `actionUri` | string | ! The URI where to send the form when it's submitted. |
| `fields` | `array<string>` | ! The names of form fields related to the vulnerability. |

### `GoogleAccount` fields

| Field | Type | Description |
|---|---|---|
| `password` | string | Required. Input only. The password of the Google account. The credential is stored encrypted and not returned in any response nor included in audit logs. |
| `username` | string | Required. The user name of the Google account. |

### `Header` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Header name. |
| `value` | string | Header value. |

### `IapCredential` fields

| Field | Type | Description |
|---|---|---|
| `iapTestServiceAccountInfo` | IapTestServiceAccountInfo | Authentication configuration when Web-Security-Scanner service account is added in Identity-Aware-Proxy (IAP) access policies. |

### `IapTestServiceAccountInfo` fields

| Field | Type | Description |
|---|---|---|
| `targetAudienceClientId` | string | Required. Describes OAuth2 client id of resources protected by Identity-Aware-Proxy (IAP). |

### `ListCrawledUrlsResponse` fields

| Field | Type | Description |
|---|---|---|
| `crawledUrls` | `array<CrawledUrl>` | The list of CrawledUrls returned. |
| `nextPageToken` | string | Token to retrieve the next page of results, or empty if there are no more results in the list. |

### `ListFindingTypeStatsResponse` fields

| Field | Type | Description |
|---|---|---|
| `findingTypeStats` | `array<FindingTypeStats>` (definitions by version: [`FindingTypeStats` (v1, v1beta)](#findingtypestats), [`FindingTypeStats` (v1alpha)](#findingtypestats-v1alpha)) | The list of FindingTypeStats returned. |

### `ListFindingsResponse` fields

| Field | Type | Description |
|---|---|---|
| `findings` | `array<Finding>` (definitions by version: [`Finding` (v1, v1beta)](#finding), [`Finding` (v1alpha)](#finding-v1alpha)) | The list of Findings returned. |
| `nextPageToken` | string | Token to retrieve the next page of results, or empty if there are no more results in the list. |

### `ListScanConfigsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Token to retrieve the next page of results, or empty if there are no more results in the list. |
| `scanConfigs` | `array<ScanConfig>` (definitions by version: [`ScanConfig` (v1, v1beta)](#scanconfig), [`ScanConfig` (v1alpha)](#scanconfig-v1alpha)) | The list of ScanConfigs returned. |

### `ListScanRunsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Token to retrieve the next page of results, or empty if there are no more results in the list. |
| `scanRuns` | `array<ScanRun>` (definitions by version: [`ScanRun` (v1, v1beta)](#scanrun), [`ScanRun` (v1alpha)](#scanrun-v1alpha)) | The list of ScanRuns returned. |

### `OutdatedLibrary` fields

| Field | Type | Description |
|---|---|---|
| `learnMoreUrls` | `array<string>` | URLs to learn more information about the vulnerabilities in the library. |
| `libraryName` | string | The name of the outdated library. |
| `version` | string | The version number. |

### `ScanConfig` fields

| Field | Type | Description |
|---|---|---|
| `authentication` | Authentication (definition for this version: [`Authentication` (v1, v1beta)](#authentication)) | The authentication configuration. If specified, service will use the authentication configuration during scanning. |
| `blacklistPatterns` | `array<string>` | The excluded URL patterns as described in https://cloud.google.com/security-command-center/docs/how-to-use-web-security-scanner#excluding_urls |
| `displayName` | string | Required. The user provided display name of the ScanConfig. |
| `exportToSecurityCommandCenter` | string enum | Controls export of scan configurations and results to Security Command Center. Values: `EXPORT_TO_SECURITY_COMMAND_CENTER_UNSPECIFIED`, `ENABLED`, `DISABLED`. |
| `ignoreHttpStatusErrors` | boolean | Whether to keep scanning even if most requests return HTTP error codes. |
| `latestRun` | ScanRun (definition for this version: [`ScanRun` (v1, v1beta)](#scanrun)) | — |
| `managedScan` | boolean | Whether the scan config is managed by Web Security Scanner, output only. |
| `maxQps` | integer (int32) | The maximum QPS during scanning. A valid value ranges from 5 to 20 inclusively. If the field is unspecified or its value is set 0, server will default to 15. Other values outside of \[5, 20\] range will be rejected with INVALID_ARGUMENT error. |
| `name` | string | Identifier. The resource name of the ScanConfig. The name follows the format of 'projects/{projectId}/scanConfigs/{scanConfigId}'. The ScanConfig IDs are generated by the system. |
| `riskLevel` | string enum | The risk level selected for the scan Values: `RISK_LEVEL_UNSPECIFIED`, `NORMAL`, `LOW`. |
| `schedule` | Schedule | The schedule of the ScanConfig. |
| `startingUrls` | `array<string>` | Required. The starting URLs from which the scanner finds site pages. |
| `staticIpScan` | boolean | Whether the scan configuration has enabled static IP address scan feature. If enabled, the scanner will access applications from static IP addresses. |
| `targetPlatforms` | `array<string enum>` | Set of Google Cloud platforms targeted by the scan. If empty, APP_ENGINE will be used as a default. Values: `TARGET_PLATFORM_UNSPECIFIED`, `APP_ENGINE`, `COMPUTE`, `CLOUD_RUN`, `CLOUD_FUNCTIONS`. |
| `userAgent` | string enum | The user agent used during scanning. Values: `USER_AGENT_UNSPECIFIED`, `CHROME_LINUX`, `CHROME_ANDROID`, `SAFARI_IPHONE`. `USER_AGENT_UNSPECIFIED` defaults to `CHROME_LINUX`. |

### `ScanConfig` (v1alpha) fields

| Field | Type | Description |
|---|---|---|
| `authentication` | Authentication (definition for this version: [`Authentication` (v1alpha)](#authentication-v1alpha)) | The authentication configuration. If specified, service will use the authentication configuration during scanning. |
| `blacklistPatterns` | `array<string>` | The excluded URL patterns as described in https://cloud.google.com/security-command-center/docs/how-to-use-web-security-scanner#excluding_urls |
| `displayName` | string | Required. The user provided display name of the ScanConfig. |
| `latestRun` | ScanRun (definition for this version: [`ScanRun` (v1alpha)](#scanrun-v1alpha)) | Latest ScanRun if available. |
| `maxQps` | integer (int32) | The maximum QPS during scanning. A valid value ranges from 5 to 20 inclusively. If the field is unspecified or its value is set 0, server will default to 15. Other values outside of \[5, 20\] range will be rejected with INVALID_ARGUMENT error. |
| `name` | string | The resource name of the ScanConfig. The name follows the format of 'projects/{projectId}/scanConfigs/{scanConfigId}'. The ScanConfig IDs are generated by the system. |
| `schedule` | Schedule | The schedule of the ScanConfig. |
| `startingUrls` | `array<string>` | Required. The starting URLs from which the scanner finds site pages. |
| `targetPlatforms` | `array<string enum>` | Set of Google Cloud platforms targeted by the scan. If empty, APP_ENGINE will be used as a default. Values: `TARGET_PLATFORM_UNSPECIFIED`, `APP_ENGINE`, `COMPUTE`, `CLOUD_RUN`, `CLOUD_FUNCTIONS`. |
| `userAgent` | string enum | The user agent used during scanning. Values: `USER_AGENT_UNSPECIFIED`, `CHROME_LINUX`, `CHROME_ANDROID`, `SAFARI_IPHONE`. `USER_AGENT_UNSPECIFIED` defaults to `CHROME_LINUX`. |

### `ScanConfigError` fields

| Field | Type | Description |
|---|---|---|
| `code` | string enum | Output only. Indicates the reason code for a configuration failure. Values: `CODE_UNSPECIFIED`, `OK`, `INTERNAL_ERROR`, `APPENGINE_API_BACKEND_ERROR`, `APPENGINE_API_NOT_ACCESSIBLE`, `APPENGINE_DEFAULT_HOST_MISSING`, `CANNOT_USE_GOOGLE_COM_ACCOUNT`, `CANNOT_USE_OWNER_ACCOUNT`, `COMPUTE_API_BACKEND_ERROR`, `COMPUTE_API_NOT_ACCESSIBLE`, `CUSTOM_LOGIN_URL_DOES_NOT_BELONG_TO_CURRENT_PROJECT`, `CUSTOM_LOGIN_URL_MALFORMED`, `CUSTOM_LOGIN_URL_MAPPED_TO_NON_ROUTABLE_ADDRESS`, `CUSTOM_LOGIN_URL_MAPPED_TO_UNRESERVED_ADDRESS`, `CUSTOM_LOGIN_URL_HAS_NON_ROUTABLE_IP_ADDRESS`, `CUSTOM_LOGIN_URL_HAS_UNRESERVED_IP_ADDRESS`, `DUPLICATE_SCAN_NAME`, `INVALID_FIELD_VALUE`, `FAILED_TO_AUTHENTICATE_TO_TARGET`, `FINDING_TYPE_UNSPECIFIED`, `FORBIDDEN_TO_SCAN_COMPUTE`, `FORBIDDEN_UPDATE_TO_MANAGED_SCAN`, `MALFORMED_FILTER`, `MALFORMED_RESOURCE_NAME`, `PROJECT_INACTIVE`, `REQUIRED_FIELD`, `RESOURCE_NAME_INCONSISTENT`, `SCAN_ALREADY_RUNNING`, `SCAN_NOT_RUNNING`, `SEED_URL_DOES_NOT_BELONG_TO_CURRENT_PROJECT`, `SEED_URL_MALFORMED`, `SEED_URL_MAPPED_TO_NON_ROUTABLE_ADDRESS`, `SEED_URL_MAPPED_TO_UNRESERVED_ADDRESS`, `SEED_URL_HAS_NON_ROUTABLE_IP_ADDRESS`, `SEED_URL_HAS_UNRESERVED_IP_ADDRESS`, `SERVICE_ACCOUNT_NOT_CONFIGURED`, `TOO_MANY_SCANS`, `UNABLE_TO_RESOLVE_PROJECT_INFO`, `UNSUPPORTED_BLACKLIST_PATTERN_FORMAT`, `UNSUPPORTED_FILTER`, `UNSUPPORTED_FINDING_TYPE`, `UNSUPPORTED_URL_SCHEME`, `CLOUD_ASSET_INVENTORY_ASSET_NOT_FOUND`. |
| `fieldName` | string | Output only. Indicates the full name of the ScanConfig field that triggers this error, for example "scan_config.max_qps". This field is provided for troubleshooting purposes only and its actual value can change in the future. |

### `ScanRun` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | Output only. The time at which the ScanRun reached termination state - that the ScanRun is either finished or stopped by user. |
| `errorTrace` | ScanRunErrorTrace | Output only. If result_state is an ERROR, this field provides the primary reason for scan's termination and more details, if such are available. |
| `executionState` | string enum | Output only. The execution state of the ScanRun. Values: `EXECUTION_STATE_UNSPECIFIED`, `QUEUED`, `SCANNING`, `FINISHED`. |
| `hasVulnerabilities` | boolean | Output only. Whether the scan run has found any vulnerabilities. |
| `name` | string | Output only. The resource name of the ScanRun. The name follows the format of 'projects/{projectId}/scanConfigs/{scanConfigId}/scanRuns/{scanRunId}'. The ScanRun IDs are generated by the system. |
| `progressPercent` | integer (int32) | Output only. The percentage of total completion ranging from 0 to 100. If the scan is in queue, the value is 0. If the scan is running, the value ranges from 0 to 100. If the scan is finished, the value is 100. |
| `resultState` | string enum | Output only. The result state of the ScanRun. This field is only available after the execution state reaches "FINISHED". Values: `RESULT_STATE_UNSPECIFIED`, `SUCCESS`, `ERROR`, `KILLED`. |
| `startTime` | string (google-datetime) | Output only. The time at which the ScanRun started. |
| `urlsCrawledCount` | string (int64) | Output only. The number of URLs crawled during this ScanRun. If the scan is in progress, the value represents the number of URLs crawled up to now. |
| `urlsTestedCount` | string (int64) | Output only. The number of URLs tested during this ScanRun. If the scan is in progress, the value represents the number of URLs tested up to now. The number of URLs tested is usually larger than the number URLS crawled because typically a crawled URL is tested with multiple test payloads. |
| `warningTraces` | `array<ScanRunWarningTrace>` | Output only. A list of warnings, if such are encountered during this scan run. |

### `ScanRun` (v1alpha) fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | The time at which the ScanRun reached termination state - that the ScanRun is either finished or stopped by user. |
| `executionState` | string enum | The execution state of the ScanRun. Values: `EXECUTION_STATE_UNSPECIFIED`, `QUEUED`, `SCANNING`, `FINISHED`. |
| `hasVulnerabilities` | boolean | Whether the scan run has found any vulnerabilities. |
| `name` | string | The resource name of the ScanRun. The name follows the format of 'projects/{projectId}/scanConfigs/{scanConfigId}/scanRuns/{scanRunId}'. The ScanRun IDs are generated by the system. |
| `progressPercent` | integer (int32) | The percentage of total completion ranging from 0 to 100. If the scan is in queue, the value is 0. If the scan is running, the value ranges from 0 to 100. If the scan is finished, the value is 100. |
| `resultState` | string enum | The result state of the ScanRun. This field is only available after the execution state reaches "FINISHED". Values: `RESULT_STATE_UNSPECIFIED`, `SUCCESS`, `ERROR`, `KILLED`. |
| `startTime` | string (google-datetime) | The time at which the ScanRun started. |
| `urlsCrawledCount` | string (int64) | The number of URLs crawled during this ScanRun. If the scan is in progress, the value represents the number of URLs crawled up to now. |
| `urlsTestedCount` | string (int64) | The number of URLs tested during this ScanRun. If the scan is in progress, the value represents the number of URLs tested up to now. The number of URLs tested is usually larger than the number URLS crawled because typically a crawled URL is tested with multiple test payloads. |

### `ScanRunErrorTrace` fields

| Field | Type | Description |
|---|---|---|
| `code` | string enum | Output only. Indicates the error reason code. Values: `CODE_UNSPECIFIED`, `INTERNAL_ERROR`, `SCAN_CONFIG_ISSUE`, `AUTHENTICATION_CONFIG_ISSUE`, `TIMED_OUT_WHILE_SCANNING`, `TOO_MANY_REDIRECTS`, `TOO_MANY_HTTP_ERRORS`, `STARTING_URLS_CRAWL_HTTP_ERRORS`. |
| `mostCommonHttpErrorCode` | integer (int32) | Output only. If the scan encounters TOO_MANY_HTTP_ERRORS, this field indicates the most common HTTP error code, if such is available. For example, if this code is 404, the scan has encountered too many NOT_FOUND responses. |
| `scanConfigError` | ScanConfigError | Output only. If the scan encounters SCAN_CONFIG_ISSUE error, this field has the error message encountered during scan configuration validation that is performed before each scan run. |

### `ScanRunWarningTrace` fields

| Field | Type | Description |
|---|---|---|
| `code` | string enum | Output only. Indicates the warning code. Values: `CODE_UNSPECIFIED`, `INSUFFICIENT_CRAWL_RESULTS`, `TOO_MANY_CRAWL_RESULTS`, `TOO_MANY_FUZZ_TASKS`, `BLOCKED_BY_IAP`, `NO_STARTING_URL_FOUND_FOR_MANAGED_SCAN`. |

### `Schedule` fields

| Field | Type | Description |
|---|---|---|
| `intervalDurationDays` | integer (int32) | Required. The duration of time between executions in days. |
| `scheduleTime` | string (google-datetime) | A timestamp indicates when the next run will be scheduled. The value is refreshed by the server after each run. If unspecified, it will default to current server time, which means the scan will be scheduled to start immediately. |

### `ViolatingResource` fields

| Field | Type | Description |
|---|---|---|
| `contentType` | string | The MIME type of this resource. |
| `resourceUrl` | string | URL of this violating resource. |

### `VulnerableHeaders` fields

| Field | Type | Description |
|---|---|---|
| `headers` | `array<Header>` | List of vulnerable headers. |
| `missingHeaders` | `array<Header>` | List of missing headers. |

### `VulnerableParameters` fields

| Field | Type | Description |
|---|---|---|
| `parameterNames` | `array<string>` | The vulnerable parameter names. |

### `Xss` fields

| Field | Type | Description |
|---|---|---|
| `attackVector` | string enum | The attack vector of the payload triggering this XSS. Values: `ATTACK_VECTOR_UNSPECIFIED`, `LOCAL_STORAGE`, `SESSION_STORAGE`, `WINDOW_NAME`, `REFERRER`, `FORM_INPUT`, `COOKIE`, `POST_MESSAGE`, `GET_PARAMETERS`, `URL_FRAGMENT`, `HTML_COMMENT`, `POST_PARAMETERS`, `PROTOCOL`, `STORED_XSS`, `SAME_ORIGIN`, `USER_CONTROLLABLE_URL`. |
| `errorMessage` | string | An error message generated by a javascript breakage. |
| `stackTraces` | `array<string>` | Stack traces leading to the point where the XSS occurred. |
| `storedXssSeedingUrl` | string | The reproduction url for the seeding POST request of a Stored XSS. |

### `Xss` (v1beta) fields

| Field | Type | Description |
|---|---|---|
| `errorMessage` | string | An error message generated by a javascript breakage. |
| `stackTraces` | `array<string>` | Stack traces leading to the point where the XSS occurred. |

### `Xxe` fields

| Field | Type | Description |
|---|---|---|
| `payloadLocation` | string enum | Location within the request where the payload was placed. Values: `LOCATION_UNSPECIFIED`, `COMPLETE_REQUEST_BODY`. |
| `payloadValue` | string | The XML string that triggered the XXE vulnerability. Non-payload values might be redacted. |

## Notes

- Generated from the Discovery document(s) v1, v1beta, v1alpha of `websecurityscanner` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/websecurityscanner.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261104) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/websecurityscanner.v1.json, v1beta (revision 20261104) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/websecurityscanner.v1beta.json, v1alpha (revision 20261104) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/websecurityscanner.v1alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Deprecated: `Authentication.googleAccount` (v1, v1beta) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Source: https://websecurityscanner.googleapis.com/$discovery/rest?version=v1, https://websecurityscanner.googleapis.com/$discovery/rest?version=v1beta, https://websecurityscanner.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
