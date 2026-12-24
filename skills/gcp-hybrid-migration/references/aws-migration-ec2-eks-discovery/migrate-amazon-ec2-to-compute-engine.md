---
source: https://docs.cloud.google.com/architecture/migrate-amazon-ec2-to-compute-engine
---

# Migrate from Amazon EC2 to Compute Engine

Design guide for migrating virtual machines (VMs) and their data from Amazon Elastic Compute Cloud (Amazon EC2) to Compute Engine. It follows the four-phase Migrate to Google Cloud framework: assess and discover, plan and build a foundation, migrate, optimize. It is aimed at cloud administrators who plan and implement the migration and at decision-makers who evaluate it. It is part of the AWS-to-Google-Cloud series (get started, EC2 to Compute Engine, S3 to Cloud Storage, EKS to GKE, RDS / Aurora to Cloud SQL / AlloyDB, RDS for SQL Server to Cloud SQL, Lambda to Cloud Run).

## Signature / Usage

### Phases

1. Assess and discover your workloads and data.
2. Plan and build a foundation on Google Cloud.
3. Migrate your workloads and data to Google Cloud.
4. Optimize your Google Cloud environment.

You can migrate in iterations (some workloads first, others later) and follow all phases for each iteration. Validate each step of the plan and keep a rollback strategy.

### Assess

The assessment phase tasks: build an inventory of workloads, catalog them by properties and dependencies, train teams, build experiments and proofs of concept, calculate the total cost of ownership (TCO), choose the migration strategy, choose migration tools, define the plan and timeline, validate the plan.

- Build the EC2 inventory with Migration Center ("run an inventory discovery on AWS"). Data from Migration Center and the discovery client CLI (`mcdc`) can be integrated with data you collect through AWS APIs, AWS developer tools, and the AWS CLI.
- Extra data points per instance: deployment region and zone; instance type and size; the AMI; hostname and how other workloads use it; tags, metadata and user data; virtualization type; purchase option (on-demand or spot); storage (instance stores, Amazon EBS volumes); tenancy; placement group; autoscaling group; security groups; AWS Network Firewall configuration; AWS Shield and AWS WAF protection; processor state control; I/O scheduler configuration; how workloads are exposed to internal and external clients.
- Gemini CLI can assess inventory files added to its context.
- Assess deployment and operational processes: developing workloads; generating, storing, scanning / signing and deploying artifacts; runtime configuration injection; logging, monitoring and profiling; authentication; provisioning and configuring resources (for Terraform: Google Cloud Terraform Provider resources, Terraform blueprints and modules, Enterprise Foundations Blueprint, Cloud Foundation Fabric).

Snippet taken from https://docs.cloud.google.com/migrate/containers/docs/mcdc-aws-collection-tutorial (the `mcdc` EC2 inventory discovery command):

```bash
./mcdc discover aws -r REGION
```

### Plan and build the foundation

Tasks: build a resource hierarchy, configure IAM, set up billing, set up network connectivity, harden security, set up logging, monitoring and alerting.

### Migrate

1. Migrate VMs from Amazon EC2 to Compute Engine with Migrate to Virtual Machines (fully managed). Instances migrate in their current state apart from required configuration changes; AMI customizations migrate too. To make the infrastructure reproducible, build Compute Engine operating system images as part of deployment and operational processes.
2. Migrate VM disks to Persistent Disk with Migrate to VMs (for example a data disk attached to an EC2 VM, attached to a new Compute Engine VM), with minimal interruption.
3. Expose workloads to clients (see the mapping table).
4. Refactor deployment and operational processes to target Google Cloud.

Refactoring strategy for artifacts: provision Artifact Registry; store artifacts in both the source and Artifact Registry; deploy gradually to Google Cloud; store in Artifact Registry only; migrate earlier artifact versions if needed (for example with `gcrane` or Rackware SWIFT); decommission source repositories. If refactoring is substantial, run it as a separate project.

### Optimize

Iterate: assess the current environment, teams and optimization loop; establish requirements and goals; optimize; tune the loop.

## Options / Props

### AWS to Google Cloud product mapping

| AWS | Google Cloud |
|-----|--------------|
| AWS security groups, AWS Network Firewall policies and rules | Cloud Next Generation Firewall policies and rules; VPC firewall rules; VPC Service Controls (control outgoing traffic, mitigate data exfiltration) |
| SSH / RDP over public IP | Remove the public IP and use Identity-Aware Proxy (IAP) TCP forwarding (needs matching VPC firewall rules for the IAP reserved public IP range; check Windows Firewall for RDP) |
| Elastic Load Balancing (ELB) | Cloud Load Balancing (global and regional products at different OSI layers; self-managed or Google-managed TLS certificates) |
| Amazon Route 53 (domain registration) | Keep the registration with Route 53 (or another registrar) and update the domain's name servers to use Cloud DNS |
| Amazon Route 53 (public and private zones, records) | Cloud DNS (migrate the configuration) |
| AWS Shield and AWS WAF | Google Cloud Armor |
| EC2 instances | Compute Engine instances (Migrate to Virtual Machines) |
| EBS volumes | Persistent Disk (Migrate to Virtual Machines disk migration) |
| Build and deploy processes | Cloud Build, Cloud Deploy, Infrastructure Manager; Artifact Registry |

## Notes

- The source has no code. The block above is a borrowed command, and the source also links Console and AWS documentation steps.
- Distance lines: `gcp-compute` holds Compute Engine; `gcp-networking` holds VPC and Cloud DNS; `gcp-load-balancing` holds Cloud Load Balancing; `gcp-security` holds Cloud Armor and IAP; `gcp-architecture` holds the Migrate to Google Cloud design guides and the Well-Architected Framework.
- Try Migrate to Virtual Machines migrations in a disposable project first; migrating VMs and disks and decommissioning the source are costly and can be irreversible.
- Source: https://docs.cloud.google.com/architecture/migrate-amazon-ec2-to-compute-engine (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/migrate/containers/docs/mcdc-aws-collection-tutorial

## Related

- [discover-aws-assets.md](./discover-aws-assets.md)
- [create-an-aws-source.md](./create-an-aws-source.md)
- [migrate-amazon-eks-to-gke.md](./migrate-amazon-eks-to-gke.md)
- [mcdc-aws-collection-tutorial.md](./mcdc-aws-collection-tutorial.md)
