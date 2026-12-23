# Connect Two Sparks

Physically connect two DGX Spark systems with a QSFP cable and configure 200GbE direct-connect networking with passwordless SSH for distributed computing.

## Signature / Usage

After connecting the cable and configuring the network on each node (Steps 2 and 3 of the playbook), download the SSH discovery script and run it from one of the nodes:

Adapted (not in the official docs): the official URL (`nvidia/playbook-connect-two-sparks/assets/discover-sparks`) returns 404, so the path was changed and pinned to commit c2de3ce; an inspect step was added because the script distributes SSH keys.

```bash
## Example: download the script into the current directory
curl -fsSL -o discover-sparks https://raw.githubusercontent.com/NVIDIA/dgx-spark-playbooks/c2de3cef48dad40df22556dec43e08798bcd731e/nvidia/connect-two-sparks/assets/discover-sparks
less discover-sparks
chmod +x discover-sparks

bash ./discover-sparks
```

## Notes

- Requires 2 DGX Spark systems, 1 QSFP cable, sudo access, identical usernames on both nodes
- Supports automatic link-local addressing (single cable) or manual netplan IP assignment
- Includes rollback instructions to revert network changes
- Duration: ~1 hour; Risk: Medium
- Recommended for DGX Spark: NVIDIA Sync Cluster Assistant configures and validates the cluster network. If it reports success, skip the manual network and SSH steps in this playbook and continue to your workload playbook.
- Optional `avahi-utils` (provides `avahi-browse`) is needed for automatic SSH discovery (Instructions Step 4 Option 1).
- Adapted from the official docs: the download URL was changed to `nvidia/connect-two-sparks/assets/discover-sparks` at commit c2de3ce (the `playbook-connect-two-sparks` directory has no `assets/` at commit c2de3ce), and a `less` inspect step was added between download and run.
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-connect-two-sparks/README.md (commit c2de3ce, 2026-12-18)

## Related

- [Connect Multiple DGX Sparks for Distributed Workloads](./connect-multiple-sparks.md)
- [Spark Stacking (ConnectX-7 Networking)](../system-config/spark-stacking.md)
- [Connect Three Sparks](./connect-three-sparks.md)
- [NCCL for Two Sparks](./nccl.md)
- [vLLM for Inference](./vllm.md)
