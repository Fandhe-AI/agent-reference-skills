---
name: project-add-items
description: Markdown チェックリスト・YAML タスクリスト・要件定義書などからプロジェクトアイテムを一括作成する。タイトル・本文・Priority・Size をパースして `gh project item-create` + `item-edit` でフィールド設定。「要件書からアイテム作って」「タスクをプロジェクトに追加」「ロードマップを取り込んで」などで使用。
model: sonnet
user-invocable: true
---

# project-add-items

要件定義書・タスクリスト・ロードマップなどのソースからプロジェクトアイテムを一括作成します。

## 前提条件

- 対象の GitHub Project が存在すること
- `gh` CLI がインストールされ、認証済みであること（`project` スコープ付き）

## フロー

### Step 1: ソースを特定する

ユーザーからアイテムのソースを取得:
- ファイルパス（Markdown、YAML 等）
- URL（GitHub Issue 一覧、Wiki ページ等）
- インラインテキスト（ユーザーが直接入力）

起動時の指示に指定があればそれに従い、足りなければ聞く。非対話で得られなければ書き込まずに報告して止める。

### Step 2: ソースを解析してアイテムを抽出する

ソース形式に応じて解析し、以下の情報を抽出:
- タイトル
- 本文・説明
- 優先度（High / Medium / Low）
- サイズ（XS / S / M / L / XL）
- カテゴリ（セクション見出し等から）

**対応ソース形式の例:**

Markdown チェックリスト:
```markdown
## 認証機能
- [ ] ソーシャルログイン実装 (Priority: High, Size: L)
- [ ] パスワードリセット (Priority: Medium, Size: M)

## ダッシュボード
- [ ] 利用統計グラフ (Priority: Low, Size: S)
```

YAML タスクリスト:
```yaml
tasks:
  - title: "ソーシャルログイン実装"
    priority: High
    size: L
    description: "OAuth2 を使用した Google/GitHub ログイン"
```

### Step 3: フィールドメタデータを取得する

```bash
# プロジェクト ID を取得
gh project view <number> --owner <owner> --format json -q '.id'

# フィールド ID とオプション ID を取得
gh project field-list <number> --owner <owner> --format json
```

`jq` でフィールド名→フィールド ID、オプション名→オプション ID を解決する。

### Step 4: アイテムを一括作成する

抽出した各アイテムに対して、1 件ずつ直列に（各書き込みの前に `sleep 1` 以上を置いて）実行する:

```bash
sleep 1
gh project item-create <number> \
  --owner <owner> \
  --title "<タイトル>" \
  --body "<本文>" \
  --format json
```

出力からアイテム ID を取得する。

### Step 5: フィールド値を設定する

各アイテムに対してフィールド値を設定する。`item-edit` も書き込みなので、1 回ごとに `sleep 1` 以上を置く（1 アイテムで最大 3 回）:

```bash
# Priority を設定
sleep 1
gh project item-edit \
  --id <item-id> \
  --field-id <priority-field-id> \
  --project-id <project-id> \
  --single-select-option-id <option-id>

# Size を設定
sleep 1
gh project item-edit \
  --id <item-id> \
  --field-id <size-field-id> \
  --project-id <project-id> \
  --single-select-option-id <option-id>

# Status を設定（デフォルト: Todo）
sleep 1
gh project item-edit \
  --id <item-id> \
  --field-id <status-field-id> \
  --project-id <project-id> \
  --single-select-option-id <todo-option-id>
```

### Step 6: 作成結果を一覧表示する

作成されたアイテムの一覧を表示:

| # | タイトル | Priority | Size | Status |
|---|---------|----------|------|--------|
| 1 | ソーシャルログイン実装 | High | L | Todo |
| 2 | パスワードリセット | Medium | M | Todo |

## 注意事項

- 大量のアイテム（20件以上）を作成する場合は、件数を示してからバッチ実行する。ユーザーに確認し、明示的な返答を待つ。「この Issue をプロジェクトに追加して」等、このスキルを起動する依頼そのものは、この確認の承認にならない。起動時の指示にこの確認を省くことの明示（例: 「確認なしで進めてよい」）が含まれている場合に限り、確認を省いて続行してよい。承認が無く対話もできない環境では、書き込みをせず確認事項を報告して止める。
- ソースの形式が不明な場合はユーザーに確認する（Step 1 と同じ扱い）
- フィールド値がプロジェクトのオプションに一致しない場合はスキップして警告する
- **書き込みの間隔と二次制限:** 書き込み（`gh project item-create`・`item-edit`）は 1 件ずつ直列に実行し、各コマンドの前に `sleep 1` 以上を置く（`&` や `xargs -P` で並列にしない。GitHub のコンテンツ作成の二次制限は毎分 80 件・毎時 500 件）。1 アイテムで `item-create` と `item-edit`（最大 3 回）が続くので、その回数を件数として数える。二次制限の応答（HTTP 403・429 でメッセージに `secondary rate limit` を含む）を受けたら、そこで止め、完了した件を控える。`retry-after` があればその秒数、無ければ 60 秒以上待つ。結果が分からない件は `gh project item-list` で実物を確かめ、未完了の分だけを再開する（二重に作らない）。毎時 500 件を超える量は時間を分ける
- ネットワークを要する（主に API 経由。後述の「sandbox 環境での実行」節を参照）

## 検証

Step 6 完了後、以下で作成済みアイテムを確認する:

```bash
gh project item-list <number> --owner <owner> --format json --limit 999
```

作成したタイトルが一覧に含まれ、Priority / Size / Status が期待値と一致すれば完了。

## sandbox 環境での実行

このスキルはネットワーク越しの GitHub 操作（`gh project item-create` / `item-edit`）を必須とする。該当コマンドはコマンド単位で sandbox 無効にして実行する。ネットワーク遮断を解除できない環境では実行できない。`.git`・`.agents`・`.codex` へ書く手順は無い。`codex exec` では昇格要求が出ないため、ネットワークを使えずコマンドを実行できなかったときは、書き込みをせず、できなかった旨を報告して止める。
