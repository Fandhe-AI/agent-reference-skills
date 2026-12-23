---
source: https://docs.cloud.google.com/migration-center/docs/ramp-workload-tagging
---

# RaMP Workload Tagging, Migration Execution and Tools

How to tag Google Cloud projects with the RaMP Workload Identifier (curated tag key `google/deployment-wl-id`) so RaMP incentives can be calculated. This page also holds the migration execution guidance (sprint playbook, assess / plan / deploy / optimize cycle) and the table of migration and modernization tools that the RaMP Migrate phase refers to.

## Signature / Usage

### Tag workloads for RaMP incentives

Requirements:

- **Identify project(s):** a single Workload ID may span multiple projects, but do not mix resources from different RaMP Workload IDs within the same project.
- **Google curated tag key:** use `google/deployment-wl-id`, a Google managed Dynamic Tag Key already available in your Google Cloud organization (you do not create a new key). Google systems do not recognize a manually created tag, even if the same key name is used.
- **Tag binding at project level:** incentives are based on the project-level tag; resources tagged differently within a project do not affect incentive calculations.
- **Tag value:** identical to the Workload ID in the RaMP Agreement (the Workload Identifier is prefixed `WL-`; it is in section 3 of the Agreement and in the Google Cloud console organization once the Agreement is executed).

You cannot list the pre-created `google/deployment-wl-id` tag key until you bind a Workload Identifier to a project. To bind the tag the user needs the `resourcemanager.hierarchyNodes.createTagBinding` permission on the project (standard roles `Tag User`, `Owner` or `Editor`; or a custom role with that permission). The tag key is public, so permissions are only needed on the project.

### gcloud

Create the tag binding:

Adapted (not in the official docs): `projects/PROJECT_ID` is written `projects/PROJECT_NUMBER`, the form in the gcloud help and API examples.

```bash
gcloud resource-manager tags bindings create --parent="//cloudresourcemanager.googleapis.com/projects/PROJECT_NUMBER" --tag-value="google/deployment-wl-id/WORKLOAD_IDENTIFIER"
```

Verify it:

Adapted (not in the official docs): `projects/PROJECT_ID` is written `projects/PROJECT_NUMBER`, the form in the gcloud help and API examples.

```bash
gcloud resource-manager tags bindings list --parent="//cloudresourcemanager.googleapis.com/projects/PROJECT_NUMBER"
```

### Terraform

The Terraform Google provider must be version v7.17.0 or later.

The Cloud Resource Manager v3 API takes the tag value of a binding either as `tagValue` ("Must be of the form `tagValues/456`.") or as `tagValueNamespacedName` (`{parent_id}/{tag_key_short_name}/{short_name}`); not confirmed: whether the provider's `tag_value` argument accepts the namespaced form `google/deployment-wl-id/WORKLOAD_IDENTIFIER` that the source writes (the source requires provider v7.17.0 or later). If `terraform plan` rejects it, use the gcloud steps above.

```hcl
resource "google_tags_tag_binding" "binding" {
  parent = "//cloudresourcemanager.googleapis.com/projects/PROJECT_NUMBER"
  tag_value = "google/deployment-wl-id/WORKLOAD_IDENTIFIER"
}
```

### Troubleshoot workload tagging errors

If an incorrect tag was applied to a project, bind the correct tag to that project; Cloud Billing uses the last tag applied to calculate incentives. Not confirmed: whether a second value of `google/deployment-wl-id` can be bound to a project while the incorrect value is still bound; if `gcloud resource-manager tags bindings create` fails, remove the incorrect binding with `gcloud resource-manager tags bindings delete` (same `--parent` and `--tag-value` flags, `gcp-foundation`) and create the correct one. If a tag is bound to the wrong project, bind the RaMP tag to the correct project and then unbind it from the incorrect project (the gcloud CLI supports both `create` and `delete` for these bindings). Tagged spend can take up to three days to appear in the incentives program tracker.

### Migration execution (migration-execution)

Before execution, complete asset discovery, infrastructure assessment, migration planning, and review the Enterprise foundations blueprint and landing zone design. Each migration project is divided into waves; workloads in a wave are divided into move groups and migrated in sprints. Each sprint: prepare and integrate the migration tools, develop a sprint plan, execute it.

Execution cycle:

- **Assess:** keep doing discovery and assessment to recalibrate application / database to infrastructure mapping, the reverse mapping, dependencies across workloads, resource consumption, workloads not discovered in the first wave, new landing zone requirements and blocking issues.
- **Plan:** define the final scope of the sprints. Outputs: move group(s) in scope, migration sprint checklist, mitigations for blocking issues, migrate / build / test / deployment plan, rollback plan, scheduling of execution.
- **Deploy:** execute the plan and remove critical issues. Hold regular status meetings (not for troubleshooting; use separate sessions with technical experts). Outputs: plan updates, issue tracker updates, post-migration test results, CMDB updates (if applicable), results communication to stakeholders. If the plan fails, tests fail or a fix is impossible in the timeframe, execute the rollback plan, run application tests after the rollback and roll back external changes such as upstream and downstream systems configuration.
- **Optimize:** regroup, document lessons learned, resolve non-critical post-migration issues. Outputs: issue tracker updates, project knowledge base updates (if applicable).

### Migration and modernization tools (migration-modernization-tools)

The source presents the main tools that Google Cloud professional service teams use; the table below is in Options / Props. Additional tools it lists:

- Storage Transfer Service brings data to Cloud Storage from other cloud providers, online resources or local data (for example S3, Blob, Data Lake, on-premises file systems).
- Transfer Appliance is a hardware appliance for migrating large volumes of data (recommended for data that exceeds 20 TBs and up to 1 petabyte).
- Image Import imports virtual disks (golden images) into Google Cloud to create VMs; supports most virtual disk file formats, including VMDK and VHD.
- Third-party (reference only, not a statement of support by Google): RackWare Management Module (RMM), SUREedge (for example for on-premises non-vSphere virtualized environments), Data Validation Tool (open source Python CLI based on Ibis), HarbourBridge: Spanner Evaluation and Migration, HBase Tools (migrations to Bigtable), Migrate Hive tables to BigQuery.
- Build and deploy: Cloud Build, Artifact Registry, Cloud Deploy; for containers Kubernetes and Google Kubernetes Engine; for serverless App Engine flexible environment, Cloud Run functions and Cloud Run.
- Testing tools: choice depends on compatibility with technology stacks of workloads, degree of test automation, integration with CI/CD framework, defect logging and management, and test project and program management.

## Options / Props

### Sprint playbook building blocks

| # | Item | Description |
| --- | --- | --- |
| 0 | Migration tools architecture | Architecture of tools constituting a migration factory (tools for ongoing assessment, wave plan refinement, workload-specific migration, build, testing, deployment, and monitoring) |
| 1 | Migration checklist | Checklist for use before and during the migration sprint |
| 2 | Inventory | List of workloads that will be migrated to Google Cloud |
| 3 | Sprint runbook | Execution guidelines for migrating each workload |
| 4 | Migration plan | Step-by-step migration plan (process) to be followed during the migration sprint |
| 5 | Network and security rules | List of all of the firewall rules for ingress and egress on Google Cloud DNS changes during migration to Google Cloud |
| 6 | Risks and mitigation | Possible risks during the migration sprint and mitigation steps |
| 7 | Testing and validation | Test plan to validate functional and non-functional requirements |
| 8 | Rollback plan | Rollback steps by workload |
| 9 | Team composition | Team composition and roster with contact details |
| 10 | Governance | RACI matrix of migration execution team, cadence and reporting, escalation resolution mechanisms |

### Google Cloud migration tools

| Strategy | Tool | Source | Destination | Description |
| --- | --- | --- | --- | --- |
| Lift and shift | Migrate to Virtual Machines | On-premises VMware VMs; VMs from other cloud environments | Compute Engine | Tool to migrate virtual machines from on-premises and cloud environments to Google Cloud. |
| Lift and shift | VMware HCX | On-premises VMware VMs; VMware VMs running in alternate clouds | Google Cloud VMware Engine | Tool to migrate virtual machines (VMs) from on-premises environments to Google Cloud VMware Engine. VMware HCX abstracts vSphere-based on-premises and cloud resources and presents them to applications as one continuous resource, creating a hybrid infrastructure. |
| Replatform | Migrate to Containers | On-premises physical servers, VMs, GKE | GKE, Autopilot, GKE Enterprise, Cloud Run | Tool used to convert VM-based workloads into containers in Google Kubernetes Engine (GKE) or GKE Enterprise. Workloads can be migrated from VMs running on either VMware on-premises, AWS, Azure, or Compute Engine, giving the flexibility to containerize the existing workloads with ease. |
| Replatform | Datastream | PostgreSQL (including AlloyDB for PostgreSQL and AlloyDB Omni), MySQL, SQL Server, Oracle | Cloud Storage, BigQuery | Serverless change data capture (CDC) and replication service that synchronizes data reliably, with minimal latency. Replicates operational databases into BigQuery and can write the change event stream into Cloud Storage. Can be integrated with Dataflow templates to load destinations such as Cloud SQL and Spanner. |
| Replatform | Database Migration Service | PostgreSQL, MySQL, SQL Server, Oracle | Cloud SQL, AlloyDB for PostgreSQL | Serverless service that helps migrate PostgreSQL workloads into Cloud SQL and AlloyDB for PostgreSQL, MySQL and SQL Server workloads into Cloud SQL, and Oracle workloads into Cloud SQL for PostgreSQL or AlloyDB for PostgreSQL. Streamlines networking workflows, manages the initial snapshot and ongoing replication, and provides a status of the migration operations. |
| Refactor | BigQuery Data Transfer Service | Teradata, Amazon RedShift | BigQuery | Automates data movement from software-as-a-service apps to BigQuery on a scheduled, managed basis. |

## Notes

- Eligible spend only: "Pre-existing spend is ineligible for RaMP incentives. You cannot transfer pre-existing spend to a RaMP workload to earn incentives." Google might withhold incentives based on reasonably suspected ineligible spend or improper tagging.
- Permissive: the roles that can bind the tag include `Owner` and `Editor` (as the source lists them); `Tag User` or a custom role with `resourcemanager.hierarchyNodes.createTagBinding` grants less.
- Flags checked against the gcloud 593.0.0 help for `gcloud resource-manager tags bindings create` (`--parent` and `--tag-value` are required) and `gcloud resource-manager tags bindings list` (`--parent` is required). The Terraform block is the source's (indentation removed).
- Source inconsistency: the source's tools table repeats the Migrate to Virtual Machines row three times and the VMware HCX row twice, and has a truncated "Lift and shift" row; they are given once here.
- The source also shows the Workloads page in the Cloud Billing console and diagrams; tag binding itself can also be done in the console.
- Execution, tools, Database Migration Service, Storage Transfer Service, Transfer Appliance and image import are covered by other skills: Database Migration Service and Cloud SQL / AlloyDB in `gcp-databases-relational`; Storage Transfer Service and Transfer Appliance in `gcp-storage`; Image Import in `gcp-compute`; Datastream in `gcp-data-pipelines`; VMware HCX in `gcp-vmware-engine`; Cloud Build, Artifact Registry and Cloud Deploy in `gcp-devops`; resource tags in general in `gcp-foundation`.
- Adapted from the official docs: the source writes the gcloud `--parent` as `//cloudresourcemanager.googleapis.com/projects/PROJECT_ID`, while its Terraform example writes `projects/PROJECT_NUMBER`. The gcloud help for `gcloud resource-manager tags bindings create` ("Full resource name of the resource to attach to the tagValue", example `--parent=//cloudresourcemanager.googleapis.com/projects/1234`, `gcp-foundation`) and the Cloud Resource Manager v3 Discovery document (`TagBinding.parent`, "E.g. `//cloudresourcemanager.googleapis.com/projects/123`") use the project number, so the gcloud examples use `PROJECT_NUMBER`. Whether the project ID is also accepted is not confirmed.
- The "Eligible spend only" statement is taken from the HTML version of the tagging page; the `.md.txt` twin retrieved 2026-12-24 does not contain it.
- Source: https://docs.cloud.google.com/migration-center/docs/ramp-workload-tagging (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/migration-execution (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/migration-modernization-tools (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [ramp-user-guide.md](./ramp-user-guide.md)
- [ramp-overview.md](./ramp-overview.md)
