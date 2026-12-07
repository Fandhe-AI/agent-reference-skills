---
source: https://geminicli.com/docs/get-started/installation
---

# Installation, execution, and releases

System requirements, installation methods, run methods, and release channels of Gemini CLI.

## Signature / Usage

Install globally with npm:

```bash
npm install -g @google/gemini-cli
```

Install globally with Homebrew (macOS/Linux):

```bash
brew install gemini-cli
```

Install globally with MacPorts (macOS):

```bash
sudo port install gemini-cli
```

Install with Anaconda (for restricted environments):

```bash
# Create and activate a new environment
conda create -y -n gemini_env -c conda-forge nodejs
conda activate gemini_env

# Install Gemini CLI globally via npm (inside the environment)
npm install -g @google/gemini-cli
```

Run Gemini CLI:

```bash
gemini
```

### Advanced run methods

npx (no permanent installation):

```bash
# Using npx (no installation required)
npx @google/gemini-cli
```

Run from the main branch on GitHub (for testing features still in development):

```bash
npx https://github.com/google-gemini/gemini-cli
```

Docker/Podman sandbox, run the published sandbox image directly:

```bash
# Run the published sandbox image for a specified CLI version
docker run --rm -it us-docker.pkg.dev/gemini-code-dev/gemini-cli/sandbox:0.42.0-nightly.20260428.g59b2dea0e
```

Or use the `--sandbox` flag with a local install:

```bash
gemini --sandbox -y -p "your prompt here"
```

From source (contributors). Development mode with hot-reloading:

```bash
# From the root of the repository
npm run start
```

Production mode (React optimizations):

```bash
# From the root of the repository
npm run start:prod
```

Production-like mode (linked package):

```bash
# Link the local cli package to your global node_modules
npm link packages/cli

# Now you can run your local version using the `gemini` command
gemini
```

### Release channels

Stable (default, `latest` tag):

```bash
# Both commands install the latest stable release.
npm install -g @google/gemini-cli
npm install -g @google/gemini-cli@latest
```

Preview:

```bash
npm install -g @google/gemini-cli@preview
```

Nightly:

```bash
npm install -g @google/gemini-cli@nightly
```

## Options / Props

Recommended system specifications:

| Item | Requirement |
| --- | --- |
| Operating System | macOS 15+, Windows 11 24H2+, Ubuntu 20.04+ |
| Hardware ("Casual" usage) | 4GB+ RAM (short sessions, common tasks and edits) |
| Hardware ("Power" usage) | 16GB+ RAM (long sessions, large codebases, deep context) |
| Runtime | Node.js 20.0.0+ |
| Shell | Bash, Zsh, or PowerShell |
| Location | [Gemini Code Assist supported locations](https://developers.google.com/gemini-code-assist/resources/available-locations#americas) |
| Network | Internet connection required |

## Notes

- Gemini CLI comes pre-installed on Cloud Shell and Cloud Workstations.
- Stable releases are published each week, created from the previous week's preview release along with any bug fixes. Omitting the tag also installs the latest stable release.
- Preview releases are published each week; they are not fully vetted and may contain regressions or other outstanding issues.
- Nightly releases are published every day and include all changes from the main branch at time of release; assume there are pending validations and issues.
- The installation page says the Docker/Podman sandbox "is the default way that the CLI executes tools that might have side effects". Source inconsistency: the Sandboxing page of the same release states "Sandboxing is disabled by default" and is enabled with `--sandbox` / `-s`, `GEMINI_SANDBOX`, the `tools.sandbox` setting, or `--yolo` / `--approval-mode=yolo`; tools are not isolated unless one of these is used (see [Sandboxing](../configuration-reference/sandboxing.md)). This is Gemini CLI's own sandbox, separate from the sandboxes of Claude Code, OpenAI Codex and OpenCode.
- Source: https://geminicli.com/docs/get-started/installation (v0.72.1)

## Related

- [Quickstart](./quickstart.md)
- [CLI cheatsheet](./cli-cheatsheet.md)
