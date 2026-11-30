---
source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/eval-orgs
---

# Evaluation organizations

How an Apigee evaluation (eval) organization compares with Subscription and Pay-as-you-go organizations, and how to create one with the Apigee provisioning wizard in the Cloud console. Applies to Apigee, but not to Apigee hybrid; Apigee Edge is documented separately.

## Signature / Usage

### Delete (deprovision) an evaluation organization

```bash
gcloud alpha apigee organizations delete my-org
```

### Provisioning wizard steps for an eval org

1. Meet the prerequisites and create a Google Cloud project. Open the **Set up Apigee Evaluation** page and select the project ID. If the project is already associated with a paid Apigee account, you cannot create an evaluation org for it.
2. Enable APIs: the Apigee API, Compute Engine API, and Service Networking API are enabled for the project.
3. Networking: select an authorized network (for most eval orgs `default`; it must have a /22 block of IP addresses free). Choose **Automatically allocate IP range**, or specify a name and range such as `10.20.238.0/22`, then **Allocate and connect**. For a shared VPC project select the network that manages the project's network settings.
4. Apigee evaluation organization: select an analytics hosting region and a runtime location, then **Provision**. The wizard creates the eval org and its runtime instance; the org has the same name and ID as your project ID. This can take up to 45 minutes.
5. Access routing: External or Internal (below).
6. View organization details: open the Apigee UI and confirm the created resources.

### Created resources

| Location | Property | Value |
|---|---|---|
| Management > Instances | Name | `eval-instance` |
| Management > Environments | Environment name | `eval` |
| Management > Environment Groups | Environment group | `eval-group` |
| Management > Environment Groups | Hostnames | `PROJECT_NAME.DOMAIN` |
| Proxy development > API Proxies | API proxy name | `hello-world` |

## Options / Props

### Evaluation versus paid organizations

| Function | Paid/Subscription | Paid/Pay-as-you-go | Evaluation |
|---|---|---|---|
| Lifespan | Based on contract | Until decommissioning of the Pay-as-you-go org | 60 days |
| Requires VPC peering | No | No | No |
| Network size with VPC peering | /22 + /28 | /22 + /28 | /22 |
| Network size without VPC peering | N/A | N/A | N/A |
| Proxy access | External or private/local | External or private/local | External or private/local |
| Supported instances | Based on contract | Billed by usage | 1 |
| Environments | Based on contract | Billed by usage | 2 |
| Runtime fault tolerance | Regional | Regional | Regional |
| Analytics data | Regional | Regional | Regional |
| Customer managed encryption keys for runtime data | Yes | Yes | No |
| SLA | Yes | Yes | No |
| Organization policy constraints | Yes | Yes | No |
| Integrations and Connectors | No | No | Based on Subscription contract: maximum execution of 500 tasks per day across all integrations; maximum of 2 integrations in parallel; only connectors supported in the eval org's region; maximum of 4 connections |

### Access routing

| Access type | Description |
|---|---|
| External | Allow external access. The wizard deploys a Hello World proxy. Choose **Enable internet access**, a domain (a DNS name you own, or a wildcard DNS service such as nip.io, recommended only for testing), the managed instance group (MIG) VM name and subnet (it can be small, for example /28, since it hosts at most three VMs), and a self-managed (PEM certificate and key) or Google-managed certificate; then **Set access**. |
| Internal | Allow only internal access. The wizard deploys a Hello World proxy; you create a VM inside your VPC and send requests from it. Choose **No internet access**. |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/eval-orgs (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/compare-paid-eval (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/alpha/apigee/organizations/delete (gcloud 593.0.0 help). The eval-orgs source names this command but gives no code block. The help states the command is in alpha, deletes an organization and all resources inside it, and is currently only supported for trial organizations.
- Irreversible: Google deletes an evaluation organization after 60 days (a notification is sent after 30 days) and its lifespan cannot be extended. Evaluation organizations cannot be converted to paid organizations. Try the deletion command in a disposable project first.
- Evaluation organizations are free for 60 days, are subject to Google's Pre-GA Offerings terms, should not be used for production workloads or to store sensitive data, and are not regularly updated with the latest Apigee features and security patches. They have limited infrastructure and are not suitable for performance or load testing.
- JavaScript execution time: the comparison table lists "Configurable" and "Limited to 200 ms." in two of the three columns; see the JavaScript policy reference.
- Integrations and Connectors: the source's comparison row has four cells ("No | No | Based on Subscription contract - Maximum execution of 500 tasks per day ...") under a five-column header (Function, Paid/Subscription, Paid/Pay-as-you-go, Evaluation, Description), so the column each value belongs to is uncertain; the row above places the limits in the Evaluation column.
- Internal access caution: because of a limitation of Google Cloud internal Application Load Balancer, the Apigee internal routing option does not support HTTP 1.0 requests; later HTTP versions are supported. DNS changes may take up to an hour to propagate before you can call the sample proxy.
- The source also shows the Console steps in full, including the `nip.io` wildcard DNS and certificate options (a self-signed certificate is acceptable for test environments only). `gcp-load-balancing` and `gcp-networking` cover load balancers, certificates, and VPC.

## Related

- [provisioning-overview.md](./provisioning-overview.md)
- [provisioning-permissions.md](./provisioning-permissions.md)
- [organization-structure.md](./organization-structure.md)
