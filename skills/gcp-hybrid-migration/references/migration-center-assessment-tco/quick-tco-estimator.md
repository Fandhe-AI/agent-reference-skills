---
source: https://docs.cloud.google.com/migration-center/docs/quick_tco_estimator
---

# Quick TCO Estimator and Rapid Cost Estimate

Quick TCO Estimator (Preview) is a Gemini-powered tool in Migration Center that gives automated TCO estimates for migrating VMs and infrastructure to Compute Engine. This page also condenses the rapid cost estimate quickstart (On-premises calculator) from the generate-estimate page.

## Signature / Usage

### Create a Quick TCO estimate

In the Migration Center console open the **Quick TCO Estimator** card, click **Show details** then **Create new estimate**, enter a name, and either enter provisioned VMs, vCPUs, RAM (GB) and storage (TiB) manually and set the **GCE configuration** (region such as `us-central1`, machine family, machine series such as N4, disk family, disk type), or click **Calculate from a source file**, select RVTools sources (**Add sources** to add one) and click **Apply**. Use **Add group** to define groups that filter the results and exports.

### Upload RVTools data (optional)

In Migration Center click **Sources**, drag files into the **Upload files** dialog and click **Upload**. Migration Center classifies files as RVTools source when headers match; for `XLSX` it processes the `vInfo` and `vDisk` tabs.

### Chat prompt example

Enter a prompt at the bottom of the chat panel, for example `How does N4 series compare to E2 for this workload?`; **Clear chat** starts a new conversation. In **Artifacts**, **Create sheet** exports inventory or pricing data to Google Sheets (needs a Google Workspace account).

### Rapid cost estimate (quickstart)

In the console open **Migration Center Estimate cost**, enter an estimate name such as `demo_estimate`, select the **On-premises** calculator, **Start Estimate**, then **Start**. The example uses `78250` vCPUs (default storage to compute ratio 4:1 gives memory `313000`), `110` TB of storage, Oracle and SAP workloads (**% of total vCPUs running Oracle Database** `32`, Oracle Exadata `0`, Data Warehouse Database `0`, Oracle storage `50` GB, SAP Application `38`, SAP Database `12`), Windows Server `30` and free Linux `70` percent, a 5-year migration timeline with default pricing and discounts, then **Submit**. **Export** sends the results out.

### Offline cost analysis from the CLI

The offline HTML assessment report from the `mcdc` CLI also has a cost analysis section (a different feature from the console estimators above):

```bash
./mcdc report --format html --file REPORT_NAME.html
```

## Options / Props

### Availability and limits

| Item | Value |
|---|---|
| Launch stage | Preview |
| Regions | `us-central1`, `europe-west1`, `europe-west2`, `europe-west4` |
| RVTools file types | `csv` (specifically `vInfo.csv` and `vDisk.csv`) and `XLSX` workbooks |
| Max file size | 10GB per source |
| XLSX row limit | `vInfo` or `vDisk` tabs must not exceed 1,048,576 rows |
| `vDisk` headers | `VM UUID`, `VM`, `Capacity MiB`, `Disk path`, `Disk mode`, `Powerstate` |
| `vInfo` headers | `VM UUID`, `VM`, `Host`, `OS according to the configuration file`, `OS according to the VMware Tools`, `Powerstate`, `CPUs`, `Memory`, `Disks` |

### Source parameters

| Category | Parameters |
|---|---|
| Footprint scope | Provisioned VMs, vCPUs, RAM (GB), storage (TiB), region, machine family, machine series, disk family, disk type |
| Sizing and optimization | Monthly uptime, idle machines, on-premises vCPU utilization, CPU performance, disable SMT, on-premises memory utilization, on-premises disk utilization, storage headroom, network cost (% of compute and storage) |
| Premium OS licenses | RHEL 7 ELS add-on, RHEL, Ubuntu Pro, SLES, Windows Server, SQL Enterprise / Standard / Web (vCPU counts) |
| Pricing | CUDs plan (for example Standard 3 years), EDP or GCE discount, partner services funding (USD), spend milestone credits |
| Migration and support | Migration cost per VM, support level |
| On-premises: performance and capacity | CPU burst, memory burst, vCPU to core ratio, storage redundancy policy (for example FTT1/R1) |
| On-premises: financial and OpEx | Hardware life (years), raw storage price ($/GiB), monthly DC cost ($/host), IT ops annual salary ($), hosts per server / network / security admin |

### Result pages

| Tab | Content |
|---|---|
| Summary | Average GCE TCO (yearly and monthly, savings %), total workload scope, 5-year TCO, configuration |
| Technical breakdown | GCE configuration, on-premises estimations, detailed metrics (SMT status, CPU performance) |
| Pricing breakdown | Cost components (compute, storage, network, operation, OS licenses), default VM group, annual and 5-year TCO |

## Notes

- Quick TCO Estimator is Preview: subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms; Pre-GA features are available "as is" and might have limited support.
- For databases it evaluates TCO from the VM infrastructure you provide; SQL Server vCPU counts can be included for licensing, but database-specific inputs such as engine type or size are not accepted.
- Requirements: billing enabled, and typically the **Migration Center Admin** (`roles/migrationcenter.admin`) role; that role is broad (see [discovery-client-offline-export.md](./discovery-client-offline-export.md)). Export to Google Sheets requires a Google Workspace account.
- The quickstart's example result range is not copied (prices change). Estimates follow Google Cloud best practices and actual cost can be higher or lower. The quickstart's cleanup deletes the whole project (everything in it and custom project IDs are lost); try it in a disposable project.
- Snippet taken from https://docs.cloud.google.com/migration-center/docs/run-offline-assessment (summary HTML report); that report "includes a cost analysis section" based on the VMs' configuration details, such as number of CPUs, memory and storage, and excludes VMs that don't fit modernization targets. It is an offline CLI report, not the Quick TCO estimate.
- The source also shows the Console steps in more detail.
- Corrected from the official docs: "processes the `vInfo` and `vDisks` tabs" — https://docs.cloud.google.com/migration-center/docs/quick_tco_estimator. The same page's limits name `vDisk.csv` and the `vInfo` or `vDisk` tabs, and the RVTools tab is `tabvDisk` ([import-data-rvtools.md](../migration-center-import-assets/import-data-rvtools.md)); the text writes `vDisk`.
- Source: https://docs.cloud.google.com/migration-center/docs/quick_tco_estimator (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/generate-estimate (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The estimate overview and the default assumptions are at https://docs.cloud.google.com/migration-center/docs/estimate/overview and https://docs.cloud.google.com/migration-center/docs/estimate/review-defaults.

## Related

- [generate-tco-report.md](./generate-tco-report.md)
- [server-preferences.md](./server-preferences.md)
