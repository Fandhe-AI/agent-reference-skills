---
source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sign-in.html
---

# Login for AWS local development using console credentials

## Signature / Usage

You can use your existing AWS Management Console sign-in credentials for programmatic access to AWS services. After a browser-based authentication flow, AWS generates temporary credentials that work across local development tools like the AWS CLI, AWS Tools for PowerShell and AWS SDKs. This feature simplifies the process of configuring and managing AWS CLI credentials, especially if you prefer interactive authentication over managing long-term access keys.

With this process, you can authenticate using root credentials created during initial account set up, an IAM user, or a federated identity from your identity provider, and the AWS CLI automatically manages the temporary credentials for you. This approach enhances security by eliminating the need to store long-term credentials locally.

When you run the `aws login` command, you can select from your active console sessions, or sign in through the browser-based authentication flow and this will automatically generate temporary credentials. The CLI will automatically refresh these credentials for up to 12 hours.

Once configured, your session can be used in the AWS CLI and other AWS SDKs and Tools.

### Prerequisites
- Install the AWS CLI. For more information, see [Installing or updating to the latest version of the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html). A minimum version of 2.32.0 is required to use the `aws login` command.
- Access to sign into the AWS Management Console as a root user, IAM user, or through federation with IAM. If you use IAM Identity Center, go to [Configuring IAM Identity Center authentication with the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso.html) instead.
- Ensure the IAM identity has the appropriate permissions. Attach the [SignInLocalDevelopmentAccess](https://docs.aws.amazon.com/signin/latest/userguide/security-iam-awsmanpol.html) managed policy to your IAM user, role, or group. If you sign in as a root user, no additional permissions are required.

### Log in to the AWS CLI with the `aws login` command.

Run the `aws login` command to authenticate using your existing AWS Management Console credentials. If you have not previously configured a profile, you're prompted for additional information. To sign in or configure a profile follow the below steps.

1. In your preferred terminal, run the `aws login` command.

   ```
   $ aws login
   ```

   To sign in to a named profile or create a new one, use the `--profile` option.

   ```
   $ aws login --profile my-dev-profile
   ```
   - If this is a new profile or no AWS Region has been specified, the AWS CLI prompts you to provide a region.

     ```
     No AWS region has been configured. The AWS region is the geographic location of
     your AWS resources.

     If you've used AWS before and already have resources in your account, tell us
     which region they were created in. If you haven't created resources in your account
     before, you can pick the region closest to you:
     https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-regions.html.
     You are able to change the region in the CLI at any time with the command
     `aws configure set region NEW_REGION`.

     AWS Region [us-east-1]:
     ```
   - If the device using the AWS CLI does not have a browser, you can use the `--remote` option to provide a url for you to open on a browser-enabled device.

     ```
     $ aws login --remote
     ```
> [!NOTE]
> You can control access to same-device (`aws login`) and cross-device (`aws login --remote`) authentication. Use the following resource ARNs in any relevant IAM policy.
> `arn:aws:signin:{{region}}:{{account-id}}:oauth2/public-client/localhost` — Use this ARN for same-device authentication with `aws login`.
> `arn:aws:signin:{{region}}:{{account-id}}:oauth2/public-client/remote` — Use this ARN for cross-device authentication with `aws login --remote`.

1. The AWS CLI attempts to open your default browser for the sign in process of your AWS account.

   ```
   Attempting to open the login page for `us-east-1` in your default browser.
   If the browser does not open, use the following URL to complete your login:
   https://signin.us-east-1.amazonaws.com/authorize?<abbreviated>

   If you cannot connect to this URL, make sure that you have specified a valid region.
   ```
   - If you used the `--remote` option, instructions to manually start the sign in process are displayed based on the type of authorization you are using. The URL displayed is a unique URL starting with: https://us-east-1.signin.amazonaws.com/authorize. Once you complete the browser log in, you will need to copy and paste the resulting authorization code back in the CLI.

     ```
     Browser will not be automatically opened.
     Please visit the following URL:
     https://{{region}}.signin.amazonaws.com/authorize?<abbreviated>

     Please enter the authorization code displayed in the browser:
     ```

1. In the browser, select your credentials to use from the displayed list and then return to your terminal.
   - If the profile you are configuring has a previously configured login session that does not match your new session, the AWS CLI prompts you to confirm that you are switching the session that corresponds to the existing profile.

     Adapted (not in the official docs): the account ID in the ARN is the 12-digit example ID `123456789012`; the source's `0123456789012` has 13 digits.

     ```
     Profile signin is already configured to use session arn:aws:iam::{{123456789012}}:{{user/ReadOnly}}.
     Do you want to overwrite it to use arn:aws:iam::{{123456789012}}:{{user/Admin}} instead? (y/n):.
     ```

1. A final message describes the completed profile configuration. You can now use this profile to request credentials. Use the `aws login` command to request and retrieve the credentials needed to run commands.

   The authentication token is cached to disk under the `.aws/login/cache` directory with a filename based on the resolved profile.

#### Generated configuration file

These steps result in creating the `default` profile in the `config` file that looks like the following:

Adapted (not in the official docs): the account ID in the ARN is the 12-digit example ID `123456789012`; the source's `0123456789012` has 13 digits.

```
[default]
login_session = arn:aws:iam::{{123456789012}}:{{user/username}}
region = us-east-1
```

### Run a command with your profile

Once signed in, you can use your credentials to invoke AWS CLI commands with the associated profile. The following example calls the `get-caller-identity` command using the `default` profile:

```
$ aws sts get-caller-identity
```

To sign in to a specific session, use the `--profile` option.

```
$ aws sts get-caller-identity --profile {{my}}-dev-profile
```

The AWS CLI and SDKs will automatically refresh the cached credentials every 15 minutes as needed. The overall session will be valid for up to the set session duration of the IAM principal (maximum of 12 hours), after which you must run `aws login` again.

### Sign out of your session using the aws logout command

When you are done using your session, you can let your credentials expire, or run the `aws logout` command to delete your cached credentials. If no profile is specified on the command line or in the `AWS_PROFILE` environment variable, the command signs you out of your default profile. The following example signs you out of your default profile.

```
$ aws logout
```

To sign out of a specific session, use the `--profile` option.

```
$ aws logout --profile {{my}}-dev-profile
```

To sign out of all profiles that use login credentials, use the `--all` option.

```
$ aws logout --all
```

#### Cached Credentials

The temporary cached credentials, as well as the metadata required to refresh them are stored by default in `~/.aws/login/cache` on Linux and macOS, or `%USERPROFILE%\.aws\login\cache` on Windows.

To store the short-term credentails cache in an alternative location, set the `AWS_LOGIN_CACHE_DIRECTORY` environment variable.

##### Sharing Login credentials as process credentials

Older versions of the AWS SDKs or other development tools may not support console credentials yet. As a workaround, you can configure the AWS CLI to serve as a process credentials provider. The CLI will continue to refresh the credentials as needed, while sharing them with tools configured to use the credential\_process profile.

In this example, use the AWS CLI to login first for profile signin:

```
$ aws login --profile signin
```

Then, manually configure a profile with the credential\_process option, which points back at the signin profile. Now you can configure SDKs or tools to use the process profile, which will invoke the CLI to share the credentials from the signin profile.

Adapted (not in the official docs): the account ID in the ARN is the 12-digit example ID `123456789012`; the source's `0123456789012` has 13 digits.

```
[profile signin]
login_session = arn:aws:iam::{{123456789012}}:{{user/username}}
region = us-east-1

[profile process]
credential_process = aws configure export-credentials --profile signin --format process
region = us-east-1
```

### Related resources

Additional resources are as follows.
- [Installing or updating to the latest version of the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html)
- [`aws login` in the AWS CLI version 2 Reference](https://docs.aws.amazon.com/cli/latest/reference/)
- [`aws logout` in the AWS CLI version 2 Reference](https://docs.aws.amazon.com/cli/latest/reference/)

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sign-in.html (Markdown twin https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sign-in.md; retrieved 2026-12-02; guide Document history latest entry 2025-03-20)
- Mechanical change: the page-internal links are written as absolute URLs of this page, list markers and heading levels are normalized to satisfy markdownlint, the tabbed sections are written as sub-headings, and the Topics list is omitted; the text is unchanged.
- Mechanical change: the source's bold callout labels (Note, Important, Warning) are written as GitHub alerts (`> [!NOTE]` etc.); the text is unchanged.
- Scope: this page covers `aws login`, which signs in with AWS Management Console credentials (root user, IAM user, or IAM federation) through a browser-based flow. IAM Identity Center sign-in uses `aws sso login` and is covered by `cli-configure-sso.md` and `cli-configure-sso-tutorial.md`. Neither is related to GitHub OIDC (see `github-docs`) and to the SSO / identity features of `anthropic-admin-platform` and `openai-platform-ops`.
- Corrected from the official docs: the source says "0123456789012"; https://docs.aws.amazon.com/accounts/latest/reference/manage-acct-identifiers.html (retrieved 2026-12-03) shows that an AWS account ID is "A 12-digit number"; the session ARN examples use the 12-digit example ID `123456789012`.

## Related

- [authentication-and-access-credentials](./README.md)
- [Troubleshoot logging in using console credentials for the AWS CLI](./cli-configure-sign-in-troubleshoot.md)
- [Configuring IAM Identity Center authentication with the AWS CLI](./cli-configure-sso.md)
- [AWS IAM Identity Center concepts for the AWS CLI](./cli-configure-sso-concepts.md)
- [Tutorial: Using IAM Identity Center to run Amazon S3 commands in the AWS CLI](./cli-configure-sso-tutorial.md)
- [Authenticating with short-term credentials for the AWS CLI](./cli-authentication-short-term.md)
- [Using an IAM role in the AWS CLI](./cli-configure-role.md)
- [Authenticating using IAM user credentials for the AWS CLI](./cli-authentication-user.md)
- [Using Amazon EC2 instance metadata as credentials in the AWS CLI](./cli-configure-metadata.md)
- [Sourcing credentials with an external process in the AWS CLI](./cli-configure-sourcing-external.md)
- [Configuration and credential file settings in the AWS CLI](../configure-the-aws-cli/cli-configure-files.md)
