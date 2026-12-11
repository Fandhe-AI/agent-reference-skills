# Networking & SDN

Proxmox VE uses the Linux network stack configured via `/etc/network/interfaces`. The Software-Defined Networking (SDN) layer adds virtual zones and VNets for fine-grained multi-node guest network control.

## Signature / Usage

```bash
# Apply network config live (requires ifupdown2)
ifreload -a

# Example /etc/network/interfaces — bridge with VLAN
auto vmbr0
iface vmbr0 inet static
    address 192.168.1.10/24
    gateway 192.168.1.1
    bridge-ports eno1
    bridge-stp off
    bridge-fd 0
    bridge-vlan-aware yes

# Example bond configuration
auto bond0
iface bond0 inet manual
    bond-slaves eno1 eno2
    bond-mode active-backup
    bond-miimon 100
```

## Options / Props

### Traditional networking

| Interface type | Naming | Description |
|---------------|--------|-------------|
| Physical | `eno1`, `enp3s0` | Physical NIC (systemd naming) |
| Bridge | `vmbrX` (0–4094) | Virtual switch for guests |
| Bond | `bondN` | NIC teaming / aggregation |
| VLAN | `eno1.50` | Tagged VLAN sub-interface |

#### Network device naming

Device names can change with a new version of the systemd naming scheme, and even with a pinned scheme version they can still change due to kernel or driver updates.

- Pin a naming scheme version by adding `net.naming-scheme=<version>` to the kernel command line (e.g. `net.naming-scheme=v252`, the latest scheme version for a fresh Proxmox VE 8.0 installation); a reboot is required. Versions are listed in systemd.net-naming-scheme(7).
- Override a device name with a `.link` file. The `pve-network-interface-pinning` tool generates them and replaces the old name in `/etc/network/interfaces`, `/etc/pve/nodes/<nodename>/host.fw`, `/etc/pve/sdn/controllers.cfg` and `/etc/pve/sdn/fabrics.cfg`. Link files go to `/usr/local/lib/systemd/network`; config files are written alongside with a `.new` suffix (inspect with `diff -y /etc/network/interfaces /etc/network/interfaces.new`; to revert before reboot, delete the `.new` files and the generated link files). `/etc/pve/firewall/cluster.fw` is not updated automatically. A reboot applies the change.

```bash
pve-network-interface-pinning generate                       # all unpinned NICs, default prefix nic -> nic1, nic2, ...
pve-network-interface-pinning generate --prefix myprefix
pve-network-interface-pinning generate --interface enp1s0
pve-network-interface-pinning generate --interface enp1s0 --target-name if42
```

- Manual link files: `/etc/systemd/network/<n>-<id>.link` with `n` a priority smaller than 99 (see systemd.link(5)).

### SDN zone types

| Zone type | Description |
|-----------|-------------|
| `simple` | Isolated bridge, local VMs on a single node |
| `vlan` | VLAN tagging on an existing bridge, multi-node |
| `qinq` | Stacked VLAN (802.1ad) for additional isolation |
| `vxlan` | Layer 2 over UDP tunnel across nodes |
| `evpn` | Routable Layer 3 with BGP/FRRouting |

### SDN VNet options

| Option | Description |
|--------|-------------|
| ID | Up to 8 characters |
| Zone | Associated zone |
| Tag | Unique VLAN/VXLAN ID |
| VLAN Aware | Allow guest-level VLAN tagging |
| Isolate Ports | Restrict guest-to-guest traffic on same bridge |

### SDN subnet options

| Option | Description |
|--------|-------------|
| CIDR | IP range (e.g. `10.0.1.0/24`) |
| Gateway | Default gateway for Layer 3 zones |
| SNAT | Enable Source NAT for external connectivity |
| IPAM | Auto-assign IPs from pool |
| DNS | Register subnet in DNS |

### SDN Fabrics (PVE 9+)

Fabrics automate underlay routing between cluster nodes, configuring routing protocols on physical interfaces to build a routed underlay for a full-mesh Ceph network or as the foundation for VXLAN/EVPN overlays. VXLAN/EVPN zones can reference a fabric as their underlay, deriving VTEP IPs from fabric router-IDs.

| Protocol | Description |
|----------|-------------|
| OpenFabric | IS-IS-based, IPv4/IPv6, optimized for spine-leaf topologies; recommended for simple setups |
| OSPF | OSPFv2 (IPv4 only), widely-used link-state routing |
| WireGuard | Encrypted VPN transport for secure inter-node fabric links |

Configuration: select a protocol, define router-IDs (loopback addresses), assign per-node peering interfaces, set optional parameters (hello intervals, listen ports), and optionally apply route filters via prefix lists. FRR implementations are used, so `frr` and `frr-pythontools` must be installed.

## Notes

- Network changes are staged in `/etc/network/interfaces.new`; apply with "Apply Configuration" in the web UI or `ifreload -a` (requires `ifupdown2`)
- SDN core packages are installed by default in PVE 8.1+; advanced features require `dnsmasq` (DHCP), `frr` (BGP/EVPN/Fabrics), and `ifupdown2`
- Use a dedicated physical NIC for Corosync cluster traffic separate from VM traffic
- VNets become standard Linux bridges on each node after SDN configuration is applied
- Fabrics are a PVE 9 addition; they configure the underlay only, separate from zone/VNet definitions
- Simple zones can have a dedicated VRF (advanced zone setting; for example `vrf_myzone`): uplinks are host interfaces placed in the VRF with `vrf <name>` and `ip-forward on` (or Node -> System -> Network VRF / IPv4 Forwarding), static routes are available in the zone's Static Routes tab (needs FRR; `Sys.Modify` on affected nodes), DHCP runs in the VRF (set the subnet "DHCP DNS Resolver" if guests need another resolver), SNAT applies to uplinks configured in `/etc/network/interfaces`, and each such zone gets a connection tracking zone (`ct-zone`, 16384-32767 reserved; needs `proxmox-firewall`). Use the nftables-based firewall to keep zones apart.
- OSPF and BGP fabrics can route in the VRF of such a simple zone ("VRF Zone", fixed at creation, all fabric nodes must be in the zone); WireGuard fabrics cannot. Fabrics in a VRF need `rp_filter = 0` for `all` and each fabric interface (for example `/etc/sysctl.d/zz-rp-filter.conf`). OSPF fabrics in the same VRF share redistributions. WireGuard fabric interfaces gained an MTU (minimum 1280; 80 bytes below the underlay MTU) and status reporting.
- VLANs: besides a VLAN-aware bridge with `tag=<n>` on the guest NIC, an SDN VLAN zone with one VNet per tag is described; on a VLAN-aware bridge a VNet uses `vmbr0.<tag>` as bridge port, so put a host address for that tag on the VNet, not on `vmbr0.<tag>`. Do not put a management IP on a bridge-port VLAN interface such as `nic0.5` of a non-VLAN-aware bridge (it stops working when a guest starts on that VLAN). Troubleshooting: `bridge -compressvlans vlan show`, `bridge fdb show`; for NICs with limited VLAN filter offloading reduce the tag range or `post-up ethtool -K nic0 rx-vlan-filter off`.
- The installer can pin interface names, set up a `bond0` management bond and tag the management network with a VLAN (bridge then VLAN-aware, address on `vmbr0.<tag>`); the default bridge uses the management interface chosen during installation.
- Source: https://pve.proxmox.com/pve-docs/chapter-pvesdn.html#pvesdn_zone_plugin_simple_vrf (pve-docs 9.3.1, git.proxmox.com pve-docs commit fd588bc, retrieved 2026-12-10)

## Related

- [cluster.md](./cluster.md)
- [vm-qemu.md](./vm-qemu.md)
- [container-lxc.md](./container-lxc.md)
- [firewall.md](./firewall.md)
