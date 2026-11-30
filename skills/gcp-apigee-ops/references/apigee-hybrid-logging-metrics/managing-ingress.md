---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/managing-ingress
---

# Manage the Apigee ingress gateway (v1.17)

Applies to Apigee hybrid v1.17. Configure your Apigee ingress gateways in `overrides.yaml` and apply the changes to the organization scope with the `apigee-org` chart. Common tasks: scaling, resource allocation, the gateway service, a custom Kubernetes service, additional gateways, mapping virtual hosts to gateways, ciphersuites and access logs.

## Signature / Usage

`apigee` in the commands on this page is the default Apigee namespace; replace it if you installed Apigee hybrid in another namespace.

### Configure the ingress gateway

Syntax:

```yaml
ingressGateways:
- name: INGRESS_NAME
  replicaCountMin: REPLICAS_MIN
  replicaCountMax: REPLICAS_MAX
  resources:
    requests:
      cpu: CPU_COUNT_REQ
      memory: MEMORY_REQ
    limits:
      cpu: CPU_COUNT_LIMIT
      memory: MEMORY_LIMIT
  svcAnnotations:  # optional.
    SVC_ANNOTATIONS_KEY: SVC_ANNOTATIONS_VALUE
  svcLoadBalancerIP: SVC_LOAD_BALANCER_IP # optional
```

Example:

```yaml
ingressGateways:
- name: prod1
  replicaCountMin: 2
  replicaCountMax: 100
  resources:
    requests:
      cpu: 1
      memory: 1Gi
    limits:
      cpu: 2
      memory: 2Gi
  svcAnnotations:  # optional. See Known issue 243599452.
    networking.gke.io/load-balancer-type: "Internal"
  svcLoadBalancerIP: 198.252.0.123
```

### Apply the configuration

The commands on this page use `apigee`, the default Apigee namespace (see install-create-namespace.md); if you installed Apigee hybrid in another namespace, use it in place of `apigee`. Run the `helm` commands from your `APIGEE_HELM_CHARTS_HOME` directory (the directory where you downloaded the Apigee Helm charts), because the chart paths are relative. Use the same command to apply scaling (`replicaCountMax`, `replicaCountMin`), resource allocation (`resources.limits.*`, `resources.requests.*`) and service (`svcAnnotations`, `svcLoadBalancerIP`) changes:

```bash
helm upgrade ORG_NAME apigee-org/ \
  --namespace apigee \
  --atomic \
  -f OVERRIDES_FILE.yaml
```

### Disable the load balancer of the default ingress service

If you create a custom Kubernetes service for your ingress gateway deployment, set `ingressGateways[].svcType` to `ClusterIP`:

```yaml
ingressGateways:
  - name: my-ingress-gateway
    replicaCountMin: 2
    replicaCountMax: 10
    svcType: ClusterIP
```

### Install additional ingress gateways

`ingressGateways` is an array:

```yaml
ingressGateways:
- name: fruit
  replicaCountMin: 2
  replicaCountMax: 10

- name: meat
  replicaCountMin: 2
  replicaCountMax: 10
```

### Map virtual hosts to ingress gateway deployments

In the example, the virtual host `spam-vh` runs on the ingress gateway labeled `meat` and the other two virtual hosts run on the `fruit` ingress gateway:

```yaml
virtualhosts:
- name: spam-vh
  sslCertPath: cert-spam.crt
  sslKeyPath: cert-spam.key
  selector:
    app: apigee-ingressgateway
    ingress_name: meat
- name: banana-vh
  sslCertPath: cert-banana.crt
  sslKeyPath: cert-banana.key
  selector:
    app: apigee-ingressgateway
    ingress_name: fruit
- name: plum-vh
  sslCertPath: cert-plum.crt
  sslKeyPath: cert-plum.key
  selector:
    app: apigee-ingressgateway
    ingress_name: fruit
```

### Custom ciphersuites and minimum TLS version

The source example enables TLS v.1.1 (see Notes) and sets the ciphersuites; the `...` is the source's own elision:

```text
virtualhosts:
- name: ENV_GROUP_NAME
  minTLSProtocolVersion: "1.1"
  cipherSuites:
  - "ECDHE-ECDSA-AES128-GCM-SHA256"
  - "ECDHE-RSA-AES128-GCM-SHA256"
  - "ECDHE-ECDSA-AES256-GCM-SHA384"
  - "ECDHE-RSA-AES256-GCM-SHA384"
  - "ECDHE-ECDSA-CHACHA20-POLY1305"
  - "ECDHE-RSA-CHACHA20-POLY1305"
  - "ECDHE-ECDSA-AES128-SHA"
  - "ECDHE-RSA-AES128-SHA"
  - "ECDHE-ECDSA-AES256-SHA"
  - "ECDHE-RSA-AES256-SHA"
  ...
```

### Customize ingress access logs

Output to `/dev/stdout` (the default value of `istiod.accessLogFile`) with a custom format:

```yaml
istiod:
  accessLogFormat: '{"request_path":"%REQ(X-ENVOY-ORIGINAL-PATH?:PATH)%","status":"%RESPONSE_CODE%"}'
```

Disable ingress access logging by assigning `istiod.accessLogFile` an empty value:

```yaml
istiod:
  accessLogFile: ''
```

The `istiod.*` properties are read by the `apigee-ingress-manager` chart; apply the change by upgrading it:

Adapted (not in the official docs): the command is taken from the Helm chart installation page (with this page's namespace and `OVERRIDES_FILE.yaml`); the source does not show how to apply the access log settings.

```bash
helm upgrade ingress-manager apigee-ingress-manager/ \
  --install \
  --namespace apigee \
  --atomic \
  -f OVERRIDES_FILE.yaml
```

## Options / Props

| Placeholder / property | Description |
|------------------------|-------------|
| `INGRESS_NAME` (`ingressGateways[].name`) | Name of the ingress gateway deployment. Maximum length of 17 characters; only lowercase alphanumeric characters, `-` or `.`; starts and ends with an alphanumeric character. |
| `REPLICAS_MIN`, `REPLICAS_MAX` | Minimum and maximum replica counts (`ingressGateways[].replicaCountMin`, `ingressGateways[].replicaCountMax`). |
| `CPU_COUNT_REQ`, `MEMORY_REQ` | CPU and memory request per replica (`ingressGateways[].resources.requests.cpu` / `.memory`). Set these if you had set them for your Cloud Service Mesh ingress gateway in Apigee hybrid version 1.8 or earlier, for example in `overlay.yaml`. |
| `CPU_COUNT_LIMIT`, `MEMORY_LIMIT` | Maximum CPU and memory limits per replica (`ingressGateways[].resources.limits.cpu` / `.memory`). Same 1.8-or-earlier note as the requests. |
| `SVC_ANNOTATIONS_KEY`, `SVC_ANNOTATIONS_VALUE` (optional) | Annotations for the default ingress service (`ingressGateways[].svcAnnotations`), for example the load balancer type internal or external; annotations vary from platform to platform. Not needed if you create your own Kubernetes service. |
| `SVC_LOAD_BALANCER_IP` (optional) | Load balancer IP (`ingressGateways[].svcLoadBalancerIP`) on platforms that support it; ignored otherwise. Do not specify the same IP address as the current `istio-ingressgateway`. Not needed with your own Kubernetes service. |
| `ingressGateways[].svcType` | Set to `ClusterIP` to disable creation of a load balancer on the default service. |
| `virtualhosts.cipherSuites` | Custom ciphersuites; overrides (does not append to) the list of cipher suites supported by Envoy. |
| `virtualhosts.minTLSProtocolVersion` | Enables older TLS versions. |
| `istiod.accessLogFile`, `istiod.accessLogFormat` | Destination and format of ingress access logs. |

## Notes

- Adapted from the official docs: the access log section gives no apply command; the configuration property reference lists `apigee-ingress-manager` as the chart for `istiod.accessLogFile` and `istiod.accessLogFormat` (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/config-prop-ref, retrieved 2026-11-30), so the `apigee-ingress-manager` upgrade from the Helm chart installation page (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts, retrieved 2026-11-30) was added.
- Known issue 243599452: the `ingressGateways[].svcAnnotations` field in `overrides.yaml` is not working as expected (https://docs.cloud.google.com/apigee/docs/release/known-issues#243599452).
- Permissive configuration: `minTLSProtocolVersion: "1.1"` enables an older, weaker TLS version than the default; the source's example sets it ("For example, to enable TLS v.1.1") to show how. Apply only where clients require it.
- The ciphersuite block is in a `text` fence because the source's own block ends with `...`. The source also shows a second `ingressGateways:` / `svcAnnotations:` fragment without a list entry; it is not reproduced (the full form is the example above).
- Both selectors `selector:app` and `selector:ingress_name` are required to apply an ingress gateway to a virtual host. For security, use a separate TLS cert/key pair per virtual host (a SAN certificate may be shared on one virtual host across the domain).
- Port 80 is not supported by the Apigee ingress gateway, including setups from the community post for Cloud Service Mesh. As long as Apigee is installed in a dedicated namespace, the Apigee ingress gateway can run alongside an existing Cloud Service Mesh/Istio installation in another namespace (it stores no configuration in the apiserver). Apigee upgrades the ingress gateway components during regular hybrid upgrades and patch releases.
- If you see `Error: UPGRADE FAILED: "*ORG_NAME*" has no deployed releases`, replace `upgrade` with `install` and try again. TLS/mTLS: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/ingress-tls; non-SNI clients: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/enable-non-sni. Cloud Service Mesh and load balancers are covered by `gcp-gke` and `gcp-load-balancing`.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/managing-ingress (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [logging.md](./logging.md)
- [guardrails.md](./guardrails.md)
