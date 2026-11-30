---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/concepts/service-discovery
---

# Kubernetes service discovery with Kf (Kf 2.11)

Kubernetes DNS-based service discovery lets Kf apps locate backing services in a consistent way regardless of where the app is deployed (for example a common URI that always points at the local SMTP gateway). It reduces per-environment configuration, decouples client and server apps, and makes apps portable to new environments.

## Signature / Usage

Each Kf app creates a Kubernetes service with the same name, and each Kf space creates a Kubernetes namespace with the same name. A port declared on an app (the manifest example below) is reachable on the app's address with `protocol://app-name:port`.

```yaml
---
applications:
- name: b2b-server
  ports:
  - port: 8080
    protocol: http
  - port: 9090
    protocol: http
  - port: 2525
    protocol: tcp
  routes:
  - route: b2b-admin.mycompany.com
    appPort: 9090
  - route: b2b.mycompany.com
    # gets the default (first) port
```

## Options / Props

### Addressing a Kf app

| Target | Address |
|---|---|
| App in the current space | `protocol://app-name` |
| App in a different space | `protocol://app-name.space-name` |
| App in the current space, custom port | `protocol://app-name:port` |
| App in a different space, custom port | `protocol://app-name.space-name:port` |

### When to use

| Use it when | Do not use it when |
|---|---|
| Apps use their container's DNS configuration to resolve hosts. | Apps need to fail over between multiple clusters. |
| Apps are deployed with their backing services in the same Kubernetes cluster or namespace. | You override the DNS resolver used by your application. |
| Backing services have an associated Kubernetes service (Kf creates one per app). | Apps need specific types of load balancing. |
| Kubernetes NetworkPolicies allow traffic between the app and the service (Kf creates these policies in each Kf space). | |

### Kubernetes DNS versus Eureka

| Use Kubernetes DNS because | Eureka is advantageous when |
|---|---|
| DNS works with all languages and apps without libraries. | You need service discovery across Kubernetes and VM based applications. |
| The existing health check is reused. | You need client based load-balancing. |
| Kubernetes manages the DNS server. | You need independent health checks. |
| DNS respects the same policy and RBAC constraints as the rest of Kubernetes. | |

## Notes

- Snippet taken from https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/manifest (the "App with multiple ports" example); the service discovery twin has no code of its own.
- For Kubernetes services managed by Kf, TCP port 80 always maps to the same port as the app's `PORT` environment variable, even if the app doesn't serve HTTP traffic.
- Resolution: names without dots resolve against Kubernetes services in the container's namespace (apps `ping` and `pong` in the same space can use `http://pong`); names with a single dot resolve against the namespace named by the label after the dot (for example `postgres://customers.database` for a `customers` service in namespace `database`).
- Best practices: apps targeted by DNS discovery should have frequent health checks so they are added to and removed from the host pool rapidly; apps should not cache resolved IP addresses because they are not guaranteed to be stable. Environment-specific services outside the cluster can be resolved with ExternalName Kubernetes services, which return a CNAME record.
- Eureka is an open source client-side load balancer created by Netflix, commonly used as part of the Spring Cloud Services service broker; the source also points to Service Directory as a managed offering similar to Eureka.
- Service Directory and GKE service discovery are documented elsewhere (`gcp-networking`, `gcp-gke`).
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/concepts/service-discovery (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [routes-and-domains.md](./routes-and-domains.md)
- [manifest.md](./manifest.md)
