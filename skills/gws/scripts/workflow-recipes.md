# Workflow Recipes

`+` ヘルパーコマンドおよび workflow を使ったレシピ集。

`workflow` と `modelarmor` のヘルパーは、v0.22.5 では `--dry-run` を付けても無視して API を実行する。`+email-to-task`（タスクの作成）・`+file-announce`（Chat への投稿）・`+create-template`（テンプレートの作成）は、付けてもデータを書き込む。

## Workflow ヘルパー

### スタンドアップレポートの生成

```sh
gws workflow +standup-report
```

ミーティングと未完了タスクをスタンドアップ形式でまとめる。

### ミーティング準備

```sh
gws workflow +meeting-prep
```

アジェンダ・参加者・関連ドキュメントを取得する。

### 週次ダイジェスト

```sh
gws workflow +weekly-digest
```

### メールをタスクに変換

```sh
gws workflow +email-to-task --message-id MSG_ID
```

Gmail のメールを Tasks エントリに変換する。

### ファイルのアナウンス

```sh
gws workflow +file-announce --file-id FILE_ID --space spaces/ABC123
```

---

## Apps Script

### スクリプトのプッシュ

```sh
gws script +push --script SCRIPT_ID --dir ./src
```

Apps Script プロジェクトの**全ファイル**を置き換える。

---

## Events（変更通知）

### イベント購読の開始

```sh
gws events +subscribe --target '//chat.googleapis.com/spaces/SPACE' --event-types 'google.workspace.chat.message.v1.created' --project my-project
```

### 購読の更新（再有効化）

```sh
gws events +renew --all --within 2d
```

---

## Model Armor（コンテンツフィルタリング）

### プロンプトのサニタイズ

```sh
gws modelarmor +sanitize-prompt --template projects/P/locations/L/templates/T --text 'user input'
```

### レスポンスのサニタイズ

```sh
gws modelarmor +sanitize-response --template projects/P/locations/L/templates/T --text 'model output'
```

### テンプレートの作成

```sh
gws modelarmor +create-template --project P --location us-central1 --template-id my-tmpl --preset jailbreak
```

### Model Armor テンプレートをデフォルト設定する

```sh
export GOOGLE_WORKSPACE_CLI_SANITIZE_TEMPLATE="projects/PROJECT_ID/locations/LOCATION/templates/TEMPLATE_ID"
export GOOGLE_WORKSPACE_CLI_SANITIZE_MODE=warn
```

`GOOGLE_WORKSPACE_CLI_SANITIZE_MODE` は `warn`（警告のみ）または `block`（ブロック）を指定できる。

---

## GCP プロジェクト ID の上書き

```sh
export GOOGLE_WORKSPACE_PROJECT_ID=my-gcp-project
```
