---
source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/virtual-machines
---

# Create and manage virtual machines on Distributed Cloud connected

How to install `virtctl`, create a `VirtualMachine` (from a bootable disk image or with `cloud-init` user data), and start, restart, stop, modify or delete VMs on Google Distributed Cloud connected clusters that run VM Runtime on Google Distributed Cloud (VM Runtime on GDC). You must be familiar with VM Runtime on GDC first; the supported guest operating systems are listed on its Verified guest operating systems page. Distributed Cloud connected clusters support virtual machine webhooks, which validate requests to the local Kubernetes API server and return detailed reasons for rejected requests.

## Signature / Usage

### Install the `virtctl` management tool

Install `virtctl` as a `kubectl` plugin:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing. The binary is installed in the user's own `${HOME}/.local/bin` (added to `PATH`, where `kubectl` finds plugins) instead of `/usr/local/bin` with `sudo mv`, `sudo ln -s` and `sudo chmod a+x`.

```bash
export VERSION=v1.3.1-anthos1.35-gke.39
gcloud storage cp "gs://anthos-baremetal-release/virtctl/${VERSION}/linux-amd64/virtctl" ./virtctl
mkdir -p "${HOME}/.local/bin"
mv ./virtctl "${HOME}/.local/bin/virtctl"
cd "${HOME}/.local/bin"
ln -s virtctl kubectl-virt
chmod u+x virtctl
cd -
export PATH="${HOME}/.local/bin:${PATH}"
```

Verify that the plugin is installed; the output lists `kubectl-virt`:

```bash
kubectl plugin list
```

### Create a virtual machine from a bootable disk image

Apply the manifest to the cluster. Create the disks first (see [virtual-machines-disks-images.md](./virtual-machines-disks-images.md)).

```yaml
apiVersion: vm.cluster.gke.io/v1
kind: VirtualMachine
metadata:
  name: my-virtual-machine
  namespace: NAMESPACE
spec:
  osType: Linux/Windows
  # guestEnvironment: {} # uncomment this line to disable guest environment
  priorityClassName: PRIORITY_CLASS
  compute:
    cpu:
      vcpus: 6
    memory:
      capacity: 8Gi
  interfaces:
    - name: eth0
      networkName: NETWORK_NAME
      ipAddresses:
        - IP_ADDRESS/PREFIX
  disks:
    - virtualMachineDiskName: DISK_NAME
      boot: true
    - virtualMachineDiskName: DISK_NAME
```

### Initialize a Linux VM with `cloud-init` user data

`cloud-init` user data for Linux VMs can be a plain-text string, a base64-encoded string, or a reference to a Kubernetes Secret. The source says the examples are generic and must be tested; apply the configuration to a test VM before production.

Adapted (not in the official docs): `metadata.namespace`, `spec.interfaces` and `spec.disks`, which the `VirtualMachine` specification table below marks as Required, are added with the placeholders of the bootable-disk example above, so the manifest can be applied on its own.

```yaml
apiVersion: vm.cluster.gke.io/v1
kind: VirtualMachine
metadata:
  name: VM_NAME
  namespace: NAMESPACE
spec:
  compute:
    cpu:
      vcpus: 2
    memory:
      capacity: 4Gi
  osType: Linux
  interfaces:
    - name: eth0
      networkName: NETWORK_NAME
  disks:
    - virtualMachineDiskName: DISK_NAME
      boot: true
  cloudInit:
    noCloud:
      userData: |
        #cloud-config
        runcmd:
          - echo "Hello World" > /tmp/hello.txt
```

Save the manifest as `vm-cloud-init.yaml` and apply it:

```bash
kubectl apply -f vm-cloud-init.yaml
```

If `cloud-init` fails, check `/var/log/cloud-init.log` and `/var/log/cloud-init-output.log` inside the VM.

## Options / Props

### `VirtualMachine` specification

| Field | Description | Required |
|---|---|---|
| `apiVersion` | Must be `vm.cluster.gke.io/v1`. | Required |
| `kind` | Must be `VirtualMachine`. | Required |
| `metadata.name` | A unique name for the virtual machine. | Required |
| `metadata.namespace` | The Kubernetes namespace where the VM runs. | Required |
| `spec.osType` | The guest operating system type. Supported values: `Linux` and `Windows`. | Required |
| `spec.guestEnvironment` | Configures the guest environment. If omitted, the guest environment is enabled by default. To disable, set to `{}`. | Optional |
| `spec.priorityClassName` | The priority class for the VM. Higher priority reduces the chance of eviction. | Optional |
| `spec.compute` | Configures the compute resources for the VM. | Required |
| `spec.compute.cpu.vcpus` | Number of vCPUs to allocate. Accepted values are 1 to 96. | Required |
| `spec.compute.memory.capacity` | Memory capacity, for example, `8Gi`. | Required |
| `spec.interfaces` | List of network interfaces for the VM. | Required |
| `spec.interfaces[].name` | Name of the interface, for example, `eth0`. | Required |
| `spec.interfaces[].networkName` | Name of the subnetwork to connect to, which maps to a `Network` resource in the cluster. | Required |
| `spec.interfaces[].ipAddresses` | Static IP addresses to assign to this interface. If the subnetwork does not have DHCP enabled, you must specify a static IP address. | Optional |
| `spec.disks` | List of disks to attach to the VM. | Required |
| `spec.disks[].virtualMachineDiskName` | Name of the `VirtualMachineDisk` resource. | Required |
| `spec.disks[].boot` | Set to `true` for the boot disk. Only one disk can be marked as bootable. | Optional |

### Start, restart and stop commands

| Action | Command |
|---|---|
| Start | `kubectl virt start vm VM_NAME -n NAMESPACE` |
| Restart | `kubectl virt restart vm VM_NAME -n NAMESPACE` |
| Stop | `kubectl virt stop vm VM_NAME -n NAMESPACE` |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Resource allocation is constrained by the hardware profile of the deployment (for example G1 or G2 hardware); a single VM cannot be larger than the physical Distributed Cloud connected machine it runs on.
- To modify a VM, delete it and re-create it with the updated configuration. Deleting a VM (Console: **DELETE** and confirm the VM name) is destructive; try it in a disposable project or cluster first.
- `osType: Linux/Windows` is a placeholder; set exactly one of `Linux` or `Windows`. `ipAddresses` is optional when the L2 network supports external DHCP. `kubectl get priorityclass` lists the supported priority classes; if `priorityClassName` is omitted the VM gets the default lowest priority value.
- Corrected from the official docs: the `cloud-init` example has no `metadata.namespace`, `spec.interfaces` or `spec.disks`, while the `VirtualMachine` specification table on the same source page marks all three as Required; the example above adds them (`NAMESPACE`, `NETWORK_NAME`, `DISK_NAME` as in the bootable-disk example). `DISK_NAME` is a boot disk you create first (see [virtual-machines-disks-images.md](./virtual-machines-disks-images.md)).
- Adapted from the official docs: the source installs `virtctl` with `sudo mv ./virtctl /usr/local/bin/virtctl`, `cd /usr/local/bin`, `sudo ln -s virtctl kubectl-virt` and `sudo chmod a+x virtctl`; the example above installs it without `sudo` in `${HOME}/.local/bin` and puts that directory on `PATH` for the current shell (add the `export PATH=...` line to your shell profile to keep it). The download is a binary copied from a Cloud Storage bucket; the source gives no checksum step.
- Networking: virtual networking, subnetworks and VLANs are configured as described on the Distributed Cloud connected networking pages, covered by `gcp-networking`. For a VM with a GPU, add the `gpu` section described in [gpu.md](./gpu.md).
- The source also shows the Console steps (**Create**, **Create with YAML**, start / stop, status tabs **Details** / **Events** / **YAML**, delete). Windows ISO installs and VM access are on [virtual-machines-windows-access.md](./virtual-machines-windows-access.md).
- Source: https://docs.cloud.google.com/distributed-cloud/connected/latest/docs/virtual-machines (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [virtual-machines-disks-images.md](./virtual-machines-disks-images.md)
- [virtual-machines-windows-access.md](./virtual-machines-windows-access.md)
- [compute-configurations.md](./compute-configurations.md)
- [gpu.md](./gpu.md)
