---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/marketplace-discovery/service/2026-02-05/marketplace-discovery-2026-02-05.json
---

# AWS Marketplace Discovery (`marketplace-discovery`)

## Signature / Usage

- With the AWS Marketplace Discovery API (Discovery API), you have programmatic access to the AWS Marketplace catalog.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/marketplace-discovery/service/2026-02-05/marketplace-discovery-2026-02-05.json#L54-L58 (the `aws.api#service` trait of `AWSMarketplaceDiscovery`, lines 54-58 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Marketplace Discovery",
          "arnNamespace": "aws-marketplace",
          "endpointPrefix": "discovery-marketplace"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `marketplace-discovery` |
| sdkId | `Marketplace Discovery` |
| API version | `2026-02-05` |
| CLI namespace | `aws marketplace-discovery` |
| IAM prefix | `aws-marketplace` |
| Skill | Out of scope |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/marketplace-discovery/service/2026-02-05/marketplace-discovery-2026-02-05.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_marketplace-discovery.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/marketplace-discovery/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
