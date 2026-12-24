# Upgrade

Vercel CLI 本体のアップグレード・自動更新管理

## CLI のアップグレード

インストールに使われたパッケージマネージャーを検出し、最新版へアップグレード。

```sh
vercel upgrade
```

グローバルのパッケージマネージャーによるインストールを検出できない場合はエラー終了する。その場合はインストールに使ったパッケージマネージャーで更新する。

## 実行内容のプレビュー

実際には変更を加えず、実行されるコマンドのみ表示。

```sh
vercel upgrade --dry-run
```

## バージョンの指定

完全な `major.minor.patch` で指定してインストール。

```sh
vercel upgrade 59.11.7
```

パッケージマネージャーの設定（最小リリース経過日数など）が許す最新リリースをインストール。

```sh
vercel upgrade latest
```

## 最小リリース経過日数チェックのバイパス

npm / pnpm の最小リリース経過日数の設定で最新版が止められている場合に、チェックを飛ばして最新版をインストール（npm / pnpm のみ。以降の手動アップグレードでも記憶される）。

```sh
vercel upgrade --bypass-min-release-age
```

チェックを元に戻す（設定のみ変更し、アップグレードは実行しない）。

```sh
vercel upgrade --no-bypass-min-release-age
```

## 自動更新の有効化・無効化

設定のみを変更し、アップグレードは実行しない。

```sh
vercel upgrade --autoupdate
```

```sh
vercel upgrade --no-autoupdate
```

## バージョンの確認・切り替え

`use` は standalone installer が必要。`vercel version --json` は更新確認のキャッシュも返す。

```sh
vercel version --json
vercel version list --json
vercel version use latest
```

standalone 版は利用中に 30 分ごとに新版を確認し、通知は 1 日 1 回まで（69.5.0 以降）。自動インストールは `vercel upgrade --autoupdate` の明示が必要。

## ネイティブバイナリ

`vercel upgrade --enable-binary` / `--disable-binary` は vercel@65.4.0 で削除された（リリースノート）。ネイティブバイナリは macOS / Linux x64・arm64 で既定の実行形態で、vercel@66.0.0 以降は JS CLI へのフォールバックがない。起動できない場合は理由と対処がエラーに表示される。解消しない場合は `vercel@65.16.0`（JS CLI にフォールバックする最後のリリース）の導入がエラーで案内される。

`@vercel/vc-native` を直接インストールしている場合は、アップグレード前に `vercel` へ移行する（[install.md](./install.md) 参照）。

## アップグレード計画を JSON で取得

`--dry-run` を暗黙的に含む（実際のアップグレードは行われない）。

```sh
vercel upgrade --json
```

## Notes

- Source: https://vercel.com/docs/cli/upgrade (last verified 2026-12-24)
- Source: https://vercel.com/docs/cli/version (last verified 2026-12-24)
- Source: https://vercel.com/docs/cli/release-notes (last verified 2026-12-24)
