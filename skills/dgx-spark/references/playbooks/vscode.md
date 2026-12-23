# VS Code

Install VS Code directly on DGX Spark (ARM64) for local development, or use NVIDIA Sync to launch a local VS Code connected remotely over SSH.

## Signature / Usage

```bash
wget 'https://code.visualstudio.com/sha/download?build=stable&os=linux-deb-arm64' -O ~/vscode-arm64.deb
```

```bash
sudo apt install ~/vscode-arm64.deb
```

Or launch VS Code from the NVIDIA Sync dashboard on the client laptop.

## Notes

- Direct install requires admin privileges, internet access, ARM64 GUI support
- NVIDIA Sync approach requires VS Code pre-installed on the client laptop
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-vscode/README.md (commit c2de3ce, 2026-12-18)

## Related

- [Connect Remotely to Your AI Compute](./connect-to-your-spark.md)
- [Vibe Coding in VS Code](./vibe-coding.md)
