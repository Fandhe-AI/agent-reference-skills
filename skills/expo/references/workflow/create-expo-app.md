---
source: https://docs.expo.dev/more/create-expo/
---

# create-expo-app

Command-line tool to create and set up a new Expo and React Native project, with templates.

## Signature / Usage

```sh
# npm
npx create-expo-app@latest

# yarn
yarn create expo-app

# pnpm
pnpm create expo-app

# bun
bun create expo
```

## Options / Props

| Option | Description |
| --- | --- |
| `--yes` | Uses the default options to create a new project. |
| `--no-install` | Skips installing npm packages, CocoaPods, or Swift packages. |
| `--swiftpm` | iOS: use Swift Package Manager instead of CocoaPods (preview). Requires React Native 0.88 or later. |
| `--no-agents-md` | Skips generating **AGENTS.md** and **.claude/settings.json**. By default **AGENTS.md** is generated (pointing to versioned Expo docs matching the project's SDK); when Claude Code is installed, **.claude/settings.json** is also generated. |
| `--template` | Select a template (e.g. `--template default`). |
| `--example` | Initialize from an example in `expo/examples`. `npx create-expo-app --example` lists examples; `--example with-router`; `--example with-react-navigation`. |
| `--version` | Prints the version number and exits. |
| `--help` | Prints the list of available options and exits. |

Templates:

| Template | Description |
| --- | --- |
| `default` | Default template for multi-screen apps. Includes Expo CLI, Expo Router, TypeScript configuration. |
| `blank` | Minimum required npm dependencies without navigation. |
| `blank-typescript` | Blank template with TypeScript. |
| `tabs` | File-based routing with Expo Router and TypeScript. |
| `bare-minimum` | Blank template with native directories (**android**, **ios**) generated; runs `npx expo prebuild` during setup. |

## Notes

- `create-expo-app@latest` without `--template` creates a project from the latest SDK template (SDK 58 while `expo` latest is 58.x; verified: npm `expo-template-default` dist-tag `latest` = `sdk-58` = 58.0.41 on 2026-12-23). The earlier SDK 58 transition note (default was SDK 57; pass `--template default@sdk-58`) no longer applies. To create a project for another SDK, pass `--template default@sdk-<N>`.
- The app name entered at the prompt is also used as the app config `name`.
- Package managers: npm (Expo Build default if **package-lock.json**), Yarn 1 (**yarn.lock**), Yarn 2+ (uses `nodeLinker: node-modules` in **.yarnrc.yml**; on Expo Build set `corepack: true` in the build profile of **eas.json** and pin `packageManager` in **package.json**), pnpm (`nodeLinker: hoisted` by default in **pnpm-workspace.yaml**; SDK 54 and later support isolated installations, so the setting can be deleted), Bun (see the Using Bun guide).
- Migrating between package managers requires manually carrying out the extra configuration, including for Expo Services.
- Distinct from React itself and from React Native core components (View, Text, FlatList); see the react / react-native skills for those.
- The official page on main commit 6c77f16 documents Swift Package Manager as the default for new projects, with a `--cocoapods` option to opt out. `--cocoapods` is not in the published `create-expo` 5.1.11 build, where the opt-in is `--swiftpm`; the table above follows the published help text for `--no-install` and `--swiftpm`.
- Versions checked 2026-12-23 (`create-expo-app` 5.0.0, a wrapper around `create-expo`; `create-expo` 5.1.11). The official page was compared between main commits baaa7e6 (2026-12-10 fetch) and 6c77f16: only `--no-install` and `--cocoapods` changed, as described above.

```yaml
nodeLinker: node-modules
```
- Source: https://docs.expo.dev/more/create-expo/ (docs/pages/more/create-expo.mdx at main commit 6c77f16 (retrieved 2026-12-23)); the docs now say "Expo Build" / "Expo Services" (formerly "EAS"). The `--template default@sdk-58` flag and the SDK 58 transition note were removed from the official commands.

## Related

- [Expo CLI](./expo-cli.md)
- [Develop an app with Expo](./workflow-overview.md)
