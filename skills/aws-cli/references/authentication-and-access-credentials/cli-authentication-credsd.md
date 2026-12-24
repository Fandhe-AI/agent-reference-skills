---
source: https://docs.aws.amazon.com/cli/latest/userguide/cli-authentication-credsd.html
---

# Sealing credentials with AWS Credential Daemon

## Signature / Usage

**Developer preview**  
Built-in support for AWS Credential Daemon in the AWS CLI is a developer preview under active development. Don't use it in production environments. For more information, see [Preview scope and limitations](https://docs.aws.amazon.com/cli/latest/userguide/cli-authentication-credsd.html#cli-authentication-credsd-limitations).

AWS Credential Daemon (credsd) is a local service that stores, or seals, your AWS CLI version 2 credentials in a protected local backend, instead of in plaintext `config` and `credentials` files. The AWS CLI then requests short-lived credentials from the daemon each time it runs a command. This feature is available in the AWS CLI version 2 only.

Using the daemon is opt-in for each profile. Installing the daemon never changes a profile. A profile uses the daemon only after you run a command that stores its credentials there, such as `aws login`, `aws configure`, or `aws configure secure-credentials`.

The daemon records the process tree of each caller in its own local audit log. This log is best-effort local telemetry that can help you review which processes on your computer requested credentials.

This topic covers the credential sources that you set up through the AWS CLI: AWS sign-in sessions, AWS IAM Identity Center sessions, and access keys, with or without a multi-factor authentication (MFA) device. For the client commands, other credential sources such as IAM Roles Anywhere and web identity, and conceptual information, see [Using AWS Credential Daemon](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_credsd.html) in the *IAM User Guide* and the [AWS Credential Daemon documentation](https://github.com/aws/credential-daemon) on the GitHub website.

### Preview scope and limitations

Built-in support for AWS Credential Daemon in the AWS CLI is a developer preview. This section lists the commands that this release supports and the known limitations to plan for.

The following table lists the commands that this release supports.

| Command | What it does | 
| --- | --- | 
| `aws login` | Stores an AWS sign-in session in the daemon. | 
| `aws logout` | Signs a stored session out of the daemon. | 
| `aws sso login`, `aws sso logout` | Stores an AWS IAM Identity Center sign-in in the daemon, and signs it out. | 
| `aws configure sso` | Sets up an IAM Identity Center profile and can store its sign-in in the daemon. | 
| `aws configure` | Stores access keys for a new or existing profile in the daemon, replaces the stored keys, or moves a profile back to files. | 
| `aws configure secure-credentials` | Moves access keys that profiles already have in the plaintext files into the daemon, and removes the plaintext copy. | 
| `aws configure mfa-login` | Starts an MFA session for access keys that are stored in the daemon with an MFA device. | 
| `aws configure import --csv` | Stores the access keys of each CSV row in the daemon, when that row's profile uses the daemon. | 
| `aws configure export-credentials` | Exports a daemon-backed profile's credentials for a tool that reads `credential_process`. | 
| `aws configure credential-daemon install` | Downloads and installs the daemon. | 
| `aws configure credential-daemon link` | Connects the AWS CLI to the daemon. | 
| `aws configure credential-daemon uninstall` | Uninstalls the daemon. | 

#### Known limitations

This release has the following known limitations.

Credentials in the daemon aren't in the credentials file  
When `aws configure` stores a profile's access keys in the daemon, the AWS CLI doesn't write them to `~/.aws/credentials`, and `aws configure secure-credentials` removes them from it. A tool that reads that file directly, instead of through the AWS CLI or a supported AWS SDK, can't find that profile's credentials. For more information, see [Storing access keys in the daemon](https://docs.aws.amazon.com/cli/latest/userguide/cli-authentication-credsd.html#cli-authentication-credsd-migrate).

The AWS SDKs don't read the daemon's profile setting  
During the Preview, the AWS SDKs have no native understanding of the `credential_daemon` setting. As a result, a tool built on an AWS SDK can't use a daemon-backed profile directly. As a workaround, add a `credential_process` line that gets credentials from the daemon through the AWS CLI. For more information, see [Use daemon profiles with older SDKs and tools](https://docs.aws.amazon.com/cli/latest/userguide/cli-authentication-credsd.html#cli-authentication-credsd-older-sdks).

Some features aren't supported yet  
`aws signup` doesn't use the daemon yet. It's planned for a future preview version.

Some IAM Identity Center sessions stay in files  
The daemon never hands out the IAM Identity Center token itself. A session whose token file a tool or profile reads stays in `~/.aws/sso/cache`. For more information, see [Keeping some IAM Identity Center sessions in files](https://docs.aws.amazon.com/cli/latest/userguide/cli-authentication-credsd.html#cli-authentication-credsd-sso-files).

### Prerequisites
- Install the developer preview AWS CLI and AWS Credential Daemon. For steps, see [Installing AWS Credential Daemon](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-credsd-install.html).

### How the AWS CLI decides where to store credentials

The first time a command stores credentials for a profile, such as `aws login`, `aws sso login`, `aws configure sso`, or interactive `aws configure`, the AWS CLI asks whether to store them in the daemon. The AWS CLI saves your answer in the profile, so it asks once per profile. The following settings control where the AWS CLI stores credentials for a profile.

| Setting | Meaning | 
| --- | --- | 
| `credential_storage = daemon` | Store this profile's credentials in the daemon. An `aws login` session moves to the daemon at the next sign-in. For access keys, `aws configure` and `aws configure import --csv` store the keys you enter in the daemon. | 
| `credential_storage = file` | Keep this profile's credentials in `~/.aws`. You aren't asked again. | 
| `credential_daemon = <name>` | The profile's credentials are in the daemon, under this name. The AWS CLI writes this setting. Don't edit it. | 
| `credential_storage` in an `[sso-session]` section | For IAM Identity Center, the answer is saved on the session, because its profiles share one sign-in. | 

To set the choice for every profile, for example on a fleet, set the `AWS_CREDENTIAL_STORAGE` environment variable to `daemon` or `file`. The AWS CLI then never asks.

When the profile has no saved answer, the AWS CLI doesn't ask, and keeps using files, when it isn't running in a terminal (for example, in a script or a cron job), or when the daemon isn't running. When the profile or `AWS_CREDENTIAL_STORAGE` says `daemon` and the daemon isn't running, the command fails. The message says how to start the daemon or switch the profile to files. A value other than `daemon` or `file` also makes the command fail.

Before it asks, the AWS CLI prints a note that its support for the daemon is a developer preview.

### Store an AWS sign-in session

To store a browser-based AWS sign-in session in the daemon, use the following procedure.

1. Sign in.

   ```
   $ aws login --profile dev
   ```

1. When the AWS CLI asks whether to store the session in the daemon, press Enter (yes is the default).

   ```
   The credential daemon is installed on this machine. Store this profile's session there instead of in ~/.aws?
   Older AWS SDKs can't use this profile: they don't read the credential daemon. For a workaround, see https://... [Y/n]
   ```

1. Complete the sign-in in your browser. The AWS CLI confirms where the session is stored. If the profile already had a session file in `~/.aws/login/cache`, the AWS CLI moves that session into the daemon and deletes the file, unless another profile still uses it. If it can't delete the file, it names the file so that you can delete it yourself.

   ```
   Signed in as arn:aws:sts::111122223333:assumed-role/Dev/alice
   Credentials are stored in the credential daemon.
   ```

Your commands don't change, and programs get the same short-lived credentials as before. The profile now holds only the storage choice and the name of its credential in the daemon: `credential_storage = daemon` and `credential_daemon = login.111122223333-role-Dev`. The credential is named after the identity you signed in as: `login.<account>-role-<role>` for a role, `login.<account>-user-<name>` for an IAM user, or `login.<account>-root` for the root user. Two profiles that sign in as the same identity share one credential.

If the profile has no Region, `aws login` asks for one before you sign in, with `us-east-1` as the default, and saves it to the profile. Without a terminal, pass `--region`. The AWS CLI then doesn't save a Region, so set `region` separately if the profile needs one. To store a profile in the daemon without being asked, run `aws configure set credential_storage daemon --profile dev` before you sign in.

If you sign in again as the same account and role, the AWS CLI refreshes the session without asking. If the new sign-in uses a different Region, the daemon can ask you to approve the replacement. The command prints the request. Approve it, and then run the command again. If you sign in as a different account or role, the AWS CLI asks before it points the profile at the new identity.

To sign in on a computer without a browser, such as an Amazon EC2 instance that you reach through Session Manager, a capability of AWS Systems Manager, use the following procedure.

1. Run the sign-in command with the `--remote` option, and answer the storage question.

   ```
   $ aws login --profile dev --remote
   ```

1. On another computer where you're signed in to the AWS Management Console, open the sign-in URL that the AWS CLI prints, and approve the request.

1. Copy the authorization code that the browser shows, and paste it at the prompt. Nothing listens on the computer that you're signing in from.

### Storing an AWS IAM Identity Center sign-in in the daemon

The first time that you run `aws sso login` or `aws configure sso` in a terminal with the daemon running, the AWS CLI asks whether to keep the IAM Identity Center sign-in in the daemon. The token then isn't written to `~/.aws/sso/cache`. All profiles on an `[sso-session]` share one sign-in, so the AWS CLI saves your answer on that section. `aws sso login` ignores `credential_storage` in a profile that uses an `[sso-session]`, and warns you if it differs from the answer on the session.

To store the sign-in in the daemon, use the following procedure.

1. Run the `aws sso login` command with a profile that uses an `[sso-session]`.

   ```
   $ aws sso login --profile dev
   ```

1. When the AWS CLI asks whether to store the session in the daemon, enter `y`.

   ```
   Store sso-session 'acme' (profiles: 'dev', 'prod') in the credential daemon instead of in ~/.aws?
   Older AWS SDKs can't use these profiles: they don't read the credential daemon. For a workaround, see https://... [Y/n]
   ```

1. Complete the sign-in in your browser.

The AWS CLI confirms where the sign-in is stored. It points the session's profiles at the daemon when they set `sso_account_id` and `sso_role_name` and get no credentials another way.

```
Credentials are stored in the credential daemon.
Profile 'prod' now gets its credentials from the credential daemon.
```

The daemon serves the sign-in to the accounts and roles of the session's profiles at the time you sign in. To add another account or role later, with `aws configure sso` or with a new profile and `aws sso login`, the daemon needs your approval. The AWS CLI prints the request, changes no profile, and exits with 253. Approve the request, and then run the command again.

```
aws: [ERROR]: An error occurred (Configuration): Replacing sso.acme needs approval.
  sudo creds request approve req-...
Once it's approved, run this command again. No profile was changed.
```

When you choose an account and role in `aws configure sso` that the session doesn't serve yet, the AWS CLI says so before it signs in. After you approve the request, run `aws configure sso` again and choose the same account and role. The daemon applies an approval only to the same request.

```
The credential daemon may need your approval to serve role "ReadOnly" in account 111122223333 from this session.
aws: [ERROR]: An error occurred (Configuration): Replacing sso.acme needs approval.
  sudo creds request approve req-...
Once it's approved, run this command again with the same account and role. No profile was changed.
```

If you answer no, the AWS CLI signs in with files and saves `credential_storage = file` for the session. To change the answer later, run `aws configure set credential_storage daemon --sso-session acme`. `aws configure sso` asks the same question before the browser opens, and lists the profile that you're creating as "the new profile". It then lists your accounts and roles, as it does with files. If your start URL is a custom URL, the AWS CLI first looks up the IAM Identity Center start URL that it leads to, because the daemon can't follow it. If the lookup fails, the command fails and changes no profile.

On Linux, the browser's command line shows the sign-in URL's `state` value to other local users while the browser runs. To avoid that, use `--no-browser` or `--use-device-code`.

#### Keeping some IAM Identity Center sessions in files

The daemon never hands out the IAM Identity Center token itself. So the AWS CLI keeps a session in files when something reads the token file. This happens when the session sets `sso_registration_scopes` beyond `sso:account:access`, or when a profile on it has only `sso_session` (such as an CodeCatalyst profile). The AWS CLI prints why, and changes a saved `daemon` answer to `file`. The AWS CLI also uses files, without asking, when no profile on the session can use the daemon.

#### Moving a session in or out of the daemon

A change to `credential_storage` takes effect at the next sign-in.

```
$ aws configure set credential_storage file --sso-session acme
$ aws sso login --profile dev
Moved sso-session 'acme' out of the credential daemon and into ~/.aws/sso/cache.
```

Moving out removes `credential_daemon` from the profiles and signs out the daemon's copy, unless another profile still uses it. If that sign-out fails, the AWS CLI says that the copy is still in the daemon. Run `aws sso logout` to sign it out. Moving in deletes the token, the client registration, and the cached role credentials that earlier sign-ins with files left in `~/.aws/sso/cache` and `~/.aws/cli/cache`, and says what it deleted. The AWS CLI keeps a file that another profile still reads. If it can't delete a file, it names the file so that you can delete it yourself.

If the profile that you sign in with already points at another credential, such as an older `aws login` session, `aws sso login` switches it to the IAM Identity Center sign-in. Other profiles on the session that point at another credential keep it. Through the daemon, the AWS CLI signs the old sign-in out, unless another profile still uses it. It keeps access keys and other IAM Identity Center sessions. With files, the AWS CLI first asks whether to remove `credential_daemon` from the profile, and keeps the old credential either way. If you answer no, the profile keeps using the old credential, and the AWS CLI warns you. The AWS CLI removes the setting without asking when there's no terminal or when your saved answer is `file`.

Profiles that set `sso_start_url` without an `[sso-session]` can use the daemon too. They sign in with a device code, as they do with files. Profiles with the same start URL share one sign-in, and the AWS CLI saves the answer on each of them.

#### Signing out of IAM Identity Center sessions

`aws sso logout` deletes the cached files, as before, and also signs out every IAM Identity Center sign-in that the AWS CLI stored in the daemon. `aws logout` doesn't sign out IAM Identity Center sessions.

```
$ aws sso logout
Signed out of 2 SSO sessions in the credential daemon.
```

The profiles keep `credential_daemon`, so the next `aws sso login` signs in to the daemon again without asking.

If the daemon is stopped, the command says that the IAM Identity Center sessions in the daemon weren't cleared, and fails. If the daemon keeps a session signed in, the command names it and fails. Those sessions still work until you sign them out. If IAM Identity Center didn't end a session, the command warns that it may still be live.

### Storing access keys in the daemon

Store access keys in the daemon so that the AWS CLI doesn't write long-term keys to the plaintext `~/.aws/credentials` file. `aws configure` can store the keys for a new or an existing profile. To move keys that are already in the files without entering them again, see [Moving existing access keys into the daemon](https://docs.aws.amazon.com/cli/latest/userguide/cli-authentication-credsd.html#cli-authentication-credsd-secure). To store access keys in the daemon, use the following procedure.

1. Run the `aws configure` command, and enter the access key ID, secret access key, and Region. When the AWS CLI asks where to store the keys, enter `y`. The AWS CLI doesn't write the keys to `~/.aws/credentials`, and the credential is named `keys.<profile>`.

   ```
   $ aws configure --profile ci
   AWS Access Key ID [None]: AKIAIOSFODNN7EXAMPLE
   AWS Secret Access Key [None]: ****
   Default region name [None]: us-east-1
   Default output format [None]: 
   Store these keys in the credential daemon instead of ~/.aws/credentials?
   Programs will get temporary credentials instead of these keys, so IAM calls without MFA fail and presigned URLs expire with the temporary credentials.
   Older AWS SDKs can't use this profile: they don't read the credential daemon. For a workaround, see https://... [Y/n] y
   Stored in the credential daemon.
   ```

1. Confirm that the keys are stored. The type is `credential-daemon`.

   ```
   $ aws configure list --profile ci
   NAME       : VALUE                    : TYPE               : LOCATION
   profile    : ci                       : manual             : --profile
   access_key : ****************RR6L     : credential-daemon  :
   secret_key : ****************lRqr     : credential-daemon  :
   region     : us-east-1                : config-file        : /home/alice/.aws/config
   ```

For an existing profile, a yes also removes the old keys from `~/.aws/credentials` or `~/.aws/config`.

```
Stored in the credential daemon.
Removed the old keys for profile 'dev' from ~/.aws/credentials [dev].
```

A profile that uses this one as its `source_profile`, with a `role_arn`, keeps working: the AWS CLI gets its source credentials from the daemon too. The question and the result name each such profile.

```
Profile 'admin' uses these keys through source_profile and now gets them from the credential daemon too.
```

The AWS CLI keeps keys that it doesn't read for the profile, such as a second pair in the other file, and keys that it can't remove, each with a note. Read the notes that it prints, and check the files afterward.

If `credential_storage` or `AWS_CREDENTIAL_STORAGE` is `daemon`, `aws configure` stores the keys without asking. Temporary keys (an `ASIA` key ID or a session token) stay in files. So do keys for a profile that gets its credentials another way, such as through `role_arn` or `credential_process`.

The daemon stores the keys with the Region that you enter. If you don't enter one, it uses the profile's `region`, or `us-east-1` if the profile has none. `--region` and `AWS_REGION` don't change it.

The daemon doesn't check the keys with AWS when it stores them. If a key has a typo, the first command that uses the profile fails. To fix it, run `aws configure` for the profile and enter the keys again.

The two scripted commands work differently for a profile that uses the daemon:
- `aws configure set` doesn't write to the daemon. For a profile that has `credential_daemon`, it refuses to set `aws_access_key_id`, `aws_secret_access_key`, `aws_session_token`, or `aws_security_token`, writes nothing, and exits with 253. It also refuses a long-term key when `credential_storage` or `AWS_CREDENTIAL_STORAGE` is `daemon`. Temporary keys, such as a session token or an `ASIA` key ID, still go to `~/.aws/credentials` for a profile that doesn't have `credential_daemon`. Other settings work as before.
- `aws configure import --csv` follows each row's profile. For more information, see [Importing access keys from a CSV file](https://docs.aws.amazon.com/cli/latest/userguide/cli-authentication-credsd.html#cli-authentication-credsd-import).

### Moving existing access keys into the daemon

If your profiles already have access keys in `~/.aws/credentials` or `~/.aws/config`, use the `aws configure secure-credentials` command to move them into the daemon without entering them again. For each profile, the command stores the keys in the daemon, checks that the daemon can get temporary credentials with them, adds `credential_daemon` to the profile, and then removes the plaintext keys.

The command shows a plan and asks `Continue? [Y/n]` before it changes anything. To skip the question, for example in a script, add `--yes` and name the profiles with `--profile` or `--all`.

#### Moving one profile

To move one profile, use the `--profile` option.

```
$ aws configure secure-credentials --profile ci
Move profile 'ci' into the credential daemon?
  ci: keys move into the credential daemon and are removed from ~/.aws/credentials [ci].
  ci: a [profile ci] section is added to ~/.aws/config to point it at the credential daemon.
Programs will get temporary credentials instead of these keys, so IAM calls without MFA fail and presigned URLs expire with the temporary credentials.
Older AWS SDKs can't use this profile: they don't read the credential daemon. For a workaround, see https://...
Continue? [Y/n] y
```

The profile now has `credential_daemon = keys.ci` in `~/.aws/config`, and your commands don't change. To check the profile, see [Check your credentials and sign out](https://docs.aws.amazon.com/cli/latest/userguide/cli-authentication-credsd.html#cli-authentication-credsd-check).

#### Picking profiles from a list

In a terminal, run the command with no options to pick from a list of the profiles that it can move. Every profile starts checked (`[x]`). Press Space to uncheck a profile that you want to keep in the files, press Enter, and then enter **y** at the plan. In the following example, `legacy` is unchecked.

```
$ aws configure secure-credentials
These profiles have access keys in plaintext files (space to toggle, up/down arrows to navigate, enter to confirm):
  [ ] legacy    ~/.aws/config [profile legacy]
  [x] default   ~/.aws/credentials [default]
  [x] ci        ~/.aws/credentials [ci]
```

#### Moving every profile

To move every profile that has access keys in the files, use `--all`.

```
$ aws configure secure-credentials --all
```

The command prints a `Not moved:` line with the reason for each profile that it can't move, and moves the others.

```
Not moved: Profile 'dev': It has role_arn, so this command doesn't move its keys.
```

#### What happens to the plaintext keys

The command removes a profile's plaintext keys only after the move succeeds. If a step fails, the keys stay in the files, and the message says what to do. A profile that uses the moved profile as its `source_profile` keeps working.

The command doesn't move a profile that has any of the following:
- Temporary keys: an `ASIA` access key ID or a session token. The daemon stores only long-term keys.
- Another credential setting, such as `role_arn`, `credential_process`, or IAM Identity Center settings.
- A `credential_storage = file` setting.
- An MFA device (`mfa_serial`). For these keys, see [Storing access keys with an MFA device](https://docs.aws.amazon.com/cli/latest/userguide/cli-authentication-credsd.html#cli-authentication-credsd-mfa).

#### Using a profile after the move

Programs that use a moved profile get temporary credentials instead of your access keys. As a result, calls to IAM without MFA fail, and presigned URLs expire when the temporary credentials do.

Tools built on some AWS SDKs can't use a moved profile, because those SDKs don't read `credential_daemon`. For a workaround, see [Use daemon profiles with older SDKs and tools](https://docs.aws.amazon.com/cli/latest/userguide/cli-authentication-credsd.html#cli-authentication-credsd-older-sdks).

The daemon never hands the keys back. To move a profile back to files, enter the keys again, as described in [Move a profile back to files](https://docs.aws.amazon.com/cli/latest/userguide/cli-authentication-credsd.html#cli-authentication-credsd-move-back).

### Storing access keys with an MFA device

If a profile sets `mfa_serial` when `aws configure` stores its keys in the daemon, the daemon stores them with that MFA device. The profile then gets credentials only during an MFA session, which `aws configure mfa-login` starts. The device must use a one-time password (OTP).

To store keys with an MFA device and start a session, use the following procedure.

1. Set the MFA device on the profile.

   ```
   $ aws configure set mfa_serial arn:aws:iam::111122223333:mfa/dev --profile dev
   ```

1. Run the `aws configure` command, enter the keys, and enter `y` when the AWS CLI asks whether to store them in the daemon.

   ```
   $ aws configure --profile dev
   ...
   Stored in the credential daemon with MFA device arn:aws:iam::111122223333:mfa/dev.
   To start an MFA session: aws configure mfa-login --profile dev
   ```

1. Run the `aws configure mfa-login` command, and enter the code from your MFA device.

   ```
   $ aws configure mfa-login --profile dev
   MFA token code: 123456
   MFA session started for profile 'dev' in the credential daemon. It expires at 2026-12-02 06:00:00 UTC.
   ```

Nothing is written to disk. The session ends when it expires, and `aws logout` doesn't end it. When no session is running, commands on the profile fail with a message that tells you to run `aws configure mfa-login`.

The device is fixed once the keys are stored. To use another device, set `mfa_serial` and enter the keys again.

### Replacing stored access keys

To rotate the keys of a profile that has `credential_daemon`, run `aws configure` and enter both new keys. This applies unless the profile sets `credential_storage = file`, which moves it back to files instead. The daemon can ask you to approve the replacement, for example when the new keys belong to a different IAM user or use a different Region. Other profiles that use the same credential get the new keys too. To rotate the keys, use the following procedure.

1. Run the `aws configure` command, and enter the new keys. If the daemon needs your approval, the command prints the request and the Region to enter again.

   ```
   $ aws configure --profile dev
   aws: [ERROR]: An error occurred (Configuration): Replacing keys.dev needs approval.
     sudo creds request approve req-...
   After you approve, run this command again with the same keys and region us-east-1.
   ```

1. Approve the request.

   ```
   $ sudo creds request approve req-...
   ```

1. Run the `aws configure` command again, with the same keys and the Region that the message names.

   ```
   Replaced the keys for profile 'dev' in the credential daemon.
   ```

Rotation doesn't remove old keys from `~/.aws/credentials`. Check that file, and remove any old keys for the profile.

### Importing access keys from a CSV file

`aws configure import --csv` follows each row's profile, as `aws configure` does, and never asks. Rows for profiles that use the daemon go to the daemon as `keys.<profile>`, with the profile's `region`, or `us-east-1` if it has none. A row for a profile that has `credential_daemon` and `credential_storage = file` moves the profile back to files. Temporary (`ASIA`) keys and the other rows go to `~/.aws/credentials`. A row that replaces stored keys can need your approval, as in [Replacing stored access keys](https://docs.aws.amazon.com/cli/latest/userguide/cli-authentication-credsd.html#cli-authentication-credsd-rotate).

```
$ aws configure set credential_storage daemon --profile dev
$ aws configure import --csv file://credentials.csv
Stored the keys for profile 'dev' in the credential daemon.
Successfully imported 2 profile(s)
```

The AWS CLI checks every row first. If any row would be refused, nothing is imported. The same goes for a profile that is in the CSV more than once, unless all of its rows go to `~/.aws/credentials`. If a store fails partway, for example while a replacement waits for approval, the error lists the rows not imported. Fix the cause, or approve the request, and then run the command again with a CSV of only those rows.

A CSV file holds secret access keys in plaintext, so delete it after the import.

### Move a profile back to files

You can move an AWS sign-in profile or a profile's access keys from the daemon back to the local files. To move an IAM Identity Center session back, see [Moving a session in or out of the daemon](https://docs.aws.amazon.com/cli/latest/userguide/cli-authentication-credsd.html#cli-authentication-credsd-sso-move).

1. Set the profile to use files.

   ```
   $ aws configure set credential_storage file --profile dev
   ```

1. Sign in again. The session moves back to `~/.aws`, and the daemon's copy is cleared.

   ```
   $ aws login --profile dev
   ```

To move access keys back, including keys that `aws configure secure-credentials` moved, set `credential_storage = file`, and run `aws configure` with both keys. The AWS CLI writes the keys to `~/.aws/credentials`, and removes the daemon's copy if it stored it.

```
$ aws configure set credential_storage file --profile dev
$ aws configure --profile dev
Moved profile 'dev' to files: its keys are in ~/.aws/credentials.
Removed keys.dev from the credential daemon.
```

If the keys land in a different file, the profile stays in the daemon. This can happen when `AWS_SHARED_CREDENTIALS_FILE` contains a literal `$HOME`. The message names the file where the plaintext keys went. Delete them from it, set `AWS_SHARED_CREDENTIALS_FILE` to a path without variables, and run the command again. If the AWS CLI can't update `~/.aws/config`, the profile also stays in the daemon. The message says what to fix and which `credential_daemon` line to remove.

### Use daemon profiles with older SDKs and tools

Tools built on older AWS SDKs, for example older versions of the AWS SDK for Python (Boto3), Terraform built on an older AWS SDK for Go, and older IDE toolkits, can't read `credential_daemon`. On your computer, they fail with the error `Unable to locate credentials`. On Amazon EC2, Amazon ECS, Amazon EKS, or AWS CodeBuild, many of them silently use the host's role instead, which is a different identity.

To let older tools use an AWS sign-in or access key profile, add a `credential_process` line that gets credentials from the daemon through the AWS CLI. Use the full path to `aws`.

Adapted (not in the official docs): the path is enclosed in escaped double quotes, so that the quotes are saved in the setting and a path that contains spaces works.

```
$ aws configure set credential_process "\"$(which aws)\" configure export-credentials --profile dev --format process" --profile dev
```

### Check your credentials and sign out

Use the following commands to check daemon-backed profiles and to sign out.
- To see which credentials and settings the AWS CLI uses for a profile, run the `aws configure list` command. The type `credential-daemon` shows that the profile is backed by the daemon. The access key it shows is the temporary key the daemon issued, not your access key ID, which is how you can tell that the keys moved.

  ```
  $ aws configure list --profile ci
  ```
- Run the `aws sts get-caller-identity` command to confirm the identity. For moved access keys, the output still shows the IAM user, because `GetSessionToken` credentials keep the user's ARN.

  Adapted (not in the official docs): `--profile ci` is added, so that the command checks the same profile as the previous example.

  ```
  $ aws sts get-caller-identity --profile ci
  ```
- Run the `creds list` command to see what the daemon holds.

  ```
  $ creds list
  keys.ci   session_credentials   active
  ```
- Run the `aws logout` command to sign a session out of the daemon. The profile keeps `credential_daemon`, so `aws login --profile dev` restores it without asking.

  ```
  $ aws logout --profile dev
  Signed out of profile 'dev' in the credential daemon. Note, any local developer tools that have already loaded its credentials may continue to use them until they expire, in at most 15 minutes.
  ```

  Other profiles that use the same credential are signed out too, and the message names them. To sign out every session that the AWS CLI stored in the daemon, except IAM Identity Center sessions, run `aws logout --all`.

**Signing out doesn't revoke issued credentials**  
Signing out keeps the credential's entry and shows it as `no session` in `creds list`. It doesn't revoke credentials the daemon has already issued: tools that loaded them can keep using them until they expire, within 15 minutes.

### Troubleshooting

The following table lists issues that can occur when you use AWS Credential Daemon with the AWS CLI, and how to resolve them.

| Problem | Cause | Solution | 
| --- | --- | --- | 
| "The credential daemon isn't running: there's no socket at /home/alice/.aws/credential-daemon.sock." | The daemon isn't installed, or the AWS CLI isn't connected to it. | Run `aws configure credential-daemon install`. If the daemon is already installed, run `aws configure credential-daemon link`. | 
| "The credential daemon isn't running: can't connect to ...", or "... points to ..., which isn't there." | The service stopped or was uninstalled. | Run `credsd status`, and then reinstall or restart the service. On Linux, also check `systemctl status credsd.socket`. If you uninstalled the daemon, run `aws configure credential-daemon link --remove`. | 
| "Session for profile 'dev' has ended. Run `aws login --profile dev` to sign in again." | The stored session expired or was signed out. | Sign in again. | 
| "Signed in, but the config file wasn't updated: ..." after `aws sso login` or `aws configure sso`. | The sign-in worked, but the AWS CLI couldn't write `~/.aws/config`, for example because of its file permissions. | Fix the problem that the message names, and then run the command again. The message says which sections were already written. If the sign-in started a new session in the daemon that no profile uses yet, the AWS CLI signs it out. The message also names any credential that it left in the daemon with no profile using it. | 
| An older tool reports "Unable to locate credentials" for a daemon profile. | The tool's AWS SDK doesn't support the daemon. | Add a `credential_process` line. For more information, see [Use daemon profiles with older SDKs and tools](https://docs.aws.amazon.com/cli/latest/userguide/cli-authentication-credsd.html#cli-authentication-credsd-older-sdks). | 
| A program on Amazon EC2, Amazon ECS, Amazon EKS, or AWS CodeBuild uses the host's role instead of your profile. | The older AWS SDK skipped the profile and fell back to the host role. | Add a `credential_process` line. For more information, see [Use daemon profiles with older SDKs and tools](https://docs.aws.amazon.com/cli/latest/userguide/cli-authentication-credsd.html#cli-authentication-credsd-older-sdks). | 
| `creds list` shows `decrypt failed`. | The daemon can't decrypt a credential, for example after a storage backend change. | Sign in again with `creds login`, or add the credential again. | 
| After an upgrade, stored credentials show `decrypt failed`. | The new version keeps its key in a different slot and can't read credentials sealed under the old one. | Run `sudo credsd install` again to create a new key (it deletes nothing), and then sign in again or add the credentials again. | 
| A change fails with `APPROVAL_REQUIRED`. | The change replaces or removes a credential, or adds an account or role to an IAM Identity Center sign-in in the daemon. | Approve it with `sudo creds request approve <id>`, or with Touch ID on macOS after `creds presence enroll`. | 
| A write fails with `INTEGRITY_UNVERIFIABLE`. | The daemon can't verify its configuration files, for example after an upgrade or a manual edit. | Run `creds revalidate`, review the files it shows, and then approve the request it prints. | 
| `creds list` hangs (Linux). | The service can't open the TPM yet. | Press Ctrl\+C, run `sudo udevadm trigger --action=add --subsystem-match=tpmrm`, and try again. `/dev/tpmrm0` must be `root:tss` with mode `0660`. | 
| "--redirect-port must be between 1024 and 65535 when the credential daemon signs you in." | The daemon can't listen on ports below 1024. | Choose a port from 1024 to 65535. | 
| "The credential daemon doesn't support aws configure set for access keys." | The profile uses the daemon, and `aws configure set` can't store one key. | Run `aws configure --profile` or `aws configure import --csv` to store or replace both keys. | 
| "Invalid value "dameon" for credential\_storage in profile "dev". Use "daemon" or "file"." | The profile's `credential_storage`, or `AWS_CREDENTIAL_STORAGE`, has a value other than `daemon` or `file`. | Fix the value, for example with `aws configure set credential_storage daemon --profile dev`, and run the command again. | 
| "The MFA session for profile 'dev' has ended or hasn't started." | Keys stored with an MFA device give credentials only during an MFA session. | Run `aws configure mfa-login --profile dev`. | 
| "Nothing was imported." | A row of the CSV would be refused, or a profile is in the CSV more than once and at least one of its rows uses the daemon. | Fix the rows that the message names, and run the command again with the same CSV. | 
| "The keys for profile 'dev' are in the credential daemon, but the profile doesn't use them: it couldn't be pointed at them." | The daemon stored the keys, but the AWS CLI couldn't write `credential_daemon` to `~/.aws/config`, for example because the file is read-only. | Fix the cause that the message names, and run the same command again. The daemon might ask you to approve replacing the keys it already stored. | 
| "Name the profiles to move: add --profile {{NAME}} or --all." | `aws configure secure-credentials` ran with `--yes` or without a terminal, and without `--profile` or `--all`. | Add `--profile` or `--all`. | 
| "The command asks before it moves keys, and it can't ask unless both input and output are a terminal." | `aws configure secure-credentials` ran with its input or output not a terminal, and without `--yes`. | Add `--yes`. | 
| Every `credsd` or `creds` command prints `INFO` log lines. | The commands log at the `info` level by default. | Add `-q` to show errors only. | 

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-authentication-credsd.html (Markdown twin https://docs.aws.amazon.com/cli/latest/userguide/cli-authentication-credsd.md; retrieved 2026-12-24; guide Document history latest entry 2025-03-20)
- Scope: storing, moving, and checking credentials in the daemon with the AWS CLI. For installing and uninstalling the daemon see [Installing AWS Credential Daemon](../get-started/getting-started-credsd-install.md); for using it through `credential_process` with any AWS CLI version, or any AWS SDK that supports that setting, see [Using AWS Credential Daemon with the AWS CLI and AWS SDKs](../get-started/getting-started-credsd-credential-process.md).
- Mechanical change: the page-internal links are written as absolute URLs of this page, list markers and heading levels are normalized to satisfy markdownlint, and the Topics list is omitted; the text is unchanged except for the examples listed below.
- Corrected from the official docs: the source says `"$(which aws) configure export-credentials --profile dev --format process"`; the shell removes the outer quotes, so the saved path isn't quoted. https://docs.aws.amazon.com/sdkref/latest/guide/feature-process-credentials.html (retrieved 2026-12-24) says "If the path or file name contains a space, surround the complete path and file name with double-quotation marks". The example saves the path in double quotes.
- Corrected from the official docs: the source says `aws sts get-caller-identity` with no profile, which checks the default profile or `AWS_PROFILE`; https://docs.aws.amazon.com/cli/latest/userguide/getting-started-credsd-credential-process.html (retrieved 2026-12-24) tests a profile with `aws sts get-caller-identity --profile work`. The example names `ci`, the profile that the previous command checks.
- The access key ID in the examples (`AKIAIOSFODNN7EXAMPLE`) is the AWS documentation example value; replace it with your own, and do not commit real credentials.

## Related

- [authentication-and-access-credentials](./README.md)
- [Installing AWS Credential Daemon](../get-started/getting-started-credsd-install.md)
- [Using AWS Credential Daemon with the AWS CLI and AWS SDKs](../get-started/getting-started-credsd-credential-process.md)
- [Configuring IAM Identity Center authentication with the AWS CLI](./cli-configure-sso.md)
- [Login for AWS local development using console credentials](./cli-configure-sign-in.md)
- [Authenticating using IAM user credentials for the AWS CLI](./cli-authentication-user.md)
