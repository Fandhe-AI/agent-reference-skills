# Storage: NVMe over Fabrics

Storage pool type `nvmeof` (new in Proxmox VE 9.3 docs): a node accesses the namespaces of an NVMe subsystem on a storage array over TCP. Namespaces are the NVMe counterpart of LUNs; use one as the base volume of shared LVM, or use namespaces directly as disk images. The kernel's native NVMe multipath combines the paths; `multipath-tools` is not involved.

## Signature / Usage

```bash
pvesm scan nvmeof <portal>
pvesm add nvmeof <nvmeof-storage> --subsysnqn <nqn> --portals <portals> \
    --content none
pvesm list <nvmeof-storage>
pvesm add lvm <storage> --vgname <vg> --base <volume-id> --shared 1
```

Use the complete volume ID from the listing, `<nvmeof-storage>:nvme-<wwid>`.

## Options / Props

| Property | Description |
|----------|-------------|
| `subsysnqn` | NQN of the NVMe subsystem; cannot be changed later; only one storage can use a subsystem |
| `portals` | Comma-separated TCP portals, one per path: IPv4 or bracketed IPv6 address with optional port (default 4420); host names are not accepted |
| `fast-io-fail-tmo` | Seconds a path may reconnect before I/O fails (default 120); `-1` makes I/O wait until a path returns; applies to newly connected controllers only |
| `content`, `nodes`, `disable` | Common storage properties |

Example (`/etc/pve/storage.cfg`):

```
nvmeof: fabric
     subsysnqn nqn.2010-06.com.example:array1
     portals 192.0.2.10,192.0.2.11
     content none
```

Storage features: content `images` / `none`, format `raw`, shared yes, snapshots no, clones no.

## Notes

- Prerequisites: upgrade all nodes to `pve-manager` 9.2.38 or newer before adding the first such storage (a node without support removes these storages from the cluster-wide config when it writes it; adding the first one is refused while a node is offline or older). Install `nvme-cli` on every node; nodes cloned from one image share `/etc/nvme/hostnqn` and `/etc/nvme/hostid` and need new ones (`nvme gen-hostnqn > /etc/nvme/hostnqn`, `uuidgen > /etc/nvme/hostid`).
- Allow each node's host NQN on the array; present the same namespace to all intended nodes. Use a storage network only trusted hosts can reach: connections use neither authentication nor TLS. Keep kernel native multipath enabled (`nvme_core.multipath=Y`, default).
- Guided setup: Datacenter -> Storage -> Add -> Shared LVM on NVMe over Fabrics (also Datacenter -> SAN -> Add Shared LVM). Discovery asks a portal without port at 8009, then 4420. Datacenter -> Storage -> Add -> NVMe over Fabrics adds only the NVMe-oF storage; "Use namespaces directly" and an LVM storage on it are mutually exclusive.
- Proxmox VE does not create or delete namespaces; a volume is named `nvme-<wwid>`.
- Checking paths: Datacenter -> SAN and Node -> SAN list namespaces (Multipath shown as Native); State counts usable paths, for example `1/2`. Node -> SAN -> NVMe over Fabrics lists controllers (Connected / Reconnecting). Removing a portal or disabling the storage does not disconnect: use Disconnect there or `pvesh delete /nodes/<node>/san/nvmeof/controller/<controller>` (refused if a namespace in use would lose its last usable path).
- Limits: TCP transport only, no authentication or TLS; namespaces attached over TCP/RDMA are left out of Node -> Disks lists; NVMe/FC namespaces need no storage of this type (create the VG under Node -> Disks -> LVM).
- Distinct from iSCSI/FC multipath ([storage-multipath.md](./storage-multipath.md)) and from Ceph RBD.
- Source: https://pve.proxmox.com/pve-docs/chapter-pvesm.html#storage_nvmeof (pve-docs 9.3.1, git.proxmox.com pve-docs commit fd588bc, retrieved 2026-12-10)

## Related

- [storage.md](./storage.md)
- [storage-multipath.md](./storage-multipath.md)
