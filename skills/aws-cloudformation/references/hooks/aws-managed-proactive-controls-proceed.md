---
source: https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/aws-managed-proactive-controls-proceed.html
---

# Override controls for an operation

## Signature / Usage

When a control in `FAIL` mode stops an operation that you intend to run, rerun the operation with the `DisableValidation` parameter. The parameter is available on `CreateStack`, `UpdateStack`, and `CreateChangeSet`.

### What `DisableValidation` skips

`DisableValidation` skips the data protection and business continuity controls and early validation for that operation. Hooks that you create still run. For more information about early validation, see [Validate stack deployments](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/validate-stack-deployments.html) in the *CloudFormation User Guide*.

By default, any principal that is allowed to call `CreateStack`, `UpdateStack`, or `CreateChangeSet` can pass `DisableValidation`.

The following example updates a stack with the `--disable-validation` option.

```
aws cloudformation update-stack \
  --stack-name {{MyStack}} \
  --template-body {{file://template.yaml}} \
  --disable-validation
```

Keep the decision to rerun with `DisableValidation` with a person, instead of an automatic retry in a pipeline.

### Control who can use `DisableValidation`

To control which principals can pass `DisableValidation`, use the `cloudformation:DisableValidation` condition key. The key is a Boolean. You can deny the actions when the key is `true`, or allow the actions only when the key is `false`.

The following IAM policy denies `cloudformation:CreateStack`, `cloudformation:UpdateStack`, and `cloudformation:CreateChangeSet` when `cloudformation:DisableValidation` is `true`.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "DenyProactiveControlOverride",
      "Effect": "Deny",
      "Action": [
        "cloudformation:CreateStack",
        "cloudformation:UpdateStack",
        "cloudformation:CreateChangeSet"
      ],
      "Resource": "*",
      "Condition": {
        "Bool": {
          "cloudformation:DisableValidation": "true"
        }
      }
    }
  ]
}
```

To use the equivalent allow statement, allow the same actions with the condition value set to `false`.

## Notes

- Source: https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/aws-managed-proactive-controls-proceed.html (Markdown twin https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/aws-managed-proactive-controls-proceed.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- The `"Resource": "*"` statement in the example is a Deny of `DisableValidation`, not a broad grant.
- The `{{...}}` markers in the code blocks are placeholders from the source (values to replace), so the blocks are not valid as written until the markers are replaced.
- As of 2026-12-24, https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/aws-managed-proactive-controls-proceed.md returns 404 and https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/aws-managed-proactive-controls-proceed.html redirects (302) to the start page of the Hooks User Guide; the page is not listed in that guide's llms.txt, sitemap.xml or table of contents. No removal notice was found in those files or in the guide's doc-history.md. The content above is as retrieved on the date in the Source line.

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
- [Use controls with AI agents](./aws-managed-proactive-controls-ai-agents.md)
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
