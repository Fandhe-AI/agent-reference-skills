---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecs-mcp.html
---

# Amazon ECS MCP Service IAM actions, resources and condition keys (`ecs-mcp`)

## Signature / Usage

Use `ecs-mcp:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `ecs-mcp` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-mcp-getting-started.html (lines 55-68 of its Markdown twin https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-mcp-getting-started.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "MCPServerAccess",
      "Effect": "Allow",
      "Action": [
        "ecs-mcp:InvokeReadOnlyTools",
        "ecs-mcp:UseMcp"
      ],
      "Resource": "*"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `ecs-mcp:InvokeReadOnlyTools` | Grants permission to call read-only tools in MCP service | Read | not listed | not listed |
| `ecs-mcp:UseMcp` | Grants permission to use MCP service | Read | not listed | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecs-mcp.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-mcp-getting-started.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs-mcp-getting-started.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
