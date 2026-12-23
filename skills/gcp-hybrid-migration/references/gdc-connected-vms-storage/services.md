---
source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/services
---

# Deploy Google Cloud services on Distributed Cloud connected

Google Distributed Cloud connected supports the deployment of a number of Google Cloud services; the service workloads run in Kubernetes containers on your Distributed Cloud connected clusters. This page lists the supported services and the shared prerequisites and post-deployment steps (cluster credentials, VIPs, the service subdomain, DNS forwarding, certificates and an authentication provider). The deployment steps themselves are in each service's own documentation.

## Signature / Usage

### Obtain cluster credentials

Adapted (not in the official docs): the source indents the first line by one space; the leading space is removed.

```bash
gcloud container hub memberships get-credentials CLUSTER_ID \
      --project="PROJECT_ID"
```

### Verify that the cluster has enough VIPs

Create the cluster with at least 8 virtual IP addresses (VIPs); the Kubernetes containers that run the service workloads use them. For an existing cluster:

```bash
kubectl get cluster --all-namespaces -o jsonpath="{.items[0].spec.loadBalancer.addressPools}"
```

Output:

```json
[
  {
    "addresses": [
      "10.200.11.188-10.200.11.196"
    ],
    "name": "loadBalancerAddressPool-1"
  }
]
```

If there are too few VIPs, this error appears (`n` is the required number, `m` the number found). Delete and re-create the cluster with enough VIPs:

```text
Cluster has less than n external IPs, got m.
```

### Configure the service subdomain

Optionally customize the subdomain before you deploy the first service in a zone; it can't be changed after at least one service is deployed in that zone. View it:

```bash
kubectl -n dns-system get celldns cell-dns -o yaml
```

Output:

```yaml
apiVersion: system.private.gdc.goog/v1alpha1
kind: CellDNS
metadata:
  name: cell-dns
  namespace: dns-system
spec:
  delegatedSubdomain: private.goog
```

Modify it:

```bash
kubectl -n dns-system edit celldns cell-dns
```

### Forward DNS queries to the cluster's DNS

A dedicated DNS server for the service is deployed on the cluster; the source recommends forwarding queries for the service subdomain to it. Get the cluster subdomain:

Adapted (not in the official docs): the command substitution that passes the namespace to `-n` is double-quoted to prevent word splitting and globbing.

```bash
CLUSTER_SUBDOMAIN=$(kubectl get configmap -n \
    "$(kubectl get clusters -A -o jsonpath="{.items[0].metadata.namespace}")" \
    dns-prefix -o jsonpath="{.data.dnsPrefix}")
DELEGATED_SUBDOMAIN=$(kubectl get celldns -n dns-system cell-dns -o \
  jsonpath="{.spec.delegatedSubdomain}")
CLUSTER_FQDN="${CLUSTER_SUBDOMAIN?}.${DELEGATED_SUBDOMAIN?}"
echo "${CLUSTER_FQDN?}"
```

Get the VIP of the on-cluster DNS server:

```bash
DNS_EXT_IP=$(kubectl -n dns-system get service gpc-coredns-external-tcp -o "jsonpath={.status.loadBalancer.ingress[0].ip}")
```

Forward queries for `${CLUSTER_FQDN?}` to that VIP. For `dnsmasq`, print the line with the two values filled in, in the same shell, and add the output to `/etc/dnsmasq.conf`:

Adapted (not in the official docs): the configuration line is printed by a shell heredoc so that `${CLUSTER_FQDN?}` and `${DNS_EXT_IP?}` are expanded; `dnsmasq` does not expand shell variables in its configuration file.

```bash
cat <<EOF
server=/${CLUSTER_FQDN?}/${DNS_EXT_IP?}
EOF
```

For CoreDNS, print the server block the same way and add the output to the Corefile:

Adapted (not in the official docs): the server block is printed by a shell heredoc so that `${CLUSTER_FQDN?}` and `${DNS_EXT_IP?}` are expanded; a Corefile does not take shell parameter expansions such as `${DNS_EXT_IP?}`.

```bash
cat <<EOF
${CLUSTER_FQDN?}:53 {
  errors
  cache 30
  forward . ${DNS_EXT_IP?} {
    max_concurrent 1000
  }
}
EOF
```

Test resolution and check the `ANSWER SECTION`:

```bash
dig "ais-core.${CLUSTER_FQDN?}"
```

### Retrieve the self-signed certificate and trust your own CA

Retrieve the PEM-encoded certificate that encrypts traffic for the deployed service:

```bash
kubectl get secret -n cert-manager-cluster-resources web-ca-cert -o jsonpath="{.data.ca\.crt}" | base64 -d
```

View the user trust bundle ConfigMap:

```bash
kubectl -n default get configmap trust-store-user-root-ext -o yaml
```

To make the deployed service trust your own CA, create a TLS secret annotated with `security.private.gdc.goog/bundles=trust-store-user-root-ext` in `cert-manager-cluster-resources`:

```yaml
apiVersion: v1
data:
  ca.crt: base64EncodedCaCert
  tls.crt: base64EncodedCert
  tls.key: base64EncodedKey
kind: Secret
metadata:
  annotations:
    security.private.gdc.goog/bundles: trust-store-user-root-ext
  name: my-corporate-cert
  namespace: cert-manager-cluster-resources
type: kubernetes.io/tls
```

### Configure an authentication provider (OpenID Connect example)

```yaml
apiVersion: authentication.gke.io/v2alpha1
kind: ClientConfig
metadata:
  name: default
  namespace: kube-public
spec:
  authentication:
  - name: "google-oidc"
    oidc:
      clientID: "my-supersecret-client-id.apps.googleusercontent.com"
      clientSecret: "my-supersecret-secret"
      issuerURI: "https://accounts.google.com"
      scopes: "email"
      userClaim: "email"
  name: "default"
```

## Options / Props

### Supported Google Cloud services

| Service type | Included in GDC connected costs | Billed separately |
|---|---|---|
| Compute | Software-only Google Distributed Cloud; VM Runtime on Google Distributed Cloud | Guest operating systems (you must obtain your own licenses) |
| Storage | Container Storage Interface (CSI); Hybrid storage | Software Defined Storage (SDS), such as Symcloud Storage (you must obtain your own licenses) |
| Networking | Edge Network API; VLAN support; GKE Custom Network Interface (CNI) plugins; GKE bundled L4 load balancer | Not applicable |
| AI/ML | Deploying AutoML models in containers | Not applicable |
| Database | None | AlloyDB Omni (self-managed) (preview); third-party database solutions, such as MongoDB (you must obtain your own licenses) |
| Observability | Cloud Logging; Cloud Monitoring; Cloud Logging API; GDCc logs and metrics; Fleet logging; Fleet monitoring | Prometheus for disconnected observability; application-level custom logs and metrics |
| Configuration Management | Config Sync (including Fleet Packages) | Not applicable |
| Management | Google Kubernetes Engine dashboard in the Google Cloud console; Connect gateway; the `kubectl` local tool; Distributed Cloud connected software upgrades; Fleet team management and namespaces; the gcloud CLI | Not applicable |
| Security | Cloud Key Management Service integration; Self-Encrypting Disk (SED) drives; Fleet Workload Identity; Audit logging | Not applicable |

### Trust bundle ConfigMaps (in every namespace)

| ConfigMap | Contents |
|---|---|
| `trust-store-internal-only` | Certificate Authorities (CAs) for Distributed Cloud connected internal services. |
| `trust-store-root-ext` | All CAs in `trust-store-root-ext`, plus the CA that signed the target Google Cloud service's self-signed certificate. Mount it in a Pod that needs to access the service. |
| `trust-store-user-root-ext` | All CAs in `trust-store-root-ext`, plus any CAs you've added manually. Mount it in a Pod that needs the service and internal resources that use certificates signed by your CAs. |

## Notes

- The `ClientConfig` example contains placeholder credentials (`clientID`, `clientSecret`); the source gives no storage guidance for the client secret, and the source links Set up GKE Identity Service for individual clusters for details. Replace the values with your provider's and protect the secret. The TLS secret example likewise carries placeholder certificate and key values (`base64EncodedCert`, `base64EncodedKey`).
- When you remove a deployed service, also disable DNS forwarding to its subdomain in your internal DNS and disable the trust for its self-signed certificate wherever you established it.
- `gcloud container hub memberships get-credentials` is the form the source uses; the `container fleet` command group has the same command (covered by `gcp-gke`).
- Distance lines: GKE and fleet features are covered by `gcp-gke`; Distributed Cloud connected networking by `gcp-networking`; Cloud Logging and Monitoring by `gcp-observability`; Cloud KMS by `gcp-security`; Config Sync and Fleet Packages by `gcp-gke`.
- The source also shows sample trust bundle ConfigMap output.
- Corrected from the official docs: the `dnsmasq` line `server=/${CLUSTER_FQDN?}/${DNS_EXT_IP?}` and the CoreDNS block `${CLUSTER_FQDN?}:53 { ... forward . ${DNS_EXT_IP?} ... }` are given as file content with shell parameter expansions (`${VAR?}`) that neither `dnsmasq` nor CoreDNS expands from your shell; the examples print them through `cat <<EOF` in the shell that set `CLUSTER_FQDN` and `DNS_EXT_IP`, and you add the printed text to the file.
- Adapted from the official docs: `-n $(kubectl get clusters -A -o jsonpath="{.items[0].metadata.namespace}")` is written with the command substitution double-quoted.
- Source inconsistency: the comparison table still says that for SDS such as Symcloud Storage "you must obtain your own licenses", while the storage and release notes pages say that since release 1.14 Symcloud Storage is integrated and no license has to be procured (see [storage.md](./storage.md)). The table is kept as written.
- Source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/services (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the `get-credentials` block is indented by one leading space in the source; the space is removed.

## Related

- [storage.md](./storage.md)
- [compute-configurations.md](./compute-configurations.md)
- [virtual-machines.md](./virtual-machines.md)
