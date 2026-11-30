---
source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/virtual-machines
---

# Install Windows from an ISO and access virtual machines

How to boot a Windows VM from an ISO optical disc image on Google Distributed Cloud connected with VM Runtime on Google Distributed Cloud (VM Runtime on GDC), and how to reach VMs directly (L2 network), with SSH for Linux (guest environment access request), and with VNC or RDP for Windows. Creating and managing VMs is on [virtual-machines.md](./virtual-machines.md).

## Signature / Usage

### Create the manifests for a Windows ISO install

Images for VM disks are imported from a Distributed Cloud connected image bucket. Download the Windows installation ISO and the KubeVirt `virtio` drivers ISO and upload both to the bucket first. Replace `BUCKET_PROJECT_ID` and `KUBERNETES_SERVICEACCOUNT` (the ServiceAccount allowed to read from the bucket). The PVC `size` must always be greater than or equal to the ISO's exact virtual size.

Windows ISO disk:

```yaml
apiVersion: vm.cluster.gke.io/v1
kind: VirtualMachineDisk
metadata:
  name: windows-iso
spec:
  size: 10Gi
  storageClassName: robin-block-immediate
  diskType: cdrom
  source:
    gcs:
      url: gs://BUCKET_PROJECT_ID-vm-images/windows.iso
      serviceAccount: KUBERNETES_SERVICEACCOUNT
```

VirtIO drivers disk:

```yaml
apiVersion: vm.cluster.gke.io/v1
kind: VirtualMachineDisk
metadata:
  name: virtio-driver
spec:
  size: 1Gi
  storageClassName: robin-block-immediate
  diskType: cdrom
  source:
    gcs:
      url: gs://BUCKET_PROJECT_ID-vm-images/virtio-win.iso
      serviceAccount: KUBERNETES_SERVICEACCOUNT
```

Empty boot disk:

```yaml
apiVersion: vm.cluster.gke.io/v1
kind: VirtualMachineDisk
metadata:
  name: windows-vm-boot-dv
spec:
  size: 40Gi
  storageClassName: robin-block-immediate
```

Create the disks:

```bash
kubectl apply -f windows-iso.yaml
kubectl apply -f virtio-driver.yaml
kubectl apply -f windows-vm-boot-dv.yaml
```

The Windows VM references the three disks and boots from the ISO to start the installation:

```yaml
apiVersion: vm.cluster.gke.io/v1
kind: VirtualMachine
metadata:
  labels:
    kubevirt.io/vm: windows-vm
  name: windows-vm
spec:
  osType: Windows
  disks:
    - virtualMachineDiskName: windows-vm-boot-dv
      boot: true
    - virtualMachineDiskName: windows-iso
    - virtualMachineDiskName: virtio-driver
  compute:
    cpu:
      vcpus: 2
    memory:
      capacity: 4Gi
  interfaces:
    - name: eth0
      networkName: NETWORK_NAME
      default: true
      ipAddresses:
        - IP_ADDRESS/PREFIX
```

```bash
kubectl apply -f windows-vm.yaml
```

Connect with VNC to complete the installation (choose **Custom install**, then load the `virtio` storage and network drivers from the `virtio-driver` disk):

```bash
virtctl vnc windows-vm
```

Or, if `virtctl` is installed as a `kubectl` plugin:

```bash
kubectl virt vnc windows-vm
```

### Obtain access credentials for Linux VMs

Enable the Linux guest environment access management for the VM. The block below is a fragment of the VM's manifest: add `spec.guestEnvironment.accessManagement` to an existing `VirtualMachine` (with its `apiVersion`, `compute`, `interfaces` and `disks`) rather than applying it on its own.

Adapted (not in the official docs): the `//` comment after `guestEnvironment:` was changed to `#`; the source writes `guestEnvironment: // enabled by default; disable with guestEnvironment: {}`, which YAML reads as a text value with a nested mapping under it.

```yaml
kind: VirtualMachine
metadata:
 name: my-virtual-machine
 namespace: my-vm-namespace
spec:
 osType: Linux
 guestEnvironment: # enabled by default; disable with guestEnvironment: {}
   accessManagement:
    enable: true
```

Generate an SSH key pair (the source then uses the `id_rsa.pub` contents as `RSA_KEY`):

```bash
ssh-keygen -t rsa
```

Create a `VirtualMachineAccessRequest`:

```yaml
apiVersion: vm.cluster.gke.io/v1alpha1
kind: VirtualMachineAccessRequest
metadata:
 name: RESOURCE_NAME
 namespace: NAMESPACE
spec:
  vm: VM_NAME
  user: USER_NAME
  ssh:
    key: RSA_KEY
    ttl: 2h
```

Check the request status; when it returns `Configured`, connect:

```bash
kubectl get vmar
```

```bash
ssh USERNAME@VM_IP_ADDRESS -i PATH_TO_KEY
```

### Use RDP to access a Windows VM

Enable RDP in the Windows guest OS first. If it is not enabled, open a VNC console (requires a VNC viewer client such as Remote Viewer or VNC Viewer on your workstation):

```bash
kubectl virt vnc VM_NAME -n NAMESPACE
```

Get the VM IP address, note the address that belongs to your routed subnetwork, and connect with an RDP client to port `3389`:

```bash
kubectl get vmi VM_NAME -n NAMESPACE -o jsonpath='{.status.interfaces[*].ipAddress}'
```

## Options / Props

### Network requirements for direct access (without a `LoadBalancer` service)

| Step | What to do |
|---|---|
| Configure subnetwork (VLAN) | Create a subnetwork with a specific VLAN ID using the Distributed Cloud Edge Network API (`gcloud` or the API). Distributed Cloud connected syncs it to the cluster automatically; no manual Kubernetes network resources. |
| Configure your local network | The network administrator allows the VLAN ID on the switch ports (VLAN trunking) and enables routing between the local network and the subnetwork. With BGP on the Distributed Cloud connected routers, routes are advertised automatically after the subnetwork is created; otherwise configure static routes for the subnetwork CIDR to the nodes. |
| Configure VM interface | Name the network in `spec.interfaces` of the `VirtualMachine`. |

### `VirtualMachineAccessRequest` placeholders

| Placeholder | Meaning |
|---|---|
| `RESOURCE_NAME` | A descriptive name for the access request resource. |
| `NAMESPACE` | The target namespace. |
| `VM_NAME` | The name of the target virtual machine. |
| `USER_NAME` | The user to whom access is granted. |
| `RSA_KEY` | The contents of the `id_rsa.pub` file. |

## Notes

- Copy the drivers ISO from a verified source: the source recommends keeping a verified copy of the `virtio` drivers ISO in an internal repository or prestaged in Cloud Storage for repeatable builds.
- The Windows VM is attached to an L2 network and is directly reachable from outside the cluster by its assigned IP address (the source uses `10.223.237.10` as an example) on port 3389. The source says to ensure that the L2 internal IP address is reachable from your client machine through your corporate firewall and routing rules; RDP exposure outside the cluster is therefore controlled by those rules.
- `PATH_TO_KEY` in the SSH command is the path to the private key that corresponds to the generated public key; the access request carries only the public key.
- Corrected from the official docs: the guest environment block is quoted as `guestEnvironment: // enabled by default; disable with guestEnvironment: {}`. The block has no `apiVersion`, `spec.compute`, `spec.interfaces` or `spec.disks`, as in the source; it shows only the fields to add to an existing VM manifest.
- `VirtualMachineAccessRequest` uses `apiVersion: vm.cluster.gke.io/v1alpha1` in the source.
- The source also shows the Console steps for VMs. Subnetwork creation and the Edge Network API are covered by `gcp-networking`.
- Source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/virtual-machines (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [virtual-machines.md](./virtual-machines.md)
- [virtual-machines-disks-images.md](./virtual-machines-disks-images.md)
- [gpu.md](./gpu.md)
