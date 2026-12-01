---
source: https://docs.cloud.google.com/sap/docs/sap-lama-connector-deployment
---

# Connector for LaMa installation and configuration

Installation and configuration of the Google Cloud Connector for SAP Landscape Management (Connector for LaMa), and operational tasks after installation: authentication and authorization, JVM IPv4 setting, download, deployment to SAP NetWeaver, Cloud Manager configuration, Agent for SAP, storage library and operations files on managed VMs, updating, troubleshooting and support.

High-level steps: configure authentication and authorization to the Google Cloud APIs; download the installation archive from Google Cloud; install the connector on the same host as SAP Landscape Management (a Compute Engine VM, or a virtual or physical machine that is not on Google Cloud); configure the Cloud Manager for Google Cloud functionality in SAP Landscape Management; install the storage library and operations files on each VM that hosts an SAP system managed by SAP Landscape Management.

## Signature / Usage

### Prerequisites

Install and configure a supported version of SAP Landscape Management (see the software requirements in the planning guide) according to the SAP Landscape Management installation guides and the Adaptive Design principles.

### Upload CA certificates for Google API communication

Make sure the certificates `GTS CA 1C3` and `WR2` are available in the Trusted CAs view of the SAP NetWeaver Java KeyStore Storage view: download them from the Google Trust Services repository (`https://pki.goog/repository/`, section **Download CA certificates** under **Subordinate CAs**) and import them as described in the SAP NetWeaver documentation (Using the AS Java Key Storage). The `WR2` certificate replaced the `GTS CA 1C3` certificate in 2024 for certain APIs.

### Create an IAM service account

Unless you use the service account of the hosting VM as the default service account, create an IAM service account for the connector and grant it a role that contains all the permissions SAP Landscape Management requires: a predefined role such as `Compute Admin`, or a custom role with the permissions listed in the planning guide. Then create a JSON service account key. A private key is saved to your computer; store the JSON key file in a safe place, because you copy and paste its contents into SAP Landscape Management when you configure the Cloud Manager function. The source gives the steps in the Google Cloud console only.

### Set the JVM to use IPv4

Use the Java System Properties tool of SAP NetWeaver Administrator or the SAP NetWeaver Config tool to specify `-Djava.net.preferIPv4Stack=true` in the JVM system parameters. With this setting SAP NetWeaver uses only IPv4.

### Download the Connector for LaMa

The download is a `tar` file, `gcp-connectorversion.tar`, that contains: the connector in a Java Enterprise Archive file `lvm.cloud.gcp-version.ear`; the Cloud Manager OS storage library (Linux `libsapacosprep_gcp-version.so`, Windows `libsapacosprep_gcp-version.dll`); operation definitions customized for Google Cloud; and the corresponding operation scripts. To download the latest version, contact Cloud Customer Care. Google Cloud also provides an `asc` signature file, `gcp-connectorversion.tar.asc`, that you can use to confirm that the `tar` file downloaded correctly. Store the `tar` file in a Cloud Storage bucket accessible to both the SAP Landscape Management server and the servers to be managed, or upload it via the Cloud Shell upload function.

### Install on the SAP Landscape Management server

1. Deploy the EAR file to SAP NetWeaver with one of the SAP NetWeaver Java deployment methods: [SAP Note 1715441 - Deploy/Undeploy/Force Redeploy EAR/SDA/SCA files on SAP AS JAVA](https://launchpad.support.sap.com/#/notes/1715441) or [SAP Note 2462712 - Deploy/undeploy set of EAR/WAR/RAR/SDA files using SAP Shell Console Admin via telnet](https://launchpad.support.sap.com/#/notes/2462712) (an SAP user account is required).
2. Configure a Cloud Manager in SAP Landscape Management (steps in the table below). The general procedure is documented by SAP in Configuring Cloud Managers.
3. For networks with duplicate IP addresses, select the **Use FQDN Hostnames Only** checkbox in the SAP Landscape Management monitoring settings. This requires Connector for LaMa version 2.3.0 or later and specific versions of SAP software (see the planning guide).

### Install Google Cloud's Agent for SAP

You must install Google Cloud's Agent for SAP on all Compute Engine instances and Bare Metal Solution servers that run any SAP system ([SAP Note 2456406 - SAP on Google Cloud Platform: Support Prerequisites](https://launchpad.support.sap.com/#/notes/2456406)). Version 3.16 (latest at retrieval, 2026-11-30) of Google Cloud's Agent for SAP is the successor of Google Cloud's monitoring agent for SAP NetWeaver version 2, monitoring agent for SAP HANA version 2, and the Cloud Storage Backint agent for SAP HANA, and includes the optional feature Backint based backup and recovery for SAP HANA. The agent is packaged with the RHEL "for SAP" images (all) and with SLES 15 SP4 for SAP and later versions. SAP Host Agent with the `saposcol` program is required on any host running an SAP system.

### Install the OS storage library and operation definitions on managed VMs

On each VM managed by SAP Landscape Management: download or copy `gcp-connectorversion.tar` to the VM, extract the files into a temporary directory, and run the installation script.

On Linux, enter:

```bash
sudo bash install.sh
```

On Windows, with administrative privileges enter:

```text
install.cmd
```

The install script copies the OS storage library to the directory of the active SAP Host Agent, `/usr/sap/hostctrl/exe`, and the operations files to a subdirectory, `/operations.d`. It sets file ownership to `root:sapsys` and sets appropriate access rights for each file type. Example output:

```text
file ./storage/libsapacosprep_gcp-2.2.15.96.so copied to /usr/sap/hostctrl/exe/libsapacosprep_gcp.so
file ./storage/Operations/AcActivateIP copied to /usr/sap/hostctrl/exe/operations.d/sapacosprep/AcActivateIP
file ./storage/Operations/AcDeactivateIP copied to /usr/sap/hostctrl/exe/operations.d/sapacosprep/AcDeactivateIP
file ./storage/Operations/ActivateIP.sh copied to /usr/sap/hostctrl/exe/operations.d/sapacosprep/ActivateIP.sh
file ./storage/Operations/DeactivateIP.sh copied to /usr/sap/hostctrl/exe/operations.d/sapacosprep/DeactivateIP.sh
```

### Updating from an earlier release

1. In SAP Landscape Management, back up all existing Cloud Manager for Google Cloud configurations before updating (see Exporting configuration data).
2. Reinstall the Connector for LaMa (Deploying the Connector for LaMa on SAP NetWeaver).
3. Replace the existing OS storage libraries and operations files on the managed systems (Install the OS storage library and operation definitions).
4. After deployment, restart SAP Landscape Management.

### Troubleshooting and support

By default SAP Landscape Management operates on Google Cloud by using the identity of an IAM service account. If you see authorization errors, first try the equivalent `gcloud` commands from within the guest operating system (see the table below); the output indicates whether you are missing authorizations. If that succeeds but the error persists, contact support. Log an issue via the SAP Support Portal under component `BC-VCM-LVM`; if you determine the root cause is in the Connector for LaMa, select sub-component `BC-VCM-LVM-GOOGLE`; if unsure, choose `BC-VCM-LVM`. Include: the SAP Landscape Management version, the Connector for LaMa version, the SAP NetWeaver kernel version, the version of the managed SAP system including the host agent, and a description of the expected behavior.

## Options / Props

### Configure a Cloud Manager for Google Cloud in SAP Landscape Management

| Step | Action |
| --- | --- |
| 1 | In SAP Landscape Management, go to **SAP Landscape Management Infrastructure** > **Cloud Managers** |
| 2 | Create a new Cloud Manager by clicking **Add** |
| 3 | From the list of Installed Cloud Manager Types choose Google Cloud Adapter |
| 4 | In **Basic properties**: enter a Label; accept the default Monitoring Interval of 300 seconds; leave all other fields blank |
| 5 | With a dedicated service account, paste the contents of the service account's JSON key file into the **Service Account** field in **Additional properties** |
| 6 | With the VM's service account, leave **Service Account** blank |
| 7 | Run "Test Configuration" to validate the settings and test the connection to the Google Cloud API URLs |
| 8 | Choose **Next** and **Save to new Cloud Manager** |

Entries in the **Virtualization** and **Storage Manager** views are created automatically; only the Cloud Manager configuration can be changed (editing is deactivated in the other views).

### Equivalent gcloud commands for troubleshooting

| SAP Landscape Management action | Equivalent `gcloud` command |
| --- | --- |
| Stop/start | `gcloud compute instances stop/start` |
| Clone | `gcloud compute disks snapshot`, `gcloud compute disks create` |
| Relocate | `gcloud compute instances attach-disk`, `gcloud compute instances detach-disk` |

### Download package contents

| File | Description |
| --- | --- |
| `lvm.cloud.gcp-version.ear` | The Connector for LaMa as a Java Enterprise Archive |
| `libsapacosprep_gcp-version.so` / `libsapacosprep_gcp-version.dll` | Cloud Manager OS storage library for Linux / Windows |
| Operation definitions and scripts | Customized for Google Cloud |
| `gcp-connectorversion.tar.asc` | Signature file to confirm the download |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-lama-connector-deployment (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The source says the `asc` signature file `gcp-connectorversion.tar.asc` can be used to confirm that the `tar` file downloaded correctly, but gives no verification command and no public key or key source, so none is given here; ask Cloud Customer Care (the source of the download) how to verify it.
- The `install.sh` / `install.cmd` scripts run with root / administrative privileges on each managed SAP VM and install the SAP Host Agent extensions; test the installation on a non-production system first.
- The service account key is a long-lived credential; the source says to store the JSON key file in a safe place and, for a dedicated service account, to rotate keys regularly (planning guide). The key contents are pasted into SAP Landscape Management (use the real key only as the source describes; never place it in code or a repository).
- `Compute Admin` and the Compute Engine default service account grant more permissions than the connector needs (the planning guide says so); the custom role with the permissions listed on the planning-operations page (sap-lama-connector-planning-operations.md) is narrower, so prefer it for least privilege.
- The `tar` file is downloaded through Cloud Customer Care; the source does not give a public download URL.
- SAP Notes need an SAP user account and cannot be checked here; only the source's own sentences are given.
- The source gives the service account creation steps in the Google Cloud console; they are summarized above and the console forms are omitted. Service accounts and keys are covered by the gcp-foundation skill.

## Related

- [sap-lama-connector-planning-requirements.md](./sap-lama-connector-planning-requirements.md)
- [sap-lama-connector-planning-operations.md](./sap-lama-connector-planning-operations.md)
- [netweaver-operations-guide.md](./netweaver-operations-guide.md)
