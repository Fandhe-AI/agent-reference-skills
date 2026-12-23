---
source: https://geminicli.com/docs/cli/sandbox
---

# Sandboxing

Sandboxing isolates potentially dangerous operations (such as shell commands or file modifications) from your host system, providing a security barrier between AI operations and your environment.

## Signature / Usage

Install and verify Gemini CLI first:

```bash
npm install -g @google/gemini-cli
```

```bash
gemini --version
```

Enable sandboxing with the command flag:

```bash
gemini -s -p "analyze the code structure"
```

Or with an environment variable (macOS/Linux):

```bash
export GEMINI_SANDBOX=true
gemini -p "run the test suite"
```

Windows (PowerShell):

```powershell
$env:GEMINI_SANDBOX="true"
gemini -p "run the test suite"
```

Or in `settings.json`:

```json
{
  "tools": {
    "sandbox": "docker"
  }
}
```

## Options / Props

Methods to enable sandboxing, in order of precedence:

| Order | Method | Value |
| --- | --- | --- |
| 1 | Command flag | `-s` or `--sandbox` |
| 2 | Environment variable | `GEMINI_SANDBOX=true\|docker\|podman\|sandbox-exec\|runsc\|lxc` |
| 3 | Settings file | `"sandbox": true` in the `tools` object of `settings.json` (for example, `{"tools": {"sandbox": true}}`) |

Benefits: security (prevent accidental system damage or data loss), isolation (limit file system access to the project directory), consistency (reproducible environments), safety (reduced risk with untrusted code or experimental commands).

### 1. macOS Seatbelt (macOS only)

Lightweight, built-in sandboxing using `sandbox-exec`. Default profile `permissive-open` denies operations by default; confines writes to the project directory while allowing broad file reads and network access. Set a profile with the `SEATBELT_PROFILE` env var:

| Profile | Behavior |
| --- | --- |
| `permissive-open` (default) | Write restrictions, network allowed |
| `permissive-proxied` | Write restrictions, network via proxy |
| `restrictive-open` | Strict restrictions, network allowed |
| `restrictive-proxied` | Strict restrictions, network via proxy |
| `strict-open` | Read and write restrictions, network allowed |
| `strict-proxied` | Read and write restrictions, network via proxy |

### 2. Container-based (Docker/Podman)

Cross-platform sandboxing with complete process isolation. By default it uses the `ghcr.io/google/gemini-cli:latest` image. Docker or Podman must be installed and running.

- Workspace directory: your current working directory is mounted inside the container at the exact same absolute path as on the host.
- IDE integration: when started from the IDE's integrated terminal, the host process bridges the IDE companion connection into the container over `docker exec` (or `podman exec`); the companion's port and authentication token stay on the host.

Quick setup (Docker):

```bash
# Using the environment variable (Recommended)
export GEMINI_SANDBOX=docker
gemini -p "build the project"

# Or configure it permanently in your settings.json
# {"tools": {"sandbox": "docker"}}
```

Custom sandbox image: any Docker or Podman image with standard shell utilities (like `bash`).

Option A: use an existing custom image (for example, Artifact Registry) via `settings.json` or `GEMINI_SANDBOX_IMAGE`:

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

```bash
export GEMINI_SANDBOX_IMAGE="us-central1-docker.pkg.dev/my-project/my-repo/my-custom-sandbox:latest"
```

Option B: build a local custom image automatically. Create `.gemini/sandbox.Dockerfile` in your project root, ensure the `gh` CLI is installed and authenticated (if using the default `ghcr.io/google/gemini-cli` image as a base), then run with `BUILD_SANDBOX` set:

```bash
BUILD_SANDBOX=1 GEMINI_SANDBOX=docker gemini -p "run my custom build"
```

### Using npm or npx inside the container sandbox

The default container sandbox image ships **Node.js 22** and the bundled `gemini` CLI without preinstalled global `npm` or `npx`. If your workflow runs `npm` commands (`npm install`, `npm test`, `npm run`) or uses `npx`-based MCP servers inside a Docker/Podman sandbox, use one of these options.

1. Extend the default sandbox image (recommended for npm-installed CLI). Create `.gemini/sandbox.Dockerfile` in your project root to copy `npm` and `npx` from the matching official Node.js 22 image:

```dockerfile
# Replace <version> with your installed Gemini CLI version (check `gemini --version`)
FROM us-docker.pkg.dev/gemini-code-dev/gemini-cli/sandbox:<version>

USER root
COPY --from=docker.io/library/node:22-bookworm-slim /usr/local/lib/node_modules/npm /usr/local/lib/node_modules/npm
RUN ln -sf ../lib/node_modules/npm/bin/npm-cli.js /usr/local/bin/npm \
  && ln -sf ../lib/node_modules/npm/bin/npx-cli.js /usr/local/bin/npx
USER node
```

Build the image and configure Gemini CLI to use it:

```bash
docker build -t gemini-cli-sandbox-with-npm -f .gemini/sandbox.Dockerfile .
export GEMINI_SANDBOX_IMAGE="gemini-cli-sandbox-with-npm"
GEMINI_SANDBOX=docker gemini
```

You can also set this image permanently in your `settings.json`:

```json
{
  "tools": {
    "sandbox": {
      "command": "docker",
      "image": "gemini-cli-sandbox-with-npm"
    }
  }
}
```

2. Build from a Gemini CLI source checkout, passing `--build-arg INCLUDE_NPM=true`:

```bash
BUILD_SANDBOX_FLAGS="--build-arg INCLUDE_NPM=true" npm run build:sandbox
```

3. Run without global `npm`/`npx` inside the container: Node.js 22 is included, so scripts and MCP servers can invoke local Node entrypoints with `node`. To use your host's installed toolchain, consider macOS Seatbelt (`sandbox-exec`) or [tool sandboxing](./sandbox-advanced.md#tool-sandboxing) where appropriate.

### 3. Windows Native Sandbox (Windows only)

The Windows Native sandbox uses the `icacls` command to set a "Low Mandatory Level" on files and directories it needs to write to.

- Persistence: integrity level changes persist on the filesystem; files created or modified by the sandbox keep their "Low" integrity level after the session ends.
- Manual reset: reset the integrity level of a file or directory with:

```powershell
icacls "C:\path\to\dir" /setintegritylevel Medium
```

- System folders (like `C:\Windows`) are skipped automatically for safety.

### 4. gVisor / runsc (Linux only)

Strongest isolation available: runs containers inside a user-space kernel via gVisor (https://github.com/google/gvisor). Requires Linux, Docker installed and running, and a configured gVisor/runsc runtime. When you set `sandbox: "runsc"`, Gemini CLI runs `docker run --runtime=runsc ...`. runsc is not auto-detected; specify it explicitly (for example `GEMINI_SANDBOX=runsc` or `sandbox: "runsc"`).

To set up runsc: install the runsc binary, configure the Docker daemon to use the runsc runtime, and verify the installation.

gVisor gives the container its own user-space network stack, so services bound to the host's loopback interface are not reachable from inside the sandbox, even with `--network host`. IDE integration does not rely on container networking (the host bridges over `docker exec`). If you configure the `runsc` runtime with `--network=none`, the sandboxed CLI has no external network access at all and cannot reach the Gemini API.

### 5. LXC/LXD (Linux only, experimental)

Full-system container sandboxing; LXC containers run a complete Linux system with `systemd`, `snapd`, and other services (ideal for tools like Snapcraft and Rockcraft). LXC/LXD must be installed (`snap install lxd` or `apt install lxd`), and a container must be created and running before starting Gemini CLI; Gemini does not create it automatically.

```bash
# Initialize LXD (first time only)
lxd init --auto

# Create and start an Ubuntu container
lxc launch ubuntu:24.04 gemini-sandbox

# Enable LXC sandboxing
export GEMINI_SANDBOX=lxc
gemini -p "build the project"
```

Custom container name:

```bash
export GEMINI_SANDBOX=lxc
export GEMINI_SANDBOX_IMAGE=my-snapcraft-container
gemini -p "build the snap"
```

Limitations: Linux only; the container must already exist and be running; the workspace directory is bind-mounted into the container at the same absolute path, which must be writable inside the container.

## Notes

- Since v0.74.0 the default container sandbox image omits global `npm` / `npx` (see above).
- The source's Windows Native Sandbox section begins with an ellipsis and contains only the "Troubleshooting and Side Effects" content in v0.72.1; no setup instructions are given.
- Source inconsistency: Option B presents `BUILD_SANDBOX` as available after `npm install -g @google/gemini-cli`, but the same page's Troubleshooting section says "Automatic `BUILD_SANDBOX` builds are only available when running Gemini CLI from source; npm installs need a prebuilt image instead", and the configuration reference (https://geminicli.com/docs/reference/configuration) says "If you installed the CLI with npm, build the Docker image separately and reference that image in your sandbox configuration". With an npm install, build the image yourself and point to it with Option A (`tools.sandbox.image` in `settings.json` or `GEMINI_SANDBOX_IMAGE`).
- Gemini CLI sandboxing is distinct from the sandbox/permission systems of Claude Code (anthropic-claude-code-admin), OpenAI Codex (openai-codex) and OpenCode (opencode-usage).
- Source: https://geminicli.com/docs/cli/sandbox (v0.74.1, retrieved 2026-12-23)

## Related

- [Sandbox advanced settings](./sandbox-advanced.md)
- [IDE integration](./ide-integration.md)
