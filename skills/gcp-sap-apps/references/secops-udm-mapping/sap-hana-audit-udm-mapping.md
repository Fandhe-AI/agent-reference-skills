---
source: https://docs.cloud.google.com/sap/docs/secops/sap-hana-audit-udm-mapping
---

# SAP HANA Audit UDM mapping: log formats 1 to 3

The `SAP_HANA_AUDIT` parser captures security-relevant events within the SAP HANA database, such as system configuration changes, user authorization modifications, and access to sensitive data. The source describes seven log formats plus additional field mappings; this page has formats 1 to 3 and `sap-hana-audit-udm-mapping-formats-4-7.md` has the rest.

## Signature / Usage

Snippet taken from https://docs.cloud.google.com/sap/docs/secops/udm-mapping-overview (a UDM search; replace the log type with `SAP_HANA_AUDIT` for this source):

```text
log_type = "SAP_SECURITY_AUDIT" and principal.user.userid = "ADMIN_USER"
```

## Options / Props

### Log format 1

| Log field | UDM mapping | Logic |
| --- | --- | --- |
| `column1[event_timestamp]` | `event.idm.read_only_udm.metadata.event_timestamp` | Primary timestamp indicating when the audited event actually occurred within the SAP HANA system |
| `column2[service_name]` | `event.idm.read_only_udm.target.application` | The event happens within a specific service component of the SAP HANA database. target.application denotes the application or service being interacted with |
| `column3[hostname_csv]` | `event.idm.read_only_udm.target.hostname` | Hostname of the system running the SAP HANA service, making it the target system |
| `column4[system_id]` | `event.idm.read_only_udm.target.resource.attribute.labels` | The SAP System ID (SID) is a key identifier for the target SAP instance |
| `column5[instance_number]` | `event.idm.read_only_udm.target.resource.attribute.labels` | Similar to SID, the instance number is a specific identifier for the target SAP instance, best stored as a label |
| `column6[port_number]` | `event.idm.read_only_udm.target.port` | TCP port number on the target hostname used by the service |
| `column7[database_name]` | `event.idm.read_only_udm.target.resource.name` | Name of the database being affected or accessed, which is a resource within the target system |
| `column8[client_ip_address]` | `event.idm.read_only_udm.principal.ip`, `event.idm.read_only_udm.principal.asset.ip` | The IP address of the entity initiating the request, which is the principal |
| `column9[client_name]` | `event.idm.read_only_udm.principal.hostname`, `event.idm.read_only_udm.principal.asset.hostname` | The hostname of the entity initiating the request |
| `column10[client_process_id]` | `event.idm.read_only_udm.principal.process.pid` | The process ID on the client system that initiated the action |
| `column11[client_port_number]` | `event.idm.read_only_udm.principal.port` | The source port used by the client |
| `column12[policy_name]` | `event.idm.read_only_udm.security_result.rule_name` | Names the specific audit policy in SAP that triggered the log |
| `column13[audit_level]` | `event.idm.read_only_udm.security_result.severity` | Severity of the audited event, which maps to UDM's severity levels |
| `column14[audit_action]` | `event.idm.read_only_udm.metadata.product_event_type` | The vendor-specific action being audited (e.g., CREATE TABLE) |
| `column15[session_user]` | `event.idm.read_only_udm.principal.user.userid` | The database user account used to establish the connection |
| `column16[target_schema]` | `event.idm.read_only_udm.target.resource.attribute.labels` | The schema within the database where the action is taking place |
| `column17[target_object]` | `event.idm.read_only_udm.target.resource.attribute.labels` | The name of the specific database object |
| `column22[action_status]` | `event.idm.read_only_udm.security_result.action_details`, `event.idm.read_only_udm.security_result.action` | `security_result.action` is set to "ALLOW" if value is "SUCCESSFUL" |
| `column29[executed_statement]` | `event.idm.read_only_udm.additional.fields` | Stores the raw SQL query because no standard UDM field exists for this purpose |
| `column30[session_id]` | `event.idm.read_only_udm.network.session_id` | The unique identifier for the database session |
| `column31[application_user_name]` | `event.idm.read_only_udm.principal.user.user_display_name` | Represents the OS user on the client side, potentially different from the DB user |
| `column36[xs_application_user_name]` | `event.idm.read_only_udm.additional.fields` | "XS Application User Name" refers to the user identity specifically within the context of an application running |
| `column37[application_name]` | `event.idm.read_only_udm.principal.application` | The name of the client application making the database request |
| `column38[statement_user_name]` | `event.idm.read_only_udm.additional.fields` | The database user context under which the SQL statement was actually executed |
| `_time` | `event.idm.read_only_udm.metadata.collected_timestamp` | When the log was ingested by the collection system |
| `source` | `event.idm.read_only_udm.observer.file.full_path` | Full path to the log file on the system reporting the log (the observer) |
| `host` | `event.idm.read_only_udm.observer.hostname` | Hostname of the machine where the log collection agent resides |
| `clz_dir` | `event.idm.read_only_udm.observer.resource.attribute.labels` | Customer-specific context about the log's organization. Mapped as a label |
| `clz_subdir` | `event.idm.read_only_udm.observer.resource.attribute.labels` | Customer-specific context about the log's organization. Mapped as a label |
| `clzfilename` | `event.idm.read_only_udm.observer.resource.attribute.labels` | Customer-specific context about the log's organization. Mapped as a label |
| `2024-06-17T23:21:22.488929+00:00 (time)` | `event.idm.read_only_udm.metadata.event_timestamp` | Header timestamp which is same as the timestamp in csv message |
| `sanitized53v029 (syslog_host)` | `event.idm.read_only_udm.intermediary.hostname` | The host where the SAP HANA process runs, acting as the intermediary system processing the request |
| `HDB_SYSTEMDB (process_name)` | `event.idm.read_only_udm.intermediary.application` | The database process name acting as the intermediary application or service |
| `25913 (pid)` | `event.idm.read_only_udm.intermediary.process.pid` | The PID of the intermediary database process |

### Log format 2

| Log field | UDM mapping | Logic |
| --- | --- | --- |
| `column1 [event_timestamp]` | `event.idm.read_only_udm.metadata.event_timestamp` | Primary timestamp indicating when the audited event actually occurred within the SAP HANA system |
| `column2 [service_name]` | `event.idm.read_only_udm.target.application` | The event happens within a specific service component of the SAP HANA database. target.application denotes the application or service being interacted with |
| `column3 [hostname_csv]` | `event.idm.read_only_udm.target.hostname` | Hostname of the system running the SAP HANA service, making it the target system |
| `column4 [system_id]` | `event.idm.read_only_udm.target.resource.attribute.labels` | The SAP System ID (SID) is a key identifier for the target SAP instance |
| `column5 [instance_number]` | `event.idm.read_only_udm.target.resource.attribute.labels` | Similar to SID, the instance number is a specific identifier for the target SAP instance, best stored as a label |
| `column6 [port_number]` | `event.idm.read_only_udm.target.port` | TCP port number on the target hostname used by the service |
| `column7 [client_ip_address]` | `event.idm.read_only_udm.principal.ip`, `event.idm.read_only_udm.principal.asset.ip` | The IP address of the entity initiating the request, which is the principal |
| `column8 [client_name]` | `event.idm.read_only_udm.principal.hostname`, `event.idm.read_only_udm.principal.asset.hostname` | The hostname of the entity initiating the request |
| `column9 [client_process_id]` | `event.idm.read_only_udm.principal.process.pid` | The process ID on the client system that initiated the action |
| `column10 [client_port_number]` | `event.idm.read_only_udm.principal.port` | The source port used by the client |
| `column11 [policy_name]` | `event.idm.read_only_udm.security_result.rule_name` | Names the specific audit policy in SAP that triggered the log |
| `column12 [audit_level]` | `event.idm.read_only_udm.security_result.severity` | Severity of the audited event, which maps to UDM's severity levels |
| `column13 [audit_action]` | `event.idm.read_only_udm.metadata.product_event_type` | The vendor-specific action being audited (e.g., CREATE TABLE) |
| `column14 [session_user]` | `event.idm.read_only_udm.principal.user.userid` | The database user account used to establish the connection |
| `column20 [target_user]` | `event.idm.read_only_udm.target.user.userid` | Name of the target user of the action |
| `column21 [action_status]` | `event.idm.read_only_udm.security_result.action_details`, `event.idm.read_only_udm.security_result.action` | `security_result.action` is set to "ALLOW" if value is "SUCCESSFUL" |
| `column27 [executed_statement]` | `event.idm.read_only_udm.additional.fields` | Stores the raw SQL query because no standard UDM field exists for this purpose |
| `column28 [session_id]` | `event.idm.read_only_udm.network.session_id` | The unique identifier for the database session |

### Log format 3

| Log field | UDM mapping | Logic |
| --- | --- | --- |
| `column1 [event_timestamp]` | `event.idm.read_only_udm.metadata.event_timestamp` | Primary timestamp indicating when the audited event actually occurred within the SAP HANA system |
| `column2 [service_name]` | `event.idm.read_only_udm.target.application` | The event happens within a specific service component of the SAP HANA database. target.application denotes the application or service being interacted with |
| `column3 [hostname_csv]` | `event.idm.read_only_udm.target.hostname` | Hostname of the system running the SAP HANA service, making it the target system |
| `column4 [system_id]` | `event.idm.read_only_udm.target.resource.attribute.labels` | The SAP System ID (SID) is a key identifier for the target SAP instance |
| `column5 [instance_number]` | `event.idm.read_only_udm.target.resource.attribute.labels` | Similar to SID, the instance number is a specific identifier for the target SAP instance, best stored as a label |
| `column6 [port_number]` | `event.idm.read_only_udm.target.port` | TCP port number on the target hostname used by the service |
| `column7 [database_name]` | `event.idm.read_only_udm.target.resource.name` | Name of the database being affected or accessed, which is a resource within the target system |
| `column8 [client_ip_address]` | `event.idm.read_only_udm.principal.ip`, `event.idm.read_only_udm.principal.asset.ip` | The IP address of the entity initiating the request, which is the principal |
| `column9 [client_name]` | `event.idm.read_only_udm.principal.hostname`, `event.idm.read_only_udm.principal.asset.hostname` | The hostname of the entity initiating the request |
| `column10 [client_process_id]` | `event.idm.read_only_udm.principal.process.pid` | The process ID on the client system that initiated the action |
| `column11 [client_port_number]` | `event.idm.read_only_udm.principal.port` | The source port used by the client |
| `column12 [policy_name]` | `event.idm.read_only_udm.security_result.rule_name` | Names the specific audit policy in SAP that triggered the log |
| `column13 [audit_level]` | `event.idm.read_only_udm.security_result.severity` | Severity of the audited event, which maps to UDM's severity levels |
| `column14 [audit_action]` | `event.idm.read_only_udm.metadata.product_event_type` | The vendor-specific action being audited (e.g., CREATE TABLE) |
| `column15 [session_user]` | `event.idm.read_only_udm.principal.user.userid` | The database user account used to establish the connection |
| `column16 [target_schema]` | `event.idm.read_only_udm.target.resource.attribute.labels` | The schema within the database where the action is taking place |
| `column17 [target_object]` | `event.idm.read_only_udm.target.resource.attribute.labels` | The name of the specific database object |
| `column22 [action_status]` | `event.idm.read_only_udm.security_result.action_details`, `event.idm.read_only_udm.security_result.action` | `security_result.action` is set to "ALLOW" if value is "SUCCESSFUL" |
| `column29 [executed_statement1]` | `event.idm.read_only_udm.additional.fields` | Stores the raw SQL query because no standard UDM field exists for this purpose |
| `column30 [executed_statement2]` | `event.idm.read_only_udm.additional.fields` | Stores the raw SQL query because no standard UDM field exists for this purpose |
| `column32 [session_id]` | `event.idm.read_only_udm.network.session_id` | The unique identifier for the database session |
| `column33 [application_user_name]` | `event.idm.read_only_udm.principal.user.user_display_name` | Represents the OS user on the client side, potentially different from the DB user |
| `column38 [xs_application_user_name]` | `event.idm.read_only_udm.additional.fields` | "XS Application User Name" refers to the user identity specifically within the context of an application running |
| `column39 [application_name]` | `event.idm.read_only_udm.principal.application` | The name of the client application making the database request |
| `column40 [statement_user_name]` | `event.idm.read_only_udm.additional.fields` | The database user context under which the SQL statement was actually executed |
| `_time` | `event.idm.read_only_udm.metadata.collected_timestamp` | When the log was ingested by the collection system |
| `source` | `event.idm.read_only_udm.observer.file.full_path` | Full path to the log file on the system reporting the log (the observer) |
| `host` | `event.idm.read_only_udm.observer.hostname` | Hostname of the machine where the log collection agent resides |
| `clz_dir` | `event.idm.read_only_udm.observer.resource.attribute.labels` | Customer-specific context about the log's organization. Mapped as a label |
| `clz_subdir` | `event.idm.read_only_udm.observer.resource.attribute.labels` | Customer-specific context about the log's organization. Mapped as a label |
| `clzfilename` | `event.idm.read_only_udm.observer.resource.attribute.labels` | Customer-specific context about the log's organization. Mapped as a label |
| `2024-06-17T23:21:23.570507+00:00(time)` | `event.idm.read_only_udm.metadata.event_timestamp` | Header timestamp which is same as the timestamp in csv message |
| `sanitized53v029(syslog_host)` | `event.idm.read_only_udm.intermediary.hostname` | The host where the SAP HANA process runs, acting as the intermediary system processing the request |
| `HDB_TENANTDB (process_name)` | `event.idm.read_only_udm.intermediary.application` | The database process name acting as the intermediary application or service |
| `28699(pid)` | `event.idm.read_only_udm.intermediary.process.pid` | The PID of the intermediary database process |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/secops/sap-hana-audit-udm-mapping (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The source page has no code block. The borrowed search is the overview page's example and is shown verbatim, with its log type `SAP_SECURITY_AUDIT`, not `SAP_HANA_AUDIT`.
- The log field names such as `2024-06-17T23:21:22.488929+00:00 (time)` and `sanitized53v029 (syslog_host)` are sample values the source uses as row labels; they are kept as written.
- Ingestion of SAP HANA Audit logs (syslog or `audit_log_backup.csv`) is in the `secops-for-sap` category (https://docs.cloud.google.com/sap/docs/secops/plan-log-ingestion). SAP HANA itself is covered by the `gcp-sap` skill.

## Related

- [sap-hana-audit-udm-mapping-formats-4-7.md](./sap-hana-audit-udm-mapping-formats-4-7.md)
- [udm-mapping-overview.md](./udm-mapping-overview.md)
