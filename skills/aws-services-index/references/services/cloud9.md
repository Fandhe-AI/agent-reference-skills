---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloud9/service/2017-09-23/cloud9-2017-09-23.json
---

# AWS Cloud9 (`cloud9`)

## Signature / Usage

- Cloud9 is a collection of tools that you can use to code, build, run, test, debug, and release software in the cloud.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloud9/service/2017-09-23/cloud9-2017-09-23.json#L77-L83 (the `aws.api#service` trait of `AWSCloud9WorkspaceManagementService`, lines 77-83 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Cloud9",
          "arnNamespace": "cloud9",
          "cloudFormationName": "Cloud9",
          "cloudTrailEventSource": "cloud9.amazonaws.com",
          "endpointPrefix": "cloud9"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `cloud9` |
| sdkId | `Cloud9` |
| API version | `2017-09-23` |
| CLI namespace | `aws cloud9` |
| IAM prefix | `cloud9` |
| Skill | Not yet covered (planned: `aws-devtools-cicd`) |
| Guides | API Reference: https://docs.aws.amazon.com/cloud9/latest/APIReference/<br>User Guide: https://docs.aws.amazon.com/cloud9/latest/user-guide/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloud9/service/2017-09-23/cloud9-2017-09-23.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloud9.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloud9/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
