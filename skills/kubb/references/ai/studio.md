# Kubb Studio コネクタ（Claude に Kubb Studio を接続）

Kubb Studio コネクタは `https://mcp.kubb.studio/mcp` のリモート MCP サーバー。Claude は、Kubb Studio にペアリング済みの runner で Kubb を実行し、変更ファイルを一覧し、スキーマや operation を生成したコードの場所から探せる。Kubb 自体はマシン上で動き、runner が自身のチェックアウトの `kubb.config.ts` から生成する。コネクタには Kubb Studio アカウントが必要。無い場合はエディタのエージェントに `kubb` CLI を実行させる（プレーン出力）。

## Signature / Usage

前提: [Kubb Studio](https://kubb.studio) のアカウント、`kubb.config.ts` と Kubb 5.30.1 以降のプロジェクト（dry run とタグ検索は 5.31.0、`kubb_stop_runner` は 5.34.0 以降）、ペアリング済み runner 1 つ（プロジェクトで `kubb studio start`、またはクライアントが `kubb_pair_runner` で自分の runner をペアリング）。

Claude（web / デスクトップ）では **Settings** › **Connectors** › **Add custom connector** で URL `https://mcp.kubb.studio/mcp` を入れる（client ID / secret は空）。Claude Code ではターミナルで次を実行し、`/mcp` でサインインする。

```shell
claude mcp add --transport http kubb-studio https://mcp.kubb.studio/mcp
```

他のクライアントは Streamable HTTP のリモート MCP サーバーとして `https://mcp.kubb.studio/mcp` を追加する。クライアントは OAuth 2.1（client metadata document または dynamic client registration）が必要。初回呼び出しでブラウザーが開き、サインイン・組織の選択・権限の確認後に **Approve** を押す。

### Tools

| Tool | What it does | Changes data |
| --- | --- | --- |
| `kubb_find_generated_code` | スキーマや operation を Kubb が生成した場所、スキーマを使う operation を探す。route / tag の一覧も | No |
| `kubb_search_options` | plugin / adapter / parser のオプションを既定値・選択肢・現在値付きで探す | No |
| `kubb_search_extensions` | registry の extension を単語で検索（`kubb search` 相当、`query` 必須） | No |
| `kubb_list_extensions` | runner のインストール済み extension と registry の更新を一覧（`kubb list` 相当） | No |
| `kubb_list_runners` | クライアントが使える runner とオンライン状態、組織のプロジェクトと最新 run | No |
| `kubb_list_runs` | 過去の run を、開始者とクライアント付きで一覧 | No |
| `kubb_list_builds` | 組織の期限内ビルドパッケージとインストール行を一覧 | No |
| `kubb_get_run` | run を待ち、状態・変更ファイル・diagnostics・build を返す | No |
| `kubb_pair_runner` | 5 分有効の 1 回限りのペアリングコードと `kubb studio start` コマンドを返す | Yes |
| `kubb_start_runner` | runner を起動（Docker runner は Studio 内、手元の runner は `kubb studio start` コマンドを返す） | Yes |
| `kubb_stop_runner` | オンラインの runner を停止（ペアリングは残る）。runner が Kubb 5.34.0 以降 | Yes |
| `kubb_generate` | runner で run を開始。`dryRun` は変更をプレビューして何も書かない | Yes |
| `kubb_build` | runner のプロジェクトをビルドして新しいビルドパッケージとして公開。`bump` / `version` を取る | Yes |
| `kubb_save_config` | `set` で `kubb.config.ts` のオプションを変更して再生成。`input` で別の公開 spec URL に向ける | Yes |
| `kubb_add_extensions` | `ids` の registry extension をインストールして config に追加し再生成 | Yes |
| `kubb_update_extensions` | `ids`（または選択したもの）を registry の pin 版へ更新して再生成 | Yes |
| `kubb_remove_extensions` | `ids` の extension を config から削除・アンインストールして再生成。`kubb` 同梱のものは残る | Yes |

`kubb_get_run_log` は Claude / Claude Desktop の run カード用で、モデルは呼ばない。`kubb_generate` は runner のチェックアウトの生成ファイルを上書きする。`kubb_save_config` と拡張系 3 ツールは、クライアントが `kubb_pair_runner` で自分でペアリングした runner でのみ動く（`kubb studio start` でペアリングした runner は Studio エディタか `kubb.config.ts` の編集で）。拡張系は 1 呼び出し最大 3 extension。

### Permissions

承認ページがクライアントの要求する権限を一覧する（`runner:generate` 以外は承認前にオフにできる）。

| Permission | Lets the client | Default |
| --- | --- | --- |
| `runner:generate` | runner で生成を実行 | On, required |
| `runner:create` | 自分の runner をペアリングし、その `kubb.config.ts` と plugin を変更（その runner はそのクライアントのみ） | On |
| `runner:read` | runner・プロジェクト・run の一覧、接続状態、run 結果と生成コードの索引の読み取り | On |
| `build:read` | 組織のビルドパッケージの一覧 | On |
| `build:create` | `kubb_build` でビルドを開始（owner / admin のみ） | On |
| `offline_access` | 切断するまで接続を維持 | On |

権限がオフのツールは権限名付きのエラーを返す（付与するにはクライアントを再接続）。runner 自身の `--allow-*` が何を共有するかを決める: `--allow-read` 無しではパスとハッシュのみで diff も dry run も不可、`--allow-read-input` でパース済み spec とコード索引、`--allow-write` 無しでは出力フォルダーは変わらない、`--allow-exec` と `--allow-write` でフォーマッター・リンター・`output.postGenerate` を実行。`kubb_pair_runner` でペアリングした runner は `--allow-write` / `--allow-read` / `--allow-read-input` / `--allow-config-edit` / `--allow-add` / `--allow-remove` / `--allow-update` / `--allow-input-edit` で始まり、`--allow-exec` は無い。

## Notes

- 切断: Studio の **Settings › Organization › Integrations › Kubb Studio MCP** の **Sessions** で **Revoke**。次の呼び出しは失敗し、未使用のペアリングコードは無効になり、そのクライアントがペアリングした runner は切断される。
- 上限: クライアントごとに 1 分 100 リクエスト。run の結果・ファイルハッシュ・コード索引は 1 時間、`kubb_list_runs` は 90 日。`kubb_generate` は複数エントリの config で `config` を指定しない限り最初のエントリを実行する。
- コミュニティ extension は作者のもので、インストールスクリプトとコードは runner 上で Kubb と同じ権限で動く。信頼できる作者のものだけを追加する。
- 公式未確認: ここでの MCP コネクタは Studio 側のリモートサーバーで、5.32.0 で削除された `kubb mcp`（ローカル stdio）とは別。
- Migration (5.20 → 5.40): 新規ページ（5.32.0 で `kubb mcp` / `@kubb/mcp` / Claude Code プラグインが削除され、これらの代わりにシェル無しクライアント向けとして案内された、#4895）。
- Source: https://kubb.dev/docs/5.x/ai/studio （kubb@5.40.0 の docs/5.x/ai/studio.md、取得日 2026-12-10）

## Related

- [docs.md](./docs.md)
- [studio (command)](../commands/studio.md)
- [mcp.md](./mcp.md)
