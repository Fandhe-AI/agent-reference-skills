---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/gamelift/service/2015-10-01/gamelift-2015-10-01.json
---

# Amazon GameLift (`gamelift`)

## Signature / Usage

- Amazon GameLift Servers provides solutions for hosting session-based multiplayer game servers in the cloud, including tools for deploying, operating, and scaling game servers.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/gamelift/service/2015-10-01/gamelift-2015-10-01.json#L12015-L12021 (the `aws.api#service` trait of `GameLift`, lines 12015-12021 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "GameLift",
          "arnNamespace": "gamelift",
          "cloudFormationName": "GameLift",
          "cloudTrailEventSource": "gamelift.amazonaws.com",
          "endpointPrefix": "gamelift"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `gamelift` |
| sdkId | `GameLift` |
| API version | `2015-10-01` |
| CLI namespace | `aws gamelift` |
| IAM prefix | `gamelift` |
| Skill | Out of scope |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/gamelift/service/2015-10-01/gamelift-2015-10-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_gamelift.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/gamelift/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
