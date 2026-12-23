---
source: https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/aws-managed-proactive-controls-organization.html
---

# Enable controls across an organization

## Signature / Usage

To enable a control across an organization, deploy an `AWS::CloudFormation::HookTypeConfig` resource for each control with service-managed CloudFormation StackSets. Settings can differ by organizational unit (OU). For example, you can set a control to `FAIL` mode in a production OU and to `WARN` mode in a development OU.

### Create a template that sets a control's mode

The following template contains one `AWS::CloudFormation::HookTypeConfig` resource that configures the `AWS::Controls::IAMRoleInUseRemoved` control. The `FailureMode` parameter sets the mode for each stack set that you create from the template.

```yaml
AWSTemplateFormatVersion: 2010-09-09
Parameters:
  FailureMode:
    Type: String
    AllowedValues:
      - FAIL
      - WARN
Resources:
  IAMRoleInUseRemovedConfig:
    Type: AWS::CloudFormation::HookTypeConfig
    Properties:
      TypeName: AWS::Controls::IAMRoleInUseRemoved
      Configuration: !Sub '{"CloudFormationConfiguration":{"HookConfiguration":{"HookInvocationStatus":"ENABLED","FailureMode":"${FailureMode}"}}}'
```

### Deploy the template to organizational units with StackSets

Create one stack set for each mode, and then create stack instances in the OUs that use that mode. The following example sets `FAIL` mode in a production OU and `WARN` mode in a development OU.

**To enable a control across an organization (AWS CLI)**

1. Use the [create-stack-set](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/create-stack-set.html) command to create the stack set for the production OU.

   ```
   aws cloudformation create-stack-set \
     --stack-set-name {{ProactiveControlsProd}} \
     --template-body {{file://template.yaml}} \
     --parameters ParameterKey=FailureMode,ParameterValue=FAIL \
     --permission-model SERVICE_MANAGED \
     --auto-deployment Enabled=true,RetainStacksOnAccountRemoval=false
   ```

1. Use the [create-stack-instances](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/create-stack-instances.html) command to deploy the stack set to the production OU.

   ```
   aws cloudformation create-stack-instances \
     --stack-set-name {{ProactiveControlsProd}} \
     --deployment-targets OrganizationalUnitIds={{ou-1111-11111111}} \
     --regions {{us-east-1}}
   ```

1. Create the stack set for the development OU with `WARN` mode.

   ```
   aws cloudformation create-stack-set \
     --stack-set-name {{ProactiveControlsDev}} \
     --template-body {{file://template.yaml}} \
     --parameters ParameterKey=FailureMode,ParameterValue=WARN \
     --permission-model SERVICE_MANAGED \
     --auto-deployment Enabled=true,RetainStacksOnAccountRemoval=false
   ```

1. Deploy the stack set to the development OU.

   ```
   aws cloudformation create-stack-instances \
     --stack-set-name {{ProactiveControlsDev}} \
     --deployment-targets OrganizationalUnitIds={{ou-2222-22222222}} \
     --regions {{us-east-1}}
   ```

## Notes

- Source: https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/aws-managed-proactive-controls-organization.html (Markdown twin https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/aws-managed-proactive-controls-organization.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- The `{{...}}` markers in the code blocks are placeholders from the source (values to replace), so the blocks are not valid as written until the markers are replaced.
- As of 2026-12-24, https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/aws-managed-proactive-controls-organization.md returns 404 and https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/aws-managed-proactive-controls-organization.html redirects (302) to the start page of the Hooks User Guide; the page is not listed in that guide's llms.txt, sitemap.xml or table of contents. No removal notice was found in those files or in the guide's doc-history.md. The content above is as retrieved on the date in the Source line.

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
- [Use controls with AI agents](./aws-managed-proactive-controls-ai-agents.md)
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
