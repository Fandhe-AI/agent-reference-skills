# Connect Multiple DGX Spark through a Switch

Connect four or more DGX Spark systems via a QSFP switch for 200Gbps inter-node communication and passwordless SSH cluster setup.

## Signature / Usage

After configuring the network on each node (`sudo netplan apply`), download the SSH discovery script and run it from one node:

Adapted (not in the official docs): an inspect step was added because the script distributes SSH keys, and `curl -O` was changed to `curl -fsSLO` so that an HTTP error is not saved as the script. The URL is pinned to commit c2de3ce instead of `main`.

```bash
curl -fsSLO https://raw.githubusercontent.com/NVIDIA/dgx-spark-playbooks/c2de3cef48dad40df22556dec43e08798bcd731e/nvidia/connect-two-sparks/assets/discover-sparks
less discover-sparks
bash ./discover-sparks
```

## Notes

- Requires 4+ DGX Spark systems, a QSFP switch with min 4 QSFP56-DD (200Gbps) ports, matching usernames, sudo access
- Network interfaces configurable via DHCP, link-local, or manual netplan
- Verify with NCCL tests after setup
- Duration: 2 hours; Risk: Medium
- Recommended for two to four DGX Spark systems: NVIDIA Sync Cluster Assistant configures and validates the switch-connected cluster. If it reports success, skip the manual network and SSH steps. For more than four systems, use the manual setup.
- Adapted from the official docs: `curl -O` was changed to `curl -fsSLO`, and a `less` inspect step was added between downloading `discover-sparks` and running it. The URL was pinned to commit c2de3ce instead of the mutable `main` branch.
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-multi-sparks-through-switch/README.md (commit c2de3ce, 2026-12-18)

## Related

- [Connect Multiple DGX Sparks for Distributed Workloads](./connect-multiple-sparks.md)
- [Connect Three Sparks](./connect-three-sparks.md)
- [NCCL for Two Sparks](./nccl.md)
- [vLLM for Inference](./vllm.md)
