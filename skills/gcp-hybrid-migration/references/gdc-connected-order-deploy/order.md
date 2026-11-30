---
source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/order
---

# Order Distributed Cloud connected hardware

How to order Google Distributed Cloud connected hardware: procurement model, prerequisites, contacts, site and network information, ordering in the Google Cloud console, supported countries and regions, and order statuses. Placing an order through the GDC Hardware Management API is on [order-api.md](./order-api.md). Meet the [installation requirements](./requirements.md) before you order.

## Signature / Usage

### Enable the GDC Hardware Management API

Required before you order, whether you use the Google Cloud console or the API. Use the following command:

```bash
gcloud services enable gdchardwaremanagement.googleapis.com
```

### Order in the Google Cloud console

The source gives these console steps; they are summarized here and not repeated as click-paths.

1. Open **Orders**, select the target project and click **Create single order**.
2. Fill **Order details**, **Select hardware** (server configuration, number of nodes, subscription months), **Add site info**, **Add zone info**, **Installation requirements**, then **Review details and submit** and click **Create**.
3. After **Create**, the order is in review; a Google Cloud sales representative reviews it, helps finalize the hardware configuration, collects further network, project and site information, and configures the hardware before delivery.

## Options / Props

### Hardware platforms

| Platform | Hardware |
|---|---|
| Distributed Cloud connected servers G1 | A group of three Dell XR11 1U rackmount machines |
| Distributed Cloud connected servers G2 | A Dell XR8000r chassis populated with three XR8610t machine sleds |

For the SKU list see the Distributed Cloud connected pricing page: https://docs.cloud.google.com/distributed-cloud/connected/pricing

### Prerequisites

| Item | Requirement |
|---|---|
| Google Cloud project | An administrator authorized to enable the Distributed Cloud Hardware Management API. The project that manages your clusters must be the same project used when ordering the hardware |
| API | GDC Hardware Management API enabled |
| IAM role | **GDC Hardware Management Admin** (`gdchardwaremanagement.admin`) |
| Contract | A valid, signed contract on file and a billing ID before Google can process a fulfillment request |

### Contacts and site information

| Item | Description |
|---|---|
| Order contact | Person who manages the deployment; company representative for sales and contracting |
| Site contact | Person responsible for the deployment site; schedules delivery, coordinates repairs and decommissioning |
| Zone and network contact | Person who integrates the hardware into the networking and power infrastructure; assists with joint troubleshooting |
| Order, site and zone identifiers | Meaningful identifiers; if you deploy one zone per site, use the site identifier as the zone identifier |
| Deployment country | Affects billing currency and hardware availability; create a separate order for each country |
| Region | Where your order and customer data is stored |
| Company information | Company name, email address, phone number, billing address |

### Network configuration information

| Network type | IP configuration name | Description |
|---|---|---|
| Machine management network | IPv4 machine management addresses in CIDR notation | One IP address per server for management traffic, from the machine management subnet |
| Machine management network | IPv4 machine management subnet in CIDR notation | Subnet for management traffic (infrastructure software updates, logs and metrics); large enough for the machine management address block plus the default gateway |
| Machine management network | Default gateway of the machine management subnet | Gateway IP address within the subnet |
| Kubernetes node traffic | IPv4 Kubernetes node addresses in CIDR notation | One IP address per server for Kubernetes traffic |
| Kubernetes node traffic | IPv4 address block for Kubernetes control plane VIPs in CIDR notation | One control plane VIP per cluster created in the edge zone; a `/32` block if you expect only one cluster, otherwise larger |
| Kubernetes node traffic | IPv4 Kubernetes subnet in CIDR notation | Subnet for container downloads, primary networking, logs and metrics, control plane traffic. Defaults to the IPv4 machine management subnet when empty; must hold the node addresses, control plane VIPs, default gateway and any planned primary network load balancer VIPs |
| Kubernetes node traffic | Default gateway of the Kubernetes subnet | Defaults to the default gateway of the machine management subnet when empty |
| Kubernetes node traffic | Kubernetes primary VLAN ID | By default in the same VLAN as machine management; separate them for segmentation |
| DNS name servers | DNS name server 1, DNS name server 2 | Used for DNS resolution; Google DNS if unspecified |

### Countries

Australia, Austria, Belgium, Brazil, Canada, Chile, Denmark, Finland, France, Germany, Hong Kong, Japan, India, Indonesia, Italy, Malaysia, Mexico, Netherlands, Norway, Poland, Saudi Arabia, Singapore, South Korea, Spain, Sweden, Switzerland, United Kingdom, United States, Uruguay.

### Supported Google Cloud regions

| Area | Regions |
|---|---|
| Asia | `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2` |
| Europe | `europe-central2`, `europe-north1`, `europe-west1`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9` |
| Middle East | `me-central1`, `me-west1` |
| Oceania | `australia-southeast1` |
| North America | `northamerica-northeast1`, `northamerica-northeast2`, `us-central1`, `us-central2`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`, `us-west8` |
| South America | `southamerica-east1`, `southamerica-west1` |

### Order statuses in the Google Cloud console

| UI Status | Meaning |
|---|---|
| Draft | The order is saved as draft |
| In review | Submitted and being reviewed by Google |
| Accepted | Google accepted the order and relayed it for fulfillment |
| Building Hardware | The hardware is being built and provisioned by your Google-certified SI |
| Shipping Hardware | The hardware is being shipped to the site address |
| Installing | The hardware is being installed at the site address |
| In progress | Order partially complete (for example some hardware delivered and installed) |
| Completed | The order is complete |
| Missing info | Additional information is needed from you |
| Action required | Immediate attention required due to a critical underlying issue |
| Cancelled | The order was rejected |

## Notes

- You directly procure the hardware in a Google-certified configuration, then contract with a Google-certified SI that deploys and manages it. Each deployment is tracked as an order in the Google Cloud console and through the Distributed Cloud Hardware Management API.
- For standard clusters the default **Number of nodes** is 3; single-node options are only available for customers on an allowlist. The details you provide must match your signed Google contract to avoid rejection or fulfillment delays.
- The requested installation date is automatically set to the first available date, typically 45 days after Google accepts the order.
- **Add zone info**: for **Cluster provisioning**, select **I will configure clusters at my site**, or provide cluster intent so Google delivers a preconfigured cluster. IP address templates are available; select **Custom IP** to enter addresses manually. A draft can be saved at any step with **Save as draft**.
- Recommended: create a separate Google Cloud project per administrative domain and do not create cross-project dependencies (order, zone and hardware resources, cluster resources, Cloud Monitoring logs and metrics, credentials).
- Region choice: map each zone to the Google Cloud region hosting its dependencies, or to its nearest supported region; striping zones across several regions limits the number of zones affected by a management plane fault.
- Ordering hardware is a costly operation (hardware shipment and a subscription): try the flow with a test order in a disposable project first; see the Testing note on [order-api.md](./order-api.md).
- Legacy rack hardware: "The legacy GDC connected rack hardware (also known as "Config 1" and "Config 2") has reached end-of-sale and can no longer be ordered." (https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/release-notes.md.txt, retrieved 2026-11-30). This page covers servers G1 and G2.
- After the order, hardware is delivered and installed by your SI; lifecycle and deployment are on [machines.md](./machines.md) and [deploy.md](./deploy.md). Networks and clusters are covered by `gcp-networking`; GKE and fleet by `gcp-gke`.
- Source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/order (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [requirements.md](./requirements.md)
- [order-api.md](./order-api.md)
- [machines.md](./machines.md)
- [deploy.md](./deploy.md)
