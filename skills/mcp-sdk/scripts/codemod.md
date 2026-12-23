# Codemod

Moves TypeScript or JavaScript code from `@modelcontextprotocol/sdk` (v1) to the v2 packages.

> **Warning**: The codemod rewrites source files in place and edits the nearest `package.json`. Commit or stash your work first, and do a dry run.

## Check the working tree

Adapted (not in the official docs): the docs ask for a clean working tree without giving a command.

```bash
git status --short
```

## Preview the changes

Adapted (not in the official docs): the official command with the `--dry-run` and `--verbose` flags from the CLI source.

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 . --dry-run --verbose
```

## Apply the changes

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .

# or a single source file (manifest changes are reported, not applied)
npx @modelcontextprotocol/codemod@latest v1-to-v2 src/server.ts
```

## Find what is left to do by hand

```bash
grep -rn '@mcp-codemod-error' .
```

## Flags

| Flag | Meaning |
| --- | --- |
| `-d, --dry-run` | Preview the changes without writing files |
| `-t, --transforms <ids>` | Run only these transforms (comma-separated) |
| `-v, --verbose` | Show detailed per-change output |
| `--ignore <patterns...>` | Extra glob patterns to skip. Takes several values, so put it after the target |
| `--list` | List the available transforms |

Transform ids: `imports`, `symbols`, `removed-apis`, `mcpserver-api`, `handlers`, `schema-params`, `context`, `completable-nesting`, `mock-paths`.

## Notes

- Afterwards, run your package manager's install, type-check the project, and run your formatter. The codemod does not reformat code.
- Flags checked against 2.6.0; `@latest` may be newer.
- The codemod covers the v1 to v2 API only. It does not adopt the `2026-07-28` protocol revision.
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/packages/codemod/README.md (pinned to v2.6.0, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/packages/codemod/src/cli.ts (pinned to v2.6.0, retrieved 2026-12-23)
