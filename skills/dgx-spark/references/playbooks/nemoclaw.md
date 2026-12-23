# Run NemoClaw with a Local LLM

Install NemoClaw, NVIDIA's open-source OpenClaw reference stack, connecting OpenShell sandboxed agents to a managed local vLLM inference endpoint on DGX Spark.

## Signature / Usage

Verify the system first (expected: Ubuntu 24.04 or your platform's supported OS, a detected NVIDIA GPU, Docker 28.x+):

```bash
head -n 2 /etc/os-release
nvidia-smi
docker info --format '{{.ServerVersion}}'
```

Adapted (not in the official docs): the official command pipes the installer to a shell (`(umask g-w,o-w && curl -fsSL https://www.nvidia.com/nemoclaw.sh | bash)`); split into download, inspect, run, keeping the `umask`.

```bash
curl -fsSL https://www.nvidia.com/nemoclaw.sh -o nemoclaw.sh
less nemoclaw.sh
(umask g-w,o-w && bash nemoclaw.sh)
```

After onboarding, open the Web UI or the terminal UI:

```bash
nemoclaw my-assistant dashboard-url --quiet
```

```bash
nemoclaw my-assistant connect
```

```bash
openclaw tui
```

Update and stop:

```bash
nemoclaw update --check
```

```bash
nemoclaw update --yes
```

```bash
nemoclaw upgrade-sandboxes --check
```

```bash
nemoclaw tunnel stop
```

Uninstall (Warning: `--yes` skips the confirmation prompt; this removes all sandboxes, the OpenShell gateway, and their containers, images, and volumes):

```bash
nemoclaw uninstall --yes
```

Optional Telegram channel (Step 9):

```bash
nemoclaw <sandbox-name> channels add telegram
```

```bash
nemoclaw <sandbox-name> policy list
nemoclaw <sandbox-name> policy add telegram
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| Express Install choice 1 (default) | inference | managed vLLM with automatic serving-profile selection |
| Express Install choice 2 | inference | Qwen3.6 35B-A3B NVFP4 with the fixed catalog-backed vLLM profile |
| `NEMOCLAW_NO_EXPRESS=1` | env | skip the Express prompt (setting `NEMOCLAW_PROVIDER` also bypasses it) |
| Express defaults | settings | managed local vLLM, sandbox name `my-assistant`, Balanced policy |
| `--delete-models` | uninstall flag | also remove model weights pulled by NemoClaw |
| `--destroy-user-data` | uninstall flag | also remove preserved data under `~/.nemoclaw/` |
| `--keep-openshell` | uninstall flag | keep the `openshell` binary |

## Notes

- Requires up-to-date DGX OS with Docker 28.x+ (DGX Spark with 64 GB or 128 GB Unified Memory) and storage for the model, container images, and temporary downloads (large Express models can need hundreds of GB)
- The installer installs a maintained last known good (LKG) NemoClaw release, which can lag the newest tag, and requires Node.js 22.19.0 or later (installed or upgraded through nvm)
- The `umask g-w,o-w` subshell keeps new files free of group and world write bits; with `umask 0002`, DGX Spark can create group-writable directories that the installer rejects. A default ACL on a parent directory takes precedence (`getfacl -d -- <parent-directory>`)
- On a 128 GB DGX Spark, choice 1 served `nvidia/Qwen3.6-35B-A3B-NVFP4` in QA; check yours with `nemoclaw <sandbox-name> status`
- The Web UI port is auto-assigned (commonly 18789 or 18790); tunnel from a remote machine with `ssh -L <port>:127.0.0.1:<port> <your-user>@<your-host-ip>` and keep the tokenized URL private. A stale forward is restored with `nemoclaw my-assistant recover`
- `nemoclaw update` updates the host CLI only; it does not rebuild sandboxes
- Uninstall removes all sandboxes, the OpenShell gateway, related containers, images, volumes, and the CLI; Docker, Node.js, the vLLM image, and `~/.nemoclaw/` user data are preserved unless `--destroy-user-data` is passed
- Add web search later with `BRAVE_API_KEY=<your-brave-search-api-key> nemoclaw onboard --name <sandbox-name>`; NemoClaw recreates the sandbox
- Telegram is optional and uses long-polling (no public tunnel needed). A cloudflared tunnel exposes the Web UI publicly and is only for remote Web UI access
- Four isolation layers: filesystem, network, process, inference
- The playbook also has coding-agent setup, DGX Station, Windows (WSL), and multi-node steps, which are not reproduced here
- Duration: 30-60 minutes; Risk: Medium
- Adapted from the official docs: the install one-liner (curl | sh) was split into download, inspect, and run steps.
- Source: https://github.com/NVIDIA/dgx-spark-playbooks/blob/c2de3ce/nvidia/playbook-nemoclaw/README.md (commit c2de3ce, 2026-12-18)

## Related

- [Set Up Example NemoClaw Agents](./nemoclaw-applications.md)
- [OpenClaw](./openclaw.md)
- [OpenShell](./openshell.md)
