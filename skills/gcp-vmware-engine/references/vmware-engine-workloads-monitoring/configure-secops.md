---
source: https://docs.cloud.google.com/vmware-engine/docs/howto-configure-secops
---

# Configure Google Security Operations with VMware Engine

How to configure Google Security Operations (Google SecOps) to detect, investigate and respond to threats for VMs running on VMware Engine, and to analyze telemetry from your VMware infrastructure and other supported Google Cloud services. The guide has three steps: forward workload system logs, create custom rules, forward Google Cloud logs.

## Signature / Usage

### Forward workload system logs

Run an OpenTelemetry BindPlane agent inside the workload VMs.

1. Follow the Bindplane agent "before you begin" instructions to install the agent and download the Google SecOps ingestion authentication file (from the Google SecOps portal).
2. Verify the firewall configuration so relevant ports are open.
3. Install the Bindplane agent for Linux or Windows.
4. Configure the agent: the **Receiver** section specifies which logs the agent collects; the **Exporter** section specifies the destination. This task uses the Google SecOps exporter, which sends logs directly to the Google SecOps ingestion API.
5. Use the additional log collection configuration samples; the source gives an OpenTelemetry Collector example collecting Windows Event Logs (Application, Security, System).
6. Restart the collector and verify that logs are populated in the Google SecOps dashboard.

### Forward Google Cloud logs (direct ingestion)

1. Set up logs by following the "Ingest Google Cloud data to Google SecOps" steps.
2. Enable **ingest and analyze data** from Cloud Logging under the **Global Ingestion Settings** tab.
3. Review the list of supported Google Cloud services for log ingestion.
4. Modify the default export filter under the **Export Filter Settings** tab. The source's example filter:

```text
log_id("dns.googleapis.com/dns_queries") OR log_id("cloudaudit.googleapis.com/activity") OR log_id("cloudaudit.googleapis.com/system_event") OR
( log_id("cloudaudit.googleapis.com/data_access")
AND NOT protoPayload.methodName =~ "^storage.(buckets|objects).(get|list)$"
AND NOT protoPayload.request.cmd = "select" ) OR
log_id("cloudaudit.googleapis.com/policy") OR
log_id("cloudaudit.googleapis.com/access_transparency") OR
log_id("compute.googleapis.com/nat_flows") OR
log_id("compute.googleapis.com/firewall") OR
log_id("requests") OR
logName =~ "^projects/[\w-]+/logs/syslog$" OR
logName =~ "^projects/[\w-]+/logs/authlog$" OR
log_id("securelog") OR
log_id("sysmon.raw") OR
logName =~ "^projects/[\w-]+/logs/windows_event_log$" OR
log_id("windows_event_log") OR
log_id("events") OR
log_id("stdout") OR
log_id("stderr") OR
log_id("audit_log") OR
log_id("recaptchaenterprise.googleapis.com/assessment") OR
log_id("recaptchaenterprise.googleapis.com/annotation") OR
log_id("cloudaudit.googleapis.com/activity")
```

### Custom rules

Google SecOps provides default curated rules and detections. You can create custom rules to generate alerts for a specific environment, and use multiple event rules to track and correlate related security events over time to identify complex attack patterns.

## Notes

- The source's OpenTelemetry Collector example (about 90 lines) is omitted from this page. It embeds a service-account credentials JSON in the exporter `creds` field (placeholder-style values in the source) and shows the pattern of a `chronicle` exporter with `customer_id`, `endpoint` and `ingestion_labels`; keep such ingestion credentials out of source control and protect the authentication file you download from the portal.
- The export filter ingests Cloud Audit Logs, DNS query, NAT flow and firewall logs; the filter selects what is sent to Google SecOps and therefore what leaves Cloud Logging, so review it against your data policies.
- VMware Engine itself is excluded from the Google Cloud log sources in this guide ("excluding VMware Engine in this specific context").
- The source also shows portal navigation steps; Google SecOps configuration is documented in its own product documentation.
- Cloud Logging and sinks are covered by `gcp-observability`; related security services by `gcp-security`.
- Source: https://docs.cloud.google.com/vmware-engine/docs/howto-configure-secops (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [monitoring-standalone-agent.md](./monitoring-standalone-agent.md)
- [forward-syslog.md](./forward-syslog.md)
