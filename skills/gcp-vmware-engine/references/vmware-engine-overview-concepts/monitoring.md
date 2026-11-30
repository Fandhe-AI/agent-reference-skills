---
source: https://docs.cloud.google.com/vmware-engine/docs/concepts-monitoring
---

# VMware Engine monitoring and asset inventory

Methods to monitor VMware Engine private clouds and project resources: email notifications through Essential Contacts, Cloud Logging, Cloud Asset Inventory, Cloud Audit Logs, syslog forwarding, VMware Aria Operations, Cloud Monitoring (through a BindPlane standalone agent) and vCenter tools.

## Signature / Usage

### Forward syslog messages to a remote server

```bash
gcloud vmware private-clouds logging-servers create \
    my-logging-server --location=us-west2-a --project=my-project \
    --private-cloud=my-private-cloud --source-type=ESXI \
    --hostname=192.168.0.30 --protocol=UDP --port=514
```

### Choosing a method

1. Centralize infrastructure logs from VMware components in an external log system: forward syslog messages to a remote server.
2. Infrastructure and workload monitoring with proactive issue detection and troubleshooting recommendations: VMware Aria Operations.
3. Track resource usage, set alerts and get VM instance event notifications with a Google Cloud product: Cloud Monitoring. Metrics must first be forwarded from the private clouds by defining collectors, sources and destinations in BindPlane (standalone agent). Use predefined or custom Monitoring dashboards and alerts.
4. Otherwise: vCenter monitoring tools (performance, health, capacity, log-file alerts).

### Email alerts

The service sends emails to Essential Contacts in the matching notification categories. To add a contact (Console): **Essential Contacts**, select the organization, folder or project that contains the private cloud, **Add contact**, enter the email twice, choose **Notification categories**, **Save**.

### Cloud Logging

Service issues are logged in Cloud Logging, with severity conveying the issue level. Access the logs in Logs Explorer with the log name `projects/PROJECT_ID/logs/vmwareengine.googleapis.com%2Falerts`, or from the **Dashboard** page of the console. You can create log-based alerting policies.

### Asset inventory

Key VMware Engine resources are available through the Cloud Asset API and the Cloud Asset Inventory UI: PrivateCloud, Cluster, VMwareEngineNetwork, NetworkPeering, PrivateConnection, NetworkPolicy, ExternalAccessRule, ExternalAddress. They are also found with the global search bar of the Google Cloud console.

- **Search and visibility:** SearchAllResources, SearchAllIamPolicies, ListAssets, QueryAssets (SQL compatible with BigQuery SQL).
- **Monitoring and analysis:** ExportAssets (to Cloud Storage or BigQuery), BatchGetAssetsHistory, Feed (Pub/Sub real-time notifications of asset config changes).
- **IAM policy analysis:** AnalyzeIamPolicy, AnalyzeIamPolicyLongrunning (results to Cloud Storage or BigQuery). In the console, Policy Analyzer queries stop after one minute and show a banner if results are incomplete; export to BigQuery for more results. Visualize results is Preview.
- Resources are also subject to Cloud Audit Logging (administrator activities and access).

## Options / Props

### Essential Contacts email notifications

| VMware component | Essential Contacts notification category | Action owner |
| --- | --- | --- |
| VMware Engine node | `Technical` | `VMware Engine Service Operations` |
| VMware vCenter | `Technical` | `VMware Engine Service Operations` |
| VMware NSX Manager | `Technical` | `VMware Engine Service Operations` |
| VMware HCX | `Technical` | `VMware Engine Service Operations` |
| vSAN utilization | `Technical` | `Customer` |
| Cluster auto-scale | `Technical` | `Issue dependent` |
| Private cloud operations (create, delete, add and remove nodes) | `Technical` | `Issue dependent` |
| Stretched private cloud issues | `Technical` | `VMware Engine Service Operations` |

### Cloud Logging severity

| VMware component | Issue notification | Resolution notification | Action owner |
| --- | --- | --- | --- |
| VMware Engine node | `ALERT` | `NOTICE` | `VMware Engine Service Operations` |
| VMware vCenter | `CRITICAL` | `NOTICE` | `VMware Engine Service Operations` |
| VMware NSX Manager | `CRITICAL` | `NOTICE` | `VMware Engine Service Operations` |
| VMware HCX | `CRITICAL` | `NOTICE` | `VMware Engine Service Operations` |
| vSAN utilization | `ALERT` | `Not applicable` | `Customer` |
| Cluster auto-scale | `Issue dependent` | `Issue dependent` | `Issue dependent` |
| Private cloud operations (create, delete, add and remove nodes) | `Issue dependent` | `Issue dependent` | `Issue dependent` |
| Stretched private cloud issues | `ALERT` | `NOTICE` | `VMware Engine Service Operations` |

## Notes

- Source: https://docs.cloud.google.com/vmware-engine/docs/concepts-monitoring (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/vmware-engine/docs/concepts-asset-inventory-services (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/logging-servers/create (gcloud 593.0.0 help). The example sends logs over UDP, which is unencrypted; the help's `--protocol` accepts UDP, TCP, TLS, SSL, RELP.
- The automatic emails are a strict subset of the events available through Cloud Logging. Update Center (day-2 operations) also uses Essential Contacts and Cloud Logging.
- The source also shows Console steps and a decision-tree image.
- Distance: Cloud Logging, Cloud Monitoring and Cloud Audit Logs themselves are in `gcp-observability`; Cloud Asset Inventory and IAM Policy Analyzer are in `gcp-foundation`.

## Related

- [maintenance-updates.md](./maintenance-updates.md)
- [security.md](./security.md)
