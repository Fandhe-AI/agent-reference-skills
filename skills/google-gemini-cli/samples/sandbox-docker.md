---
source: https://geminicli.com/docs/cli/sandbox
---

# Sandbox with Docker

Run Gemini CLI tool execution inside a Docker (or Podman) container, with a custom image and extra mounts.

## Signature / Usage

Enable per run, per shell, or in settings:

```bash
gemini -s -p "analyze the code structure"
```

```bash
export GEMINI_SANDBOX=docker
gemini -p "build the project"
```

```json
{
  "tools": {
    "sandbox": "docker"
  }
}
```

Custom image in `settings.json`:

```json
{
  "tools": {
    "sandbox": {
      "command": "docker",
      "image": "us-central1-docker.pkg.dev/my-project/my-repo/my-custom-sandbox:latest"
    }
  }
}
```

Build from `.gemini/sandbox.Dockerfile` (source builds only):

```bash
BUILD_SANDBOX=1 GEMINI_SANDBOX=docker gemini -p "run my custom build"
```

Mount paths outside the workspace:

```bash
export SANDBOX_MOUNTS="/path/on/host:/path/in/container:rw,/another/path:ro"
```

Debug and inspect:

```bash
DEBUG=1 gemini -s -p "debug command"
```

## Notes

- Precedence: `-s` / `--sandbox` flag, then `GEMINI_SANDBOX=true|docker|podman|sandbox-exec|runsc|lxc`, then `tools.sandbox` in settings.
- The workspace is mounted at the same absolute path inside the container; the default image is `ghcr.io/google/gemini-cli:latest`.
- `SANDBOX_MOUNTS` entries default to read-only (`ro`); `from` must be an absolute path. Prefer `ro` unless writes are required.
- macOS Seatbelt profiles (`SEATBELT_PROFILE`), gVisor `runsc` and LXC are other methods. Sandboxing reduces but does not eliminate risk.
- Automatic `BUILD_SANDBOX` builds are available only when running Gemini CLI from source; with an npm install, build the image separately and reference it with `tools.sandbox.image` (above) or `GEMINI_SANDBOX_IMAGE`.
- This is Gemini CLI sandboxing, separate from Claude Code, Codex and OpenCode sandbox features.
- Source: https://geminicli.com/docs/cli/sandbox (v0.72.1)

## Related

- [Sandboxing](../references/features/sandbox.md)
- [Advanced sandboxing](../references/features/sandbox-advanced.md)
