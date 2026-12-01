---
source: https://docs.cloud.google.com/sap/docs/secops/detect-sap-threats
---

# Detect and investigate threats in SAP logs

After SAP logs are ingested into Google SecOps you can search normalized SAP events and deploy SAP-specific YARA-L detection rules. Google hosts the SAP YARA-L rules in official Google SecOps GitHub repositories. Workflow: search and filter SAP logs, import detection rules from GitHub, manage and customize them, investigate SAP-related cases.

## Signature / Usage

### Search and filter SAP logs

- UDM search: Investigation > Search, filter by log type, for example `metadata.log_type = "SAP_SECURITY_AUDIT"` (https://docs.cloud.google.com/chronicle/docs/investigation/udm-search).
- Raw log search with strings or regular expressions (https://docs.cloud.google.com/chronicle/docs/investigation/search-raw-logs).
- Aggregations to find anomalies across large SAP datasets (https://docs.cloud.google.com/chronicle/docs/investigation/statistics-aggregations-in-udm-search).

### Import detection rules from GitHub

1. Go to the Google SecOps Detection Rules repository (https://github.com/chronicle/detection-rules).
2. In `rules/community/sap` download the SAP YARA-L rule files (`.yaral`). They detect threats such as unauthorized configuration changes, privilege escalation and RFC abuse.
3. In Google SecOps: Detection > Rules and Detections > Rules Editor, click the add (+) icon, paste the YARA-L content and click Save as new.

### Customize rules in the Rules Editor

Common edits: filter events by SAP transaction codes (TCODEs), exclude authorized activity from service accounts, administrative users or maintenance windows, and adjust the `match` or `duration` values in multi-event rules. To exclude activity of a maintenance account add this condition to the `events` section of the rule and replace `MAINTENANCE_USER` with the SAP user name:

```text
$event.principal.user.userid != "MAINTENANCE_USER"
```

To exclude all authorized administrators from the `SAP_ADMIN_USERS` data table:

```text
not $event.principal.user.userid in %SAP_ADMIN_USERS
```

### Investigate cases

An alert means a YARA-L rule matched activity in your SAP logs; a case groups related alerts. Response > Cases; filter by Priority, Status or search for SAP-specific alerts (for example `SAP`). Views: Case overview (Gemini case summary, metadata, alerts), Case wall (timeline, analyst notes, artifacts, executed SOAR playbook actions) and Alert view (the UDM events and rule name that triggered the alert; customize columns to show SAP-specific UDM fields). Gemini generates a case summary with a threat description, recommended investigation steps and suggested remediation actions.

## Options / Props

### Rule operational states

| State | Description |
| --- | --- |
| Detecting | Evaluates incoming logs against the rule and generates detections; enable for all imported SAP rules that apply to your landscape |
| Alerting | Promotes detections to formal alerts; the SOAR engine uses alerts to create and group cases |
| Risk scoring | Assigns a risk score to entities involved in a detection so you can prioritize high-risk users or SAP systems |

Google SecOps disables imported YARA-L rules by default.

### Data tables used by SAP rules (Investigation > Data Tables)

| Table | Content |
| --- | --- |
| `SAP_ADMIN_USERS` | SAP user names of authorized Basis administrators who perform routine maintenance |
| `production_systems` | SAP System IDs (SIDs), such as `PRD` or `DS4`, of your production environments |
| `sensitive_abap_programs` | Custom or standard ABAP programs and reports that need heightened execution monitoring |
| `sensitive_roles` and `sensitive_tables` | Critical SAP components that trigger alerts when accessed |

Some rules only work as expected after their data tables are populated; see the documentation or comments in the rule file on GitHub.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/secops/detect-sap-threats (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The two conditions are fragments of YARA-L rules (not complete rules), so they are tagged `text`.
- The source also shows the Google SecOps console click-paths; the Google SecOps product itself (rules, SOAR, Gemini) is documented at https://docs.cloud.google.com/chronicle/docs/secops/secops-overview and is outside this skill.
- Excluding authorized administrators or a maintenance user suppresses detections for those accounts; keep the data table and the account list reviewed.
- The UDM fields available in SAP events are in the `secops-udm-mapping` category (https://docs.cloud.google.com/sap/docs/secops/udm-mapping-overview).

## Related

- [overview-and-planning.md](./overview-and-planning.md)
- [configure-sap-response-integration.md](./configure-sap-response-integration.md)
- [troubleshooting.md](./troubleshooting.md)
