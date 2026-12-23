---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stack-aliases.html
---

# Stack alias

## Signature / Usage

You can't change the name of a CloudFormation stack after you create the stack. A stack alias provides a way to refer to a stack by a new name without deleting and recreating it.

A stack alias is an alternate name for an existing stack. After you set an alias, you can use the alias in place of the stack name in many CloudFormation operations.

### When to use a stack alias

Use a stack alias when:
- Your naming conventions have changed and existing stack names no longer follow them.
- You want a stack to have a new name, but you don't want to delete the stack and recreate its resources.
- You want to migrate scripts and tools to a new stack name over time. The stack name and the alias both work while the alias is set.

A stack alias changes only how you refer to a stack. To move resources between stacks or reorganize your stacks, use stack refactoring instead. For more information, see [Stack refactoring](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stack-refactoring.html).

### How a stack alias works

A stack alias points to exactly one stack in your AWS account and AWS Region. An alias isn't a separate resource and doesn't have its own Amazon Resource Name (ARN). Each stack can have one alias.

When you provide a name to an operation that supports aliases, CloudFormation first checks for a stack with that name, then for an alias. If the name doesn't match a stack or an alias, the operation returns the same error as for a stack that doesn't exist. If you provide a stack ARN, CloudFormation uses it directly.

### Stack alias considerations

When you use a stack alias, keep the following in mind:
- An alias name can contain only alphanumeric characters (case-sensitive) and hyphens. It must start with an alphabetic character and can't be longer than 128 characters.
- An alias name can't match the name of an existing stack in the same AWS account and AWS Region. If it does, the `SetAlias` operation returns a `ValidationError` error.
- An alias name can't match another active alias in the same AWS account and AWS Region. If it does, the `SetAlias` operation returns an `AlreadyExistsException` error.
- A stack can have only one alias. If you set an alias for a stack that already has one, the `SetAlias` operation returns a `LimitExceededException` error. To change the alias for a stack, remove the existing alias first, and then set the new one.
- While an alias is set, you can't create a new stack with that name. The `CreateStack` operation returns an `AlreadyExistsException` error.
- After you remove an alias, you can use that alias name again right away, for the same stack or a different one.
- When you delete a stack, CloudFormation automatically removes its alias after the delete operation completes.
- Operations that don't support aliases require the stack name or stack ARN. For example, you can't use an alias with the `CreateStack` operation or with StackSets operations. For the list of operations that support aliases, see [Use an alias in stack operations](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stack-aliases.html#stack-aliases-use-alias).

### Set a stack alias (AWS CLI)

Use the following procedure to set an alias for an existing stack using the AWS CLI.

**To set a stack alias**

1. Use the **set-alias** command. Specify the name or ARN of an existing stack with the `--stack-name` option, and the alias with the `--alias-name` option.

   ```
   aws cloudformation set-alias --stack-name {{my-legacy-stack}} \
       --alias-name {{my-new-name}}
   ```

   The command returns no output when it succeeds.

1. To verify the alias, use the **describe-stacks** command with the alias as the `--stack-name` value.

   ```
   aws cloudformation describe-stacks --stack-name {{my-new-name}}
   ```

   The response shows the actual stack name. If the stack has an alias, the response also includes the `AliasName` field.

   ```
   {
       "Stacks": [
           {
               "StackId": "arn:aws:cloudformation:us-east-1:123456789012:stack/my-legacy-stack/abc9dbf0-43c2-11e3-a6e8-50fa526be49c",
               "StackName": "my-legacy-stack",
               "CreationTime": "2026-06-17T15:47:44.000Z",
               "StackStatus": "CREATE_COMPLETE",
               "AliasName": "my-new-name"
           }
       ]
   }
   ```

### Use an alias in stack operations

After you set an alias, you can use it as the stack name in the following AWS CLI commands:
- [cancel-update-stack](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/cancel-update-stack.html)
- [continue-update-rollback](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/continue-update-rollback.html)
- [create-change-set](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/create-change-set.html)
- [delete-change-set](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/delete-change-set.html)
- [delete-stack](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/delete-stack.html)
- [describe-change-set](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/describe-change-set.html)
- [describe-change-set-hooks](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/describe-change-set-hooks.html)
- [describe-events](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/describe-events.html)
- [describe-stack-events](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/describe-stack-events.html)
- [describe-stack-resource](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/describe-stack-resource.html)
- [describe-stack-resource-drifts](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/describe-stack-resource-drifts.html)
- [describe-stack-resources](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/describe-stack-resources.html)
- [describe-stacks](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/describe-stacks.html)
- [detect-stack-drift](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/detect-stack-drift.html)
- [detect-stack-resource-drift](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/detect-stack-resource-drift.html)
- [execute-change-set](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/execute-change-set.html)
- [get-stack-policy](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/get-stack-policy.html)
- [get-template](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/get-template.html)
- [get-template-summary](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/get-template-summary.html)
- [list-change-sets](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/list-change-sets.html)
- [list-stack-resources](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/list-stack-resources.html)
- [rollback-stack](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/rollback-stack.html)
- [set-stack-policy](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/set-stack-policy.html)
- [signal-resource](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/signal-resource.html)
- [update-stack](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/update-stack.html)
- [update-termination-protection](https://docs.aws.amazon.com/cli/latest/reference/cloudformation/update-termination-protection.html)

For example, the following command updates a stack using its alias:

```
aws cloudformation update-stack --stack-name {{my-new-name}} \
    --template-body {{file://my-template.yaml}}
```

When you use an alias, the response shows the actual stack name. For all other operations, use the stack name or stack ARN.

### Remove a stack alias (AWS CLI)

To remove an alias, use the **remove-alias** command with the `--alias-name` option.

```
aws cloudformation remove-alias --alias-name {{my-new-name}}
```

The command returns no output when it succeeds. The command also succeeds if the alias doesn't exist.

### Stack alias and IAM

To manage aliases, your IAM principal must have permissions for the following actions:
- `cloudformation:SetAlias` – Set an alias for a stack.
- `cloudformation:RemoveAlias` – Remove an alias.

These actions are independent of other stack actions. Granting `cloudformation:SetAlias` doesn't grant permission to describe, update, or delete the stack. Grant each action that a principal needs.

You don't need any alias-specific permission to use an alias with the operations listed in [Use an alias in stack operations](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stack-aliases.html#stack-aliases-use-alias). Grant the action on the stack ARN as you would for any other request.

> [!IMPORTANT]
> Scope your policies to the stack ARN, not to an alias name. CloudFormation resolves an alias to the ARN of its stack before it evaluates permissions, so authorization always applies to the stack ARN. A statement that names an alias in the `Resource` element never matches, and it grants no access.

Because CloudFormation resolves the alias first, an alias grants no more access than the stack it points to. A `Deny` statement on the stack ARN still applies when the caller uses the alias, and an `Allow` statement on the stack ARN also applies. Aliases resolve only within your own AWS account, so an alias can't reference a stack in another account.

For an example policy, see [Allow alias management for a specific stack](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/security_iam_id-based-policy-examples.html#iam-policy-example-for-stack-aliases). For more information about scoping policies to stacks, see [Policy resources for CloudFormation](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/control-access-with-iam.html#resource-level-permissions).

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stack-aliases.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stack-aliases.md; retrieved 2026-12-23; guide Document history latest entry 2026-11-29)
- Omitted: the Topics link list (page navigation).

## Related

- [Creating and managing stacks](./README.md)
- [Stack refactoring](./stack-refactoring.md)
- [Example IAM identity-based policies for CloudFormation](../security/security-iam-id-based-policy-examples.md)
- [Control CloudFormation access with AWS Identity and Access Management](../security/control-access-with-iam.md)
