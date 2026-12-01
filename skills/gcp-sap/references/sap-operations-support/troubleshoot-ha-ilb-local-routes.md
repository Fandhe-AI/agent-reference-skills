---
source: https://docs.cloud.google.com/sap/docs/troubleshooting/troubleshooting-sap-ha
---

# Troubleshoot HA: communication failure between VMs due to local routes for virtual IPs

Network traffic from one backend VM to another fails because of local network routes for virtual IPs (VIPs).

## Signature / Usage

### Issue

When VMs are part of an internal passthrough Network Load Balancer, backend network communication to the ILB VIP routes as local and is handled by the loopback device. A backend VM then cannot use the ILB VIP to reach services on other backend VMs of the same ILB; for example, communication between ASCS and ERS in an SAP NetWeaver HA cluster configured as a load balancer backend fails. A `telnet` test results in `Connection Refused`:

```text
[root@test-server-ha ~]# telnet IP_ADDRESS_OF_ILB PORT_NUMBER
Trying IP_ADDRESS_OF_ILB...
telnet: connect to address IP_ADDRESS_OF_ILB: Connection refused
```

### Diagnosis

Prerequisite: the impacted VMs are members of an unmanaged instance group configured as a load balancer backend. Although the VIP is configured on a standard interface such as `eth0` and appears in the local routing table, the kernel routes packets for this local VIP through the loopback interface `lo`, so the packet never leaves the VM. Direct communication between backend VMs using their individual IPs works.

In the local routing table (`ip route show table local`) the ILB VIP appears as `local IP_ADDRESS_OF_ILB dev eth0 proto 66 kernel scope host src IP_ADDRESS_OF_ILB`. Run `ip route get IP_ADDRESS_OF_ILB`:

```bash
ip route get IP_ADDRESS_OF_ILB
```

The output shows the loopback interface `lo`:

```text
[root@test-server-ha ~]# ip route get IP_ADDRESS_OF_ILB
local IP_ADDRESS_OF_ILB dev lo src IP_ADDRESS_OF_ILB uid 0
cache <local>
```

### Solution

Modify the configuration of the google-guest-agent, which is included in the Linux guest environment (https://docs.cloud.google.com/compute/docs/images/guest-environment) for all Linux public images from Google Cloud. Perform these steps on each VM that is part of the cluster:

1. Stop the agent:

   ```bash
   sudo service google-guest-agent stop
   ```
2. Open or create the file `/etc/default/instance_configs.cfg` for editing:

   ```bash
   sudo vi /etc/default/instance_configs.cfg
   ```
3. Specify these configuration properties (create the sections if they do not exist); make sure both `target_instance_ips` and `ip_forwarding` are set to false:

   ```text
   [IpForwarding]
   ethernet_proto_id = 66
   ip_aliases = true
   target_instance_ips = false

   [NetworkInterfaces]
   dhclient_script = /sbin/google-dhclient-script
   dhcp_command =
   ip_forwarding = false
   setup = true
   ```
4. Start the guest agent service:

   ```bash
   sudo service google-guest-agent start
   ```

To apply the changes, either restart the VM or delete the local route as follows.

1. Delete the local route that sends traffic back:

   Adapted (not in the official docs): the source deletes every `proto 66` route in one command (`sudo ip route del table local $(ip route show table local | grep "proto 66" | awk '{print $2}') dev eth0`), which passes several addresses to one `ip route del` when the node has more than one VIP; the routes are listed first and each VIP route is deleted by its address.

   ```bash
   ip route show table local | grep "proto 66"
   sudo ip route del table local IP_ADDRESS_OF_ILB dev eth0
   ```

   Run the delete command once for each VIP that the first command lists (`IP_ADDRESS_OF_ILB` is the second field of the line).
2. As root (for example after `sudo -i`; the source shows these two commands without `sudo`), restart the google guest agent. For guest agent version `20250901.00` or later:

   ```bash
   ggactl_plugin coreplugin restart
   ```

   For earlier guest agent versions:

   Adapted (not in the official docs): the `systemctl` verb is placed before the unit name (the source writes `systemctl google-guest-agent restart`).

   ```bash
   systemctl restart google-guest-agent
   ```

The change is non-disruptive: restarting `google-guest-agent` re-creates a network route that makes traffic to the VIP use `eth0` instead of the loopback device.

### Verify the change

```bash
ip route get IP_ADDRESS_OF_ILB
```

The output must show a network interface such as `eth0`, not the loopback interface `lo`:

```text
[root@test-server-ha ~]# ip route get IP_ADDRESS_OF_ILB
IP_ADDRESS_OF_ILB via IP_ADDRESS_OF_ILB dev eth0 src IP_ADDRESS_OF_ILB uid 0
cache
```

Then attempt the `telnet` test again; the connection succeeds (`Connected to IP_ADDRESS_OF_ILB.`).

## Notes

- Source: https://docs.cloud.google.com/sap/docs/troubleshooting/troubleshooting-sap-ha (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- These commands run as root on the nodes of a production SAP HA cluster (guest agent stop and restart, deleting a local route); test them in a non-production cluster first.
- Corrected from the official docs: the source writes `systemctl google-guest-agent restart` for guest agent versions earlier than `20250901.00`; the guest agent page gives "systemctl restart google-guest-agent" for previous guest agent versions and "ggactl_plugin coreplugin restart" for version `20250901.00` or later (https://docs.cloud.google.com/compute/docs/images/manage-guest-agent, retrieved 2026-12-01).
- Left out: the full `ip route show table local` output (a seven-line block) and the successful `telnet` output block; both are summarized in the text above. The remaining `ip route` and `telnet` outputs are shown as `text`; the `cache <local>` line keeps its angle brackets because it is output.
- Load balancer backends and the internal passthrough Network Load Balancer belong to the `gcp-load-balancing` skill; the guest environment belongs to `gcp-compute`.
- Adapted from the official docs: the source's `ip route del table local $(... | awk '{print $2}') dev eth0` expands every `proto 66` route into one unquoted command, which fails when a node has several VIPs (for example ASCS and ERS); the page lists the routes and deletes each VIP route by its address.

## Related

- [troubleshoot-ha-node-restart.md](./troubleshoot-ha-node-restart.md)
- [troubleshoot-ha-node-affinity.md](./troubleshoot-ha-node-affinity.md)
