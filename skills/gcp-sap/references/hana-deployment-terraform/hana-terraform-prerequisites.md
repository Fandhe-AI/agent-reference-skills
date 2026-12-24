---
source: https://docs.cloud.google.com/sap/docs/sap-hana-deployment-guide-tf
---

# SAP HANA with Terraform: prerequisites, network and installation media

Shared preparation for the two Terraform deployment guides, "Terraform: SAP HANA deployment guide" (scale-up system, one VM) and "Terraform: SAP HANA multi-host scale-out deployment guide" (master host plus worker hosts, no host auto-failover). Both use the `sap_hana.tf` configuration file with the `sap_hana` module.

## Signature / Usage

### Before you begin

- Read the SAP HANA planning guide.
- Have a Google Cloud account and project, and VPC networking with firewall rules or other access control.
- Have access to the SAP HANA installation media.
- The terminal needs the gcloud CLI and the Terraform CLI.
- For workloads that need data residency, access control, support personnel or regulatory compliance, create the required Assured Workloads folder first (see the compliance and sovereign controls page of the SAP on Google Cloud docs).
- If OS login is enabled in the project metadata (the scale-out guide: "and you are deploying scale-out nodes"), disable it temporarily until deployment is complete. The procedure configures SSH keys in instance metadata; with OS login enabled, metadata-based SSH keys are disabled and the deployment fails. Enable OS login again afterwards.

To avoid exposing a VM to the internet: use a NAT gateway; create firewall rules that block external access you do not need; give each VM a network tag (`network_tags = ["TAG"]` in the Google-provided Terraform file) and create it without an external IP (`public_ip = false`).

### Set up the Google account and project

1. Create a Google account if needed; optionally create the Assured Workloads folder.
2. Create a project in the Google Cloud console and enable billing.
3. Create an SSH key with the Google Cloud CLI and add it to the project metadata, which gives access to every VM in the project except VMs that disable project-wide SSH keys.

### Create the network

Create a new VPC network; if the project has a `default` VPC network, do not use it, so that only the firewall rules you create are in effect. Create a custom mode network and a subnetwork with a region and IP range. During deployment the VMs need internet access to download Google Cloud's Agent for SAP; with SAP-certified Linux images they also need it to register the license and reach OS vendor repositories. A NAT gateway with VM network tags supports this without external IPs.

### Set up a Cloud NAT gateway

VMs without public IP addresses need NAT; use Cloud NAT or a separate VM as NAT gateway. Key point from the source: specify at least 160 as the minimum number of ports per compute instance (field **Minimum ports per VM** under **Advanced configurations**), because some OS updates run concurrent processes that can exceed the Cloud NAT default and cause activation or download errors.

### Add firewall rules

An implied firewall rule blocks incoming connections from outside the VPC network. Create rules that allow access for:

- The default SAP ports listed in "TCP/IP of All SAP Products".
- Connections from your computer or corporate network to the instance.
- Scale-out guide only: communication between VMs in the SAP HANA subnetwork (between scale-out nodes, or between database and application servers in a 3-tier system), by allowing traffic that originates from within the subnetwork.
- SSH connections, including SSH-in-browser.
- Connection by a third-party tool on Linux (a rule for the tool).

If the `default` VPC network is used, additional default rules such as `default-allow-internal` (all ports between VMs on the network) also apply.

### Create the Cloud Storage bucket for the installation files

Terraform expects the files in SAP's formats (ZIP, EXE or RAR depending on the SAP HANA version).

1. From the SAP Support Portal (Software Downloads), download the base installation files of the SAP HANA Platform Edition 2.0 service pack for Linux x86_64 (the latest revision of the latest service pack is recommended).
2. For upgrades, also download the SAR files whose names start with `IMDB_SERVER`, `IMDB_CLIENT` and `IMDB_AFL`. SAPCAR is not needed because the upgrade uses the local SAPCAR available after installing SAP HANA.
3. Create a bucket in the project (unique name, storage class **Standard**), set permissions as needed, and upload the files to the bucket or a folder in it.
4. Keep only one installation file per file type in the bucket or folder, for example:

```text
510056441.ZIP
IMDB_SERVER20_059_11-80002031.SAR
IMDB_CLIENT20_005_111-80002082.SAR
IMDB_AFL20_059_11-80002031.SAR
```

5. Note the bucket and folder names; they are used for `sap_hana_deployment_bucket`.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/sap-hana-deployment-guide-tf (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/sap-hana-scaleout-deployment-tf (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source writes `network_tags = "TAG"`, but `variables.tf` of the official module (https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana/sap_hana_module.zip, checked 2026-12-24) declares `network_tags` as `list(string)`.
- The source also shows the Console steps for the project, bucket, upload and Cloud NAT; they are omitted here.
- Excluded page: the Deployment Manager based guide https://docs.cloud.google.com/sap/docs/sap-hana-deployment-guide is not collected. Its page carries "Cloud Deployment Manager reaches end of support on March 31, 2026." (https://docs.cloud.google.com/sap/docs/sap-hana-deployment-guide, retrieved 2026-11-30). Deployment Manager is covered by the gcp-iac skill; the Terraform-based guide is https://docs.cloud.google.com/sap/docs/sap-hana-deployment-guide-tf.
- Source inconsistency: SAP pages give different Deployment Manager end-of-support dates ("reached ... December 31, 2025" on the SAP HANA HA configuration guides, "reached ... March 31, 2026" and "reaches ... March 31, 2026" elsewhere); each is kept as the page writes it.
- Compute Engine machine types and Cloud NAT / VPC / firewall details belong to the gcp-compute and gcp-networking skills; Cloud Storage buckets belong to gcp-storage; Assured Workloads belongs to gcp-security-compliance.

## Related

- [hana-scaleup-terraform-arguments.md](./hana-scaleup-terraform-arguments.md)
- [hana-scaleout-terraform-arguments.md](./hana-scaleout-terraform-arguments.md)
- [hana-terraform-deploy-verify.md](./hana-terraform-deploy-verify.md)
- [hana-terraform-agent-post-deployment.md](./hana-terraform-agent-post-deployment.md)
