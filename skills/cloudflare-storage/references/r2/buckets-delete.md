---
source: https://developers.cloudflare.com/r2/buckets/delete-buckets/
---

# Delete buckets

A bucket must be emptied before it can be deleted. Emptying deletes the objects without deleting the bucket itself; deleting removes the bucket and its configuration.

## Signature / Usage

Add a lifecycle rule that expires all objects after 1 day:

```sh
npx wrangler r2 bucket lifecycle add <BUCKET_NAME> --expire-days 1
```

After the bucket is empty, remove the rule:

```sh
npx wrangler r2 bucket lifecycle remove <BUCKET_NAME> --id <RULE_ID>
```

Delete an empty bucket:

```sh
npx wrangler r2 bucket delete <BUCKET_NAME>
```

```sh
curl -X DELETE "https://api.cloudflare.com/client/v4/accounts/<ACCOUNT_ID>/r2/buckets/<BUCKET_NAME>" \
  -H "Authorization: Bearer <API_TOKEN>"
```

With a jurisdiction:

```sh
curl -X DELETE "https://api.cloudflare.com/client/v4/accounts/<ACCOUNT_ID>/r2/buckets/<BUCKET_NAME>" \
  -H "Authorization: Bearer <API_TOKEN>" \
  -H "cf-r2-jurisdiction: eu"
```

Cloudflare CLI (`cf`), lifecycle rule: `replace` replaces the entire ruleset. To keep your existing rules, including the default rule that aborts incomplete multipart uploads, start by saving the current rules to a file:

```sh
cf r2 buckets lifecycle get <BUCKET_NAME> > lifecycle.json
```

Add the following rule to the `rules` array in `lifecycle.json` without removing any existing rules. If `expire-all` is already in use, choose a different ID.

```json
{
  "id": "expire-all",
  "enabled": true,
  "conditions": { "prefix": "" },
  "deleteObjectsTransition": {
    "condition": { "type": "Age", "maxAge": 86400 }
  }
}
```

Apply the complete ruleset:

```sh
cf r2 buckets lifecycle replace <BUCKET_NAME> --body "$(cat lifecycle.json)"
```

After the bucket is empty, fetch the current rules again. Remove only the temporary rule from the file, then run the `replace` command again with all remaining rules.

### Background delete job

You can submit a background delete job with `cf`, but not with Wrangler. If the bucket has event notifications configured, the job fails with HTTP `409` (error code `10083`). To keep the notification rules, delete the objects in batches instead (see Notes).

Before starting the job, stop writes to the bucket and abort any in-progress multipart uploads. A job that completes synchronously does not abort them. Do not resume writes or start new uploads while the job is running.

```sh
cf r2 buckets jobs create <BUCKET_NAME> --job-type prefixDelete --prefix ""
```

Use the returned job ID to check its status. Wait for the job to complete successfully before deleting the bucket.

```sh
cf r2 buckets jobs get <JOB_ID> --bucket-name <BUCKET_NAME>
```

Delete the empty bucket with `cf`:

```sh
cf r2 buckets delete <BUCKET_NAME>
```

## Notes

- Source: https://developers.cloudflare.com/r2/buckets/delete-buckets/ (cloudflare-docs production `71961e3c3c7862e3c5f3cad99e20e1c41f1a3466`, retrieved 2026-12-24).
- Emptying is irreversible. Dashboard: bucket **Settings** tab, **Empty Bucket** section, **Empty**; large buckets are emptied in the background with progress shown.
- Alternative: lifecycle rule with no prefix filter and 1-day expiration; objects are typically removed within 24 hours (large buckets may take longer). Remove the rule as soon as the bucket is empty, because objects uploaded while it is active also expire.
- Other approaches: script that lists and deletes in batches using the S3 API or Workers API, or rclone.
- You cannot empty a bucket that has bucket lock rules; remove all lock rules first.
- `wrangler r2 bucket delete` fails if the bucket still contains objects.
- Deleting a bucket removes lifecycle rules, CORS settings, event notifications, and custom domains. Remove a custom domain association before or after deletion to avoid dangling DNS records.

## Related

- [Bucket locks](./buckets-bucket-locks.md)
- [Object lifecycles](./buckets-object-lifecycles.md)
- [Delete objects](./objects-delete.md)
- [Create new buckets](./buckets-create.md)
