---
source: https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/hooks-stack-level-filtering.html
---

# CloudFormation Hooks stack level filters

## Signature / Usage

You can add stack level filters to your CloudFormation Hooks to target specific stacks based on stack names and roles. This is useful in cases where you have multiple stacks with the same resource types, but the Hook is intended for specific stacks.

This section explains how these filters work and provides examples you can follow.

The basic structure of a Hook configuration without stack level filtering looks like this:

```json
{
  "CloudFormationConfiguration": {
    "HookConfiguration": {
      "HookInvocationStatus": {{"ENABLED"}},
      "TargetOperations": [
        {{"STACK",
        "RESOURCE"}}
      ],
      "FailureMode": {{"WARN"}},
      "Properties": {{{}}},
      "TargetFilters": {
        "Actions": [
          "{{CREATE}}",
          "{{UPDATE}}",
          "{{DELETE}}"
        ]
      }
    }
  }
}
```

For more information about the `HookConfiguration` syntax, see [Hook configuration schema syntax reference](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/hook-configuration-schema.html).

To use stack level filters, add a `StackFilters` key under `HookConfiguration`.

The `StackFilters` key has one required member and has two optional members.

- `FilteringCriteria` (required)
- `StackNames` (optional)
- `StackRoles` (optional)

The `StackNames` or `StackRoles` properties are optional. However, you must specify at least one of these properties.

If you create a Hook that targets [Cloud Control API](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/what-is-cloudcontrolapi.html) operations, all stack level filters will be ignored.

### `FilteringCriteria`

`FilteringCriteria` is a required parameter that specifies the filtering behavior. It can be set to either `ALL` or `ANY`.

- `ALL` invokes the Hook if all the filters are matched.
- `ANY` invokes the Hook if any one filter is matched.

### `StackNames`

To specify one or more stack names as filters in your Hooks configuration, use the following JSON structure:

```json
"StackNames": {
  "Include": [
    "string"
  ],
  "Exclude": [
    "string"
  ]
}
```

You must specify one of the following:

- `Include`: List of stack names to include. Only the stacks specified in this list will invoke the Hook.
  - Type: Array of strings
  - Max items: 50
  - Min items: 1
- `Exclude`: List of stack names to exclude. All stacks except those listed here will invoke the Hook.
  - Type: Array of strings
  - Max items: 50
  - Min items: 1

Each stack name in the `Include` and `Exclude` arrays must adhere to the following pattern and length requirements:

- Pattern: `^[a-zA-Z][-a-zA-Z0-9]*$`
- Max length: 128

`StackNames` support concrete stack names and full wildcard matching. To see examples using wildcards, see [Using wildcards with Hook target names](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/wildcard-hook-targets.html).

### `StackRoles`

To specify one or more [IAM roles](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-iam-servicerole.html) as filters in your Hook configuration, use the following JSON structure:

```json
"StackRoles": {
  "Include": [
    "string"
  ],
  "Exclude": [
    "string"
  ]
}
```

You must specify one of the following:

- `Include`: List of IAM role ARNs to target stacks associated with these roles. Only stack operations initiated by these roles will invoke the Hook.
  - Type: Array of strings
  - Max items: 50
  - Min items: 1
- `Exclude`: List of IAM role ARNs for stacks you want to exclude. The Hook will be invoked on all stacks except those initiated by the specified roles.
  - Type: Array of strings
  - Max items: 50
  - Min items: 1

Each stack role in the `Include` and `Exclude` arrays must adhere to the following pattern and length requirements:

- Pattern: `arn:.+:iam::[0-9]{12}:role/.+`
- Max length: 256

`StackRoles` allow wildcard characters in the following [ARN syntax](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference-arns.html#arns-syntax) sections:

- `partition`
- `account-id`
- `resource-id`

To see examples using wildcards in the ARN syntax sections, see [Using wildcards with Hook target names](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/wildcard-hook-targets.html).

### `Include` and `Exclude`

Each filter (`StackNames` and `StackRoles`) has an `Include` list and `Exclude` list. Using `StackNames` as an example, the Hook is only invoked on the stacks that are specified in `Include` list. If stack names are only specified in the `Exclude` list, the hook is only invoked on stacks that are *not* in the `Exclude` list. If both `Include` and `Exclude` are specified, the Hook targets what's in the `Include` list and not what's in the `Exclude` list.

For example, suppose you have four stacks: A, B, C, and D.

- `"Include": ["A","B"]` The Hook is invoked on A and B.
- `"Exclude": ["B"]` The Hook is invoked on A, C, and D.
- `"Include": ["A","B","C"], "Exclude": ["A","D"]` The Hook is invoked on B and C.
- `"Include": ["A","B","C"], "Exclude": ["A”,"B","C"]` The Hook is not invoked on any stack.

### Examples of stack level filters

This section provides examples you can follow to create stack level filters for CloudFormation Hooks.

#### Example 1: Include specific stacks

The following example specifies an `Include` list. The Hook is only invoked on stacks named `stack-test-1`, `stack-test-2` and `stack-test-3`.

```json
{
  "CloudFormationConfiguration": {
    "HookConfiguration": {
      "HookInvocationStatus": {{"ENABLED"}},
      "TargetOperations": [
        {{"STACK",
        "RESOURCE"}}
      ],
      "FailureMode": {{"WARN"}},
      "Properties": {{{}}},
      "StackFilters": {
        "FilteringCriteria": {{"ALL"}},
        "StackNames": {
          "Include": [
            {{"stack-test-1",
            "stack-test-2",
            "stack-test-3"}}
          ]
        }
      }
    }
  }
}
```

#### Example 2: Exclude specific stacks

If the stack names are instead added to the `Exclude` list, the Hook is invoked on any stack that is *not* named `stack-test-1`, `stack-test-2` or `stack-test-3`.

```json
{
  "CloudFormationConfiguration": {
    "HookConfiguration": {
      "HookInvocationStatus": {{"ENABLED"}},
      "TargetOperations": [
        {{"STACK",
        "RESOURCE"}}
      ],
      "FailureMode": {{"WARN"}},
      "Properties": {{{}}},
      "StackFilters": {
        "FilteringCriteria": {{"ALL"}},
        "StackNames": {
          "Exclude": [
            {{"stack-test-1",
            "stack-test-2",
            "stack-test-3"}}
          ]
        }
      }
    }
  }
}
```

#### Example 3: Combining include and exclude

If `Include` and `Exclude` lists aren't specified, the Hook is only invoked on the stacks in the `Include` that aren't in the `Exclude` list. In the following example, the Hook is only invoked on `stack-test-3`.

```json
{
  "CloudFormationConfiguration": {
    "HookConfiguration": {
      "HookInvocationStatus": {{"ENABLED"}},
      "TargetOperations": [
        {{"STACK",
        "RESOURCE"}}
      ],
      "FailureMode": {{"WARN"}},
      "Properties": {{{}}},
      "StackFilters": {
        "FilteringCriteria": {{"ALL"}},
        "StackNames": {
          "Include": [
            {{"stack-test-1",
            "stack-test-2",
            "stack-test-3"}}
          ],
          "Exclude": [
            {{"stack-test-1",
            "stack-test-2"}}
          ]
        }
      }
    }
  }
}
```

#### Example 4: Combining stack names and roles with `ALL` criteria

The following Hook includes three stack names, and one stack role. Because the `FilteringCriteria` is specified as `ALL`, the Hook is only invoked for stack that have *both* a matching stack name *and* the matching stack role.

```json
{
  "CloudFormationConfiguration": {
    "HookConfiguration": {
      "HookInvocationStatus": {{"ENABLED"}},
      "TargetOperations": [
        {{"STACK",
        "RESOURCE"}}
      ],
      "FailureMode": {{"WARN"}},
      "Properties": {{{}}},
      "StackFilters": {
        "FilteringCriteria": {{"ALL"}},
        "StackNames": {
          "Include": [
            {{"stack-test-1",
            "stack-test-2",
            "stack-test-3"}}
          ]
        },
        "StackRoles": {
          "Include": [{{"arn:aws:iam::123456789012:role/hook-role"}}]
        }
      }
    }
  }
}
```

#### Example 5: Combining stack names and roles with `ANY` criteria

The following Hook includes three stack names, and one stack role. Because the `FilteringCriteria` is specified as `ANY`, the Hook is invoked for stack that have *either* a matching stack name *or* the matching stack role.

```json
{
  "CloudFormationConfiguration": {
    "HookConfiguration": {
      "HookInvocationStatus": {{"ENABLED"}},
      "TargetOperations": [
        {{"STACK",
        "RESOURCE"}}
      ],
      "FailureMode": {{"WARN"}},
      "Properties": {{{}}},
      "StackFilters": {
        "FilteringCriteria": {{"ANY"}},
        "StackNames": {
          "Include": [
            {{"stack-test-1",
            "stack-test-2",
            "stack-test-3"}}
          ]
        },
        "StackRoles": {
            "Include": [{{"arn:aws:iam::123456789012:role/hook-role"}}]
        }
      }
    }
  }
}
```

## Notes

- Source: https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/hooks-stack-level-filtering.html (Markdown twin https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/hooks-stack-level-filtering.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- The `{{...}}` markers in the code blocks are placeholders from the source (values to replace), so the blocks are not valid as written until the markers are replaced.

## Related

- [hooks](./README.md)
- [What are CloudFormation Hooks?](./what-is-cloudformation-hooks.md)
- [Disable and enable CloudFormation Hooks](./hooks-disable-enable.md)
- [View invocation results for CloudFormation Hooks](./hooks-view-invocations.md)
- [Create Hooks using CloudFormation templates](./creating-hooks-with-cloudformation.md)
- [Creating and managing CloudFormation Hooks](./creating-and-managing-hooks.md)
- [CloudFormation Hooks concepts](./hooks-concepts.md)
- [AWS-managed proactive controls](./proactive-controls-hooks.md)
- [Data protection and business continuity controls](./aws-managed-proactive-controls.md)
- [View findings from controls](./aws-managed-proactive-controls-findings.md)
- [Override controls for an operation](./aws-managed-proactive-controls-proceed.md)
- [Use controls with AI agents](./aws-managed-proactive-controls-ai-agents.md)
- [Enable controls across an organization](./aws-managed-proactive-controls-organization.md)
- [Security and compliance controls from the Control Catalog](./proactive-controls-control-catalog.md)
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
- [Modeling custom CloudFormation Hooks](./hooks-model.md)
- [Modeling custom CloudFormation Hooks using Python](./hooks-model-python.md)
- [Registering a custom Hook with CloudFormation](./registering-hooks.md)
- [Testing a custom Hook in your AWS account](./testing-hooks.md)
- [Updating a custom Hook](./updating-registered-hook.md)
- [Deregistering a custom Hook from the CloudFormation registry](./deregistering-hooks.md)
- [Specifying input data for use in contract tests](./hooks-input-data-contract-test.md)
- [Schema syntax reference for CloudFormation Hooks](./hooks-schema.md)
- [Hook configuration schema syntax reference](./hook-configuration-schema.md)
- [CloudFormation Hooks target filters](./hooks-target-filtering.md)
- [Using wildcards with Hook target names](./wildcard-hook-targets.md)
- [Grant IAM permissions for CloudFormation Hooks](./grant-iam-permissions-for-hooks.md)
- [AWS KMS key policy and permissions for encrypting CloudFormation Hooks results at rest](./hooks-kms-key-policy.md)
- [Modeling custom CloudFormation Hooks](./hooks-model.md)
- [Modeling custom CloudFormation Hooks using Python](./hooks-model-python.md)
- [Registering a custom Hook with CloudFormation](./registering-hooks.md)
- [Testing a custom Hook in your AWS account](./testing-hooks.md)
- [Updating a custom Hook](./updating-registered-hook.md)
- [Deregistering a custom Hook from the CloudFormation registry](./deregistering-hooks.md)
- [Specifying input data for use in contract tests](./hooks-input-data-contract-test.md)
- [Schema syntax reference for CloudFormation Hooks](./hooks-schema.md)
- [Hook configuration schema syntax reference](./hook-configuration-schema.md)
- [CloudFormation Hooks target filters](./hooks-target-filtering.md)
- [Using wildcards with Hook target names](./wildcard-hook-targets.md)
- [Grant IAM permissions for CloudFormation Hooks](./grant-iam-permissions-for-hooks.md)
- [AWS KMS key policy and permissions for encrypting CloudFormation Hooks results at rest](./hooks-kms-key-policy.md)
