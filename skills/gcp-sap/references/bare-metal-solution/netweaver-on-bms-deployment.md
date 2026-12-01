---
source: https://docs.cloud.google.com/sap/docs/netweaver-on-bms-deployment
---

# Deploy SAP NetWeaver on Bare Metal Solution: setup and Agent for SAP

The aspects of setting up a Bare Metal Solution environment that are unique or relevant to SAP NetWeaver and SAP applications, plus installing and validating Google Cloud's Agent for SAP on a Bare Metal Solution server. You install SAP NetWeaver and other SAP software yourself by following the SAP documentation; installing SAP software is not documented in the guide (SAP Help Portal: https://help.sap.com/viewer/product/SAP_NETWEAVER/ALL). For new SAP NetWeaver deployments the source recommends Compute Engine C3 or C4 machine types instead of Bare Metal Solution servers (https://docs.cloud.google.com/compute/docs/general-purpose-machines). Planning overview: https://docs.cloud.google.com/sap/docs/netweaver-on-bms-planning .

## Signature / Usage

### High-level steps (after Google Cloud notifies you that the servers are ready)

1. Complete the connection to the new servers (https://docs.cloud.google.com/bare-metal/docs/bms-setup).
2. Validate the server configuration for SAP NetWeaver: on first login confirm that the configuration matches your order (https://docs.cloud.google.com/bare-metal/docs/bms-setup#bms-first-logon).
3. Establish a connection to the internet for software updates (https://docs.cloud.google.com/bare-metal/docs/bms-setup#bms-access-internet).
4. Establish a connection to Google Cloud APIs (https://docs.cloud.google.com/bare-metal/docs/bms-setup#bms-to-gc-apis).
5. Set up access to an NTP server (not covered in the guide).
6. Set up a DNS server (not covered in the guide).
7. Install Google Cloud's Agent for SAP on the Bare Metal Solution server.

Also confirm network connectivity between the database server and the application servers, and that your Google Cloud and guest operating system firewall rules allow traffic between the servers.

### Set up application service accounts

Any application, agent, or process that accesses Google Cloud resources from a Bare Metal Solution environment needs an IAM service account. In the Google Cloud console, create the service account, grant the roles whose permissions the application needs (for example the `fence_gce` agent needs `baremetalsolution.service.resetInstance`, included in `roles/baremetalsolution.editor` and `roles/baremetalsolution.admin`), then create a JSON key on the **Keys** tab (**Add Key > Create new key**, JSON). Upload the JSON key file to a secure location on the Bare Metal Solution servers that is accessible to the applications that require it, and configure your applications to access it; for the `fence_gce` cluster resource you specify the path and file name of the key in the agent's configuration properties. More: https://docs.cloud.google.com/iam/docs/service-accounts and https://docs.cloud.google.com/iam/docs/understanding-service-accounts .

### Install Google Cloud's Agent for SAP

The agent is required for SAP support of SAP NetWeaver systems on Bare Metal Solution servers; it gathers data from Cloud Monitoring and the server and provides it to the SAP Host Agent. It is packaged with all RHEL "for SAP" images and with SLES 15 SP4 for SAP and later versions. OS versions certified for NetWeaver on Bare Metal Solution are in the planning guide (https://docs.cloud.google.com/sap/docs/netweaver-on-bms-planning#netweaver-cert-table-oss).

1. Connect to your Bare Metal Solution server by SSH.
2. Install the agent with the command for your OS. To install version 3.16 (latest, recommended) or a specific version, the commands are the same: replace `VERSION_NUMBER` with the agent version to install, such as `3.1-606637668` (all versions: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/operations#list_all_available_versions_of_the_agent). Both blocks of the source ("To install version 3.16 (latest)" and "To install a specific version") are identical per OS.

   RHEL:

   ```bash
   sudo tee /etc/yum.repos.d/google-cloud-sap-agent.repo << EOM
   [google-cloud-sap-agent]
   name=Google Cloud Agent for SAP
   baseurl=https://packages.cloud.google.com/yum/repos/google-cloud-sap-agent-el$(cat /etc/redhat-release | cut -d . -f 1 | tr -d -c 0-9)-x86_64
   enabled=1
   gpgcheck=1
   repo_gpgcheck=0
   gpgkey=https://packages.cloud.google.com/yum/doc/yum-key.gpg https://packages.cloud.google.com/yum/doc/rpm-package-key.gpg
   EOM
   sudo yum install google-cloud-sap-agent-VERSION_NUMBER.x86_64
   ```

   SLES 15:

   ```bash
   sudo zypper addrepo --refresh https://packages.cloud.google.com/yum/repos/google-cloud-sap-agent-sles15-x86_64 google-cloud-sap-agent
   sudo zypper install google-cloud-sap-agent-VERSION_NUMBER.x86_64
   ```

   SLES 12:

   ```bash
   sudo zypper addrepo --refresh https://packages.cloud.google.com/yum/repos/google-cloud-sap-agent-sles12-x86_64 google-cloud-sap-agent
   sudo zypper install google-cloud-sap-agent-VERSION_NUMBER.x86_64
   ```
3. Open the configuration file:

   ```text
   /etc/google-cloud-sap-agent/configuration.json
   ```
4. In the first section set `bare_metal` to `true`; add the `cloud_properties` section with `project_id` (your Google Cloud project), `instance_name` (the name of your Bare Metal Solution server), and `region` (the region of your Bare Metal Solution server). Save the file (parameters: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/install-config-on-bms#configuration_parameters).
5. Restart the agent:

   ```bash
   sudo systemctl restart google-cloud-sap-agent
   ```

### Validate your installation of the agent

Connect to the server by SSH and run:

```bash
systemctl status google-cloud-sap-agent
```

If the agent functions properly the output contains `active (running)`:

```text
google-cloud-sap-agent.service - Google Cloud Agent for SAP
Loaded: loaded (/usr/lib/systemd/system/google-cloud-sap-agent.service; enabled; vendor preset: disabled)
Active:  active (running)  since Fri 2022-12-02 07:21:42 UTC; 4 days ago
Main PID: 1337673 (google-cloud-sa)
Tasks: 9 (limit: 100427)
Memory: 22.4 M (max: 1.0G limit: 1.0G)
CGroup: /system.slice/google-cloud-sap-agent.service
       └─1337673 /usr/bin/google-cloud-sap-agent
```

If the agent is not running, restart it (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/operations#agent4sap-restart).

### Verify that SAP Host Agent is receiving metrics

In your SAP system enter transaction `ST06` and check the fields in the overview pane: **Cloud Provider** `Google Cloud Platform`, **Enhanced Monitoring Access** `TRUE`, **Enhanced Monitoring Details** `ACTIVE`.

## Options / Props

### Agent configuration parameters for Bare Metal Solution

| Parameter | Section | Value |
| --- | --- | --- |
| `bare_metal` | first section | `true` |
| `project_id` | `cloud_properties` | Your Google Cloud project |
| `instance_name` | `cloud_properties` | The name of your Bare Metal Solution server |
| `region` | `cloud_properties` | The region of your Bare Metal Solution server |

### Expected `ST06` values

| Field | Value |
| --- | --- |
| Cloud Provider | `Google Cloud Platform` |
| Enhanced Monitoring Access | `TRUE` |
| Enhanced Monitoring Details | `ACTIVE` |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/netweaver-on-bms-deployment (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Version: Google Cloud's Agent for SAP version 3.16 (latest) as the source states; the source's agent version example `3.1-606637668` is copied as written.
- The RHEL repository definition sets `gpgcheck=1` and `repo_gpgcheck=0`, copied as the source writes it.
- Restarting the Bare Metal Solution server: stop all applications and databases that run on it first (https://docs.cloud.google.com/bare-metal/docs/bms-maintenance#operate_a_server).
- Getting support: gather the diagnostic information and contact Cloud Customer Care (https://docs.cloud.google.com/sap/docs/getting-support-diag-info-sap-bms, not collected in this skill); contact and support requirements as in the planning page (https://docs.cloud.google.com/sap/docs/getting-support, [SAP Note 2456406 - SAP on Google Cloud Platform: Support Prerequisites](https://launchpad.support.sap.com/#/notes/2456406), an SAP user account is required). SAP transfers infrastructure issues to `BC-OP-LNX-GOOGLE` or `BC-OP-NT-GOOGLE`.
- The service account key: the source says to upload the JSON key file to a secure location on the servers that is accessible to the applications that require it. The source also shows the Console click-path for creating the service account (summarized above).
- The installation commands change a production SAP host; install and configure on a test server first. IAM service accounts belong to the `gcp-foundation` skill; Bare Metal Solution roles belong to `gcp-compute`.

## Related

- [netweaver-on-bms-deployment-ha.md](./netweaver-on-bms-deployment-ha.md)
- [netweaver-on-bms-planning.md](./netweaver-on-bms-planning.md)
