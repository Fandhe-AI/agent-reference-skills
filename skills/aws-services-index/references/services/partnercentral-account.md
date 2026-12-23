---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/partnercentral-account/service/2025-04-04/partnercentral-account-2025-04-04.json
---

# Partner Central Account API (`partnercentral-account`)

## Signature / Usage

- AWS Partner Central Account service provides APIs for managing partner accounts, connections, and profiles within the AWS Partner Network.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/partnercentral-account/service/2025-04-04/partnercentral-account-2025-04-04.json#L10640-L10645 (the `aws.api#service` trait of `PartnerCentralAccount`, lines 10640-10645 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "PartnerCentral Account",
          "endpointPrefix": "partnercentral-account",
          "arnNamespace": "partnercentral",
          "cloudTrailEventSource": "partnercentral-account.amazonaws.com"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `partnercentral-account` |
| sdkId | `PartnerCentral Account` |
| API version | `2025-04-04` |
| CLI namespace | `aws partnercentral-account` |
| IAM prefix | `partnercentral` |
| Skill | Out of scope |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/partnercentral-account/service/2025-04-04/partnercentral-account-2025-04-04.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_partner-central.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/partnercentral-account/index.html (AWS CLI v2 2.44.7, retrieved 2026-12-23).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-23); other guides for the service may exist.

## Related

- [README](README.md)
