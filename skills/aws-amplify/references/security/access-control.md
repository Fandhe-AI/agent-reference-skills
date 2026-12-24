---
source: https://docs.aws.amazon.com/amplify/latest/userguide/access-control.html
---

# Access control

## Signature / Usage

> [!NOTE]
> **Welcome to the new AWS Amplify**  
> Amplify now puts hosting, a Postgres database, and sign-in in one AWS account. Deploy from your terminal or from Git, check every change in a preview first, and roll back in one step if something breaks.  
> Looking for Amplify Hosting? See the [Amplify Hosting User Guide](https://docs.aws.amazon.com/amplify/hosting/userguide/welcome.html).

Access control decides who can open the deployments of an environment. When you turn it on, Amplify sends visitors who are not signed in to your identity provider. Only people that the provider admits can see the site.

Access control replaces the shared branch password of classic Amplify Hosting. Visitors sign in with their own identity from AWS IAM Identity Center or an OpenID Connect (OIDC) provider. Amplify has no sign-up form and no user list for access control.

You manage access control with the `aws amplifygen3 access-control` command. You can also use the alias `aws amplifygen3 ac`. Access control has two levels.
- The app has one identity provider. It sets how visitors sign in. It applies to every environment.
- Each environment has its own switch, scope, and access rule. These set what the sign-in protects.

There is no app-wide switch. You turn access control on or off for each environment.

> [!WARNING]
> The `access-control disable` command does not ask for confirmation. It makes every deployment in the environment public. Confirm that you want this before you run the command.

### What access control does not cover

Access control protects the website of your app. It does not protect the app’s backend.

The backend answers any request that carries your publishable key at `AMPLIFY_BACKEND_URL`, in every environment. That URL is on its own host. Access control never covers it. Do not use access control to keep backend data private. Grants and row level security (RLS) policies decide what a request can read and change. For more information, see [Secure your data](https://docs.aws.amazon.com/amplify/latest/userguide/backend-rls.html).

Access control is also separate from the sign-in of your app’s own users. For more information, see [Authentication](https://docs.aws.amazon.com/amplify/latest/userguide/backend-auth.html). An app can use both. Signing in at the gate does not sign the visitor in to the backend.

### Choose an identity source

Each app has exactly one identity provider. You set it once, and every environment with access control uses it. You can choose one of two types.

| Type | Description | 
| --- | --- | 
|  `team`  | AWS IAM Identity Center. This is the default type. It needs no client secret and no callback URL. It admits any authenticated user. It does not support access rules that use claims. | 
|  `oidc`  | Your own OpenID Connect provider, such as Amazon Cognito, Okta, Auth0, Microsoft Entra ID, or Clerk. You supply an issuer URL, a client ID, and a client secret. | 

You must set the identity provider before you can turn on access control for an environment. The `enable` command does not set up a provider.

#### Use IAM Identity Center

The following command sets IAM Identity Center as the provider. It uses the Identity Center instance of your account. If your account has no instance, the command fails. Set up Identity Center first, or use an OIDC provider.

```bash
aws amplifygen3 access-control edit --type team
```

> [!IMPORTANT]
> **Key requirement for IAM Identity Center**  
> The IAM Identity Center instance must use an AWS owned key to encrypt data at rest. You can’t use access control with an instance that uses a customer managed key from AWS Key Management Service (AWS KMS).  
> When you create the instance in the IAM Identity Center console, choose **Single-Region**. The **Multi-Region** option creates a customer managed key. To check the key of an existing instance, open the IAM Identity Center console and choose **Settings**.  
> If you change the instance to a customer managed key while access control is on, visitors can’t sign in. For the errors and how to fix them, see [Troubleshoot IAM Identity Center key errors](https://docs.aws.amazon.com/amplify/latest/userguide/access-control.html#access-control-key-errors).

#### Use an OIDC provider

Before you start, get these values from your provider.
- The issuer URL, for example `https://login.example.com`.
- The client ID.
- The client secret.

Add the following callback URL to the allowed callback URLs (or the equivalent setting) of your provider client. The URL is the same for every app and environment.

```text
https://auth.amplify.app/callback
```

The following command sets the provider. The `--client-secret` flag prompts you for the secret and hides what you type, so the secret never appears on the command line or in your shell history. Amplify stores the secret in AWS Secrets Manager.

```bash
aws amplifygen3 access-control edit \
  --type oidc \
  --issuer https://login.example.com \
  --client-id 0oaabc123 \
  --client-secret
```

An `oidc` provider needs `--issuer`, `--client-id`, and either `--client-secret` or `--client-secret-arn`. Use `--client-secret-arn` to read the secret from a Secrets Manager secret that you manage. The CLI reads the secret value once, so run the command again after you rotate the secret. The identity provider must answer a request to its `.well-known/openid-configuration` address within 3 seconds. The issuer endpoints must be public HTTPS addresses.

Most providers work with the default settings. Use the following options only when your provider needs different settings.

| Option | Default | Use it when | 
| --- | --- | --- | 
|  `--token-type <id\|access>`  |  `id`  | Your provider puts claims in the access token, not the ID token. | 
|  `--authorization-endpoint <url>`  | Found by discovery | The authorization endpoint in the provider’s discovery document is wrong. | 
|  `--token-endpoint <url>`  | Found by discovery | The token endpoint in the provider’s discovery document is wrong. | 
|  `--grant-type <code\|code-with-pkce>`  |  `code-with-pkce`  | Your provider does not support PKCE. | 
|  `--refresh-token-strategy <offline-access-scope\|no-scope>`  |  `no-scope`  | Your provider issues refresh tokens only for the `offline_access` scope. With the default, visitors sign in again each time their token expires. | 
|  `--authorize-request-param <key=value>`  | None | You must add a query parameter to the authorization request, for example `prompt=select_account`. You can repeat the option. | 
|  `--token-request-param <key=value>`  | None | You must add a form parameter to the token request. You can repeat the option. | 
|  `--token-validation <aud>`  | None | You want to check the `aud` value of the token. You can repeat the option up to 10 times. | 

#### Replace or remove the identity provider

To replace an OIDC provider, run the `edit` command again with the new values. You must supply the client secret each time. The old provider keeps serving visitors until the new one is active. Add `--watch --timeout 10m` to wait for the change. If the change fails, the status is `ROLLED_BACK` and the old provider keeps serving.

Amplify does not replace an existing provider in place with an IAM Identity Center provider. To move to Identity Center, or to change the Identity Center provider, do these steps.

1. Note the scope of each environment. Run `aws amplifygen3 access-control get --env <environment>` for each one. Disabling access control clears the scope, rule, and conditions.

1. Confirm that you accept the loss of protection. Each environment is public until you turn access control on again.

1. Disable access control on each environment, and wait until `aws amplifygen3 access-control list` shows none enabled.

1. Remove the provider with `aws amplifygen3 access-control edit --clear`.

1. Set the new provider with `aws amplifygen3 access-control edit --type team`.

1. Turn access control on again for each environment.

The `--clear` command fails if any environment still has access control on. Disabling does not clear the provider by itself.

### Turn access control on or off for an environment

To turn on access control, run the `enable` command with the environment name. The following command requires sign-in for every deployment in the `preview` environment.

```bash
aws amplifygen3 access-control enable --env preview
```

The command waits about 3 seconds for the result. To wait until the environment is ready, add `--watch`. In an agent or CI session, `--watch` stops after 60 seconds unless you also set `--timeout`. Repeat `--env` to change more than one environment.

```bash
aws amplifygen3 access-control enable --env preview --env staging --watch --timeout 10m
```

Each environment finishes on its own. A failure in one environment does not stop the others. The command exits with code `0` when every environment is done. It exits with `10` when none failed and at least one is still turning on. This is not a failure. Check the state with `aws amplifygen3 access-control get --env <environment>` until the status is `ENABLED`. Do not run `enable` again to wait, because the command is refused while the environment is turning on.

The `enable` command fails if the environment already has access control on. In that case, use `edit` with `--env`.

To turn access control off, run the `disable` command.

> [!WARNING]
> The `disable` command runs at once and does not ask for confirmation. Every deployment in the environment becomes public. The command clears the scope, rule, and conditions of the environment, so you must set them again when you turn access control on. The app’s identity provider stays in place.

```bash
aws amplifygen3 access-control disable --env preview
```

By default, the removal finishes in the background. Add `--watch --timeout 10m` to wait until the environment reaches the `DISABLED` state. If the environment has no access control, the command succeeds.

### Choose which deployments require sign-in

The `--scope` option sets which deployments of an environment require sign-in. The default is `all`.

| Scope | What requires sign-in | Use it for | 
| --- | --- | --- | 
|  `all`  | Every deployment, including the active deployment. | Private internal apps and preview environments. | 
|  `non-active`  | Only the non-active deployment URLs. The active deployment stays public. | A production environment that serves the public and keeps old deployment URLs private. | 

The following command keeps the active deployment of `production` public.

```bash
aws amplifygen3 access-control enable --env production --scope non-active
```

To change the scope of an environment that already has access control on, use `edit` with `--env`. The following commands lock down production during an incident, and then restore the normal scope.

```bash
aws amplifygen3 access-control edit --env production --scope all
aws amplifygen3 access-control edit --env production --scope non-active
```

A gated deployment has no password, path exemption, or bypass token. Every request is sent to sign-in, including requests to your API routes and requests that have an `Authorization` header. A CI job or an end-to-end test cannot reach a gated URL. Run such tests against a deployment that the scope leaves public, or against an environment without access control.

An old deployment URL keeps serving its deployment until the deployment expires. The `non-active` scope keeps these URLs private.

### Limit access with rules

An access rule decides which signed-in users can open a gated deployment. Set it with `--rule` when you turn access control on, or change it later with `edit --env`.

| Rule | Description | 
| --- | --- | 
|  `any-authenticated-user`  | Anyone who signs in can open the site. This is the default. | 
|  `user-claims`  | Only users whose token has a claim that matches a condition can open the site. You must also set `--rule-conditions`. | 

The `user-claims` rule needs an `oidc` provider. With the `team` provider, the command fails with the error `USER_CLAIMS rules are not supported with IDC identity providers. Only ANY_AUTHENTICATED_USER is supported.` If you set a condition on a standard OIDC claim that the provider does not list in `claims_supported` in its discovery document, the command also fails.

A condition has three fields. All three are required.

| Field | Description | 
| --- | --- | 
|  `key`  | The name of the claim. | 
|  `operator`  | One of `equals`, `contains`, `begins-with`, or `ends-with`. The `equals` operator is case-sensitive. | 
|  `value`  | The text to match. The text is literal. The `*` character is not a wildcard. | 

A rule takes 1 to 25 conditions. A user is admitted when the user matches any one of them. Conditions are combined with OR, not AND, so each new condition widens access.

The following command admits users whose `email` claim ends with `@example.com`.

```bash
aws amplifygen3 access-control enable --env staging \
  --rule user-claims \
  --rule-conditions '[{"key":"email","operator":"ends-with","value":"@example.com"}]'
```

To admit an email domain, use `ends-with` with the value `@domain`. Do not use `contains`. The value `@example.com` with `contains` also matches `attacker@example.com.evil.net`.

Each update replaces the whole list of conditions. To add or remove a condition, pass the complete list that you want. The following command admits an email domain and one extra address.

```bash
aws amplifygen3 access-control edit --env staging \
  --rule user-claims \
  --rule-conditions '[{"key":"email","operator":"ends-with","value":"@example.com"},{"key":"email","operator":"equals","value":"contractor@example.net"}]'
```

### View and verify access control

The following command shows the identity provider and every environment that has access control on, with the scope, rule, and status of each. It never shows the client secret.

```bash
aws amplifygen3 access-control get
```

The following command shows the scope, rule, rule conditions, status, and times for one environment. It fails if the environment never had access control. You can pass the conditions that it prints back to `edit` or `enable`.

```bash
aws amplifygen3 access-control get --env preview
```

The following command lists the environments that have access control. Read the `STATUS` column. An environment that you turned off shows `DISABLED` until Amplify cleans up its record.

```bash
aws amplifygen3 access-control list
```

After `enable` prints a success line, a content delivery network (CDN) can serve a page that it cached before, without sign-in, for a short time. In a test, this took about 30 seconds. To confirm that anonymous access is denied, request the site without credentials and look for a `302` response that points to sign-in.

```bash
curl -sI https://<environment-host>/
```

Pages behind access control are not cached. Amplify sends each allowed response with `Cache-Control: private, no-store`.

### Troubleshoot IAM Identity Center key errors

The following table lists errors that you might see when IAM Identity Center is your identity provider and its instance uses a customer managed key.

| What you see | What to do | 
| --- | --- | 
|  `Access control does not support an IAM Identity Center instance that uses a customer managed KMS key` from `aws amplifygen3 access-control edit --type team`  | Your instance uses a customer managed key from AWS Key Management Service (AWS KMS). Change the instance to use an AWS owned key, and then run the command again. To change the key, run `aws sso-admin update-instance --instance-arn <arn> --encryption-configuration KeyType=AWS_OWNED_KMS_KEY`. The change applies to every application that uses the instance. For more information, see [Use IAM Identity Center](https://docs.aws.amazon.com/amplify/latest/userguide/access-control.html#access-control-identity-team). | 
| A `403` page that says `Sign-in failed. This app’s IAM Identity Center instance uses a customer managed KMS key`  | The instance changed to a customer managed key after you turned on access control. Visitors can’t sign in until you change the instance back to an AWS owned key with the same `aws sso-admin update-instance` command. | 

### Limits

A site with access control supports up to 200 transactions per second (TPS) of authorization checks. Amplify caches the decision for a signed-in visitor for up to 5 seconds, so the limit counts new checks and not page requests. Above this rate, a request that needs a new check can fail with HTTP 500. Plan for this limit before you turn on access control for a production environment, and in particular before you lock down production, when all page traffic goes through the gate.

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/access-control.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/access-control.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; the bare `Warning` / `Note` title line of a callout is replaced by the alert type; links, including in-page links, are written as absolute URLs of the official pages; the wording is unchanged.

## Related

- [README](./README.md)
- [Security in Amplify](./security.md)
- [Secure your data](../amplify-backend/backend-rls.md)
- [Auth](../amplify-backend/backend-auth.md)
