# Kubb Studio

Connects a local project that has a `kubb.config.ts` to Kubb Studio (https://kubb.studio) so generated code can be reviewed from the browser. `kubb studio start` connects the project as a runner and pairs it if needed. Studio sends jobs, and Kubb runs on your own machine.

## Signature / Usage

Run in the project folder:

```shell
kubb studio start
```

Approve the pairing code in Studio and answer the permission prompts. The connection runs in the background, so select the runner in Studio and generate. Each project folder is paired as a separate runner. `kubb studio stop` ends the connection, and `kubb studio run` keeps the connection in the terminal.

生成ファイルの内容・差分の表示とディスクへの書き込み:

```shell
kubb studio --allow-read --allow-write
```

バックグラウンド接続:

```shell
kubb studio start --allow-read   # pair if needed, then connect in the background
kubb studio list                 # check that the worker is connected
kubb studio stop                 # end the background connection
```

## Options / Props

`kubb studio` requires Kubb 5.30.1 or later, and Studio rejects older runners. Choosing a runner:

| Runner | Runs on | Use it for |
|--------|---------|------------|
| `kubb studio start` | Your own machine | Your own project |
| Docker runner (https://hub.docker.com/r/kubblabs/kubb-runner) | Your own infrastructure | Permanent team connection. An organization admin approves the pairing code |
| Browser sandbox | Browser | Quick trial without an account. The spec stays on your device |
| `kubb studio build` | CI | Package per pull request ([ci.md](./ci.md)) |

The Docker image starts with an empty plugin list, so install the extensions the project needs before generating (Docker runner setup: https://github.com/kubb-labs/kubb/tree/main/docker/runner). To drive Kubb from an MCP client such as Claude with a paired runner, see [studio (ai)](../ai/studio.md).

All permissions are off by default. Without permissions, Studio sees only file paths, progress, and per-file hashes of generated files, and the runner does not upload the local spec. The CLI remembers the answers per project.

| Flag | Lets Studio |
|------|-------------|
| `--allow-read` | Read the contents and diffs of generated files |
| `--allow-read-input` | Read the input spec parsed by Kubb |
| `--allow-write` | Write generated files to the output folder |
| `--allow-exec` | Run the formatter, linter, and `output.postGenerate`. `--allow-write` is also required |

See [permissions](../reference/permissions.md) for all flags, including `--allow-config-edit`.

## Notes

- Source: https://kubb.dev/docs/5.x/integrations/studio (kubb@5.40.0 docs/5.x/integrations/studio.md, retrieved 2026-12-10)
- Migration (5.20 → 5.40): Studio terminology changed from agent to runner and from `snapshot` to `build` (`kubb studio build`) (5.34.0, #4918). `kubb studio login` / `logout` became `pair` / `unpair`, `connect` became `run` / `start`, and `status` became `list` (official pages from 5.34.0; the handling of the old names is not confirmed officially). `--allow-read-ast` was renamed to `--allow-read-input`, `--allow-install` to `--allow-add`, and `--allow-save-input` to `--allow-input-edit` (confirmed in `renamedStudioPermissions` of `@kubb/cli` 5.40.0; the old flags still work, are hidden from help, and print a deprecation warning). `--allow-file-refs` was removed in 5.29.0 and replaced by `security` (#4842). The minimum version for `kubb studio` rose from 5.11.6 to 5.30.1 (docs diff). The Docker image changed from `kubblabs/kubb-agent` to `kubblabs/kubb-runner`
- `--allow-add` / `--allow-update` / `--allow-remove` (extension `kubb add` / `kubb update` / `kubb remove`) and `--allow-config-edit` / `--allow-input-edit` are not in this page's table; they are in the table of [permissions](../reference/permissions.md)
- Removed upstream (5.20 → 5.40): the "Publishing an AI plugin (Pro plan)" section in the 5.20 page (steps to turn an Agent's OpenAPI spec into a plugin for Claude Code / Cursor / Codex and distribute it through Studio's plugin marketplace) is absent from `integrations/studio.md` in 5.40.0, and the word `marketplace` does not appear anywhere in the 5.40.0 docs. The changelog has no record either, and it is not confirmed officially in which version it was removed or whether the feature still exists on the Studio side. The section is not kept in this page (see the 5.20.0 docs for the old content). The changelog's removal of `kubb mcp` / the Claude Code plugin (#4895) is a separate matter
- Generation runs in your own environment. What Studio receives is the plugin configuration, project paths, progress, paths of generated files, and the hash of each file. The local spec is not uploaded
- Without `--allow-write`, Kubb stages generated files in a temporary folder and does not change the output folder. With `--allow-read`, Studio opens the existing output before generation, so line comments and the HTML preview are usable right away. Later generations are compared against the previous one. The runner keeps the most recent generations in `node_modules/.cache/kubb`; for the limits see [Environment variables](https://kubb.dev/docs/5.x/reference/commands#environment-variables)
- In environments without a TTY, permission prompts are skipped, so pass the needed flags. CI does not pair either, so use `kubb studio build` with a CI API key
- Build from Studio: you can have a connected runner build a package. The runner builds the same way as `kubb studio build` in CI. `--allow-write` and `@kubb/build` are required, and the formatter, linter, and `output.postGenerate` run only with `--allow-exec`. `kubb studio` loads `@kubb/build` from the project, so add it with `npm i -D @kubb/build` as a devDependency of the same version as `kubb` (without it, it fails with `Missing dependency: @kubb/build`). A Docker runner builds only if the image contains `@kubb/build`; otherwise it refuses with the same message. The runner holds no long-lived key; as with OIDC in GitHub Actions, Studio sends a short-lived per-run ID token, the runner exchanges it for a CI key valid only for that run, and Studio revokes it when the run ends
- 本ページは Studio へ接続する CLI 連携。Claude Code 側の Kubb プラグイン（`/kubb:*` コマンド）は [claude.md](../ai/claude.md)

## Related

- [overview.md](./overview.md)
- [ci.md](./ci.md)
- [claude.md](../ai/claude.md)
- [permissions](../reference/permissions.md)
