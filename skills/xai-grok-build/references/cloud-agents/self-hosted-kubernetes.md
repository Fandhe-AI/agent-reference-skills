---
source: https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/kubernetes
---

# Deploy pools on Kubernetes (operator, deprecated)

Operator path for pool workers: a Kubernetes operator that manages `WorkerDeployment` resources, with scaling, rolling updates, and lifecycle management.

## Signature / Usage

Install the controller:

```bash
helm upgrade --install worker-set-controller \
  oci://public.ecr.aws/j6w0t2f5/cursor/worker-set-controller-chart \
  --namespace cursord --create-namespace \
  --version 0.1.0-6c804a0 \
  --set imageTag=6c804a0 \
  --set env.enableAuthManagement=true
```

Single-namespace mode:

```bash
helm upgrade --install worker-set-controller \
  oci://public.ecr.aws/j6w0t2f5/cursor/worker-set-controller-chart \
  --namespace cursord --create-namespace \
  --version 0.1.0-6c804a0 \
  --set imageTag=6c804a0 \
  --set env.enableAuthManagement=true \
  --set rbac.singleNamespace=true
```

```bash
kubectl -n cursord rollout status deployment/worker-set-controller
```

Create the auth secret and bind it to the `WorkerDeployment` by label:

```bash
kubectl create secret generic my-workers-api-key \
  --from-literal=api-key='YOUR_SERVICE_ACCOUNT_API_KEY' \
  -n cursord
kubectl label secret my-workers-api-key -n cursord \
  workers.cursor.com/worker-deployment=my-workers
```

Worker start inside the pod:

```bash
cursor-agent worker \
  --pool \
  --idle-release-timeout 600 \
  --auth-token-file /var/run/cursor/token \
  start
```

Example `WorkerDeployment`:

```yaml
apiVersion: workers.cursor.com/v1
kind: WorkerDeployment
metadata:
  name: my-workers
  namespace: cursord
spec:
  auth:
    apiKeySecretRef:
      name: my-workers-api-key
      key: api-key
    workerContainerName: worker
  readyReplicas: 5
  template:
    metadata:
      labels:
        app: my-worker
    spec:
      containers:
        - name: worker
          image: YOUR_IMAGE
          command: ["cursor-agent"]
          args:
            - "worker"
            - "--pool"
            - "--idle-release-timeout"
            - "600"
            - "--worker-dir"
            - "/path/to/your/repo"
            - "--auth-token-file"
            - "/var/run/cursor/token"
            - "--management-addr"
            - "0.0.0.0:8080"
            - "start"
          readinessProbe:
            httpGet:
              path: /readyz
              port: 8080
            periodSeconds: 5
          livenessProbe:
            httpGet:
              path: /healthz
              port: 8080
            periodSeconds: 10
          resources:
            requests:
              cpu: "1"
              memory: 2Gi
```

```bash
kubectl apply -f workers.yaml
```

```bash
kubectl get wd -n cursord
```

Scale:

```bash
kubectl patch wd my-workers -n cursord --type merge \
  -p '{"spec":{"readyReplicas": 20}}'
```

Worker labels:

```bash
cursor-agent worker \
  --pool \
  --idle-release-timeout 600 \
  --auth-token-file /var/run/cursor/token \
  --label team=backend \
  --label env=production \
  start
```

## Options / Props

Health endpoints (`--management-addr`):

| Endpoint | 200 | 503 |
|---|---|---|
| `/healthz` | Process is running | Never |
| `/readyz` | Connected and idle | Starting up, or running a session |

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/kubernetes (retrieved 2026-12-07)
- Deprecated: the Grok Build Kubernetes operator, its `WorkerDeployment` CRD, and the `worker-set-controller` Helm chart. New deployments should use https://github.com/anysphere/k8s-workers (a Helm sample running `cursor-agent worker controller --spawn`, one Pod per claim, or warm Pods with `--warm-idle`, no CRD). Existing `WorkerDeployment` clusters keep running.
- Prerequisites: Kubernetes v1.24+ (EKS, GKE, AKS, or OrbStack locally with `kubectl config use-context orbstack`), `kubectl`, `helm` v3, a Grok Build Enterprise plan with Self-Hosted Machines enabled, and a service account API key. Outbound HTTPS to `api2.cursor.sh`, `api2direct.cursor.sh`, `api3.cursor.sh`, `downloads.cursor.com`, `agent-stores.s3.us-east-1.amazonaws.com`, `cloud-agent-artifacts.s3.us-east-1.amazonaws.com`. No inbound ports.
- `spec.auth` only works when the controller starts with `--enable-auth-management=true` (Helm: `env.enableAuthManagement=true`). By default the controller watches all namespaces with cluster-wide RBAC; `rbac.singleNamespace=true` renders a namespace-scoped `Role` / `RoleBinding` and starts the controller with `--watch-namespace=<release namespace>`; the CRD stays cluster-scoped (install it separately with `crd.install=false` if the installer shouldn't manage cluster-scoped resources).
- The label value on the secret must exactly match `metadata.name` on the `WorkerDeployment`; the controller refuses unbound secrets. The controller exchanges the key for a short-lived token mounted at `/var/run/cursor/token`; the worker authenticates with `--auth-token-file /var/run/cursor/token` and re-reads it before reconnecting so tokens rotate without restarting the pod.
- The worker image needs `cursor-agent` installed from `https://cursor.com/install` (use the download, inspect, run split described in [self-hosted-worker-reference.md](./self-hosted-worker-reference.md)), `git` on `PATH`, and a cloned repository with a configured remote as the working directory. The sample resource requests (`1` CPU, `2Gi`) are a placeholder; size workers for your workload.
- `--idle-release-timeout` (seconds) keeps the worker alive after the session ends for follow-ups, then exits with code 0 so the pod gets replaced. Workers on Kubernetes support the same hooks model as team pools.
- Scaling: the controller scales in batches and never terminates busy workers. `readyReplicas` is the deprecated operator's warm-size control; the current warm path is `cursor-agent worker controller --warm-idle`.
- Rolling updates: new-revision pods in batches, wait for ready, drain idle old pods, preserve busy old pods until they finish; sessions are never interrupted.
- Worker labels are Grok Build labels (`--label`), separate from Kubernetes pod labels. `/readyz` flips to 503 when a session claims the worker, Kubernetes spins up a replacement, and the controller replaces the pod after exit code 0.
- Kubernetes here is the Grok Build self-hosted worker operator, not related to Claude Code or Codex deployment guides (skills `anthropic-claude-code-deploy`, `openai-codex`).
- Security note: `--management-addr 0.0.0.0:8080` binds the health and metrics endpoints on all pod interfaces; expose it only inside the cluster (no public Service, Ingress, or LoadBalancer) and restrict access with a NetworkPolicy.

## Related

- [self-hosted-integrations.md](./self-hosted-integrations.md)
- [self-hosted-pool.md](./self-hosted-pool.md)
- [self-hosted-worker-reference.md](./self-hosted-worker-reference.md)
