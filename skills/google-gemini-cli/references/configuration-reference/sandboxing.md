---
source: https://geminicli.com/docs/reference/configuration
---

# Sandboxing

Gemini CLI can execute potentially unsafe operations (like shell commands and file modifications) within a sandboxed environment to protect your system.

## Signature / Usage

```dockerfile
FROM gemini-cli-sandbox

# Add your custom dependencies or configurations here.
# Note: The base image runs as the non-root 'node' user.
# You must switch to 'root' to install system packages.
# For example:
# USER root
# RUN apt-get update && apt-get install -y some-package
# USER node
# COPY ./my-config /app/my-config
```

Sandboxing is disabled by default, but you can enable it in a few ways:

- Using `--sandbox` or `-s` flag.
- Setting `GEMINI_SANDBOX` environment variable.
- Sandbox is enabled when using `--yolo` or `--approval-mode=yolo` by default.

By default, it uses a pre-built `gemini-cli-sandbox` Docker image.

> [!NOTE]
> The default container sandbox image includes Node.js 22 and the `gemini` CLI without preinstalled global `npm` or `npx`. If your workflows or MCP servers require `npm`/`npx` inside the container, see [Using npm or npx inside the container sandbox](../features/sandbox.md#using-npm-or-npx-inside-the-container-sandbox).

For project-specific sandboxing needs, you can create a custom Dockerfile at `.gemini/sandbox.Dockerfile` in your project's root directory. This Dockerfile can be based on the base sandbox image (above).

When `.gemini/sandbox.Dockerfile` exists, you can use `BUILD_SANDBOX` environment variable when running Gemini CLI to automatically build the custom sandbox image:

```bash
BUILD_SANDBOX=1 gemini -s
```

Building a custom sandbox with `BUILD_SANDBOX` is only supported when running Gemini CLI from source. If you installed the CLI with npm, build the Docker image separately and reference that image in your sandbox configuration.

## Notes

- Gemini CLI sandboxing is a separate mechanism from Claude Code sandboxing (anthropic-claude-code-admin skill), OpenAI Codex sandbox (openai-codex skill) and OpenCode permissions (opencode-usage skill). The macOS Seatbelt profile selection is documented under `SEATBELT_PROFILE` in the environment variables page.
- Source: https://geminicli.com/docs/reference/configuration (v0.74.1, retrieved 2026-12-23)

## Related

- [tools](./settings-tools.md)
- [environment-variables](./environment-variables.md)
- [command-line-arguments](./command-line-arguments.md)
