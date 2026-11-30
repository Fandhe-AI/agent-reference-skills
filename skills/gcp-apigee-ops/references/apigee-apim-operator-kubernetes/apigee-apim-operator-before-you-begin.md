---
source: https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-before-you-begin
---

# Apigee Operator for Kubernetes: before you begin

Prerequisites for installing the Apigee Operator for Kubernetes: IAM roles, an Apigee instance, tooling, a GKE cluster with Workload Identity Federation for GKE and GKE Gateway, and a sample Gateway, backend and HTTPRoute. This page applies to Apigee and Apigee hybrid (Apigee Edge is documented separately).

## Signature / Usage

### Deploy the GKE Gateway

For testing, the source recommends an external Gateway.

```yaml
# gateway.yaml
kind: Gateway
apiVersion: gateway.networking.k8s.io/v1beta1
metadata:
  name: global-ext-lb1
  namespace: default
spec:
  gatewayClassName: gke-l7-global-external-managed
  listeners:
    - name: http
      protocol: HTTP
      allowedRoutes:
        kinds:
          - kind: HTTPRoute
        namespaces:
          from: All
      port: 80
```

```bash
kubectl apply -f gateway.yaml
```

### Deploy the backend application

```yaml
# target.yaml
apiVersion: v1
kind: Namespace
metadata:
  name: http
---
apiVersion: v1
kind: ServiceAccount
metadata:
  name: httpbin
  namespace: http
---
apiVersion: v1
kind: Service
metadata:
  name: httpbin
  namespace: http
  labels:
    app: httpbin
    service: httpbin
spec:
  type: LoadBalancer
  ports:
    - name: https
      port: 80
      targetPort: 80
  selector:
    app: httpbin
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: httpbin
  namespace: http
spec:
  replicas: 1
  selector:
    matchLabels:
      app: httpbin
      version: v1
  template:
    metadata:
      labels:
        app: httpbin
        version: v1
    spec:
      serviceAccountName: httpbin
      containers:
        - image: docker.io/kennethreitz/httpbin
          imagePullPolicy: IfNotPresent
          name: httpbin
          ports:
            - containerPort: 80
          resources:
            requests:
              cpu: 1
              memory: 1024Mi
            limits:
              cpu: 1
              memory: 1024Mi
```

```bash
kubectl apply -f target.yaml
```

### Deploy the HTTPRoute

Substitute `HOST_NAME` with the hostname you want to use.

```yaml
# httproute.yaml
kind: HTTPRoute
apiVersion: gateway.networking.k8s.io/v1beta1
metadata:
  name: http-bin-route
  namespace: http
spec:
  parentRefs:
    - kind: Gateway
      name: global-ext-lb1
      namespace: default
  hostnames:
    - HOST_NAME
  rules:
    - matches:
        - path:
            value: /
      backendRefs:
        - name: httpbin
          kind: Service
          port: 80
          namespace: http
```

```bash
kubectl apply -f httproute.yaml
```

### Verify the Gateway

Changes can take up to five minutes to propagate. Confirm that an IP address is assigned and `PROGRAMMED` is `True`, then that `Attached Routes` is `1`.

```bash
kubectl get gateway global-ext-lb1
```

```bash
kubectl describe gateway global-ext-lb1
```

```bash
curl http://GATEWAY_IP_ADDRESS/get \
    -H "Host: HOST_NAME"
```

```bash
kubectl get gateways.gateway.networking.k8s.io GATEWAY_NAME -o=jsonpath="{.status.addresses[0].value}"
```

## Options / Props

### Required IAM roles (on the organization)

| Purpose | Role |
|---------|------|
| Create and manage the GKE cluster | Container Admin (`roles/container.admin`) |
| Create and manage service accounts | Service Account Admin (`roles/iam.serviceAccountAdmin`) |
| Create and manage service extensions | Service Extensions Admin (`roles/networkservices.serviceExtensionsAdmin`) |
| Create and manage network endpoint groups (NEGs) | Compute Instance Admin (`roles/compute.instanceAdmin`) |
| Create and manage backend services | Compute Load Balancer Admin (`roles/compute.loadBalancerAdmin`) |
| Create and manage Apigee resources | Apigee Admin (`roles/apigee.admin`) |

### Setup tasks

| Task | Requirement |
|------|-------------|
| Apigee instance | Version `1-15-0-apigee-4` or later (see Instance details in the Apigee UI); Subscription or Pay-as-you-go organization |
| Google Cloud CLI | Installed; run `gcloud components update` |
| `kubectl` | Installed and configured |
| Helm | Version v3.14.3 or later |
| GKE cluster | GKE version 1.27 or later with Workload Identity Federation for GKE and GKE Gateway enabled (Workload Identity Federation is on by default in Autopilot; enable it manually in Standard mode) |
| Gateway | Internal Gateway needs a proxy-only subnet and shared VPC; multiple Gateways in one region must be the same type (internal or external) |

## Notes

- The install steps also run `gcloud services enable` and `gcloud projects add-iam-policy-binding`, which none of the roles above grant; they need `serviceusage.services.enable` (for example Service Usage Admin, `roles/serviceusage.serviceUsageAdmin`, https://docs.cloud.google.com/iam/docs/roles-permissions/serviceusage) and `resourcemanager.projects.setIamPolicy` (for example Project IAM Admin, `roles/resourcemanager.projectIamAdmin`, https://docs.cloud.google.com/iam/docs/roles-permissions/resourcemanager) (both retrieved 2026-11-14). See [apigee-apim-operator-install.md](./apigee-apim-operator-install.md).
- The page says to "ask your administrator to grant" the roles above; the broad `*.admin` roles are the source's listed requirement, not a least-privilege recommendation.
- The sample `httpbin` Service is `type: LoadBalancer`, and the external Gateway listens on plain HTTP port 80 for HTTPRoutes from all namespaces; both expose test traffic publicly. Try it in a disposable project first.
- Source inconsistency: this page's banner says it applies to Apigee and Apigee hybrid, while the overview page's Requirements say the operator "can't be used with Apigee hybrid at this time" and the install page's banner says it applies to Apigee "but not to Apigee hybrid" (see [apigee-apim-operator-overview.md](./apigee-apim-operator-overview.md)).
- Source inconsistency: this page requires Helm v3.14.3 or later, the overview page says Helm version 3.13.3 or later.
- The source also shows the Console steps for viewing instance versions and example command output (Gateway status, `describe` listener output, and the httpbin JSON response).
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/apigee-kubernetes/apigee-apim-operator-before-you-begin (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Distance: GKE Gateway, Autopilot and Workload Identity Federation for GKE belong to `gcp-gke`; Apigee provisioning is in `gcp-apigee-ops` provisioning pages.

## Related

- [apigee-apim-operator-overview.md](./apigee-apim-operator-overview.md)
- [apigee-apim-operator-install.md](./apigee-apim-operator-install.md)
