# Renovate

## 概要

Renovate で biome.json の `$schema` バージョンを自動更新。

## 設定

`renovate.json`:
```json
{
  "$schema": "https://docs.renovatebot.com/renovate-schema.json",
  "extends": ["customManagers:biomeVersions"]
}
```

`customManagers:biomeVersions` プリセットにより、Renovate が自動的に Biome のバージョンを検出し更新 PR を作成。

## Notes

- 公式ページ `/recipes/renovate` は 2.6 で `/installation/upgrade-biome#automate-upgrades` に統合された（`guides/upgrade-biome.md` に同内容）。設定例は変わらない
- Source: https://biomejs.dev/installation/upgrade-biome/#automate-upgrades (website commit 7e55b3de, 2.6.10, 取得 2026-12-10)
