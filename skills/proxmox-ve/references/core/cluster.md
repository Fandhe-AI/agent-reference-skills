# Cluster Management

Proxmox VE cluster management uses `pvecm` with Corosync for group communication and `pmxcfs` (Proxmox Cluster File System) to distribute configuration across all nodes in real time.

## Signature / Usage

```bash
# Create a new cluster
pvecm create <cluster-name>

# Add a node to an existing cluster (run on the new node)
pvecm add <existing-node-IP>

# Show cluster status
pvecm status

# Remove a node (run from another cluster node)
pvecm delnode <nodename>
```

## Options / Props

### pvecm add

| Option | Description |
|--------|-------------|
| `<IP>` | IP address of an existing cluster node |
| `--ring0_addr` | Explicit address for ring 0 (Corosync link 0) |
| `--link1` | Address for a second Corosync link (redundancy) |

### Corosync requirements

| Parameter | Value |
|-----------|-------|
| UDP ports | 5405–5412 |
| TCP port | 22 (SSH tunnel) |
| Max latency | < 5 ms between nodes |
| Minimum nodes for HA quorum | 3 |

## Notes

- Each node receives one vote; quorum is lost when fewer than half the nodes are reachable, causing the cluster to enter read-only mode
- Dedicated physical NIC for cluster traffic is strongly recommended; Corosync is latency-sensitive despite low bandwidth usage
- Before removing a node: migrate all VMs/CTs away and remove any Ceph or replication jobs referencing it — these become irremovable otherwise
- Always power off a node before deletion to avoid cluster corruption
- `pmxcfs` transparently replicates `/etc/pve/` to all nodes in real time over a FUSE filesystem
- Cluster ID (since 9.3): every cluster has a random ID in the format of a guest `uid`, stored in `/etc/pve/cluster-id` (read-only; creating, changing or moving it fails with `Permission denied`) and returned by `/cluster/status` as `cluster-id` (needs `Sys.Audit` on `/`; also Datacenter -> Summary). `pvecm create` keeps the node's ID, joining adopts the cluster's, and a cloned installation shares the original's ID. To give a standalone node a new ID: `systemctl stop pve-cluster; pmxcfs -l; rm /etc/pve/cluster-id; killall pmxcfs; systemctl start pve-cluster`. Never remove it on a node that is still part of a cluster. When separating a node without reinstalling, also remove `/etc/pve/cluster-id` while pmxcfs runs in local mode.
- `next-id`: with `unique` only never-used VMIDs are suggested (recorded in `/etc/pve/virtual-guest/used-guest-ids`); with `enforce` the range is a hard limit for new guests. Example: `next-id: lower=10000,upper=20000,unique=1,enforce=1`. The list of used IDs stores consecutive VMIDs as one range; a warning is logged at 512 KiB and the smallest gaps are marked used above 768 KiB.
- `pvecm ca rotate` replaces the cluster CA and reissues node certificates.
- Source: https://pve.proxmox.com/pve-docs/chapter-pvecm.html#pvecm_cluster_id (pve-docs 9.3.1, git.proxmox.com pve-docs commit fd588bc, retrieved 2026-12-10)

## Related

- [ha.md](./ha.md)
- [storage.md](./storage.md)
