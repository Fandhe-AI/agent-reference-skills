---
source: https://kotlinlang.org/docs/multiplatform/kotlin-toolchain.html
---

# Create and publish a Kotlin Multiplatform application with Kotlin Toolchain

Kotlin Toolchain is a JetBrains tool for building, testing, running, and publishing Kotlin projects, with a CLI and declarative configuration. This page sets up a KMP project from scratch with it and publishes the apps.

## Signature / Usage

```shell
kotlin --version
kotlin new
kotlin run
kotlin run -m desktopApp
kotlin publish testflight
```

You can also ask your coding agent to do the setup:

```text
Create a new Kotlin Multiplatform app for Android, iOS, desktop, and web with the Kotlin Toolchain CLI (https://kotlin-toolchain.org/latest).
```

Installer script (macOS or Linux):

Adapted (not in the official docs): the official docs pipe the installer straight into the shell; split into download, review, and run.

```shell
curl -fsSLo kotlin-toolchain-install.sh https://kotl.in/install.sh
less kotlin-toolchain-install.sh
sh kotlin-toolchain-install.sh
```

Installer script (Windows):

Adapted (not in the official docs): the official docs pipe the installer straight into the shell; split into download, review, and run.

```powershell
Invoke-WebRequest -Uri 'https://kotl.in/install.ps1' -OutFile kotlin-toolchain-install.ps1
Get-Content kotlin-toolchain-install.ps1
powershell -ExecutionPolicy Bypass -File .\kotlin-toolchain-install.ps1
```

Module configuration (`androidApp/module.yaml`); each module is listed in the overall `project.yaml`:

```yaml
# androidApp/module.yaml
product: android/app

dependencies:
  # Shared module dependency
  - //shared
  # Android-specific dependency
  - $libs.androidx.activity.compose
  - $compose.preview
  - $compose.uiTooling

settings:
  compose: enabled
  android:
    namespace: org.example.ktckmp
    applicationId: org.example.ktckmp
```

## Options / Props

| Command / option | Description |
|------------------|-------------|
| `kotlin new` | Generates a project; choose the **Kotlin Multiplatform application** template, select target platforms with Space (Enter to confirm), enter a project ID (or leave blank), then optionally confirm the AI agent configuration (project-specific `AGENTS.md` and MCP server configurations) and select agents |
| `kotlin run` | Lists runnable modules (for example desktopApp with Hot Reload, androidApp, iosApp, webApp) |
| `-m`, `--module` | Runs the given module directly, for example `kotlin run -m desktopApp` |
| `kotlin publish testflight` | Starts a wizard that sets up publishing an iOS app to TestFlight with App Store Connect API keys; later releases use the same command |

## Notes

- Alpha: Kotlin Toolchain is in Alpha (version 0.14 in the pinned docs, previously 0.13); feedback goes to YouTrack (project KTC) and to a dedicated Slack channel (https://kotlinlang.slack.com/archives/C062WG3A7T8).
- Download and review the installer before running it. The installer script downloads the Kotlin Toolchain CLI, places it in `~/.local/bin`, and ensures it is on your `PATH`; no `sudo` is required. Your agent can also install Kotlin Toolchain by itself. The official page no longer lists SDKMAN! (`sdk install kotlintoolchain`) and no longer asks to run `exec $SHELL` after installing (both were on the previous pin); the official repository of Kotlin AI skills (https://github.com/Kotlin/kotlin-agent-skills/tree/main) includes skills dedicated to Kotlin Toolchain.
- iOS: Kotlin Toolchain handles most of the iOS workflow (build, run, publish) from the CLI or IDE without opening Xcode. When Xcode is required, the CLI asks you to install it and explains the setup; the recommended way is the App Store. Xcode provides the iOS build CLIs and occasional project-specific workflows.
- Consider adding the desktop target even if the final app targets only Android and iOS: it enables faster iteration and supports Compose Hot Reload.
- The project ID is used for Kotlin package names, the Android namespace and application ID, and the iOS bundle ID. A Git repository is initialized by default.
- The generated project has several `*App` modules (entry points per platform) and a `shared` module with common code; each application module explicitly depends on the `shared` module. Each module is listed in `project.yaml` and configured with its own `module.yaml`.
- Source sets follow the KMP source set model, with `src@android` instead of `androidMain`, for example.
- IDE support: install the Kotlin Multiplatform plugin, which now also covers the Kotlin Toolchain project structure and run configurations (the page no longer mentions a separate Kotlin Toolchain plugin). A project can be created via File | New | Project, Kotlin Multiplatform, Build system switch set to Kotlin Toolchain. For the full functionality in Android Studio, use the latest stable version, at least Android Studio Rabbit (https://developer.android.com/studio/releases).
- Publishing: for iOS, `kotlin publish testflight` guides you through App Store Connect API keys (manual instructions: https://kotlin-toolchain.org/latest/user-guide/publishing/ios-application); for Android see https://kotlin-toolchain.org/latest/user-guide/publishing/android-application. A JVM app (https://kotlin-toolchain.org/latest/user-guide/product-types/jvm-app/#packaging) or a Wasm app (https://kotlin-toolchain.org/latest/user-guide/product-types/wasm-js-app/#packaging) can be packaged, but publishing for these platforms is not fully supported yet.
- The CLI commands on this page were not checked against `kotlin --help` (the CLI is not installed in the update environment); they are as written in the official docs.
- This is a separate build tool from the Gradle-based setup described in the Gradle DSL pages of this skill.
- Source: https://github.com/JetBrains/kotlin-multiplatform-dev-docs/blob/0786b7cdaa9ce828bc12f6b630a1191ae05dd354/topics/tools/kotlin-toolchain.md (pinned, fetched 2026-12-10)

## Related

- [Build and run](./build-and-run.md)
- [Compose Hot Reload](./compose-hot-reload.md)
- [Stability of supported platforms](../getting-started/supported-platforms.md)
