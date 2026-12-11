# Permissions

The mechanism by which [Kubb Studio](https://kubb.studio) is allowed, one capability at a time, to act on the machine that runs `kubb studio`. A flag grants one permission per machine. The runner reports its own permissions when it connects and enforces them itself, so Studio cannot enable them from its side.

## Signature / Usage

```shell
npx kubb studio start --allow-read --allow-write
```

- Permissions are off by default. For any you did not pass as a flag, the CLI asks once per project
- Outside an interactive terminal nothing is asked, so pass the flags the run needs
- Each permission includes the `kubb.config.ts` changes that the action itself needs. `--allow-config-edit` covers every other config edit from the Studio editor (changing plugin options, adding a plugin, and so on)
- Which files and hosts a spec may read is decided by [security](./security.md) in `kubb.config.ts`

## Options / Props

### Flags

| Flag | Lets Studio |
|------|-------------|
| `--allow-read` | Read the contents of generated files |
| `--allow-read-input` | Read the parsed input spec (the Kubb AST) and the OpenAPI document it was generated from |
| `--allow-write` | Write generated files to disk |
| `--allow-config-edit` | Change the plugin options in `kubb.config.ts` |
| `--allow-add` | Add an extension, and the runtime libraries it lists, with `kubb add` (also added to `kubb.config.ts`) |
| `--allow-update` | Update an extension, and install the runtime libraries it lists, with `kubb update` (does not change the config) |
| `--allow-remove` | Remove an extension with `kubb remove` (also removed from `kubb.config.ts`) |
| `--allow-input-edit` | Save an input spec sent by `kubb studio push` or the Studio editor, and point `input` at it |
| `--allow-exec` | Run formatters, linters and `output.postGenerate` |

### What each permission changes

- Without `--allow-read`, generation and reporting of file paths still happen, but Studio cannot show the contents
- With `--allow-read`, existing files in `output.path` are loaded on connect, so you can view them before **Generate**
- `--allow-config-edit` includes plugin options. Studio cannot change the `security` option with any permission
- `--allow-input-edit` saves the input spec Studio sends and points `input` at it. A pasted document is saved as `openapi.yaml` (`openapi.json` for JSON, and `openapi-<entry>` for later config entries). A URL or git file goes into `input` as it is, unless the host is not public, such as `localhost`
- The runner keeps recent generations up to `KUBB_RUNNER_MAX_GENERATIONS`, and the first output has a separate budget. Output that has not changed keeps its ID across reconnects

## Notes

- Source: https://kubb.dev/docs/5.x/reference/permissions (kubb@5.40.0, docs/5.x/reference/permissions.md, retrieved 2026-12-10)
- The old flags `--allow-install` / `--allow-save-input` / `--allow-read-ast` keep working, and the CLI prints a deprecation warning that names the new flag (stated in the official docs). Confirmed in `renamedStudioPermissions` in `dist/shared-*.js` of `@kubb/cli` 5.40.0: `allowInstall` → `allowAdd`, `allowSaveInput` → `allowInputEdit`, `allowReadAst` → `allowReadInput`. The old flags do not appear in help, and answers saved under the old names remain valid
- Migration (5.20 → 5.40): the 5.20 page used `--allow-install` / `--allow-save-input` / `--allow-read-ast`. The new names are `--allow-add` (formerly `--allow-install`), `--allow-input-edit` (formerly `--allow-save-input`) and `--allow-read-input` (formerly `--allow-read-ast`). `--allow-update` / `--allow-remove` keep the same names. The renames from 5.35 on are not in the docs changelog (which ends at v5.34.0); they come from the docs diff 5.20 → 5.40 and the `@kubb/cli` dist. `--allow-file-refs` was removed in 5.29.0 and replaced by the `security` option (#4842)
- Migration (5.20 → 5.40): Kubb Studio calls an agent a runner. The `Agent*` exports were renamed to `Runner*`, and `KUBB_AGENT_MAX_GENERATIONS` to `KUBB_RUNNER_MAX_GENERATIONS`. To upgrade, rename the environment variable and redo `kubb studio pair` in each project (#4918, 5.34.0)
- Removing a permission later: flags only add, and `pair` resets the saved permissions. To remove one, run `kubb studio permissions` and restart the running connection (it still holds the old permissions). Restart with the same `--url` and `--config`, and without the `--allow-*` flag for that permission (passing it grants it again)
- A hosted (managed) runner keeps the permissions it was given at start

## Related

- [security](./security.md)
- [configuration](./configuration.md)
- [studio (integrations)](../integrations/studio.md)
