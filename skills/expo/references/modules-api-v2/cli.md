---
source: https://docs.expo.dev/modules/v2/reference/cli/
---

# Expo Modules API 2.0: CLI (expo-modules)

> **Warning**: Expo Modules API 2.0 is in beta and available in **SDK 59 and later**. Its API can still change.

The `expo-modules` command comes with the `expo` package. Run it in the module directory.

## Signature / Usage

```sh
npx expo-modules --help
```

### Generate TypeScript types

```sh
npx expo-modules typegen
```

`typegen` reads the Swift sources (`@ExpoModule`, `@SharedObject`, `@JSClass`, `@Record`, `@Union`, `Enumerable` enums), not Kotlin, and writes **src/native.types.ts** (marked `@generated`; edit only the doc comments).

### Check the types in CI

Adapted (not in the official docs): the GitHub Actions are pinned to commit SHAs instead of the mutable `v5` / `v6` tags.

```yaml .github/workflows/native-types.yml
name: Native types
on: pull_request
jobs:
  typegen:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@fbc6f3992d24b796d5a048ff273f7fcc4a7b6c09 # v5.1.0
      - uses: actions/setup-node@249970729cb0ef3589644e2896645e5dc5ba9c38 # v6.5.0
        with:
          node-version: 24
          cache: npm
      - run: npm ci
      - run: npx expo-modules typegen --check
```

### Expand and check the Swift macros

Both work without a build and exit with code 1 on errors.

```sh
npx expo-modules swift:expand ios/MyModule.swift
# Only one member
npx expo-modules swift:expand --symbol MyModule.greet ios/MyModule.swift
```

```sh
npx expo-modules swift:check
npx expo-modules swift:check --symbol MyModule.greet ios
```

```sh
npx expo-modules swift:check --fix ios
```

## Options / Props

| Option | Command | Description |
| --- | --- | --- |
| `[packageDir]` | `typegen` | Module directory (default: current) |
| `-o`, `--out <path>` | `typegen` | Output file (default **src/native.types.ts**) |
| `--check` | `typegen` | Don't write; exit 1 when missing, out of date, or no longer necessary |
| `--scanner <path>` | all three | Scanner executable to use |
| `--symbol <name>` | `swift:expand`, `swift:check` | Only one type or member (repeatable) |
| `--json` | `swift:expand`, `swift:check` | JSON report; exit code 0 even with errors |
| `--fix` | `swift:check` | Apply Fix-Its in place, then recheck (not with `--json`) |

## Notes

- `swift:check --fix` is in `expo-modules-cli` 0.6.0 (SDK 59) and later; 0.5.0, the version SDK 58 depends on, has `typegen`, `swift:expand`, and `swift:check` without it (checked against the published tarballs).
- `typegen`, `swift:expand`, and `swift:check` run an executable from `expo-modules-macros` (macOS, Linux, Windows; x64 and arm64). Keep optional dependencies enabled; on Linux it needs glibc 2.34+ (not Alpine). `swift:expand` / `swift:check` need `expo-modules-macros` 0.27.0+.
- `typegen` replaces only files it generated, deletes the file when the module exports nothing, keeps doc comments, and writes `unknown` (with a warning) for types without a TypeScript equivalent. The default export uses `requireOptionalNative` and is `null` on Android, web, and local modules.
- The DSL mock generator doesn't generate mocks for `@JS` members.
- Source: https://docs.expo.dev/modules/v2/reference/cli/ (docs/pages/modules/v2/reference/cli.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Get started](./get-started.md)
- [Type generation reference (DSL)](../modules-api/type-generation-reference.md)
