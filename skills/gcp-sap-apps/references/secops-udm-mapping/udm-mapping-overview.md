---
source: https://docs.cloud.google.com/sap/docs/secops/udm-mapping-overview
---

# SAP to UDM field mapping reference: overview and SAP ICM

Google SecOps for SAP uses SAP-specific standard parsers within Google SecOps to transform raw SAP logs into the Unified Data Model (UDM) format automatically. This page lists the parser and ingestion label of each SAP log source and holds the SAP ICM mapping (the ICM mapping page is merged here); field-level mappings of the other log sources are on their own pages.

## Signature / Usage

### Use UDM in searches

To filter SAP events when searching in Google SecOps, use the `log_type` filter to narrow your results:

```text
log_type = "SAP_SECURITY_AUDIT" and principal.user.userid = "ADMIN_USER"
```

The other SAP pages write the same filter as `metadata.log_type = "SAP_ICM"` (for example in `secops-for-sap`: `metadata.log_type = "SAP_SECURITY_AUDIT"`). The sources do not explain the difference between the two forms and neither was verified here; both are kept as written.

## Options / Props

### Parsers and ingestion labels

| Log source | Parser and ingestion label | What it captures | Mapping page |
| --- | --- | --- | --- |
| SAP HANA Audit | `SAP_HANA_AUDIT` | Security-relevant events within the SAP HANA database, such as system configuration changes, user authorization modifications, and access to sensitive data | [sap-hana-audit-udm-mapping.md](./sap-hana-audit-udm-mapping.md) (log formats 1 to 3); [sap-hana-audit-udm-mapping-formats-4-7.md](./sap-hana-audit-udm-mapping-formats-4-7.md) (formats 4 to 7 and additional fields) |
| SAP Change Document | `SAP_CHANGE_DOCUMENT` | Changes made to business objects in SAP systems, including creations, modifications, and deletions of data | [sap-change-document-udm-mapping.md](./sap-change-document-udm-mapping.md) |
| SAP Web Dispatcher | `SAP_WEBDISP` | HTTP and HTTPS traffic through the SAP Web Dispatcher, giving visibility into external access to SAP web services and applications | [sap-webdisp-udm-mapping.md](./sap-webdisp-udm-mapping.md) |
| SAP Security Audit | `SAP_SECURITY_AUDIT` | Security-critical events at the SAP application level, such as user logins, failed logon attempts, transaction executions, and report starts | [sap-security-audit-udm-mapping.md](./sap-security-audit-udm-mapping.md) |
| SAP Gateway | `SAP_GATEWAY` | Communication between SAP systems and external applications through the SAP Gateway, logging connection attempts and security-related errors | [sap-gateway-udm-mapping.md](./sap-gateway-udm-mapping.md) |
| SAP ICM | `SAP_ICM` | Details of web-based communication (HTTP, HTTPS, SMTP) between the SAP Application Server and the internet | this page |

### SAP ICM field mapping

The `SAP_ICM` parser captures events of the SAP Internet Communication Manager (ICM), which handles HTTP, HTTPS, and SMTP requests for the SAP NetWeaver Application Server.

| Log field | UDM mapping | Logic |
| --- | --- | --- |
| `thread_id` | `event.idm.read_only_udm.principal.process.pid` | Thread ID of the SAP ICM process that generated the log entry |
| `message` | `event.idm.read_only_udm.metadata.description` | Contains the raw log message |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/secops/udm-mapping-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/secops/sap-icm-udm-mapping (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Google SecOps and its UDM are documented at https://docs.cloud.google.com/chronicle/docs/event-processing/udm-overview and are outside this skill.
- Source inconsistency: this page's search example filters with `log_type = "SAP_SECURITY_AUDIT"`, while the ingestion pages (`secops-for-sap`: `detect-sap-threats.md`, `collector-config-and-ingestion.md`) use `metadata.log_type = "..."`.
- How logs are ingested and which `log_type` each source uses are in the `secops-for-sap` category (https://docs.cloud.google.com/sap/docs/secops/plan-log-ingestion).

## Related

- [sap-hana-audit-udm-mapping.md](./sap-hana-audit-udm-mapping.md)
- [sap-hana-audit-udm-mapping-formats-4-7.md](./sap-hana-audit-udm-mapping-formats-4-7.md)
- [sap-change-document-udm-mapping.md](./sap-change-document-udm-mapping.md)
- [sap-webdisp-udm-mapping.md](./sap-webdisp-udm-mapping.md)
- [sap-security-audit-udm-mapping.md](./sap-security-audit-udm-mapping.md)
- [sap-gateway-udm-mapping.md](./sap-gateway-udm-mapping.md)
