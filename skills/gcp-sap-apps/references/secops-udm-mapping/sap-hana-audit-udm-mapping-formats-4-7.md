---
source: https://docs.cloud.google.com/sap/docs/secops/sap-hana-audit-udm-mapping
---

# SAP HANA Audit UDM mapping: log formats 4 to 7 and additional fields

Continuation of `sap-hana-audit-udm-mapping.md` for the `SAP_HANA_AUDIT` parser: log formats 4 to 7 (formats 4, 5 and 7 carry fields added by Bindplane enrichment) and the additional field mappings.

## Signature / Usage

Snippet taken from https://docs.cloud.google.com/sap/docs/secops/udm-mapping-overview (a UDM search; replace the log type with `SAP_HANA_AUDIT` for this source):

```text
log_type = "SAP_SECURITY_AUDIT" and principal.user.userid = "ADMIN_USER"
```

## Options / Props

### Log format 4

| Log field | UDM mapping | Logic |
| --- | --- | --- |
| `appname` | `event.idm.read_only_udm.additional.fields` | Enrichment from BindPlane as discussed with the SAP team; there is no formal explanation for "appname", hence mapped to additional |
| `hostname` | `event.idm.read_only_udm.additional.fields` | Enrichment from BindPlane as discussed with the SAP team; there is no formal explanation for "hostname", hence mapped to additional |
| `message` | `event.idm.read_only_udm.metadata.description` | Extracted CSV fields from the message field |
| `priority` | `event.idm.read_only_udm.additional.fields` | Enrichment from BindPlane as discussed with the SAP team; there is no formal explanation for "priority", hence mapped to additional |
| `proc_id` | `event.idm.read_only_udm.additional.fields` | Enrichment from BindPlane as discussed with the SAP team; there is no formal explanation for "proc_id", hence mapped to additional |
| `facility` | `event.idm.read_only_udm.additional.fields` | Enrichment from BindPlane as discussed with the SAP team; there is no formal explanation for "facility", hence mapped to additional |
| `column1[event_timestamp]` | `event.idm.read_only_udm.metadata.event_timestamp` | Primary timestamp indicating when the audited event actually occurred within the SAP HANA system |
| `column2[service_name]` | `event.idm.read_only_udm.target.application` | Service component of the SAP HANA database where the event happens |
| `column3[hostname_csv]` | `event.idm.read_only_udm.target.hostname` | Hostname of the system running the SAP HANA service, the target system |
| `column4[system_id]` | `event.idm.read_only_udm.target.resource.attribute.labels` | The SAP System ID (SID) of the target SAP instance |
| `column5[instance_number]` | `event.idm.read_only_udm.target.resource.attribute.labels` | Instance number of the target SAP instance, stored as a label |
| `column6[port_number]` | `event.idm.read_only_udm.target.port` | TCP port number on the target hostname used by the service |
| `column7[database_name]` | `event.idm.read_only_udm.target.resource.name` | Name of the database being affected or accessed |
| `column8[client_ip_address]` | `event.idm.read_only_udm.principal.ip`, `event.idm.read_only_udm.principal.asset.ip` | IP address of the entity initiating the request, the principal |
| `column9[client_name]` | `event.idm.read_only_udm.principal.hostname`, `event.idm.read_only_udm.principal.asset.hostname` | Hostname of the entity initiating the request |
| `column10[client_process_id]` | `event.idm.read_only_udm.principal.process.pid` | Process ID on the client system that initiated the action |
| `column11[client_port_number]` | `event.idm.read_only_udm.principal.port` | Source port used by the client |
| `column12[policy_name]` | `event.idm.read_only_udm.security_result.rule_name` | Names the audit policy in SAP that triggered the log |
| `column13[audit_level]` | `event.idm.read_only_udm.security_result.severity` | Severity of the audited event, mapped to UDM's severity levels |
| `column14[audit_action]` | `event.idm.read_only_udm.metadata.product_event_type` | The vendor-specific action being audited (e.g., CREATE TABLE) |
| `column15[session_user]` | `event.idm.read_only_udm.principal.user.userid` | The database user account used to establish the connection |
| `column21[target_user]` | `event.idm.read_only_udm.target.user.userid` | Name of the target user of the action |
| `column22[action_status]` | `event.idm.read_only_udm.security_result.action_details`, `event.idm.read_only_udm.security_result.action` | `security_result.action` is set to "ALLOW" if value is "SUCCESSFUL" |
| `column30[session_id]` | `event.idm.read_only_udm.network.session_id` | The unique identifier for the database session |
| `column31[application_user_name]` | `event.idm.read_only_udm.principal.user.user_display_name` | The OS user on the client side, potentially different from the DB user |
| `column36[xs_application_user_name]` | `event.idm.read_only_udm.additional.fields` | User identity specifically within the context of an application running |
| `column37[application_name]` | `event.idm.read_only_udm.principal.application` | Name of the client application making the database request |
| `column38[statement_user_name]` | `event.idm.read_only_udm.additional.fields` | Database user context under which the SQL statement was actually executed |

### Log format 5

| Log field | UDM mapping | Logic |
| --- | --- | --- |
| `appname` | `event.idm.read_only_udm.additional.fields` | Enrichment from BindPlane; no formal explanation, hence mapped to additional |
| `hostname` | `event.idm.read_only_udm.additional.fields` | Enrichment from BindPlane; no formal explanation, hence mapped to additional |
| `message` | `event.idm.read_only_udm.metadata.description` | Mapped to description when the message does not contain CSV data |
| `priority` | `event.idm.read_only_udm.additional.fields` | Enrichment from BindPlane; no formal explanation, hence mapped to additional |
| `proc_id` | `event.idm.read_only_udm.additional.fields` | Enrichment from BindPlane; no formal explanation, hence mapped to additional |
| `facility` | `event.idm.read_only_udm.additional.fields` | Enrichment from BindPlane; no formal explanation, hence mapped to additional |

### Log format 6

| Log field | UDM mapping | Logic |
| --- | --- | --- |
| `_time` | `event.idm.read_only_udm.metadata.collected_timestamp` | When the log was ingested by the collection system |
| `source` | `event.idm.read_only_udm.observer.file.full_path` | Full path to the log file on the system reporting the log (the observer) |
| `host` | `event.idm.read_only_udm.observer.hostname` | Hostname of the machine where the log collection agent resides |
| `clz_dir` | `event.idm.read_only_udm.observer.resource.attribute.labels` | Customer-specific context about the log's organization. Mapped as a label |
| `clz_subdir` | `event.idm.read_only_udm.observer.resource.attribute.labels` | Customer-specific context about the log's organization. Mapped as a label |
| `clzfilename` | `event.idm.read_only_udm.observer.resource.attribute.labels` | Customer-specific context about the log's organization. Mapped as a label |
| `2026-03-05T14:55:29.728423+00:00` | `event.idm.read_only_udm.metadata.event_timestamp` | Header timestamp |
| `hec45v300257(principal_hostname)` | `event.idm.read_only_udm.principal.hostname`, `event.idm.read_only_udm.principal.asset.hostname` | Hostname of the system where the event described in _raw originated, which is running the ldapsearch command |
| `ldapsearch(principal_application)` | `event.idm.read_only_udm.principal.application` | Name of the application or process that generated the log message within the _raw string |
| `message repeated 2 times: [ DIGEST-MD5 common mech free] (desc)` | `event.idm.read_only_udm.metadata.description` | Free-text message content from the ldapsearch output in the _raw string |

### Log format 7

| Log field | UDM mapping | Logic |
| --- | --- | --- |
| `appname` | `event.idm.read_only_udm.additional.fields` | Enrichment from BindPlane; no formal explanation, hence mapped to additional |
| `hostname` | `event.idm.read_only_udm.additional.fields` | Enrichment from BindPlane; no formal explanation, hence mapped to additional |
| `priority` | `event.idm.read_only_udm.additional.fields` | Enrichment from BindPlane; no formal explanation, hence mapped to additional |
| `proc_id` | `event.idm.read_only_udm.additional.fields` | Enrichment from BindPlane; no formal explanation, hence mapped to additional |
| `facility` | `event.idm.read_only_udm.additional.fields` | Enrichment from BindPlane; no formal explanation, hence mapped to additional |
| `column1[event_timestamp]` | `event.idm.read_only_udm.metadata.event_timestamp` | Primary timestamp indicating when the audited event actually occurred within the SAP HANA system |
| `column2[service_name]` | `event.idm.read_only_udm.target.application` | Service component of the SAP HANA database where the event happens |
| `column3[hostname_csv]` | `event.idm.read_only_udm.target.hostname` | Hostname of the system running the SAP HANA service, the target system |
| `column4[system_id]` | `event.idm.read_only_udm.target.resource.attribute.labels` | The SAP System ID (SID) of the target SAP instance |
| `column5[instance_number]` | `event.idm.read_only_udm.target.resource.attribute.labels` | Instance number of the target SAP instance, stored as a label |
| `column6[port_number]` | `event.idm.read_only_udm.target.port` | TCP port number on the target hostname used by the service |
| `column7[database_name]` | `event.idm.read_only_udm.target.resource.name` | Name of the database being affected or accessed |
| `column8[client_ip_address]` | `event.idm.read_only_udm.principal.ip`, `event.idm.read_only_udm.principal.asset.ip` | IP address of the entity initiating the request, the principal |
| `column9[client_name]` | `event.idm.read_only_udm.principal.hostname`, `event.idm.read_only_udm.principal.asset.hostname` | Hostname of the entity initiating the request |
| `column10[client_process_id]` | `event.idm.read_only_udm.principal.process.pid` | Process ID on the client system that initiated the action |
| `column11[client_port_number]` | `event.idm.read_only_udm.principal.port` | Source port used by the client |
| `column12[policy_name]` | `event.idm.read_only_udm.security_result.rule_name` | Names the audit policy in SAP that triggered the log |
| `column13[audit_level]` | `event.idm.read_only_udm.security_result.severity` | Severity of the audited event, mapped to UDM's severity levels |
| `column14[audit_action]` | `event.idm.read_only_udm.metadata.product_event_type` | The vendor-specific action being audited (e.g., CREATE TABLE) |
| `column21[target_user]` | `event.idm.read_only_udm.target.user.userid` | Name of the target user of the action |
| `column22[action_status]` | `event.idm.read_only_udm.security_result.action_details`, `event.idm.read_only_udm.security_result.action` | `security_result.action` is set to "ALLOW" if value is "SUCCESSFUL" |
| `column27[new_value]` | `event.idm.read_only_udm.target.resource.attribute.labels` | The new value of the changed parameter, under labels |
| `column28[comment]` | `event.idm.read_only_udm.security_result.description` | Additional information about the event, especially failures |
| `column31[application_user_name]` | `event.idm.read_only_udm.principal.user.user_display_name` | The OS user on the client side, potentially different from the DB user |
| `column37[application_name]` | `event.idm.read_only_udm.principal.application` | Name of the client application making the database request |
| `column38[statement_user_name]` | `event.idm.read_only_udm.additional.fields` | Database user context under which the SQL statement was actually executed |

### Additional Fields mappings

| Log field | UDM mapping | Logic |
| --- | --- | --- |
| `column18[privilege_name]` | `event.idm.read_only_udm.security_result.detection_fields` | Name of the database privilege being acted upon (e.g., SELECT, INSERT, DELETE); actions on specific permissions are detailed in the security_result |
| `column19[grantable]` | `event.idm.read_only_udm.security_result.detection_fields` | Indicates if a privilege was granted with the ADMIN/GRANT option |
| `column20[role_name]` | `event.idm.read_only_udm.target.resource.attribute.roles` | Repeated field that associates the role with the target database resource |
| `column23[component]` | `event.idm.read_only_udm.target.resource.attribute.labels` | Name of the file being targeted |
| `column24[section]` | `event.idm.read_only_udm.target.resource.attribute.labels` | Section within a configuration file |
| `column25[parameter]` | `event.idm.read_only_udm.target.resource.attribute.labels` | Specific parameter name within a configuration section |
| `column26[old_value]` | `event.idm.read_only_udm.target.resource.attribute.labels` | The old value of the changed parameter, under labels |
| `column32[role_schema_name]` | `event.idm.read_only_udm.additional.fields` | Schema to which the database role belongs; no dedicated UDM field, so `additional.fields` |
| `column33[grantee_schema_name]` | `event.idm.read_only_udm.target.resource.attribute.labels` | Schema to which the "Target Principal" belongs, placed as a label |
| `column34[origin_database_name]` | `event.idm.read_only_udm.src.resource.name` | For cross-database queries, the source database; the `src` noun is used for the origin of the data or connection |
| `column35[origin_user_name]` | `event.idm.read_only_udm.src.user.userid` | The user in the origin database initiating the cross-database query |
| `column39[create_time]` | `event.idm.read_only_udm.additional.fields` | Specific to XSA events; the event time on the client side, which might differ from the main `event_timestamp` |
| `column40[xsa_message_ip]` | `event.idm.read_only_udm.additional.fields` | IP address related to the XSA event |
| `column41[xsa_tenant]` | `event.idm.read_only_udm.additional.fields` | XSA-specific tenant identifier |
| `column42[xsa_uuid]` | `event.idm.read_only_udm.metadata.product_log_id` | Unique identifier for the XSA audit log message |
| `column43[xsa_channel]` | `event.idm.read_only_udm.additional.fields` | XSA-specific field |
| `column44[xsa_attachment_id]` | `event.idm.read_only_udm.additional.fields` | XSA-specific field |
| `column45[xsa_attachment_name]` | `event.idm.read_only_udm.additional.fields` | XSA-specific field |
| `column46[xsa_organization_id]` | `event.idm.read_only_udm.additional.fields` | XSA-specific field |
| `column47[xsa_space_id]` | `event.idm.read_only_udm.additional.fields` | XSA-specific field |
| `column48[xsa_instance_id]` | `event.idm.read_only_udm.additional.fields` | XSA-specific field |
| `column49[xsa_binding_id]` | `event.idm.read_only_udm.additional.fields` | XSA-specific field |
| `column50[xsa_object]` | `event.idm.read_only_udm.additional.fields` | XSA-specific field |
| `column51[xsa_data_subject]` | `event.idm.read_only_udm.additional.fields` | XSA-specific field |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/secops/sap-hana-audit-udm-mapping (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The source page has no code block. The borrowed search is the overview page's example and is shown verbatim, with its log type `SAP_SECURITY_AUDIT`, not `SAP_HANA_AUDIT`.
- Some Logic cells are shortened from the source's wording (for example the repeated BindPlane enrichment explanation and the repeated per-column rationale for XSA fields); the UDM mapping column is unchanged. See the official page for the full explanations.
- Format 6 rows show sample values from an `ldapsearch` message as the source writes them.

## Related

- [sap-hana-audit-udm-mapping.md](./sap-hana-audit-udm-mapping.md)
- [udm-mapping-overview.md](./udm-mapping-overview.md)
