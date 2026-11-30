---
source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/configure-routing
---

# Configure access routing (console provisioning)

In this step you choose to expose the new Apigee instance to external requests or keep it private (only requests from within the firewall). It applies to **Apigee**, but not to **Apigee hybrid**. Apigee Edge is documented separately.

## Signature / Usage

### Choose the access type

Tip from the source: there are fewer steps to deploy and test a proxy with **external** access, so choose it for testing.

1. Select **Enable internet access** (external) or **No internet access** (internal) in the **Configure access** panel.
2. For external access choose the **Access Routing Location**, the **Domain Type** and, optionally, a custom domain name, subnetwork and SSL certificate; then click **Set access**.
3. Click **Next**, then **Submit** to begin provisioning.

The source also shows the Console click-by-click steps, including how to select or add a PEM-formatted certificate and private key.

### Call a proxy through an internal load balancer

`ENV_GROUP_HOSTNAME` is a hostname of your environment group (accessing-internal-proxies.md sets it from the envgroups API). Once provisioned with internal access, requests come from a VM inside the network. This command is taken from the internal access page; it calls the proxy by the IP of the internal load balancer (ILB). This form puts the IP in the URL and the hostname only in the `Host` header, so curl checks the server certificate against the IP address; it succeeds only if your certificate covers that IP. For a certificate issued for the environment group hostname, use the `--resolve` form of TLS option #2 in accessing-internal-proxies.md.

```bash
curl -H "Host: $ENV_GROUP_HOSTNAME" \
  https://INTERNAL_LOAD_BALANCER_IP/PROXY_BASEPATH
```

## Options / Props

### Access types

| Access type | Description |
|---|---|
| Internet access | Allow **external** access to your API proxy. Apigee recommends this approach. Apigee deploys a `Hello World` proxy to your Apigee instance; you can send a request to it from your administration machine or any network-enabled machine, within or outside the firewall. |
| No internet access | Allow only **internal** access. You download the `Hello World` proxy from GitHub and deploy it to your Apigee instance, then create a new VM inside the network, connect to it and send a request from there. |

### Access Routing Location (external access)

| Option | Behavior |
|---|---|
| Global | Global load balancing for high availability and automatic failover across all regions; requests reroute if one region fails. Selected by default if advanced data residency isn't enabled. |
| Regional | Restricts load balancing to the same region as the Apigee instance. Recommended for organizations with data residency. If advanced data residency is enabled, it is selected by default and can't be changed. |

### Domain Type (external access)

| Option | Behavior |
|---|---|
| Automatically managed domain, subnetwork and SSL certificates | Uses the `nip.io` wildcard DNS service and a Google-managed certificate. Apigee automatically creates an L7 global external load balancer to forward traffic to your runtime. |
| Customize | Customize the domain name (optional), subnetwork (optional; should be in the same region as the runtime instance) and SSL certificate. Apigee still creates the L7 global external load balancer. |

### SSL certificate (Customize)

| Option | Behavior |
|---|---|
| Automatically managed | A Google-managed certificate is created for your domain. This can take up to 60 minutes. |
| Self-managed certificate | Select an existing certificate or add a new PEM-formatted certificate and private key. If you chose **Regional** routing, a self-managed certificate is required, selected by default and can't be changed. |

## Notes

- Internet access makes the Apigee ingress reachable from the public internet. The source says Apigee prepares the instance by creating firewall rules, uploading certificates and creating a load balancer, which can take several minutes.
- Provisioning may take up to 40 minutes. You can leave the page; a notification appears in the Google Cloud console when the operation completes, then the **Apigee Overview** page appears.
- HTTP/1.0: Apigee Istio Ingress Gateway endpoints do not support HTTP/1.0, but external clients using HTTP/1.0 can still connect successfully if an HTTP(S) Load Balancer is placed in front of the Apigee Istio Ingress Gateway; the load balancer converts to HTTP/1.1 or HTTP/2.
- The internal access path is detailed in [accessing-internal-proxies.md](./accessing-internal-proxies.md).
- Required permissions: a predefined Apigee provisioner role or the access routing permissions listed in the Apigee permissions page.
- Load balancing itself is covered by `gcp-load-balancing`; Private Service Connect by `gcp-networking`.
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-platform/get-started/accessing-internal-proxies
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/configure-routing (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [configure-hosting.md](./configure-hosting.md)
- [accessing-internal-proxies.md](./accessing-internal-proxies.md)
- [configure-service-networking.md](./configure-service-networking.md)
