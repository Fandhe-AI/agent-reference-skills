# Register DGX Spark to Brev

Register a DGX Spark device to NVIDIA Brev so it appears as a registered node in the Brev web UI and CLI, ready to share access and accept workloads.

## Signature / Usage

Register from the Brev UI (**Compute** then **Connect a local device**): name the compute, create or enter an unexpired Read & Write Personal API key, and run the generated command on the DGX Spark (requires administrative privileges). Then enable SSH access:

```bash
export PATH="$HOME/.local/bin:$PATH"
brev enable-ssh --api-key "<your-api-key>"
brev grant-ssh --api-key "<your-api-key>"
```

Unregister from the CLI (run on the DGX Spark):

```bash
brev deregister --api-key "<your-api-key>"
```

## Notes

- Do not share the API key or the generated registration command. `--api-key` on the command line can be kept in shell history and is visible in the process list while the command runs; use a trusted single-user session
- Requires an active NVIDIA Brev account and sudo access on the DGX Spark
- Confirm that the device appears under **Compute** in the Brev UI with the name entered during registration
- Verify SSH access from the client computer: install the Brev CLI, run `brev login`, select the same org with `brev org set <org>`, and connect with `brev shell <name>`
- Cleanup: CLI (`brev deregister` on the DGX Spark) or UI. UI removal revokes access; still run `brev deregister` on the DGX Spark to complete local cleanup
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-brev/README.md (commit c2de3ce, 2026-12-18)

## Related

- [Connect Remotely to Your AI Compute](./connect-to-your-spark.md)
- [Tailscale](./tailscale.md)
