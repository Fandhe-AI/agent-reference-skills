---
source: https://docs.expo.dev/more/expo-cli/
---

# Install

Commands to create a new project, install packages, and validate package versions.

## Create a new project (SDK 58)

```sh
npx create-expo-app@latest
```

Source: `https://docs.expo.dev/more/create-expo/`. `create-expo-app@latest` creates a project from the latest SDK template (SDK 58; npm `expo-template-default` `latest` = 58.0.41 on 2026-12-23). Forms for other package managers: yarn `yarn create expo-app`, pnpm `pnpm create expo-app`, bun `bun create expo`.

## Create with default options

```sh
npx create-expo-app@latest --yes
```

`--yes` creates the project with the default options.

## Create without installing dependencies

```sh
npx create-expo-app@latest --no-install
```

Skips installing npm packages, CocoaPods, and Swift packages.

## Create without generating AGENTS.md

```sh
npx create-expo-app@latest --no-agents-md
```

By default, AGENTS.md is generated (and .claude/settings.json as well when Claude Code is detected).

## Create from an example project

```sh
npx create-expo-app --example with-router
```

With `--example` alone, you choose interactively from the list in expo/examples.

## Install a library

```sh
npx expo install expo-camera
```

Replacement for `npm install`. Picks the version compatible with your `react-native` version. To install several at once: `npx expo install typescript expo-sms`.

## Pass arguments to the package manager

```sh
yarn expo install typescript -- -D
```

Everything after `--` is passed to the underlying package manager (the above is equivalent to `yarn add typescript -D`).

## Specify the package manager explicitly

```sh
npx expo install expo-camera --npm
```

Use `--bun` / `--npm` / `--pnpm` / `--yarn`. When omitted, the package manager is detected from the lockfile.

## Validate installed package versions

```sh
npx expo install --check
```

Lists packages with mismatched versions and, locally, prompts you to fix them. In CI, it exits with a non-zero code.

## Validate specific packages only

```sh
npx expo install react-native expo-sms --check
```

## Automatically fix mismatches

> **Warning**: This rewrites `package.json` and the lockfile. Commit or stash your working tree first, and run it on a throwaway branch.

```sh
npx expo install --fix
```

Unlike `--check`, it always fixes mismatches regardless of the environment.

## Validate in CI

```sh
CI=1 npx expo install --check
```

Fails if there are outdated packages (official example).
