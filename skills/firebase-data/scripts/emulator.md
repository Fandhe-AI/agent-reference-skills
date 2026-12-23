---
source: https://firebase.google.com/docs/rules/emulator-setup
---

# Emulator

ローカルエミュレータの起動とテスト。

## 製品を選んで起動

```bash
firebase emulators:start --only firestore
```

```bash
firebase emulators:start --only database
```

```bash
firebase emulators:start --only storage
```

```bash
firebase emulators:start --only dataconnect
```

## テストの間だけ起動

```bash
firebase emulators:exec --only firestore "./my-test-script.sh"
```

テストには `demo-` で始まるプロジェクト ID を使う（本番に届かない）。

## SQL Connect のデータの書き出しと読み込み

```bash
firebase emulators:export --only dataconnect EXPORT_DIRECTORY
```

```bash
firebase emulators:exec ./your-test-script.sh --only dataconnect --import IMPORT_DIRECTORY
```

## Notes

- 環境変数 `FIREBASE_DATACONNECT_POSTGRESQL_STRING` に本番のデータベースを指定しない。起動時にスキーマが移行され、列や表が消えることがある。
- Source: https://firebase.google.com/docs/firestore/security/test-rules-emulator (emulators:exec, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect/cli-reference (export and import, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/rules/emulator-setup (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
