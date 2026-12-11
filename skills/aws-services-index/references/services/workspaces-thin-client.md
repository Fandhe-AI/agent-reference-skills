---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/workspaces-thin-client/service/2023-08-22/workspaces-thin-client-2023-08-22.json
---

# Amazon WorkSpaces Thin Client (`workspaces-thin-client`)

## Signature / Usage

- Amazon WorkSpaces Thin Client is an affordable device built to work with Amazon Web Services End User Computing (EUC) virtual desktops to provide users with a complete cloud desktop solution.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/workspaces-thin-client/service/2023-08-22/workspaces-thin-client-2023-08-22.json#L2260-L2264 (the `aws.api#service` trait of `ThinClient`, lines 2260-2264 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "WorkSpaces Thin Client",
          "arnNamespace": "thinclient",
          "cloudTrailEventSource": "thinclient.amazonaws.com"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `workspaces-thin-client` |
| sdkId | `WorkSpaces Thin Client` |
| API version | `2023-08-22` |
| CLI namespace | `aws workspaces-thin-client` |
| IAM prefix | `thinclient` |
| Skill | Out of scope |
| Guides | Administrator Guide: https://docs.aws.amazon.com/workspaces-thin-client/latest/ag/<br>API Reference: https://docs.aws.amazon.com/workspaces-thin-client/latest/api/<br>User Guide: https://docs.aws.amazon.com/workspaces-thin-client/latest/ug/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/workspaces-thin-client/service/2023-08-22/workspaces-thin-client-2023-08-22.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_workspaces-thin-client.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/workspaces-thin-client/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
