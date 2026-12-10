---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/application-discovery-service/service/2015-11-01/application-discovery-service-2015-11-01.json
---

# AWS Application Discovery Service (`application-discovery-service`)

## Signature / Usage

- Amazon Web Services Application Discovery Service (Application Discovery Service) helps you plan application migration projects.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/application-discovery-service/service/2015-11-01/application-discovery-service-2015-11-01.json#L122-L129 (the `aws.api#service` trait of `AWSPoseidonService_V2015_11_01`, lines 122-129 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Application Discovery Service",
          "arnNamespace": "discovery",
          "cloudFormationName": "ApplicationDiscoveryService",
          "cloudTrailEventSource": "applicationdiscoveryservice.amazonaws.com",
          "docId": "discovery-2015-11-01",
          "endpointPrefix": "discovery"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `application-discovery-service` |
| sdkId | `Application Discovery Service` |
| API version | `2015-11-01` |
| CLI namespace | `aws discovery` |
| IAM prefix | `discovery` |
| Skill | Out of scope |
| Guides | API Reference: https://docs.aws.amazon.com/application-discovery/latest/APIReference/<br>User Guide: https://docs.aws.amazon.com/application-discovery/latest/userguide/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/application-discovery-service/service/2015-11-01/application-discovery-service-2015-11-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_discovery.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/discovery/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
