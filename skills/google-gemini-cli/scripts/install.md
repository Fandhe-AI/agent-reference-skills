---
source: https://geminicli.com/docs/get-started/installation/
---

# Install and Run

Commands to install Gemini CLI, run it, and choose a release channel.

## Signature / Usage

### Install with a package manager

```bash
npm install -g @google/gemini-cli
```

```bash
brew install gemini-cli
```

```bash
sudo port install gemini-cli
```

### Install with Anaconda (restricted environments)

```bash
# Create and activate a new environment
conda create -y -n gemini_env -c conda-forge nodejs
conda activate gemini_env

# Install Gemini CLI globally via npm (inside the environment)
npm install -g @google/gemini-cli
```

### Start the CLI

```bash
gemini
```

### Update to the latest version

Inline command from the CLI cheatsheet: `gemini update`

### Run without installing (npx)

```bash
# Using npx (no installation required)
npx @google/gemini-cli
```

> **Warning**: The following command runs code from the `main` branch on GitHub, which is unreleased and unreviewed. Use it only to test features still in development.

```bash
npx https://github.com/google-gemini/gemini-cli
```

### Run the published sandbox image

```bash
# Run the published sandbox image for a specified CLI version
docker run --rm -it us-docker.pkg.dev/gemini-code-dev/gemini-cli/sandbox:0.42.0-nightly.20260428.g59b2dea0e
```

### Choose a release channel

```bash
# Both commands install the latest stable release.
npm install -g @google/gemini-cli
npm install -g @google/gemini-cli@latest
```

```bash
npm install -g @google/gemini-cli@preview
```

```bash
npm install -g @google/gemini-cli@nightly
```

## Notes

- Requires Node.js 20.0.0+. Gemini CLI comes pre-installed on Cloud Shell and Cloud Workstations.
- Preview and nightly releases are not fully vetted and may contain regressions.
- This is Google's Gemini CLI (`gemini`), a different product from Claude Code, OpenAI Codex, and OpenCode.
- Source: https://geminicli.com/docs/get-started/installation/ (v0.72.1); `gemini update` from https://geminicli.com/docs/cli/cli-reference/ (v0.72.1)

## Related

- [authentication.md](./authentication.md)
- [uninstall.md](./uninstall.md)
- [development.md](./development.md)
