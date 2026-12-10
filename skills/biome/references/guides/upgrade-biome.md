# Upgrade Biome

Source: https://biomejs.dev/installation/upgrade-biome

Biome を新しい版へ上げる手順、メジャーごとのアップグレードガイド、リリース種別（patch / minor / major）で何が変わり得るか。リリースごとの変更は `internals/changelog.md`、版固定の理由とリリース種別の詳細は `internals/versioning.md` を参照。

## Signature / Usage

### Upgrade via CLI

1. インストールに使った方法と同じ方法で最新版を入れる（パッケージマネージャーでは版を固定する。standalone は `biome upgrade`）:

```bash
npm i -D -E @biomejs/biome@latest
pnpm add -D -E @biomejs/biome@latest
yarn add -D -E @biomejs/biome@latest
bun add -D -E @biomejs/biome@latest
deno add -D npm:@biomejs/biome@latest
biome upgrade
```

2. `migrate` コマンドで設定を更新する:

```bash
npx @biomejs/biome migrate --write
```

3. 出力を確認する。`migrate` は破壊的変更を緩和する方向に設定を更新するが、手動対応が要る場合はコマンドが指摘する。

### Automate upgrades

Renovate を使っていれば Biome 設定ファイルの `$schema` の版も追従できる。`renovate.json` の `extends` に `customManagers:biomeVersions` プリセットを追加する:

```json
{
  "$schema": "https://docs.renovatebot.com/renovate-schema.json",
  "extends": ["customManagers:biomeVersions"]
}
```

### Upgrade guides

メジャーごとにアップグレードガイドがある（現在は v2 のみ）: `upgrade-to-biome-v2.md`。

## Notes

- `biome upgrade` は Homebrew 経由か単体バイナリかを自動検出して更新する。検出が誤る場合は環境変数 `BIOME_DISTRIBUTION`（`npm` / `homebrew` / `standalone`）を設定する（`reference/environment-variables.md`）。Winget / pacman でインストールした場合はそのツールで更新する
- Biome は semantic versioning に従う。patch でもフォーマット・lint の結果が変わり得るため、`package.json` に exact version を固定する（範囲指定子を使わない）。patch / minor / major の分類は `internals/versioning.md`
- 旧公式ページ `/internals/versioning` は `/installation/upgrade-biome#versioning` に統合された。`/recipes/renovate` は同ページの「Automate upgrades」に統合された（`recipes/renovate.md` は旧名のまま維持）。`/guides/manual-installation` の「Upgrade Biome」節もこのページに移った
- Source: https://biomejs.dev/installation/upgrade-biome/ (website commit 7e55b3de, 2.6.10, 取得 2026-12-10)

## Related

- [Manual Installation](./manual-installation.md)
- [Upgrade to Biome v2](./upgrade-to-biome-v2.md)
- [Versioning](../internals/versioning.md)
- [Renovate](../recipes/renovate.md)
