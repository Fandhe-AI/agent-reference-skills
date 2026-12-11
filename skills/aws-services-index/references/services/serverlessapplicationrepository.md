---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/serverlessapplicationrepository/service/2017-09-08/serverlessapplicationrepository-2017-09-08.json
---

# AWSServerlessApplicationRepository (`serverlessapplicationrepository`)

## Signature / Usage

- The AWS Serverless Application Repository makes it easy for developers and enterprises to quickly find and deploy serverless applications in the AWS Cloud.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/serverlessapplicationrepository/service/2017-09-08/serverlessapplicationrepository-2017-09-08.json#L1980-L1987 (the `aws.api#service` trait of `ServerlessApplicationRepository`, lines 1980-1987 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "ServerlessApplicationRepository",
          "arnNamespace": "serverlessrepo",
          "cloudFormationName": "ServerlessApplicationRepository",
          "cloudTrailEventSource": "serverlessapplicationrepository.amazonaws.com",
          "docId": "serverlessrepo-2017-09-08",
          "endpointPrefix": "serverlessrepo"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `serverlessapplicationrepository` |
| sdkId | `ServerlessApplicationRepository` |
| API version | `2017-09-08` |
| CLI namespace | `aws serverlessrepo` |
| IAM prefix | `serverlessrepo` |
| Skill | Not yet covered (planned: `aws-sam`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/serverlessapplicationrepository/service/2017-09-08/serverlessapplicationrepository-2017-09-08.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_serverlessrepo.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/serverlessrepo/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
