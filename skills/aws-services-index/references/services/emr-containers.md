---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/emr-containers/service/2020-10-01/emr-containers-2020-10-01.json
---

# Amazon EMR Containers (`emr-containers`)

## Signature / Usage

- Amazon EMR on EKS provides a deployment option for Amazon EMR that allows you to run open-source big data frameworks on Amazon Elastic Kubernetes Service (Amazon EKS).

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/emr-containers/service/2020-10-01/emr-containers-2020-10-01.json#L180-L186 (the `aws.api#service` trait of `AwsChicagoWebService`, lines 180-186 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "EMR containers",
          "arnNamespace": "emr-containers",
          "cloudFormationName": "EMRcontainers",
          "cloudTrailEventSource": "emrcontainers.amazonaws.com",
          "endpointPrefix": "emr-containers"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `emr-containers` |
| sdkId | `EMR containers` |
| API version | `2020-10-01` |
| CLI namespace | `aws emr-containers` |
| IAM prefix | `emr-containers` |
| Skill | Not yet covered (planned: `aws-analytics`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/emr-containers/service/2020-10-01/emr-containers-2020-10-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_emr-containers.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/emr-containers/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
