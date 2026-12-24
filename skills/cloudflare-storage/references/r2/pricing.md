---
source: https://developers.cloudflare.com/r2/pricing/
---

# Pricing

R2 charges for stored data volume plus Class A (state-mutating) and Class B (read) operations; Infrequent Access adds data retrieval fees. No egress charges for any storage class.

## Signature / Usage

```txt
Storage billed in GB-month = average of daily peak storage over a 30-day billing period.
1 GB for 5 days then 3 GB for 25 days = 1 GB * 5/30 month + 3 GB * 25/30 month = 2.66 GB-month
```

## Options / Props

| | Standard storage | Infrequent Access storage |
| --- | --- | --- |
| Storage | $0.0185 / GB-month | $0.01 / GB-month |
| Bandwidth | Default: up to 100 Gbps upload and 100 Gbps download per account (shared across storage classes) | Default: up to 100 Gbps upload and 100 Gbps download per account (shared across storage classes) |
| Class A Operations | $4.50 / million requests | $9.00 / million requests |
| Class B Operations | $0.36 / million requests | $0.90 / million requests |
| Data Retrieval (processing) | None | $0.01 / GB |
| Egress (data transfer to Internet) | Free | Free |
| Buckets per account | First 100,000 included + $0.10 per additional bucket per month | First 100,000 included + $0.10 per additional bucket per month |

Free tier (Standard storage only; does not apply to Infrequent Access):

| | Free |
| --- | --- |
| Storage | 10 GB-month / month |
| Class A Operations | 1 million requests / month |
| Class B Operations | 10 million requests / month |
| Egress (data transfer to Internet) | Free |

Minimum storage duration:

| Storage class | Minimum storage duration |
| --- | --- |
| Standard storage | None |
| Infrequent Access storage | 30 days |

## Notes

- Source: https://developers.cloudflare.com/r2/pricing/ (cloudflare-docs production `71961e3c3c7862e3c5f3cad99e20e1c41f1a3466`, retrieved 2026-12-24).
- Class A operations: `ListBuckets`, `PutBucket`, `ListObjects`, `PutObject`, `CopyObject`, `CompleteMultipartUpload`, `CreateMultipartUpload`, `LifecycleStorageTierTransition`, `ListMultipartUploads`, `UploadPart`, `UploadPartCopy`, `ListParts`, `PutBucketEncryption`, `PutBucketCors`, `PutBucketLifecycleConfiguration`.
- Class B operations: `HeadBucket`, `HeadObject`, `GetObject`, `UsageSummary`, `GetBucketEncryption`, `GetBucketLocation`, `GetBucketCors`, `GetBucketLifecycleConfiguration`.
- Free operations: `DeleteObject`, `DeleteBucket`, `AbortMultipartUpload`.
- Usage is rounded up to the next billing unit (one million and one operations bills as two million; 1.1 GB-month bills as 2 GB-month; 1.1 GB retrieved bills as 2 GB). All included usage is monthly.
- Infrequent Access is charged for the minimum duration even if deleted, moved, or replaced earlier; data retrieval fees apply whenever objects are read or copied.
- Standard storage pricing change: R2 Standard storage pricing is changing from $0.015 / GB-month to $0.0185 / GB-month. New pay-as-you-go subscriptions (subscribe or re-subscribe on or after January 1, 2027) pay $0.0185 from the start; existing pay-as-you-go subscriptions that started before January 1, 2027 keep $0.015 / GB-month until March 15, 2027, then pay $0.0185; contract customers keep current rates until renewal. All other R2 rates stay the same, and egress remains free. The table above shows the new rate.
- Bandwidth: each account has a default R2 bandwidth limit of up to 100 Gbps for uploads and 100 Gbps for downloads. Faster throughput options are a higher bandwidth limit on Cloudflare's shared network (requested from the dashboard, see `platform-limits.md`) or reserved bandwidth through dedicated network links in 100 Gbps increments (contact the Cloudflare Sales team or your account team).
- Egress directly from R2 (Workers API, S3 API, `r2.dev`) is free; other metered services connected to a bucket may charge.
- Super Slurper and Sippy are free; you pay for the Class A operations they make (objects under 100 MiB for Super Slurper, 200 MiB for Sippy, use a single Class A operation; larger objects use multipart and several). Source buckets may incur their own charges.
- Basin Catalog charges for catalog operations and compaction data processed on top of standard R2 charges.
- Failed requests: HTTP 401, HTTP 403 caused by authentication failures (`SignatureDoesNotMatch`, `ExpiredRequest`, `RequestTimeTooSkewed`), and HTTP 403 `AccessDenied` are not charged. Requests that pass auth but fail otherwise are billed by operation class (e.g. `PutObject` returning 412 or `BadDigest` 400 counts as Class A).
- Example: 1,000 x 1 GB Standard objects read 1,000 times each: storage 990 billable GB-months = $18.32 at the new $0.0185 rate ($14.85 at the previous $0.015 rate), operations within free tier, total $18.32. Infrequent Access example (1,000 x 1 GB, 5 days, 1,000 reads each) totals $10,019.90 (storage $10.00, Class A $9.00, Class B $0.90, retrieval $10,000.00), because the minimum duration makes 1,000 GB-months billable. Corrected from the official docs: the official page lists retrieval as 1,000 GB / $10.00 and a total of $29.90, but 1,000 reads of each of 1,000 x 1 GB objects retrieve 1,000,000 GB, which at $0.01/GB is $10,000.00 (Class A $9.00 reflects 1,000 writes rounded up to one million operations at $9.00 per million). Asset hosting example (100,000 x 100 KB, 10,000,000 reads/day) totals $104.40.

## Related

- [Storage classes](./buckets-storage-classes.md)
- [Limits](./platform-limits.md)
- [Data migration](./data-migration-overview.md)
