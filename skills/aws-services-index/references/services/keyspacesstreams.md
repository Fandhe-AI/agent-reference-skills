---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/keyspacesstreams/service/2024-09-09/keyspacesstreams-2024-09-09.json
---

# Amazon Keyspaces Streams (`keyspacesstreams`)

## Signature / Usage

- Amazon Keyspaces (for Apache Cassandra) change data capture (CDC) records change events for Amazon Keyspaces tables.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/keyspacesstreams/service/2024-09-09/keyspacesstreams-2024-09-09.json#L691-L696 (the `aws.api#service` trait of `KeyspacesStreams`, lines 691-696 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "KeyspacesStreams",
          "arnNamespace": "cassandra",
          "cloudTrailEventSource": "cassandra-streams.amazonaws.com",
          "endpointPrefix": "cassandra-streams"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `keyspacesstreams` |
| sdkId | `KeyspacesStreams` |
| API version | `2024-09-09` |
| CLI namespace | `aws keyspacesstreams` |
| IAM prefix | `cassandra` |
| Skill | Not yet covered (planned: `aws-databases-other`) |
| Guides | API Reference: https://docs.aws.amazon.com/keyspaces/latest/StreamsAPIReference/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/keyspacesstreams/service/2024-09-09/keyspacesstreams-2024-09-09.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_keyspaces.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/keyspacesstreams/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
