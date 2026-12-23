# Bulk Suppressions

Source: https://knip.dev/features/bulk-suppressions

## Overview

Knip has a built-in suppression system to ignore reported issues. Useful when introducing Knip to a large, existing codebase, or to temporarily ignore specific issues. `knip --suppress-all` writes a `.knip-suppressions.json` baseline so you can focus on new issues or burn down the existing ones at your own pace.

## Signature / Usage

```sh
knip --suppress-all
```

- Only issue types whose rule is `error` are suppressed. A type set to `warn` is reported as usual, and its existing suppression entries are kept.
- Use existing scope flags like `--include`, `--exports` and `--workspace` to filter suppressions.
- Use separate `--suppressions-location` paths when runs in one mode analyze the same files differently because of config, export flags, tags or workspace selection.
- Upgrading Knip can change the findings. Review them and rerun `--suppress-all` in the upgrade pull request.

### Managing suppressions

Only `--suppress-all` and `--prune-suppressions` write to the suppressions file. Each prints one status line on success and exits 0 without an issue report. To apply fixes, run `--fix` in a separate command first. A regular `knip` run only reads the file.

When you fix an issue, a plain run reports its stale entry and exits 0 if nothing else fails. `--check-suppressions` makes stale entries fail the run. Run `knip --prune-suppressions` to remove them.

```
Suppressions file is out of date: 3 suppressions no longer apply. Rerun with `--prune-suppressions` to update it.
```

A prune only removes what the run analyzed. Under a scope flag such as `--workspace` or `--exports`, or a `--config` that covers part of the project, entries outside that scope are left untouched. Configurations that cover separate files can share one suppressions file. Entries are keyed by file path: moving or renaming a file makes its issues appear new and its old entries stale (edit the paths to keep annotations, or rerun `--suppress-all`). Entries for files that no longer exist are always pruned.

### Tackling suppressed issues

To reveal a subset of suppressed issues, combine `--no-suppressions` with one or more scope flags like `--include`, `--exports` or `--workspace`:

```sh
knip --no-suppressions --exports
```

To apply the available export fixes and then prune the resolved entries, run both commands:

```sh
knip --no-suppressions --exports --fix
knip --prune-suppressions
```

### CI

Run `knip --check-suppressions` in CI to fail on new issues or stale entries. Prune stale entries locally and commit the updated file with the fixes.

```sh
knip --check-suppressions
```

To fail a pull request that adds entries with `--suppress-all`, see Reject New Suppressions in CI.

### Editors and agents

By default, the editor extension, language server and MCP server apply the same suppressions file, and hand back the suppressed issues separately from the live ones. Only the CLI writes to the suppressions file.

To see suppressed issues as diagnostics in VS Code, set `knip.suppressions.enabled` to `false` and run `Knip: Restart`.

The JSON reporter carries the same split, in a `suppressed` array beside `issues`.

### Custom fields

Knip preserves fields it does not recognize, so you can annotate entries with a ticket, an owner or a date and they survive `--suppress-all` and `--prune-suppressions`. Knip attaches no meaning to them, but a preprocessor can. This one reports an entry again once its `until` date has passed, by moving it out of `suppressedIssues` and back into the report, which also makes the run fail:

```js title="expire-suppressions.js"
import { readFileSync } from 'node:fs';

const today = new Date().toISOString().slice(0, 10);

export default options => {
  const { suppressions } = JSON.parse(
    readFileSync('.knip-suppressions.json', 'utf8')
  );
  for (const [file, byType] of Object.entries(suppressions)) {
    for (const [type, entries] of Object.entries(byType)) {
      for (const [symbol, meta] of Object.entries(entries)) {
        if (!meta.until || meta.until > today) continue;
        const issue = options.suppressedIssues?.[type]?.[file]?.[symbol];
        if (!issue) continue;
        options.issues[type][file] ??= {};
        options.issues[type][file][symbol] = issue;
        delete options.suppressedIssues[type][file][symbol];
        options.counters[type]++;
        options.suppressedCount--;
      }
    }
  }
  return options;
};
```

```sh
knip --preprocessor ./expire-suppressions.js
```

### Suppressions file

The `.knip-suppressions.json` file is human-readable and git-friendly: sorted keys and one line per item.

```json title=".knip-suppressions.json"
{
  "version": 1,
  "suppressions": {
    "packages/ui/package.json": {
      "dependencies": {
        "lodash": {}
      }
    },
    "src/old-module.ts": {
      "files": {
        "src/old-module.ts": {}
      }
    },
    "src/utils/helpers.ts": {
      "exports": {
        "formatDate": {},
        "parseQuery": { "ticket": "ABC-123" }
      }
    }
  }
}
```

The default filenames are `.knip-suppressions.json`, `.knip-suppressions.production.json` (production mode) and `.knip-suppressions.strict.json` (strict mode). Use `--suppressions-location <path>` for a custom file path.

## Options / Props

| Flag | Description |
|------|-------------|
| `--suppress-all` | Write the suppressions file for all currently reported issues |
| `--prune-suppressions` | Remove entries that no longer apply |
| `--check-suppressions` | Fail if the suppressions file needs updating; writes nothing |
| `--suppressions-location` | Override the default suppressions file for this mode |
| `--no-suppressions` | Ignore the suppressions file |

## Notes

- Suppressions vs. JSDoc tags: the suppressions file is for bulk-ignoring existing issues when introducing Knip. For individual cases where you want to document why something is kept, prefer JSDoc tags like `@lintignore`, `@internal` or `@public` directly in the code (see JSDoc & TSDoc Tags). Additional fields in the JSON file are preserved.
- Suppressions vs. ignore patterns: use `ignore*` items for false positives (i.e. when Knip is wrong), use suppressions for actual issues you want to fix later. `ignore` patterns are nearly always a bad idea: they might hurt performance and hide issues you do want to know about.
- The five flags above were confirmed in the output of `npx knip@6.57.0 --help` (retrieved 2026-12-23).
- Source: https://knip.dev/features/bulk-suppressions (knip@6.57.0 docs, retrieved 2026-12-23)

## Related

- [Reject New Suppressions in CI](../guides/reject-new-suppressions.md)
- [CLI Arguments](../reference/cli.md)
- [Reporters & Preprocessors](./reporters.md)
- [Adopt Knip Gradually](../guides/adopt-gradually.md)
