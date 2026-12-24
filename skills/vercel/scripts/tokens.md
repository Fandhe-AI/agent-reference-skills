# Tokens

個人アクセストークンの一覧・発行・失効

## トークンの一覧表示

デフォルトサブコマンド（`vercel tokens` のみでも同じ）。

```sh
vercel tokens list
```

JSON 形式で出力。

```sh
vercel tokens list --json
```

## トークンの発行

名前を指定して発行。平文の値は一度だけ表示される（スクリプトでは `--json` を付けて `bearerToken` フィールドを読む）。発行には classic personal access token での認証が必要（`vercel login` の OAuth セッションと project スコープのトークンでは発行できない）。

```sh
vercel tokens create "CI deploy"
```

特定プロジェクトに限定したトークンを発行（そのプロジェクトのチームにスコープされたトークンで認証する。`--project` にはプロジェクト ID を渡す）。

```sh
vercel tokens create "Preview deploy bot" --project prj_abc123
```

CI/CD 環境では発行したトークンを `VERCEL_TOKEN` に設定して使用する（`auth.md` 参照）。

## 発行先チームの選択

`vercel tokens create` は実行が選ぶチーム向けのトークンを発行する（Full Account トークンではない。リリースノート vercel@67.0.0）。チームは `--scope`（または `vercel.json` の `scope`）、`VERCEL_ORG_ID`、リンク済みプロジェクト、保存済みログインのチームの順で決まる。チームが決まらない実行は従来どおり Full Account トークンを発行する。AI エージェントなどプロンプトできない実行で `--project` なしの場合、チームを決められないと `--scope` を求めて停止する。

## トークンの失効

> **警告**: 失効させたトークンは即座に使用不能になり元に戻せない。現行版では、エージェント以外のスクリプトが端末なし、または `--json` 付きで実行すると、`--confirm-name` が無くても確認されずに失効する（非推奨の警告だけが出る。次のメジャー版まで）。端末では確認され、エージェントの実行は承認なしでは止まる。事前に `vercel tokens list` で ID を確認する。

```sh
vercel tokens revoke tok_abc123
```

確認なしで失効（トークン ID を指定して承認。vercel@69.1.0。`--yes` は非推奨で、エージェントは使用不可。人の承認を得てから `--confirm-name` を渡す。エージェントでは `--json` は承認にならない）。

```sh
vercel tokens revoke tok_abc123 --confirm-name tok_abc123
```

## Notes

- Source: https://vercel.com/docs/cli/tokens （`revoke` は last verified 2026-12-24）
- Source: https://vercel.com/docs/cli/release-notes (last verified 2026-12-24)
