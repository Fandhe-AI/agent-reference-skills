---
source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/requirements
---

# Distributed Cloud connected installation requirements

Requirements to meet before you procure Google Distributed Cloud connected hardware: certified G1 and G2 server platforms, procurement through a Google-certified systems integrator (SI), minimum support, information for Google, backup power, networking (address blocks, firewall ports, bandwidth) and the network connectivity validation tool.

## Signature / Usage

### Validate connectivity before ordering

The validation tool checks DNS, NTP, switch management connectivity, Google API endpoint connectivity and VPN connectivity. Download the release for your platform (`siteDiscovery.exe` for Windows, `siteDiscovery` for Linux) from the tool's Releases page on GitHub, download `playbook.yaml` into the same directory, then run it from that directory.

On Windows:

```text
siteDiscovery.exe
```

On Linux:

```bash
chmod +x siteDiscovery
./siteDiscovery
```

When the tool completes, it writes a report file to the directory from which it was run and prints a confirmation message similar to the following:

```text
Write report to /usr/local/google/home/myuseraccount/site-discovery-report_20260526-190033.txt ... Done
```

View the report file. For example:

```bash
cat /usr/local/google/home/myuseraccount/site-discovery-report_20260526-190033.txt
```

## Options / Props

### Certified platforms

| Platform | Hardware |
|---|---|
| Distributed Cloud connected servers G1 | A group of three Dell XR11 1U rackmount machines |
| Distributed Cloud connected servers G2 | A Dell XR8000r chassis populated with three XR8610t machine sleds |

### Servers G1 configurations

| | G1 (medium) | G1 (large) |
|---|---|---|
| Configuration | 3 rackmount Dell XR11 1U machines with local SSD storage | 3 rackmount Dell XR11 1U machines with local SSD storage |
| Purpose | Medium-scale general-purpose computing | Large-scale general-purpose computing |
| CPU | 32 vCPUs per machine | 64 vCPUs per machine |
| GPU | 1 NVIDIA L4 GPU (optional) per machine | 1 NVIDIA L4 GPU (optional) per machine |
| RAM | 64 GB per machine | 128 GB per machine |
| Storage | 1.6 TB SSD per 1U machine | 3.2 TB SSD per 1U machine |
| Power | Dual 1400W (1800W in EU Lot 9 countries), AC only | Dual 1400W (1800W in EU Lot 9 countries), AC only |

### Servers G2 configurations

All G2 configurations are 3 Dell XR8610t sled machines in a Dell XR8000r chassis with local SSD storage, GPU not supported, 3.84 TB SSD per sled machine, power dual 1400W (1800W in EU Lot 9 countries), AC only.

| | G2 (small 64GB) | G2 (small 128GB) | G2 (medium) | G2 (large) |
|---|---|---|---|---|
| Purpose | Small-scale general-purpose computing | Small-scale general-purpose computing that require extra memory | Medium-scale general-purpose computing | Large-scale general-purpose computing |
| CPU | 32 vCPUs per machine | 32 vCPUs per machine | 48 vCPUs per machine | 64 vCPUs per machine |
| RAM | 64 GB per machine | 128 GB per machine | 128 GB per machine | 128 GB per machine |

### Network requirements

| Item | Requirement |
|---|---|
| Server connections | At least two gigabit Ethernet connections per machine to your Top-of-Rack (ToR) switch, one in-band and one out-of-band; two in-band recommended. Six connections per chassis for a three-node deployment |
| Internet bandwidth | Downstream 20 Mbps, upstream 5 Mbps (minimum) |
| Machine management subnetwork | One (1) IP address per machine in your local network VLAN, public or RFC 1918 |
| Nodes subnetwork | One (1) IP address per machine in your local network VLAN, public or RFC 1918 |
| Load balancer pool | Six (6) IP addresses per machine in your local network VLAN, public or RFC 1918 |
| UPS (recommended) | Continuous power for a minimum of 20 minutes for battery systems and 15 seconds for inertial systems |

### Outbound management and monitoring ports

Stateful firewall required: it must track the outbound traffic and allow the returning inbound traffic.

| Function | Originating subnetwork | Destination | Protocol | Ports |
|---|---|---|---|---|
| DNS | machine management, nodes | `8.8.8.8` (default) | TCP, UDP | 53 |
| NTP | machine management, nodes | `time.google.com` `time1.google.com` `time2.google.com` `time3.google.com` `time4.google.com` | UDP | 123 |
| Management VPN | machine management | `192.178.18.0/23` | TCP, UDP | 443 |
| Management software downloads | machine management | `storage.googleapis.com` | TCP, UDP | 443 |
| Bootstrap and Management API | machine management | `*.gdce.google.com *.gdce.googleapis.com cache-management-prod.google.com offnetmanagement-pa.googleapis.com accounts.google.com cloud.google.com` | TCP, UDP | 443 |
| Monitoring service | machine management, nodes | `*.gdce.googleapis.com` | TCP, UDP | 443 |
| Container downloads | nodes | `*.k8s.io *.gcr.io` | TCP, UDP | 443 |
| Logging service | machine management, nodes | `*.gdce.googleapis.com` | TCP, UDP | 443 |

## Notes

- You cannot add or remove hardware from a zone after that hardware has been deployed; you procure all hardware before you provision each zone.
- Procurement is through a Google-certified SI in one of the certified configurations. Your responsibilities include space, power, cooling and other installation requirements, tax and regulatory compliance, deploying, repairing and decommissioning the hardware, and sanitizing the disk drives at the end of your contract.
- Minimum support: Enhanced Support (Enhanced Support or Premium Support customers meet it; otherwise purchase at least Enhanced Support).
- Provide when ordering, if applicable: your Google Cloud organization ID, whether to use an existing project or a new one, the target project ID, and the target number of zones.
- Workload traffic tagging: the `kube0` workload traffic can be tagged with a VLAN ID of your choice only if requested at order time; it cannot be enabled after the deployment is in service.
- Address blocks: the machine management and node subnetwork addresses must be contiguous; also provide the default gateway IP and subnet mask. These values cannot be changed after deployment. CIDR blocks are allocated per zone and must be unique per zone in a multi-zone deployment. Configure BGP sessions on peering edge routers to accept routes for the nodes and machine management subnetworks. If you use private IP addresses for the management subnetworks, configure NAT before advertising public IP addresses to the internet.
- Firewall: also allow management and monitoring traffic and workload traffic; workload rules are yours to define.
- Maintenance: Google remotely monitors the hardware. For hardware failures you coordinate a technician visit with your service partner; for Google-operated hardware Google schedules a technician.
- Validation tool: the source tells you to download the `siteDiscovery` release binary from GitHub and `playbook.yaml` from `https://github.com/GDC-ConsumerEdge/site-discovery/raw/refs/heads/main/playbook.yaml`, then make the binary executable and run it. The playbook comes from the moving `main` branch; verify the downloaded binary and inspect the playbook before you run the tool, or fetch both from a fixed release tag or commit.
- Pod and Service network address allocation, zone networks and clusters are covered by `gcp-networking` (Google Distributed Cloud connected networking); this page does not repeat them.
- Source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/requirements (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [order.md](./order.md)
- [order-api.md](./order-api.md)
- [zones.md](./zones.md)
