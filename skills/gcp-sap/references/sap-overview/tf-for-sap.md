---
source: https://docs.cloud.google.com/sap/docs/tf-for-sap
---

# Automating SAP deployments on Google Cloud with Terraform

Google Cloud provides predefined Terraform configuration files that deploy infrastructure meeting SAP supportability requirements and best practices for select SAP solutions and supporting databases such as SAP HANA.

## Signature / Usage

### Supported SAP solutions

- SAP NetWeaver: on Linux; high-availability cluster configuration on SLES; high-availability cluster configuration on RHEL.
- SAP HANA: scale-up system; scale-out system without standby nodes; scale-out with host auto-failover; scale-up system in a Linux high-availability cluster; scale-out system in a Linux high-availability cluster.
- SAP ASE: on Linux.
- IBM Db2 for SAP: on Linux.

### What the configuration files deploy

- All files: one or more Compute Engine VMs, an OS image that you specify, one or more Persistent Disk or Hyperdisk volumes, optionally an IAM service account for the VMs, the Google Cloud APIs the SAP deployment requires, optionally network tags and an external IP address for each VM, and the latest version of Google Cloud's Agent for SAP.
- SAP HANA also: storage volumes for `/hana/data`, `/hana/log`, `/hana/shared`, `/usr/sap` and `/hanabackup`; optionally the SAP HANA system itself; for scale-out with host auto-failover a master host, up to 15 worker hosts and up to 3 standby hosts; a Linux high-availability cluster; optionally static IP addresses (primary and secondary instances for scale-up; master, worker and standby nodes for scale-out); optionally a sole-tenant node.
- SAP NetWeaver also: storage volumes for `/sapmnt`, `/usr/sap` and a swap volume; optionally a Linux high-availability cluster on SLES.
- High-availability clusters also deploy an internal load balancer, instance group and forwarding rules.
- Each predefined configuration contains a declarative file `DEPLOYMENT_TYPE.tf`; file names and download steps are in the deployment guide of each scenario.

### Completing the configuration file

The files contain the primary module definition followed by commented arguments. The source's excerpt of `sap_hana.tf` for an SAP HANA scale-out system without standby nodes:

```hcl
#...
module "sap_hana" {
  source = "https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana/sap_hana_module.zip"
  #
  # By default, this source file uses the latest release of the terraform module
  # for SAP on Google Cloud. To fix your deployments to a specific release
  # of the module, comment out the source property above and uncomment the source property below.
  #
  # source = "https://storage.googleapis.com/cloudsapdeploy/terraform/YYYYMMDDHHMM/terraform/sap_hana/sap_hana_module.zip"
  # ...
  project_id = "example-project-123456"
  zone = "us-central1-f"
  machine_type = "n2-highmem-32"
  subnetwork = "example-subnet-us-central1"
  linux_image = "sles-15-sp2-sap"
  linux_image_project = "suse-sap-cloud"
  # ...
  instance_name = "hana-scaleout"
  # ...
  sap_hana_deployment_bucket = "mybucketname"
  sap_hana_sid = "AB2"
  sap_hana_instance_number = 12
  sap_hana_sidadm_password = "TempPa55word"
  sap_hana_system_password = "TempPa55word"
  sap_hana_scaleout_nodes = 3
  sap_hana_sidadm_uid = 11
  vm_static_ip = "10.0.0.1"
  worker_static_ips = ["10.0.0.2", "10.0.0.3", "10.0.0.4"]
  enable_fast_restart = true
  # ...
}
```

To use an optional argument, remove the comment character `#` and specify a value; most optional arguments have a default. Without a value, Terraform uses the default if there is one.

### Module versioning

The `DEPLOYMENT_TYPE.tf` file has two `source` arguments, one active and one commented. By default the active one specifies `latest`, so `terraform init` refreshes to the latest available module version. The commented one carries a timestamp that identifies a module version (in the sample, `1.5.784645858`; the `sap_hana.tf` excerpt above shows the placeholder `YYYYMMDDHHMM` instead, see Notes).

```text
#...
module "sap_hana" {
  source = "https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana/sap_hana_module.zip"
  #...
  # source = "https://storage.googleapis.com/cloudsapdeploy/terraform/1.5.784645858/terraform/sap_hana/sap_hana_module.zip"
  #...
  # arguments...
  #...}
```

To use the same module version for all deployments, remove the leading `#` from the timestamp `source` and add it to the `latest` one:

```text
#...
module "sap_hana" {
  # source = "https://storage.googleapis.com/cloudsapdeploy/terraform/latest/terraform/sap_hana/sap_hana_module.zip"
  #...
  source = "https://storage.googleapis.com/cloudsapdeploy/terraform/1.5.784645858/terraform/sap_hana/sap_hana_module.zip"
  #...
  # arguments...
  #...}
```

### Multiple systems, applying and post-deployment

- Deploy several systems from one file by copying the provided `module` block for each additional system and giving unique values to instance-specific arguments such as `module` or `instance_name`.
- Apply with `terraform apply`; preview with `terraform plan`. When Terraform finishes, Cloud Shell shows `COMPLETED` for each resource and control passes to the shell script run as startup script on the VMs; it logs progress in Cloud Logging, and the SAP deployment is not complete until the scripts finish.
- Post-deployment scripts (for example to trigger installation of SAP NetWeaver or monitoring agents) are the recommended way to customize, because they run only after the infrastructure meets SAP supportability requirements. To show status messages, code the scripts to write them to the logs; their status is not included in Terraform's messages. Google Cloud gives only limited guidance: you are responsible for the script, its actions, execution and troubleshooting.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/tf-for-sap (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The `hcl` excerpt contains sample values only, including `sap_hana_sidadm_password` and `sap_hana_system_password` set to the source's `TempPa55word` placeholder; replace them with your own values and do not commit real passwords. The source does not say how to protect these arguments.
- Fast Restart: the sample sets `enable_fast_restart = true`; the Checklist for SAP HANA says that with the provided Terraform files you create and mount the TMPFS filesystem after deployment, while the SAP S/4HANA architecture guide says Fast Restart is automatically enabled with module `sap_hana` or `sap_hana_ha` version `202309280828` or later. The sources do not reconcile these.
- Source inconsistency (module version format): the source writes the pinned version three ways: the placeholder `YYYYMMDDHHMM` in the `sap_hana.tf` excerpt, the sample `1.5.784645858` in the versioning excerpts (described as a timestamp), and `202309280828` in the S/4HANA architecture guide. Use the exact value the deployment guide or release notes of the module give; the formats are not reconciled here.
- The two module-versioning samples are tagged `text` because the closing brace of the block is inside a comment (`#...}`).
- Deployment Manager guides for SAP are not collected in this skill. The source's SAP guides on the same topic state: "> **Note:** Cloud Deployment Manager reaches end of support on March 31, 2026." (https://docs.cloud.google.com/sap/docs/sap-hana-deployment-guide, retrieved 2026-11-30). Deployment Manager is covered by the gcp-iac skill; the Terraform-based guide is https://docs.cloud.google.com/sap/docs/sap-hana-deployment-guide-tf.
- Source inconsistency: SAP pages give three phrasings of the Deployment Manager end-of-support date: "reached end of support on December 31, 2025" (sap-hana-ha-config-sles), "reached end of support on March 31, 2026" (sap-hana-ha-scaleout-config-sles) and "reaches end of support on March 31, 2026" (the quote above); the gcp-iac skill records 2026-04-01 (https://docs.cloud.google.com/deployment-manager/docs/deprecations). They are not reconciled here.
- Terraform deployments run against your project and create billable VMs and disks; run `terraform plan` first and try new configurations in a non-production project. Terraform on Google Cloud in general is covered by the gcp-iac skill.
- Related deployment guides named by the source (each in its own category of this skill): `netweaver-deployment-linux-tf`, `netweaver-ha-config-sles-tf`, `netweaver-ha-config-rhel-tf`, `sap-hana-deployment-guide-tf`, `sap-hana-scaleout-deployment-tf`, `sap-hana-ha-scaleout-tf-deployment-guide`, `sap-hana-ha-tf-deployment`, `sap-hana-scaleout-ha-tf-deployment`, `sap-ase-deployment-linux-tf`, `sap-ibm-db2-deployment-guide-tf` under https://docs.cloud.google.com/sap/docs/.
- Support: gather the diagnostic information at https://docs.cloud.google.com/sap/docs/getting-support-diag-info-tf-config and contact Cloud Customer Care; Terraform issues: https://docs.cloud.google.com/docs/terraform/getting-support.

## Related

- [iam-for-sap.md](./iam-for-sap.md)
- [overview-of-sap-on-google-cloud.md](./overview-of-sap-on-google-cloud.md)
- [checklist-sap-hana.md](./checklist-sap-hana.md)
