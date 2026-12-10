# Versioning

Source: https://biomejs.dev/internals/versioning/

How Biome is versioned. Biome follows semantic versioning, with its own guide for what counts as a patch, minor, or major change in a toolchain.

## Signature / Usage

Pin the exact version in `package.json` instead of using range operators:

```json
{
  "devDependencies": {
    "@biomejs/biome": "2.6.10"
  }
}
```

## Semantic Versioning

Biome は toolchain のため変更が major / minor / patch のどれか自明でないことがあり、チームは次のように分類する。patch でもフォーマット・lint の結果が変わり得る。

### Patch Release

最後の番号が上がる（例: `2.6.7` → `2.6.8`）。設定変更は不要だが、フォーマット・lint の結果は多少変わり得る。

- lint ルールの誤検知（false positive）や誤ったコード提案の修正
- 無効なコードを生成する、またはプログラムの意味を変えるフォーマットの修正
- リファクタリング・性能改善など内部変更

### Minor Release

中央の番号が上がる（例: `2.5.3` → `2.6.0`）。新機能を追加し、推奨ルールの追加などで新しい lint エラーを報告し得る。

- 新ルールの追加、または nursery から安定グループへのルール昇格
- 新しい言語機能のサポート
- 既定で結果を変えない設定オプションの追加

### Major Release

最初の番号が上がる（例: `1.9.4` → `2.0.0`）。設定の更新が必要になり得る破壊的変更を含み、アップグレードガイド（`guides/upgrade-biome.md`）が付く。

- 結果が変わる設定オプションの変更・既定値の変更
- Biome の公開 API の変更

### Why pinning the version is important

lint ルールやフォーマットレイアウトの修正でスクリプトが失敗し得る。patch でも結果が微妙に変わるため、`package.json` に範囲指定子でなく exact version を保存し、全メンバーと CI が同じ版を使うようにする。

## Notes

- Fixes to lint rules, formatting layouts, etc. might prevent your scripts from passing; saving the exact version is highly recommended
- Pinning ensures every team member and CI environment use the same Biome version. Even patch releases can result in slightly different formatting or linting results
- The `2.6.10` in the snippet is the version this skill targets; use the version you actually adopt
- 2.6 のサイト再編で `/internals/versioning` は `/installation/upgrade-biome#versioning` に統合され、本文は大幅に簡素化された（旧ページにあった「ルールの削除・非推奨は minor」「改善されたドキュメント・診断文言は patch」等の細目、および VS Code 拡張の偶数 = stable / 奇数 = preview の版番号規則は、2.6.10 の公式ドキュメントには記載が無い。VS Code の版番号規則が現行かは未確認）
- Source: https://biomejs.dev/installation/upgrade-biome/#versioning (website commit 7e55b3de, 2.6.10, 取得 2026-12-10)

## Related

- [Changelog](./changelog.md)
- [Philosophy](./philosophy.md)
