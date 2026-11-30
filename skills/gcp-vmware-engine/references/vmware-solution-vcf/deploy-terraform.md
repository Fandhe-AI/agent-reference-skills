---
source: https://docs.cloud.google.com/vmware-engine/docs/vmware-solution/deploy-terraform
---

# Deploy nodes and VCF by using Terraform and toolkit

Terraform automation from the VMware solution toolkit deploys bare-metal ESXi nodes (`z3-highmem-192-highlssd-metal` or `z3-highmem-192-metal`), multi-VLAN Layer 2 broadcast networks with jumbo frames (MTU 8896), Cloud DNS private zones and inbound forwarding policies, regional internal load balancers with `GARP_RA` Fast IP Move high availability, and zonal NEGs for management and NSX datapath interfaces. Terraform CLI version 1.3.0 or later is required.

## Signature / Usage

### Enable the required APIs

```bash
gcloud services enable \
    compute.googleapis.com \
    dns.googleapis.com \
    --project='PROJECT_ID'
```

### Grant roles by using the gcloud CLI

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
# Assign required project-level roles (use 'serviceAccount:SA_EMAIL' if granting to a service account)
for ROLE in \
    roles/compute.admin \
    roles/dns.admin; do
  gcloud projects add-iam-policy-binding 'PROJECT_ID' \
      --member='user:USER_EMAIL' \
      --role="${ROLE}"
done
# Grant Service Account User role on the Compute Engine default service account
gcloud iam service-accounts add-iam-policy-binding \
    'PROJECT_NUMBER-compute@developer.gserviceaccount.com' \
    --member='user:USER_EMAIL' \
    --role='roles/iam.serviceAccountUser' \
    --project='PROJECT_ID'
```

### Authenticate by using service account impersonation (recommended)

```bash
gcloud iam service-accounts add-iam-policy-binding 'SA_EMAIL' \
   --member='user:USER_EMAIL' \
   --role='roles/iam.serviceAccountTokenCreator' \
   --project='PROJECT_ID'
```

```bash
gcloud auth application-default login
```

```bash
export GOOGLE_IMPERSONATE_SERVICE_ACCOUNT='SA_EMAIL'
```

### Set up the workspace and variables file

```bash
mkdir -p ~/vcf-deployments/mgmt-cluster
cd ~/vcf-deployments/mgmt-cluster
git clone https://github.com/GoogleCloudPlatform/self-managed-vmware-solution-toolkit
```

```bash
cp self-managed-vmware-solution-toolkit/e2e-terraform/sample_management_cluster.tfvars \
    self-managed-vmware-solution-toolkit/e2e-terraform/management_cluster.tfvars
```

### Apply the Terraform configuration

```bash
cd self-managed-vmware-solution-toolkit/e2e-terraform
terraform init
terraform plan -var-file='management_cluster.tfvars' -out=tfplan
terraform apply tfplan
```

### Export deployment configurations

Run from the `e2e-terraform` directory; this writes `management_domain_deployment_input.json` and `python_scripts_input_config.json`.

```bash
python3 ../scripts/export_deployment_config.py --config all --output-dir .
```

```bash
terraform output -json > outputs.json
python3 ../scripts/export_deployment_config.py -i outputs.json --config all --output-dir .
```

The source also shows the Terraform install steps for Debian or Ubuntu, RHEL or CentOS, and generic Linux, authentication with Application Default Credentials or a service account key file, and exporting only the management or only the Python configuration.

## Options / Props

### Required IAM roles for the Terraform identity

| Role | Role ID | Scope of use |
|---|---|---|
| Compute Admin | `roles/compute.admin` | Bare-metal instances, custom boot disk images, placement policies, multi-NIC interfaces, VPC networks, Layer 2 subnets, static IPs, regional ILBs, backend services, forwarding rules, zonal NEGs, VPC ingress firewall rules. |
| DNS Administrator | `roles/dns.admin` | Cloud DNS private forward and reverse zones, inbound forwarding policies, `A` and `PTR` record sets. |
| Service Account User | `roles/iam.serviceAccountUser` | On the default Compute Engine service account (`PROJECT_NUMBER-compute@developer.gserviceaccount.com`) for instance provisioning with the `cloud-platform` scope. |

### Required APIs

| Service endpoint | Purpose |
|---|---|
| `compute.googleapis.com` | Bare-metal instances, VPC networks, Layer 2 subnets, firewalls, NEGs, regional ILBs, static IP reservations. |
| `dns.googleapis.com` | Private forward and reverse zones, inbound forwarding policies, record sets. |

### Modular stages

| Stage | Module | Resources |
|---|---|---|
| 1 | `modules/vpc` | Custom VPC (MTU 8896), allow-all ingress firewall rule, standard subnet for the DNS inbound resolver, Cloud DNS zones, inbound forwarding policy. |
| 2 | `modules/subnets` | Management subnet (untagged native VLAN, ARP broadcast learning), vSAN, vMotion, NSX TEP subnets, optional workload subnets, zonal NEGs (`GCE_VM_IP_DEDICATED_BACKEND`). |
| 3 | `modules/hosts` | Placement policy (availability domain count 5-8, default 6), IP allocator, ESXi instances (`z3-highmem-192-highlssd-metal`, 4+ NICs), NEG attachments in `cluster_creation` mode, host DNS records. |
| 4 | `modules/appliances` | Regional backend services (`GARP_RA`), regional forwarding rules (`L3_DEFAULT` / `ALL_PORTS` / `allow_global_access`), appliance DNS records. |

### Terraform outputs

| Output | Content |
|---|---|
| `gcp_resources_self_links` | Self-link URLs for VPC, subnets, instances, placement policies, NEGs, backend services, forwarding rules, firewalls, and DNS zones. |
| `neg_attachment_commands` | `cluster_creation`: status message (NEGs attached automatically); `node_addition`: `gcloud compute network-endpoint-groups update` commands to attach new hosts to management and NSX NEGs; `appliance_addition`: status message (NEGs unchanged). |
| `python_scripts_input_config` | Input for the toolkit `python` directory scripts (`config.json` for `vcf_deployer`). |
| `management_domain_deployment_input_config` | Management domain deployment input, mostly pre-populated; replace all `user_should_input` fields. |

### Regional offline depot connection (VCF installer)

| Setting | Value |
|---|---|
| Protocol | `HTTPS` |
| FQDN (don't use an IP address) | `offline-depot.REGION.selfmanagedvmwareengine.goog` (`REGION` is the region of the bare-metal nodes) |
| Port | `443` |
| Username | `vcf-depot-user` |
| Password | `Google1!` |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Source inconsistency: the source lists the bare-metal ESXi hypervisors as "(`z3-highmem-192-highlssd-metal` or `z3-highmem-192-metal`)", while the node concepts page (https://docs.cloud.google.com/vmware-engine/docs/vmware-solution/concepts-nodes) lists only `z3-highmem-192-highlssd-metal` as "the Compute Engine bare-metal machine type supported for VMware solution hosts" (see `architecture.md` and `capacity-management.md`), and the source's own ASCII diagram of the stages (omitted here) shows `z3-highmem-192-highlssd-metal`.
- Each distinct cluster (the management domain cluster or an individual workload domain cluster) must use its own directory or isolated Terraform state backend.
- Caution: reset the initial ESXi `root` password on each newly provisioned instance before use; the node preparation toolkit resets it to the `esxi-root-password` secret in Secret Manager, otherwise reset it manually.
- The grant loop gives the Terraform identity project-wide `roles/compute.admin` and `roles/dns.admin`, broad administrator roles the source lists as required. Impersonation avoids long-lived keys; a service account key file (`GOOGLE_APPLICATION_CREDENTIALS`) is a long-lived credential the source recommends only for CI/CD pipelines where interactive login isn't supported; keep it out of source control.
- Terraform creates billed bare-metal instances and an allow-all VPC ingress firewall rule for the VPC CIDR range; try it in a disposable project first and destroy resources you no longer need.
- Prerequisites repeated from the other deploy pages: quota, Layer 2 allowlisting by support ticket, node FQDNs, Broadcom password requirements, trusted image policy for `projects/smve-prod-public-images`, and the VPC Service Controls egress rule (see capacity-management.md).
- The depot credentials are as the source writes them; the source's ASCII diagram of the four stages is omitted (summarized in the Modular stages table).
- Next steps in the source: run the node preparation toolkit, configure the depot, deploy the management domain with the exported JSON, then expand capacity and add appliances with Terraform (see vcf-appliance-addition.md).
- Source: https://docs.cloud.google.com/vmware-engine/docs/vmware-solution/deploy-terraform (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Distance: `gcp-iac` holds Terraform on Google Cloud in general; `gcp-foundation` holds IAM and service account impersonation.

## Related

- [deploy.md](./deploy.md)
- [vcf-appliance-addition.md](./vcf-appliance-addition.md)
- [known-issues.md](./known-issues.md)
