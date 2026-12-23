---
source: https://docs.expo.dev/eas/simulators/how-to/verify-a-change-with-an-agent/
---

# Verify a change with a coding agent

Give Claude Code, Codex, or Cursor a remote device. The official Expo Simulators skill (in Expo Skills) holds the tested workflow.

## Signature / Usage

```sh
npx --yes eas-cli@latest whoami
npx --yes eas-cli@latest simulator:availability --json
```

Parallel sessions print shell exports instead of writing the dotenv file:

```sh
eas simulator:start --platform ios --type agent-device --name "Checkout run A" --out-config-type env --non-interactive
```

## Options / Props

| Command | Session selection |
| --- | --- |
| `simulator:get`, `stop`, `events`, `logs`, `network-requests`, `crashes`, `control` | `--id`, then `.env.eas-simulator`, then `EAS_SIMULATOR_SESSION_ID` |
| `simulator:exec` | environment connection values only (no ID) |
| `simulator:egress` | dotenv, or `--config-type env` |

## Notes

- Ask for evidence in the prompt (screenshot or recording), one session at a time, `--max-duration-minutes`, and stop on success or failure.
- If `.env.eas-simulator` has a session ID, its values override exported variables. Use one project directory per parallel session.
- Without remote connection details agent-device silently drives a local simulator. Confirm the ID and `IN_PROGRESS` with `eas simulator:get --json`; the agent-device **Session state** path starts with `/home/expo/` or `/Users/expo/` when remote.
- The `eas-cli@latest` commands are as published; pin a version in CI.
- Source: https://docs.expo.dev/eas/simulators/how-to/verify-a-change-with-an-agent/ (docs/pages/eas/simulators/how-to/verify-a-change-with-an-agent.mdx at main commit 6c77f16, retrieved 2026-12-23).
- Source: https://docs.expo.dev/eas/simulators/how-it-works/agent-targeting/ (docs/pages/eas/simulators/how-it-works/agent-targeting.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Run in CI and review pull requests](./ci-and-pull-requests.md)
- [Drive the device](./drive-the-device.md)
