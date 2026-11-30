---
source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/deploy
---

# Deploy workloads on Distributed Cloud connected

Steps to deploy workloads on Google Distributed Cloud connected hardware and the limitations your workloads must adhere to: an NGINX `LoadBalancer` example, image caching, runtime class (`runc` / `gvisor`), Pod priority, and the VPC Service Controls egress and ingress rules for the Distributed Cloud Edge Container API. Meet the [installation requirements](./requirements.md) and [order the hardware](./order.md) first.

## Signature / Usage

When the hardware arrives it is pre-configured with the hardware, Google Cloud and network settings you specified in the order. Your Google-certified SI completes the physical installation and your system administrator connects it to your local network; it then downloads software updates and connects to your project, and you can provision node pools and deploy workloads.

### Deployment overview

1. Optional: enable the Distributed Cloud Edge Network API, initialize the zone network configuration ([zones.md](./zones.md)) and configure Distributed Cloud networking.
2. Create a cluster and monitor provisioning until it is ready.
3. Optional: enable CMEK support for local storage with Cloud KMS.
4. Create a node pool ([nodepools.md](./nodepools.md)); optionally configure it to use Cloud KMS to wrap and unwrap the Linux Unified Key Setup (LUKS) passphrase.
5. Obtain credentials for the cluster to test it.
6. Grant users the **Edge Container Viewer** (`roles/edgecontainer.viewer`) or **Edge Container Admin** (`roles/edgecontainer.admin`) role on the project, then assign granular access with `RoleBinding` and `ClusterRoleBinding`.
7. Optional: configure VM Runtime on GDC for virtual machine workloads; enable GPU support for GPU workloads.

### Deploy the NGINX load balancer as a service

Adapted (not in the official docs): the indentation of the Deployment manifest is restored (the source shows `name`, `replicas`, `ports` and similar keys dedented out of `metadata` / `spec`).

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: nginx
  labels:
    app: nginx
spec:
  replicas: 1
  selector:
    matchLabels:
      app: nginx
  template:
    metadata:
      labels:
        app: nginx
    spec:
      containers:
      - name: nginx
        image: nginx:latest
        ports:
        - containerPort: 80
```

Adapted (not in the official docs): the indentation of the Service manifest is restored in the same way.

```yaml
apiVersion: v1
kind: Service
metadata:
  name: nginx-service
spec:
  type: LoadBalancer
  selector:
    app: nginx
  ports:
  - protocol: TCP
    port: 8080
    targetPort: 80
```

```bash
kubectl apply -f nginx-deployment.yaml
```

Adapted (not in the official docs): the second `kubectl apply` applies `nginx-service.yaml`; the source repeats `nginx-deployment.yaml`.

```bash
kubectl apply -f nginx-service.yaml
```

```bash
kubectl get services
```

`kubectl get services` shows the external IP address assigned to the service by the MetalLB load balancer (output of the form `nginx-service   LoadBalancer   10.51.195.25   10.100.68.104   8080:31966/TCP   11d`).

### Configure the `NodeSystemConfigUpdate` resources

Create one `NodeSystemConfigUpdate` network function operator resource (namespace `nf-operator`, name `nodesystemconfigupdate-NODE_SHORT_NAME`) per node of the cluster. List the nodes, derive the short name (for node `pool-example-node-1-01-b2d82cc7` it is `node101`), write a file `node-system-config-update-NODE_SHORT_NAME.yaml` per node, and apply it:

```bash
kubectl get nodes | grep -v master
```

```bash
kubectl apply -f node-system-config-update-NODE_SHORT_NAME.yaml
```

Each affected node reboots, which can take up to 30 minutes; monitor with `kubectl get nodes | grep -v master` until each node transitions from `not-ready` to `ready`.

### Configure a Pod for image caching

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: cached-image-pod
  labels:
    gdce.baremetal.cluster.gke.io/cache-image: "true"
spec:
  containers:
    - name: my-container
      image: your-private-image-repo/your-image:tag
      imagePullPolicy: IfNotPresent
  imagePullSecrets:
    - name: my-image-secret  # If using a private registry
```

### Configure the runtime class and priority of a Pod

Adapted (not in the official docs): the Pod and container name `myPod` is written `my-pod` (Kubernetes names must be lowercase) and the image `myPodImage` is written as the placeholder `POD_IMAGE`.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: my-pod
spec:
  runtimeClassName: gvisor
  containers:
  - name: my-pod
    image: POD_IMAGE
  restartPolicy: OnFailure
```

Adapted (not in the official docs): `apiVersion: scheduling.k8s.io/v1` is added; the source's `PriorityClass` has no `apiVersion`.

```yaml
apiVersion: scheduling.k8s.io/v1
kind: PriorityClass
metadata:
  name: high-priority-class
value: 5100000
globalDefault: false
description: "High priority class for user workloads."
```

Adapted (not in the official docs): the Pod and container name `myPod` is written `my-pod` and the image `myPodImage` is written as the placeholder `POD_IMAGE`, as above.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: my-pod
spec:
  priorityClassName: high-priority-class
  containers:
  - name: my-pod
    image: POD_IMAGE
  restartPolicy: OnFailure
```

### VPC Service Controls rules for the Edge Container API

Egress rule (the machine and the cluster are in different projects and the machine project is outside the perimeter; required if the Edge Container API is restricted inside the perimeter):

```yaml
egressFrom:
  identityType: ANY_SERVICE_ACCOUNT
  sources:
    - accessLevel: "*"
```

Adapted (not in the official docs): the source's example project number `280968151686` is written as the placeholder `MACHINE_PROJECT_NUMBER` (the project number of the machine Google Cloud project, which this rule covers).

```yaml
egressTo:
 resources:
 - "projects/MACHINE_PROJECT_NUMBER"
 operations:
   - serviceName: "edgecontainer.googleapis.com"
     methodSelectors:
       - method: "*"
```

Ingress rule for identities outside the perimeter calling the Edge Container API:

Adapted (not in the official docs): the source's example identity `serviceAccount:testuser@kubernetesedge-e2e-testing.iam.gserviceaccount.com` is written as the placeholder `SERVICE_ACCOUNT_EMAIL` (a service account you own).

```yaml
ingressFrom:
   sources:
     - accessLevel: '*'
   identities:
     - serviceAccount:SERVICE_ACCOUNT_EMAIL
```

Adapted (not in the official docs): `resources: "*"` (any resource inside the perimeter) is written `projects/PROJECT_NUMBER`, the number of a project inside the perimeter that the identity must reach (for example the cluster's project).

```yaml
ingressTo:
 resources:
 - "projects/PROJECT_NUMBER"
 operations:
   - serviceName: "edgecontainer.googleapis.com"
     methodSelectors:
       - method: "*"
```

Ingress rule for workloads to reach the Connect API and the Security Token Service API:

Adapted (not in the official docs): the source's example access level `accessPolicies/100637171436/accessLevels/fwi` is written as the placeholders `POLICY_ID` and `ACCESS_LEVEL_NAME` (an access level in your own access policy).

```yaml
- ingressFrom:
   identityType: ANY_IDENTITY
   sources:
     - accessLevel: "accessPolicies/POLICY_ID/accessLevels/ACCESS_LEVEL_NAME"
```

```yaml
ingressTo:
   resources:
   - "*"
   operations:
     - serviceName: "gkeconnect.googleapis.com"
       methodSelectors:
         - method: "*"
     - serviceName: "sts.googleapis.com"
       methodSelectors:
         - method: "*"
```

## Options / Props

### Placeholders

| Placeholder | Meaning |
|---|---|
| `POD_IMAGE` | The container image of the Pod (written `myPodImage` in the source). |
| `MACHINE_PROJECT_NUMBER` | The project number of the machine Google Cloud project outside the perimeter (written `280968151686` in the source). |
| `SERVICE_ACCOUNT_EMAIL` | The email of a service account you own that calls the Edge Container API from outside the perimeter. |
| `PROJECT_NUMBER` | The number of a project inside the perimeter that the identity must reach. |
| `POLICY_ID` / `ACCESS_LEVEL_NAME` | The ID of your access policy and the name of an access level in it (written `100637171436` and `fwi` in the source). |

### Workload limitations

| Area | Restriction |
|---|---|
| Linux capabilities | Only `AUDIT_READ`, `AUDIT_WRITE`, `CHOWN`, `DAC_OVERRIDE`, `FOWNER`, `FSETID`, `IPC_LOCK`, `IPC_OWNER`, `KILL`, `MKNOD`, `NET_ADMIN`, `NET_BIND_SERVICE`, `NET_RAW`, `SETFCAP`, `SETGID`, `SETPCAP`, `SETUID`, `SYS_CHROOT`, `SYS_NICE`, `SYS_PACCT`, `SYS_PTRACE`, `SYS_RESOURCE`, `SYS_TIME` |
| Namespaces | `hostPID`, `hostIPC`, `hostNetwork` are not supported |
| Resource types | `CertificateSigningRequest` is not supported |
| Security context | Privileged mode is not supported |
| Pod binding | Binding Pods to host ports in the `HostNetwork` namespace is not supported; `HostNetwork` is not available |
| `hostPath` volumes | Only these with read/write access: `/dev/hugepages`, `/dev/infiniband`, `/dev/vfio`, `/dev/char`, `/sys/devices` |
| `PersistentVolumeClaim` types | Only `csi`, `nfs`, `local` |
| Volume types | Only `configMap`, `csi`, `downwardAPI`, `emptyDir`, `hostPath`, `nfs`, `persistentVolumeClaim`, `projected`, `secret` |
| Pod tolerations | No user-created Pods on control plane nodes: tolerations with keys `""`, `node-role.kubernetes.io/master`, `node-role.kubernetes.io/control-plane` are not allowed |
| Impersonation | User or group impersonation is not supported |
| Mutating webhooks | Automatically exclude `kube-system`; disabled for `nodes`, `persistentvolumes`, `certificatesigningrequests`, `tokenreviews` |

### Management namespaces (access not allowed)

`ai-system`, `ai-speech-system`, `ai-ocr-system`, `ai-translation-system`, `anthos-creds`, `anthos-identity-service`, `capi-system`, `capi-kubeadm-bootstrap-system`, `cert-manager`, `cert-manager-cluster-resources`, `dataproc-system`, `dataproc-PROJECT_ID`, `dns-system`, `g-istio-system`, `gke-connect`, `gke-managed-metrics-server`, `gke-operators`, `gke-system`, `gpu-system`, `g-ospf-servicecontrol-system`, `g-ospf-system`, `g-pspf-system`, `gpc-backup-system`, `iam-system`, `kube-node-lease`, `kube-public`, `kube-system` (except deleting `ippools.whereabouts.cni.cncf.io`), `metallb-system` (except editing `configMap` resources to set load-balancing IP address ranges), `nf-operator`, `oclcm-system`, `prediction`, `prom-monitoring`, `rm-system`, `robinio`, `robin-admin`, `saas-system`, `vm-system`. `PROJECT_ID` is the target project ID. Avoid any namespace with the `g-` prefix; such namespaces are typically reserved by Distributed Cloud connected.

### Runtime and priority

| Setting | Value |
|---|---|
| `runtimeClassName` | `runc` or `gvisor`; overrides the cluster-level default. The default cluster-level runtime class is `runc` unless set with `--container-default-runtime-class` (`RUNC` or `GVISOR`) on `gcloud edge-cloud container clusters create` / `update`. Restart affected Pods after changing the class at Pod or cluster level |
| `priorityClassName` | Name of a `PriorityClass`; overrides the default Pod priority of 0. For critical workloads use a value between `5000001` and `1000000000`; lower priority workloads are preempted automatically |
| Image caching | Label `gdce.baremetal.cluster.gke.io/cache-image: true`; `imagePullPolicy: IfNotPresent`; `ImagePullSecret` of type `kubernetes.io/dockerconfigjson` for a private repository |

## Notes

- Image caching: the Pod uses the cached image after the first pull; if the node runs out of storage, new images are not cached and the existing image cache is purged so workloads continue to run. The source also shows an equivalent Deployment example (omitted here).
- `gvisor` switches the Pod to the OCI secure runtime based on gVisor, a sandboxing solution with strong isolation between the workload and its host.
- Preview: the `gvisor` runtime class is a preview-level feature subject to the Pre-GA Offerings Terms (Distributed Cloud connected clusters page, https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/clusters; see `gcp-networking`).
- Corrected from the official docs: the Runtime and priority table named the flag `--default-container-runtime`, which is not in the gcloud 593.0.0 SYNOPSIS of `gcloud edge-cloud container clusters create` / `update`; those commands take `--container-default-runtime-class=CONTAINER_DEFAULT_RUNTIME_CLASS` ("Name of the default runtime class for containers. It supports two values RUNC and GVISOR."), so the table uses that flag, as `gcp-networking` (Distributed Cloud connected clusters) does.
- Corrected from the official docs: the manifests were shown as `metadata:\nname: nginx` / `spec:\nreplicas: 1` and `ports:` nested under `selector:` (dedented, not valid Kubernetes), and step 4 repeated `kubectl apply -f nginx-deployment.yaml`; the fixed manifests and apply commands are above.
- Left out: the `NodeSystemConfigUpdate` manifest (the source shows it with `kubeletConfig`, `nodeName`, `osConfig` and `sysctls` dedented out of `spec`; the correct nesting cannot be repaired from the page itself). Its source values are `cpuManagerPolicy: Static`, `topologyManagerPolicy: SingleNumaNode`, `hugePagesConfig` (`ONE_GB: 2`, `TWO_MB: 0`), `isolatedCpusPerSocket` (`"0": 40`, `"1": 40`) and `sysctls.nodeLevel` (`net.core.rmem_max` and `net.core.wmem_max`, both `"8388608"`); apply it from the official page.
- Corrected from the official docs: the `PriorityClass` example has no `apiVersion` (`PriorityClass` is in the `scheduling.k8s.io/v1` API group), and the Pod examples name the Pod and container `myPod` (Kubernetes object and container names must be lowercase RFC 1123 names) with the image `myPodImage`; the examples above use `apiVersion: scheduling.k8s.io/v1`, `my-pod` and `POD_IMAGE`.
- VPC Service Controls: the egress rule uses `identityType: ANY_SERVICE_ACCOUNT` with `accessLevel: "*"` and the ingress rules use `accessLevel: '*'`, `resources: "*"` (Connect and Security Token Service rule) and `identityType: ANY_IDENTITY`; these open the Edge Container, Connect and Security Token Service APIs to any matching identity or access level, so scope them to your own identities and access levels. VPC Service Controls itself is covered by `gcp-security`.
- Adapted from the official docs: the source's example values `serviceAccount:testuser@kubernetesedge-e2e-testing.iam.gserviceaccount.com`, `projects/280968151686` and `accessPolicies/100637171436/accessLevels/fwi` are replaced by the placeholders `SERVICE_ACCOUNT_EMAIL`, `MACHINE_PROJECT_NUMBER`, `POLICY_ID` and `ACCESS_LEVEL_NAME`, and the Edge Container ingress rule's `resources: "*"` by `projects/PROJECT_NUMBER`, so a copied rule does not admit an identity or project you do not own. Ingress `resources` take `projects/PROJECT_NUMBER`, `folders/FOLDER_NUMBER`, `organizations/ORGANIZATION_NUMBER` or `"*"` for any resource inside the perimeter (ingress and egress rules reference, https://docs.cloud.google.com/vpc-service-controls/docs/ingress-egress-rules, retrieved 2026-11-18, which the source page links).
- The source shows each `ingressFrom` and `ingressTo` stanza in its own block; they are fragments of one ingress policy. The Access Context Manager API states that "For an ingress policy to match, both the `ingress_from` and `ingress_to` stanzas must be matched", so put both stanzas in the same `ingressPolicies` list item.
- Workloads created by this guide expose services on a LoadBalancer IP (MetalLB); try the steps on a non-production cluster first.
- Distributed Cloud connected clusters, networks and subnetworks are covered by `gcp-networking`; GKE and fleet packages by `gcp-gke`.
- Source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/deploy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [requirements.md](./requirements.md)
- [order.md](./order.md)
- [zones.md](./zones.md)
- [nodepools.md](./nodepools.md)
- [machines.md](./machines.md)
