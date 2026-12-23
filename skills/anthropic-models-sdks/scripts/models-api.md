<!-- source: https://platform.claude.com/docs/en/api/models / last verified: 2026-12-23 -->

# Models API

Claude API の `/v1/models` エンドポイントをモデル一覧・詳細取得するための curl コマンド集。

## モデル一覧の取得

```bash
curl https://api.anthropic.com/v1/models \
    -H 'anthropic-version: 2026-10-21' \
    -H "Authorization: Bearer $ANTHROPIC_API_KEY"
```

## モデル一覧のページング

`limit` はデフォルト 20、1〜1000 の範囲。`first_id` / `last_id` を次ページの `before_id` / `after_id` に使う。

Adapted (not in the official docs): query parameters added to the official list request.

```bash
curl "https://api.anthropic.com/v1/models?limit=5" \
    -H 'anthropic-version: 2026-10-21' \
    -H "Authorization: Bearer $ANTHROPIC_API_KEY"

# after_id / before_id はそれぞれ一覧レスポンスの last_id / first_id を渡す
curl "https://api.anthropic.com/v1/models?after_id=$AFTER_ID&limit=5" \
    -H 'anthropic-version: 2026-10-21' \
    -H "Authorization: Bearer $ANTHROPIC_API_KEY"

curl "https://api.anthropic.com/v1/models?before_id=$BEFORE_ID&limit=5" \
    -H 'anthropic-version: 2026-10-21' \
    -H "Authorization: Bearer $ANTHROPIC_API_KEY"
```

## ライフサイクル段階での絞り込み

`lifecycle[]` は `active` / `deprecated` / `retired`（最大 3 値）。省略時は `active` と `deprecated` のみ。

Adapted (not in the official docs): query parameter added to the official list request (`-g` keeps curl from treating `[]` as a glob).

```bash
curl -g "https://api.anthropic.com/v1/models?lifecycle[]=retired" \
    -H 'anthropic-version: 2026-10-21' \
    -H "Authorization: Bearer $ANTHROPIC_API_KEY"
```

## 特定モデルの詳細取得

Adapted (not in the official docs): `MODEL_ID` is set before the official request.

```bash
MODEL_ID=claude-opus-5-6

curl https://api.anthropic.com/v1/models/$MODEL_ID \
    -H 'anthropic-version: 2026-10-21' \
    -H "Authorization: Bearer $ANTHROPIC_API_KEY"
```

`model_id` にはモデル ID だけでなくエイリアス（例: `claude-haiku-4-5`）も指定できる。`claude-sonnet-4-5` は retired のため例に使わない。

## Notes

- レスポンスの `lifecycle`（`active` / `deprecated` / `retired`）と退役予定日時で状態を判定できる。退役予定日は退役まで変更され得る。
- レスポンスの `capabilities` オブジェクトで `batch` / `citations` / `code_execution` / `context_management` / `effort` / `image_input` / `pdf_input` / `structured_outputs` / `thinking` の各サポート有無を確認できる。
- `capabilities.thinking.types.disabled.supported` は `thinking: {type: "disabled"}` を受け付けるかを示す。`false` は 400 で拒否、thinking 非対応モデルでは `true`。`true` でも effort レベル等の別理由で拒否され得る。
- `capabilities.thinking.types.between_tools.supported` は `thinking: {type: "between_tools"}`（up-front thinking を無効化する設定）を受け付けるかを示す。`false` は 400 で拒否。`true` でも effort レベル等の別理由で拒否され得る。例: Claude Sonnet 5.5 は `between_tools.supported` が `true`、`disabled.supported` が `false`。
- `capabilities.server_tools` は web search / code execution ツールの受け付けを示す（`server_tools.web_search.supported` / `server_tools.code_execution.supported` / `server_tools.supported`）。いずれも少なくとも 1 バージョン受け付ければ `true`。web fetch 等の他のサーバーツールは対象外。組織設定により `true` でもリクエストが失敗する場合がある。
- トップレベルの `code_execution` capability は別の判定で、code execution ツール内で Claude が実行するコードがリクエストの他のツールを呼べるか（programmatic tool calling 可否）を示す。例: Claude Haiku 4.5 は `server_tools.code_execution.supported` が `true`、`code_execution.supported` が `false`。
- 各モデルの `line` フィールドはモデルライン名（例: `opus`）で、ライン無しは `null`。グルーピングにはモデル ID から推測せず `line` を読む。値の集合は固定ではない。
- 両エンドポイントとも任意で `anthropic-beta` ヘッダーを受け付ける（有効なベータ値はリファレンスの enum を参照）。
