---
source: https://docs.grok.com/build/agents-window/customizing/aws-bedrock
---

# AWS Bedrock

Route AI requests through your AWS Bedrock account instead of Grok Build's model providers, using existing AWS credits and keeping requests within your AWS infrastructure.

## Signature / Usage

Step 1: create an IAM role with this trust policy:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": {
        "AWS": "arn:aws:iam::289469326074:role/roleAssumer"
      },
      "Action": "sts:AssumeRole",
      "Condition": {
        "StringEquals": {
          "sts:ExternalId": "<your-external-id>"
        }
      }
    }
  ]
}
```

Step 2: attach a policy granting access to the Bedrock models:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "bedrock:InvokeModel",
        "bedrock:InvokeModelWithResponseStream"
      ],
      "Resource": [
        "arn:aws:bedrock:*::foundation-model/anthropic.*",
        "arn:aws:bedrock:*:*:inference-profile/us.anthropic.*",
        "arn:aws:bedrock:*:*:inference-profile/eu.anthropic.*",
        "arn:aws:bedrock:*:*:inference-profile/apac.anthropic.*",
        "arn:aws:bedrock:*:*:inference-profile/ca.anthropic.*"
      ]
    }
  ]
}
```

## Options / Props

### Dashboard settings (Bedrock IAM Role section)

| Setting | Description |
| --- | --- |
| **AWS IAM Role ARN** | Your IAM role ARN (e.g., `arn:aws:iam::123456789012:role/CursorBedrockRole`) |
| **AWS Region** | The AWS region where Bedrock is enabled (e.g., `us-east-1`) |
| **Test Model ID** | A model to test connectivity |

## Notes

- Replace `<your-external-id>` with the External ID shown in the Grok Dashboard (https://grok.com/dashboard). It is generated after you first validate your Bedrock configuration and prevents the confused deputy problem.
- The inference-profile entries need your account ID in the ARN (`:*:`); the foundation-model entry does not (`::`). Invoking a profile checks both. Narrow the wildcards to the models and regions you want.
- Step 3: enable models in the AWS Bedrock console (**Model access** > **Manage model access** > select models > **Save changes**). In newer AWS console versions the page was replaced by the **Model catalog**; open the model there and invoke it once (for example via **Open in Playground**) using an account with AWS Marketplace permissions.
- Step 4: IAM role configuration is only available through the Grok Dashboard (**Settings** > **Bedrock IAM Role**), not in the IDE settings. Click **Validate & Save**. On enterprise plans, admins control which settings are visible to team members.
- Step 5: validating the IAM role does not change routing by itself. Each user must turn on the **AWS Bedrock** toggle in **Grok Build Settings > Models** (off by default for every user). Bedrock models then appear in the model picker under raw Bedrock IDs (for example `us.anthropic.claude-sonnet-5`; non-US regions use `eu.`, `apac.`, or `ca.`). Standard model names and Auto continue to route through Grok Build's providers. A model not available as a Bedrock ID can fail with a "not supported by bedrock" error.
- Alternative: enter an AWS Access Key ID and Secret Access Key in **Grok Build Settings > Models**; simpler but less secure than IAM roles.
- Troubleshooting: for access denied, verify the role ARN, that the trust policy includes `arn:aws:iam::289469326074:role/roleAssumer`, that the External ID matches, and that the test model is enabled. For model not found, enable the model, verify the model ID format matches your region, and check the policy includes both the inference-profile ARN (`arn:aws:bedrock:<region>:<account>:inference-profile/<profile-id>`) and the foundation-model ARN (`arn:aws:bedrock:<region>::foundation-model/<model-id>`). For region errors, confirm Bedrock and the model are enabled in that region. If requests still route through Grok Build, make sure the toggle is on, select an explicit Bedrock model ID, and restart Grok Build.
- Usage reporting: Bedrock-routed requests still appear in the dashboard usage page and the Admin API. The `kind` field is set to the User API Key category (bring-your-own-key usage); model cost is near zero since inference is billed to your AWS account. On plans with the Grok Build Token Rate, the rate still applies and appears in `cursorTokenFee` (omitted on other plans). `chargedCents` holds the total charged by Grok Build (model cost plus token rate); sum it across events to reconcile with `/teams/spend` totals. AWS inference cost is not surfaced in Grok Build.
- The source text still contains Cursor names (`CursorBedrockRole`, `cursorTokenFee`).
- Distinct from Claude Code, OpenAI Codex, and OpenCode Bedrock configuration; this page describes Grok Build only.
- Source: https://docs.grok.com/build/agents-window/customizing/aws-bedrock (retrieved 2026-12-07)

## Related

- [Models and pricing](https://docs.grok.com/build/agents-window/models-and-pricing)
- [Grok Build Router](./grok-build-router.md)
