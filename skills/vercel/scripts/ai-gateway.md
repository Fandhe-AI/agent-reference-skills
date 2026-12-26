# AI Gateway

AI Gateway の API キー・予算・ルーティングルール・モデル管理・コーディングエージェント連携

## API キーの作成

対話形式でデフォルト設定のまま作成。

```sh
vercel ai-gateway api-keys create
```

名前・月次予算（ドル）を指定して作成。平文のキーは作成時に一度だけ返される。

```sh
vercel ai-gateway api-keys create --name my-key --amount 500 --refresh-period monthly
```

アラートのしきい値（`50` / `75` / `100` のサブセット）を指定。

```sh
vercel ai-gateway api-keys create --name my-key --amount 500 --refresh-period monthly --alert-thresholds 75,100
```

Team の Token Pass クレジットだけを使うキー（作成後に変更不可）。

```sh
vercel ai-gateway api-keys create --name token-pass --token-pass
```

`--bypass-all-settings` はチームの制限（プロバイダー・モデル・データ保持・HIPAA・プロンプト学習）を受けないキーを作る（オーナーのみ。`--token-pass` と併用不可）。

## API キーの一覧・詳細・失効

```sh
vercel ai-gateway api-keys list
```

```sh
vercel ai-gateway api-keys list --limit 50 --json
```

```sh
vercel ai-gateway api-keys inspect key_123
```

> **警告**: 失効したキーは使用できなくなる。

```sh
vercel ai-gateway api-keys revoke key_123 --confirm-name key_123
```

## 予算の管理

チーム予算を設定。

```sh
vercel ai-gateway budgets set team --amount 500 --refresh-period monthly
```

プロジェクトの予算を設定。

```sh
vercel ai-gateway budgets set project my-project --amount 200
```

予算を持たないプロジェクトに適用するデフォルト予算。

```sh
vercel ai-gateway budgets set project --default --amount 200 --refresh-period monthly
```

変更理由を activity log に記録（`--message`、500 文字まで。`set` / `remove` で使える）。

```sh
vercel ai-gateway budgets set user teammate@example.com --amount 100 --message "Eval run for the launch"
```

```sh
vercel ai-gateway budgets list
```

```sh
vercel ai-gateway budgets inspect project my-project --json
```

```sh
vercel ai-gateway budgets remove project my-project --confirm-name my-project
```

## ルーティングルールの管理

モデルを別モデルへリライト。

```sh
vercel ai-gateway rules add --type rewrite --source anthropic/claude-opus-5 --destination anthropic/claude-haiku-4.5
```

特定モデルへのリクエストを拒否。

```sh
vercel ai-gateway rules add --type deny --source openai/gpt-5.6-sol
```

ルール一覧を表示（`--include-disabled` で無効なルールも表示）。

```sh
vercel ai-gateway rules list
```

ルールを無効化（`--enable` で再有効化）。

```sh
vercel ai-gateway rules update rule_123 --no-enable
```

ルールを削除。

```sh
vercel ai-gateway rules remove rule_123 --confirm-name rule_123
```

## リクエスト・セッションの参照

直近 1 時間のリクエストを表示（`--since` / `--until` は ISO 8601 または `24h` / `7d`。最大 32 日前まで）。

```sh
vercel ai-gateway requests list
```

自分の失敗リクエスト（4xx / 5xx）を JSON で表示。

```sh
vercel ai-gateway requests list --since 24h --user me --model openai/gpt-5.6-sol --status 4xx --status 5xx --json
```

1 件の詳細（generation ID を指定）。

```sh
vercel ai-gateway requests inspect gen_01KA0Z5V7M3QK8T2N9X4B6C1DE
```

セッション一覧（`--since` は最大 7 日前、UTC 日単位）。

```sh
vercel ai-gateway sessions list --since 7d --user me --agent "Claude Code"
```

```sh
vercel ai-gateway sessions inspect <session-id>
```

## Private Inference の管理

プライベートプロバイダーを接続（API キーは `--api-key -` で stdin から読む）。

```sh
vercel ai-gateway private-inference providers create acme-vllm --base-url https://vllm.example.com/v1
```

```sh
cat key.txt | vercel ai-gateway private-inference providers update acme-vllm --api-key -
```

プロバイダーが提供するモデルを探し、プライベートモデルとして追加。

```sh
vercel ai-gateway private-inference providers discover acme-vllm --query llama
vercel ai-gateway private-inference models create --provider acme-vllm --api-model acme/llama-70b
```

> **警告**: 削除は確認を伴う。端末なしでは `--confirm-name <slug>` で承認する。

```sh
vercel ai-gateway private-inference models delete my-model --confirm-name my-model
vercel ai-gateway private-inference providers delete my-vllm --with-models --confirm-name my-vllm
```

## モデルの参照

利用可能なモデル一覧を表示。

```sh
vercel ai-gateway models list
```

チームの仮想モデルのみ表示。

```sh
vercel ai-gateway models list --virtual
```

モデルを提供するプロバイダーのエンドポイント（価格・レイテンシ・稼働率）を比較。

```sh
vercel ai-gateway models endpoints anthropic/claude-opus-5
```

## コーディングエージェントの AI Gateway 接続

`vercel ai-gateway setup`。ローカルのコーディングエージェントを AI Gateway へ接続し、API キーの作成または再利用とエージェントごとの設定ファイル書き込みを行う。`--yes` なしでは対話形式で各プロンプトを進む。

検出されたエージェントをプロンプトなしで一括接続。

```sh
vercel ai-gateway setup --yes
```

エージェント・予算・有効期限を指定して接続。

```sh
vercel ai-gateway setup --agent claude-code --agent codex --name "My Coding Key" --scope my-team --amount 500 --refresh-period monthly --expiration 30d --yes
```

対応する全エージェントを接続（未インストールのものも含む）。

```sh
vercel ai-gateway setup --all --yes
```

既存キーを再利用し、変更内容だけを確認（ファイル書き込み・キー作成なし）。`vck_...` は実際のキーに置き換える。

```sh
vercel ai-gateway setup --key vck_... --dry-run
```

> **警告**: 出力（非 `--dry-run` 実行時）には API キーの平文が含まれる場合がある（`--non-interactive` の JSON は全文を含む）。ログや CI 出力に残さないよう扱う。

既に設定済みの環境でキーローテーション・チーム切り替えのため再設定。

```sh
vercel ai-gateway setup --reconfigure --yes
```

`vercel setup gateway` は同じ AI Gateway ステップのみを実行する（[setup.md](./setup.md) 参照）。

## Notes

- `vercel@68.3.0` 以降、`api-keys revoke` / `rules remove` / `budgets remove`（と隠しコマンドの `budgets defaults remove`）は `--yes` に代えて承認 `--confirm-name <NAME>` を取る（キー ID / ルール ID / 予算の対象名、`--default` ではスコープ）。`--yes` は人とスクリプトでは非推奨警告付きで次のメジャーまで動く。エージェントは `--yes` で実行できない。上の削除例は公式ページの `--confirm-name` 形式（last verified 2026-12-24）
- `vercel@67.0.0`: `budgets set` は `--increase <USD>` で現在の予算に加算できる（`--amount` とは併用不可）。`vercel@65.17.0`: `budgets remove` の確認を拒否した場合の終了コードは 130
- Source: https://vercel.com/docs/cli/ai-gateway (fetched 2026-12-26); リリースノート https://vercel.com/docs/cli/release-notes (fetched 2026-12-10)
