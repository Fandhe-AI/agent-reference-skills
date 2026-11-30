---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/environments-about
---

# About Environments and Environment Groups in Apigee Hybrid

Applies to **Apigee hybrid** v1.17. An environment provides an isolated context ("sandbox") for running API proxies; a single organization can have multiple environments. Environment groups group environments that share the same hostnames, and the ingress routes requests by the combination of environment group hostnames, proxy base paths and environments.

## Signature / Usage

### Define multiple environments in the overrides file

The source's example below uses a `udca` key and `your_keypath/...` file names that the v1.17 overrides template does not use. In a v1.17 overrides file, `envs[].serviceAccountPaths` sets `synchronizer` and `runtime`, with the key files `PROJECT_ID-apigee-synchronizer.json` and `PROJECT_ID-apigee-runtime.json` by default (see install-create-overrides.md in the `apigee-hybrid-install-overrides` category); only the structure of several `envs` entries applies. The key file paths are relative to the `apigee-env` chart directory, so give only the file name for keys stored in that directory instead of `your_keypath/...`.

Adapted (not in the official docs): added the missing closing double quotes after the `.json` paths so the YAML parses.

```text
namespace: my-namespace
org: my-organization
...
envs:
  - name: test
    serviceAccountPaths:
      synchronizer: "your_keypath/synchronizer-manager-service-account.json"
      udca: "your_keypath/analytic-agent-service-account.json"


  - name: prod
    serviceAccountPaths:
      synchronizer: "your_keypath/synchronizer-manager-service-account.json"
      udca: "your_keypath/analytic-agent-service-account.json"
...
```

### Routing example

A proxy with base path `/foo1` deployed to environment `test` is called like this; the ingress sends the call to the message processor associated with the `test` environment. The commands verify the server certificate; if the environment group uses a self-signed test certificate, pass that certificate to curl with `--cacert` (for example the `keystore_ENV_GROUP.pem` file from Step 6, Create TLS certificates) instead of turning off verification:

Adapted (not in the official docs): removed `-k`, which turns off TLS certificate verification.

```bash
curl https://api.example.com/foo1
```

If `foo1` is also deployed to `prod`, a request to the other host alias is routed to the message processor associated with that host:

Adapted (not in the official docs): removed `-k`, which turns off TLS certificate verification.

```bash
curl https://apiprod.example.com/foo1
```

### Define virtual hosts for environment groups

The `name` of each virtual host must be the name of an environment group. Each virtual host only needs the environment group name and the appropriate certs.

Adapted (not in the official docs): merged the two top-level `virtualhosts:` keys into one list, because `virtualhosts[]` is an array and a mapping cannot repeat a key.

```text
gcp:
  region: us-central1
  projectID: hybrid-example


k8sCluster:
  name: apigee-hybrid
  region: us-central1


org: hybrid-example

contractProvider: https://us-apigee.googleapis.com # if using data residency

instanceID: "my_hybrid_example"


virtualhosts:
  - name: group-1  # the name of an environment group
    sslCertPath: ./certs/keystore.pem
    sslKeyPath: ./certs/keystore.key
  - name: group-2
    sslCertPath: ./certs/keystore.pem
    sslKeyPath: ./certs/keystore.key
...
```

## Options / Props

### Proxy deployment limits per environment: issues to consider

| Issue to consider | Description |
|---|---|
| Message processor boot-up time | Boot time of a message processor (MP) correlates directly with the number of proxies deployed to it. In an auto-scaling Kubernetes environment the more proxies on the MP, the longer it takes to come up when scaled or recreated. |
| Scaling performance | If one proxy in an environment gets a lot of traffic and frequently auto-scales, all of the proxies in that environment scale with it. |
| Noisy neighbor | If one proxy crashes, all of the proxies in the environment are taken down while the MPs restart. Limiting proxies per environment minimizes the impact. |

## Notes

- The chart-relative rule for `serviceAccountPaths` comes from https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-create-overrides (retrieved 2026-11-30): "Provide the names with the path relative to the chart directory."
- Applies to Apigee hybrid v1.17. The source lists v1.14 to v1.17 as supported versions and v1.13 and earlier as unsupported.
- Antipattern: deploy all of your proxies to one hybrid environment. Best practice: create multiple environments and deploy a limited number of proxies to each one. There is no set number; consider the product configuration limits in the Apigee "Limits" page for hybrid.
- The ingress compares the `Host` header of the incoming request to the list of host aliases to choose the virtual host. `curl`, browsers and many utilities set `Host` automatically; if your app does not, set it manually.
- Adapted from the official docs: the routing examples were `curl -k https://api.example.com/foo1` and `curl -k https://apiprod.example.com/foo1`; `-k` turns off TLS certificate verification, so it is removed. With a self-signed test certificate, trust that certificate with `--cacert`.
- Source inconsistency: the overrides example uses `serviceAccountPaths.udca` with `your_keypath/synchronizer-manager-service-account.json` and `your_keypath/analytic-agent-service-account.json`, while the v1.17 overrides template uses `serviceAccountPaths.synchronizer` / `.runtime` and the file names `PROJECT_ID-apigee-synchronizer.json` / `PROJECT_ID-apigee-runtime.json` (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-create-overrides, retrieved 2026-11-30). The fence is kept as the source writes it; the body above says which keys to use.
- Corrected from the official docs: the first overrides example wrote `synchronizer: "your_keypath/synchronizer-manager-service-account.json` and `udca: "your_keypath/analytic-agent-service-account.json` without the closing quote. The second example wrote `virtualhosts:` twice at the same level (once for `group-1`, once for `group-2`); the entries are now in one list. The `...` elisions are from the source, so these fragments are shown as `text`.
- Source inconsistency: the prose says the `prod` host alias is `apiprod.mydomain.net`, while the curl example uses `apiprod.example.com`. Kept as the source writes it.
- Distance line: environment groups and environments in the management plane are covered by `gcp-apigee`.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/environments-about (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [environment-create.md](./environment-create.md)
- [manage-environments.md](./manage-environments.md)
- [base-path-routing.md](./base-path-routing.md)
