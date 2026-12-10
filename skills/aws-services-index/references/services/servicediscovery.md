---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/servicediscovery/service/2017-03-14/servicediscovery-2017-03-14.json
---

# AWS Cloud Map (`servicediscovery`)

## Signature / Usage

- With Cloud Map, you can configure public DNS, private DNS, or HTTP namespaces that your microservice applications run in.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/servicediscovery/service/2017-03-14/servicediscovery-2017-03-14.json#L3860-L3866 (the `aws.api#service` trait of `Route53AutoNaming_v20170314`, lines 3860-3866 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "ServiceDiscovery",
          "arnNamespace": "servicediscovery",
          "cloudFormationName": "ServiceDiscovery",
          "cloudTrailEventSource": "servicediscovery.amazonaws.com",
          "endpointPrefix": "servicediscovery"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `servicediscovery` |
| sdkId | `ServiceDiscovery` |
| API version | `2017-03-14` |
| CLI namespace | `aws servicediscovery` |
| IAM prefix | `servicediscovery` |
| Skill | Not yet covered (planned: `aws-networking`) |
| Guides | API Reference: https://docs.aws.amazon.com/cloud-map/latest/api/<br>Developer Guide: https://docs.aws.amazon.com/cloud-map/latest/dg/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/servicediscovery/service/2017-03-14/servicediscovery-2017-03-14.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_servicediscovery.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/servicediscovery/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
