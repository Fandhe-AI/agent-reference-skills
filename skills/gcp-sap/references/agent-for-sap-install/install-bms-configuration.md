---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-config-on-bms
---

# Configure Google Cloud's Agent for SAP on a Bare Metal Solution server

Configuration steps that follow the package installation of version 3.16 (latest) of Google Cloud's Agent for SAP on a Bare Metal Solution server: set `bare_metal`, add the `cloud_properties` section, restart the agent, and set up the IAM service account the agent uses to reach Google Cloud resources. The same service account and key setup is the source's guide for backing up SAP HANA databases in an on-premises environment with the Backint feature.

## Signature / Usage

### Edit the configuration file

The Linux configuration file is `/etc/google-cloud-sap-agent/configuration.json` (it can alternatively be changed with the agent's configuration commands, https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/config-commands):

```text
/etc/google-cloud-sap-agent/configuration.json
```

Modify or add these parameters, save the file, then restart the agent:

- In the first section: `bare_metal` set to `true`.
- Add a `cloud_properties` section with `project_id` (your Google Cloud project), `instance_name` (the name of your Bare Metal Solution server) and `region` (the region of your server).

```bash
sudo systemctl restart google-cloud-sap-agent
```

### Default configuration file on Bare Metal Solution

```json
{
  "provide_sap_host_agent_metrics": true,
  "bare_metal": true,
  "log_level": "INFO",
  "log_to_cloud": true,
  "collection_configuration": {
    "collect_workload_validation_metrics": true,
    "collect_process_metrics": false
  },
  "discovery_configuration": {
    "enable_discovery": true,
    "enable_workload_discovery": true
  },
  "hana_monitoring_configuration": {
    "enabled": false
  }
}
```

### Validate the agent

```bash
systemctl status google-cloud-sap-agent
```

The output contains `active (running)`. Then confirm in SAP transaction `ST06` that **Cloud Provider** is `Google Cloud Platform`, **Enhanced Monitoring Access** is `TRUE` and **Enhanced Monitoring Details** is `ACTIVE`. If the agent is not running, restart it.

## Options / Props

### Prerequisites to reach Google Cloud from Bare Metal Solution

| Prerequisite | Source reference |
|--------------|------------------|
| IAM service account with the required roles | See "Set up a service account" below. |
| gcloud CLI installed on the server | https://docs.cloud.google.com/sdk/docs/install#installation_instructions |
| gcloud CLI authenticated | https://docs.cloud.google.com/sdk/docs/authenticate |
| Connection to Google Cloud APIs | https://docs.cloud.google.com/vpc/docs/configure-private-google-access-hybrid (Private Google Access for on-premises hosts) |

### Set up a service account

| Step | Detail |
|------|--------|
| Minimum role | The service account must include Workload Manager Insights Writer (`roles/workloadmanager.insightWriter`). |
| Create the account | You need the Create Service Accounts role (`roles/iam.serviceAccountCreator`) and the Project IAM Admin role (`roles/resourcemanager.projectIamAdmin`). In the console create the service account in your project and grant it Workload Manager > Workload Manager Insights Writer. |
| Create a key | Open the service account, click Keys > Add key > Create new key; a JSON key file is downloaded. |
| Place the key | Upload the JSON key file to a secure location on the Bare Metal Solution server that is accessible to the agent. |

### `cloud_properties` and related parameters on Bare Metal Solution

| Parameter | Description |
|-----------|-------------|
| `bare_metal` | Boolean. `true` when the agent is installed on a Bare Metal Solution server. Default `false`. |
| `cloud_properties.project_id` | Project ID of the Google Cloud project you use with Bare Metal Solution. |
| `cloud_properties.instance_name` | Name of the Bare Metal Solution server on which the agent is installed. |
| `cloud_properties.region` | Region where the Bare Metal Solution server is deployed. |

The full parameter table is on the configuration parameters page.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-config-on-bms (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The service account JSON key is a long-lived secret: upload it to a secure location on the server that the agent can access, as the source says. The source also shows the Console steps for creating the service account and key; they are summarized above.
- On-premises Backint: the source says this service account and key setup can also be used to back up and recover an on-premises SAP HANA database with the agent's Backint feature. The Backint feature additionally needs the Cloud Storage roles / permissions described in the Backint configuration guide (Storage Object Admin, `storage.objectAdmin`, stated there for Compute Engine and Bare Metal Solution service accounts); this page's minimum role (Workload Manager Insights Writer) does not cover them, and the source does not restate them for on-premises hosts.
- Features supported only on Linux (not Windows): Process Monitoring metrics, Workload Manager evaluation metrics, SAP HANA monitoring metrics, Backint based backup and recovery for SAP HANA.
- The package installation commands for Bare Metal Solution are the same as on a Compute Engine instance; see `install-agent.md`.
- The agent restart and key setup run as root on a production server; try them on a non-production server first.
- Compute Engine X4 instances follow the Compute Engine instance guide, not this one.
- Bare Metal Solution product documentation belongs to the gcp-compute skill; IAM roles belong to gcp-foundation (`roles/iam.*`, `roles/resourcemanager.*`).

## Related

- [install-agent.md](./install-agent.md)
- [agent-configuration-parameters.md](./agent-configuration-parameters.md)
- [agent-planning-access.md](./agent-planning-access.md)
