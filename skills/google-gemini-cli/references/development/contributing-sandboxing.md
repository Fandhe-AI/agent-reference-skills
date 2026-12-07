---
source: https://geminicli.com/docs/contributing
---

# Sandboxing for development

Seatbelt profiles on macOS, container-based sandboxing and proxied networking when running Gemini CLI from source.

## Signature / Usage

Use the stricter macOS Seatbelt profile by setting this in your environment or `.env` file:

```text
SEATBELT_PROFILE=strict-open
```

With `GEMINI_SANDBOX=true` set in your `~/.env`, build both the `gemini` CLI utility and the sandbox container from the root directory. Snippet taken from https://geminicli.com/docs/contributing (Enabling sandboxing):

```bash
npm run build:all
```

Run `gemini` with `BUILD_SANDBOX=1` to build a custom sandbox from `.gemini/sandbox.Dockerfile` and/or `.gemini/sandbox.bashrc`. Snippet taken from https://geminicli.com/docs/reference/configuration (Sandboxing):

```bash
BUILD_SANDBOX=1 gemini -s
```

The other variables (`SEATBELT_PROFILE=<profile>`, `GEMINI_SANDBOX=true|docker|podman|<command>`, `GEMINI_SANDBOX_PROXY_COMMAND=<command>`) are listed in the table below.

## Options / Props

| Name | Description |
| --- | --- |
| `SEATBELT_PROFILE` | macOS Seatbelt (`sandbox-exec`) profile. Default is `permissive-open` (`packages/cli/src/utils/sandbox-macos-permissive-open.sb`): denies operations by default, confines writes to the project folder, allows broad file reads and outbound network. `strict-open` (`packages/cli/src/utils/sandbox-macos-strict-open.sb`) restricts both reads and writes to the working directory while allowing outbound network. Built-in profiles: `permissive-{open,proxied}`, `restrictive-{open,proxied}`, `strict-{open,proxied}`. A custom profile needs `.gemini/sandbox-macos-<profile>.sb` under the project settings directory `.gemini`. |
| `GEMINI_SANDBOX` | `true\|docker\|podman\|<command>`: container-based sandboxing; the command (or `docker` or `podman` if `true`) must be installed on the host. |
| `SANDBOX_{MOUNTS,PORTS,ENV}` | Specify additional mounts, ports, or environment variables. |
| `BUILD_SANDBOX` | Run `gemini` with `BUILD_SANDBOX=1` to build a custom sandbox from `.gemini/sandbox.Dockerfile` and/or `.gemini/sandbox.bashrc`. |
| `GEMINI_SANDBOX_PROXY_COMMAND` | `<command>` must start a proxy server that listens on `:::8877`. |

## Notes

- Container-based sandboxing: once enabled, `npm run build:all` builds a minimal container ("sandbox") image and `npm start` launches inside a fresh instance. The first build can take 20-30s (mostly downloading the base image); default builds (`npm run build`) do not rebuild the sandbox. The project directory (and system temp directory) is mounted read-write, the container is started/stopped/removed automatically, and files created within the sandbox are mapped to your user/group on the host.
- Proxied networking: all sandboxing methods, including macOS Seatbelt `*-proxied` profiles, support restricting outbound traffic through a custom proxy. `docs/examples/proxy-script.md` is a minimal proxy that only allows `HTTPS` connections to `example.com:443` and declines all other requests; the proxy is started and stopped automatically alongside the sandbox.
- This is the Gemini CLI sandbox; it is unrelated to the sandboxing of Claude Code, OpenAI Codex or OpenCode.
- Source: https://geminicli.com/docs/contributing (v0.72.1, retrieved 2026-12-07)

## Related

- [Example proxy script](./sandbox-proxy-script.md)
- [Development setup and workflow](./contributing-dev-setup.md)
- [Integration tests](./integration-tests.md)
