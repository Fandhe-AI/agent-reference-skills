---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/agent-setup-guide.html
---

# Agent setup guide

## Signature / Usage

The [Agent Toolkit for AWS](https://github.com/aws/agent-toolkit-for-aws) on GitHub provides the `aws-core` plugin and its bundled `aws-cloudformation` skill. The skill helps AI coding agents author and validate CloudFormation templates, troubleshoot deployments, and generate AWS CDK code. The plugin also configures the AWS MCP Server for documentation search and AWS API access.

### Work with your coding agent

For a quick-start reference, you can drop this link directly into your agent's context:

```
https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/agent-setup-guide.md
```

Choose the installation method that matches your development environment.

### Prerequisites

Ensure the following prerequisites are in place:
- [uv](https://docs.astral.sh/uv/) installed on your system.
- [Node.js](https://nodejs.org/) (v18\+) installed on your system (required for skills installation).
- (Optional) An AWS account with IAM credentials set up on your local machine. Credentials are required for tools that execute AWS API calls (template validation, deployment troubleshooting), but not for documentation search. If you do not have credentials configured, see [Configuring the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-configure.html) for detailed instructions.

### What gets installed

| Component | What it provides |
| --- | --- |
| aws-cloudformation skill | Template authoring with secure defaults, 3-layer validation pipeline (cfn-lint, cfn-guard, change sets), and root-cause diagnosis of failed stacks using CloudFormation events and CloudTrail correlation. |
| AWS IaC MCP Server | Documentation search (CloudFormation and CDK), template validation, compliance checks, deployment troubleshooting, and CDK best practices -- all running locally on your machine. |

### Claude Code

#### Install the `aws-core` plugin

Run the following command to install the plugin from the official Claude Code marketplace:

```
/plugin install aws-core@claude-plugins-official
```

This installs the `aws-cloudformation` skill, other core AWS skills, agent hooks, and the AWS MCP Server configuration in one step.

#### Install AWS IaC MCP Server

Replace `AWS_PROFILE` with your local AWS profile name.

```bash
claude mcp add awslabs-aws-iac-mcp \
  -e AWS_PROFILE=default \
  -e AWS_REGION=us-east-1 \
  -e FASTMCP_LOG_LEVEL=ERROR \
  --scope user \
  -- uvx awslabs.aws-iac-mcp-server@latest
```

### Codex

#### Install CloudFormation skill

```bash
npx skills add aws/agent-toolkit-for-aws/skills --skill aws-cloudformation --yes --global
```

#### Install AWS IaC MCP Server

Replace `AWS_PROFILE` with your local AWS profile name.

```bash
codex mcp add awslabs-aws-iac-mcp \
  --env AWS_PROFILE=default \
  --env AWS_REGION=us-east-1 \
  --env FASTMCP_LOG_LEVEL=ERROR \
  -- uvx awslabs.aws-iac-mcp-server@latest
```

### Cursor

#### Install CloudFormation skill

```bash
npx skills add aws/agent-toolkit-for-aws/skills --skill aws-cloudformation --yes --global
```

#### Install AWS IaC MCP Server

Add the following to `.cursor/mcp.json` under `"mcpServers"`. Replace `AWS_PROFILE` with your local AWS profile name.

```json
"awslabs.aws-iac-mcp": {
  "command": "uvx",
  "args": ["awslabs.aws-iac-mcp-server@latest"],
  "env": {
    "AWS_PROFILE": "default",
    "AWS_REGION": "us-east-1",
    "FASTMCP_LOG_LEVEL": "ERROR"
  }
}
```

### Kiro

#### Install CloudFormation skill in Kiro CLI

```bash
npx skills add aws/agent-toolkit-for-aws/skills --skill aws-cloudformation --yes --global
```

#### Install AWS IaC MCP Server

Add the following to `~/.kiro/settings/mcp.json` under `"mcpServers"`. Replace `AWS_PROFILE` with your local AWS profile name.

```json
"awslabs.aws-iac-mcp": {
  "command": "uvx",
  "args": ["awslabs.aws-iac-mcp-server@latest"],
  "env": {
    "AWS_PROFILE": "default",
    "AWS_REGION": "us-east-1",
    "FASTMCP_LOG_LEVEL": "ERROR"
  },
  "disabled": false
}
```

#### Install Kiro powers (from Kiro IDE)

Install the following Kiro power that provides specialized CloudFormation context and tools to Kiro agents on-demand:
- **CloudFormation and CDK** -- install via [Kiro powers link](https://kiro.dev/powers/aws-iac).

### GitHub Copilot

#### Install CloudFormation skill

```bash
npx skills add aws/agent-toolkit-for-aws/skills --skill aws-cloudformation --yes --global
```

#### Install AWS IaC MCP Server

Add the following to `.vscode/mcp.json` under `"servers"`. Replace `AWS_PROFILE` with your local AWS profile name.

```json
"awslabs.aws-iac-mcp": {
  "command": "uvx",
  "args": ["awslabs.aws-iac-mcp-server@latest"],
  "env": {
    "AWS_PROFILE": "default",
    "AWS_REGION": "us-east-1",
    "FASTMCP_LOG_LEVEL": "ERROR"
  }
}
```

### Windsurf

#### Install CloudFormation skill

```bash
npx skills add aws/agent-toolkit-for-aws/skills --skill aws-cloudformation --yes --global
```

#### Install AWS IaC MCP Server

Add the following to `~/.codeium/windsurf/mcp_config.json` under `"mcpServers"`. Replace `AWS_PROFILE` with your local AWS profile name.

```json
"awslabs.aws-iac-mcp": {
  "command": "uvx",
  "args": ["awslabs.aws-iac-mcp-server@latest"],
  "env": {
    "AWS_PROFILE": "default",
    "AWS_REGION": "us-east-1",
    "FASTMCP_LOG_LEVEL": "ERROR"
  }
}
```

### OpenCode

#### Install CloudFormation skill

```bash
npx skills add aws/agent-toolkit-for-aws/skills --skill aws-cloudformation --yes --global
```

#### Install AWS IaC MCP Server

Add the following to `~/.config/opencode/opencode.jsonc` under `"mcp"`.

Adapted (not in the official docs): the source uses the `mcpServers` format; OpenCode expects `type: "local"`, an array `command`, and `environment`. Replace `AWS_PROFILE` with your local AWS profile name.

```json
"awslabs.aws-iac-mcp": {
  "type": "local",
  "command": ["uvx", "awslabs.aws-iac-mcp-server@latest"],
  "environment": {
    "AWS_PROFILE": "default",
    "AWS_REGION": "us-east-1",
    "FASTMCP_LOG_LEVEL": "ERROR"
  }
}
```

### For all other agents compatible with agent skills and MCP Server configuration

For any other agent that supports the open-source agent skills format and MCP Server configuration, follow these steps:

#### Install CloudFormation skill

```bash
npx skills add aws/agent-toolkit-for-aws/skills --skill aws-cloudformation --yes --global
```

#### Install AWS IaC MCP Server

Add the AWS IaC MCP Server to your agent's MCP client configuration file under `"mcpServers"`. Replace `AWS_PROFILE` with your local AWS profile name.

```json
"awslabs.aws-iac-mcp": {
  "command": "uvx",
  "args": ["awslabs.aws-iac-mcp-server@latest"],
  "env": {
    "AWS_PROFILE": "default",
    "AWS_REGION": "us-east-1",
    "FASTMCP_LOG_LEVEL": "ERROR"
  }
}
```

### What you can do with your agent

Once configured, your agent can help you with:

| Task | Example prompt |
| --- | --- |
| Author a template | "Create a CloudFormation template for a VPC with public and private subnets" |
| Validate before deploying | "Validate my template at ./template.yaml and check for security issues" |
| Troubleshoot a failure | "My stack 'my-app' in us-east-1 failed to deploy. What happened?" |
| Search documentation | "What properties does AWS::ECS::Service support?" |
| CDK guidance | "Show me CDK best practices for Lambda functions" |
| Compliance checks | "Check if my template complies with security best practices" |

### IAM permissions

The MCP server requires the following AWS permissions for full functionality:

**For template validation and compliance:** No AWS permissions required (local validation only).

**For deployment troubleshooting:**

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "cloudformation:DescribeStacks",
        "cloudformation:DescribeStackEvents",
        "cloudformation:DescribeStackResources",
        "cloudtrail:LookupEvents"
      ],
      "Resource": "*"
    }
  ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/agent-setup-guide.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/agent-setup-guide.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- The IAM policy in "IAM permissions" uses `"Resource": "*"` as an illustrative broad grant; scope `Resource` to the stack ARNs and other resources you actually manage before using it.
- Caution: `uvx awslabs.aws-iac-mcp-server@latest` does not pin a version, so each run can fetch a different release; pin a reviewed version when you use it.
- Caution: `npx skills add ... --yes --global` skips the confirmation prompt and installs globally; review the skill source before you run it.
- Corrected from the official docs: the source puts the VS Code entry under `"mcpServers"`; `.vscode/mcp.json` uses `"servers"`. For OpenCode the source uses the `mcpServers` format with `command`/`args`/`env`; OpenCode reads `mcp` entries with `type: "local"`, an array `command`, and `environment`. The Windsurf and OpenCode paths lacked `~` in the source (`/.codeium/...`, `/.config/...`).
- The `aws-cloudformation` skill that the `aws-core` plugin bundles is a skill of the AWS Agent Toolkit; it shares its name with this repository skill but is a different thing.
- Claude Code plugins and `claude mcp add` are covered by `anthropic-claude-code-extend`, Codex by `openai-codex`, and the MCP protocol itself by `mcp-spec`.

## Related

- [Creating and managing stacks](./README.md)
