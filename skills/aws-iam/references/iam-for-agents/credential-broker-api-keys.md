---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/credential-broker-api-keys.html
---

# Use an API key with Credential Broker

## Signature / Usage

> [!NOTE]
> This is prerelease documentation for a service in preview release. It is subject to change.

Use an API key provider when the external service accepts only a static API key and does not support OAuth. Your workload calls `GetApiKey` with its own AWS IAM credentials, and an IAM policy controls which workloads can retrieve the key. Credential Broker holds the key centrally instead of leaving it in your workload's configuration.

A credential provider holds one type of credential, either OAuth or an API key, and its type is fixed when you create the provider. An API key provider holds one API key.

### Key characteristics

An API key provider has the following characteristics:
- The external service accepts a static API key rather than OAuth
- There is no end user, no consent prompt, and no token exchange
- The provider holds one API key, and its type is fixed when you create it
- Your workload retrieves the key with `GetApiKey` using its own AWS IAM credentials

### Example scenario

An application that runs on Lambda calls an external service that authenticates with a static API key. There is no end user; the application calls the service as itself.

1. **Priya (identity admin)** creates a credential provider pool and an API key provider that holds the key for the external service, and grants the application's role permission to call the broker.

1. **Diego (application developer)** calls the broker from the application with the provider ARN. He stores no API key in the application's configuration. Credential Broker returns the API key, which the application uses to call the external service.

### How it works

At runtime, your workload retrieves the API key in a single call.

**To retrieve an API key**

1. Call `GetApiKey` with the provider ARN. The response returns the API key.

1. Use the API key to call the external service.

The following example retrieves an API key with the AWS CLI.

Adapted (not in the official docs): the CLI service name, option names, and input structure are corrected to match the AWS CLI / API model (`credentialbroker` for runtime operations, `credentialbroker-control` for management operations; see ../api/credentialbroker/operations-1.md and ../api/credentialbroker-control/operations-1.md).

```bash
aws credentialbroker get-api-key \
  --region us-east-1 \
  --credential-provider-arn <providerArn>
```

### Set up

To set up an API key provider, create a credential provider in your credential provider pool and enter the API key.

**To create an API key provider**

1. In the credential provider pool, create a credential provider.

1. For **Credential type**, choose **API key**.

1. For **API key source**, choose **Enter a new API key**, and then enter the API key value. Credential Broker stores the key in a managed AWS Secrets Manager secret.

(Optional) For **API key source**, you can instead choose an existing AWS Secrets Manager secret that contains your API key. When you do, you control that secret's encryption, rotation, tags, and other settings.

For a worked example that configures a credential provider and retrieves a credential, see [Getting started: Set up your first credential provider](https://docs.aws.amazon.com/IAM/latest/UserGuide/credential-broker-setup.html).

### Permissions

The caller needs the `credentialbroker:GetApiKey` action on the API key provider's ARN. For an example policy for this flow, see [Control access to AWS IAM Credential Broker](https://docs.aws.amazon.com/IAM/latest/UserGuide/credential-broker-permissions.html).

## Notes

- Corrected from the official docs: the source page's commands use the service name `credential-broker`, options `--pool-id` / `--provider-id` / `--grant-type` / `--provider-config-input` / `--kms-key-arn`, and omit the required `grantType` of `GetOAuthToken`; the AWS CLI / API model uses `credentialbroker` and `credentialbroker-control`, `--credential-provider-pool-identifier`, `--credential-provider-identifier`, `--provider-configuration-input` (`oauthConfiguration.allowedGrantTypes` and `vendorConfigurationInput`), `--encryption-configuration` (`customerManaged.kmsKeyIdentifier`), and a required `--grant-type` on `get-o-auth-token`.
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/credential-broker-api-keys.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/credential-broker-api-keys.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)

## Related

- [iam-for-agents](./README.md)
- [Obtain a token for your application with the client credentials grant](./credential-broker-m2m.md)
- [Obtain a token on behalf of a user with the authorization code grant](./credential-broker-3lo.md)
