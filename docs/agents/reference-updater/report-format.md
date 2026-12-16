# reference-updater の報告書式

`.claude/agents/research/reference-updater.md` の「出力形式」から移した。Step 4（mode=check の出力）と Step 5（影響範囲の報告）で報告を書く前に Read する。Step 5 の報告項目も本ファイルにある。見出し名（`## 更新レポート`・`### 変更カテゴリ一覧`・`### 推奨アクション・注記`）は `.claude/skills/update-skill/SKILL.md` が参照するため変えない。

## Step 5 の報告項目

追加・変更・削除が発生した references カテゴリ名を明示列挙したうえで（本文）、次を報告する。

- `samples/` の更新要否（新規 API で典型パターンが変わった場合）。`scope` 指定時はスキップし、全体実行でのみ報告する
- `scripts/` の更新要否（CLI コマンドの変更があった場合）。`scope` 指定時はスキップし、全体実行でのみ報告する
- SKILL.md マッピング表の更新要否（カテゴリの追加・削除があった場合）
- 差し戻し推奨 Agent（readme-indexer / skill-author / reference-linter）

## 更新レポート

```markdown
## 更新レポート

- library: {library} / mode: {check|apply} / 調査した公式 URL: {URL}

| 項目 | 種別 | 対象ファイル | 対応 |
| --- | --- | --- | --- |
| {API/ページ名} | 新規/変更/削除 | {パス} | {適用済み|提案のみ|要確認} |

### 変更カテゴリ一覧

- {category}: {新規あり|変更あり|削除あり}（readme-indexer 対象）
- samples / scripts: {更新要否}

### 推奨アクション・注記

- {差し戻し先（readme-indexer / skill-author / sample-curator / script-collector）・制限}
```
