---
source: https://dev.meta.ai/docs/muse-code/permissions#run-without-guardrails
---

# Run without guardrails

For a run inside an already-isolated environment, you can lower or remove the guardrails.

## Signature / Usage

```bash
--yolo
--disable-approval
--disable-sandbox
```

## Options / Props

| Flag | Description |
|------|-------------|
| `--yolo` | Disable approval and the sandbox, and trust the workspace, for this run. Same posture as the Unrestricted profile |
| `--disable-approval` | Keep the sandbox, but skip approval prompts |
| `--disable-sandbox` | Keep approval, but skip the sandbox. This flag also removes workspace confinement from the file tools, so `write_file` and `edit_file` can write anywhere on the filesystem. It also forces the network to full egress and overrides `--sandbox-network` |

## Notes

- Use `--yolo` only where you already trust both the environment and the code, such as a disposable CI container. Never use it on a workstation with access to real credentials or infrastructure.
- `--yolo` removes both layers and trusts the workspace, so it loads the checkout's `AGENTS.md`, rules, and skills. On a pull-request or fork checkout, those files are attacker-controlled instructions.
- Source: https://dev.meta.ai/docs/muse-code/permissions (retrieved 2026-12-07)

## Related

- [Permission profiles](./permission-profiles.md)
- [Sandbox](./sandbox.md)
