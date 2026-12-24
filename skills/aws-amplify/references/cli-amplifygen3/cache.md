---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/cache/index.html
---

# cache

## Signature / Usage

### Description

Clear or refresh a deployment’s server-side data cache, the cache behind incremental static regeneration (ISR). Both commands pick entries by the cache tags your app assigns to them, for example with Next.js cacheTag.

`aws amplifygen3 cache purge` drops the entries, so the next request rebuilds them and waits for the result. `aws amplifygen3 cache revalidate` marks them stale, so visitors keep getting the stored content while a fresh copy is built in the background.

### Synopsis

```
cache
```

### Options

*None*

### Available Commands

- [purge](./cache-purge.md)
- [revalidate](./cache-revalidate.md)

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/cache/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/cache/index.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The links under `### Available Commands` are rewritten to the files of this skill.

## Related

- [amplifygen3](./amplifygen3.md)
- [cache-purge](./cache-purge.md)
- [cache-revalidate](./cache-revalidate.md)
