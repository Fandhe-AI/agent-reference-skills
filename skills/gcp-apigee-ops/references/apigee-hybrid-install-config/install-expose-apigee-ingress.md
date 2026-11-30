---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-expose-apigee-ingress
---

# Expose the Apigee Ingress Gateway

Applies to **Apigee hybrid** v1.17. A Kubernetes service gives each Apigee ingress deployment an IP address that client calls resolve to. You can create a custom Kubernetes service per ingress gateway (recommended for production) or use the default Kubernetes service that Apigee hybrid provides.

## Signature / Usage

### Option 1: create your own Kubernetes service (recommended)

Create a service with the required pod selector labels `app`, `ingress_name` and `org`; these labels are already present on Apigee ingress gateway pods. Use this template:

```yaml
apiVersion: v1
kind: Service
metadata:
  name: SERVICE_NAME
  namespace: APIGEE_NAMESPACE
spec:
  ports:
  - name: status-port
    port: 15021
    protocol: TCP
    targetPort: 15021
  - name: https
    port: 443
    protocol: TCP
    targetPort: 8443
  selector:
    app: apigee-ingressgateway #required
    ingress_name: INGRESS_NAME
    org: ORG_NAME
  type: LoadBalancer
  loadBalancerIP: LOAD_BALANCER_IP
```

If you have no reserved IP address, use the `EXTERNAL-IP` returned by the default Apigee ingress service:

```bash
kubectl get svc -n APIGEE_NAMESPACE -l app=apigee-ingressgateway
```

Create the service:

```bash
kubectl apply -f SERVICE_FILENAME.yaml
```

Find the external IP of the Apigee ingress gateway:

```bash
kubectl get svc -n APIGEE_NAMESPACE SERVICE_NAME
```

Example output:

```text
NAME                                        TYPE           CLUSTER-IP    EXTERNAL-IP     PORT(S)                                      AGE
apigee-ingressgateway-prod-hybrid-37a39bd   LoadBalancer   192.0.2.123   233.252.0.123   15021:32049/TCP,80:31624/TCP,443:30723/TCP   16h
```

Disable the load balancer for the default Apigee ingress gateway service: set `ingressGateways[].svcType` to `ClusterIP` on the existing ingress gateway entry in the overrides file (`ingressGateways` is a list whose entries are identified by `name`),

Adapted (not in the official docs): `svcType` is set on a list entry (`- name: INGRESS_NAME`) instead of directly under `ingressGateways:`, because `ingressGateways[]` is an array of named gateways.

```yaml
ingressGateways:
- name: INGRESS_NAME
  svcType: ClusterIP
```

then upgrade the `apigee-org` chart to apply the change:

```bash
helm upgrade ORG_NAME apigee-org/ \
  --install \
  --namespace APIGEE_NAMESPACE \
  --atomic \
  -f overrides.yaml
```

### Test the ingress gateway with a health check call

The call verifies the server certificate. For the self-signed certificate from Step 6 (Create TLS certificates), pass that certificate file as `PATH_TO_CERT_FILE`; with a certificate signed by a CA that your system already trusts, omit `--cacert PATH_TO_CERT_FILE`.

Adapted (not in the official docs): replaced `-k` (which turns off TLS certificate verification) with `--cacert PATH_TO_CERT_FILE`.

```bash
curl -H 'User-Agent: GoogleHC' https://DOMAIN/healthz/ingress --cacert PATH_TO_CERT_FILE \
  --resolve "DOMAIN:443:INGRESS_IP_ADDRESS"
```

On success the command returns:

```text
Apigee Ingress is healthy
```

Then use the IP address to update your DNS record (usually an `A` or `CNAME` record) at your registrar or DNS provider.

### Option 2: use the default Kubernetes service

For non-production environments or initial traffic tests. Find the external IP with `kubectl get svc -n APIGEE_NAMESPACE -l app=apigee-ingressgateway` (same command and output form as above), run the same health check, and update DNS. You can make limited configuration changes to the default service in `overrides.yaml` (for example, add annotations); see "Managing Apigee ingress gateway".

## Options / Props

### Placeholders

| Name | Description |
|---|---|
| `SERVICE_NAME` | A name that identifies this service, for example `apigee-prod-1`. Using the ingress name as part of the service name makes services easier to identify. |
| `INGRESS_NAME` | Name of this Apigee ingress gateway. Must match `ingressGateways.name` in your `overrides.yaml`. |
| `ORG_NAME` | Name of the Apigee organization. Must match `org` in your `overrides.yaml`. |
| `LOAD_BALANCER_IP` | IP address for the load balancer. Enter a reserved address if you have one. |
| `DOMAIN` | The domain you provided as the hostname for the environment group. |
| `INGRESS_IP_ADDRESS` | The ingress IP address, for example `233.252.0.123`. |
| `PATH_TO_CERT_FILE` | Certificate file that curl trusts for `DOMAIN`. For the self-signed certificate from Step 6: `$APIGEE_HELM_CHARTS_HOME/apigee-virtualhost/certs/keystore_ENV_GROUP.pem`. |

### Ports exposed by the Apigee ingress gateway

| Port | Description |
|---|---|
| 443 | Runtime traffic. |
| 15021 | Health check. `status-port` exposes a `/healthz/ready` endpoint that can be used with GKE Ingress health checks. |

## Notes

- Applies to Apigee hybrid v1.17. The source lists v1.14 to v1.17 as supported versions and v1.13 and earlier as unsupported.
- Why a custom service is recommended: Apigee deletes the default service but does not delete the custom Kubernetes service on cleanup, so the IP address is not released when you reinstall Apigee hybrid. For platforms not on Google Cloud (EKS, AKS, OpenShift) you need to customize the Kubernetes service to work with the cloud provider; Apigee does not support all customizations of the default service.
- Caution from the source: because of a limitation on the Google Cloud internal Application Load Balancer, this Apigee routing option does not support HTTP 1.0 requests. Incoming client requests that specify HTTP 1.0 fail; later HTTP versions are supported.
- The default service is deleted when the ingress deployment is deleted (when the ingress gateway is removed from the overrides file).
- `type: LoadBalancer` allocates an externally reachable address (the `EXTERNAL-IP` in the output); the source does not describe additional access controls on it.
- Adapted from the official docs: the health check was `curl -H 'User-Agent: GoogleHC' https://DOMAIN/healthz/ingress -k \`; `-k` turns off TLS certificate verification, so the page passes the certificate with `--cacert` instead. The source does not show a `--cacert` variant, and this page has not been run against a live gateway; Step 6 sets the certificate's common name to `DOMAIN`.
- Corrected from the official docs: the overrides snippet was `ingressGateways:` with `svcType: ClusterIP` directly under it (a mapping), while the source names the property `ingressGateways[].svcType` and the overrides template writes `ingressGateways:` as a list (`- name: INGRESS_NAME # maximum 17 characters.`; https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-create-overrides, retrieved 2026-11-30). The snippet now sets `svcType` on the named entry.
- Distance line: Google Cloud load balancers are covered by `gcp-load-balancing`.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-expose-apigee-ingress (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [install-deploy-proxy.md](./install-deploy-proxy.md)
- [ports.md](./ports.md)
- [base-path-routing.md](./base-path-routing.md)
