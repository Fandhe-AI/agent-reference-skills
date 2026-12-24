---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/continuum/service/2022-07-26/continuum-2022-07-26.json
---

# AWS Continuum (`continuum`)

## Signature / Usage

- AWS Continuum finds, validates, prioritizes, and remediates code vulnerabilities across the source repositories and AWS resources in your environments.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/continuum/service/2022-07-26/continuum-2022-07-26.json#L2069-L2074 (the `aws.api#service` trait of `Continuum`, lines 2069-2074 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Continuum",
          "arnNamespace": "continuum",
          "cloudTrailEventSource": "continuum.amazonaws.com",
          "endpointPrefix": "continuum"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `continuum` |
| sdkId | `Continuum` |
| API version | `2022-07-26` |
| CLI namespace | `aws continuum` |
| IAM prefix | `continuum` |
| Skill | Covered by `aws-security` |
| Guides | User Guide: https://docs.aws.amazon.com/continuum/latest/userguide/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/continuum/service/2022-07-26/continuum-2022-07-26.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_continuum.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/continuum/index.html (AWS CLI v2 2.44.7, retrieved 2026-12-23).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-23); other guides for the service may exist.

## Related

- [README](README.md)
