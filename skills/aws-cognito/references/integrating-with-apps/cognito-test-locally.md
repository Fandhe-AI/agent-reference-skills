---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-test-locally.html
---

# Testing your application locally with AWS Emulator

## Signature / Usage

AWS Emulator is a local emulator of the AWS APIs that you run on your own machine or in a continuous integration (CI) job. You don't need an AWS account, and your requests go to the emulator instead of AWS. You can create and configure Amazon Cognito user pools, sign users in, and get tokens with the same AWS CLI commands and AWS SDK calls that you use against AWS.

With the emulator, each developer and each CI job can create its own user pool in seconds. Your tests don't share users, app clients, or passwords in a single AWS account, and the user pool never sends a real email or SMS message. This topic covers the two most common local testing tasks: getting tokens to test your API, and testing sign-up, password reset, and multi-factor authentication (MFA) without sending messages.

> [!IMPORTANT]
> AWS Emulator is for building and testing, not for production, and not for security testing. It doesn't evaluate IAM policies and resource-based policies the way AWS does, so don't use it to verify your access controls. It keeps all state in memory, so your user pools, users, and configuration are gone when the emulator stops.

### Before you begin

Before you run the commands in this topic, complete the following prerequisites:
- Start AWS Emulator. The emulator listens on `https://127.0.0.1:9297`, requires SigV4 signing by default, and writes a profile, credentials, and a certificate authority (CA) bundle under `~/.aws/emulator/9297/`. For instructions, see [Getting started with AWS Emulator](https://docs.aws.amazon.com/emulator/latest/userguide/getting-started.html) in the *AWS Emulator User Guide*.
- Point the AWS CLI at the emulator, which sets the `AWS_ENDPOINT_URL` and `AWS_CA_BUNDLE` environment variables that the commands in this topic use. For instructions, see [Pointing your AWS SDK at AWS Emulator](https://docs.aws.amazon.com/emulator/latest/userguide/point-sdk-to-emulator.html) in the *AWS Emulator User Guide*.
- Use AWS CLI version 2. We recommend a recent version, because older versions lack newer Amazon Cognito operations.
- Set the `TEST_PASSWORD` environment variable to a password that meets your user pool's password policy.

To confirm that your requests go to the emulator and not to AWS, run the following AWS CLI command.

```bash
aws sts get-caller-identity
```

The emulator returns account `000000000000`. If you see your own account ID, your requests are going to AWS, and you must set the emulator environment variables before you continue.

Use one AWS Region for all requests to an emulator.

### Get tokens to test your API

To test an API that accepts Amazon Cognito tokens, you need a user pool, an app client, and a way to get tokens. The following sections get an access token for a user and for a machine-to-machine (M2M) client, then show how your API verifies either one.

#### Get tokens for a user

The following commands create a user pool and an app client, create a confirmed user with a permanent password, and sign the user in with the `USER_PASSWORD_AUTH` flow. Each command captures an ID into a shell variable, so you don't paste values between commands. The commands read the password from the `TEST_PASSWORD` environment variable.

```bash
POOL_ID=$(aws cognito-idp create-user-pool \
  --pool-name test-pool \
  --query UserPool.Id --output text)

CLIENT_ID=$(aws cognito-idp create-user-pool-client \
  --user-pool-id "$POOL_ID" \
  --client-name test-client \
  --explicit-auth-flows ALLOW_USER_PASSWORD_AUTH ALLOW_REFRESH_TOKEN_AUTH \
  --query UserPoolClient.ClientId --output text)

aws cognito-idp admin-create-user \
  --user-pool-id "$POOL_ID" \
  --username alejandro_rosalez@example.com \
  --user-attributes Name=email,Value=alejandro_rosalez@example.com Name=email_verified,Value=true \
  --message-action SUPPRESS

aws cognito-idp admin-set-user-password \
  --user-pool-id "$POOL_ID" \
  --username alejandro_rosalez@example.com \
  --password "$TEST_PASSWORD" \
  --permanent

ACCESS_TOKEN=$(aws cognito-idp initiate-auth \
  --client-id "$CLIENT_ID" \
  --auth-flow USER_PASSWORD_AUTH \
  --auth-parameters USERNAME=alejandro_rosalez@example.com,PASSWORD="$TEST_PASSWORD" \
  --query AuthenticationResult.AccessToken --output text)
```

The `--message-action SUPPRESS` option creates the user without an invitation message, `email_verified=true` marks the email address as verified, and `admin-set-user-password --permanent` confirms the user, so Amazon Cognito sends no message and no code is needed. The response from `initiate-auth` also includes `AuthenticationResult.IdToken` and `AuthenticationResult.RefreshToken`.

> [!NOTE]
> You only need `ALLOW_USER_PASSWORD_AUTH` on the app client that you test with. For the other authentication flows and how to enable them, see [Authentication flows](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-authentication-flow-methods.html).

#### Get tokens for machine-to-machine (M2M) access

For M2M access, a confidential app client requests an access token with the `client_credentials` grant and a custom scope. The following commands create a resource server with a scope, a user pool domain, and an app client with a secret, and capture the client ID and secret. The domain prefix can contain only lowercase letters, numbers, and hyphens.

```bash
aws cognito-idp create-resource-server \
  --user-pool-id "$POOL_ID" \
  --identifier my-api \
  --name "My API" \
  --scopes ScopeName=read,ScopeDescription="Read access"

aws cognito-idp create-user-pool-domain \
  --user-pool-id "$POOL_ID" \
  --domain my-test-domain

read -r M2M_CLIENT_ID M2M_CLIENT_SECRET <<< "$(aws cognito-idp create-user-pool-client \
  --user-pool-id "$POOL_ID" \
  --client-name test-m2m-client \
  --generate-secret \
  --allowed-o-auth-flows client_credentials \
  --allowed-o-auth-scopes my-api/read \
  --allowed-o-auth-flows-user-pool-client \
  --query "UserPoolClient.[ClientId,ClientSecret]" --output text)"
```

Read the token endpoint from the pool's discovery document instead of building an AWS host name. The discovery document is at `$AWS_ENDPOINT_URL/$POOL_ID/.well-known/openid-configuration`.

```bash
TOKEN_ENDPOINT=$(curl -s --cacert "$AWS_CA_BUNDLE" \
  "$AWS_ENDPOINT_URL/$POOL_ID/.well-known/openid-configuration" \
  | jq -r .token_endpoint)

curl -s --cacert "$AWS_CA_BUNDLE" \
  -u "$M2M_CLIENT_ID:$M2M_CLIENT_SECRET" \
  -d 'grant_type=client_credentials&scope=my-api/read' \
  "$TOKEN_ENDPOINT"
```

The response contains an access token in the `access_token` field. For more information about resource servers and custom scopes, see [Scopes, M2M, and resource servers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-define-resource-servers.html).

#### Verify tokens in your API

Configure your token verifier with two settings for each environment: the JSON Web Key Set (JWKS) URL and the expected issuer. Locally, set the JWKS URL to `$AWS_ENDPOINT_URL/$POOL_ID/.well-known/jwks.json`, and set the expected issuer to the `iss` claim in a token that the emulator issued. The emulator signs tokens with RS256.

Don't derive the JWKS URL from the issuer, and don't hard-code either value: the issuer in emulator tokens can point to AWS instead of to the emulator, and it has changed between emulator releases. With those two settings, your API's other checks (signature, expiry, `client_id` or `aud`, `token_use`, and scope) run the same way locally as on AWS. For the checks your API performs on a token, see [Verifying JSON web tokens](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-using-tokens-verifying-a-jwt.html).

### Test sign-up, password reset, and MFA without sending messages

The emulator never delivers a real email or SMS message, and it has no fixed test code. The following approaches let you test sign-up, password reset, and MFA flows, from the simplest to the most complete.

#### Skip the code when it isn't what you're testing

Users that you create as described earlier in this topic are already confirmed and have a verified email address, so Amazon Cognito sends no message. To test your sign-up path without a code, sign the user up, then confirm the user as an administrator:

```bash
aws cognito-idp sign-up \
  --client-id "$CLIENT_ID" \
  --username mary_major@example.org \
  --password "$TEST_PASSWORD" \
  --user-attributes Name=email,Value=mary_major@example.org

aws cognito-idp admin-confirm-sign-up \
  --user-pool-id "$POOL_ID" \
  --username mary_major@example.org
```

The `admin-confirm-sign-up` command confirms the user but doesn't verify the email address. To mark it verified, run:

```bash
aws cognito-idp admin-update-user-attributes \
  --user-pool-id "$POOL_ID" \
  --username mary_major@example.org \
  --user-attributes Name=email_verified,Value=true
```

For instructions on creating and confirming users, see [Creating user accounts as administrator](https://docs.aws.amazon.com/cognito/latest/developerguide/how-to-create-user-accounts.html) and [Signing up and confirming user accounts](https://docs.aws.amazon.com/cognito/latest/developerguide/signing-up-users-in-your-app.html).

#### Test TOTP MFA

Time-based one-time password (TOTP) MFA involves no message, so you can test it end to end. Call `associate-software-token` to get a `SecretCode`. In your test, generate the current six-digit code from that secret with any TOTP library (RFC 6238), then call `verify-software-token` and `set-user-mfa-preference`.

```bash
aws cognito-idp set-user-pool-mfa-config \
  --user-pool-id "$POOL_ID" \
  --software-token-mfa-configuration Enabled=true \
  --mfa-configuration OPTIONAL

SECRET=$(aws cognito-idp associate-software-token \
  --access-token "$ACCESS_TOKEN" \
  --query SecretCode --output text)

# Generate CODE from $SECRET with an RFC 6238 TOTP library.

aws cognito-idp verify-software-token \
  --access-token "$ACCESS_TOKEN" \
  --user-code "$CODE"

aws cognito-idp set-user-mfa-preference \
  --access-token "$ACCESS_TOKEN" \
  --software-token-mfa-settings Enabled=true,PreferredMfa=true
```

To sign in, run the following AWS CLI commands. The first command returns a `SOFTWARE_TOKEN_MFA` challenge, and the second answers it with a new code.

```bash
SESSION=$(aws cognito-idp initiate-auth \
  --client-id "$CLIENT_ID" \
  --auth-flow USER_PASSWORD_AUTH \
  --auth-parameters USERNAME=alejandro_rosalez@example.com,PASSWORD="$TEST_PASSWORD" \
  --query Session --output text)

# Generate a new CODE from $SECRET.

aws cognito-idp respond-to-auth-challenge \
  --client-id "$CLIENT_ID" \
  --challenge-name SOFTWARE_TOKEN_MFA \
  --session "$SESSION" \
  --challenge-responses USERNAME=alejandro_rosalez@example.com,SOFTWARE_TOKEN_MFA_CODE="$CODE"
```

The response contains an `AuthenticationResult` with the user's tokens. Like AWS, the emulator refuses a code that was already used, with `ExpiredCodeException`. TOTP codes change every 30 seconds, so wait for a new code before each sign-in. For more information about TOTP MFA, see [TOTP software token MFA](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-mfa-totp.html).

#### Test the code-entry step with a custom sender trigger

To test the code-entry step itself (`ConfirmSignUp`, `ConfirmForgotPassword`, email and SMS MFA, and `EMAIL_OTP` sign-in), configure a custom email sender (or custom SMS sender) Lambda trigger with an AWS KMS key in the emulator. Amazon Cognito passes the encrypted code to your function, as on AWS, and your test reads the code from the function.

**To test the code-entry step with a custom sender trigger**

1. Create an AWS KMS key in the emulator.

   ```bash
   KEY_ARN=$(aws kms create-key --query KeyMetadata.Arn --output text)
   ```

1. Deploy your sender function to the emulator's Lambda with an execution role. The emulator checks the role's identity-based policies, so grant the role the permissions that the function uses, for example `sqs:SendMessage` on the queue that your test reads.

1. Let Amazon Cognito invoke the function. As on AWS, the trigger function needs a resource policy that lets Amazon Cognito invoke it. Without it, the call fails with `UnexpectedLambdaException`.

   ```bash
   aws lambda add-permission \
     --function-name my-email-sender \
     --statement-id cognito \
     --action lambda:InvokeFunction \
     --principal cognito-idp.amazonaws.com
   ```

1. Attach the trigger to the user pool.

   ```bash
   aws cognito-idp update-user-pool \
     --user-pool-id "$POOL_ID" \
     --auto-verified-attributes email \
     --lambda-config "CustomEmailSender={LambdaVersion=V1_0,LambdaArn=$FUNCTION_ARN},KMSKeyID=$KEY_ARN"
   ```

   > [!IMPORTANT]
   > An `update-user-pool` request resets user pool settings that you don't include to their default values. For example, if you don't include `--mfa-configuration`, MFA turns off. Include your existing settings in the request along with the `--lambda-config` option.

   You configure a custom SMS sender the same way, with `CustomSMSSender=` in `--lambda-config`.

1. Start a flow that sends a code, such as sign-up or forgot-password. Your function receives the encrypted code in `request.code`. Your test decrypts it with the AWS Encryption SDK and the AWS KMS key, then calls `confirm-sign-up` or `confirm-forgot-password` with it. When the confirmation succeeds, the user is confirmed (for sign-up) or can sign in with the new password (for password reset).

For the function code and how to decrypt the code, see [Custom email sender Lambda trigger](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-custom-email-sender.html).

### Test these features against a user pool in your AWS account

Some Amazon Cognito features depend on AWS-side systems or on browser sign-in pages, so test them against a development user pool in your AWS account instead. For current emulator coverage, see the fidelity scores published with each release on the [AWS Emulator releases page](https://github.com/aws/aws-emulator/releases) on GitHub and [Fidelity in AWS Emulator](https://docs.aws.amazon.com/emulator/latest/userguide/fidelity.html). These features include the following:
- Federated sign-in with SAML, OIDC, and social identity providers. To test it from your machine, use a development user pool in your AWS account with an `http://localhost` callback URL. For more information, see [Allowed callback URLs](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html#app-client-terms-callback-urls).
- IAM permissions and resource-based policies. You can't fully verify them with the emulator, because it doesn't evaluate them the way AWS does.
- Threat protection risk decisions, such as adaptive authentication and compromised credentials.
- Real email and SMS delivery, sending quotas, and multi-Region replication.

### Related resources
- [What is AWS Emulator?](https://docs.aws.amazon.com/emulator/latest/userguide/what-is-service.html)
- [Getting started with AWS Emulator](https://docs.aws.amazon.com/emulator/latest/userguide/getting-started.html)
- [Fidelity in AWS Emulator](https://docs.aws.amazon.com/emulator/latest/userguide/fidelity.html)

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-test-locally.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-test-locally.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-14)
- Mechanical change: heading levels are shifted under the template sections; callouts are written as GitHub alerts; list markers `+` are written as `-`; the wording is unchanged.
- Distinction: for locally deploying and testing AWS CDK applications with AWS Emulator, see the `aws-cdk` skill; this page covers testing against Amazon Cognito user pools.

## Related

- [README](./README.md)
- [Integrating Amazon Cognito authentication and authorization with web and mobile apps](./cognito-integrate-apps.md)
- [How authentication works with Amazon Cognito](./cognito-how-to-authenticate.md)
- [Verifying JSON web tokens](../user-pool-tokens/amazon-cognito-user-pools-using-tokens-verifying-a-jwt.md)
- [TOTP software token MFA](../protecting-user-pools/user-pool-settings-mfa-totp.md)
- [Custom email sender Lambda trigger](../customizing-user-pools/user-pool-lambda-custom-email-sender.md)
