---
source: https://docs.cloud.google.com/sap/docs/secops/sap-security-audit-udm-mapping
---

# SAP Security Audit UDM mapping

The `SAP_SECURITY_AUDIT` parser records security-critical events at the SAP application level, such as user logins, failed logon attempts, transaction executions, and report starts. The table maps SAP Security Audit log fields to Google SecOps UDM fields.

## Signature / Usage

Snippet taken from https://docs.cloud.google.com/sap/docs/secops/udm-mapping-overview (a UDM search for this log type):

```text
log_type = "SAP_SECURITY_AUDIT" and principal.user.userid = "ADMIN_USER"
```

## Options / Props

### Field mapping reference

| Log field | UDM mapping | Logic |
| --- | --- | --- |
| `sid / SID` | `event.idm.read_only_udm.target.application` | Identifies the specific SAP system |
| `instance / INSTANCE` | `event.idm.read_only_udm.target.resource.name` | Name of the SAP instance process or server |
| `salDate / SAL_DATE` | `event.idm.read_only_udm.metadata.event_timestamp` | Date of the event, combined with time field to create event_timestamp |
| `salTime / SAL_TIME` | `event.idm.read_only_udm.metadata.event_timestamp` | Time of the event, combined with date field to create event_timestamp |
| `slguser / SLGUSER` | `event.idm.read_only_udm.principal.user.userid` | User ID associated with the audit event |
| `useralias / USERALIAS` | `event.idm.read_only_udm.principal.user.userid` | User alias, used as principal user ID if slguser/SLGUSER is not available |
| `class / CLASS` | `event.idm.read_only_udm.principal.user.group_identifiers` | User classification or group (e.g., 'SUPER') |
| `txsubclsid / TXSUBCLSID` | `event.idm.read_only_udm.security_result.summary` | Text description of audit event type; 'Dialog logon' indicates a USER_LOGIN event |
| `severityS / SEVERITY_S` | `event.idm.read_only_udm.security_result.severity` | Severity rating character (L, M, H), converted to LOW, MEDIUM, or HIGH in UDM |
| `txseverity / TXSEVERITY` | `event.idm.read_only_udm.security_result.severity_details` | Text description of the event severity (e.g., 'Medium') |
| `salData / SAL_DATA` | `event.idm.read_only_udm.metadata.description` | Payload or detailed message of the audit event |
| `taskno / TASKNO` | `event.idm.read_only_udm.principal.process.pid` | Task number or process identifier for the event |
| `slgrepna / SLGREPNA` | `event.idm.read_only_udm.principal.process.file.names` | Name of the SAP program or report that generated the event |
| `epp / EPP` | `event.idm.read_only_udm.principal.user.product_object_id` | Passport ID or unique identifier for the entry point |
| `slgltrm2 / SLGLTRM2` | `event.idm.read_only_udm.principal.ip` or `event.idm.read_only_udm.principal.hostname` | Terminal name or IP address; parsed to differentiate IP from hostname |
| `termIpv6 / TERM_IPV6` | `event.idm.read_only_udm.principal.ip` | IPv6 address if available and different from slgltrm2 |
| `subid / SUBID` | `event.idm.read_only_udm.target.resource.attribute.labels` | Sub-identifier within an audit area (e.g., '1' for AU area) |
| `counter / COUNTER` | `event.idm.read_only_udm.additional.fields` | Sequence counter for events |
| `slgtc / SLGTC` | `event.idm.read_only_udm.security_result.detection_fields` | SAP transaction code (T-code) executed |
| `subclasid / SUBCLASID` | `event.idm.read_only_udm.security_result.detection_fields` | Numeric identifier for the audit event subclass |
| `severity / SEVERITY` | `event.idm.read_only_udm.additional.fields` | Numeric representation of event severity |
| `msg / MSG` | `event.idm.read_only_udm.additional.fields` | Message identifier (e.g., 'AU1') |
| `fileNo / FILE_NO` | `event.idm.read_only_udm.additional.fields` | Associated file number for the audit log |
| `tasktype / TASKTYPE` | `event.idm.read_only_udm.additional.fields` | Type of task that generated the log (e.g., 'Df', 'Da', 'B1') |
| `slgdattim / SLGDATTIM` | `event.idm.read_only_udm.additional.fields` | Raw timestamp string from SAP (YYYYMMDDHHMMSS) |
| `logTstmp / LOG_TSTMP` | `event.idm.read_only_udm.additional.fields` | High-precision timestamp from the logging system |
| `param1 / PARAM1` | `event.idm.read_only_udm.additional.fields` | Generic parameter 1 associated with the event message |
| `param2 / PARAM2` | `event.idm.read_only_udm.additional.fields` | Generic parameter 2 associated with the event message |
| `param3 / PARAM3` | `event.idm.read_only_udm.additional.fields` | Generic parameter 3 associated with the event message |
| `area / AREA` | `event.idm.read_only_udm.additional.fields` | Functional area of the audit event (e.g., 'AU' for Audit) |
| `slgmand / SLGMAND` | `event.idm.read_only_udm.target.resource.attribute.labels` | SAP Client number (Mandant) |
| `smtpAddr / SMTP_ADDR` | `event.idm.read_only_udm.additional.fields` | Email address associated with the user |
| `xString / X_STRING` | `event.idm.read_only_udm.additional.fields` | Additional data string, often hexadecimal |
| `paramx / PARAMX` | `event.idm.read_only_udm.additional.fields` | Extended parameter field |
| `src / SRC` | `event.idm.read_only_udm.additional.fields` | Source information field |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/secops/sap-security-audit-udm-mapping (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The source page has no code block; the UDM search above is the overview page's example, borrowed because it uses this page's log type and the `principal.user.userid` field mapped from `slguser`.
- Ingestion of Security Audit Logs (file system, collector) is in the `secops-for-sap` category (https://docs.cloud.google.com/sap/docs/secops/plan-log-ingestion).

## Related

- [udm-mapping-overview.md](./udm-mapping-overview.md)
- [sap-change-document-udm-mapping.md](./sap-change-document-udm-mapping.md)
