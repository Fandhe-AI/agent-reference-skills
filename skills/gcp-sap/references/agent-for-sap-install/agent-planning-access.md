---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/planning
---

# Google Cloud's Agent for SAP planning: authentication, IAM roles, metrics and support

Authentication and access requirements, Cloud Monitoring use, installation options and support for version 3.16 (latest) of Google Cloud's Agent for SAP. The agent supports all operating systems supported by SAP NetWeaver and SAP HANA (see the SAP NetWeaver and SAP HANA OS support pages at https://docs.cloud.google.com/sap/docs/netweaver-os-support and https://docs.cloud.google.com/sap/docs/sap-hana-os-support).

## Signature / Usage

Automatic installation: when you use the Google Cloud Terraform configuration files for SAP (https://docs.cloud.google.com/sap/docs/tf-for-sap), the agent is installed automatically to satisfy the SAP mandate to collect SAP Host Agent metrics. For manual installation, add the package repository and install (SLES 15 shown):

```bash
sudo zypper addrepo --refresh https://packages.cloud.google.com/yum/repos/google-cloud-sap-agent-sles15-x86_64 google-cloud-sap-agent
sudo zypper install google-cloud-sap-agent-VERSION_NUMBER.x86_64
```

## Options / Props

### Required IAM roles by feature

| Feature | Required IAM roles |
|---------|--------------------|
| SAP Host Agent metrics on Compute Engine | Compute Viewer (`roles/compute.viewer`): get and list Compute Engine resources without reading their data; Monitoring Viewer (`roles/monitoring.viewer`): view Cloud Monitoring data. On a Bare Metal Solution server the agent does not access Google Cloud APIs and needs no service account or permissions. |
| Workload Manager evaluation metrics | Workload Manager Insights Writer (`roles/workloadmanager.insightWriter`); with Secret Manager credentials (for example the SAP HANA database user password) also Secret Manager Secret Accessor (`roles/secretmanager.secretAccessor`). |
| Process Monitoring or SAP HANA monitoring metrics | `roles/compute.viewer`, `roles/monitoring.viewer`, Monitoring Metric Writer (`roles/monitoring.metricWriter`); with Secret Manager credentials also `roles/secretmanager.secretAccessor`. |
| Backint backup and recovery for SAP HANA | Storage Object Admin (`roles/storage.objectAdmin`); Cloud KMS CryptoKey Encrypter/Decrypter (`roles/cloudkms.cryptoKeyEncrypterDecrypter`) if a customer-managed encryption key encrypts the backups. |

### Access scopes when API access is limited on a compute instance

| Use | Minimum access scopes |
|-----|------------------------|
| SAP Host Agent metrics | Compute Engine: Read Only; Stackdriver Monitoring API: Read Only |
| Workload Manager evaluation metrics, or credentials from Secret Manager | Cloud Platform scope enabled |
| Process Monitoring or SAP HANA monitoring metrics | Write access to publish metric data; new instances get `https://www.googleapis.com/auth/monitoring.write` automatically |
| Backint backup and recovery | See the Backint configuration guide (Enable access to Cloud APIs and metadata servers) |

Compute Engine recommends allowing full access to all Cloud APIs and restricting access with the IAM permissions of the instance service account.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/planning (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-config-on-vm (the planning page has no code of its own).
- Service account: on a Compute Engine instance the agent uses the host instance's service account by default (a limited-role account or the Compute Engine default service account, which has broad permissions by default). If the agent does not run on a Compute Engine instance, create a service account with a JSON key (see the Bare Metal Solution configuration page) and establish connectivity to Google Cloud APIs with Private Google Access for on-premises hosts.
- Warning from the source: giving Secret Manager access to the Compute Engine default service account increases the security risk; create a single-purpose service account with the necessary permissions and limit users' shell access to compute instances.
- Metrics in Monitoring: Process Monitoring and SAP HANA monitoring metrics are sent as custom metric data through the Monitoring API (enabled by default in new projects); find them in Metrics Explorer; dashboard definitions are on GitHub and linked from the process monitoring and SAP HANA monitoring configuration guides; configure alert notifications in Monitoring.
- Codebase: the agent source is in the read-only GitHub repository `google-cloud-sap-agent` under GoogleCloudPlatform/sapagent.
- Support: contact Customer Care for Google Cloud infrastructure or services issues (support overview in the Google Cloud console); if the problem lies in your SAP systems you are referred to SAP Support. SAP tickets about Google Cloud infrastructure are transferred to component `BC-OP-LNX-GOOGLE` or `BC-OP-NT-GOOGLE`. Minimum support plan requirements: https://docs.cloud.google.com/sap/docs/getting-support and SAP Note [2456406 - SAP on Google Cloud Platform: Support Prerequisites](https://launchpad.support.sap.com/#/notes/2456406) (an SAP user account is required). Gather diagnostic information first, notably the agent's support bundle: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/getting-support-diag-info.
- IAM roles `roles/compute.viewer` belong to the gcp-compute skill, `roles/monitoring.*` to gcp-observability, `roles/secretmanager.*` and `roles/cloudkms.*` to gcp-security, `roles/storage.objectAdmin` to gcp-storage.

## Related

- [agent-planning-features.md](./agent-planning-features.md)
- [install-agent.md](./install-agent.md)
- [install-bms-configuration.md](./install-bms-configuration.md)
