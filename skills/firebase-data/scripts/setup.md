---
source: https://firebase.google.com/docs/firestore/quickstart
---

# Setup

SDK・CLI の導入と、プロジェクトの初期化。

## Web SDK の導入

```bash
npm install firebase@13.5.1 --save
```

## CLI の導入と初期化

Adapted (not in the official docs): the CLI version is pinned.

```bash
npm install -g firebase-tools@16.0.1
firebase init firestore
firebase init database
firebase init storage
firebase init dataconnect
```

`firebase-tools` 16.0.1 は Node.js 22 以上が必要。必要な製品の `init` だけを実行する。

## Realtime Database のインスタンス URL の確認

```bash
firebase database:instances:list
```

## Notes

- Source: https://firebase.google.com/docs/rules/manage-deploy (firebase init, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect/quickstart (CLI and dataconnect, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/faq-and-troubleshooting (instances, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/firestore/quickstart (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
