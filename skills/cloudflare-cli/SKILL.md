---
name: cloudflare-cli
description: >
  Cloudflare CLI (cf コマンド, npm cf 1.x) のリファレンス。cf init / dev / build / deploy、cf auth login、cf cli search、cf migrate (Wrangler からの移行)、cloudflare.config.ts。zones / dns records、--dry-run、--mode、named profiles、CLOUDFLARE_API_TOKEN、GitHub Actions、環境変数、wrangler.jsonc 対応表。Wrangler は cloudflare-wrangler、ランタイム API は cloudflare-workers。cloudflared とは別。
user-invocable: false
---

# Cloudflare CLI (cf) リファレンス

Cloudflare の公開 API と Workers プロジェクトを 1 つの CLI で扱う `cf` (npm `cf`) の参照スキル。`cf` の導入・認証・リソース操作・CI 利用と、Wrangler からの移行を扱う。

## 対象バージョン

- CLI: `cf` 1.3.0 (npm latest。tag `cf@1.3.0` = commit `f1b4d09e2f154cf4b8a9a407091a123bffd1a0e4`)
- 公式ドキュメント: `cloudflare/cloudflare-docs` の commit `06018372b584cb7aa48e217e2fcbb09363563e0d` (2026-12-16)、取得日 2026-12-23
- ドキュメントの pin は CLI 1.3.0 のリリースより前の最終更新で、CLI の版とは別に管理する
- `cf` の実行による動作確認はしていない (公式ドキュメントに基づく記述)

## 出典・ライセンス

- 出典: <https://developers.cloudflare.com/cf/> (各ページの Source を参照)
- ドキュメント本文は [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode)、リポジトリ内のコードは [MIT License](https://opensource.org/licenses/MIT) ([cloudflare-docs の license 節](https://github.com/cloudflare/cloudflare-docs#license-and-legal-notices))
- 本スキルは英語原文を要約・再構成した改変版
- Cloudflare の名称・ロゴ・商標は上記ライセンスの許諾対象外

## 他スキルとの使い分け

- cloudflare-wrangler: `wrangler.jsonc` / `wrangler.toml` のプロジェクトと `wrangler` の全フラグ
- cloudflare-workers: ランタイム API (handlers / bindings / compatibility flags)
- cloudflare-storage / cloudflare-ai: 各製品の API と概念
- cloudflared (Cloudflare Tunnel のデーモン) は別のツールで、本スキルの対象外

## 収録範囲外

- `agent-feedback` ページと全コマンドの一覧
- プロジェクト設定 (`cloudflare.config.ts` の全項目) とコマンドの詳細は後続で追加

## ディレクトリ構成

```text
skills/cloudflare-cli/
  SKILL.md
  references/
    getting-started/
      README.md
      overview.md
      get-started.md
      first-worker.md
      resources.md
      agents.md
      ci.md
      environment-variables.md
      known-issues.md
    wrangler-migration/
      README.md
      wrangler.md
      migrate.md
      reference-commands.md
      reference-config.md
```

## 探索手順

1. 下のマッピング表でタスクに対応するカテゴリを探す
2. `references/<category>/README.md` でページを特定する
3. 該当ページを Read する。大きいページは `grep -n '^#'` で見出しを確認して必要な節だけ読む

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| `cf` のインストール・更新・サインイン・認証情報の優先順・profiles | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| `cf init` で Worker を作成・開発・デプロイする | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| zones / DNS records の操作、ページネーション、`--dry-run` | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| コーディングエージェントから `cf` を使う、出力の規則 | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| CI (GitHub Actions) でのビルドとデプロイ、環境変数 | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| `@file` 廃止後のファイル渡し | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| `cf` と Wrangler の違い、併用 | wrangler-migration | [references/wrangler-migration/README.md](references/wrangler-migration/README.md) |
| `cf migrate` の手順・要対応項目・トラブルシュート | wrangler-migration | [references/wrangler-migration/README.md](references/wrangler-migration/README.md) |
| `wrangler` コマンドや `wrangler.jsonc` キーの `cf` 対応を調べる | wrangler-migration | [references/wrangler-migration/README.md](references/wrangler-migration/README.md) |
