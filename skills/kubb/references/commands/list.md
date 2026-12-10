# kubb list

現在のプロジェクトにインストールされた Kubb extension、registry が pin するバージョン、更新の有無を表示するコマンド。引数・オプションは無い。

## Signature / Usage

```shell
kubb list
```

```text
ID                    PACKAGE                    INSTALLED  REGISTRY  UPDATE
kubb-labs/plugin-ts   @kubb/plugin-ts            5.4.2      5.4.4     yes
kubb-labs/plugin-zod  @kubb/plugin-zod           5.4.4      5.4.4     no
-                     @acme/kubb-plugin-graphql  1.0.0      -         no
```

## Columns

| Name | Description |
| --- | --- |
| `ID` | registry id。registry に載っていないパッケージは `-` |
| `PACKAGE` | npm パッケージ名 |
| `INSTALLED` | インストール済みバージョン。未インストールは `-` |
| `REGISTRY` | registry が pin するバージョン。registry に載っていなければ `-` |
| `UPDATE` | インストール済みが pin より古い、または不明なら `yes`。`kubb update` でインストールする |

## Environment variables

| Name | Default | Description |
| --- | --- | --- |
| `KUBB_REGISTRY` | `https://kubb.dev/registry` | 読み込む registry のベース URL |

## Notes

- 対象は、カレントディレクトリの `package.json` の `dependencies` / `devDependencies` にあるパッケージのうち、有効な `kubb-extension.json` を同梱するか registry に載っているもの。
- `kubb` に同梱される extension（`@kubb/adapter-oas`、`@kubb/plugin-barrel` 等）は `package.json` に直接記載されている場合のみ表示される。
- registry が読めない場合は `Showing installed extensions only: <reason>` を表示し、manifest を同梱するパッケージのみ一覧する。何も見つからなければ `No installed extensions found.`
- Exit code 1: when `KUBB_REGISTRY` is neither an `https://` URL nor an `http://` URL for `localhost` / `127.0.0.1` / `[::1]`. Exit code 2: unknown flag. The command does not fail when the registry cannot be reached (exit code 0).
- Migration (5.20 → 5.40): No change to the behavior on this page since 5.20.0 could be confirmed (the changelog has no `kubb list` entry). That `http://` for `KUBB_REGISTRY` is limited to loopback, and exit code 2, are as described in the 5.40.0 docs.
- Source: https://kubb.dev/docs/5.x/reference/commands/list (kubb@5.40.0, docs/5.x/reference/commands/list.md, retrieved 2026-12-10)

## Related

- [update](./update.md)
- [add](./add.md)
