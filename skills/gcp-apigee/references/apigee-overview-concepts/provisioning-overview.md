---
source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/provisioning-intro
---

# Provisioning, networking options, and architecture

Overview of provisioning Apigee (installing and configuring an eval, Subscription, or Pay-as-you-go organization), the two networking options (VPC peering and non-VPC peering with Private Service Connect), and the resulting system architecture. Applies to Apigee, but not to Apigee hybrid (the source points hybrid installation to its own documentation); Apigee Edge is documented separately.

## Signature / Usage

### Provision a trial organization attached to a network

```bash
gcloud alpha apigee organizations provision \
  --authorized-network=default
```

### Before you begin

1. Meet the prerequisites: a Google Cloud account with active billing, a new Google Cloud project (one project can host only one Apigee organization; when reusing a project that hosted a deleted paid or expired evaluation organization, follow the [recover or recreate steps](https://docs.cloud.google.com/apigee/docs/api-platform/get-started/troubleshooting-install#recover-org)), the Google Cloud SDK installed (for command line provisioning), curl installed (recommended), and IAM permissions sufficient to provision.
2. Decide between a paid org and an eval org.
3. Decide whether to specify data residency for the organization.
4. Review any Google Cloud organization policy resource location constraints on the project.
5. Select one of the provisioning options (Cloud console, command line, or Terraform).
6. For command line provisioning, select a networking option.

### Architecture with VPC peering enabled

- Provisioning creates a VPC managed by you and a VPC managed by Apigee; VPC network peering allows internal IP connectivity between them.
- Client apps on the internet reach Apigee through an external Application Load Balancer (XLB), which can reach across projects via cross-project service referencing. The XLB cannot communicate across the peered networks, so a managed instance group (MIG) of VMs acts as a network bridge: internet apps talk to the XLB, the XLB to the bridge VM, and the bridge VM to the Apigee network.
- The MIG VMs are managed by you (scaling, patching, maintenance); Apigee only provides the startup script that configures the VMs to route traffic.
- Traffic from Apigee (for example the MessageLogging policy) to a workload in your internal VPC does not go through a NAT IP of the egress; you can route it through one of the Apigee instance IPs.
- Call lifecycle: the client calls a proxy; the request lands on the global L7 external HTTPS load balancer (public IP and TLS certificate); the XLB sends it to the bridge VM; the VM sends it to Apigee, which processes it; Apigee calls the backend and the response returns to the client.

### Architecture with VPC peering disabled

Private Service Connect routes northbound traffic to Apigee and southbound traffic to target services in your Google Cloud projects. Requests pass through an external Application Load Balancer or a regional external load balancer to a single point of attachment, a service attachment. To privately connect Apigee to a backend target you create two entities: a service attachment in the VPC network where the target is deployed and an endpoint attachment in the Apigee VPC.

## Options / Props

### Choosing a networking option

| Feature | VPC peering-based provisioning | Non-VPC peering-based provisioning |
|---|---|---|
| Requires network information for Apigee organization creation | Yes | No |
| Requires IP range allocation for Apigee instance creation | Yes (/22 and /28 CIDR ranges for each region) | No |
| Private Service Connect-based routing (northbound) | Yes | Yes |
| MIG-based routing | Yes | No |
| Global load balancing | Yes | Yes |
| Global load balancing (Classic) | Yes | No |
| Regional load balancing | Yes | Yes |
| Health check for multi-region failover routing | Yes: active health check with MIG-based routing | Yes: opt in to PSC health check for built-in regional failover with Private Service Connect NEGs; alternatively a MIG-based pattern to drive active health check yourself |
| Southbound routing options | VPC peering or Private Service Connect | Private Service Connect only |
| DNS peering | Yes | Yes |
| VPC Service Controls | Yes | No |

### Provisioning inputs

| Item | Detail |
|---|---|
| VPC peering IP ranges | Each Apigee instance requires a non-overlapping CIDR range of /22 and /28; the runtime plane is assigned IP addresses within it, so reserve the range for Apigee. |
| Peering scope | Apigee supports peering with only one network; use Private Service Connect to reach target services across other VPC networks. |
| Non-VPC peering availability | CLI provisioning steps only (subscription, Pay-as-you-go, and eval organizations); not available through the Cloud console at this time. Terraform is also supported. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/provisioning-intro (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/networking-options (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/architecture/overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/alpha/apigee/organizations/provision (gcloud 593.0.0 help); none of the three source pages has code. The help marks the command ALPHA, says only trial organizations are supported, and that it can take 10 minutes to 1 hour; the network must be a VPC network peered through Service Networking. Try it in a disposable project, because it creates an organization and runtime instance.
- Irreversible: when you submit the completed configuration for provisioning, you cannot change the hosting region and encryption key selections; Apigee does not support updating them after provisioning.
- The source also shows the provisioning process flow diagram, architecture diagrams, and "New to Google Cloud / New to Apigee" link tables.
- VPC, Private Service Connect, and load balancers: `gcp-networking` and `gcp-load-balancing`; Cloud KMS keys: `gcp-security`; the Apigee networking and administration steps belong to `gcp-apigee-ops`.

## Related

- [provisioning-permissions.md](./provisioning-permissions.md)
- [eval-organizations.md](./eval-organizations.md)
- [organization-structure.md](./organization-structure.md)
