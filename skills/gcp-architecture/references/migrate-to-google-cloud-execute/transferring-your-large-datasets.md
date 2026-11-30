---
source: https://docs.cloud.google.com/architecture/migration-to-google-cloud-transferring-your-large-datasets
---

# Migrate to Google Cloud: Transfer your large datasets (team, requirements, transfer options)

Part of the "Migrate to Google Cloud" series. Covers planning a data transfer into Google Cloud: assembling the team, collecting requirements, and evaluating transfer options (cost, time, online vs offline, Google tools, security). Data transfer here means moving data without transforming it (for example, moving files as they are into objects). Migration approaches, preparation and integrity checks are on the companion page.

## Signature / Usage

### What is data transfer?

- Data transfer is the process of moving data without transforming it, for example, moving files as they are into objects.

#### Data transfer isn't as simple as it sounds

The transfer process in most enterprise environments involves:

- Devising a transfer plan that accounts for administrative time (deciding on a transfer option, getting approvals, dealing with unanticipated issues).
- Coordinating people: the team that executes the transfer, personnel who approve the tools and architecture, business stakeholders concerned with value and disruption.
- Choosing the right transfer tool based on resources, cost, time and other project considerations.
- Overcoming challenges: "speed of light" issues (insufficient bandwidth), moving datasets in active use, protecting and monitoring data in flight, ensuring the transfer succeeded.

#### Other projects related to data transfer

The source lists resources for other types of data transfer projects not covered in this document:

- If you need to transform your data (combining rows, joining datasets, filtering out personal identifiable information), consider an extract, transform, and load (ETL) solution that deposits data into a Google Cloud data warehouse.
- To migrate a database and related apps, see "Database migration: Concepts and principles" (https://docs.cloud.google.com/architecture/database-migration-concepts-principles-part-1).

### Step 1: Assembling your team

Typical roles and responsibilities:

- Enabling resources needed for a transfer: Storage, IT, and network admins, an executive sponsor, other advisors (for example, a Google Account team or integration partners).
- Approving the transfer decision: data owners or governors (internal policies on who may transfer what data), legal advisors (data-related regulations), a security administrator (internal policies on how data access is protected).
- Executing the transfer: a team lead, a project manager, an engineering team, on-site receiving and shipping (to receive appliance hardware).

Identify who owns each responsibility and include them in planning and decision meetings. "Poor organizational planning is often the cause of failed transfer initiatives." Assembling a team gives insight into business needs; it is a best practice to identify potential issues before investing time, money and resources.

### Step 2: Collecting requirements and available resources

Collect requirements first, then decide on a transfer option:

1. Identify what datasets you need to move. Use tools like Knowledge Catalog to organize data into logical groupings that are moved and used together; validate or update groupings with teams in your organization.
2. Identify what datasets you can move. Consider whether regulatory, security or other factors prohibit some datasets from being transferred. If data must be transformed before moving (for example, to remove sensitive data or reorganize), consider a data integration product like Dataflow or Cloud Data Fusion, or a workflow orchestration product like Managed Service for Apache Airflow.
3. For movable datasets, determine where to transfer each one:
   - Record which storage option you select. Typically the target is Cloud Storage; even if you need more complex solutions after applications are running, Cloud Storage is a scalable and durable option.
   - Understand which data access policies must be maintained after migration.
   - Determine whether data must be stored in specific regions.
   - Plan how to structure data at the destination (same as source or different).
   - Determine whether you need to transfer data on an ongoing basis.
4. Determine what resources are available to move them: Time (when must it complete), Cost (budget for the team and transfer costs), People (who executes), Bandwidth for online transfers (how much of your available bandwidth to Google Cloud can be allocated, and for what period).

Before evaluating options, assess whether any part of your IT model can be improved, such as data governance, organization and security.

#### Your security model

Members of the transfer team might be granted new roles in your Google Cloud organization. Data transfer planning is a good time to review IAM permissions and best practices for using IAM securely (https://docs.cloud.google.com/iam/docs/using-iam-securely). For example, you might place strict limits on write access to data archived for regulatory reasons, but allow many users and applications to write data to your test environment.

#### Your Google Cloud organization

- Storing data in the same project where you run your application may work but might not be optimal for management. Some developers might not have privilege to view production data; a developer could develop on sample data while a privileged service account accesses production data.
- You might keep the entire production dataset in a separate project and use a service account to allow access from each application project.
- Google Cloud is organized around projects; projects can be grouped into folders, and folders under your organization. Roles are established at the project level and access permissions are added to these roles at the Cloud Storage bucket levels, which aligns with the permissions structure of other object store providers.
- For hierarchy best practices see "Decide a resource hierarchy for your Google Cloud landing zone" (https://docs.cloud.google.com/architecture/landing-zones/decide-resource-hierarchy).

### Step 3: Evaluating your transfer options

Factors: cost, transfer time, offline versus online transfer options, transfer tools and technologies, security.

#### Cost

- Networking costs: ingress to Cloud Storage is free. If your data is hosted on a public cloud provider, expect an egress charge and potentially storage costs (for example, read operations); this applies for data coming from Google or another cloud provider. If your data is in a private data center you operate, you might incur added costs for setting up more bandwidth to Google Cloud.
- Storage and operation costs for Cloud Storage during and after the transfer.
- Product costs (for example, a Transfer Appliance).
- Personnel costs for assembling your team and acquiring logistical support.
- Pricing: see https://cloud.google.com/vpc/network-pricing.

#### Transfer time

- Ideally you can transfer 1 GB in eight seconds over a 1 Gbps network. For a huge dataset (for example, 100 TB) the transfer time is 12 days.
- Include in estimates: dataset size, bandwidth available for the transfer, a certain percentage of management time, and bandwidth efficiency.
- Avoid transferring large datasets out of the company network during peak work hours; an overloaded network blocks other mission-critical work.
- After data arrives in Cloud Storage, technologies such as Dataflow can process new files as they arrive.

#### Increasing network bandwidth

- Cloud-to-cloud between Google Cloud and other cloud providers: Google provisions the connection between cloud vendor data centers; no setup from you.
- Private data center to Google Cloud approaches: a public internet connection by using a public API; Direct Peering by using a public API; Cloud Interconnect by using a private API.
- Consider long-term connectivity needs; acquiring bandwidth only for a transfer may be cost prohibitive, but long-term use and organization-wide network needs might justify it. See "Choose a Network Connectivity product" (https://docs.cloud.google.com/network-connectivity/docs/how-to/choose-product).
- If transferring over the public internet, check with your security administrator whether company policy forbids it, check whether that connection is used for production traffic, and consider that large-scale transfers might degrade the production network.

#### Online versus offline transfer

Choose between transferring over a network (Cloud Interconnect or the public internet) or by using storage hardware. A chart in the source relates transfer sizes to speeds for various bandwidths (management overhead built in). Consider whether the cost of achieving lower latency (such as acquiring bandwidth) is offset by the value to your organization.

#### Options available from Google: `gcloud storage` command

- The standard tool for small- to medium-sized transfers over a typical enterprise-scale network, from a private data center or from another cloud provider to Google Cloud.
- It supports uploading objects up to the maximum Cloud Storage object size, but transfers of large objects are more likely to experience failures than short-running transfers.
- Especially useful when: transfers are as-needed or during command-line sessions; only a few files or very large files (or both); consuming the output of a program (streaming output to Cloud Storage); watching a directory with a moderate number of files and syncing updates with very low latencies.

#### Options available from Google: Storage Transfer Service for on-premises data

- Transfers from NFS storage to Cloud Storage; designed for large-scale transfers (up to petabytes of data, billions of files); full or incremental copies; managed graphical user interface.
- Especially useful when: sufficient bandwidth is available; a large base of internal users might find a command-line tool challenging; you need robust error-reporting and a record of all files and objects moved; you must limit impact on other data-center workloads (it can stay under a user-specified bandwidth limit); you want recurring transfers on a schedule.
- Set up by installing on-premises software (agents) on computers in your data center. Initiate transfers in the Google Cloud console with a source directory, destination bucket and time or schedule. It recursively crawls subdirectories and files and creates objects with the corresponding name (`/dir/foo/file.txt` becomes an object named `/dir/foo/file.txt`), automatically re-attempts on transient errors, shows files moved, speed and error samples, and produces a tab-delimited (TSV) record of all files touched and error messages. Agents are fault tolerant, self-updating and self-healing.

Things to consider:

- Use an identical agent setup on every machine: all agents must see the same NFS mounts in the same way (same relative paths); this is a requirement.
- More agents results in more speed (transfers are automatically parallelized across agents).
- Bandwidth caps can protect your workloads (set a cap to avoid impacting SLAs).
- Plan time for reviewing errors; the console shows a sample, and the full record of transfer errors can be loaded to BigQuery. Errors may come from running apps writing to the source during the transfer, or reveal issues such as permissions errors.
- Set up Cloud Monitoring for long-running transfers (agent health and throughput alerts), important for transfers that take days or weeks.

#### Options available from Google: Transfer Appliance

- Excellent for large-scale transfers, especially with limited bandwidth, when a fast connection is unavailable and acquiring more bandwidth is too costly.
- Especially useful when: your data center is remote with limited or no bandwidth; bandwidth is available but cannot be acquired in time; you have logistical resources to receive and connect appliances.
- Consider: you must be able to receive and ship back Google-owned hardware; latency for data into Google Cloud is typically higher than online, depending on your connection; "Transfer Appliance is available only in certain countries."
- Main criteria: cost and speed. At 1 Gbps, transferring 100 TB online takes over 10 days (likely fine if acceptable). At 100 Mbps (or worse from a remote location) the same transfer takes over 100 days, where an offline option is worth considering.
- You request an appliance in the Google Cloud console, indicate how much data you have, and Google ships one or more appliances to your location. You get a number of days for data capture and shipping back.

#### Options available from Google: Storage Transfer Service for cloud-to-cloud transfers

- Fully managed, highly scalable service to automate transfers from other public clouds into Cloud Storage (for example, Amazon S3 to Cloud Storage).
- For HTTP, give it a list of public URLs in a specified format; this requires a script providing each file's size in bytes and a Base64-encoded MD5 hash. If size and hash are unavailable from the source site you need local access to the files, in which case `gcloud storage` may be easier.
- Good for getting data and keeping it, particularly from another public cloud. For a cloud not supported by Storage Transfer Service, use the `gcloud storage` command from a cloud-hosted VM instance.

#### Third-party transfer products

For advanced network-level optimization or ongoing data transfer workflows, see Google Cloud partners (https://cloud.google.com/find-a-partner).

## Options / Props

### Deciding among Google's transfer options

| Where you're moving data from | Scenario | Suggested products |
|---|---|---|
| Another cloud provider (for example, Amazon Web Services or Microsoft Azure) to Google Cloud | --- | Storage Transfer Service |
| Cloud Storage to Cloud Storage (two different buckets) | --- | Storage Transfer Service |
| Your private data center to Google Cloud | Enough bandwidth to meet your project deadline | `gcloud storage` command |
| Your private data center to Google Cloud | Enough bandwidth to meet your project deadline | Storage Transfer Service for on-premises data |
| Your private data center to Google Cloud | Not enough bandwidth to meet your project deadline | Transfer Appliance |

### Security by product

| Product | Data at rest | Data in transit | Access to transfer product |
|---|---|---|---|
| Transfer Appliance | All data is encrypted at rest. | Data is protected with keys managed by the customer. | Anyone can order an appliance, but to use it they need access to the data source. |
| `gcloud storage` command | Access keys required to access Cloud Storage, which is encrypted at rest. | Data is sent over HTTPS and encrypted in transit. | Anyone can download and run the Google Cloud CLI. They must have permissions to buckets and local files in order to move data. |
| Storage Transfer Service for on-premises data | Access keys required to access Cloud Storage, which is encrypted at rest. The agent process can access local files as OS permissions allow. | Data is sent over HTTPS and encrypted in transit. | You must have object editor permissions to access Cloud Storage buckets. |
| Storage Transfer Service | Access keys required for non-Google Cloud resources (for example, Amazon S3). Access keys are required to access Cloud Storage, which is encrypted at rest. | Data is sent over HTTPS and encrypted in transit. | You must have IAM permissions for the service account to access the source and object editor permissions for any Cloud Storage buckets. |

## Notes

- Baseline security: online transfers with `gcloud storage` use HTTPS, data is encrypted in transit, and all data in Cloud Storage is by default encrypted at rest. With Transfer Appliance, security keys that you control can help protect your data. Engage your security team to ensure the plan meets company and regulatory requirements.
- Product setup (Storage Transfer Service, Transfer Appliance, Cloud Storage) belongs to the `gcp-storage` skill; migration products are planned for `gcp-hybrid-migration` (planned).
- Source inconsistency: the source says "Data is protected with keys managed by the customer" for Transfer Appliance; the Transfer Appliance documentation (https://docs.cloud.google.com/transfer-appliance/docs/4.0/security-and-encryption, retrieved 2026-11-30) states that the key encryption key can be either a customer-managed key or a Google-owned and managed key, and that no encryption is applied by Google between your devices and the appliance. Do not assume customer-managed keys by default, and do not assume protection on the network path between your devices and the appliance; choose the key option explicitly and secure that network and physical access yourself. Transfer Appliance is covered by gcp-storage.
- Source: https://docs.cloud.google.com/architecture/migration-to-google-cloud-transferring-your-large-datasets (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [transferring-your-large-datasets-migration-approaches.md](./transferring-your-large-datasets-migration-approaches.md)
- [deploying-your-workloads.md](./deploying-your-workloads.md)
