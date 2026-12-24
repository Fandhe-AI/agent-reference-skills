---
source: https://docs.cloud.google.com/migration-center/docs/troubleshooting/troubleshoot-discovery-client-cli
---

# Troubleshoot the discovery client CLI

When you upgrade the `mcdc` CLI, it performs an internal database schema upgrade that automatically creates a backup of the data collected and assessed by the previous version. In rare cases the upgrade does not complete because of a failure in upgrading the local database, which can corrupt the database and lose previously collected data. This page also covers SSH host key mismatch errors and holds a short note on monitoring tools for migrations.

## Signature / Usage

### Recover from a failed upgrade

If, after upgrading, running the latest version shows an error that the database upgrade failed, restore the database to a previous working version, then download the `mcdc` CLI version you used before the upgrade.

```bash
./mcdc discover recover-db
```

### Troubleshoot SSH host key mismatch errors

When running `discover ssh` in embedded mode or running `discover ips`, the `mcdc` CLI verifies target SSH host keys using trust on first use. It records each host key on first connection in `~/.ssh/known_hosts` on Linux or `%USERPROFILE%\.ssh\known_hosts` on Windows, and rejects later connections if the key changes with an error similar to the following (for `discover ips`, check the log file under `~/.mcdc/logs` on Linux or `%USERPROFILE%\.mcdc\logs` on Windows):

```text
SSH host key verification failed for HOST:PORT (in "KNOWN_HOSTS_PATH"; remove the stale entry with ssh-keygen -R if the host key legitimately changed): knownhosts: key mismatch
```

This error occurs when a target VM is rebuilt, reimaged, or reassigned to a different machine, or when an unauthorized machine intercepts the SSH connection. Before removing a stored key, confirm that the target VM's SSH host key legitimately changed. After a legitimate VM rebuild, remove the stale entry from `known_hosts`:

```bash
ssh-keygen -R HOST
```

For a non-default SSH port, pass `"[HOST]:PORT"` instead of `HOST`. If the error message shows a different `known_hosts` path, append `-f KNOWN_HOSTS_PATH`. Replace `HOST` with the IP address or hostname of the target machine, `PORT` with its custom SSH port, and `KNOWN_HOSTS_PATH` with the path shown in the error message. Then rerun `discover ssh` or `discover ips` to record the new host key automatically.

For the installed discovery client on Windows (GoogleMCDC service), clear the LocalSystem `known_hosts` file as described in [troubleshoot-discovery-client.md](../migration-center-planning-estimates/troubleshoot-discovery-client.md).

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
- Source: https://docs.cloud.google.com/migration-center/docs/troubleshooting/troubleshoot-discovery-client-cli (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/monitoring-tools (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [export-collected-data.md](./export-collected-data.md)
- [discover-azure-vms.md](./discover-azure-vms.md)
