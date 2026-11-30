---
source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/gpu
---

# Manage GPU workloads on Distributed Cloud connected

How to split the GPUs of a Google Distributed Cloud connected node between container workloads and virtual machines, and how to request GPUs from a Pod or a `VirtualMachine`. You need a Distributed Cloud connected hardware configuration that contains GPUs. All GPU resources are initially allocated to containers; the GPU driver for containerized workloads is included, and within each container the GPU libraries are mounted at `/opt/nvidia`. To give GPUs to VMs you allocate them to VMs, which bypasses the built-in driver and passes the GPUs directly through.

## Signature / Usage

### Allocate GPU resources

Edit the `GPUAllocation` custom resource of a node (`NODE_NAME` is the target node):

```bash
kubectl edit gpuallocation NODE_NAME --namespace vm-system
```

Factory default: all GPUs are allocated to containers (`pod`), none to VMs (`vm`):

```text
...
spec:
  pod:   2  # Number of GPUs allocated for container workloads
  vm:    0  # Number of GPUs allocated for VM workloads
```

Two GPUs reallocated from containers to VMs:

```text
...
spec:
  pod:   0  # Number of GPUs allocated for container workloads
  vm:    2  # Number of GPUs allocated for VM workloads
```

Apply the modified resource and wait for its status to change to `AllocationFulfilled`. Check the allocation:

```bash
kubectl describe gpuallocations NODE_NAME --namespace vm-system
```

Output:

```text
Name:         mynode1
...
spec:
  node:  mynode1
  pod:   2  # Number of GPUs allocated for container workloads
  vm:    0  # Number of GPUs allocated for VM workloads
Status:
  Allocated:  true
  Conditions:
    Last Transition Time:  2022-09-23T03:14:10Z
    Message:
    Observed Generation:   1
    Reason:                AllocationFulfilled
    Status:                True
    Type:                  AllocationStatus
    Last Transition Time:  2022-09-23T03:14:16Z
    Message:
    Observed Generation:   1
    Reason:                DeviceStateUpdated
    Status:                True
    Type:                  DeviceStateUpdated
  Consumption:
    pod:         0/2   # Number of GPUs currently consumed by container workloads
    vm:          0/0   # Number of GPUs currently consumed by VM workloads
  Device Model:  NVIDIA L4
Events:          <none>
```

### Configure a container to use GPU resources

Adapted (not in the official docs): the `GPU_MODEL` lines were indented under `requests:` and `limits:`; the source writes them at the same level as those keys, so they would not be resource entries.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: my-gpu-pod
spec:
  containers:
  - name: my-gpu-container
    image: CUDA_TOOLKIT_IMAGE
    command: ["/bin/bash", "-c", "--"]
    args: ["while true; do sleep 600; done;"]
    env:
    resources:
      requests:
        GPU_MODEL: 2
      limits:
        GPU_MODEL: 2
  nodeSelector:
    kubernetes.io/hostname: NODE_NAME
```

### Configure a virtual machine to use GPU resources

Add a `gpu` section to the `VirtualMachine` specification and apply it:

```text
apiVersion: vm.cluster.gke.io/v1
kind: VirtualMachine
...
spec:
  ...
  gpu:
    model: GPU_MODEL
    quantity: 2
```

## Options / Props

| Item | Value |
|---|---|
| GPU present on a node | The node has the label `vm.cluster.gke.io.gpu=true`; without it no GPUs are installed on the physical machine. |
| `GPUAllocation` namespace | `vm-system` |
| `pod` / `vm` fields | GPUs for containers / for VMs; raise one and lower the other by the same amount. The total must not exceed the GPUs installed on the physical machine, or the node rejects the allocation. |
| Allocation status | `AllocationFulfilled` |
| `GPU_MODEL` | Only supported value as of this release: `nvidia.com/gpu-pod-NVIDIA_L4` (NVIDIA L4 GPU). |
| `CUDA_TOOLKIT_IMAGE` | Full path and name of the NVIDIA CUDA toolkit image; its CUDA version must match the NVIDIA driver version on the cluster (see the Distributed Cloud release notes and NVIDIA CUDA Compatibility). |

## Notes

- Corrected from the official docs: the container block is quoted as `requests:` followed by `GPU_MODEL: 2` and `limits:` followed by `GPU_MODEL: 2` at the same indentation.
- For VMs, install a compatible GPU driver manually in each VM's guest operating system, and secure all licensing required for specialized GPU drivers. The VM `gpu` block is a fragment with `...` elisions as in the source, so it is shown as `text`.
- Create the VM first (see [virtual-machines.md](./virtual-machines.md)), then add the `gpu` section.
- Distance lines: CUDA programming itself (toolkit, PTX, CUTLASS) is covered by `nvidia-cuda`; GKE node pools by `gcp-gke`; hardware ordering is on the sibling category of this skill.
- Source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/gpu (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [virtual-machines.md](./virtual-machines.md)
- [compute-configurations.md](./compute-configurations.md)
