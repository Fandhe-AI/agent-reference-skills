---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-agentcore-control/service/2023-06-05/bedrock-agentcore-control-2023-06-05.json
---

# Amazon Bedrock AgentCore Control (`bedrock-agentcore-control`)

## Signature / Usage

- Welcome to the Amazon Bedrock AgentCore Control plane API reference.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-agentcore-control/service/2023-06-05/bedrock-agentcore-control-2023-06-05.json#L1283-L1288 (the `aws.api#service` trait of `AmazonBedrockAgentCoreControl`, lines 1283-1288 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Bedrock AgentCore Control",
          "arnNamespace": "bedrock-agentcore",
          "endpointPrefix": "bedrock-agentcore-control",
          "cloudTrailEventSource": "bedrock-agentcore.amazonaws.com"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `bedrock-agentcore-control` |
| sdkId | `Bedrock AgentCore Control` |
| API version | `2023-06-05` |
| CLI namespace | `aws bedrock-agentcore-control` |
| IAM prefix | `bedrock-agentcore` |
| Skill | Not yet covered (planned: `aws-bedrock`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bedrock-agentcore-control/service/2023-06-05/bedrock-agentcore-control-2023-06-05.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bedrock-agentcore.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/bedrock-agentcore-control/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
