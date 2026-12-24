---
source: https://docs.cloud.google.com/netapp/volumes/docs/configure-and-use/storage-pools/overview
---

# About storage pools

A storage pool is the container for volumes. All volumes in a pool share location, service level, VPC network, Active Directory policy, LDAP settings and CMEK policy. Billing is based on location, service level and pool capacity, independent of volume consumption.

## Signature / Usage

Pool lifecycle states (literal values from the source):

```text
CREATING -> READY
READY -> UPDATING -> READY
Flex Unified: DEGRADED (entered when the pool needs recovery for reasons other than a backend infrastructure change or an ONTAP upgrade)
```

Snippet: literal state names from this page (the twin has no code).

## Options / Props

| Service level | Throughput | Workload types |
|---|---|---|
| Flex Unified | Independent scaling of capacity and performance | General purpose, databases and applications, high-performance applications |
| Flex File | Default 16 KiBps per GiB of pool; custom: independent scaling up to 5 GiBps | General purpose |
| Standard | 16 KiBps per GiB of volume capacity | General purpose |
| Premium | 64 KiBps per GiB of volume capacity | Databases and applications |
| Extreme | 128 KiBps per GiB of volume capacity | High-performance applications |

| Pool creation time | Duration |
|---|---|
| Standard, Premium, Extreme | A few seconds |
| Flex File | 15 to 20 minutes |
| Flex Unified regular | About 20 minutes |
| Large capacity pools | About 45 minutes |

## Notes

- Flex File: effective September 15, 2026 you cannot create new Flex File storage pools (existing pools remain supported).
- Flex Unified ONTAP-mode pools configure Active Directory and LDAP in ONTAP, not through Google APIs or console.
- Regional pools keep two synchronous replicas in two zones (active and replica zone); a zone switch can pause file service. Zonal vs regional choice is available for Flex Unified and Flex File non-custom performance.
- A pool can have one Active Directory policy (several per region). Auto-tiering must be enabled on the pool first and the choice is permanent; for Flex Unified and Flex File custom performance enable it when you create the pool; for Premium and Extreme you can also enable it on existing pools. Large capacity vs regular Flex Unified pool type cannot be switched. Use a large capacity pool for more than 5 GiBps of throughput, or for more than 300 TiB in a single volume without auto-tiering.
- Large capacity pools are zonal, with six endpoints (default for projects that are not on the allowlist) or 12 endpoints (allow-listed GA since December 3, 2026; contact sales). With 12 endpoints, set the capacity, throughput and IOPS at pool creation; you cannot change them later. A six-endpoint pool cannot be converted; copy the data to a new large capacity volume in a 12-endpoint pool.
- Active Directory connection test (the source shows console steps): **Active Directory policies** > policy name > **Associated storage pools** > **Test Active Directory Connection**. It works for a policy associated with a Flex Unified Default-mode, Standard, Premium or Extreme pool. Flex File does not support it (create an SMB volume to test instead), and ONTAP-mode does not use Active Directory policies. The result covers only the time of the test. See https://docs.cloud.google.com/netapp/volumes/docs/configure-and-use/active-directory/test-ad-policy-connection.
- Premium and Extreme volumes can move between pools without data copy when location, network, AD, LDAP and CMEK settings match; other moves copy data and assign new access paths.
- Pool updates take a few seconds (Standard, Premium, Extreme) or several minutes (Flex File). A Flex Unified pool stays `UPDATING`, and its parameters cannot be edited, until the update completes; increasing capacity, throughput or IOPS might trigger a backend infrastructure change with reduced write performance and multiple I/O pauses of up to 60 seconds.
- An ONTAP upgrade keeps the pool `READY`, with multiple I/O pauses of up to 60 seconds; meanwhile you cannot update or delete the pool, configure CMEK, create a volume replication or start another upgrade.
- `DEGRADED` pools: no pool updates, cross-region replication, CMEK-backed volume creation, CMEK migration or CMEK pool creation; expect a brief I/O pause and reduced write performance during recovery.
- These planned changes and planned maintenance events are not subject to the SLA. To monitor maintenance, see [maintenance-events.md](./maintenance-events.md).
- Source: https://docs.cloud.google.com/netapp/volumes/docs/configure-and-use/active-directory/test-ad-policy-connection (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/netapp/volumes/docs/release-notes (December 3, 2026 entry; retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/netapp/volumes/docs/configure-and-use/storage-pools/overview (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [service-levels.md](./service-levels.md)
- [create-storage-pool.md](./create-storage-pool.md)
- [quotas.md](./quotas.md)
