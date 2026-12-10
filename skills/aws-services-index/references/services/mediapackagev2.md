---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/mediapackagev2/service/2022-12-25/mediapackagev2-2022-12-25.json
---

# AWS Elemental MediaPackage v2 (`mediapackagev2`)

## Signature / Usage

- The names of the entities that you use to access this API, like URLs and ARNs, all have the versioning information added, like "v2", to distinguish from the prior version.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/mediapackagev2/service/2022-12-25/mediapackagev2-2022-12-25.json#L10620-L10626 (the `aws.api#service` trait of `mediapackagev2`, lines 10620-10626 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "MediaPackageV2",
          "arnNamespace": "mediapackagev2",
          "cloudFormationName": "MediaPackageV2",
          "cloudTrailEventSource": "mediapackagev2.amazonaws.com",
          "endpointPrefix": "mediapackagev2"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `mediapackagev2` |
| sdkId | `MediaPackageV2` |
| API version | `2022-12-25` |
| CLI namespace | `aws mediapackagev2` |
| IAM prefix | `mediapackagev2` |
| Skill | Out of scope |
| Guides | User Guide: https://docs.aws.amazon.com/mediapackage/latest/userguide/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/mediapackagev2/service/2022-12-25/mediapackagev2-2022-12-25.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_mediapackagev2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/mediapackagev2/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
