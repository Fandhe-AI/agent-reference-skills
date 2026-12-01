---
source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/process-monitoring
---

# Process Monitoring metrics

On Linux, Google Cloud's Agent for SAP (version 3.x) can monitor the processes of your SAP applications and their runtime states by collecting Process Monitoring metrics. You enable the collection after installing the agent on Compute Engine instances or Bare Metal Solution servers. The collection is supported only on Linux, not on Windows. The metrics help troubleshoot SAP issues and give observability for SAP HANA high-availability cluster configurations.

## Signature / Usage

### Notify the agent that a SID is under planned maintenance

The `/sap/mntmode` metric is set manually. The source gives this command for it:

Adapted (not in the official docs): the source shows this command flattened into the `/sap/mntmode` table cell; the line breaks are restored at the `\` continuations.

```text
google_cloud_sap_agent maintenance \
--enable=TRUE or FALSE \
--sid=SID
```

## Options / Props

### Types of Process Monitoring metrics (from agent version 2.6)

| Type | Metrics | Default collection frequency | Parameter that changes it |
| --- | --- | --- | --- |
| Fast-changing | `/sap/hana/availability`, `/sap/hana/ha/availability`, `/sap/hana/ha/replication` and `/sap/nw/availability` | 30 seconds | `process_metrics_frequency` |
| Slow-changing | All other Process Monitoring metrics | 120 seconds | `slow_process_metrics_frequency` |

### Metrics

The metric strings must be prefixed with `workload.googleapis.com`.

| Metric | Category | Description |
| --- | --- | --- |
| `/sap/hana/service` | SAP HANA | Numeric response code for SAP HANA service availability. `0`: Service is not running; `1`: Service is running |
| `/sap/hana/ha/replication` | SAP HANA | Numeric response code for SAP HANA system replication, based on SAP System ID, SAP Instance Number, and SAP Service Name. `0`: Error occurred. `10`: No system replication (standalone mode). `11`: Error occurred on the connection. `12`: The secondary system did not connect to the primary system since last restart of the primary system. `13`: Initial data transfer is in progress. In this state, the secondary system is not usable at all. `14`: The secondary system is syncing again. For example, after a temporary connection loss or restart of the secondary system. `15`: Initialization or sync with the primary system is complete and the secondary system is continuously replicating. No data loss occurs in the `SYNC` mode. |
| `/sap/hana/availability` | SAP HANA | Numeric response code for SAP HANA system availability, based on SAP System ID and SAP Instance Number. `0`: One or more processes are not active; `1`: All processes are active |
| `/sap/hana/ha/availability` | SAP HANA | Numeric response code for SAP HANA system high availability state, based on SAP system ID and SAP Instance Number. `0`: Unknown state; `1`: Current node is secondary; `2`: Primary node has error; `3`: Primary node is online but replication is not fully functional; `4`: Primary node is online with replication running |
| `/sap/hana/query/state` | SAP HANA | Numeric response code that represents the health check of SAP HANA based on the query `select * from dummy`. The value 0 indicates success. Any other value indicates failures. |
| `/sap/hana/query/overalltime` | SAP HANA | Reported only if `query/state` is `0`. This is the overall time taken by the query, including client side time and server side time, in microseconds. |
| `/sap/hana/query/servertime` | SAP HANA | Reported only if `query/state` is `0`. This is the time taken by the server to process the query, in microseconds. |
| `/sap/hana/log/utilisationkb` | SAP HANA | Specifies the disk space (KB) that the SAP HANA log volume is using. This metric is supported from version 3.8 of the agent. |
| `/sap/cluster/failcounts` | SAP HANA | The failcount value of the Linux HA resources. If the resource is not present, then there is no failcount registered. Otherwise, the cluster monitoring `crm_mon` reports the number of failed actions. |
| `/sap/cluster/nodes` | Pacemaker Cluster | Numeric response code that indicates the state of the Linux HA cluster state. `-10`: Unknown; `-1`: Unclean state; `0`: Shutdown; `1`: Standby; `2`: Online |
| `/sap/cluster/resources` | Pacemaker Cluster | Numeric response code that indicates if the Linux HA cluster resource is up and running. `-10`: Unknown; `0`: Failed; `1`: Stopped; `2`: Starting; `3`: Resource is in one of the following steady states: `Master`, `Slave`, or `Started` |
| `/sap/nw/availability` | SAP NetWeaver | Numeric response code for SAP NetWeaver system availability, based on SAP System ID, SAP Instance Number, and SAP Service Name. `0`: Unknown state; `1`: Current node is active or up |
| `/sap/nw/service` | SAP NetWeaver | Numeric response code for SAP NetWeaver service availability, based on SAP System ID, SAP Instance Number, and SAP Service Name. `0`: Service is not running; `1`: Service is running |
| `/sap/nw/icm/rcode` | SAP NetWeaver | Response code based on the HTTP 1.1 protocol of a non-authenticated ICM URL resource (local call). |
| `/sap/nw/icm/rtime` | SAP NetWeaver | Response time in milliseconds of a non-authenticated ICM URL resource (local call). |
| `/sap/nw/ms/rcode` | SAP NetWeaver | Response code based on the HTTP 1.1 protocol of a non-authenticated Message Server URL resource (local call). |
| `/sap/nw/ms/rtime` | SAP NetWeaver | Response time in milliseconds of a non-authenticated Message Server URL resource (local call). |
| `/sap/nw/ms/wp` | SAP NetWeaver | Number of the ABAP work processes (NW ABAP) or Java server nodes (NW Java) reported by the Message Server information page. |
| `/sap/nw/abap/proc/busy` | SAP NetWeaver | Number of the busy ABAP work processes by type, such as DIA, ICM, and DISP. |
| `/sap/nw/abap/proc/count` | SAP NetWeaver | Number of the all ABAP work processes by type, such as DIA, ICM, and DISP. |
| `/sap/nw/abap/queue/current` | SAP NetWeaver | The current number of ABAP queues used by the ABAP work processes, grouped by the work process types such as `DIA`, `ICM`, and `DISP`. |
| `/sap/nw/abap/queue/peak` | SAP NetWeaver | The peak number of ABAP queues used by the ABAP work processes, grouped by the work process types such as `DIA`, `ICM`, and `DISP`. |
| `/sap/nw/abap/sessions` | SAP NetWeaver | Number of the ABAP sessions by session type. |
| `/sap/nw/abap/rfc` | SAP NetWeaver | Number of the ABAP RFC connections by session type. |
| `/sap/nw/enq/locks/usercountowner` | SAP NetWeaver | Number of enqueue locks in SAP NetWeaver systems. If your system has a lot of open lock entries, then it can lead to performance issues for your users. |
| `/sap/mntmode` | Additional SAP metrics | Maintenance mode of the corresponding SAP System ID (SID) that has been set manually to indicate that the system is intentionally down (`maintenancemode = TRUE`). The value of this metric is used to suppress the alerts for the systems that are unavailable during planned maintenance. To notify the agent if a particular SID is undergoing planned maintenance, run the `google_cloud_sap_agent maintenance` command shown under Signature / Usage. |
| `/sap/service/_failed` | Additional SAP metrics | Indicates if the OS services related to SAP and cluster services failed. The exit code `0` represents a failure. |
| `/sap/service/is_disabled` | Additional SAP metrics | This metric is populated when the `pacemaker`, `corosync`, `sapconf`, `saptune`, and `sapinit` services are not enabled. |
| `/sap/hana/cpu/utilization` | Additional SAP metrics | Per-process CPU utilization (%) of SAP HANA processes. |
| `/sap/nw/cpu/utilization` | Additional SAP metrics | Per-process CPU utilization (%) of SAP NetWeaver processes. |
| `/sap/control/cpu/utilization` | Additional SAP metrics | Per-process CPU utilization (%) of SAP Control processes. |
| `/sap/hana/memory/utilization` | Additional SAP metrics | Per-process memory utilization (MB) of the HANA processes. |
| `/sap/nw/memory/utilization` | Additional SAP metrics | Per-process memory utilization (MB) of the NetWeaver processes. |
| `/sap/control/memory/utilization` | Additional SAP metrics | Per-process memory utilization (MB) of the SAP Control processes. |
| `/sap/hana/iops/reads` | Additional SAP metrics | Per-process read IOPS for SAP HANA processes. |
| `/sap/hana/iops/writes` | Additional SAP metrics | Per-process write IOPS for SAP HANA processes. |
| `/sap/nw/iops/reads` | Additional SAP metrics | Per-process read IOPS for SAP NetWeaver processes. |
| `/sap/nw/iops/writes` | Additional SAP metrics | Per-process write IOPS for SAP NetWeaver processes. |
| `/sap/infra/migration` | Google Cloud infrastructure metrics | Indicates if a Compute Engine instance is undergoing a live migration. |
| `/sap/pacemaker` | Additional SAP metrics | Numeric response code that conveys if the host includes a Pacemaker configuration. `0`: No Pacemaker configuration found; `1`: Pacemaker configuration found. Supported from version 3.2 of the agent. |
| `/sap/hana/volumes` | Additional SAP metrics | Exposes the following information about the mounted SAP HANA volumes: total size of the volume, used storage, available storage, and storage usage percentage. Supported from version 3.2 of the agent. |
| `/sap/networkstats/rtt` | Additional SAP metrics | The average round trip time, in milliseconds. TCP connection information related to your SAP HANA system, collected for sockets of the SAP HANA `hdbnameserver` process using the `ss` utility. |
| `/sap/networkstats/rcv_rtt` | Additional SAP Metrics | The time taken by the remote client to exhaust the current advertized remote receive window (RWIN) if no userspace consumption of that data has occurred. It is based on the observed bandwidth of the connection and returns a non-zero value. Collected like `/sap/networkstats/rtt`. |
| `/sap/networkstats/rto` | Additional SAP Metrics | The TCP re-transmission timeout, in milliseconds. Collected like `/sap/networkstats/rtt`. |
| `/sap/networkstats/bytes_acked` | Additional SAP Metrics | The number of bytes acknowledged. Collected like `/sap/networkstats/rtt`. |
| `/sap/networkstats/bytes_received` | Additional SAP Metrics | The number of bytes received. Collected like `/sap/networkstats/rtt`. |
| `/sap/networkstats/lastsnd` | Additional SAP Metrics | The time, in milliseconds, since the last packet was sent. Collected like `/sap/networkstats/rtt`. |
| `/sap/networkstats/lastrcv` | Additional SAP Metrics | The time, in milliseconds, since the last packet was received. Collected like `/sap/networkstats/rtt`. |
| `/sap/compute/os/memory/mem_free_kb` | Compute resources | The amount of memory (KB) that is left unused on the compute instance. This doesn't include buffer or cache memory. |
| `/sap/compute/os/memory/mem_available_kb` | Compute resources | An estimate of the memory (KB) that is available on the compute instance for starting new applications, without swapping. |
| `/sap/compute/os/memory/mem_total_kb` | Compute resources | The total usable memory (KB) that is available on the compute instance. |
| `/sap/compute/os/memory/buffers_kb` | Compute resources | The amount of memory (KB) used by kernel buffers. |
| `/sap/compute/os/memory/cached_kb` | Compute resources | The amount of memory (KB) used by the page cache and slabs. |
| `/sap/compute/os/memory/swap_cached_kb` | Compute resources | The amount of memory (KB) used by the swap space as cache. |
| `/sap/compute/os/memory/commit_kb` | Compute resources | The amount of memory (KB) that is committed to the processes of your SAP system. |
| `/sap/compute/os/memory/commit_percent` | Compute resources | The percentage of the memory that is committed to the processes of your SAP system. |
| `/sap/compute/os/memory/active_kb` | Compute resources | The amount of memory (KB) that has been used more recently and is usually not reclaimed unless required. |
| `/sap/compute/os/memory/inactive_kb` | Compute resources | The amount of memory (KB) that has been used more recently and is more eligible to be reclaimed for other purpose. |
| `/sap/compute/os/memory/dirty_kb` | Compute resources | The amount of memory (KB) that is waiting to be written back to disk. |
| `/sap/compute/os/memory/shmem_kb` | Compute resources | The amount of memory (KB) that is consumed in `tmpfs` filesystems. |
| `/sap/compute/os/memory/freemem_total` | Compute resources | The amount of memory (KB) provisioned on the compute instance and usable by the OS. |
| `/sap/compute/os/memory/freemem_used` | Compute resources | The amount of memory (KB) being actively used by the kernel and running SAP applications. |
| `/sap/compute/os/memory/freemem_free` | Compute resources | The amount of memory (KB) that is unused and readily available. |
| `/sap/compute/os/memory/freemem_shared` | Compute resources | The amount of memory (KB) that is shared between the processes running on the compute instance. |
| `/sap/compute/os/memory/freemem_buff/cache` | Compute resources | The amount of memory (KB) that is used by the kernel for buffers and page cache. |
| `/sap/compute/os/memory/freemem_available` | Compute resources | The amount of memory (KB) that is available for starting new applications without causing the system to swap. |
| `/sap/compute/os/memory/freeswap_total` | Compute resources | The amount of swap space (KB) that is configured on your compute instance. |
| `/sap/compute/os/memory/freeswap_used` | Compute resources | The amount of swap space (KB) that is being used. |
| `/sap/compute/os/memory/freeswap_free` | Compute resources | The amount of swap space (KB) that is unused and available. |

## Notes

- The `google_cloud_sap_agent maintenance` block is a fenced `bash` block inside the `/sap/mntmode` row of the source's metrics table; the Markdown twin flattens it into the cell ("```bash google_cloud_sap_agent maintenance \ --enable=TRUE or FALSE \ --sid=SID ```"), so it is shown here with its line breaks at the `\` continuations. `--enable=TRUE or FALSE` is the source's placeholder: pass `TRUE` or `FALSE`.
- Source: https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/process-monitoring (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The Process Monitoring metrics are chargeable metrics in Cloud Monitoring, priced by ingested volume; the frequency at which the agent queries your SAP systems affects the volume sent. For prices, see the Google Cloud Observability pricing page (https://cloud.google.com/stackdriver/pricing#monitoring-costs); prices are not copied here.
- Source inconsistency: the source says "Process Monitoring metrics are fast-changing metrics that are collected every 5 seconds by default", while its metric-types section gives 30 seconds (fast-changing) and 120 seconds (slow-changing) as defaults; the configuration guide also lists 30 seconds as the default of `process_metrics_frequency`.
- Source inconsistency: this page lists `/sap/hana/ha/replication` among the fast-changing metrics, while the configuration guide's `process_metrics_frequency` row names only `sap/hana/availability`, `sap/hana/ha/availability`, and `sap/nw/availability`.
- The source also describes viewing the metrics with the custom dashboards in the GoogleCloudPlatform/monitoring-dashboard-samples repository (`dashboards/google-cloud-agent-for-sap`); installation steps are on configure-process-monitoring.md.
- Cloud Monitoring itself is covered by the gcp-observability skill; live migration of Compute Engine instances is a gcp-compute topic.

## Related

- [configure-process-monitoring.md](./configure-process-monitoring.md)
- [monitoring-sap-hana.md](./monitoring-sap-hana.md)
- [workload-manager-evaluation.md](./workload-manager-evaluation.md)
