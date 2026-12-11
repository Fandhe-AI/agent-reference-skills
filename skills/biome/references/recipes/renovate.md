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

- The official page `/recipes/renovate` was merged into `/installation/upgrade-biome#automate-upgrades` in 2.6 (same content in `guides/upgrade-biome.md`). The configuration example is unchanged
- Source: https://biomejs.dev/installation/upgrade-biome/#automate-upgrades (website commit 7e55b3de, 2.6.10, retrieved 2026-12-10)
