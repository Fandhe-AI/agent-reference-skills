---
source: https://geminicli.com/docs/cli/sandbox#tool-sandboxing
---

# Sandbox: tool sandboxing, expansion, mounts, and advanced settings

Tool-level sandboxing, dynamic permission expansion, extra mounts, running inside Docker, custom flags, UID/GID handling, and troubleshooting.

## Signature / Usage

Turn off tool sandboxing (requires restarting Gemini CLI):

```json
{
  "security": {
    "toolSandboxing": false
  }
}
```

Mount paths outside the workspace (`from:to:opts`; `to` defaults to `from`; `opts` defaults to `ro`; `from` must be absolute):

```bash
export SANDBOX_MOUNTS="/path/on/host:/path/in/container:rw,/another/path:ro"
```

Run Gemini CLI itself from within a Docker container with sandboxing:

```bash
docker run -it \
  -v /var/run/docker.sock:/var/run/docker.sock \
  -v /absolute/path/on/host/project:/absolute/path/on/host/project \
  -w /absolute/path/on/host/project \
  -e GEMINI_SANDBOX=docker \
  ghcr.io/google/gemini-cli:latest
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `security.toolSandboxing` | boolean | Tool-level sandboxing of individual tool executions (like `shell_exec` and `write_file`) instead of the entire process. Set `false` for full-process isolation. |
| `SANDBOX_MOUNTS` | string | Comma-separated `from:to:opts` mount definitions for files outside the workspace. |
| `SANDBOX_FLAGS` | string | Custom flags injected into the `docker` or `podman` command; multiple flags are a space-separated string. |
| `SANDBOX_SET_UID_GID` | `true`\|`false` | Override default Linux UID/GID mapping: `true` forces host UID/GID, `false` disables mapping. |
| `GEMINI_SANDBOX_IMAGE` | string | Custom sandbox image (or LXC container name). |
| `BUILD_SANDBOX` | string | Builds the image from `.gemini/sandbox.Dockerfile` automatically (only when running Gemini CLI from source; npm installs need a prebuilt image). |

### Tool sandboxing

Provides granular isolation for individual tool executions instead of sandboxing the entire process. This gives better integration with the local environment for non-tool tasks (UI rendering, configuration loading) while still securing tool-driven operations.

### Sandbox expansion

A dynamic permission system. When a sandboxed command fails due to permission restrictions (restricted file paths, network access), or a command is proactively identified as needing extra permissions (like `npm install`), Gemini CLI presents a "Sandbox Expansion Request":

1. Detection of a sandbox denial or a command requiring extra permissions.
2. Request: a modal dialog explains which additional permissions (for example, specific directories or network access) are required.
3. Approval: if approved, the command runs with the extended permissions for that specific run.

### Running inside a Docker container

1. Mount the Docker socket: map `/var/run/docker.sock` so the CLI can spawn sibling sandbox containers via the host's Docker daemon.
2. Align workspace paths: the workspace path inside the container must exactly match the absolute path on the host, because the sandbox container is spawned by the host's Docker daemon and resolves volume mounts against the host file system.

### Custom sandbox flags

Useful for advanced configurations, such as disabling security features for specific use cases. Example (Podman) to disable SELinux labeling for volume mounts, macOS/Linux:

```bash
export SANDBOX_FLAGS="--security-opt label=disable"
```

Windows (PowerShell):

```powershell
$env:SANDBOX_FLAGS="--security-opt label=disable"
```

Multiple flags (macOS/Linux):

```bash
export SANDBOX_FLAGS="--flag1 --flag2=value"
```

Windows (PowerShell):

```powershell
$env:SANDBOX_FLAGS="--flag1 --flag2=value"
```

### Linux UID/GID handling

Gemini CLI automatically handles user permissions in container sandboxes on Linux. When the sandbox runs as your host UID/GID (the default on supported Linux distributions) and you use rootless Podman, Gemini CLI also passes `--userns=keep-id`, keeping files created in mounted directories owned by your host user. To use a different user namespace mode, add your own `--userns` option to `SANDBOX_FLAGS`. Override the default mapping (macOS/Linux):

```bash
export SANDBOX_SET_UID_GID=true   # Force host UID/GID
export SANDBOX_SET_UID_GID=false  # Disable UID/GID mapping
```

Windows (PowerShell):

```powershell
$env:SANDBOX_SET_UID_GID="true"   # Force host UID/GID
$env:SANDBOX_SET_UID_GID="false"  # Disable UID/GID mapping
```

### Troubleshooting

- "Operation not permitted": the operation requires access outside the sandbox; try a more permissive profile or add mount points.
- Missing commands (`npm`, `npx`, or other tools): the default container sandbox image includes Node.js 22 without global `npm`/`npx` (see [Using npm or npx inside the container sandbox](./sandbox.md#using-npm-or-npx-inside-the-container-sandbox) for a custom Dockerfile and build-arg opt-in); add other required tools to a custom Dockerfile (automatic `BUILD_SANDBOX` builds are only available when running Gemini CLI from source; npm installs need a prebuilt image), or install via `sandbox.bashrc`.
- Network issues: check the sandbox profile allows network; verify proxy configuration.
- IDE integration does not connect: inside a container sandbox the host bridges the connection when the sandbox starts. Make sure the IDE companion extension is running, then restart Gemini CLI from the IDE's integrated terminal. Run with `DEBUG=1` and look for `[IdeBridge]` messages.

Debug mode:

```bash
DEBUG=1 gemini -s -p "debug command"
```

Inspect the sandbox:

```bash
# Check environment
gemini -s -p "run shell command: env | grep SANDBOX"

# List mounts
gemini -s -p "run shell command: mount | grep workspace"
```

### Security notes

- Sandboxing reduces but does not eliminate all risks.
- Use the most restrictive profile that allows your work.
- Container overhead is minimal after first build.
- GUI applications may not work in sandboxes.

## Notes

- Changing `security.toolSandboxing` requires a restart of Gemini CLI.
- By default the sandbox only has access to the current project workspace.
- If you have `DEBUG=true` in a project's `.env` file, it does not affect gemini-cli due to automatic exclusion; use `.gemini/.env` files for gemini-cli specific debug settings.
- Gemini CLI sandboxing is distinct from the sandbox/permission systems of Claude Code (anthropic-claude-code-admin), OpenAI Codex (openai-codex) and OpenCode (opencode-usage).
- Source: https://geminicli.com/docs/cli/sandbox (v0.74.1, retrieved 2026-12-23)

## Related

- [Sandbox](./sandbox.md)
- [IDE integration](./ide-integration.md)
