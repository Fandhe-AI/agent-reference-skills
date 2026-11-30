---
source: https://docs.cloud.google.com/migration-center/docs/discovery-and-assessment-overview
---

# Discovery, assessment and collection methods

Discovery finds all components of your infrastructure (physical machines, VMs, databases); assessment groups the collected servers and databases, compares migration preferences and generates a total cost of ownership (TCO) report. Migration Center supports three collection approaches: automated one-time, automated continuous, and manual data import. A typical discovery takes a few weeks on average.

## Signature / Usage

### How discovery works

- Install the Migration Center discovery client to collect data for multiple days (continuous collection).
- Use the `mcdc` CLI to perform a one-off scan, for example of a VMware environment.
- Run automated scripts to collect data from other cloud providers or from databases, then import the data into Migration Center.

### Collection methods

- Automated one-time collection: a snapshot at a given time. Download and run the `mcdc` CLI, scan the infrastructure, then export the configuration and performance data to Migration Center. Historical performance and networking data are included if available at the hypervisor level.
- Automated continuous collection: install the discovery client on a Windows machine and let it scan periodically.
- Manual data import: collect data from other cloud providers with automated scripts, fill in template tables (specifications, performance, disk data), or upload RVTools data.

### Example scan command

An `mcdc` CLI scan of an IP range, the first step of an automated one-time collection (see [mcdc-ip-range-scan.md](./mcdc-ip-range-scan.md)).

```bash
./mcdc discover ipscan --ranges IP_RANGE
```

## Options / Props

### Choose your data collection tool

You can combine tools, for example start with a manual or one-time collection and then switch to continuous collection.

| Collected environment | Automated (one-time) | Automated (continuous) | Manual collection and import |
|---|---|---|---|
| Virtual machines on vCenter | `mcdc` CLI | Discovery client | Upload RVTools data |
| Virtual machines on other hypervisors | `mcdc` CLI (1) | Discovery client | Manually create and upload data tables |
| Physical servers | `mcdc` CLI (1) | Discovery client | Manually create and upload data tables |
| AWS EC2s | `mcdc` CLI | Discovery client (2) | Not available |
| AWS assets | `mcdc` CLI | Not available | Not available |
| Azure virtual machines (Preview) | `mcdc` CLI | Discovery client (2) | Not available |
| Databases | `mcdc` CLI | Not available | Discover and import databases |

(1) Use the `mcdc` CLI for Windows if you need to collect data directly from Windows hosts. (2) Using Discovery client IP range scan.

### Data collected for every server

| Category |
|---|
| Machine information |
| Configuration data |
| Utilization data |
| Network dependencies |
| Installed software |

## Notes

- Source: https://docs.cloud.google.com/migration-center/docs/discovery-and-assessment-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/start-asset-discovery (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/migration-center/docs/run-ip-range-scan
- Applies to servers and, with the `mcdc` CLI or manual import, to Microsoft SQL Server, MySQL and PostgreSQL databases; the discovery client does not support discovery and collection of database assets.
- The breadth of data collected depends on the collection method and on the security settings applied during setup. Other than IP addresses, Migration Center does not collect personally identifiable information (PII) or data subject to PCI or HIPAA compliance requirements, and does not collect data from within your applications or file storage. Collected data is used only to analyze your IT infrastructure for a cloud assessment and migration plan, and is never sold to third parties.
- Assessment capabilities named in the source: detailed reports on all aspects of the infrastructure, application and network dependencies, suggestions on Google Cloud products with costs in advance, and personalized recommendations to reduce costs and improve performance in your Google Cloud environment.
- The source also shows videos.
- Distance: Database Migration Service is in `gcp-databases-relational`; Transfer Appliance is in `gcp-storage`.

## Related

- [migration-center-overview.md](./migration-center-overview.md)
- [discovery-client-overview-and-setup.md](./discovery-client-overview-and-setup.md)
- [mcdc-cli-overview-requirements-download.md](./mcdc-cli-overview-requirements-download.md)
