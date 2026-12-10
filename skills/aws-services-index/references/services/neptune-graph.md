---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/neptune-graph/service/2023-11-29/neptune-graph-2023-11-29.json
---

# Amazon Neptune Graph (`neptune-graph`)

## Signature / Usage

- Neptune Analytics is a new analytics database engine for Amazon Neptune that helps customers get to insights faster by quickly processing large amounts of graph data, invoking popular graph analytic algorithms in low-latency queries, and getting analytics results in seconds.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/neptune-graph/service/2023-11-29/neptune-graph-2023-11-29.json#L65-L69 (the `aws.api#service` trait of `AmazonNeptuneGraph`, lines 65-69 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Neptune Graph",
          "arnNamespace": "neptune-graph",
          "cloudTrailEventSource": "neptune-graph.amazonaws.com"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `neptune-graph` |
| sdkId | `Neptune Graph` |
| API version | `2023-11-29` |
| CLI namespace | `aws neptune-graph` |
| IAM prefix | `neptune-graph` |
| Skill | Not yet covered (planned: `aws-databases-other`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/neptune-graph/service/2023-11-29/neptune-graph-2023-11-29.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_neptune-graph.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/neptune-graph/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
