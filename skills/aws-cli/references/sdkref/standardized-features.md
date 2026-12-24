---
source: https://docs.aws.amazon.com/sdkref/latest/guide/standardized-features.html
---

# AWS SDKs and Tools standardized features

## Signature / Usage

Many features have been standardized to consistent defaults and to work the same way across many SDKs. This consistency increases productivity and clarity when coding across multiple SDKs. All settings can be overridden in code, see your specific SDK API for details.

> [!IMPORTANT]
> Not all SDKs support all features, or even all aspects within a feature.

Snippet taken from https://docs.aws.amazon.com/sdkref/latest/guide/file-format.html

```
[profile test]
region = us-west-2
s3 =
    max_concurrent_requests=10
    max_queue_size=1000
```

## Notes

- Source: https://docs.aws.amazon.com/sdkref/latest/guide/standardized-features.html (Markdown twin https://docs.aws.amazon.com/sdkref/latest/guide/standardized-features.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-14)
- Mechanical change: heading levels are shifted under the template sections, list markers and link-text spacing are normalized to satisfy markdownlint, and trailing whitespace is removed; the text is unchanged.
- Mechanical change: the source's bold callout labels (Important) are written as GitHub alerts (`> [!NOTE]` etc.); the text is unchanged.
- Mechanical change: the Topics list of the source is omitted; its entries are the pages of this guide.
- Snippet taken from https://docs.aws.amazon.com/sdkref/latest/guide/file-format.html (retrieved 2026-12-02): the source page has no code; the standardized features are configured in profiles of the shared `config` file, and this shows the profile format.

## Related

- [sdkref](./README.md)
- [AWS SDKs and tools settings reference](./settings-reference.md)
- [Account-based endpoints](./feature-account-endpoints.md)
- [AWS Region](./feature-region.md)
- [Retry behavior](./feature-retry-behavior.md)
- [Service-specific endpoints](./feature-ss-endpoints.md)
- [Smart configuration defaults](./feature-smart-config-defaults.md)
- [Credential refresh behavior](./feature-credential-refresh.md)
