---
source: https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/aws-managed-proactive-controls-ai-agents.html
---

# Use controls with AI agents

## Signature / Usage

Data protection and business continuity controls help you give AI agents more infrastructure work, such as cleanup and optimization. AI agents that deploy through CloudFormation or AWS Cloud Development Kit (AWS CDK) get the controls with no setup. The controls check the stack operations that the agent runs through CloudFormation, before any resource changes.

For agents, use the following recommendations:
- Deny `DisableValidation` in the roles that agents use. For more information, see [Override controls for an operation](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/aws-managed-proactive-controls-proceed.html).
- Set `FAIL` mode for the controls that cover the resources your applications depend on.
- Have the agent preview changes with change sets, or with `cdk deploy --method=prepare-change-set`. Have the agent read the findings with `describe-events` before it executes the change set. For more information, see [View findings from controls](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/aws-managed-proactive-controls-findings.html).

### Install the CloudFormation skill for your agent

To help your agent work with CloudFormation, install the `aws-cloudformation` skill from the Agent Toolkit for AWS. The skill helps the agent validate templates and change sets, read validation results, and troubleshoot failed stack operations. For example, for agents that support the open source agent skills format, run the following command:

```bash
npx skills add aws/agent-toolkit-for-aws/skills --skill aws-cloudformation --yes --global
```

For installation steps for Claude Code, Kiro, and other agents, see [Agent setup guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/agent-setup-guide.html) in the *CloudFormation User Guide*.

## Notes

- Source: https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/aws-managed-proactive-controls-ai-agents.html (Markdown twin https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/aws-managed-proactive-controls-ai-agents.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Caution: the `npx skills add` command installs a third-party skill globally without a review step; inspect the skill before you run it. The `aws-cloudformation` skill from the Agent Toolkit for AWS is a different skill from this `aws-cloudformation` reference skill, and the names collide.
- The page also mentions `cdk deploy`; for the AWS CDK see the `aws-cdk` skill.
- As of 2026-12-24, https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/aws-managed-proactive-controls-ai-agents.md returns 404 and https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/aws-managed-proactive-controls-ai-agents.html redirects (302) to the start page of the Hooks User Guide; the page is not listed in that guide's llms.txt, sitemap.xml or table of contents. No removal notice was found in those files or in the guide's doc-history.md. The content above is as retrieved on the date in the Source line.

## Related

- [hooks](./README.md)
- [What are CloudFormation Hooks?](./what-is-cloudformation-hooks.md)
- [Disable and enable CloudFormation Hooks](./hooks-disable-enable.md)
- [View invocation results for CloudFormation Hooks](./hooks-view-invocations.md)
- [Create Hooks using CloudFormation templates](./creating-hooks-with-cloudformation.md)
- [Creating and managing CloudFormation Hooks](./creating-and-managing-hooks.md)
- [CloudFormation Hooks concepts](./hooks-concepts.md)
- [AWS Control Tower proactive controls as Hooks](./proactive-controls-hooks.md)
- [Data protection and business continuity controls](./aws-managed-proactive-controls.md)
- [View findings from controls](./aws-managed-proactive-controls-findings.md)
- [Override controls for an operation](./aws-managed-proactive-controls-proceed.md)
- [Enable controls across an organization](./aws-managed-proactive-controls-organization.md)
- [Activate a proactive control-based Hook in your account](./proactive-controls-hooks-activate-hooks.md)
- [Delete proactive control-based Hooks in your account](./proactive-controls-hooks-delete-hooks.md)
- [Guard Hooks](./guard-hooks.md)
- [Write Guard rules to evaluate resources for Guard Hooks](./guard-hooks-write-rules.md)
- [Prepare to create a Guard Hook](./guard-hooks-prepare-to-create-hook.md)
- [Activate a Guard Hook in your account](./guard-hooks-activate-hooks.md)
- [Delete Guard Hooks in your account](./guard-hooks-delete-hooks.md)
- [Lambda Hooks](./lambda-hooks.md)
- [Create Lambda functions to evaluate resources for Lambda Hooks](./lambda-hooks-create-lambda-function.md)
- [Prepare to create a Lambda Hook](./lambda-hooks-prepare-to-create-hook.md)
- [Activate a Lambda Hook in your account](./lambda-hooks-activate-hooks.md)
- [View logs for the Lambda Hooks in your account](./lambda-hooks-view-logs.md)
- [Delete Lambda Hooks in your account](./lambda-hooks-delete-hooks.md)
- [Developing custom Hooks using the CloudFormation CLI](./hooks-develop.md)
- [Prerequisites for developing custom CloudFormation Hooks](./hooks-prerequisites.md)
- [Initiating a custom CloudFormation Hooks project](./hooks-init.md)
