---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/iam-toolbox/service/2018-05-10/iam-toolbox-2018-05-10.json
---

# IAM Toolbox (`iam-toolbox`)

## Signature / Usage

- Contains APIs to work with AWS Identity and Access Management (IAM).

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/iam-toolbox/service/2018-05-10/iam-toolbox-2018-05-10.json#L59-L64 (the `aws.api#service` trait of `AuthRequestService`, lines 59-64 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "IAM Toolbox",
          "arnNamespace": "iam",
          "cloudTrailEventSource": "iam-toolbox.amazonaws.com",
          "endpointPrefix": "iam-toolbox"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `iam-toolbox` |
| sdkId | `IAM Toolbox` |
| API version | `2018-05-10` |
| CLI namespace | `aws iam-toolbox` |
| IAM prefix | `iam` |
| Skill | Covered by `aws-iam` |
| Guides | API Reference: https://docs.aws.amazon.com/iam-toolbox/latest/APIReference/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/iam-toolbox/service/2018-05-10/iam-toolbox-2018-05-10.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_iam.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/iam-toolbox/index.html (AWS CLI v2 2.44.7, retrieved 2026-12-23).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-23); other guides for the service may exist.

## Related

- [README](README.md)
