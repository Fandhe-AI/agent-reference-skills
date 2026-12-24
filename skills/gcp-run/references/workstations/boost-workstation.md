---
source: https://docs.cloud.google.com/workstations/docs/boost-workstation
---

# Boost configurations

A boost configuration lets users start a workstation temporarily with more resources: a larger machine type, GPUs, a larger boot disk, or nested virtualization. With automatic failover (generally available since December 8, 2026), Cloud Workstations can also use it when Compute Engine lacks capacity for the default machine type.

## Signature / Usage

### Create a workstation configuration with a boost configuration

```bash
gcloud workstations configs create WORKSTATION_CONFIG_ID \
    --cluster=WORKSTATION_CLUSTER_ID \
    --region=LOCATION \
    --project=PROJECT_ID \
    --boost-config=id=BOOST_CONFIG_ID,machine-type=MACHINE_TYPE,accelerator-type=ACCELERATOR_TYPE,accelerator-count=ACCELERATOR_COUNT,enable-nested-virtualization=ENABLE_NESTED_VIRTUALIZATION,boot-disk-size=BOOT_DISK_SIZE,pool-size=POOL_SIZE,enable-automatic-failover=ENABLE_AUTOMATIC_FAILOVER
```

### Start a boosted workstation

```bash
gcloud workstations start WORKSTATION_ID \
    --cluster=WORKSTATION_CLUSTER_ID \
    --config=WORKSTATION_CONFIG_ID \
    --region=LOCATION \
    --project=PROJECT_ID \
    --boost=BOOST_CONFIG_ID
```

Without `--boost`, the system chooses a VM from the pool of the default configuration.

## Options / Props

### `--boost-config` keys

| Key | Description |
| --- | --- |
| `id` | ID of the boost configuration |
| `machine-type` | Machine type of the boosted VM instances, for example `e2-standard-4` |
| `accelerator-type`, `accelerator-count` | Type (for example `nvidia-tesla-t4`) and number of accelerator cards |
| `enable-nested-virtualization` | Whether to enable nested virtualization |
| `boot-disk-size` | Boot disk size in GB |
| `pool-size` | Number of boost VMs that the system keeps idle |
| `enable-automatic-failover` | Whether to fail over to this configuration automatically. Defaults to `false` |

### Automatic failover

- Set `enable-automatic-failover=true`, or `enableAutomaticFailover` in the `BoostConfig` API resource.
- The boost configuration must use a machine type from a different machine series than the default machine type. For example, if the default is `e2-standard-4`, use a series other than E2, such as `n2-standard-4`.
- It applies when a workstation starts without a specified boost configuration and Compute Engine can't provision the default machine type because of resource exhaustion.
- If several boost configurations have it enabled, they are evaluated in the order in which they appear in the workstation configuration until provisioning succeeds.
- It applies only to the active session. Later starts try the default machine type first.

## Notes

- For the API fields and their defaults, see `BoostConfig` in the generated REST schema pages of this skill; there, `enableAutomaticFailover` is listed only for the v1beta `BoostConfig`.
- Source: https://docs.cloud.google.com/workstations/docs/boost-workstation (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/workstations/docs/release-notes (December 8, 2026 entry; retrieved 2026-12-24)

## Related

- [create-configuration.md](./create-configuration.md)
- [architecture.md](./architecture.md)
- [quotas-and-locations.md](./quotas-and-locations.md)
