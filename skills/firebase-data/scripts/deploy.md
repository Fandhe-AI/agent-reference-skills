---
source: https://firebase.google.com/docs/rules/manage-deploy
---

# Deploy

Security Rules・インデックス・SQL Connect の配備。

## Security Rules

> **警告**: 配備した内容が本番のルールを置き換える。コンソールで編集した内容も失われるので、先にエミュレータでテストし、差分を確認する。

```bash
firebase deploy --only firestore:rules
```

```bash
firebase deploy --only database
```

```bash
firebase deploy --only storage
```

## Firestore のインデックス

> **警告**: ファイルに無いインデックスとフィールドの設定は、削除するかを尋ねられる。`--force` を付けると確認なしで削除する。先に `firebase firestore:indexes` で現在の定義を書き出し、ファイルに含める。

```bash
firebase deploy --only firestore:indexes
```

## SQL Connect

> **警告**: `STRICT` の移行と `--force` は、使われていない表・列や、合わないコネクターを削除する。先に `sql:diff` の出力を読む。

```bash
firebase dataconnect:sql:diff
```

```bash
firebase dataconnect:sql:migrate
```

```bash
firebase deploy --only dataconnect
```

```bash
firebase dataconnect:sdk:generate
```

## Notes

- Source: https://firebase.google.com/docs/firestore/query-data/configure-indexes-json (indexes, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect/manage-schemas-and-connectors (SQL Connect deployment, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/rules/manage-deploy (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
