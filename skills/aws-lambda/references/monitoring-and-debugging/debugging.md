---
source: https://docs.aws.amazon.com/lambda/latest/dg/debugging.html
---

# Remotely debug Lambda Event Functions with Visual Studio Code

## Signature / Usage

With the remote debugging feature in the [AWS Toolkit for Visual Studio Code](https://aws.amazon.com/visualstudiocode/), you can debug your Lambda Event Functions running directly in the AWS cloud. This is useful when investigating issues that are difficult to replicate locally or diagnose only with logs.

With remote debugging, you can:
- Set breakpoints in your Lambda Event Function code.
- Step through code execution in real-time.
- Inspect variables and state during runtime.
- Debug Lambda Event Functions deployed to AWS, including those in VPCs or with specific IAM permissions.

### Supported runtimes

Remote debugging is supported for the following runtimes:
- Python (AL2023)
- Java
- JavaScript/Node.js (AL2023)

> [!NOTE]
> Remote debugging is supported for both x86\_64 and arm64 architectures.

### Security and remote debugging

Remote debugging operates within existing Lambda security boundaries. Users can attach layers to an Event Function using the `UpdateFunctionConfiguration` permission, which already has the ability to access Event Function environment variables and configuration. Remote debugging doesn't extend beyond these existing permissions. Instead, it adds extra security controls through secure tunneling and automatic session management. Additionally, remote debugging is entirely a customer-controlled feature that requires explicit permissions and actions:
- **IoT Secure Tunnel Creation**: The AWS Toolkit must create an IoT secure tunnel, which only occurs with the user's explicit permission using `iot:OpenTunnel`.
- **Debug Layer Attachment and Token Management**: The debugging process maintains security through these controls:
  - The debugging layer must be attached to the Lambda Event Function and this process requires the following permissions: `lambda:UpdateFunctionConfiguration` and `lambda:GetLayerVersion`.
  - Update the security token (generated through `iot:OpenTunnel`) in the Event Function environment variable before each debug session. This step also requires `lambda:UpdateFunctionConfiguration`.
  - For security, this token is automatically rotated and the debug layer is automatically removed at the end of each debug session and cannot be reused.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/python-layers.html

```
aws lambda update-function-configuration --function-name {{my-function}} --cli-binary-format raw-in-base64-out --layers "{{arn:aws:lambda:us-east-1:123456789012:layer:my-layer:{{1}}}}"
```

### Prerequisites

Before you begin remote debugging, ensure you have the following:

1. A Lambda Event Function deployed to your AWS account.

1. AWS Toolkit for Visual Studio Code. See [Setting up the AWS Toolkit for Visual Studio Code](https://docs.aws.amazon.com/toolkit-for-vscode/latest/userguide/setup-toolkit.html) for installation instructions.

1. The version of the AWS Toolkit you have installed is **3.69.0** or later.

1. AWS credentials configured in AWS Toolkit for Visual Studio Code. For more information, see [Authentication and access control](https://docs.aws.amazon.com/lambda/latest/dg/foundation-iac-local-development.html#lambda-functions-vscode-authentication-and-access-control).

### Remotely debug Lambda Event Functions

Follow these steps to start a remote debugging session:

1. Open the AWS Explorer in VS Code by selecting the AWS icon in the left sidebar.

1. Expand the Lambda section to see your Event Functions.

1. Open the context menu for the Event Function you want to debug.

1. From the context menu, select **Remotely invoke**.

1. In the invoke window that opens, check the box for **Enable debugging**.

1. Click **Invoke** to start the remote debugging session.

> [!NOTE]
> Lambda Event Functions have a 250MB combined limit for Event Function code and all attached layers. The remote debugging layer adds approximately 40MB to your Event Function's size.

A remote debugging session ends when you:
- Choose **Remove Debug Setup** from the Remote invoke configuration screen.
- Select the disconnect icon in the VS Code debugging controls.
- Select the handler file in the VS Code editor.

> [!NOTE]
> The debug layer is automatically removed after 60 seconds of inactivity following your last invoke.

### Disable remote debugging

There are three ways to disable this feature:
- **Deny Function Updates**: Set `lambda:UpdateFunctionConfiguration` to `deny`.
- **Restrict IoT Permissions**: Deny IoT-related permissions
- **Block Debug Layers**: Deny `lambda:GetLayerVersion` for the following ARNs:
  - `arn:aws:lambda:*:*:layer:LDKLayerX86:*`
  - `arn:aws:lambda:*:*:layer:LDKLayerArm64:*`

  > [!NOTE]
  > Disabling this feature prevents the debugging layer from being added during Event Function configuration updates.

### Additional information

For more information on using Lambda in VS Code, refer to [Developing Lambda functions locally with VS Code](https://docs.aws.amazon.com/lambda/latest/dg/foundation-iac-local-development.html).

For detailed instructions on troubleshooting, advanced use cases, and region availability, see [Remote debugging Lambda functions](https://docs.aws.amazon.com/toolkit-for-vscode/latest/userguide/lambda-remote-debug.html) in the AWS Toolkit for Visual Studio Code User Guide.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/debugging.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/debugging.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Omitted: the second copy of the Note "Remote debugging is supported for both x86\_64 and arm64 architectures." (the source page contains the same Note twice).
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/python-layers.html (retrieved 2026-12-02): the source page has no code, so the AWS CLI command that attaches a layer to an Event Function is shown here, because remote debugging attaches a debug layer to the Event Function through the `UpdateFunctionConfiguration` permission.
- The `{{...}}` values in the commands, code and text are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values; replace them before running the commands or building the code.

## Related

- [monitoring-and-debugging](./README.md)
- [monitoring-application-signals](./monitoring-application-signals.md)
- [lambda-monitoring](./lambda-monitoring.md)
- [services-xray](./services-xray.md)
