---
source: https://firebase.google.com/docs/firestore/manage-data/delete-data
---

# Operations

データの削除、計測、バケットの設定。

## Firestore の再帰削除

> **警告**: 指定したパス以下の文書とサブコレクションをすべて削除する。元に戻せない。

```bash
firebase firestore:delete --recursive --database=DATABASE_ID PATH
```

## Realtime Database の計測

```bash
firebase database:profile
```

終了するまで操作を記録し、最後に集計を表示する。集計はプロトコルの分を含まないので、料金の見積もりには使わない。

## バケットの設定

> **警告**: `--cors-file` と `--lifecycle-file` は、バケットの既存の設定をファイルの内容で置き換える。先に `gcloud storage buckets describe gs://BUCKET_NAME` で現在の設定を確かめ、残す項目もファイルに含める。

```bash
gcloud storage buckets update gs://BUCKET_NAME --cors-file=cors.json
```

```bash
gcloud storage buckets update gs://BUCKET_NAME --versioning
```

> **警告**: ライフサイクルの設定は、既存のファイルを含むバケット全体に適用される。

```bash
gcloud storage buckets update gs://BUCKET_NAME --lifecycle-file=lifecycle.json
```

## バケット内のパスの削除

> **警告**: 確認なしで削除する。先に `gcloud storage ls` でパスを確かめる。

```bash
gcloud storage rm -r gs://BUCKET_NAME/PATH_TO_DELETE
```

## SQL Connect への直接アクセスの付与

```bash
firebase dataconnect:sql:grant --role writer --email EMAIL_ADDRESS
```

## Notes

- Source: https://firebase.google.com/docs/database/usage/profile (profiling, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/storage/gcp-integration (bucket commands, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect/manage-services-and-databases (SQL roles, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/firestore/manage-data/delete-data (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
