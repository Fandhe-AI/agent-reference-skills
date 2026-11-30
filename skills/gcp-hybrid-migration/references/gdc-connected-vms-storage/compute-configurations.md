---
source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/vm-runtime/compute-configurations
---

# VM Runtime on GDC: overview, enable or disable, and VM compute configurations

VM Runtime on Google Distributed Cloud (VM Runtime on GDC) is the component of Google Distributed Cloud connected that runs VMs on top of Kubernetes the way containers run, so existing VM-based workloads and new container-based applications share one set of workflows. It builds on the KubeVirt open source project and is like the hypervisor in another virtualized environment. This page covers what it adds, how to enable or disable it per cluster, and the two ways to size a VM: CPU and memory in the `VirtualMachine` manifest, or a reusable `VirtualMachineType`. Requires a Distributed Cloud connected cluster version 1.9.0 or higher.

## Signature / Usage

### Enable or disable VM Runtime on GDC

VM Runtime on GDC is enabled by default on clusters version 1.9.0 and higher. Disable it to free node resources if you don't run VM workloads. Needs `roles/edgecontainer.admin` on the target project; the API and verification steps also need the latest Google Cloud CLI and `kubectl`. In the Console, edit the cluster and switch the **VM Runtime** toggle in **System Add-ons** or **VM Service**.

Disable (`PATCH` to the `projects.locations.clusters` method with `updateMask=systemAddonsConfig.vmServiceConfig.vmmEnabled`):

```text
PATCH https://edgecontainer.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/clusters/CLUSTER_ID?updateMask=systemAddonsConfig.vmServiceConfig.vmmEnabled
Content-Type: application/json

{
      "systemAddonsConfig": {
        "vmServiceConfig": {
          "vmmEnabled": false
        }
      }
}
```

Enable again (same request with `true`):

```text
PATCH https://edgecontainer.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/clusters/CLUSTER_ID?updateMask=systemAddonsConfig.vmServiceConfig.vmmEnabled
Content-Type: application/json

{
      "systemAddonsConfig": {
        "vmServiceConfig": {
          "vmmEnabled": true
        }
      }
}
```

Check the status. Get credentials, then describe the `VMRuntime` resource:

```bash
gcloud edge-cloud container clusters get-credentials CLUSTER_ID \
    --project=PROJECT_ID \
    --location=REGION
```

```bash
kubectl describe vmruntime vmruntime
```

When enabled, `VMRuntime.Status.Ready` is `true`; when disabled, the `VMRuntime` resource might not be found or its status shows it is not ready.

### Create a VM and specify the CPU and memory

Adapted (not in the official docs): `spec.osType`, which the `VirtualMachine` specification table on the virtual-machines page marks as Required, is added as `OS_TYPE` (`Linux` or `Windows`).

```yaml
apiVersion: vm.cluster.gke.io/v1
kind: VirtualMachine
metadata:
  name: VM_NAME
  namespace: NAMESPACE
spec:
  osType: OS_TYPE
  compute:
    cpu:
      vcpus: VCPU_NUMBER
    memory:
      capacity: MEMORY_SIZE
  interfaces:
    - name: eth0
      networkName: L2_NETWORK_NAME
      default: true
  disks:
    - virtualMachineDiskName: VM_BOOT_NAME-boot-dv
      boot: true
```

```bash
kubectl apply -f my-custom-vm.yaml
```

```bash
kubectl get vm VM_NAME -n NAMESPACE
```

### Create and use VM types

When VM Runtime on GDC is enabled, the `VirtualMachineType` custom resource definition is available. A predefined VM type might be available and can't be updated; the default `example-machinetype` is:

```yaml
apiVersion: vm.cluster.gke.io/v1
kind: VirtualMachineType
metadata:
  name: "example-machinetype"
  labels:
    vm.cluster.gke.io/predefined-machinetype: "true"
spec:
  cpu:
    vcpus: 2
  memory:
    capacity: 4G
```

Create your own VM type (`my-vm-type.yaml`):

```yaml
apiVersion: vm.cluster.gke.io/v1
kind: VirtualMachineType
metadata:
  name: VM_TYPE_NAME
spec:
  cpu:
    vcpus: VCPU_NUMBER
  memory:
    capacity: MEMORY_SIZE
```

```bash
kubectl apply -f my-vm-type.yaml
```

Verify that the VM type is created:

```bash
kubectl get virtualmachinetype VM_TYPE_NAME
```

Use it from a `VirtualMachine` through `virtualMachineTypeName` in `compute`:

Adapted (not in the official docs): `spec.osType`, which the `VirtualMachine` specification table on the virtual-machines page marks as Required, is added as `OS_TYPE` (`Linux` or `Windows`).

```yaml
apiVersion: vm.cluster.gke.io/v1
kind: VirtualMachine
metadata:
  name: VM_NAME
  namespace: NAMESPACE
spec:
  osType: OS_TYPE
  compute:
    virtualMachineTypeName: VM_TYPE_NAME
  interfaces:
    - name: eth0
      networkName: L2_NETWORK_NAME
      default: true
  disks:
    - virtualMachineDiskName: VM_BOOT_NAME-boot-dv
      boot: true
```

Verify that the VM uses the type (the output is the VM type name):

```bash
kubectl get vm VM_NAME -n NAMESPACE -o jsonpath='{.spec.compute.virtualMachineTypeName}'
```

## Options / Props

### Compute limits

| Setting | Range |
|---|---|
| `VCPU_NUMBER` (`vcpus`) | 1 to 96 vCPUs per VM |
| `MEMORY_SIZE` (`capacity`) | 1 Mi to 1 Ti per VM (Kubernetes memory resource units) |

### What VM Runtime on GDC adds over KubeVirt

| Area | Capability |
|---|---|
| Storage | A `StorageProfile` is generated for each `StorageClass` (configure `accessMode` and `volumeMode` in one place); `VirtualMachineDisk` creates blank disks or disks from images through the bundled Containerized Data Importer (CDI), including images from Cloud Storage secured with credentials; multiple disks per VM. |
| Networking | A `Network` object gives virtual-switch-like capabilities on the CNI-based stack: multiple Layer 2 interfaces, VLAN tags, external DHCP, IP and MAC address stickiness across restart / migration / recreation, and `NetworkPolicy` for Layer 4 traffic between VMs. |
| Observability | VM serial console logs stream to Cloud Logging (viewable in Logs Explorer with container logs); VM CPU, memory, disk and network metrics appear in the Google Cloud console. |
| Management | Command line, APIs and Google Cloud console; Config Sync and Policy Controller for GitOps and policies; `virtctl` extended for these capabilities. |
| GPU | Supported NVIDIA GPU cards can be enabled in VMs (see [gpu.md](./gpu.md)). |

## Notes

- Don't enable or disable VM Runtime on GDC by directly modifying the `VMRuntime` custom resource with `kubectl`: Google-managed lifecycle hooks overwrite those changes. Use the Google Cloud console or the Distributed Cloud Edge Container API.
- Source inconsistency: the `PATCH` host is `edgecontainer.googleapis.com`, while the source links the `projects.locations.clusters` method to `https://docs.cloud.google.com/cluster-director/docs/reference/rest/v1/projects.locations.clusters`. The `edgecontainer` v1 client generated into Google Cloud CLI 593.0.0 (`generated_clients/apis/edgecontainer/v1/`) has `edgecontainer.projects.locations.clusters.patch` at `v1/projects/{projectsId}/locations/{locationsId}/clusters/{clustersId}` with the query parameters `requestId` and `updateMask`, and the field `SystemAddonsConfig.vmServiceConfig.vmmEnabled`, matching the request above.
- Source inconsistency: the predefined `example-machinetype` writes `capacity: 4G`, while the `VirtualMachine` examples in [virtual-machines.md](./virtual-machines.md) write `Gi` quantities (`8Gi`, `4Gi`), and the source states the `MEMORY_SIZE` range as "between 1 Mi and 1 Ti". Kept as written.
- Disabling VM Runtime on GDC changes the cluster's system add-ons configuration; try it in a disposable cluster first.
- Corrected from the official docs: the two `VirtualMachine` examples have no `spec.osType`, which the `VirtualMachine` specification table (https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/virtual-machines, retrieved 2026-11-30) marks as Required with the supported values `Linux` and `Windows`; the examples add `osType: OS_TYPE`.
- The boot disk (`VM_BOOT_NAME-boot-dv` in the example) must already exist; see [virtual-machines-disks-images.md](./virtual-machines-disks-images.md). `L2_NETWORK_NAME` is the L2 network the `eth0` interface connects to.
- The source also shows the Console steps, a note that VM Runtime on GDC does not force you to modernize VM workloads (you can later migrate them to containers), and links to view console logs and to the verified guest operating systems.
- Deprecated: the Management row names Policy Controller as the source writes it, but "Policy Controller is deprecated as of November 12, 2026, and reaches end of support on December 31, 2027. In version 1.39 and later, Google Kubernetes Engine (GKE) clusters don't support Policy Controller." (https://docs.cloud.google.com/kubernetes-engine/docs/deprecations/policy-controller, retrieved 2026-11-16; see `gcp-gke`).
- Distance lines: the GKE side of Distributed Cloud connected clusters is covered by `gcp-gke`; the networking pages (networks, subnetworks, clusters) by `gcp-networking`.
- Source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/vm-runtime/compute-configurations (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/vm-runtime/overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/vm-runtime/enable-disable (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [virtual-machines.md](./virtual-machines.md)
- [virtual-machines-disks-images.md](./virtual-machines-disks-images.md)
- [gpu.md](./gpu.md)
