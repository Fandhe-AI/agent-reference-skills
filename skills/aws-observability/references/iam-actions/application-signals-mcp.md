---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-signals-mcp.html
---

# Amazon CloudWatch Application Signals MCP Server IAM actions, resources and condition keys (`application-signals-mcp`)

## Signature / Usage

Use `application-signals-mcp:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `application-signals-mcp` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `application-signals-mcp:CallReadOnlyTool` | Grants permission to invoke read-only Application Signals MCP tools (list\_monitored\_services, get\_service\_detail, query\_service\_metrics, list\_service\_operations, get\_slo, list\_slos, search\_transaction\_spans, query\_sampled\_traces, list\_slis, get\_enablement\_guide, list\_change\_events, list\_group\_services, audit\_group\_health, get\_group\_dependencies, get\_group\_changes, list\_grouping\_attribute\_definitions, audit\_services, audit\_slos, audit\_service\_operations, analyze\_canary\_failures) | Read | mcp-server\* | `aws:ResourceTag/${TagKey}` |
| `application-signals-mcp:InvokeMcp` | Grants permission to connect to and interact with the Application Signals MCP server (initialize, list tools, list resources, list prompts) | Read | mcp-server\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `mcp-server` | `arn:${Partition}:application-signals-mcp:${Region}:${Account}:mcp-server/*` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-signals-mcp.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: no page of the Amazon CloudWatch User Guide, the Amazon CloudWatch Logs User Guide, the Internet Monitor API Reference, the Network Flow Monitor API Reference, the Network Synthetic Monitor API Reference, the CloudWatch investigations API Reference, the Application Signals API Reference, the Amazon CloudWatch Application Insights API Reference, the CloudWatch Observability Access Manager API Reference, the CloudWatch Observability Admin API Reference, the CloudWatch RUM API Reference, the Amazon CloudWatch Synthetics API Reference and the Amazon CloudWatch API Reference (all pages searched, retrieved 2026-12-24), and none of the 655 searched pages of the IAM User Guide (retrieved 2026-12-01), contains a JSON policy example whose `Action` or `NotAction` names `application-signals-mcp:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
