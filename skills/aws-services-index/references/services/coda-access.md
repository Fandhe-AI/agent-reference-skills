---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/coda-access/service/2026-10-07/coda-access-2026-10-07.json
---

# AWS IAM CODA Access (`coda-access`)

## Signature / Usage

- Amazon Web Services IAM CODA Access provides access to the IAM role that a capability grant has in its linked account.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/coda-access/service/2026-10-07/coda-access-2026-10-07.json#L40-L44 (the `aws.api#service` trait of `CODAAccess_20261007`, lines 40-44 of the model file, verbatim):

```json
        "aws.api#service": {
          "arnNamespace": "coda",
          "endpointPrefix": "coda-access",
          "sdkId": "CODA Access"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `coda-access` |
| sdkId | `CODA Access` |
| API version | `2026-10-07` |
| CLI namespace | `aws coda-access` |
| IAM prefix | `coda`, `coda-access` |
| Skill | Covered by `aws-iam` |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/coda-access/service/2026-10-07/coda-access-2026-10-07.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_coda.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_coda-access.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/coda-access/index.html (AWS CLI v2 2.44.7, retrieved 2026-12-23).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-23); other guides for the service may exist.

## Related

- [README](README.md)
