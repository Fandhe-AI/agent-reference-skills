# Entry Files

Source: https://knip.dev/explanations/entry-files

## Overview

Entry files are starting points for Knip to determine which files are used. More entry files lead to increased codebase coverage and more dependency discovery.

## Default Entry File Patterns

```json
{
  "entry": [
    "{index,cli,main}.{js,cjs,mjs,jsx,ts,cts,mts,tsx}",
    "src/{index,cli,main}.{js,cjs,mjs,jsx,ts,cts,mts,tsx}"
  ],
  "project": ["**/*.{js,cjs,mjs,jsx,ts,cts,mts,tsx}!"]
}
```

Custom `entry` and `project` values replace these defaults (not merge). Entry files from the other places on this page are still added.

## Plugins

Plugins automatically contribute additional entry files. Enabling Remix, Storybook, Vitest plugins adds their respective entry files.

## package.json

Knip examines these fields for entry points:

- `main`, `module`, `browser`, `bin`, `types`, `typings` and `exports`

These are added even when `entry` is customized. The targets of a key in the `imports` field (subpath imports) are entry files only when the key is imported somewhere; otherwise the key is reported as an unused subpath. With `includeSubpathExports` the same applies to the `exports` field. Additionally, npm scripts are parsed to identify entry files and dependencies through the script parser.

## Gitignore

Files listed in `.gitignore` are not added as entry files by default, with two exceptions: files that match a pattern in the top-level `entry` option, and files that a plugin's `entry` option names by their literal path, such as `generated/main.ts`. Use the `--no-gitignore` flag on the CLI to disable this behavior.

Knip applies the rules in `.gitignore` files and `.git/info/exclude` itself. The global excludes file is not read, and matching is case-sensitive. A tracked file that matches a rule is ignored too. A dependency used only in ignored files is reported as unused, unless one of those files is imported, directly or indirectly, from an entry file.

## Notes

- Source: https://knip.dev/explanations/entry-files (knip@6.58.0 docs, retrieved 2026-12-26)

## Related

- Configuring project files guide
- Script parser feature
