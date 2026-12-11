---
source:
  - https://servicecontrol.googleapis.com/$discovery/rest?version=v2
  - https://servicecontrol.googleapis.com/$discovery/rest?version=v1
---

# Service Control API REST API (servicecontrol)

## Signature / Usage

Base URL: `https://servicecontrol.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v2). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `servicecontrol.services.allocateQuota`

- Versions: v1
- `POST https://servicecontrol.googleapis.com/v1/services/{serviceName}:allocateQuota`
- Attempts to allocate quota for the specified consumer. It should be called before the operation is executed. This method requires the `servicemanagement.services.quota` permission on the specified service. For more information, see Cloud IAM (https://cloud.google.com/iam). \*\*NOTE:\*\* The client \*\*must\*\* fail-open on server errors `INTERNAL`, `UNKNOWN`, `DEADLINE_EXCEEDED`, and `UNAVAILABLE`. To ensure system reliability, the server may inject these errors to prohibit any hard dependency on the quota functionality.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/servicecontrol`
- Request: `AllocateQuotaRequest`; Response: `AllocateQuotaResponse`

### `servicecontrol.services.check`

- Versions: v2, v1
- `POST https://servicecontrol.googleapis.com/v2/services/{serviceName}:check`
- This method provides admission control for services that are integrated with Service Infrastructure (https://cloud.google.com/service-infrastructure). It checks whether an operation should be allowed based on the service configuration and relevant policies. It must be called before the operation is executed. For more information, see Admission Control (https://cloud.google.com/service-infrastructure/docs/admission-control). NOTE: The admission control has an expected policy propagation delay of 60s. The caller \*\*must\*\* not depend on the most recent policy changes. NOTE: The admission control has a hard limit of 1 referenced resources per call. If an operation refers to more than 1 resources, the caller must call the Check method multiple times. This method requires the `servicemanagement.services.check` permission on the specified service. For more information, see Service Control API Access Control (https://cloud.google.com/service-infrastructure/docs/service-control/access-control).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/servicecontrol`
- Request: [`CheckRequest` (v2)](../../rest-schemas/servicecontrol/servicecontrol.md#checkrequest), [`CheckRequest` (v1)](../../rest-schemas/servicecontrol/servicecontrol.md#checkrequest-v1); Response: [`CheckResponse` (v2)](../../rest-schemas/servicecontrol/servicecontrol.md#checkresponse), [`CheckResponse` (v1)](../../rest-schemas/servicecontrol/servicecontrol.md#checkresponse-v1)
- Request body fields that not every version has (Discovery documents): `operation`, `requestProjectSettings`, `skipActivationCheck` (v1 only); `attributes`, `flags`, `resources` (v2 only). Send only the fields of the version you call.

### `servicecontrol.services.report`

- Versions: v2, v1
- `POST https://servicecontrol.googleapis.com/v2/services/{serviceName}:report`
- This method provides telemetry reporting for services that are integrated with Service Infrastructure (https://cloud.google.com/service-infrastructure). It reports a list of operations that have occurred on a service. It must be called after the operations have been executed. For more information, see Telemetry Reporting (https://cloud.google.com/service-infrastructure/docs/telemetry-reporting). NOTE: The telemetry reporting has a hard limit of 100 operations and 1MB per Report call. This method requires the `servicemanagement.services.report` permission on the specified service. For more information, see Service Control API Access Control (https://cloud.google.com/service-infrastructure/docs/service-control/access-control).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/servicecontrol`
- Request: [`ReportRequest` (v2)](../../rest-schemas/servicecontrol/servicecontrol.md#reportrequest), [`ReportRequest` (v1)](../../rest-schemas/servicecontrol/servicecontrol.md#reportrequest-v1); Response: [`ReportResponse` (v2)](../../rest-schemas/servicecontrol/servicecontrol.md#reportresponse), [`ReportResponse` (v1)](../../rest-schemas/servicecontrol/servicecontrol.md#reportresponse-v1)

### Example request

Generated from the Discovery entry of `servicecontrol.services.check` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
POST /v2/services/SERVICE_NAME:check HTTP/1.1
Host: servicecontrol.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `servicecontrol.services.allocateQuota` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `serviceName` | path | string | yes | Name of the service as specified in the service configuration. For example, `"pubsub.googleapis.com"`. See google.api.Service for the definition of a service name. |

### `servicecontrol.services.check` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `serviceName` | path | string | yes | The service name as specified in its service configuration. For example, `"pubsub.googleapis.com"`. See google.api.Service (https://cloud.google.com/service-management/reference/rpc/google.api#google.api.Service) for the definition of a service name. |

### `servicecontrol.services.report` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `serviceName` | path | string | yes | The service name as specified in its service configuration. For example, `"pubsub.googleapis.com"`. See google.api.Service (https://cloud.google.com/service-management/reference/rpc/google.api#google.api.Service) for the definition of a service name. |

## Notes

- Generated from the Discovery document(s) v2, v1 of `servicecontrol` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/servicecontrol.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v2 (revision 20261015) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/servicecontrol.v2.json, v1 (revision 20261015) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/servicecontrol.v1.json). Resources on this page: services.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/servicecontrol/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Source: https://servicecontrol.googleapis.com/$discovery/rest?version=v2, https://servicecontrol.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
