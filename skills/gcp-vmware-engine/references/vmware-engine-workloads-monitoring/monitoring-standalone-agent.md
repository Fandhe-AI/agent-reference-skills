---
source: https://docs.cloud.google.com/vmware-engine/docs/environment/howto-cloud-monitoring-standalone
---

# Set up Cloud Monitoring with a standalone agent

A standalone agent forwards vCenter metrics and logs of one private cloud to Cloud Monitoring and Cloud Logging. Each private cloud needs a separate agent, hosted in a Compute Engine VM or a VMware VM. Metric types begin with `external.googleapis.com/vmware/vcenter`, and the vCenter FQDN is tagged as part of the namespace.

## Signature / Usage

### Configure the agent to access vCenter

Copy the example file, then edit the copy in `/opt/bpagent/config/metrics/sources` (keep the key structure of the installed example file).

```bash
cp /opt/bpagent/config/metrics/examples/vmware_vcenter.yaml /opt/bpagent/config/metrics/sources
```

Set the vCenter connection keys listed under "vCenter connection keys" below: `host` is the FQDN of the vCenter Server Appliance (`VCSA_FQDN`), `username` the solution user account the agent uses (`SOLUTION_USER_ACCOUNT`), and `password` the password of that account (`SOLUTION_USER_PASSWORD`).

### Configure the agent to report to Google Cloud

```bash
cp /opt/bpagent/config/log_agent.example.yaml /opt/bpagent/config/log_agent.yaml
```

At the bottom of `log_agent.yaml` enter the project and the JSON key file path. For agent host VMs created in Compute Engine, remove or comment out the `credentials_file` line.

Adapted (not in the official docs): the backticks around `PROJECT_ID` and `JSON_KEY_FILE` in the values are removed.

```text
...
- id: my_project_destination
  project_id: PROJECT_ID
  type: google_cloud_output
  credentials_file: /opt/bpagent/config/destinations/google_cloud/JSON_KEY_FILE
```

`PROJECT_ID` is the ID of the project where you want to output logs, and `JSON_KEY_FILE` the name of your service account private key file.

To export ESXi host syslog messages to Cloud Logging, the source adds an entry with `id: vmware-esxi-logs` to `/opt/bpagent/config/log_agent.yaml`; its keys are listed under "ESXi syslog input keys" below.

### Start and stop the agent

```bash
systemctl start bpagent
```

```bash
systemctl stop bpagent
```

## Options / Props

### vCenter connection keys (`vmware_vcenter.yaml`)

| Key | Value in the source example |
|-----|-----------------------------|
| `collection_interval` | `1m0s` |
| `connection_info` | Empty in the source listing (see Notes) |
| `connection_timeout` | `"30"` |
| `enable_performance_counters` | `"true"` |
| `host` | `VCSA_FQDN` |
| `password` | `SOLUTION_USER_PASSWORD` |
| `performance_counter_end_time` | `""` |
| `performance_counter_query_timeout` | `"15"` |
| `performance_counter_start_time` | `""` |
| `port` | `"443"` |
| `sdk_path` | `""` |
| `ssl_config` | Not reproduced here (see Notes) |
| `username` | `SOLUTION_USER_ACCOUNT` |

### ESXi syslog input keys (`log_agent.yaml`)

| Key | Value in the source example | Comment in the source example |
|-----|-----------------------------|-------------------------------|
| `id` | `vmware-esxi-logs` | — |
| `listen_address` | `0.0.0.0:514` | A syslog address |
| `enable_tls` | `false` | Enable TLS for the TCP listener |
| `certificate_file` | `/opt/cert` | File path for the X509 TLS certificate chain, only relevant if enable_tls is true |
| `private_key_file` | `/opt/key` | File path for the X509 TLS private key, only relevant if enable_tls is true |
| `start_at` | `end` | whether or not to start parsing logs from `end` of file or `beginning` |
| `type` | `vmware_vcenter` | — |
| `output` | `my_project_destination` (the `id` of the destination entry above) | — |

### Agent host VM requirements

| Item | Requirement |
|------|-------------|
| Operating system | Red Hat Enterprise Linux 9; SLES 15; Ubuntu 20.04 LTS, 22.04 LTS or 24.04 LTS |
| Memory | At least 4 GB of RAM |
| Disk | 300 MB installation space; installation directory `/opt/bpagent` |
| Tools | `curl` CLI utility installed |
| Network | Port 443 (TCP) to vCenter Server (default); `monitoring.googleapis.com:443`; `logging.googleapis.com:443` |
| Compute Engine host | VPC network peered to the private cloud VPC network containing the resources to monitor |

### Syslog forwarding ports

| Source | Setting |
|--------|---------|
| vCenter and NSX | In the **Server** / **FQDN or IP Address** field enter the agent host VM; protocol **TCP**, port `5142` |
| ESXi hosts | Change the agent listening port from `5142` to `514` and use `514` for vCenter and NSX too; keep the ESXi target port `TCP/514` |

### Dashboards (Sample Library > VMware)

| Dashboard | Content |
|-----------|---------|
| Overview | Key resources such as data centers, clusters and VMs |
| Contention | Storage, CPU, memory and networking utilization; top VMs and hosts by demand |
| Virtual machine performance | VM performance indicators filterable by instance name |

### Collected metrics (prefix `external.googleapis.com/vmware/vcenter.` omitted)

| Resource and metric type | Description |
|---|---|
| `cluster.cpu.available` | CPU available in a cluster, in megahertz |
| `cluster.memory.available` | Memory available in a cluster, in bytes |
| `cluster.cpu.threads` | Number of CPU threads in a cluster |
| `cluster.cpu.effective` | Effective CPU in a cluster from all running hosts. Hosts that are unresponsive or in maintenance mode are not counted. |
| `cluster.effective_hosts` | Number of effective hosts in a cluster. Hosts that are unresponsive or in maintenance mode are not counted. |
| `cluster.memory.effective` | Effective memory in a cluster from all running hosts. Hosts that are unresponsive or in maintenance mode are not counted. |
| `cluster.hosts` | Number of hosts in a cluster |
| `cluster.vsan.latency` | vSAN latency of a cluster, in microseconds |
| `cluster.vsan.throughput` | vSAN read-write throughput of a cluster, in bytes |
| `cluster.vsan.iops` | vSAN IOPS of a cluster |
| `cluster.vsan.congestions` | vSAN congestion value of a cluster |
| `cluster.vsan.oio` | vSAN outstanding I/O (oio) in a cluster |
| `datacenter.cpu.average_host_utilization` | Average host utilization of a data center, as a percentage |
| `datacenter.clusters` | Number of clusters in a data center |
| `datacenter.datastores` | Number of datastores in a data center |
| `datacenter.hosts` | Number of hosts in a data center |
| `datacenter.host_systems` | Number of host systems in a data center |
| `datacenter.hosts/powered_on` | Number of powered on hosts in a data center |
| `datacenter.hosts/powered_off` | Number of powered off hosts in a data center |
| `datacenter.disk/space` | Total disk space in a data center, in terabytes |
| `datastore.capacity_bytes` | Capacity of a datastore, in bytes |
| `datastore.capacity_utilization` | Capacity utilization of a datastore, as a percentage |
| `host_system.network.transmitted_packets` | Number of network packets transmitted by the host system |
| `host_system.network.received_packets` | Number of network packets received by the host system |
| `host_system.dropped_packets` | Number of network packets dropped by the host system |
| `host_system.network.adapters` | Number of host system network adapters |
| `host_system.memory.utilization` | Memory utilization of the host system, as a percentage |
| `host_system.memory.utilization_ratio` | Memory utilization ratio of the host system |
| `host_system.memory.used` | Memory used by the host system, in megabytes |
| `host_system.disk.read` | Disk read of the host system, in kilobytes per second |
| `host_system.disk_latency` | Disk latency of the host system, in milliseconds |
| `host_system.cpu.usage` | CPU usage of the host system, as a percentage |
| `host_system.cpu.utilization_ratio` | CPU utilization ratio of the host system |
| `host_system.cpu.capacity` | CPU capacity of the host system, in megahertz |
| `host_system.cpu.reserved_capacity` | Reserved CPU capacity of the host system, in megahertz |
| `host_system.cpu.average_speed` | Average CPU speed of the host system, in megahertz |
| `host_system.cpu.used` | CPU used by the host system, in megahertz |
| `host_system.vsan.throughput` | vSAN read-write throughput of the host system, in bytes |
| `host_system.vsan.iops` | vSAN IOPS of the host system |
| `host_system.vsan.latency` | vSAN latency of the host system, in microseconds |
| `host_system.vsan.client_cache_hits` | vSAN client cache hits of the host system |
| `host_system.vsan.client_cache_hit_rate` | vSAN client cache hit rate of the host system, as a percentage |
| `host_system.vsan.congestions` | vSAN congestion value of the host system |
| `resource_pool.memory.swapped_bytes` | vCenter swapped memory, in megabytes |
| `resource_pool.memory.shared_bytes` | vCenter shared memory, in megabytes |
| `resource_pool.memory.private_bytes` | vCenter private memory, in megabytes |
| `resource_pool.memory.shares` | Number of vCenter memory shares |
| `resource_pool.memory.overhead_usage_bytes` | vCenter memory overhead usage, in megabytes |
| `resource_pool.memory.host_usage_bytes` | vCenter memory host usage, in megabytes |
| `resource_pool.memory.active_guest_usage_bytes` | vCenter memory active guest usage, in megabytes |
| `resource_pool.memory.balloon_size` | Size of the vCenter balloon memory, in megabytes |
| `resource_pool.cpu.usage` | CPU used by vCenter, in megahertz |
| `resource_pool.cpu.shares` | Number of CPU shares in the resource pool, in megabytes |
| `vm.memory.ballooned` | Size of the VM balloon memory, in megabytes |
| `vm.network.throughput_bytes` | Network throughput of the VM, in kilobytes per second |
| `vm.memory.used_percent` | Memory used by the VM, as a percentage of available memory |
| `vm.memory.usage_bytes` | Memory used by the VM, in megabytes |
| `vm.disk.throughput_bytes` | Disk read-write throughput of the VM, in kilobytes per second |
| `vm.disk.used_percent` | Disk usage of the VM, as a percentage of available storage |
| `vm.disk.usage_bytes` | Disk usage of the VM, in bytes |
| `vm.disk.free_bytes` | Available disk space of the VM, in bytes |
| `vm.cpu.used_percent` | CPU usage of the VM, as a percentage of available CPU |
| `vm.cpu.usage` | CPU usage of the VM, in megahertz |
| `vm.cpu.ready_percent` | CPU of the VM that's ready but unable to run, as a percentage |
| `vm.vsan.throughput` | vSAN read-write throughput of the VM, in bytes |
| `vm.vsan.iops` | vSAN IOPS of the VM |
| `vm.vsan.latency` | vSAN latency of the VM, in microseconds |
| `vm.vsan.readCount` | vSAN read count of the VM |
| `vm.vsan.writeCount` | vSAN write count of the VM |
| `vsphere.cpu.available` | CPU available across clusters managed by vSphere, in gigahertz |
| `vsphere.memory.available` | Memory available across clusters managed by vSphere, in gigabytes |
| `vsphere.clusters.total` | Number of clusters managed by vSphere |
| `vsphere.clusters` | Count of clusters managed by vSphere with the cluster status color code (like green, grey, red, or yellow) |
| `vsphere.cpu.cpus` | Total number of host system CPU cores managed by vSphere |
| `vsphere.datacenters` | Number of data centers managed by vSphere |
| `vsphere.datastores.total` | Number of datastores in vSphere |
| `vsphere.datastores` | Count of datastores managed by vSphere with the datastore status color code (like green, grey, red, or yellow) |
| `vsphere.disk.space` | Total attached disk space in vSphere, in terabytes |
| `vsphere.host_systems` | Number of host systems in vSphere |
| `vsphere.hosts` | Count of host systems managed by vSphere with the host system status color code (like green, grey, red, or yellow) |
| `vsphere.network.adapters` | Number of network adapters in vSphere |
| `vsphere.hosts.powered_off` | Number of powered off hosts in vSphere |
| `vsphere.hosts.powered_on` | Number of powered on hosts in vSphere |
| `vsphere.virtual_machines.total` | Number of VMs across all vSphere clusters |
| `vsphere.virtual_machines` | Count of VMs managed by vSphere with the VM status color code (like green, grey, red, or yellow) |

## Notes

- Prerequisites: enable the Cloud Monitoring API; identify a solution user account and set a strong password; create the agent host VM. To obtain agent binaries and installation steps, contact Cloud Customer Care.
- The service account needs the **Monitoring Admin** role for metrics and the **Logs Writer** role for logs. Monitoring Admin is broader than the agent needs for writing metrics; the source specifies it. For a VMware VM host, create a JSON key and copy it to `/opt/bpagent/config/destinations/google_cloud`; the same JSON key is used for metrics and logging. Protect the key file and the vCenter password in `vmware_vcenter.yaml` (plain text on the agent host). For Compute Engine hosts Google manages key rotation of the connected service account.
- Left out: the source's `vmware_vcenter.yaml` listing. It sets `ssl_config: "No Verify"`, which turns off TLS certificate verification of the vCenter connection while the agent sends the solution user credentials, and the source gives no other `ssl_config` value. The listing is also shown flat (every key at the same indentation directly under `connection_info:`), so which keys belong under `connection_info` cannot be confirmed from the source; keep the structure of the example file installed in `/opt/bpagent/config/metrics/examples/`.
- The source's ESXi input uses `enable_tls: false` on `0.0.0.0:514`, so syslog is received unencrypted from any source that can reach the port; the source does not add other controls. If you use port `514` for ESXi syslog, keep the target port on the agent `TCP/514` in the ESXi configuration.
- Caution (source): be aware of your service account key refresh intervals. If your private key expires, generate a new private key and update `log_agent.yaml` with any filename changes.
- Cost: the standalone agent is at no additional cost, but collected metrics are charged at standard custom metric rates.
- Agent host on a VMware VM can be cost efficient when you have unused capacity, but you manage key rotation yourself.
- vCenter and NSX syslog forwarding to the agent uses the steps in [forward-syslog.md](./forward-syslog.md); the agent uses TCP and port `5142` and must be running.
- Dashboard definitions are also stored in the GoogleCloudPlatform/monitoring-dashboard-samples repository on GitHub.
- The source also shows the Console steps for creating the service account, key and dashboards.
- Generic Cloud Monitoring and Cloud Logging content (alerting policies, Metrics Explorer, pricing) belongs to `gcp-observability`.
- Corrected from the official docs: the destination entry wrote ``project_id: `PROJECT_ID` `` and ``credentials_file: /opt/bpagent/config/destinations/google_cloud/`JSON_KEY_FILE` ``; a value that starts with a backtick is not a valid YAML plain scalar, and a backtick in the path would be part of the file name, so the backticks are removed.
- Left out: the source's ESXi syslog input listing. All its keys after `- id: vmware-esxi-logs` are at the indentation of the `-` itself, so the listing is not one list entry as written, and the source gives no other form of it; the keys and values are in the table "ESXi syslog input keys" instead. Follow the structure of the installed `log_agent.example.yaml`; which list the entry belongs to is not shown by the source. The source's comment for `listen_address` reads ``"A syslog address of the form `:`"`` (the address format is lost in the source).
- Source: https://docs.cloud.google.com/vmware-engine/docs/environment/howto-cloud-monitoring-standalone (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [forward-syslog.md](./forward-syslog.md)
- [configure-secops.md](./configure-secops.md)
