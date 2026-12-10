# Kubb Studio

Kubb Studio（https://kubb.studio）に `kubb.config.ts` のあるローカルプロジェクトを接続し、生成コードのレビューをブラウザーから行う。`kubb studio start` がプロジェクトを runner として接続し、必要ならペアリングも行う。Studio が job を送り、Kubb は自分のマシンで動く。

## Signature / Usage

プロジェクトフォルダーで実行する:

```shell
kubb studio start
```

ペアリングコードを Studio で承認し、権限プロンプトに答える。接続はバックグラウンドで動くので、Studio で runner を選んで生成する。プロジェクトフォルダーごとに別の runner としてペアリングされる。`kubb studio stop` で接続を終了し、`kubb studio run` はターミナルに接続を残す。

生成ファイルの内容・差分の表示とディスクへの書き込み:

```shell
kubb studio --allow-read --allow-write
```

バックグラウンド接続:

```shell
kubb studio start --allow-read   # pair if needed, then connect in the background
kubb studio list                 # check that the worker is connected
kubb studio stop                 # end the background connection
```

## Options / Props

`kubb studio` は Kubb 5.30.1 以降が必要で、Studio は古い runner を拒否する。runner の選択:

| Runner | Runs on | Use it for |
|--------|---------|------------|
| `kubb studio start` | 自分のマシン | 自分のプロジェクト |
| Docker runner（https://hub.docker.com/r/kubblabs/kubb-runner） | 自分のインフラ | 常設のチーム接続。ペアリングコードは組織管理者が承認する |
| Browser sandbox | ブラウザー | アカウントなしの手早い試用。spec は端末に残る |
| `kubb studio build` | CI | pull request ごとの package（[ci.md](./ci.md)） |

Docker image は空の plugin リストで起動するため、生成前にプロジェクトが必要とする extension をインストールする（Docker runner のセットアップ: https://github.com/kubb-labs/kubb/tree/main/docker/runner）。ペアリング済み runner で Claude などの MCP クライアントから Kubb を動かす方法は [studio（ai）](../ai/studio.md) を参照。

すべての権限は既定でオフ。権限なしでは、Studio にはファイルパス・進捗・生成ファイルごとのハッシュだけが見え、runner はローカルの spec をアップロードしない。CLI は回答をプロジェクト単位で記憶する。

| Flag | Lets Studio |
|------|-------------|
| `--allow-read` | 生成ファイルの内容と差分を読む |
| `--allow-read-input` | Kubb が解析した input spec を読む |
| `--allow-write` | 生成ファイルを出力フォルダーに書く |
| `--allow-exec` | formatter・linter・`output.postGenerate` を実行する。`--allow-write` も必要 |

`--allow-config-edit` など全フラグは [permissions](../reference/permissions.md) を参照。

## Notes

- Source: https://kubb.dev/docs/5.x/integrations/studio （kubb@5.40.0 の docs/5.x/integrations/studio.md、取得日 2026-12-10）
- Migration (5.20 → 5.40): Studio の用語が agent → runner、`snapshot` → `build`（`kubb studio build`）に変わった（5.34.0, #4918）。`kubb studio login` / `logout` は `pair` / `unpair`、`connect` は `run` / `start`、`status` は `list` に（5.34.0 以降の公式ページ。旧名の扱いは公式未確認）。`--allow-read-ast` は `--allow-read-input`、`--allow-install` は `--allow-add`、`--allow-save-input` は `--allow-input-edit` に改名（`@kubb/cli` 5.40.0 の `renamedStudioPermissions` で確認。旧フラグは動作し help から隠れ、非推奨警告を出す）。`--allow-file-refs` は 5.29.0 で削除され `security` に置き換わった（#4842）。`kubb studio` の最低版は 5.11.6 から 5.30.1 に上がった（docs diff）。Docker image は `kubblabs/kubb-agent` から `kubblabs/kubb-runner` に変わった
- `--allow-add` / `--allow-update` / `--allow-remove`（extension の `kubb add` / `kubb update` / `kubb remove`）と `--allow-config-edit` / `--allow-input-edit` は本ページの表に無く、[permissions](../reference/permissions.md) の表にある
- Removed upstream (5.20 → 5.40): 5.20 のページにあった「AI プラグインの公開（Pro プラン）」節（Agent の OpenAPI 仕様を Claude Code / Cursor / Codex 向けプラグインにして Studio のプラグインマーケットプレイスで配布する手順）は 5.40.0 の `integrations/studio.md` に無く、5.40.0 の docs 全体に `marketplace` の語も無い。changelog にも記録が無く、削除された版と Studio 側の機能が今もあるかは公式未確認。節は本ページに残していない（旧版の内容は 5.20.0 の docs を参照）。changelog の `kubb mcp` / Claude Code plugin の削除（#4895）は別件
- 生成は自環境で動く。Studio が受け取るのはプラグイン設定・プロジェクトパス・進捗・生成ファイルのパス・各ファイルのハッシュ。ローカル spec はアップロードされない
- `--allow-write` 無しでは、Kubb は生成ファイルを一時フォルダーにステージし出力フォルダーを変更しない。`--allow-read` を付けると、Studio は生成前に既存の出力を開き、行コメントと HTML プレビューがすぐ使える。以降の生成は直前の生成と比較される。runner は直近の生成を `node_modules/.cache/kubb` に保持し、上限は [Environment variables](https://kubb.dev/docs/5.x/reference/commands#environment-variables) を参照
- TTY がない環境では権限プロンプトが省略されるため、必要なフラグを渡す。CI ではペアリングも行わないので、CI API key とともに `kubb studio build` を使う
- Build from Studio: 接続した runner に package を build させることができる。runner は CI の `kubb studio build` と同じ方法で build する。`--allow-write` と `@kubb/build` が必要で、formatter・linter・`output.postGenerate` は `--allow-exec` でのみ動く。`kubb studio` は `@kubb/build` をプロジェクトから読み込むため、`kubb` と同じ版の devDependency として `npm i -D @kubb/build` で追加する（無ければ `Missing dependency: @kubb/build` で失敗）。Docker runner は image に `@kubb/build` がある場合のみ build し、無ければ同じメッセージで拒否する。runner は長期有効の key を持たず、GitHub Actions の OIDC と同様に Studio が run ごとの短命な ID token を送り、runner がその run だけ有効な CI key に交換し、run の終了時に Studio が失効させる
- 本ページは Studio へ接続する CLI 連携。Claude Code 側の Kubb プラグイン（`/kubb:*` コマンド）は [claude.md](../ai/claude.md)

## Related

- [overview.md](./overview.md)
- [ci.md](./ci.md)
- [claude.md](../ai/claude.md)
- [permissions](../reference/permissions.md)
