---
source: https://docs.cloud.google.com/architecture/blueprints/vmware-engine-blueprint
---

# VMware Engine enterprise blueprint

The Google Cloud VMware Engine enterprise blueprint is a guide plus Terraform code (GitHub repository `GoogleCloudPlatform/enterprise-gcve-foundation`) that deploys a Google Cloud project with a VMware Engine private cloud, a Google-managed VMware Engine network and the VPC network peering connections. It runs on a foundation such as the enterprise foundation blueprint or Fabric FAST, and is aimed at cloud architects, platform administrators, VMware Engine administrators and engineers.

## Signature / Usage

### Autoscaling (operational best practice)

The blueprint's cost management section recommends autoscaling. The command below enables it on a cluster.

```bash
gcloud vmware private-clouds clusters update my-cluster \
    --location=us-west2-a --project=my-project \
    --private-cloud=my-private-cloud \
    --autoscaling-min-cluster-node-count=3 \
    --autoscaling-max-cluster-node-count=5 \
    --update-autoscaling-policy=name=custom-policy,\
node-type-id=standard-72,scale-out-size=1,\
storage-thresholds-scale-in=10,storage-thresholds-scale-out=80
```

### What the blueprint deploys

- A standalone VMware Engine project with a private cloud (management tools, backup, workload VMs, vCenter Server, NSX Manager, ESXi hosts, vSAN, NSX-T overlay network, VMware HCX), a Google-managed project for the VMware Engine network, and VPC network peering.
- Networking: a single Shared VPC network for a private cloud, or two Shared VPC instances (group costs and traffic per business unit); both in a single region. Hybrid connectivity through Cloud VPN or Cloud Interconnect with a Cloud Router using summary custom advertised routes; NSX segment routes summarized at Tier-0; DHCP through NSX-T DHCP Relay.
- DNS: a Cloud DNS zone as single resolution endpoint for management appliances; for a private cloud on a standard VMware Engine network a management DNS zone is auto-populated, and a zone binding is created automatically when the network is peered.
- Outbound options: through on-premises, through the VMware Engine Internet Gateway, or through the customer's attached VPC with an external IP address. Inbound options: through on-premises, through a customer VPC with Cloud Load Balancing and potentially Cloud Armor, or through VMware Engine with an external IP address.
- Logging: administrative actions to Cloud Audit Logs through a log sink; Google SecOps can ingest organization data, VMware service components and workloads.
- Monitoring: standalone Cloud Monitoring agent deployed in a managed instance group in the customer VPC (forwards vCenter metrics and syslog to Cloud Monitoring and Cloud Logging), with predefined dashboards.
- Backups: Backup and DR with a managed appliance in the customer VPC connected to the Google control plane through Private Google Access and websockets; backups are stored in Cloud Storage with file-level or whole-VM point-in-time restore.

### Deploy

Deploy the enterprise foundation blueprint, then the VMware Engine enterprise blueprint from its repository; or use the Fabric FAST stage "Google Cloud VMware Engine Stage" (`fast/stages/3-gcve-dev`). Without either foundation, verify these exist: an organization hierarchy with `development`, `nonproduction` and `production` folders; a Shared VPC network per folder; an IP address scheme for the private clouds; a DNS mechanism; firewall policies aligned with your security posture; internal-IP access to Google Cloud APIs; connectivity to on-premises; centralized logging; organizational policies; a deployment pipeline.

## Options / Props

### Key architectural decisions

| Decision area | Decision | Decision reasoning |
|---|---|---|
| Foundation | Implement on the enterprise foundation blueprint, Fabric FAST, or a foundation that meets the defined prerequisites. | Both provide the base capabilities that help enterprises adopt Google Cloud. |
| Compute | Deploy a single private cluster in a region, or two private clusters in two regions. | A single cluster simplifies management and cost optimization. |
| Compute | The blueprint deploys one spare node. | Capacity for failures, maintenance events and workload fluctuations while minimizing costs. |
| Compute | Backup and disaster recovery are managed with Backup and DR Service. | A managed service lessens administration. |
| Networking | Hybrid connectivity is enabled. | Connects on-premises with Google Cloud. |
| Networking | Private cloud uses a private, routable, contiguous IP space. | Easier IP management; routable space lets the private cloud reach on-premises. |
| Networking | Internet access through Cloud Load Balancing, protected by Cloud Armor. | Security posture, scalability and high availability. |
| Networking | Cloud DNS is enabled. | Resolves internal and external names. |

### Management subnets (example `10.0.0.0/24`)

| Subnet | Description | IP address range |
|---|---|---|
| System management | VLAN and subnet for ESXi hosts' management network, DNS server, vCenter Server | 10.0.0.0/26 |
| VMotion | vMotion network for ESXi hosts | 10.0.0.64/28 |
| HCX uplink | Uplink for HCX IX and NE appliances | 10.0.0.216/29 |
| VSAN | Storage traffic between ESXi hosts and vSAN | 10.0.0.80/28 |
| NSX-T host transport | ESXi host zone network connectivity | 10.0.0.128/27 |
| NSX-T edge uplink-N \[N=1-4\] | External access to services on the NSX-T network | 10.0.0.160/29, 10.0.0.168/29, 10.0.0.176/29, 10.0.0.184/29 |

### Service and edge service subnets (you must choose non-overlapping ranges)

| Subnet | Description | IP address range |
|---|---|---|
| Service-N \[N=1-5\] | Let VMs bypass NSX transport and use Google Cloud networking directly | 10.0.2.0/24, 10.0.3.0/24, 10.0.4.0/24, 10.0.5.0/24 |
| Edge service | Required if edge services (point-to-site VPN, internet access, external IP address) are enabled; determined per region | 10.0.1.0/26 |

### Autoscaling conditions from the source

| Item | Statement |
|---|---|
| Trigger | A specified condition sustained for at least 30 minutes. |
| Default | Autoscaling is disabled; enable it explicitly for each cluster. |
| Stretched cluster | The node count in the policy is added or removed per zone, which impacts billing. |
| Multiple metrics | OR logic for node addition, AND logic for node removal. |
| Maximums | Determined by the quotas in your project and the VMware Engine private cloud. |

### Other cost options

| Option | Statement |
|---|---|
| Committed use discounts | Apply to aggregate VMware Engine node usage in a region. |
| Core count limits | Reduce the effective CPU cores exposed to the guest OS (some software licenses require it). |
| Oversubscription | Standard practice and no additional charge; start with a 4:1 ratio when sizing enterprise workloads, then adjust. |
| Spare nodes | Clusters have at least one spare node (vSphere HA, billed); more spare nodes give guaranteed capacity but add cost and are managed by you. |

## Notes

- Source: https://docs.cloud.google.com/architecture/blueprints/vmware-engine-blueprint (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/clusters/update (gcloud 593.0.0 help). Autoscaling changes billed node counts; try it in a disposable project first.
- Suspected error left as written: the Service-N row says `[N=1-5]` but lists four ranges (10.0.2.0/24 to 10.0.5.0/24); the source's table has a duplicated "Foundation" decision row (shown once here), and the text writes "NST-T" for NSX-T in one place.
- The IP ranges, autoscaling 30-minute condition and spare-node statement agree with `networking-requirements.md`, `autoscale.md` and `overview.md` in this skill; the blueprint's allocations apply only to the example `10.0.0.0/24` range.
- The blueprint reaches the internet through a load balancer with Cloud Armor or through external IP addresses; external IP addresses and the Public IP Service open workloads to the internet, so use external access rules as in [best-practices-security.md](./best-practices-security.md).
- Distance: enterprise foundations blueprint and Well-Architected guidance are in `gcp-architecture`; Terraform is in `gcp-iac`; Cloud Armor in `gcp-security`; Cloud Load Balancing in `gcp-load-balancing`; Cloud DNS / Cloud NAT / VPC peering / Cloud VPN / Interconnect in `gcp-networking`; Backup and DR in `gcp-storage`; Cloud Logging / Monitoring in `gcp-observability`.
- The source also shows architecture diagrams and the "What's next" links (migration, compute, networking, security, storage and cost best practices).

## Related

- [best-practices-security.md](./best-practices-security.md)
- [gcve-advanced-network-security.md](./gcve-advanced-network-security.md)
