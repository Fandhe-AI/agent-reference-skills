---
source: https://docs.aws.amazon.com/cdk/v2/guide/toolkit-library-configure.html
---

# Configuring your CDK Toolkit instance

## Signature / Usage

Learn how to customize your AWS CDK Toolkit Library instance with options for message handling, AWS profile selection, and stack selection strategies. This guide explains the available configuration options and how to implement them effectively to meet your specific deployment requirements.

### Configuring your AWS profile

When you use the CDK Toolkit Library, it makes API calls to AWS using the SDK. While authentication is loaded automatically from your environment, you can explicitly specify which profile to use:

```typescript
import { Toolkit } from '@aws-cdk/toolkit-lib';

// Create a toolkit instance with a specific AWS profile
const toolkit = new Toolkit({
  sdkConfig: { profile: "my-profile" },
});
```

### Configuring stack selection

Most CDK Toolkit actions require you to specify which stacks to operate on. The [`StackSelector`](https://docs.aws.amazon.com/cdk/api/toolkit-lib/Package/toolkit-lib/Interface/StackSelector/) configuration controls this selection.

#### Select all stacks

Use this when you want to operate on every stack in your CDK app:

```typescript
import { StackSelectionStrategy } from '@aws-cdk/toolkit-lib';

// Select all stacks in the cloud assembly
await toolkit.deploy(cloudAssemblySource, {
  stacks: {
    strategy: StackSelectionStrategy.ALL_STACKS
  }
});
```

#### Select only main assembly stacks

Use this to select only the top-level stacks from the main assembly:

```typescript
// Select only top-level stacks
await toolkit.deploy(cloudAssemblySource, {
  stacks: {
    strategy: StackSelectionStrategy.MAIN_ASSEMBLY
  }
});
```

#### Select a single stack

Use this when your assembly contains exactly one stack and you want to assert this condition. If the assembly includes a single stack, it returns that stack. Otherwise, it throws an exception:

```typescript
// Ensure there's exactly one stack and select it
await toolkit.deploy(cloudAssemblySource, {
  stacks: {
    strategy: StackSelectionStrategy.ONLY_SINGLE
  }
});
```

#### Select stacks by pattern

Use this to select specific stacks by name pattern:

```typescript
// Select stacks matching specific patterns
await toolkit.deploy(cloudAssemblySource, {
  stacks: {
    strategy: StackSelectionStrategy.PATTERN_MUST_MATCH,
    patterns: ["Dev-*", "Test-Backend"],  // Supports wildcards
  }
});
```

> [!TIP]
> Use `PATTERN_MUST_MATCH_SINGLE` to ensure exactly one stack matches your patterns, or `PATTERN_MATCH` if it’s acceptable for no stacks to match. Pattern matching supports wildcards like "\*" to match multiple stacks with similar names.

### Configuring error handling

The CDK Toolkit uses structured errors to help you identify and handle issues. Each error includes:
- A **source** indicating where the error originated (toolkit or user).
- A specific **error type** (authentication, validation, etc.).
- A descriptive **message**.

#### Handling errors

Use the helper methods provided by the CDK Toolkit to detect and handle specific error types:

```typescript
import { ToolkitError } from '@aws-cdk/toolkit-lib';

try {
  // Attempt a CDK Toolkit operation
  await toolkit.deploy(cloudAssemblySource, {
    stacks: { strategy: StackSelectionStrategy.ALL_STACKS }
  });

} catch (error) {
  // Handle specific error types
  if (ToolkitError.isAuthenticationError(error)) {
    // Example: AWS credentials are missing or invalid
    console.error('Authentication failed. Check your AWS credentials.');

  } else if (ToolkitError.isAssemblyError(error)) {
    // Example: Your CDK app has errors in stack definitions
    console.error('CDK app error:', error.message);

  } else if (ToolkitError.isDeploymentError(error)) {
    // Example: CloudFormation deployment failed
    console.error('Deployment failed:', error.message);

  } else if (ToolkitError.isToolkitError(error)) {
    // Handle all other Toolkit errors
    console.error('CDK Toolkit error:', error.message);

  } else {
    // Handle unexpected errors
    console.error('Unexpected error:', error);
  }
}
```

> [!IMPORTANT]
> Don’t rely on `instanceof` checks for error types, as they can behave unexpectedly when working with multiple copies of the same package. Always use the provided helper methods like `ToolkitError.isAuthenticationError()`.

### Configuring Toolkit actions

Each CDK Toolkit action (deploy, synth, list, etc.) has its own specific configuration options. These actions allow you to manage the complete lifecycle of your CDK infrastructure. For detailed information on configuring individual actions, see [Configure CDK Toolkit programmatic actions](https://docs.aws.amazon.com/cdk/v2/guide/toolkit-library-actions.html).

> [!TIP]
> When building automation workflows, consider combining multiple actions in sequence. For example, you might want to `synth` your app, `list` the stacks to verify what will be deployed, and then `deploy` the infrastructure.

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/toolkit-library-configure.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/toolkit-library-configure.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- Mechanical change: links that the Markdown twin wraps whole in a code span (a backtick before the opening bracket and after the closing parenthesis, so the link is not rendered) are written as links whose text is code-formatted, as on the rendered page; the text is unchanged.

## Related

- [cdk-toolkit-library](./README.md)
- [CDK Toolkit Library overview](../overview/toolkit-library.md)
- [Getting started with the CDK Toolkit Library](./toolkit-library-gs.md)
- [Configuring CDK Toolkit programmatic actions](./toolkit-library-actions.md)
