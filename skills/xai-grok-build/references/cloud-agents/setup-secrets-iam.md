---
source: https://docs.grok.com/build/agents-window/cloud-agent/setup
---

# Environment variables, secrets, and AWS IAM roles

Cloud agents often need environment variables and secrets such as API keys and database credentials to run and test code. Secrets added in the dashboard are exposed to the cloud agent as environment variables.

## Signature / Usage

Trust policy for assuming a customer-provided IAM role (replace `cursor-xxx-yyy-zzz` with the external ID generated for your team):

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "AllowCursorAssume",
      "Effect": "Allow",
      "Principal": {
        "AWS": "arn:aws:iam::289469326074:role/roleAssumer"
      },
      "Action": "sts:AssumeRole",
      "Condition": {
        "StringEquals": {
          "sts:ExternalId": "cursor-xxx-yyy-zzz"
        }
      }
    }
  ]
}
```

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/setup#using-aws-iam-roles (retrieved 2026-12-07)
- Recommended: use the secrets tab at https://grok.com/dashboard/cloud-agents. For secret types see [security-network.md](./security-network.md). To grant cloud-role access without long-lived keys, see [identity-oidc.md](./identity-oidc.md).

### Environment-scoped secrets

Use when a credential should only be available to agents that use one environment (multi-repo environments, staging credentials, repository groups with different access needs). They apply to every repo in that environment, are not available to other environments, and never reach Self-Hosted Machines.

### Sign-in credentials and 2FA

If your app requires login, add the same credentials you use locally as secrets. For TOTP-based 2FA, add the TOTP secret (shared or root secret) as a secret too. The agent can generate the current 6-digit code with `oathtool --totp -b "$TOTP_SECRET"`.

### Monorepos with multiple `.env` files

- Add values from all `.env.local` files to the same Secrets tab
- Use unique variable names when keys overlap, such as `NEXTJS_*` and `CONVEX_*`
- Reference those variables from each app as needed

If you include `.env.local` files while taking a snapshot, they can be saved and available to cloud agents. The Secrets tab remains the recommended approach.

### Using AWS IAM roles

1. **Create the IAM role** in your AWS account and note its ARN (e.g. `arn:aws:iam::123456789012:role/acmeRole`).
2. **Configure the IAM role secret**: at https://grok.com/dashboard/cloud-agents/secrets add a user or team secret named `CURSOR_AWS_ASSUME_IAM_ROLE_ARN` set to the ARN.
3. **Generate an external ID**: a team admin does this from the **Advanced** section of team settings (https://grok.com/dashboard/workspace-settings?section=external-id). If no external ID is displayed, enter a placeholder value in the "AWS IAM Role ARN" field, click "Validate & Save", and reload the page. This generates an external ID for your team (e.g. `cursor-xxx-yyy-zzz`).
4. **Configure the IAM role trust policy** as shown above.

When configured, Grok Build sets these environment variables so AWS tooling uses the `cursor-cloud-agent` profile:

- `AWS_CONFIG_FILE` points to a managed AWS config file
- `AWS_PROFILE` is set to `cursor-cloud-agent`
- `AWS_SDK_LOAD_CONFIG` is set to `1`

The AWS CLI and SDKs using the default credential chain pick up this profile automatically; you don't need to export `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, or `AWS_SESSION_TOKEN`. Grok Build assumes the role with STS credentials that expire after 1 hour; when the agent wakes, it refreshes credentials that are missing, invalid, or within 15 minutes of expiration. To federate with `AssumeRoleWithWebIdentity`, GCP, Azure, or another OIDC verifier, mint OIDC tokens from the agent VM instead.

## Related

- [setup.md](./setup.md)
- [identity-oidc.md](./identity-oidc.md)
- [security-network.md](./security-network.md)
