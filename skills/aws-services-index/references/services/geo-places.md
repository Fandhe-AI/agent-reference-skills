---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/geo-places/service/2020-11-19/geo-places-2020-11-19.json
---

# Amazon Location Service Places V2 (`geo-places`)

## Signature / Usage

- The Places API enables powerful location search and geocoding capabilities for your applications, offering global coverage with rich, detailed information.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/geo-places/service/2020-11-19/geo-places-2020-11-19.json#L3269-L3273 (the `aws.api#service` trait of `PlacesService`, lines 3269-3273 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Geo Places",
          "arnNamespace": "geo-places",
          "cloudTrailEventSource": "geo-places.amazonaws.com"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `geo-places` |
| sdkId | `Geo Places` |
| API version | `2020-11-19` |
| CLI namespace | `aws geo-places` |
| IAM prefix | `geo-places` |
| Skill | Out of scope |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/geo-places/service/2020-11-19/geo-places-2020-11-19.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_geo-places.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/geo-places/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
