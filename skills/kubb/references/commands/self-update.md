# kubb self-update

`kubb self-update` は Kubb CLI を npm の最新版へ更新するコマンド。Kubb をインストールしたパッケージマネージャー（`npm` / `pnpm` / `yarn` / `bun`）を自動で使う。

## Signature / Usage

```shell
kubb self-update
```

```text
◇  Installed kubb v5.34.0 with pnpm in 4.2s
└  Updated Kubb v5.14.2 → v5.34.0
```

新しい版があるとき、`generate` と `self-update` 以外のコマンドは stderr に次の行で終わる。

```text
Update available: v5.14.2 → v5.34.0. Run kubb self-update to update.
```

確認のタイミングは Diagnostics の Update check を参照（公式 `/docs/5.x/reference/diagnostics#update-check`）。

## Options / Props

| Name | Default | Description |
| --- | --- | --- |
| `--dry-run` | `false` | インストールコマンドを表示するだけで実行しない |

### How Kubb finds the install

実行中の `kubb` のパスを読み、同じパッケージ（`kubb` または `@kubb/cli`）を更新する。

| Installed with | What `self-update` runs |
| --- | --- |
| `npm install -g` | `npm i -g kubb@latest` |
| `pnpm add -g` | `pnpm add -g kubb@latest` |
| `yarn global add` | `yarn global add kubb@latest` |
| `bun add -g` | `bun add -g kubb@latest` |
| プロジェクトの dependency | `kubb` を載せる最寄りの `package.json` に、プロジェクトのパッケージマネージャーで `kubb@latest` をインストール |
| Volta | 何もしない。実行すべき `volta install kubb@latest` を表示 |
| `npx` / `pnpm dlx` / `yarn dlx` / `bunx` | 何もしない。実行すべき `npx kubb@latest` を表示 |

プロジェクトの dependency では `packageManager` フィールドまたはその `package.json` 以上のロックファイルからパッケージマネージャーを読む（monorepo ではリポジトリのもの）。pnpm のワークスペースルートでは `-w`、Yarn 1 のワークスペースルートでは `-W` を足す。プロジェクト更新後は `kubb update` で extension も更新する。

### Exit codes

| Code | When |
| --- | --- |
| `0` | 更新した、既に最新、または実行すべきコマンドを表示した |
| `1` | npm に到達できない、インストール失敗、またはプロジェクトインストールで Kubb を載せる `package.json` が無い |
| `2` | 未知のフラグ |

## Notes

- Migration (5.20 → 5.40): `kubb self-update` は changelog（5.21.0〜5.34.0）に導入の記録が無く、5.20.0 の `commands/` に対応ページも無かった。導入バージョンは公式未確認。
- Source: https://kubb.dev/docs/5.x/reference/commands/self-update （kubb@5.40.0 の docs/5.x/reference/commands/self-update.md、取得日 2026-12-10）

## Related

- [update](./update.md)
- [init](./init.md)
