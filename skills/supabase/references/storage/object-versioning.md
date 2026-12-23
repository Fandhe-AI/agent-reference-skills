# オブジェクトの versioning と lifecycle policy

バケット内のオブジェクトの過去の版を保持し、読み取り・復元する機能。**Public Alpha**（仕様は変わり得る）。

## Signature / Usage

```js
// Create a bucket with versioning on
await supabase.storage.createBucket('avatars', { public: false, versioningStatus: 'ENABLED' })

// Turn on versioning for a bucket
await supabase.storage.updateBucket('avatars', { public: false, versioningStatus: 'ENABLED' })

// Pause versioning for new writes
await supabase.storage.updateBucket('avatars', { public: false, versioningStatus: 'SUSPENDED' })
```

`updateBucket` は `public` が必須。公開設定を変えないときは `getBucket` が返す現在の値を渡す。

版の一覧:

```js
const { data, error } = await supabase.storage.from('avatars').listV2({
  prefix: 'public/avatar1.png',
  exactMatch: true,
  noncurrentVersions: 'include',
  deleteMarkers: 'include',
})
```

版の復元（同じパスへ `sourceVersionId` を指定して `move`）:

```js
await supabase.storage.from('avatars').move('public/avatar1.png', 'public/avatar1.png', {
  sourceVersionId: 'a1f2e3d4-5b6c-4d7e-8f9a-0b1c2d3e4f5a',
})
```

復元したオブジェクトは新しい版 ID を持つ現行の版になり、`move` は復元元の版を完全に削除する。保存していた復元元の版 ID は以後使えない。

版の削除。`versionId` を指定した削除は完全削除で復元できないため、ID を確かめてから呼ぶ:

```js
await supabase.storage
  .from('avatars')
  .remove([
    'public/avatar2.png',
    { path: 'public/avatar1.png', versionId: 'a1f2e3d4-5b6c-4d7e-8f9a-0b1c2d3e4f5a' },
  ])
```

lifecycle policy（非現行の版を期限で削除）。バケットの versioning を有効にするまで効果は無い:

```js
const { data, error } = await supabase.storage.updateBucketLifecycle('avatars', {
  rules: [
    {
      id: 'expire-history',
      status: 'Enabled',
      filter: {},
      noncurrentVersionExpiration: {
        noncurrentDays: 30,
        newerNoncurrentVersions: 2,
      },
    },
  ],
})
```

現行の版だけを読ませる RLS policy:

```sql
create policy "Users can read current versions of their own objects"
on storage.objects
for select
to authenticated
using (
  bucket_id = 'avatars'
  and owner_id = (select auth.uid()::text)
  and archived_at is null
);
```

## Options / Props

| 状態 | 意味 | 変更先 |
|------|------|--------|
| `DISABLED` | 一度も有効にしていない（既定） | `ENABLED` |
| `ENABLED` | すべての書き込みで以前の版を保持 | `SUSPENDED` |
| `SUSPENDED` | 有効化後に新しい書き込みについて停止 | `ENABLED` |

| lifecycle rule のフィールド | 説明 |
|------------------------------|------|
| `id` | 任意。255 文字まで。省略時は Storage が生成 |
| `status` | `Enabled` / `Disabled`（必須） |
| `filter` | 必須。`{}` のみ（バケット全体に適用） |
| `noncurrentVersionExpiration.noncurrentDays` | 必須。1 以上の日数 |
| `noncurrentVersionExpiration.newerNoncurrentVersions` | 任意。年齢に関係なく残す新しい非現行版の数（1〜100） |

policy は 1〜1,000 rule。取得は `getBucketLifecycle`（無ければ `NoSuchLifecycleConfiguration`）、削除は `deleteBucketLifecycle`。

## Notes

- supabase-js 2.116.0 以降。self-hosted は既定で無効で、Storage サーバーに `STORAGE_VERSIONING_ENABLED=true` を設定する
- `ENABLED` のバケットでは `upsert: true` の上書きが以前の版を残し、版 ID なしの削除は delete marker を追加する。現行が delete marker のパスの読み取りは `NoSuchKey`
- 版を指定した読み取りは `download` / `info` / `createSignedUrl` / `getPublicUrl` の `versionId`。`info` の `version` が現行の版 ID
- `DISABLED` には戻せない。`SUSPENDED` では `is_versioned` が `false` の版がパスごとに 1 つだけで、書き込みや削除がそれを（非現行でも）置き換える
- `updateBucketLifecycle` は policy 全体を置き換える。残す rule はすべて毎回指定する。適用はおよそ 1 日 1 回で、期限切れの版は完全に削除される
- `storage.objects` の RLS はすべての版に適用される。オブジェクトを読める `select` policy は非現行版も読める。版 ID なしの削除にもパスへの `delete` 権限が必要。現行版のみに絞ると `copy` / `move` での復元はできない
- `emptyBucket` は delete marker を作らず全版を削除し復元できない。版付きバケットの `deleteBucket` は先に `emptyBucket` が必要
- file bucket のみ対象。lifecycle の prefix / tag / size フィルタと現行版の期限切れは未対応
- 保持した版は Storage の使用量に含まれる
- S3 プロトコル: ガイドは「versioning の意味論を現在サポートしない」とし、changelog（2026-12-01）は「書き込みと削除はバケットの versioning 状態に従うが、版 ID を指定する操作は `NotSupported`、`ListObjectVersions` は `NotImplemented`」と記す。公式の記述が食い違うため、版の操作は client library / Dashboard / Storage API で行う
- Source: https://supabase.com/docs/guides/storage/buckets/object-versioning.md 、 https://supabase.com/docs/guides/storage/buckets/lifecycle-policies.md 、 https://supabase.com/changelog/object-versioning-lifecycle-policies.md （取得日 2026-12-24）

## Related

- [Storage 概要](./overview.md)
- [アクセス制御](./access-control.md)
- [JS クライアント Storage](../client-js/storage.md)
