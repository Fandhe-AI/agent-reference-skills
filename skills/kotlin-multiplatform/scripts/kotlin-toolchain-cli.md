---
source: https://kotlinlang.org/docs/multiplatform/kotlin-toolchain.html
---

# Kotlin Toolchain CLI

Install, project creation, run, and TestFlight publish commands for the Kotlin Toolchain CLI (Alpha, `kotlinToolchainVersion` 0.14).

> **Warning**: The installer scripts download and execute a remote script; download it first, review it, then run it. Use a disposable environment if you cannot review it.

## Install with the installer script (macOS / Linux)

Adapted (not in the official docs): the official docs pipe the script into the shell; here it is split into download, review, and run.

```sh
curl -fsSLo kotlin-toolchain-install.sh https://kotl.in/install.sh
less kotlin-toolchain-install.sh
sh kotlin-toolchain-install.sh
```

The installer places the CLI in `~/.local/bin` and ensures it is on your `PATH`; no `sudo` is required.

## Install with the installer script (Windows)

Adapted (not in the official docs): the official docs pipe the script into `iex`; here it is split into download, review, and run.

```sh
powershell -Command "Invoke-WebRequest -Uri 'https://kotl.in/install.ps1' -OutFile kotlin-toolchain-install.ps1"
powershell -Command "Get-Content kotlin-toolchain-install.ps1"
powershell -ExecutionPolicy Bypass -File .\kotlin-toolchain-install.ps1
```

## Verify the CLI

```sh
kotlin --version
```

## Create a project

```sh
kotlin new
```

Interactive: project path, template (**Kotlin Multiplatform application**), target platforms (Space to select, Enter to confirm), project ID (blank for a default), and optional AI agent configuration (`AGENTS.md` and MCP server configurations).

## Run a project

```sh
kotlin run
```

Lists the runnable modules.

## Run a specific module

```sh
# Build and run the desktop JVM app
kotlin run -m desktopApp
```

`-m` (`--module`) selects the module directly.

## Publish an iOS app to TestFlight

```sh
kotlin publish testflight
```

Starts a wizard that sets up publishing with App Store Connect API keys; subsequent releases use the same command.
