---
source: https://docs.cloud.google.com/sap/docs/sap-hana-deployment-guide-tf
---

# SAP HANA with Terraform: Agent for SAP validation, HANA Studio and post-deployment tasks

After the Terraform deployment, validate Google Cloud's Agent for SAP, optionally install SAP HANA Studio on a Windows VM, connect to SAP HANA, and perform the post-deployment tasks. Same content in the scale-up and the multi-host scale-out guide.

## Signature / Usage

### Verify that Google Cloud's Agent for SAP is running

Connect to the Compute Engine instance by SSH and run:

```bash
systemctl status google-cloud-sap-agent
```

If the agent is functioning properly, the output contains `active (running)`:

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

If the agent is not running, restart it as described in the Agent for SAP operations guide (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/operations#agent4sap-restart).

### Verify that SAP Host Agent is receiving metrics

In your SAP system, enter transaction `ST06`. In the overview pane check these fields:

- **Cloud Provider**: `Google Cloud Platform`
- **Enhanced Monitoring Access**: `TRUE`
- **Enhanced Monitoring Details**: `ACTIVE`

### Install SAP HANA Studio on a Compute Engine Windows VM

You can connect from an SAP HANA Studio outside Google Cloud or from an instance on Google Cloud; network access to the target VMs may need to be enabled. In Cloud Shell, set variables for the session:

```bash
export NETWORK_NAME="NETWORK_NAME"
export REGION="REGION"
export ZONE="ZONE"
export SUBNET="SUBNETWORK_NAME"
export SOURCE_IP_RANGE="WORKSTATION_IP"
```

Create a Windows server in the subnetwork created earlier:

Adapted (not in the official docs): the variables are quoted (`"${ZONE}"`, `"${SUBNET}"`, `"${NETWORK_NAME}"`, `"${SOURCE_IP_RANGE}"`); the source expands them unquoted.

```bash
gcloud compute instances create saphanastudio --zone="${ZONE}" \
--machine-type=n1-standard-2  --subnet="${SUBNET}" --tags=hanastudio \
--image-family=windows-2016  --image-project=windows-cloud \
--boot-disk-size=100 --boot-disk-type=pd-standard \
--boot-disk-device-name=saphanastudio
```

Create a firewall rule that allows RDP from your workstation to the instance:

Adapted (not in the official docs): the variables are quoted, as above.

```bash
gcloud compute firewall-rules create "${NETWORK_NAME}-allow-rdp" \
--network="${NETWORK_NAME}" --allow=tcp:3389 --source-ranges="${SOURCE_IP_RANGE}" \
--target-tags=hanastudio
```

Then install SAP HANA Studio on the server: upload the SAP HANA Studio installation files and the SAPCAR extraction tool to a Cloud Storage bucket, connect to the Windows VM by RDP or another method, open the Google Cloud CLI Shell with administrator permissions, and copy the files from the bucket with `gcloud storage cp`:

```text
gcloud storage cp gs://SOURCE_BUCKET/IMC_STUDIO2_232_0-80000323.SAR C:\TARGET_DIRECTORY &
gcloud storage cp gs://SOURCE_BUCKET/SAPCAR_1014-80000938.EXE C:\TARGET_DIRECTORY
```

```text
cd C:\TARGET_DIRECTORY
```

Extract the installation file with `SAPCAR`, then run the extracted `hdbinst` program to install SAP HANA Studio:

```text
SAPCAR_1014-80000938.EXE -xvf IMC_STUDIO2_232_0-80000323.SAR
```

### Set up monitoring and connect

Optionally, from Agent for SAP version 2.0 you can configure the agent to collect SAP HANA monitoring metrics and send them to Cloud Monitoring (dashboards, alerts); see "SAP HANA monitoring metrics collection" in the Agent for SAP planning guide (https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/planning#sap_hana_monitoring_metrics).

Because the instructions use no external IP for SAP HANA, you can reach the instances only through a bastion instance by SSH (connect to the bastion host, then to the SAP HANA instances) or through the Windows server with SAP HANA Studio (connect with a remote desktop client, install SAP HANA Studio manually, access the database).

### Post-deployment tasks

1. Change the temporary passwords for the SAP HANA system administrator and the database superuser, for example:

```bash
sudo passwd SIDadm
```

2. Install your permanent SAP HANA license; otherwise SAP HANA might go into *database lockdown* after the temporary license expires.
3. Update the SAP HANA software with the latest patches.
4. If SAP HANA is deployed on a VirtIO network interface, make sure the TCP parameter `/proc/sys/net/ipv4/tcp_limit_output_bytes` is set to `1048576`; this improves network throughput without affecting latency.
5. Install additional components such as Application Function Libraries (AFL) or Smart Data Access (SDA).
6. Configure and back up the new SAP HANA database (SAP HANA operations guide, "Backup and recovery").

### Evaluate your SAP HANA workload

Workload Manager can scan and evaluate SAP HANA workloads continuously against best practices from SAP, Google Cloud and OS vendors (https://docs.cloud.google.com/workload-manager/docs/reference/best-practices; create an evaluation: https://docs.cloud.google.com/workload-manager/docs/create-evaluation).

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-deployment-guide-tf (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-deployment-tf (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The Windows VM block is the source's own example (`n1-standard-2`, `windows-2016`, `pd-standard`); the firewall rule opens RDP (`tcp:3389`) from `SOURCE_IP_RANGE` to VMs tagged `hanastudio`, so restrict `WORKSTATION_IP` to your workstation address. The source shows the three command groups as separate blocks.
- The source's next steps point to NetApp Volumes in the SAP HANA planning guide (https://docs.cloud.google.com/sap/docs/sap-hana-planning-guide#netapp_cvs) and the SAP HANA Operations Guide (https://docs.cloud.google.com/sap/docs/sap-hana-operations-guide).
- Post-deployment commands run against a production SAP system; test them in a non-production system first. Password changes use `sudo passwd`, which runs as root.
- Workload Manager evaluations belong to the gcp-devops skill; Cloud Monitoring belongs to gcp-observability; Compute Engine firewall and VM commands belong to gcp-compute.

## Related

- [hana-terraform-prerequisites.md](./hana-terraform-prerequisites.md)
- [hana-terraform-deploy-verify.md](./hana-terraform-deploy-verify.md)
- [hana-scaleup-terraform-arguments.md](./hana-scaleup-terraform-arguments.md)
- [hana-scaleout-terraform-arguments.md](./hana-scaleout-terraform-arguments.md)
