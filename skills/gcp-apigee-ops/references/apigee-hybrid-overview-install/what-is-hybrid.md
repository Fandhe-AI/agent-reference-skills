---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/what-is-hybrid
---

# What is Apigee hybrid (v1.17) and the installation big picture

Apigee hybrid is a platform for developing and managing API proxies with a hybrid deployment model: a management plane hosted by Apigee in the Cloud and a runtime plane that you install and manage on one of the supported Kubernetes platforms. This page also covers the three-part installation process ("the Big Picture"). Applies to Apigee hybrid v1.17 (Apigee Edge is documented separately).

## Signature / Usage

### Check which organizations your account can see (Part 1 result)

The source page itself has no code; the snippet below is borrowed (see Notes).

Adapted (not in the official docs): the leading `$ ` prompt is removed so the command can be pasted as is.

```bash
gcloud apigee organizations list
```

## Options / Props

### Primary components

| Component | Description |
|---|---|
| Apigee-run management plane | A set of services hosted in the cloud and maintained by Google. These services include the UI, management API, and analytics. |
| Customer-managed runtime plane | A set of containerized runtime services that you set up and maintain in your own Kubernetes cluster. All API traffic passes through and is processed within the runtime plane. |
| Google Cloud | A suite of Cloud services hosted by Google. |

### Runtime plane services

| Service | Role |
|---|---|
| Message Processor (MP) | API request processing and policy execution on the runtime plane. MPs load all of the deployed proxies, resources, target servers, certificates, and keystores from local storage. You configure an Apigee ingress gateway to expose the MPs to requests that come from outside the cluster. |
| Synchronizer | Fetches configuration data about an API environment from the management plane and propagates it across the runtime plane. This data is also called the *contract*; it is stored as a JSON file on the local file system, and the Synchronizer periodically polls the Management Server for changes. If the connection between the management and runtime plane goes down, services on the runtime plane continue to function. |
| Cassandra datastore | Apache Cassandra is the runtime datastore, deployed as a StatefulSet node pool on your Kubernetes cluster. It stores KMS, KVM, OAuth, MART, Monetization data, Quotas, and Response cache. |
| MART (Management API for Runtime data) | Processes Apigee API calls against the runtime datastore (application configurations, KMS data, cache, KVMs, API products, developer apps). The Management Server forwards authenticated requests to MART through the Apigee Connect agent, which uses a service account with the Apigee Connect Agent role (the MART service account in most installations). You do not call MART directly, and MART does not receive API proxy requests. MART is stateless. |

Data downloaded by the Synchronizer includes: proxy bundles and shared flow deployments, flow hooks, environment information, shared API resources, target server definitions, TLS settings, Key Value Map (KVM) names, and data masks.

### Management plane services

| Service | Role |
|---|---|
| Apigee hybrid UI | UI for developers to create and deploy API proxies, configure policies, create API products, and create developer apps; administrators can monitor deployment status. |
| Apigee APIs | Programmatic interface for managing your organization and environments. |
| Unified Analytics Platform (UAP) | Receives and processes analytics and deployment status data from the runtime plane. |

### Google Cloud services used by hybrid

| Google Cloud Service | Description |
|---|---|
| Identity | User account authentication uses Google Cloud accounts. Authorization uses Google Cloud service accounts. |
| Roles | Access management for hybrid uses Google's roles engine, IAM, and supports default Apigee roles. |
| Resource Hierarchy | Resources are organized in Google Cloud projects (linked to Apigee organizations). |
| Cloud Operations | Provides logging and metrics data analysis. |

### Installation in three parts

| Part | Prerequisites | When you're done |
|---|---|---|
| 1: CONFIGURE GOOGLE CLOUD AND UI (get your project and organization set up with Google Cloud and hybrid UI) | Created Google Cloud account and project; install gcloud CLI | Enabled APIs; created an organization; created an environment and environment group |
| 2: INSTALL THE RUNTIME (install the runtime in your cluster with this quickstart) | Complete Part 1; verify Prerequisites | Created a Kubernetes cluster; installed and set up Helm (3.17.0 or later for hybrid 1.17 per the supported platforms page; this page says v3.14.2+); created the required service accounts and configured service account authentication; customized your Apigee instance; set up Synchronizer access; installed the Apigee runtime |
| 3: CREATE A PROXY AND TEST YOUR HYBRID INSTALLATION | Configured your overrides; installed the Apigee hybrid runtime | Set up and exposed your ingress gateway; created your first proxy; tested your Hybrid installation |

### Advantages

| Advantage | Description |
|---|---|
| Increased agility | Delivered and run in containers: staged rollouts, auto-scaling, and other operational benefits of a containerized system. |
| Reduced latency | All communication with the hybrid management plane is asynchronous and does not happen as part of processing client API requests. |
| Increased API adoption | Processing internal APIs with hybrid is attractive because the gateway runs on-premises, close to your backend services. |
| Greater control | The hybrid runtime plane can be deployed to Google Cloud or in your own data center. |

## Notes

- Adapted from the official docs: the borrowed snippet is written `$ gcloud apigee organizations list` in the source; the `$ ` prompt is removed.
- All API traffic is processed within the boundaries of your network and under your control; management services such as the UI and API analytics run in the cloud and are maintained by Google.
- If your installation uses data residency, you can specify the region in which management plane data is stored (see "Using data residency with Apigee hybrid" in the official docs).
- Source inconsistency: this page's Big Picture says "Helm v3.14.2+", while the Apigee hybrid supported platforms page lists Helm "3.17.0 through 3.x.x" for hybrid 1.17 (see [supported-platforms.md](./supported-platforms.md)).
- The source page also shows images, a video, and a Part 3 description that repeats the Part 1 sentence; the procedures contain code samples written for the Linux/UNIX/Mac command shell. If you are using Windows, substitute the correct Windows command line syntax; where the syntax differs significantly, the source adds Windows examples.
- GKE, GDC software-only and other Kubernetes platform guidance lives in `gcp-gke`; this page only covers the Apigee side.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/what-is-hybrid (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/big-picture (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/apigee/organizations/list (gcloud 593.0.0 help)

## Related

- [supported-platforms.md](./supported-platforms.md)
- [prerequisites.md](./prerequisites.md)
- [install-create-cluster.md](./install-create-cluster.md)
- Part 1 (official): https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/precog-overview
