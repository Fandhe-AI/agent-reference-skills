---
source: https://docs.cloud.google.com/migration-center/docs/troubleshooting/troubleshoot-discovery-client-cli
---

# Troubleshoot the discovery client CLI

When you upgrade the `mcdc` CLI, it performs an internal database schema upgrade that automatically creates a backup of the data collected and assessed by the previous version. In rare cases the upgrade does not complete because of a failure in upgrading the local database, which can corrupt the database and lose previously collected data. This page also holds a short note on monitoring tools for migrations.

## Signature / Usage

### Recover from a failed upgrade

If, after upgrading, running the latest version shows an error that the database upgrade failed, restore the database to a previous working version, then download the `mcdc` CLI version you used before the upgrade.

```bash
./mcdc discover recover-db
```

### Monitoring tools for migrations

To limit impact on performance and availability of the workloads being migrated, build a monitoring framework that captures metrics on the health of infrastructure components, network, services, databases, applications and end-user experience.

- Google Cloud Observability (integrated monitoring, logging and trace): Cloud Logging, Observability Analytics, Cloud Monitoring, Managed Service for Prometheus, Cloud Trace, Cloud Profiler.
- Active Assist, for day 2 optimizations: recommendations to reduce costs, increase performance, improve security and make more sustainable decisions.
- Third-party examples: Splunk, Dynatrace, AppDynamics, NewRelic.

## Notes

- While installing an older version of the `mcdc` CLI, don't remove the `mcdc` CLI directory that is created by the current version. On Linux machines, the lowest version of `mcdc` CLI that you can downgrade to is version 2.0.0.
- Download the previous version from the "download collector CLI" page: https://docs.cloud.google.com/migration-center/docs/download-collector-cli
- Placement: the monitoring-tools page has no code and no related page with code in this category, so it is folded here as a short section.
- The source links NewRelic to `appdynamics.com`; the list above names the products without links.
- Distance line: Cloud Logging and Cloud Monitoring are covered by the `gcp-observability` skill.
- Source: https://docs.cloud.google.com/migration-center/docs/troubleshooting/troubleshoot-discovery-client-cli (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/monitoring-tools (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [export-collected-data.md](./export-collected-data.md)
- [discover-azure-vms.md](./discover-azure-vms.md)
