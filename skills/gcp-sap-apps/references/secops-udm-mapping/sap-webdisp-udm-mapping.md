---
source: https://docs.cloud.google.com/sap/docs/secops/sap-webdisp-udm-mapping
---

# SAP Web Dispatcher UDM mapping

The `SAP_WEBDISP` parser logs HTTP and HTTPS traffic passing through the SAP Web Dispatcher, providing visibility into external access to SAP web services and applications. The source describes five log formats; each table maps SAP Web Dispatcher log fields to Google SecOps UDM fields.

## Signature / Usage

Snippet taken from https://docs.cloud.google.com/sap/docs/secops/udm-mapping-overview (a UDM search, adapted to this source):

Adapted (not in the official docs): the overview's example filters on `principal.user.userid`, which none of the Web Dispatcher log formats below maps; no field is mapped by all five formats, so the search selects the `SAP_WEBDISP` log type only; add a condition on a field that your log format maps, such as `principal.hostname` (formats 1 to 3) or `metadata.description` (formats 4 and 5).

```text
log_type = "SAP_WEBDISP"
```

## Options / Props

### Log format 1

| Log field | UDM mapping | Logic |
| --- | --- | --- |
| `_time` | `event.idm.read_only_udm.metadata.event_timestamp` | Primary Unix timestamp indicating when the event occurred |
| `host` | `event.idm.read_only_udm.principal.hostname`, `event.idm.read_only_udm.principal.asset.hostname` | Hostname of the system where the SAP Web Dispatcher is running |
| `source` | `event.idm.read_only_udm.target.file.full_path` | The full path of the source log file |
| `clz_dir` | `event.idm.read_only_udm.additional.fields["clz_dir"]` | Directory context for log categorization |
| `clz_subdir` | `event.idm.read_only_udm.additional.fields["clz_subdir"]` | Sub-directory context for log categorization |
| `clzfilename` | `event.idm.read_only_udm.additional.fields["clz_filename"]` | Filename of the log being processed |
| `_raw[thread_id]` | `event.idm.read_only_udm.principal.process.pid` | The process thread ID extracted from the internal _raw message |
| `_raw[log_timestamp]` | `event.idm.read_only_udm.metadata.collected_timestamp` | The SAP-formatted timestamp extracted from the _raw payload |

### Log format 2

| Log field | UDM mapping | Logic |
| --- | --- | --- |
| `_time` | `event.idm.read_only_udm.metadata.event_timestamp` | Primary Unix timestamp indicating when the event occurred |
| `host` | `event.idm.read_only_udm.principal.hostname`, `event.idm.read_only_udm.principal.asset.hostname` | Hostname of the system where the SAP Web Dispatcher is running |
| `source` | `event.idm.read_only_udm.target.file.full_path` | The full path of the source log file |
| `clz_dir` | `event.idm.read_only_udm.additional.fields["clz_dir"]` | Directory context for log categorization |
| `clz_subdir` | `event.idm.read_only_udm.additional.fields["clz_subdir"]` | Sub-directory context for log categorization |
| `clzfilename` | `event.idm.read_only_udm.additional.fields["clz_filename"]` | Filename of the log being processed |
| `_raw[severity]` | `event.idm.read_only_udm.security_result.severity` | Indicates the severity (e.g., ERROR) |
| `_raw[sap_component]` | `event.idm.read_only_udm.target.resource.attribute.labels["sap_component"]` | The SAP component (e.g., ICR) where the error occurred |
| `_raw[system_id]` | `event.idm.read_only_udm.target.resource.attribute.labels["system_id"]` | The SAP System ID (SID) of the target backend |
| `_raw[target_url]` | `event.idm.read_only_udm.target.url` | The URL for which access was requested/denied |
| `_raw[response_code]` | `event.idm.read_only_udm.network.http.response_code` | HTTP Status code returned (e.g., 403) |
| `_raw[file]` | `event.idm.read_only_udm.security_result.detection_fields["file"]` | Source code file reporting the error |
| `_raw[line]` | `event.idm.read_only_udm.security_result.detection_fields["line"]` | Line number in the source code file |

### Log format 3

| Log field | UDM mapping | Logic |
| --- | --- | --- |
| `_time` | `event.idm.read_only_udm.metadata.event_timestamp` | Primary Unix timestamp indicating when the event occurred |
| `host` | `event.idm.read_only_udm.principal.hostname`, `event.idm.read_only_udm.principal.asset.hostname` | Hostname of the system where the SAP Web Dispatcher is running |
| `source` | `event.idm.read_only_udm.target.file.full_path` | The full path of the source log file |
| `clz_dir` | `event.idm.read_only_udm.additional.fields["clz_dir"]` | Directory context for log categorization |
| `clz_subdir` | `event.idm.read_only_udm.additional.fields["clz_subdir"]` | Sub-directory context for log categorization |
| `clzfilename` | `event.idm.read_only_udm.additional.fields["clz_filename"]` | Filename of the log being processed |
| `_raw[msg_start]` | `event.idm.read_only_udm.security_result.detection_fields["msg_start"]` | Descriptive start of the error message |
| `_raw[transaction_id]` | `event.idm.read_only_udm.security_result.detection_fields["transaction_id"]` | The SAP transaction ID (e.g., SICF) related to the event |
| `_raw[sap_code]` | `event.idm.read_only_udm.additional.fields["sap_code"]` | SAP Note or specific SAP internal code |
| `_raw[system_id]` | `event.idm.read_only_udm.target.resource.attribute.labels["system_id"]` | Identifies the ABAP backend system |
| `_raw[target_url]` | `event.idm.read_only_udm.target.url` | The URL being checked in the backend |

### Log format 4

| Log field | UDM mapping | Logic |
| --- | --- | --- |
| `thread_id` | `event.idm.read_only_udm.principal.process.pid` | Thread ID of the SAP ICM process that generated the log entry |
| `message` | `event.idm.read_only_udm.metadata.description` | Contains the raw log message |

### Log format 5

| Log field | UDM mapping | Logic |
| --- | --- | --- |
| `message` | `event.idm.read_only_udm.metadata.description` | Contains the raw log message |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/secops/sap-webdisp-udm-mapping (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The source page has no code block; the search above is adapted from the overview page's example.
- Source wording: the log format 4 row says "SAP ICM process" although the page is about the Web Dispatcher; kept as written.
- Ingestion of Web Dispatcher logs is in the `secops-for-sap` category (https://docs.cloud.google.com/sap/docs/secops/plan-log-ingestion).
- Adapted from the official docs: the UDM search example borrowed from the mapping overview uses `SAP_SECURITY_AUDIT` and `principal.user.userid`; it is reduced to `log_type = "SAP_WEBDISP"` because no single UDM field is mapped by all five Web Dispatcher formats.

## Related

- [udm-mapping-overview.md](./udm-mapping-overview.md)
- [sap-gateway-udm-mapping.md](./sap-gateway-udm-mapping.md)
