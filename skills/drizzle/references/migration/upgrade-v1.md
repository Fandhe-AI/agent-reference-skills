---
source: https://orm.drizzle.team/docs/upgrade-v1
---

# Upgrading to Drizzle v1

Step-by-step procedure for upgrading a Drizzle 0.x project, or an earlier v1 beta / RC, to `drizzle-orm@rc` and `drizzle-kit@rc`.

## Signature / Usage

```bash
npm i drizzle-orm@rc
npm i -D drizzle-kit@rc
```

```bash
# Step 2 - convert the migrations folder to the new structure (local files only, the database is not changed)
npx drizzle-kit up
```

```plaintext
# Before: Drizzle 0.x
 drizzle/
 ├ 0000_create_users.sql
 └ meta/
   ├ 0000_snapshot.json
   └ _journal.json

# After: Drizzle v1
 drizzle/
 └ 20260101120000_create_users/
   ├ migration.sql
   └ snapshot.json
```

```bash
# Step 4 - validate the converted local history
npx drizzle-kit check

# Step 5 - run migrations as usual (or call your application's migrate() function)
npx drizzle-kit migrate
```

## Notes

- Steps: (1) update both packages (`drizzle-orm` and `drizzle-kit` are ES modules only; on Node.js both require `^20.19.0 || >=22.12.0`; back up the database and migration files first), (2) `drizzle-kit up`, (3) update application code against the breaking changes for your dialect (`v0-v1-changes`), (4) `drizzle-kit check`, (5) run migrations.
- Migration (v0 → v1): the migration folder structure changed. `meta/_journal.json` is removed, each migration gets its own folder named from the old journal's timestamp and migration name, SQL is preserved and snapshots move to a DDL-based format. `drizzle-kit drop` is removed. Removing the shared journal avoids Git conflicts in that file.
- Migration (v0 → v1): for PostgreSQL, `up` also upgrades older snapshots in projects that already use the v1 folder layout. The first snapshot contains the full schema and later snapshots store diffs; keep the entire snapshot chain. If conversion reports missing SQL files or snapshots, restore them from Git instead of deleting applied migrations.
- Migration (v0 → v1): `check` validates the local history and detects non-commutative migrations across branches (such as one branch renaming a table another alters); it does not verify the applied history in your database. Resolve reported conflicts before migrating; deleting or regenerating an already-applied migration can require resetting the database that ran it. See discussion #5005.
- Migration (v0 → v1): on the first run after upgrading, the migrator updates the existing migration history table (adds `name` and `applied_at`, associates applied migrations with their converted folders; `applied_at` stays `NULL` for older migrations). Previously applied migrations are not executed again. The migrator then applies every local migration whose full folder name is missing from the database, even if its timestamp is older than the latest applied one, so keep folder names stable. If a history entry cannot be matched the upgrade stops; restore the corresponding local migration rather than deleting the database history or creating a new initial migration.
- Migration (v0 → v1): projects using Relational Queries (RQB) must additionally migrate to the v2 `defineRelations()` API (`relations-v1-v2`).
- Migration (rc.5 → rc.6): rc.6 packages are ESM only (no CommonJS output, no `require` export condition); the published `drizzle-orm@1.0.0-rc.6` and `drizzle-kit@1.0.0-rc.6` declare `engines.node` `^20.19.0 || >=22.12.0` (checked with `npm view`).
- The official page also offers an AI-agent prompt for the upgrade that tells the agent to fetch instructions from `https://orm.drizzle.team/agent-upgrade/v1/prompt.md`; this skill does not reproduce that prompt.
- Source: https://orm.drizzle.team/docs/upgrade-v1 (docs repo commit 5b71f3f, retrieved 2026-12-10; transcribed from root `upgrade-v1.mdx`)

## Related

- [v0-v1-changes](./v0-v1-changes.md)
- [relations-v1-v2](../relational-queries/relations-v1-v2.md)
