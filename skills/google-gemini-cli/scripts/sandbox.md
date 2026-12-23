---
source: https://geminicli.com/docs/cli/sandbox/
---

# Sandbox

Commands for enabling sandboxing with a flag, environment variable, container runtime, or LXC.

## Signature / Usage

### Enable with the command flag

```bash
gemini -s -p "analyze the code structure"
```

### Enable with an environment variable

```bash
export GEMINI_SANDBOX=true
gemini -p "run the test suite"
```

```powershell
$env:GEMINI_SANDBOX="true"
gemini -p "run the test suite"
```

### Use Docker

```bash
# Using the environment variable (Recommended)
export GEMINI_SANDBOX=docker
gemini -p "build the project"

# Or configure it permanently in your settings.json
# {"tools": {"sandbox": "docker"}}
```

### Use a custom sandbox image

```bash
export GEMINI_SANDBOX_IMAGE="us-central1-docker.pkg.dev/my-project/my-repo/my-custom-sandbox:latest"
```

Build from `.gemini/sandbox.Dockerfile` (only when running Gemini CLI from source; with an npm install, build the image separately and set `GEMINI_SANDBOX_IMAGE` as above):

```bash
BUILD_SANDBOX=1 GEMINI_SANDBOX=docker gemini -p "run my custom build"
```

### Use LXC (Linux only, experimental)

```bash
# Initialize LXD (first time only)
lxd init --auto

# Create and start an Ubuntu container
lxc launch ubuntu:24.04 gemini-sandbox

# Enable LXC sandboxing
export GEMINI_SANDBOX=lxc
gemini -p "build the project"
```

```bash
export GEMINI_SANDBOX=lxc
export GEMINI_SANDBOX_IMAGE=my-snapcraft-container
gemini -p "build the snap"
```

### Mount extra paths into the sandbox

```bash
export SANDBOX_MOUNTS="/path/on/host:/path/in/container:rw,/another/path:ro"
```

### Pass custom container flags

```bash
export SANDBOX_FLAGS="--security-opt label=disable"
```

```powershell
$env:SANDBOX_FLAGS="--security-opt label=disable"
```

```bash
export SANDBOX_SET_UID_GID=true   # Force host UID/GID
export SANDBOX_SET_UID_GID=false  # Disable UID/GID mapping
```

### Run Gemini CLI inside Docker with sandboxing

> **Warning**: Mounting `/var/run/docker.sock` gives the container control over the host Docker daemon.

```bash
docker run -it \
  -v /var/run/docker.sock:/var/run/docker.sock \
  -v /absolute/path/on/host/project:/absolute/path/on/host/project \
  -w /absolute/path/on/host/project \
  -e GEMINI_SANDBOX=docker \
  ghcr.io/google/gemini-cli:latest
```

### Debug and inspect

```bash
DEBUG=1 gemini -s -p "debug command"
```

```bash
# Check environment
gemini -s -p "run shell command: env | grep SANDBOX"

# List mounts
gemini -s -p "run shell command: mount | grep workspace"
```

## Notes

- The default container sandbox image includes Node.js 22 without global `npm` / `npx`; `npx`-based MCP servers and `npm` commands need a custom image or a `--build-arg INCLUDE_NPM=true` source build (see the sandbox reference page).
- Precedence: command flag, then `GEMINI_SANDBOX=true|docker|podman|sandbox-exec|runsc|lxc`, then `tools.sandbox` in `settings.json`.
- macOS Seatbelt profiles are selected with `SEATBELT_PROFILE`; the default is `permissive-open`.
- `SANDBOX_FLAGS` can disable container security features such as SELinux labeling; use sparingly.
- Sandboxing reduces but does not eliminate risk. Automatic `BUILD_SANDBOX` builds require running from source.
- Gemini CLI's sandbox is separate from the Claude Code, OpenAI Codex, and OpenCode sandboxes.
- Source: https://geminicli.com/docs/cli/sandbox/ (v0.74.1, retrieved 2026-12-23)

## Related

- [cli-flags.md](./cli-flags.md)
- [install.md](./install.md)
