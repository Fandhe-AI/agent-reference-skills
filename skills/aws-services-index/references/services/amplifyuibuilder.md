---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/amplifyuibuilder/service/2021-08-11/amplifyuibuilder-2021-08-11.json
---

# AWS Amplify UI Builder (`amplifyuibuilder`)

## Signature / Usage

- The Amplify UI Builder API provides a programmatic interface for creating and configuring user interface (UI) component libraries and themes for use in your Amplify applications.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/amplifyuibuilder/service/2021-08-11/amplifyuibuilder-2021-08-11.json#L107-L112 (the `aws.api#service` trait of `AmplifyUIBuilder`, lines 107-112 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "AmplifyUIBuilder",
          "arnNamespace": "amplifyuibuilder",
          "cloudFormationName": "AmplifyUIBuilder",
          "cloudTrailEventSource": "amplifyuibuilder.amazonaws.com"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `amplifyuibuilder` |
| sdkId | `AmplifyUIBuilder` |
| API version | `2021-08-11` |
| CLI namespace | `aws amplifyuibuilder` |
| IAM prefix | `amplifyuibuilder` |
| Skill | Not yet covered (planned: `aws-amplify`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/amplifyuibuilder/service/2021-08-11/amplifyuibuilder-2021-08-11.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_amplifyuibuilder.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifyuibuilder/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
