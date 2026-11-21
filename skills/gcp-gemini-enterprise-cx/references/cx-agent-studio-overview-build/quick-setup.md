---
source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/quick/setup
---

# CX Agent Studio Setup

Required setup steps to start using CX Agent Studio: a Google Cloud project with billing, the Gemini Enterprise for Customer Experience API and the Customer Experience Insights API enabled, optional audit logs, and (only if you use the API) the gcloud CLI, authentication and a client library.

## Signature / Usage

### Use a dedicated gcloud configuration directory

Adapted (not in the official docs): first start a child shell (run `bash` or `zsh`), run every step below and the cleanup in it, and `exit` it after the cleanup, so the calling shell's `CLOUDSDK_CONFIG` and `GOOGLE_APPLICATION_CREDENTIALS` stay as they were. This fence points gcloud at a new configuration directory that only this setup uses, so the files of your existing gcloud configuration and ADC are not read, replaced or deleted (the server-side revocation before the cleanup is the exception described there). If it prints `A previous setup is still active`, run the cleanup first; if it prints `Setup failed`, stop: do not run the steps below, in this shell or another one. The fence also unsets `GOOGLE_APPLICATION_CREDENTIALS` in this shell, so client libraries here use the new ADC, and the gcloud variables that override the account or credentials (`CLOUDSDK_CORE_ACCOUNT`, `CLOUDSDK_AUTH_ACCESS_TOKEN`, `CLOUDSDK_AUTH_ACCESS_TOKEN_FILE`, `CLOUDSDK_AUTH_CREDENTIAL_FILE_OVERRIDE`, `CLOUDSDK_AUTH_IMPERSONATE_SERVICE_ACCOUNT`, `CLOUDSDK_AUTH_DISABLE_CREDENTIALS`).

```bash
if [ -n "${QS_CONFIG-}" ] && [ -f "$QS_CONFIG/.created-by-quick-setup" ] && [ "$(cat "$QS_CONFIG/.created-by-quick-setup" 2>/dev/null)" = "$$" ]; then
  echo "A previous setup is still active ($QS_CONFIG); run the cleanup first" >&2
elif unset QS_CONFIG && QS_CONFIG=$(mktemp -d) && [ -n "$QS_CONFIG" ] && [ -d "$QS_CONFIG" ] && printf '%s\n' "$$" > "$QS_CONFIG/.created-by-quick-setup"; then
  export CLOUDSDK_CONFIG="$QS_CONFIG"
  unset GOOGLE_APPLICATION_CREDENTIALS CLOUDSDK_CORE_ACCOUNT CLOUDSDK_AUTH_ACCESS_TOKEN \
    CLOUDSDK_AUTH_ACCESS_TOKEN_FILE CLOUDSDK_AUTH_CREDENTIAL_FILE_OVERRIDE \
    CLOUDSDK_AUTH_IMPERSONATE_SERVICE_ACCOUNT CLOUDSDK_AUTH_DISABLE_CREDENTIALS
else
  echo "Setup failed: no dedicated gcloud configuration directory; stop here" >&2
  unset QS_CONFIG
fi
```

Any later command or client library that needs these credentials, including the REST examples' `gcloud auth print-access-token`, must run with the same `CLOUDSDK_CONFIG`. gcloud, the Python google-auth and the Node.js google-auth-library read ADC from that directory; the Rust google-cloud-auth 1.19.0 does not, so for it also set `GOOGLE_APPLICATION_CREDENTIALS` to `"$CLOUDSDK_CONFIG/application_default_credentials.json"`. Other libraries were not checked.

### Initialize the gcloud CLI

Adapted (not in the official docs): the command runs only inside the dedicated directory that the setup fence created; otherwise it prints `Not in the setup's gcloud directory; stop here` and changes nothing.

```bash
if [ -n "${QS_CONFIG-}" ] && [ "${CLOUDSDK_CONFIG-}" = "$QS_CONFIG" ] && [ -f "$QS_CONFIG/.created-by-quick-setup" ] && [ "$(cat "$QS_CONFIG/.created-by-quick-setup" 2>/dev/null)" = "$$" ]; then
  gcloud init
else
  echo "Not in the setup's gcloud directory; stop here" >&2
fi
```

### User account credentials for REST calls

If `gcloud init` already authorized the account you intend to use, you can skip `gcloud auth login`.

Adapted (not in the official docs): the command runs only inside the dedicated directory that the setup fence created; otherwise it prints `Not in the setup's gcloud directory; stop here` and changes nothing.

```bash
if [ -n "${QS_CONFIG-}" ] && [ "${CLOUDSDK_CONFIG-}" = "$QS_CONFIG" ] && [ -f "$QS_CONFIG/.created-by-quick-setup" ] && [ "$(cat "$QS_CONFIG/.created-by-quick-setup" 2>/dev/null)" = "$$" ]; then
  gcloud auth login
else
  echo "Not in the setup's gcloud directory; stop here" >&2
fi
```

### Application default credentials for client libraries

`set-quota-project` requires that "The existing application default credentials must have the serviceusage.services.use permission on the given project" (gcloud 593.0.0 help); `roles/serviceusage.serviceUsageConsumer` includes it.

Adapted (not in the official docs): the command runs only inside the dedicated directory that the setup fence created; otherwise it prints `Not in the setup's gcloud directory; stop here` and changes nothing.

```bash
if [ -n "${QS_CONFIG-}" ] && [ "${CLOUDSDK_CONFIG-}" = "$QS_CONFIG" ] && [ -f "$QS_CONFIG/.created-by-quick-setup" ] && [ "$(cat "$QS_CONFIG/.created-by-quick-setup" 2>/dev/null)" = "$$" ]; then
  gcloud auth application-default login && gcloud auth application-default set-quota-project PROJECT_ID
else
  echo "Not in the setup's gcloud directory; stop here" >&2
fi
```

### Cleanup

Adapted (not in the official docs): before the cleanup, in the same shell, revoke the credentials on Google's side, as the source's cleanup does (`gcloud auth application-default revoke` "If you called `gcloud auth application-default login`", `gcloud auth revoke` "If you called `gcloud auth login`"). This is a server-side revocation (gcloud 593.0.0 help: "When given a user account, this command revokes the user account token on the server."), and it might also end other sessions that use the same account and OAuth client, such as gcloud or ADC logins in your usual configuration (the gcloud help does not say). If you skip it, this page gives no step that deletes the directory. The block runs only inside the dedicated directory (otherwise it prints `Not in the setup's gcloud directory; stop here`) and prints whether each command finished; with ADC only, `Account revoke failed` is expected, because `gcloud auth revoke --all` fails when no account is signed in. The cleanup deletes the directory only after no credentials remain in it: it removes nothing while `application_default_credentials.json` (the ADC file that gcloud writes to the directory named by `CLOUDSDK_CONFIG`) is there, while `gcloud auth list` lists an account, or when `gcloud auth list` fails. Deleting the directory does not revoke anything on the server.

```bash
if [ -n "${QS_CONFIG-}" ] && [ "${CLOUDSDK_CONFIG-}" = "$QS_CONFIG" ] && [ -f "$QS_CONFIG/.created-by-quick-setup" ] && [ "$(cat "$QS_CONFIG/.created-by-quick-setup" 2>/dev/null)" = "$$" ]; then
  if gcloud auth application-default revoke; then echo "ADC revoke finished"; else echo "ADC revoke failed" >&2; fi
  if gcloud auth revoke --all; then echo "Account revoke finished"; else echo "Account revoke failed" >&2; fi
else
  echo "Not in the setup's gcloud directory; stop here" >&2
fi
```

Adapted (not in the official docs): run this in the same shell after the revoke. It deletes the dedicated directory only when `CLOUDSDK_CONFIG` is the directory that the fence above created and marked, and only after no credentials remain in it (see above); otherwise it removes nothing. It also unsets `GOOGLE_APPLICATION_CREDENTIALS` if you pointed it into that directory for Rust; a value you had before the setup comes back when you `exit` the child shell.

```bash
if [ -n "${QS_CONFIG-}" ] && [ "${CLOUDSDK_CONFIG-}" = "$QS_CONFIG" ] && [ -f "$QS_CONFIG/.created-by-quick-setup" ] && [ "$(cat "$QS_CONFIG/.created-by-quick-setup" 2>/dev/null)" = "$$" ]; then
  if [ -e "$QS_CONFIG/application_default_credentials.json" ]; then
    echo "ADC is still in $QS_CONFIG: nothing removed; revoke it first" >&2
  elif ! qs_accounts=$(CLOUDSDK_CORE_CHECK_GCE_METADATA=false gcloud auth list --format='value(account)'); then
    echo "Could not list accounts: nothing removed" >&2
  elif [ -n "$qs_accounts" ]; then
    echo "Accounts are still signed in: nothing removed; revoke them first" >&2
  else
    [ "${GOOGLE_APPLICATION_CREDENTIALS-}" = "$QS_CONFIG/application_default_credentials.json" ] && unset GOOGLE_APPLICATION_CREDENTIALS
    rm -r -- "$QS_CONFIG" && unset CLOUDSDK_CONFIG QS_CONFIG
  fi
  unset qs_accounts
else
  echo "Not the directory this setup created: nothing removed"
fi
```

## Notes

- Roles: selecting a project needs no specific IAM role; creating a project needs the Project Creator role (`roles/resourcemanager.projectCreator`, containing `resourcemanager.projects.create`); enabling APIs needs the `serviceusage.services.enable` permission, for example through Service Usage Admin (`roles/serviceusage.serviceUsageAdmin`) or the Owner role (`roles/owner`) if you created the project.
- APIs to enable: Gemini Enterprise for Customer Experience API (`ces.googleapis.com`) and the Customer Experience Insights API (`contactcenterinsights.googleapis.com`; the console text calls it "Contact Center AI Insights API").
- Enabling Data Access audit logs for the Gemini Enterprise for Customer Experience API can be skipped for non-production agent applications; together with Versions they track design-time changes.
- Installing the gcloud CLI, authentication and the client library can be skipped if you won't use the API. If you use an external identity provider, sign in to the gcloud CLI with your federated identity first.
- In Cloud Shell you are already logged in to gcloud.
- The source says: "The `GOOGLE_APPLICATION_CREDENTIALS` environment variable must not be set in order for your application default credentials to be used by client libraries." This applies to the user-account credentials that `gcloud auth application-default login` creates: ADC searches the `GOOGLE_APPLICATION_CREDENTIALS` environment variable first, then the credential file created by `gcloud auth application-default login`, then the attached service account from the metadata server, so a set variable takes precedence over that login file. Unset the variable only when you want client libraries to use the `gcloud auth application-default login` credentials; if it points to a credential configuration you rely on (for example Workload Identity Federation), keep it set in your other shells: the dedicated-directory fence unsets it only in the setup shell, so that client libraries there use the new ADC. ADC in general is covered by the gcp-foundation skill.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/serviceusage (`roles/serviceusage.serviceUsageConsumer`; retrieved 2026-11-14)
- Source: https://docs.cloud.google.com/docs/authentication/application-default-credentials (ADC search order; retrieved 2026-11-14)
- If you created the project with your user account you have the Owner basic role, which allows calling any API for the project; the source does not present this as a recommendation, so prefer granting narrower roles to other principals.
- Added (not in the official docs): the dedicated directory. In gcloud 593.0.0, `_GetGlobalConfigDir` returns `CLOUDSDK_CONFIG` when it is set, else `~/.config/gcloud` (`%APPDATA%\gcloud` on Windows) (`lib/googlecloudsdk/core/config.py`), and the bundled google-auth 2.62.0 reads `os.environ[environment_vars.CLOUD_SDK_CONFIG_DIR]` (`CLOUDSDK_CONFIG`) in `get_config_path` and joins it with `application_default_credentials.json` in `get_application_default_credentials_path` (`lib/third_party/google/auth/_cloud_sdk.py`). The Node.js google-auth-library 11.3.4 also reads `process.env['CLOUDSDK_CONFIG']` before the default (`build/src/auth/googleauth.js`), while the Rust google-cloud-auth 1.19.0 `adc_path` uses `GOOGLE_APPLICATION_CREDENTIALS`, else `$HOME/.config/gcloud` or `%APPDATA%\gcloud` (`src/credentials.rs`). Run with an isolated `HOME` (no real login), `gcloud info` reported the new directory, `gcloud config set` wrote there, the bundled google-auth resolved the ADC path inside it, and the cleanup removed it while `$HOME/.config/gcloud` stayed unchanged (with `CLOUDSDK_CONFIG` set to an empty string, `gcloud info` reports `$HOME/.config/gcloud`, so the setup fence exports nothing unless the marked directory exists). A gcloud stub showed that the setup fence prints `Setup failed` and exports nothing when `mktemp` fails or prints an empty or nonexistent path, that the shell keeps running, that the guarded `gcloud init`, login and quota project blocks then call no gcloud command (also with an inherited `CLOUDSDK_CONFIG`), that the cleanup then runs no gcloud command, and that it removes nothing when `QS_CONFIG` is unset or differs, or when `CLOUDSDK_CONFIG` points to `$HOME/.config/gcloud` or to a directory without the marker. Running the setup fence again while its marked directory still exists printed `A previous setup is still active` and kept `QS_CONFIG` and `CLOUDSDK_CONFIG` unchanged; after the cleanup, a new run created a new directory. The marker holds the PID (`$$`) of the shell that ran the setup fence, and every guard also compares it with `$$`: a shell that inherited `QS_CONFIG` and `CLOUDSDK_CONFIG` (for example a child of a shell that ran the setup under `set -a`) treats the marker as foreign, so its guarded blocks, revoke and cleanup run nothing, and its setup fence unsets the inherited `QS_CONFIG` and creates its own directory. No fence runs its check inside a `( ... )` subshell, where `$$` stays the parent shell's PID. With a gcloud stub in bash 3.2, bash 5.3 and zsh 5.9, after a parent shell ran the setup under `set -a`, a child shell's guarded blocks, revoke and cleanup called no gcloud command and left the parent's directory in place, the child's setup created a new directory, and the parent's own revoke and cleanup still worked. Run in an interactive child `bash` or `zsh` that exits after the cleanup, the setup and cleanup left the parent shell's `CLOUDSDK_CONFIG` and `GOOGLE_APPLICATION_CREDENTIALS` unchanged.
- Added (not in the official docs): the setup fence also unsets gcloud's authentication overrides in the child shell, so gcloud uses the account signed in to the dedicated directory. gcloud 593.0.0 help (`gcloud topic startup`): "each gcloud property has a corresponding environment variable. They take the form: CLOUDSDK_SECTION_PROPERTY"; `gcloud topic configurations` describes `core/account` ("Account gcloud should use for authentication"), `auth/access_token_file` ("The credentials of the active account (if it exists) will be ignored."), `auth/impersonate_service_account` ("all API requests will be made as the given service account ... instead of the currently selected account") and `auth/disable_credentials` ("gcloud will not attempt to load any credentials"). `CLOUDSDK_AUTH_ACCESS_TOKEN` and the hidden `auth/credential_file_override` are not in the help; they are read in `lib/googlecloudsdk/core/credentials/store.py` ("If an access token, access token file, or credential file is set, just use that and ignore the active account and whatever is in the credential store.") and `lib/googlecloudsdk/core/properties/sections/auth.py`. With the real gcloud 593.0.0, `gcloud config get` returned the values of the first four variables before the setup fence and no account, token file or impersonation (and `auth/disable_credentials` `False`) after it; in bash 3.2, bash 5.3 and zsh 5.9 the fence removed all seven variables from the environment on success and left them on failure.
- Adapted from the official docs: `set-quota-project` runs only if `gcloud auth application-default login` succeeded (`&&`). `gcloud init`, `gcloud auth login`, `gcloud auth application-default login` and `set-quota-project` are wrapped in the same four checks as the cleanup (`QS_CONFIG` set, `CLOUDSDK_CONFIG` equal to it, marker file present, marker holding this shell's PID `$$`), because a failed setup fence ends with exit status 0 and the next blocks would otherwise write to the default or inherited gcloud configuration.
- Adapted from the official docs: the source's cleanup runs `gcloud auth revoke` "If you called `gcloud auth login`" and `gcloud auth application-default revoke` "If you called `gcloud auth application-default login`". The page runs both inside the same four checks as the cleanup and prints each result, without tracking which logins were made, and adds `--all` to `gcloud auth revoke` (gcloud 593.0.0 help: "Revoke credentials for all accounts.") because the cleanup refuses while any account is listed. With an isolated, empty configuration directory, gcloud 593.0.0's `gcloud auth revoke --all` exited with status 1 ("No credentials available to revoke.") and `gcloud auth application-default revoke` with status 0 ("Application Default Credentials have not been set up, nothing to revoke."). If the server rejects the ADC revoke, gcloud still deletes the file and exits 0 with "The credentials stored in: [{file}] are not revocable from the server but have been deleted from the file system." (`lib/surface/auth/application_default/revoke.py`), so `ADC revoke finished` does not prove a server-side revocation. For a user account the help says "If the revocation is successful, or if the token has already been revoked, this command removes the credential from the local machine."; it does not say whether revoking one token also ends other sessions of the same account and OAuth client.
- Added (not in the official docs): the cleanup's credential check. The ADC path is `os.path.join(config_path, _CREDENTIALS_FILENAME)` with `_CREDENTIALS_FILENAME = "application_default_credentials.json"` and `config_path` taken from `CLOUDSDK_CONFIG` (`get_application_default_credentials_path`, bundled google-auth, `lib/third_party/google/auth/_cloud_sdk.py`); gcloud's `config.ADCFilePath()` returns that path. `gcloud auth list` also lists the accounts of static credential providers (`AllAccountsWithUniverseDomains`, `lib/googlecloudsdk/core/credentials/store.py`); the only one registered is `GceCredentialProvider`, whose `GetAccounts` returns the metadata server's accounts only when the hidden property `core/check_gce_metadata` is true, so the cleanup sets `CLOUDSDK_CORE_CHECK_GCE_METADATA=false` for that one command and a Compute Engine VM's account does not block it (not run on a VM). With an isolated, empty configuration directory, `gcloud auth list --format='value(account)'` exited with status 0 and printed nothing on stdout or stderr. A gcloud stub in bash 3.2, bash 5.3 and zsh 5.9 showed that the cleanup removes nothing while the ADC file exists or an account is listed (after an ADC login, `gcloud init`, `gcloud auth login`, an init that signed in and then failed, or a failed revoke) or when `gcloud auth list` fails, and deletes the directory after the revokes succeeded or when no login was made. The non-empty `gcloud auth list` cases were run with the stub only. With the real gcloud 593.0.0 and an isolated `HOME` (no login), in the same three shells, the setup followed by the cleanup, and the setup followed by the revoke and the cleanup (`ADC revoke finished`, `Account revoke failed`), removed the directory and left `$HOME/.config/gcloud` unchanged.
- The source also shows Console steps and links to the client libraries page.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/quick/setup (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [quick-create-agent.md](./quick-create-agent.md)
- [cx-agent-studio.md](./cx-agent-studio.md)
