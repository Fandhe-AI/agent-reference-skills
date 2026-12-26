---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/medialive/service/2017-10-14/medialive-2017-10-14.json
---

# AWS Elemental MediaLive (`medialive`)

## Signature / Usage

- API for AWS Elemental MediaLive

Snippet taken from https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/medialive/service/2017-10-14/medialive-2017-10-14.json#L27483-L27489 (the `aws.api#service` trait of `MediaLive`, lines 27483-27489 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "MediaLive",
          "arnNamespace": "medialive",
          "cloudFormationName": "MediaLive",
          "cloudTrailEventSource": "medialive.amazonaws.com",
          "endpointPrefix": "medialive"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `medialive` |
| sdkId | `MediaLive` |
| API version | `2017-10-14` |
| CLI namespace | `aws medialive` |
| IAM prefix | `medialive` |
| Skill | Out of scope |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/medialive/service/2017-10-14/medialive-2017-10-14.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_medialive.html (Service Authorization Reference, retrieved 2026-12-26 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/medialive/index.html (AWS CLI v2 2.44.8, retrieved 2026-12-26).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-26); other guides for the service may exist.

## Related

- [README](README.md)
