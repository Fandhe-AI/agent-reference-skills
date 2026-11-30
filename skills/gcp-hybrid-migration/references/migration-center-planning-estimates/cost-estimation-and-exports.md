---
source: https://docs.cloud.google.com/migration-center/docs/estimate/overview
---

# Migration Center Cost Estimation and Report Exports

Migration Center cost estimation generates rapid offline cost estimates for running workloads in Google Cloud, with default assumptions automatically applied for optimized configuration. Estimates are based on Google Cloud best practices; your actual cloud cost can be higher or lower. This page also holds the steps to export the asset inventory and collected performance data as reports.

## Signature / Usage

### Calculators and benefits (estimate overview)

- **On-premises:** rapid estimate for migrating on-premises infrastructure with minimal inputs; the default assumptions can be changed.
- **SAP:** estimate for hosting SAP workloads; choose the pricing track, migration timespan, applications and application sizes per deployment (built-in sizes estimate network bandwidth, physical memory, CPU power and I/O capacity).
- **Data warehousing:** estimate for running analytics and warehousing from other cloud platforms on BigQuery.
- **Google Cloud VMware Engine:** estimate for running the VMware platform as a fully managed service in Google Cloud.

Benefits: quick estimates for on-premises or other-cloud infrastructure; optimized default configurations; consistent estimates in an integrated Migration Center environment (compare costs and what-if scenarios); workload and OS selection (Oracle, SAP, Microsoft SQL Server, Windows, Linux) that affects the total; cost gauged across 5 years because migration waves take time and later waves take longer than the initial wave; export and share results.

### Start an estimate (start-estimation)

You can skip Migration Center activation and go to rapid cost estimation directly (otherwise activate Migration Center and review the roles and permissions required). In the console, open Migration Center **Estimate cost**, enter a name, and add the calculators for the environments to migrate (On-premise, SAP, Data warehousing, Google Cloud VMware Engine), then **Start estimate**. A previous estimate saved in a Google Sheets file can be imported and modified.

### On-premises infrastructure (infrastructure-details)

Enter best estimates for CPU, memory and storage; memory is the total aggregate across all systems in the data center and storage is the total aggregate footprint including direct-attached storage (DAS) and network-attached storage (NAS).

1. **Estimate basics:** choose the location for your workloads.
2. **Infrastructure:** enter the number of x86 vCPUs to migrate (data center memory is derived from the default memory to compute ratio, 4:1); optionally edit the compute sizing defaults; select **Include non-x86 infrastructure** if needed.
3. **Storage:** total storage in TB; percentage of file, block and object storage; storage location(s) (with several locations, a percentage distribution per location); optionally edit storage sizing defaults.
4. **Networking:** CDN data transfer out bandwidth in GB; calculate networking cost either as **Percentage of total compute cost** or from **Monthly network bandwidth** (TB per month and the percentage of external network traffic, excluding data center traffic).
5. Choose the currency.
6. **Non-x86:** for mainframes enter the mainframe MIPS capacity and choose **Colocation** or **Rehosting**; for Unix enter the number of UNIX vCPUs, the UNIX vCPU distribution and the Unix infrastructure type (**Managed Service Provider** or **Emulated**).

### Workloads and licenses (enterprise-workloads)

- In **Oracle and SAP workloads**, select the workloads. For Oracle give the percentage of x86 vCPUs per Oracle workload type and total Oracle database storage in GB; for SAP the percentage of x86 vCPUs per SAP workload type.
- In **Licenses for all other workloads** choose the operating systems for the remaining vCPUs (after excluding Oracle and SAP vCPUs), the percentage distribution, and the licensing model. **Pay as you go (PAYG)** is the default licensing model for all operating systems. For Windows Server and Microsoft SQL Server use **Determine your license eligibility** to find the licensing model you are eligible for.
- For Red Hat Enterprise Linux or SUSE Linux Enterprise Server choose a pricing track; the default pricing track is 3-year committed use discount.
- For Microsoft SQL Server give the percentage distribution per SQL license type and the percentage of vCPUs running Microsoft SQL Server.

### Google Cloud VMware Engine requirements (specify-vmware-engine-requirements)

1. On **Estimate cost**, start the **Google Cloud VMware Engine** card. Choose a pricing track (default: 3-year committed use discount with monthly payment).
2. Add a workload: name, workload type, **GCVE service type** (**Fully licensed**: buy VMware Cloud Foundation licenses from Google as part of your VMware Engine nodes; **Portable license**: use your own VMware Cloud Foundation licenses), **GCVE protected** (backup and disaster recovery on your VMware Engine nodes, if available), location (the available VMware nodes depend on the region), and basic requirements (optional number of VMs, vCPUs, total memory, total storage).
3. Optionally specify advanced sizing (table below; **Reset to defaults** restores them). CPU Overcommit values by workload type: `1-3` low, `4-6` moderate, `7-12` high.
4. In **Node configuration** review the recommended configuration (change the vSAN policy with **Change**), then **Submit**. By default the calculator recommends the node configuration with the lowest total cost of ownership (TCO); **Edit** changes the node configuration, **View details** shows the per-workload breakdown.

Advanced sizing options also include **Use large VMDKs** (VMs with VMDKs larger than 8 TB), **Use OR buffer** (vSAN Operations Reserve), **Management Cluster** (host management appliances such as vCSA, NSX-T Manager, NSX-T Edge Node), **HCX Mesh Deployed** (reserve capacity for HCX Mesh components) and **NSX-T Edge Size** (**Large** or **Extra Large**).

### SAP workload requirements (specify-sap-workload-requirements)

The SAP calculator takes your requirements for hosting SAP workloads on Google Cloud (SAP on Google Cloud itself is out of scope here) and produces a cost estimate on the results page. The flow is Console-only in the source. Before you start, complete the steps to start a cost estimate (above). On **Start your estimate** click **Start** in the **SAP** card.

1. Choose a pricing track (default: **3-year committed use discount**) and a **Primary location**.
2. **Add a deployment**: timeline start and end period; the application suites (**BO**, **BODS**, **BW/4HANA**, **Fiori**, **PO**, **S/4HANA**, **SAP NW ABAP**); per application a size, **HA** (redundant instances) and **DR** (a backup data center); optional **Additional storage** and **SAP Solution Manager (SolMan)**, each with optional **HA** and **DR**; **Done**.
3. Repeat for more deployments (each can have a different migration timeline), choose the currency (default US dollars), and **Submit**.

The application sizes are listed under **SAP sizing guidance** in Options / Props.

### Data warehouse requirements (specify-datawarehouse-requirements)

The data warehousing calculator takes your requirements for running data analytics and warehousing on BigQuery and produces a cost estimate on the results page. The flow is Console-only in the source. On **Start your estimate** click **Start** in the **Data warehousing** card.

1. **Add Warehouse**: name, BigQuery edition, **Region**, pricing track (default **3-year commitment**), **Environment** (Teradata, Snowflake or Exadata) and the environment details (**Data warehouse inputs** in Options / Props); **Done**.
2. Repeat for more warehouses, choose the currency (default US dollars), and **Submit**.

### Review and export estimate results (review-and-export-results)

The results show the estimated total cost for Google Cloud and the pricing for each environment (**View details** for the breakdown; click a component name for its calculation). **Add another environment**, **Remove from estimate**, **Start** and **Edit** adjust the environments. **Export** sends the results summary to a PDF file or Google Sheets.

### Export asset inventory and performance data (export-inventory-and-performance-data)

Reports are generated from the **Create reports** page (**Assets** > **Asset details export** or **Performance data export**) and as CSV, Microsoft Excel or Google Sheets (in your Google Drive).

- Asset details: export all in-scope assets, a filtered set (servers and databases must be filtered separately), groups of assets, or all out-of-scope assets (**All** > **Out of scope**).
- Performance data: daily aggregated metrics collected with the discovery client or the `mcdc` CLI. Choose the number of days (minimum 10, maximum 420) when you export. Export all assets (servers, databases or both), filtered assets (**Export servers** / **Export databases** tabs with the **Filter** tab, for example OS or fit level), or groups (**Export groups**). The all-assets export does not include assets marked as out of scope.
- **Recent exports** lists the last 100 reports you generated; you cannot see reports generated by other users or in other Google Cloud projects.

The offline HTML assessment report from the `mcdc` CLI also has a cost analysis section (a different feature from the console estimate and export above):

```bash
./mcdc report --format html --file REPORT_NAME.html
```

## Options / Props

### Compute sizing defaults (On-premises)

| Section | Field | Description | Default value |
| --- | --- | --- | --- |
| Server | Compute servers older than 5 years | The percentage of servers that are older than 5 years. | `50%` |
| Server | Efficiency factor for old Compute servers | The percentage of old servers that are efficient. | `55%` |
| Utilization | % of vCPUs not running 24x7 | The percentage of vCPUs that don't run 24x7. | `50%` |
| Utilization | % of time those vCPUs can be turned off (Compute) | The percentage of time these vCPUs can be turned off completely. | `20%` |
| Distribution of workloads | % of vCPUs (high-performance) | vCPUs reserved for high-performance workloads, such as databases, streaming, game servers, inference jobs. | `20%` |
| Distribution of workloads | Machine type (high-performance) | The machine type used for high-performance workloads. | `C3` |
| Distribution of workloads | % of vCPUs (balanced) | vCPUs reserved for workloads that require a balance of price and performance, such as microservices, web and app servers, business intelligence solutions. | `60%` |
| Distribution of workloads | Machine type | The machine type used for balanced workloads. | `N2` |
| Distribution of workloads | % of vCPUs (cost-optimized) | vCPUs reserved for workloads for which you want to minimize costs, such as development and testing environments, internal applications, batch processing jobs. | `20%` |
| Distribution of workloads | Machine type (cost-optimized) | The machine type used for cost-optimized workloads. | `E2` |
| Memory | Memory to Compute ratio (Compute) | Memory, in GB, to include for each vCPU. | `4` |

### Non-x86 sizing defaults

| Section | Field | Description | Default value |
| --- | --- | --- | --- |
| Emulation prices | Monthly Google Cloud cost per MIPS cost | The monthly cost for each MIPS running on Google Cloud. | `$4` |
| Emulation prices | Emulation cost for lift and shift | Monthly cost of running the mainframe emulator for lift and shift mainframe applications. | `$0` |
| Emulation prices | Price per month for Solaris emulation | Monthly cost for each Solaris emulation running on Google Cloud. | `$4` |
| Emulation prices | Price per month for Solaris emulation licensing | Monthly cost for each Solaris emulation licensing on Google Cloud. | `$0` |
| Emulation prices | Price per month for AIX emulation | Monthly cost for each AIX emulation running on Google Cloud. | `$4` |
| Emulation prices | Price per month for AIX emulation licensing | Monthly cost for each AIX emulation licensing on Google Cloud. | `$0` |
| Emulation prices | Price per month for HP UX emulation | Monthly cost for each HP UX emulation running on Google Cloud. | `$4` |
| Emulation prices | Price per month for HP UX emulation licensing | Monthly cost for each HP UX emulation licensing on Google Cloud. | `$0` |
| Emulation prices | Price per month for other emulation | Monthly cost for each of other emulation running on Google Cloud. | `$4` |
| Emulation prices | Price per month for other emulation licensing | Monthly cost for each of other emulation licensing on Google Cloud. | `$0` |
| Other CoLo prices | Mainframe CoLo monthly price | Monthly cost for each mainframe colocation running on Google Cloud. | `$4` |

### Storage sizing defaults

| Section | Field | Description | Default value |
| --- | --- | --- | --- |
| Persistent Disk (Block storage) | Storage footprint for HDD | Percentage of total storage in a persistent disk block storage resource with standard performance (hard disk drive). | `90%` |
| Persistent Disk (Block storage) | Storage footprint for SSD | Percentage in a persistent disk block storage resource with high-performance (solid state drive). | `10%` |
| Filestore (File storage) | Storage footprint for filestore HDD | Percentage of the total storage on Filestore with standard-performance (hard disk drive). | `50%` |
| Filestore (File storage) | Storage footprint for filestore SSD | Percentage of the total storage on Filestore with high-performance (solid state drive). | `50%` |
| Google Cloud Storage (Object storage) | Standard: High-frequency access | Object storage with high-frequency access (Standard); frequently accessed data such as websites, streaming videos, and mobile applications. | `20%` |
| Google Cloud Storage (Object storage) | Nearline: Low-frequency access | Lower cost; data stored for at least 30 days, such as data backup and long-tail multimedia content. | `40%` |
| Google Cloud Storage (Object storage) | Coldline: Low-frequency access | Very low cost; data stored for at least 90 days, such as disaster recovery. | `20%` |
| Google Cloud Storage (Object storage) | Archive: Once a year access | Lowest cost; data stored for at least 365 days, such as regulatory archives. | `20%` |

### Oracle sizing defaults

| Section | Field | Description | Default value |
| --- | --- | --- | --- |
| Oracle edition breakdown | % of Oracle Enterprise Edition vCPUs | Percentage of Oracle vCPUs on Oracle Enterprise Edition. | `70%` |
| Oracle edition breakdown | % of Enterprise Edition vCPUs on 10g | Percentage of Oracle Enterprise Edition vCPUs on Oracle Database 10g. | `10%` |
| Oracle edition breakdown | % of Oracle Standard Edition vCPUs | Percentage of Oracle vCPUs on Oracle Standard Edition. | `30%` |
| Oracle to PostgreSQL migration | % of Oracle Standard Edition migrating to PostgreSQL | Percentage of Oracle vCPUs migrating from Standard Edition to PostgreSQL. | `15%` |
| Oracle to PostgreSQL migration | % of Oracle 10g or older migrating to PostgreSQL | Percentage of Oracle vCPUs migrating from Oracle Database 10g or earlier to PostgreSQL. | `100%` |
| Replace Exadata | % of Exadata to Bare Metal Server | Percentage of Exadata vCPUs migrating to Bare Metal Solution. | `25%` |
| Replace Exadata | % of Exadata to BigQuery | Percentage of Exadata vCPUs migrating to BigQuery. | `25%` |
| Replace Exadata | % of Exadata to Exadata CoLo (Hosting) | Percentage of Exadata vCPUs migrating to colocated Exadata vCPUs running on Google Cloud. | `50%` |
| Replace Exadata | Exadata Storage in GB | The storage usage, in GB, for Oracle Exadata. | `0` |
| Additional migration defaults | Migrating reporting to BigQuery | Percentage of reporting vCPUs migrating to BigQuery. | `15%` |
| Additional migration defaults | Move test / dev databases to snapshots | Percentage of test or developer database vCPUs migrating to snapshots. | `25%` |
| Additional migration defaults | Better consolidation due to newer CPU / higher memory | Percentage of consolidation due to newer CPU or higher memory. | `25%` |
| Prices for Oracle to Google Cloud | Postgres price percentage on top of the Compute Engine monthly price | Percentage of Postgres price on top of the Compute Engine monthly price. | `80%` |
| Prices for Oracle to Google Cloud | BigQuery price percentage on top of the Compute Engine monthly price | Percentage of BigQuery price on top of the Compute Engine monthly prices. | `80%` |
| Prices for Oracle to Google Cloud | Exadata CoLo monthly price | Monthly price for colocated Exadata vCPUs running on Google Cloud. | `0` |

### SAP sizing defaults

| Section | Field | Description | Default value |
| --- | --- | --- | --- |
| SAP workload | SAP workload that is currently outsourced | Such as Systems Integrator and Managed Service Provider. | `30%` |
| SAP workload | % subject to geo-specific regulations/rules for applications | SAP vCPUs subject to geo-specific regulations or rules for applications. | `20%` |
| SAP database server | % SAP Servers older than 5 years | SAP server vCPUs that are older than 5 years. | `35%` |
| SAP database server | % system utilization of older SAP servers | Old SAP server vCPUs that are in use. | `60%` |
| SAP database server | Memory to vCPU ratio for SAP | The ratio of SAP RAM, in MB (sic, see Notes), and the number of SAP vCPUs. | `6` |
| SAP database server | % memory utilization for SAP | Percentage of memory used on SAP. | `90%` |
| SAP database server | % vCPUs not running 24x7 | SAP vCPUs that don't run 24x7. | `40%` |
| SAP database server | % of time those vCPUs can be turned off for SAP | Percentage of the time the SAP vCPUs can be turned off. | `20%` |
| SAP application server | % x86 | SAP vCPUs that are x86 vCPUs. | `90%` |
| SAP application server | x86 - Linux | SAP vCPUs that are x86 Linux vCPUs. | `80%` |
| SAP application server | x86 - Windows | SAP vCPUs that are x86 Windows vCPUs. | `20%` |
| SAP application server | % non-X86 on IBM Power - AIX | Non-x86 SAP application server vCPUs running on IBM Power Systems with AIX. | `100%` |
| Shapes to use for SAP database and applications | Shape to use for SAP apps | Possible values are `N2D Predefined`, and `N2D Standard`, `N2D High Memory` | `N2D Predefined` |
| Shapes to use for SAP database and applications | Shape to use for SAP databases | Possible values are `N2D Predefined`, `N2D Standard`, or `N2D High Memory`. | `N2D Predefined` |
| SAP database | Database on Oracle DB | SAP databases on Oracle DB. | `60%` |
| SAP database | Oracle DB on AIX | Oracle databases vCPUs on AIX. | `80%` |
| SAP database | Oracle DB on Linux | Oracle databases vCPUs on a Linux machine. | `20%` |
| SAP database | Database on MS SQL Server | SAP databases on MS SQL server. | `10%` |
| SAP database | MS SQL Server on Windows | MS SQL Server vCPUs on a Windows machine. | `100%` |
| SAP database | Database on Hana | SAP databases on Hana. | `15%` |
| SAP database | Hana on Linux | Hana vCPUs on a Linux machine. | `80%` |
| SAP database | Hana on Power Linux | Hana vCPUs on a Power Linux machine. | `20%` |
| SAP database | Database on Other (DB2, ASE, etc.) | SAP databases that are Other (DB2, ASE, etc.). | `15%` |
| SAP database | Other on AIX | Other databases (DB2, ASE, etc.) on AIX. | `80%` |
| SAP database | Other on Linux | Other databases (DB2, ASE, etc.) on a Linux machine. | `20%` |
| SAP prices | SAP application CoLo monthly price | Monthly price for SAP application colocation. | `0` |
| SAP prices | SAP database CoLo monthly price | Monthly price for SAP database colocation. | `0` |

### VMware Engine optional sizing defaults

| Field | Description | Default value |
| --- | --- | --- |
| CPU Overcommit | CPU overcommit factor; `1-3` low, `4-6` moderate, `7-12` high | `6` |
| RAM Overcommit | RAM overcommit factor | `1` |
| vSAN Optimization | **None**, **Compression**, or **Deduplication and compression** | **Compression** |
| vSAN Optimization factor | Ratio between the allocated storage and the actual amount written to the vSAN | `1.7` |
| vSAN SLA threshold | Reserved vSAN storage capacity, in %, for updates, upgrades and other operational tasks | `20%` |
| System CPU | Maximum amount of system CPU consumption, in % | `15%` |
| System RAM | Default system RAM reservation, in % | `5%` |
| HT Weight | Amount of hyperthreading boost effect, in % | `25%` |

### SAP sizing guidance: SAP BO (instances grow with size, not machine size)

| Number of instances | Number of vCPUs for App, Production | Memory Size for App (GB), Production | SAP BO Size |
|---|---|---|---|
| 1 | 16 | 64 | Small |
| 2 | 16 | 64 | Medium |
| 4 | 16 | 64 | Large |
| 8 | 16 | 64 | X-Large |

### SAP sizing guidance: SAP BODS

| Number of vCPUs for App, Production | Memory Size for App (GB), Production | BODS Size |
|---|---|---|
| 8 | 32 | Small |
| 16 | 64 | Medium |
| 32 | 128 | Large |

### SAP sizing guidance: SAP BW/4HANA

| Number of vCPUs for DB, Production | Memory size for DB (GB), Production | BW/4HANA Size |
|---|---|---|
| 32 | 256 | X-Small |
| 64 | 512 | Small |
| 96 | 1433 | Medium |
| 168 | 3844 | Large |
| 416 | 5888 | X-Large |

### SAP sizing guidance: SAP Fiori

| Number of vCPUs for App, Production | Memory Size for App (GB), Production | Fiori Size |
|---|---|---|
| 8 | 32 | XX-Small |
| 8 | 32 | X-Small |
| 8 | 32 | Small |
| 16 | 64 | Medium |
| 16 | 64 | Large |
| 16 | 64 | X-Large |

### SAP sizing guidance: SAP PO

| Number of vCPUs for DB, Production | Memory Size for DB (GB), Production | PO Size |
|---|---|---|
| 4 | 16 | Small |
| 8 | 32 | Medium |
| 16 | 64 | Large |

### SAP sizing guidance: SAP S/4HANA (by Full User Equivalent (FUE) or memory; choose the next tier if memory is higher than the FUE tier)

| Usage Tier | Memory size for HANA DB (GB), Production and QAS | S/4HANA Size |
|---|---|---|
| 136 to 550 FUE | 256 | X-Small |
| 551 to 1000 FUE | 512 | Small |
| 1001 to 2000 FUE | 1024 | Medium |
| 2001 to 4000 FUE | 2048 | Large |
| 4001 to 6000 FUE | 3072 | X-Large |

### SAP sizing guidance: SAP NW ABAP

| Memory size HANA DB (GB), Production | NW ABAP Size |
|---|---|
| 128 | X-Small |
| 128 | Small |
| 256 | Medium |
| 512 | Large |
| 961 | X-Large |

### Data warehouse inputs: Teradata

| Field | Default |
|-------|---------|
| Teradata generation | Select one |
| TCore count | `0` |
| % average usage of TCores | `75%` |
| % sustained usage of TCores | `50%` |
| % CPU used for index/stats | `10%` |
| % CPU used for disaster recovery | No default stated |
| % CPU for data ingestion and maintenance | `5%` |
| Total compressed storage in Teradata (GB) | No default stated |
| BigQuery storage (active / long-term) | `20%` / `80%` |

### Data warehouse inputs: Snowflake

| Field | Default |
|-------|---------|
| Snowflakes credits per month | No default stated |
| % average usage of Snowflakes credits (average core utilization of existing workloads) | `75%` |
| % sustained usage of Snowflakes credits | `50%` |
| Total compressed storage for your cluster in Snowflake (GB) | No default stated |
| BigQuery storage (active / long-term) | `20%` / `80%` |

### Data warehouse inputs: Exadata

| Field | Default |
|-------|---------|
| Exadata model | Select your platform |
| Number of database servers; number of storage servers | Total numbers you have |
| % average usage of Exadata servers | `75%` |
| % sustained usage of average workload | `50%` (minimum system utilization as a percentage of total system size) |
| Total compressed storage in Exadata | Sum of active and long-term compressed storage in GB |
| BigQuery storage (active / long-term) | `20%` / `80%` |

### Export limits

| Item | Value |
| --- | --- |
| Performance data export range | Minimum 10 days, maximum 420 days |
| Recent exports | Last 100 reports; only your own, in the current Google Cloud project |
| Formats | CSV, Microsoft Excel, Google Sheets |

## Notes

- Constraints stated in the source: Storage footprint for HDD and SSD must add up to `100%`; Filestore HDD and SSD must add up to `100%`; the four object storage percentages must add up to `100%`; Oracle Enterprise Edition and Standard Edition vCPU percentages must add up to `100%`; the three Exadata destinations must add up to `100%`; the SAP database mix (Oracle DB, MS SQL Server, Hana, Other) must add up to `100%`. The defaults are based on customer best practices; the source says "You must modify them for specific use cases only."
- Snippet taken from https://docs.cloud.google.com/migration-center/docs/run-offline-assessment (the summary HTML report); that report "includes a cost analysis section" that estimates the cost of running modernized workloads in Google Cloud based on the VMs' configuration details, such as number of CPUs, memory and storage, and excludes VMs that don't fit modernization targets. It is an offline CLI report, not the console estimate; the cost estimation twins have no code of their own.
- Source inconsistency: the SAP defaults table says the SAP memory ratio is in MB; the compute ratio is in GB. Both are kept as written.
- The source also shows the Console click-paths for every step and the Google Sheets import of a saved estimate.
- Prices are not copied; see Google Cloud pricing pages for the pricing tracks. VMware Engine itself is covered by the `gcp-vmware-engine` skill; SAP on Google Cloud and BigQuery are out of this skill's scope (`gcp-bigquery` holds BigQuery).
- Source: https://docs.cloud.google.com/migration-center/docs/estimate/overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/estimate/start-estimation (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/estimate/infrastructure-details (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/estimate/enterprise-workloads (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/estimate/review-defaults (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/estimate/specify-vmware-engine-requirements (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/estimate/review-and-export-results (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/export-inventory-and-performance-data (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

### SAP and data warehouse estimates

- Sustained usage for Exadata can be calculated with the source's formula `U = mu(u) - sigma(u)`, where `U` is the sustained usage, `mu(u)` the average system utilization and `sigma(u)` the standard deviation of the system utilization (the source writes it as LaTeX).
- Select a BigQuery edition from the **Select edition** list (editions: https://docs.cloud.google.com/bigquery/docs/editions-intro). Storage pricing: https://cloud.google.com/bigquery/pricing#storage. Prices are not copied here.
- A cost estimate is shown for each deployment or warehouse; **View details** shows the cost breakdown, and for SAP you can click an application name for its breakdown, the arrow beside an environment for each environment, and the arrow beside a system name for its configuration. One unit of additional storage includes 100 GB of block storage and 49 GB of Cloud Storage. If you completed an estimate for another environment, click **Start** in the matching card on the results page.
- Next steps: review and export the estimate results (see "Review and export estimate results" above; https://docs.cloud.google.com/migration-center/docs/estimate/review-and-export-results).
- The SAP sizing guidance and data warehouse source pages have no code.
- Distance line: BigQuery itself is covered by the `gcp-bigquery` skill; SAP on Google Cloud is out of this skill's scope.
- Source: https://docs.cloud.google.com/migration-center/docs/estimate/specify-sap-workload-requirements (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/estimate/sap-sizing-guidance (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/estimate/specify-datawarehouse-requirements (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [ramp-overview.md](./ramp-overview.md)
- [assessment-rules-and-database-preferences.md](./assessment-rules-and-database-preferences.md)
