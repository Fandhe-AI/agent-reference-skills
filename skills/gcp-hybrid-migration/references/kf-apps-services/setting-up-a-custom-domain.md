---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/setting-up-a-custom-domain
---

# Setting up a custom domain (Kf 2.11)

All Kf Apps that serve HTTP traffic to users or applications outside of the cluster must be associated with a domain name. Domains can be configured in three places, ordered by precedence: Apps, Spaces, and the `config-defaults` ConfigMap in the `kf` Namespace.

## Signature / Usage

### Edit the config-defaults ConfigMap

The `config-defaults` ConfigMap holds cluster-wide settings, can be edited by cluster administrators, and is read by the Spaces controller. Domain values are reflected in the Space's `status.networkConfig.domains` field.

```bash
kubectl edit configmap config-defaults -n kf
```

Add or update the `spaceClusterDomain` key:

```yaml
spaceClusterDomain: my-domain.com
```

Validate the domain value in a Space:

```bash
kf space SPACE_NAME -o "jsonpath={.status.networkConfig.domains[]['domain']}"
```

```text
Getting Space some-space
some-space.my-domain.com
```

### Assign Space domains

Spaces are the authoritative location for domain configuration (`spec.networkConfig.domains`). `kf space` shows `Spec` (the Space's own configuration) and `Status` (the Space configuration with cluster-wide defaults appended).

```bash
kf space SPACE_NAME
```

```text
...
Spec:
  Network Config:
    Domains:
      Domain: my-space.mycompany.com
...
Status:
  Network Config:
    Domains:
      Domain: my-space.mycompany.com
      Domain: my-space.prod.us-east1.kf.mycompany.com
```

Each command below outputs a diff between the old and new configurations.

```bash
kf configure-space append-domain SPACE_NAME myspace.mycompany.com
```

```bash
kf configure-space set-default-domain SPACE_NAME myspace.mycompany.com
```

```bash
kf configure-space remove-domain SPACE_NAME myspace.mycompany.com
```

### Route selection logic during kf push

```text
let current_routes  = The set of routes already on the app
let manifest_routes = The set of routes defined by the manifest
let flag_routes     = The set of routes supplied by the --route flag(s)
let no_route        = Whether the manifest has no-route:true or --no-route is set
let random_route    = Whether the manifest has random-route:true or --random-route is set

let new_routes = Union(current_routes, manifest_routes, flag_routes)

if new_routes.IsEmpty() then
  if random_route then
    new_routes.Add(CreateRandomRoute())
  else
    new_routes.Add(CreateDefaultRoute())
  end
end

if no_route then
  new_routes.RemoveAll()
end

return new_routes
```

### Domain templates

Variables of the form `$(VARIABLE_NAME)` in a domain are substituted:

```text
$(SPACE_NAME).$(CLUSTER_INGRESS_IP).nip.io
```

## Options / Props

### Domain variables

| Variable | Description |
|---|---|
| `CLUSTER_INGRESS_IP` | The IPV4 address of the cluster ingress. |
| `SPACE_NAME` | The name of the Space. |

### Domain template examples

| Pattern | Use |
|---|---|
| `$(SPACE_NAME).$(CLUSTER_INGRESS_IP).nip.io` | A wildcard DNS service like nip.io |
| `$(SPACE_NAME).cluster-name.example.com` | Organization with centrally managed DNS |
| `cluster-name.$(SPACE_NAME).example.com` | Teams who manage their own DNS |
| `$(SPACE_NAME)-failover.cluster-name.example.com` | Cluster with warm failover and external circuit breaker |

## Notes

- Updating `spaceClusterDomain` in `config-defaults` is immediately reflected on all Spaces and Apps that haven't overridden the domain.
- Each Space prefixes the cluster domains with its own name, which prevents conflicts between Apps.
- Apps use the first domain in the Space status if developers don't specify a domain. If an App doesn't specify a Route, or requests a random Route, the first domain on the Space is used; if the first domain changes, all Apps using the default domain are updated.
- Overriding a cluster domain: insert a new domain on the Space `spec` with the same `domain`; the Space then won't be updated if the cluster domain changes.
- Use the `SPACE_NAME` variable so developers in different Spaces avoid DNS conflicts when pushing Apps with the same name.
- Differences from Cloud Foundry: Kf Spaces prefix the cluster-wide domain with the Space name; Kf does not check for domain conflicts on user-specified routes.
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/setting-up-a-custom-domain (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [routes-and-domains.md](./routes-and-domains.md)
- [manifest.md](./manifest.md)
