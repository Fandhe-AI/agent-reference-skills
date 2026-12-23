---
source: https://v2.tauri.app/reference/cli/#ios
---

# tauri ios

iOS commands: `init`, `dev`, `build`, `run`. All iOS commands are only available on macOS hosts.

## Signature / Usage

```sh
npm run tauri ios <subcommand>
cargo tauri ios <subcommand>
```

```text
iOS commands

Usage: tauri ios [OPTIONS] <COMMAND>

Commands:
  init   Initialize iOS target in the project
  dev    Run your app in development mode on iOS
  build  Build your app in release mode for iOS and generate IPAs
  run    Run your app in production mode on iOS
  help   Print this message or the help of the given subcommand(s)

Options:
  -v, --verbose...  Enables verbose logging
  -h, --help        Print help
  -V, --version     Print version
```

## Options / Props

### ios init

Initialize iOS target in the project

```text
Usage: tauri ios init [OPTIONS]

Options:
      --ci
          Skip prompting for values

          [env: CI=]
  -v, --verbose...
          Enables verbose logging
  -r, --reinstall-deps
          Reinstall dependencies
      --skip-targets-install
          Skips installing rust toolchains via rustup
  -c, --config <CONFIG>
          JSON strings or paths to JSON, JSON5 or TOML files to merge with the default configuration file

          Configurations are merged in the order they are provided, which means a particular value overwrites previous values when a config key-value pair conflicts.

          Note that a platform-specific file is looked up and merged with the default file by default (tauri.macos.conf.json, tauri.linux.conf.json, tauri.windows.conf.json, tauri.android.conf.json and tauri.ios.conf.json) but you can use this for more specific use cases such as different build flavors.
  -h, --help
          Print help (see a summary with '-h')
  -V, --version
          Print version
```

| Option | Value | Description |
| --- | --- | --- |
| `--ci` | env `CI` | Skip prompting for values |
| `-r, --reinstall-deps` | — | Reinstall dependencies |
| `--skip-targets-install` | — | Skips installing rust toolchains via rustup |
| `-c, --config` | `<CONFIG>` | Config files / JSON strings to merge |

### ios dev

```text
Run your app in development mode on iOS with hot-reloading for the Rust code.
It makes use of the `build.devUrl` property from your `tauri.conf.json` file.
It also runs your `build.beforeDevCommand` which usually starts your frontend devServer.

When connected to a physical iOS device, the public network address must be used instead of `localhost`
for the devUrl property. Tauri makes that change automatically, but your dev server might need
a different configuration to listen on the public address. You can check the `TAURI_DEV_HOST`
environment variable to determine whether the public network should be used or not.

Usage: tauri ios dev [OPTIONS] [DEVICE] [-- <ARGS>...]

Arguments:
  [DEVICE]
          Runs on the given device name
  [ARGS]...
          Command line arguments passed to the runner. Use `--` to explicitly mark the start of the arguments. e.g. `tauri ios dev -- [runnerArgs]`

Options:
  -f, --features [<FEATURES>...]
          List of cargo features to activate
  -v, --verbose...
          Enables verbose logging
  -e, --exit-on-panic
          Exit on panic
  -c, --config <CONFIG>
          JSON strings or paths to JSON, JSON5 or TOML files to merge with the default configuration file

          Configurations are merged in the order they are provided, which means a particular value overwrites previous values when a config key-value pair conflicts.

          Note that a platform-specific file is looked up and merged with the default file by default (tauri.macos.conf.json, tauri.linux.conf.json, tauri.windows.conf.json, tauri.android.conf.json and tauri.ios.conf.json) but you can use this for more specific use cases such as different build flavors.
      --release
          Run the code in release mode
      --no-dev-server-wait
          Skip waiting for the frontend dev server to start before building the tauri application

          [env: TAURI_CLI_NO_DEV_SERVER_WAIT=]
      --no-watch
          Disable the file watcher
      --additional-watch-folders <ADDITIONAL_WATCH_FOLDERS>
          Additional paths to watch for changes
  -o, --open
          Open Xcode instead of trying to run on a connected device
      --force-ip-prompt
          Force prompting for an IP to use to connect to the dev server on mobile
      --host [<HOST>]
          Use the public network address for the development server. If an actual address it provided, it is used instead of prompting to pick one.

          This option is particularly useful along the `--open` flag when you intend on running on a physical device.

          This replaces the devUrl configuration value to match the public network address host, it is your responsibility to set up your development server to listen on this address by using 0.0.0.0 as host for instance.

          When this is set or when running on an iOS device the CLI sets the `TAURI_DEV_HOST` environment variable so you can check this on your framework's configuration to expose the development server on the public network address.

          [default: <none>]
      --no-dev-server
          Disable the built-in dev server for static files
      --port <PORT>
          Specify port for the built-in dev server for static files. Defaults to 1430

          [env: TAURI_CLI_PORT=]
      --root-certificate-path <ROOT_CERTIFICATE_PATH>
          Path to the certificate file used by your dev server. Required for mobile dev when using HTTPS

          [env: TAURI_DEV_ROOT_CERTIFICATE_PATH=]
  -h, --help
          Print help (see a summary with '-h')
  -V, --version
          Print version
```

| Option | Value | Description |
| --- | --- | --- |
| `[DEVICE]` | — | Runs on the given device name |
| `[ARGS]...` | — | Arguments passed to the runner after `--` |
| `-f, --features` | `[<FEATURES>...]` | List of cargo features to activate |
| `-e, --exit-on-panic` | — | Exit on panic |
| `-c, --config` | `<CONFIG>` | Config files / JSON strings to merge |
| `--release` | — | Run the code in release mode |
| `--no-dev-server-wait` | env `TAURI_CLI_NO_DEV_SERVER_WAIT` | Skip waiting for the frontend dev server |
| `--no-watch` | — | Disable the file watcher |
| `--additional-watch-folders` | `<ADDITIONAL_WATCH_FOLDERS>` | Additional paths to watch for changes |
| `-o, --open` | — | Open Xcode instead of trying to run on a connected device |
| `--force-ip-prompt` | — | Force prompting for an IP to use to connect to the dev server on mobile |
| `--host` | `[<HOST>]`, default none | Use the public network address for the dev server; sets `TAURI_DEV_HOST` |
| `--no-dev-server` | — | Disable the built-in dev server for static files |
| `--port` | `<PORT>`, env `TAURI_CLI_PORT` | Port of the built-in dev server. Defaults to 1430 |
| `--root-certificate-path` | `<ROOT_CERTIFICATE_PATH>`, env `TAURI_DEV_ROOT_CERTIFICATE_PATH` | Certificate file used by your dev server. Required for mobile dev when using HTTPS |

### ios build

Build your app in release mode for iOS and generate IPAs. It makes use of the `build.frontendDist` property from your `tauri.conf.json` file. It also runs your `build.beforeBuildCommand` which usually builds your frontend into `build.frontendDist`.

```text
Usage: tauri ios build [OPTIONS] [-- <ARGS>...]

Arguments:
  [ARGS]...
          Command line arguments passed to the runner. Use `--` to explicitly mark the start of the arguments. e.g. `tauri ios build -- [runnerArgs]`

Options:
  -d, --debug
          Builds with the debug flag
  -v, --verbose...
          Enables verbose logging
  -t, --target [<TARGETS>...]
          Which targets to build

          [default: aarch64]
          [possible values: aarch64, aarch64-sim, x86_64]
  -f, --features [<FEATURES>...]
          List of cargo features to activate
  -c, --config <CONFIG>
          JSON strings or paths to JSON, JSON5 or TOML files to merge with the default configuration file

          Configurations are merged in the order they are provided, which means a particular value overwrites previous values when a config key-value pair conflicts.

          Note that a platform-specific file is looked up and merged with the default file by default (tauri.macos.conf.json, tauri.linux.conf.json, tauri.windows.conf.json, tauri.android.conf.json and tauri.ios.conf.json) but you can use this for more specific use cases such as different build flavors.
      --build-number <BUILD_NUMBER>
          Build number to append to the app version
  -o, --open
          Open Xcode
      --ci
          Skip prompting for values

          [env: CI=]
      --export-method <EXPORT_METHOD>
          Describes how Xcode should export the archive.

          Use this to create a package ready for the App Store (app-store-connect option) or TestFlight (release-testing option).

          [possible values: app-store-connect, release-testing, debugging]
      --ignore-version-mismatches
          Do not error out if a version mismatch is detected on a Tauri package.

          Only use this when you are sure the mismatch is incorrectly detected as version mismatched Tauri packages can lead to unknown behavior.
  -h, --help
          Print help (see a summary with '-h')
  -V, --version
          Print version
```

| Option | Value | Description |
| --- | --- | --- |
| `[ARGS]...` | — | Arguments passed to the runner after `--` |
| `-d, --debug` | — | Builds with the debug flag |
| `-t, --target` | `[<TARGETS>...]`, default aarch64 | Which targets to build; possible values: aarch64, aarch64-sim, x86_64 |
| `-f, --features` | `[<FEATURES>...]` | List of cargo features to activate |
| `-c, --config` | `<CONFIG>` | Config files / JSON strings to merge |
| `--build-number` | `<BUILD_NUMBER>` | Build number to append to the app version |
| `-o, --open` | — | Open Xcode |
| `--ci` | env `CI` | Skip prompting for values |
| `--export-method` | `<EXPORT_METHOD>` | How Xcode should export the archive; possible values: app-store-connect, release-testing, debugging |
| `--ignore-version-mismatches` | — | Do not error out if a version mismatch is detected on a Tauri package |

### ios run

Run your app in production mode on iOS. It makes use of the `build.frontendDist` property from your `tauri.conf.json` file. It also runs your `build.beforeBuildCommand` which usually builds your frontend into `build.frontendDist`.

```text
Usage: tauri ios run [OPTIONS] [DEVICE] [-- <ARGS>...]

Arguments:
  [DEVICE]
          Runs on the given device name
  [ARGS]...
          Command line arguments passed to the runner. Use `--` to explicitly mark the start of the arguments. e.g. `tauri android build -- [runnerArgs]`

Options:
  -r, --release
          Run the app in release mode
  -v, --verbose...
          Enables verbose logging
  -f, --features [<FEATURES>...]
          List of cargo features to activate
  -c, --config <CONFIG>
          JSON strings or paths to JSON, JSON5 or TOML files to merge with the default configuration file

          Configurations are merged in the order they are provided, which means a particular value overwrites previous values when a config key-value pair conflicts.

          Note that a platform-specific file is looked up and merged with the default file by default (tauri.macos.conf.json, tauri.linux.conf.json, tauri.windows.conf.json, tauri.android.conf.json and tauri.ios.conf.json) but you can use this for more specific use cases such as different build flavors.
      --no-watch
          Disable the file watcher
      --additional-watch-folders <ADDITIONAL_WATCH_FOLDERS>
          Additional paths to watch for changes
  -o, --open
          Open Xcode
      --ignore-version-mismatches
          Do not error out if a version mismatch is detected on a Tauri package.

          Only use this when you are sure the mismatch is incorrectly detected as version mismatched Tauri packages can lead to unknown behavior.
  -h, --help
          Print help (see a summary with '-h')
  -V, --version
          Print version
```

| Option | Value | Description |
| --- | --- | --- |
| `[DEVICE]` | — | Runs on the given device name |
| `[ARGS]...` | — | Arguments passed to the runner after `--` |
| `-r, --release` | — | Run the app in release mode |
| `-f, --features` | `[<FEATURES>...]` | List of cargo features to activate |
| `-c, --config` | `<CONFIG>` | Config files / JSON strings to merge |
| `--no-watch` | — | Disable the file watcher |
| `--additional-watch-folders` | `<ADDITIONAL_WATCH_FOLDERS>` | Additional paths to watch for changes |
| `-o, --open` | — | Open Xcode |
| `--ignore-version-mismatches` | — | Do not error out if a version mismatch is detected on a Tauri package |

## Notes

- All iOS commands are only available on macOS hosts.
- The `ios` pages in the generated output already read `Usage: tauri ios ...`; other command pages are normalized from `pnpm-native run build`.
- The `ios run` help text for `[ARGS]...` says `tauri android build -- [runnerArgs]` (verbatim from the generated output).
- 2.13.0 (`tauri-cli` changelog): `tauri ios build` and `tauri ios dev` no longer require an iOS simulator runtime when the target is a device (the CLI checks the iPhoneOS SDK for device targets and still checks the simulator runtime for simulator targets); iOS builds no longer fail when the app version contains both a prerelease tag and build metadata; with App Store Connect API key authentication the entitlements of embedded app extensions (and other nested bundles such as watch apps and app clips) are preserved. Source: https://github.com/tauri-apps/tauri/blob/tauri-cli-v2.13.0/crates/tauri-cli/CHANGELOG.md (fetched 2026-12-10).
- Tauri CLI only (Rust core + system WebView). Not the Electron toolchain; see the electron skill for Electron. Xcode / App Store specifics belong to apple-distribution.
- 2.13.1: fixes the iOS build failing with `Arch specified by Xcode was invalid. 1 isn't a known arch` when `FORCE_COLOR` is set while generating or building the Xcode project; the generated build script no longer passes `${FORCE_COLOR}` to `tauri ios xcode-script`.
- Source: https://github.com/tauri-apps/tauri/blob/tauri-cli-v2.13.1/crates/tauri-cli/CHANGELOG.md (fetched 2026-12-23)

## Related

- [android](./android.md)
- [dev](./dev.md)
- [build](./build.md)
