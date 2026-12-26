# cli

Kubb CLI の全コマンドと主なオプション（kubb 5.43.0 基準、last verified 2026-12-26）。

## バージョン・ヘルプ

```sh
kubb --version
kubb --help
kubb add --help
```

引数なしの `kubb` は `kubb generate` と同じ。

## `kubb init`: プロジェクトの初期化

```sh
npx kubb init
npx kubb init --yes
npx kubb init --yes --input ./openapi.yaml --plugins ts,zod --output src/api
```

`--yes` / `-y`、`--input` / `-i`、`--output` / `-o`、`--plugins`、`--dry-run`。`--yes` は既存の `kubb.config.ts` を上書き。

## `kubb generate` / `kubb validate`: 生成と検証

```sh
kubb generate
kubb generate ./petStore.yaml
kubb validate ./petStore.yaml
```

`generate` のオプションは [generate.md](./generate.md)。`validate` は `--config` / `-c` のみ。

## `kubb add` / `kubb update` / `kubb remove`: 拡張の管理

```sh
kubb add
kubb add plugin-ts plugin-zod
kubb add plugin-zod --dry-run
kubb update --dry-run
kubb update plugin-zod plugin-ts --yes
kubb remove plugin-zod --no-uninstall
```

| コマンド | オプション |
| --- | --- |
| `add` | `--config` / `-c`、`--yes` / `-y`、`--no-install`、`--dry-run` |
| `update` | `--yes` / `-y`、`--dry-run` |
| `remove` | `--config` / `-c`、`--yes` / `-y`、`--no-uninstall`、`--dry-run` |

- `add` は指定した id のみ追加。不足する必須プラグインは警告のみ。
- `update` は `kubb.config.ts` を変更せず再生成もしない。続けて `kubb generate` を実行する。
- 拡張の検索は [registry](https://kubb.dev/extensions)。

## `kubb studio`: Kubb Studio への接続

```sh
kubb studio start --allow-read --allow-write
kubb studio run
kubb studio stop
kubb studio pair
kubb studio unpair
kubb studio list
kubb studio permissions
```

権限フラグ（`start` / `run` / `pair`、すべて既定オフ）: `--allow-read`、`--allow-read-input`、`--allow-write`、`--allow-config-edit`、`--allow-add`、`--allow-update`、`--allow-remove`、`--allow-input-edit`、`--allow-exec`。詳細は公式の [Permissions](https://kubb.studio/docs/runners/permissions)。

> **警告**: `--allow-write` / `--allow-config-edit` / `--allow-add` / `--allow-update` / `--allow-remove` / `--allow-input-edit` / `--allow-exec` は Studio にローカルのファイル書き込み・設定変更・パッケージ操作・コマンド実行を許可する。信頼できるプロジェクトでのみ付与する。

`build` と `push` は `KUBB_TOKEN` に入れるキーの種別が異なる（いずれもシークレットから渡し、コマンドに直書きしない）。

build（`KUBB_TOKEN` はプロジェクトの CI トークン）。前提として `@kubb/build` を `kubb` と同じ版で追加する:

```sh
npm i -D @kubb/build
kubb studio build --json
```

push（`KUBB_TOKEN` は `runner:push` を持つ organization の `api` キー。CI キーは使えない）:

```sh
kubb studio push ./openapi.yaml --runner "${KUBB_RUNNER_ID}"
```

## 削除されたコマンド

`kubb search` / `kubb list`（5.41.7）、`kubb self-update`（5.41.6）、`kubb mcp`（5.32.0）は存在しない。Kubb の更新はパッケージマネージャーで行う。
