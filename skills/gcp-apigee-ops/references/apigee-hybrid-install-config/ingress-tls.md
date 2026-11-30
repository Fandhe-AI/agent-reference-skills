---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/ingress-tls
---

# Configure TLS and mTLS on the Apigee Hybrid Ingress Gateway

Applies to **Apigee hybrid** v1.17. This page explains how to enable one-way TLS and mTLS on the ingress gateway through the `virtualhosts` property of the overrides file, using either certificate and key files or Kubernetes secrets.

## Signature / Usage

### One-way TLS, option 1: key/cert pair

```yaml
virtualhosts:
  - name: $ENVIRONMENT_GROUP_NAME
    sslCertPath: "$CERT_FILE"
    sslKeyPath: "$KEY_FILE"
```

### One-way TLS, option 2: Kubernetes secret

Create the secret in the Apigee namespace:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
kubectl create -n APIGEE_NAMESPACE secret generic "${SECRET_NAME}"  \
  --from-file="key=${KEY_FILE}" \
  --from-file="cert=${CERT_FILE}"
```

Then configure `virtualhosts`:

```yaml
virtualhosts:
  - name: $ENVIRONMENT_GROUP_NAME
    tlsMode: SIMPLE  # Note: SIMPLE is the default, so it is optional.
    sslSecret: $SECRET_NAME
```

### mTLS, option 1: key/cert pair and CA file

```yaml
virtualhosts:
  - name: $ENVIRONMENT_GROUP_NAME
    tlsMode: MUTUAL
    caCertPath: "$CA_FILE"
    sslCertPath: "$CERT_FILE"
    sslKeyPath: "$KEY_FILE"
```

### mTLS, option 2: Kubernetes secrets

Create two secrets, one for the cert/key pair and one for the CA, in the Apigee namespace:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
kubectl create -n APIGEE_NAMESPACE secret generic "${SECRET_NAME}"  \
  --from-file="key=${KEY_FILE}" \
  --from-file="cert=${CERT_FILE}"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
kubectl create -n APIGEE_NAMESPACE secret generic "${SECRET_NAME}-cacert"  \
  --from-file="cacert=${CA_FILE}"
```

```yaml
virtualhosts:
  - name: $ENVIRONMENT_GROUP_NAME
    tlsMode: MUTUAL  # Note: Be sure to specify MUTUAL
    sslSecret: $SECRET_NAME
```

## Options / Props

| Property | Description |
|---|---|
| `virtualhosts.name` | Name of an environment group with corresponding host aliases (`$ENVIRONMENT_GROUP_NAME`). |
| `virtualhosts.tlsMode` | `SIMPLE` (default, one-way TLS) or `MUTUAL` (mTLS). |
| `virtualhosts.sslCertPath` | TLS certificate file (`$CERT_FILE`). |
| `virtualhosts.sslKeyPath` | TLS key file (`$KEY_FILE`). |
| `virtualhosts.caCertPath` | TLS certificate data (CA bundle file, `$CA_FILE`) containing Certificate Authority certificates. |
| `virtualhosts.sslSecret` | Name of the Kubernetes secret (`$SECRET_NAME`). |
| `virtualhosts[].mcpMtls` | Block that makes the MCP data plane present a client certificate; Apigee hybrid `1.17.4` and later. |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Applies to Apigee hybrid v1.17. The source lists v1.14 to v1.17 as supported versions and v1.13 and earlier as unsupported.
- Best practice from the source: use a separate TLS cert/key pair for each virtual host. If you use a SAN certificate, use that pair on one virtual host shared across the domain.
- If MCP is enabled in the cluster, the in-cluster MCP data plane also connects to the ingress gateway for the environment group. With `tlsMode: MUTUAL` alone the gateway requests a client certificate from the MCP data plane, which has none to present, so MCP tool calls to that environment group fail. In Apigee hybrid `1.17.4` and later, add the `virtualhosts[].mcpMtls` block to the same entry.
- The private key and CA material are secrets: files or Kubernetes secrets hold them, so restrict access to the namespace and key files. The source does not describe further protection.
- The source says to create the secret "in the `apigee` namespace" and shows `APIGEE_NAMESPACE` in the command; use the namespace where Apigee hybrid is installed.
- Distance line: Certificate Manager, Secret Manager and Cloud Load Balancing TLS are covered by `gcp-security` and `gcp-load-balancing`.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/ingress-tls (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [base-path-routing.md](./base-path-routing.md)
- [install-create-tls-certificates.md](./install-create-tls-certificates.md)
- [install-expose-apigee-ingress.md](./install-expose-apigee-ingress.md)
