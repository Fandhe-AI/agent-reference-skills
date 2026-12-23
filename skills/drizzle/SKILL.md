---
name: drizzle
description: >
  Drizzle ORM (TypeScript ORM, drizzle-orm / drizzle-kit) の API リファレンス。
  pgTable / mysqlTable / sqliteTable, `drizzle()`, Drizzle Pulse, `drizzle-kit mcp`, `$inferSelect` / `$inferInsert`,
  RQB (Relational Queries) / `db.query`, `defineRelations`, magic `sql` operator,
  `drizzle-kit generate` / `push`, `drizzle.config.ts`,
  drizzle-zod, drizzle-seed, Drizzle Studio。SQL Server の低レベルドライバーは別スキル mssql。
user-invocable: false
---

# Drizzle ORM API リファレンス

Drizzle ORM / Drizzle Kit — TypeScript の headless ORM（対象バージョン
`drizzle-orm` / `drizzle-kit` **1.0.0-rc.6**（npm dist-tag `rc`、2026-11-20 公開、2026-12-10 実測）。npm dist-tag `latest` の
`drizzle-orm` `0.45.4` / `drizzle-kit` `0.31.11` は非対象、
`npm i drizzle-orm@rc` / `npm i -D drizzle-kit@rc` でインストールする。`drizzle-kit` は `drizzle-orm` と
独立バージョニングだが、本スキル対象時点では両者とも `1.0.0-rc.6`（旧 pin は `1.0.0-rc.5` / docs commit
`55f7f9e`、rc.4 → rc.5 / rc.5 → rc.6 の差分は各ページの `Migration (rc.4 → rc.5)` / `Migration (rc.5 → rc.6)` Notes に記載）。docs 原本は
`drizzle-team/drizzle-orm-docs` の commit `db7f140`（2026-12-20、取得日 2026-12-23）に pin。
再取得していないページは各ページ `## Notes` の commit / 取得日のまま。
`references/connect/`、`advanced/cache.md`、`advanced/read-replicas.md` は `5b71f3f` のまま未追従（#3484 で対応））。
`pgTable` / `mysqlTable` / `sqliteTable` によるスキーマ宣言、SQL-like クエリビルダーと
RQB (Relational Queries, `db.query`) の2系統のクエリ API、`drizzle-kit` CLI によるマイグレーション
（generate / migrate / push / pull）を中核とする API 設計・実装時に参照する。

SQL Server への低レベル接続（`tedious` / `msnodesqlv8` ドライバー本体）は別スキル `mssql` を参照する
（`references/column-types/mssql.md` / `references/connect/mssql.md` に距離線あり）。同様に
Supabase 本体の機能は `supabase`、zod 本体の API は `zod`、Upstash Redis クライアント本体は
`upstash` を参照する。

rc.5 の主な挙動変更（relational filter の `undefined` が throw・`EmptyFilter`、`withReplicas` は primary 既定で
`db.$replica`、`DrizzleQueryError` の `paramsInErrors`、PostgreSQL の `--fix-conflicts`）と
rc.6 の主な変更（ドライバーの出力デコード設定の廃止と codecs、**クエリキャッシュ機能の削除**（`cache` オプション・`upstashCache()`・`$withCache()`）、
`pg` index の `.concurrently()` 削除、ESM のみ・Node.js `^20.19.0 || >=22.12.0`、`drizzle-orm/postgres`（旧 `@drizzle-team/minipg`）同梱と
`db.pipeline` / `db.parallel` / `db.bulkInsert` / `db.bulkUpdate`）は
`references/migration/v0-v1-changes.md` と `references/getting-started/latest-releases.md` に集約している。
公式の `read-replicas` ページ本文は rc.5 の挙動と食い違うため verbatim のまま残し、Notes で補足している。
公式の `cache` ページ本文も rc.6 では削除済みの API を記述したままのため同様に verbatim で残し、Notes に rc.6 での扱いを明記している。
`references/realtime/`（Drizzle Pulse）は公式ページが `drizzle-orm` `^1.0.0-rc.6` を要求し、`drizzle-orm@1.0.0-rc.6` は公開済みだが、
npm の `drizzle-pulse` は最新 `0.5.0`（peer は `drizzle-orm ^1.0.0-rc.5` と `@drizzle-team/minipg`）で rc.6 相当の版が未公開のため、
公開パッケージでは未検証。詳細は `realtime-overview.md` の Notes。

v0.x → v1.0 の破壊的変更は `references/migration/v0-v1-changes.md` に一覧があり、影響を受ける
個別ページ（`drizzle-kit/` の各コマンド、`relational-queries/rqb.md` / `relations.md`、
`column-types/mssql.md` / `cockroach.md`、`connect/mssql.md` 等）には `## Notes` に
`Migration (v0 → v1): ...` を per-page で明記している。

## ディレクトリ構成

```text
skills/drizzle/
  SKILL.md
  references/
    getting-started/
      README.md
      overview.md
      get-started.md
      get-started-prisma-postgres.md
      why-drizzle.md
      gotchas.md
      faq.md
      sustainability.md
      latest-releases.md
    schema/
      README.md
      sql-schema-declaration.md
      indexes-constraints.md
      sequences.md
      views.md
      schemas.md
      extensions.md
      rls.md
      generated-columns.md
      custom-types.md
      codecs.md
    column-types/
      README.md
      pg.md
      mysql.md
      sqlite.md
      singlestore.md
      cockroach.md
      mssql.md
    connect/
      README.md
      connect-overview.md
      get-started-postgresql.md
      connect-neon.md
      connect-supabase.md
      connect-vercel-postgres.md
      connect-pglite.md
      connect-xata.md
      connect-nile.md
      connect-bun-sql.md
      connect-effect-postgres.md
      connect-netlify-db.md
      connect-appwrite-postgres.md
      connect-aws-data-api-pg.md
      connect-prisma-postgres.md
      connect-planetscale-postgres.md
      connect-drizzle-proxy.md
      mysql-drivers.md
      sqlite-drivers.md
      mssql.md
      cockroach.md
      singlestore.md
    queries/
      README.md
      data-querying.md
      select.md
      insert.md
      update.md
      delete.md
      operators.md
      query-utils.md
      joins.md
      aliases.md
      sql.md
      sql-comments.md
    relational-queries/
      README.md
      rqb.md
      relations.md
      relations-schema-declaration.md
      relations-v1-v2.md
    drizzle-kit/
      README.md
      kit-overview.md
      drizzle-kit-generate.md
      drizzle-kit-migrate.md
      drizzle-kit-push.md
      drizzle-kit-pull.md
      drizzle-kit-export.md
      drizzle-kit-check.md
      drizzle-kit-up.md
      drizzle-kit-studio.md
      kit-custom-migrations.md
      kit-migrations-for-teams.md
      kit-web-mobile.md
      drizzle-config-file.md
    advanced/
      README.md
      transactions.md
      batch.md
      pipeline.md
      parallel.md
      bulk-inserts-updates.md
      cache.md
      dynamic-query-building.md
      read-replicas.md
      set-operations.md
      jit-mappers.md
      perf-queries.md
      perf-serverless.md
    validations/
      README.md
      zod.md
      valibot.md
      typebox.md
      typebox-legacy.md
      arktype.md
      effect-schema.md
    extensions/
      README.md
      eslint-plugin.md
      graphql.md
    migration/
      README.md
      upgrade-v1.md
      v0-v1-changes.md
    agents/
      README.md
      agents.md
      drizzle-kit-mcp.md
      drizzle-kit-skills.md
      agent-setup-prompt.md
    realtime/
      README.md
      realtime-overview.md
      realtime-queries.md
      realtime-server-setup.md
      realtime-live-collections.md
    seeding/
      README.md
      seed-overview.md
      seed-functions.md
      seed-versioning.md
      seed-limitations.md
  samples/
    README.md
    schema-definition.md
    rqb-avoid-n-plus-one.md
    cursor-pagination.md
    limit-offset-pagination.md
    transactions.md
    joins-partial-select.md
    include-exclude-columns.md
    drizzle-zod-validation.md
    read-replicas.md
    upstash-cache.md
    nextjs-neon-todo.md
    deploy-fly-postgres.md
    connect-supabase.md
    connect-neon.md
    seed-with-relations.md
    conditional-filters.md
    upsert.md
    count-rows.md
  scripts/
    README.md
    install.md
    drizzle-kit.md
    config.md
    studio.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md` を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| インストール・クイックスタート（Prisma Postgres を含む）・`generate` と `push` の違い・FAQ | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| `pgTable` 等のテーブル宣言、index/constraint、sequence、view、schema 名前空間、RLS、generated column、custom type | schema | [references/schema/README.md](references/schema/README.md) |
| 方言別カラム型（PostgreSQL / MySQL / SQLite / SingleStore / CockroachDB / MSSQL）を調べたい | column-types | [references/column-types/README.md](references/column-types/README.md) |
| DB / ホスティング（Neon, Supabase, Vercel, PGlite, Xata, Nile, Bun, Effect, Netlify, Appwrite, AWS Data API, PlanetScale, drizzle-proxy）への接続方法、方言別ドライバー（MySQL / SQLite: Turso Database, SQLite Cloud, Cloudflare Durable Objects, Bun SQL (MySQL) を含む） | connect | [references/connect/README.md](references/connect/README.md) |
| SQL-like な select / insert / update / delete、フィルタ演算子、join、alias、magic `sql` operator | queries | [references/queries/README.md](references/queries/README.md) |
| `db.query` (RQB)、`defineRelations`、`with` によるネストしたリレーション取得、v1 → v2 移行 | relational-queries | [references/relational-queries/README.md](references/relational-queries/README.md) |
| `drizzle-kit generate` / `migrate` / `push` / `pull` / `export` / `check` / `up` / `studio`、`drizzle.config.ts` | drizzle-kit | [references/drizzle-kit/README.md](references/drizzle-kit/README.md) |
| トランザクション、`batch` / `pipeline` / `parallel` / `bulkInsert` / `bulkUpdate`、クエリキャッシュ、動的クエリ構築、read replica、集合演算、パフォーマンスチューニング | advanced | [references/advanced/README.md](references/advanced/README.md) |
| drizzle-zod / valibot / typebox / arktype / effect-schema によるスキーマ生成 | validations | [references/validations/README.md](references/validations/README.md) |
| eslint-plugin-drizzle、drizzle-graphql | extensions | [references/extensions/README.md](references/extensions/README.md) |
| v0.x → v1.0 の破壊的変更・アップグレード手順 | migration | [references/migration/README.md](references/migration/README.md) |
| Drizzle Kit の MCP サーバー (`drizzle-kit mcp`)・同梱 Agent Skill (`drizzle-kit skills`)・コーディングエージェント設定プロンプト | agents | [references/agents/README.md](references/agents/README.md) |
| Drizzle Pulse (PostgreSQL realtime、`createRuntime`、live collections、CDC イベント) | realtime | [references/realtime/README.md](references/realtime/README.md) |
| drizzle-seed による決定的なフェイクデータ投入 | seeding | [references/seeding/README.md](references/seeding/README.md) |
| 典型的な使い方・Fly.io（Managed Postgres）へのデプロイ例を知りたい | samples | [samples/README.md](samples/README.md) |
| インストール・CLI コマンドを知りたい | scripts | [scripts/README.md](scripts/README.md) |

## 将来の拡張

`drizzle-orm` v1.0.0 GA リリース時（npm dist-tag `latest` が `1.0.0` になった時点）に
`/update-skill drizzle check` を実行する。
