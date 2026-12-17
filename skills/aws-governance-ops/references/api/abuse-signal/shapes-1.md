---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/abuse-signal/service/2026-01-12/abuse-signal-2026-01-12.json
---

# AWS Abuse Signal API data types (abuse-signal)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `abuse-signal`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/abuse-signal/service/2026-01-12/abuse-signal-2026-01-12.json#L1419-L1433 (shape `ReportData`, lines 1419-1433 of the model file, verbatim):

```json
    "com.amazonaws.abusesignal#ReportData": {
      "type": "union",
      "members": {
        "xarf": {
          "target": "smithy.api#Document",
          "traits": {
            "smithy.api#documentation": "<p>A JSON object that conforms to the XARF v4 specification. At a minimum, the document must include the XARF core fields, including the required <code>category</code> and <code>type</code> fields that classify the report (for example, <code>category</code> <code>content</code> with <code>type</code> <code>phishing</code>). For the XARF core fields and detailed schema definitions of each report type, see the <a href=\"https://xarf.org/docs/specification/\">XARF v4 Technical Specification on the XARF website</a>.</p> <note> <p>Never include images, video, or copies of child sexual abuse or child sexual exploitation material in a report, in any field and for any report type. Send URLs, hash values, and reference identifiers only.</p> </note> <p>If you suspect that activity is illegal, use the XARF <code>description</code> field to explain why and name the laws concerned.</p> <p> <b>Testing your integration</b> </p> <p>To test your integration, add the tag <code>lifecycle:test</code> to the report. Amazon Web Services validates test reports and returns a report ID and status in the same way as other reports, but doesn't process them as abuse reports. Amazon Web Services deletes test reports shortly after submission.</p> <p>Use test values only, such as example.com and the IP address ranges reserved for documentation (192.0.2.0/24, 198.51.100.0/24 and 203.0.113.0/24). Don't add this tag to a real abuse report.</p> <p>Tag keys that begin with <code>aws:</code> are reserved.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The abuse report data in XARF format. This is a union type, so exactly one member must be specified.</p>",
        "smithy.api#sensitive": {}
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- The caller does not have sufficient access to perform this operation. Verify that the caller has the specific IAM permission for the operation it is calling (for example, `abuse:CreateAbuseReport`, `abuse:GetAbuseReportStatus`, or `abuse:ListAbuseReportStatuses`). Grant only the actions each caller requires.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A description of the access-denied error. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request conflicts with the current state of the resource. For example, an idempotency token was reused with a different payload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A description of the conflict. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An unexpected error occurred during the processing of the request. This error is retryable; check the `Retry-After` header before you retry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A description of the error. |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before you retry the request. The service also returns this value in the `Retry-After` HTTP header. |

### ReasonCode

- Kind: enum
- A code that explains the resolution outcome of an abuse report, surfaced to the reporter. This value is present only after a report reaches the terminal `COMPLETED` status; it is absent while the report is `QUEUED` or `PROCESSING`. The vocabulary is owned by the service and is append-only, so treat an unrecognized value as opaque rather than as an error.<br>The following values are defined:<br>- `ACTIONED` – Enforcement action was taken on the reported resource.<br>- `NOT_RESOLVABLE_TO_AWS` – The reported resource could not be attributed to Amazon Web Services.<br>- `REVIEWED_NO_AWS_ACTION` – The report was reviewed and no Amazon Web Services action was warranted.<br>- `CONTENT_DOWN_OR_INACCESSIBLE` – The reported content is already down or inaccessible, so no action was needed.<br>- `NEED_MORE_INFORMATION` – The report did not contain enough information to act on.

| Value | Description |
|---|---|
| `ACTIONED` |  |
| `NOT_RESOLVABLE_TO_AWS` |  |
| `REVIEWED_NO_AWS_ACTION` |  |
| `CONTENT_DOWN_OR_INACCESSIBLE` |  |
| `NEED_MORE_INFORMATION` |  |

### ReportData

- Kind: union
- The abuse report data in XARF format. This is a union type, so exactly one member must be specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `xarf` | document | no |  | A JSON object that conforms to the XARF v4 specification. At a minimum, the document must include the XARF core fields, including the required `category` and `type` fields that classify the report (for example, `category` `content` with `type` `phishing`). For the XARF core fields and detailed schema definitions of each report type, see the [XARF v4 Technical Specification on the XARF website](https://xarf.org/docs/specification/).<br>Note:<br>Never include images, video, or copies of child sexual abuse or child sexual exploitation material in a report, in any field and for any report type. Send URLs, hash values, and reference identifiers only.<br>If you suspect that activity is illegal, use the XARF `description` field to explain why and name the laws concerned.<br>Testing your integration<br>To test your integration, add the tag `lifecycle:test` to the report. Amazon Web Services validates test reports and returns a report ID and status in the same way as other reports, but doesn't process them as abuse reports. Amazon Web Services deletes test reports shortly after submission.<br>Use test values only, such as example.com and the IP address ranges reserved for documentation (192.0.2.0/24, 198.51.100.0/24 and 203.0.113.0/24). Don't add this tag to a real abuse report.<br>Tag keys that begin with `aws:` are reserved. |

### ReportStatusListItem

- Kind: structure
- Status information for an individual abuse report. The ListAbuseReportStatuses operation returns this structure in its reports list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reportId` | string | yes | length 20..64; pattern `^[a-zA-Z0-9]{20,64}$` | The unique identifier of the abuse report. |
| `correlationId` | string | no | length 1..256; pattern `^[a-zA-Z0-9-_]{1,256}$` | The reporter-provided correlation ID for cross-referencing. |
| `status` | [ReportSubmissionStatus](shapes-1.md#reportsubmissionstatus) | yes |  | The current processing status of the abuse report. Valid values are `QUEUED` (the report has been received and queued for processing), `PROCESSING` (the report has been received and is being processed), and `COMPLETED` (downstream resolution is finished). |
| `description` | string | yes |  | A human-readable description of the status. |
| `reasonCode` | [ReasonCode](shapes-1.md#reasoncode) | no |  | A code that explains the resolution outcome. This value is present only after the report reaches the terminal `COMPLETED` status; it is absent while the report is `QUEUED` or `PROCESSING`. |

### ReportSubmissionStatus

- Kind: enum
- Enumerates the processing states of a submitted abuse report. The reporter-facing lifecycle consists of `QUEUED`, `PROCESSING`, and `COMPLETED`:<br>- `QUEUED` – The report has been received and queued for processing.<br>- `PROCESSING` – The report has been received and is being processed. Poll for this status to confirm that the report was received.<br>- `COMPLETED` – Downstream resolution is finished. A report in this state carries a `reasonCode` that describes the outcome. The time to reach `COMPLETED` may vary and can take up to several days depending on the scope and complexity of the suspected abuse.

| Value | Description |
|---|---|
| `QUEUED` |  |
| `PROCESSING` |  |
| `COMPLETED` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource was not found. Verify that the `reportId` is correct.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A description of the error. |
| `resourceId` | string | yes |  | The identifier of the resource that was not found. |

### SubmissionRequirement

- Kind: structure
- Describes one specific submission requirement that a well-formed report did not meet. The service returns this structure in the `unmetRequirements` list of a `SubmissionRequirementException` (HTTP 422).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no |  | A stable, dot-namespaced identifier for the submission requirement that the report did not meet (for example, `rule.timestamp.too_old`). The set of codes is append-only, so treat an unrecognized value as opaque. This value is absent when the requirement that the report did not meet does not publish an identifier.<br>The service checks the following submission requirements:<br>- `rule.source_identifier.too_long` (`source_identifier`) – The value exceeds the maximum accepted length of 253 characters (the DNS hostname limit).<br>- `rule.source_identifier.forbidden_characters` (`source_identifier`) – The value contains characters that are never valid in an address (`{`, `}`, `*`, or `` ` ``). These are common template-injection and command-injection markers.<br>- `rule.source_identifier.malformed` (`source_identifier`) – The value is not a valid IPv4 address, IPv6 address, URL, or domain name.<br>- `rule.timestamp.unparseable` (`timestamp`) – The value could not be parsed as an RFC 3339 date-time.<br>- `rule.timestamp.in_future` (`timestamp`) – The value is dated further into the future than the accepted clock-skew tolerance (a default of 1 hour).<br>- `rule.timestamp.too_old` (`timestamp`) – The value predates the submission lookback window (a default of 90 days). For content that is still accessible, set `timestamp` to the time you most recently observed it.<br>- `rule.evidence.content_type_mismatch` (`evidence`) – The decoded payload of an evidence item does not match its declared `content_type`. The `path` identifies the item, for example `/evidence/0`.<br>Submission requirement thresholds are configuration-driven and can change over time. The set of codes is append-only, so treat an unrecognized code as opaque. |
| `path` | string | yes |  | A JSON Pointer expression to the report member that did not meet the requirement. An empty string refers to the report as a whole. |
| `message` | string | yes |  | A detailed, human-readable description of the unmet submission requirement. |

### SubmissionRequirementException

- Kind: structure (error, client, HTTP 422)
- The report is well-formed and satisfies the XARF schema, but it does not meet one or more submission requirements (for example, the submission lookback window or `source_identifier` restrictions). This error is distinct from `ValidationException` (HTTP 400), which indicates that the report is not well-formed. Retrying the same report will not succeed; the report content must change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A summary of the unmet submission requirements. |
| `unmetRequirements` | list<[SubmissionRequirement](shapes-1.md#submissionrequirement)> | no | length 1..50 | A list of the specific submission requirements that the report did not meet. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling. This error is retryable; retry with exponential backoff.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A description of the throttling error. |
| `serviceCode` | string | no |  | The code for the Amazon Web Services service that is associated with the quota that was exceeded. |
| `quotaCode` | string | no |  | The code for the service quota that was exceeded. |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before you retry the request. The service also returns this value in the `Retry-After` HTTP header. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by the service, which indicates that the request is not well-formed. Check `fieldList` for the specific members that failed validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A summary of the validation failure. |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | A list of the specific input fields that failed validation. |

### ValidationExceptionField

- Kind: structure
- Describes one specific validation failure for an input member.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | yes |  | A JSON Pointer expression to the structure member whose value failed to satisfy the modeled constraints. |
| `message` | string | yes |  | A detailed description of the validation failure. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/abuse-signal/service/2026-01-12/abuse-signal-2026-01-12.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
