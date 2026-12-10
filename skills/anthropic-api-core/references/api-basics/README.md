# api-basics

| Name | Description | Path |
|------|-------------|------|
| Beta headers | anthropic-beta ヘッダーでの Beta 機能の有効化と複数機能の組み合わせ | [beta-headers.md](./beta-headers.md) |
| Beta API reference (domain types) | Beta 機能の型定義・エラー型・Models エンドポイント・Messages API beta パラメータ | [beta.md](./beta.md) |
| IAM actions for Claude Platform on AWS | Claude Platform on AWS の IAM アクション仕様・VerbNoun 命名規則・ワークスペース ARN | [claude-platform-on-aws-iam-actions.md](./claude-platform-on-aws-iam-actions.md) |
| Claude API errors | HTTP ステータスコード・エラーレスポンス形式・エラー型と SDK 例外の対応表 | [errors.md](./errors.md) |
| IP addresses | ファイアウォール許可リスト用の固定 IP アドレス（Inbound / Outbound） | [ip-addresses.md](./ip-addresses.md) |
| API overview | REST API の基本情報と利用可能なエンドポイント（Messages / Batches / Token Counting / Models） | [overview.md](./overview.md) |
| Rate limits | 組織・利用階層ごとの支出上限・RPM / ITPM / OTPM の設定・キャッシュ対応 | [rate-limits.md](./rate-limits.md) |
| Service tiers | Priority / Standard / Batch の 3 階層とトークンレート・利用可能性の違い | [service-tiers.md](./service-tiers.md) |
| Supported regions | Anthropic がサポートしている国・地域の一覧 | [supported-regions.md](./supported-regions.md) |
| Versions | anthropic-version ヘッダーの必須化と API バージョン履歴 | [versioning.md](./versioning.md) |
| Migrating to API version 2026-10-21 | 2023-06-01 → 2026-10-21 の破壊的変更（sampling パラメータ削除・citations / document 制約・Admin API フィールド改名・SDK 新メジャー） | [migration-2026-10-21.md](./migration-2026-10-21.md) |
