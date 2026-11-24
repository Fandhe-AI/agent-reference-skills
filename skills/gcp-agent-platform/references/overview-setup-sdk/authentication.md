---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/authentication
---

# Authenticate to Agent Platform

How to authenticate programmatically to Agent Platform depending on the interface (client libraries, gcloud CLI, REST) and the environment (local development, on Google Cloud, on-premises or another cloud). After authentication, IAM governs authorization.

## Signature / Usage

### Local development: ADC for client libraries

```bash
gcloud init
```

```bash
gcloud auth application-default login
```

### Local development: REST with gcloud credentials

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X GET \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://iam.googleapis.com/v1/projects/PROJECT_ID/serviceAccounts" )
```

### Local development: service account impersonation

For a single command, add `--impersonate-service-account=SERVICE_ACCT_EMAIL` to that command. The command below instead writes the property to the active gcloud configuration, so every later gcloud command that uses that configuration impersonates the service account until you run `gcloud config unset auth/impersonate_service_account` (Notes).

```bash
gcloud config set auth/impersonate_service_account SERVICE_ACCT_EMAIL
```

Create a local ADC file with impersonation. Client libraries that find this file through ADC keep using it until you replace it or run `gcloud auth application-default revoke`, which deletes it:

```bash
gcloud auth application-default login --impersonate-service-account=SERVICE_ACCT_EMAIL
```

### On Google Cloud: create and attach a service account

Adapted (not in the official docs): added `--project=PROJECT_ID`, so the command does not use the active gcloud project (Notes).

```bash
gcloud iam service-accounts create SERVICE_ACCOUNT_NAME --project=PROJECT_ID
```

Adapted (not in the official docs): added `--condition=None` (Notes).

```bash
gcloud projects add-iam-policy-binding PROJECT_ID --member="serviceAccount:SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com" --role=ROLE --condition=None
```

Adapted (not in the official docs): added `--condition=None` (Notes).

```bash
gcloud iam service-accounts add-iam-policy-binding SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com --member="user:USER_EMAIL" --role=roles/iam.serviceAccountUser --condition=None
```

Adapted (not in the official docs): added `--project=PROJECT_ID`, so the command does not use the active gcloud project, and `--scopes=https://www.googleapis.com/auth/cloud-platform`, so the VM's default access scopes do not limit the token (Notes).

```bash
gcloud compute instances create INSTANCE_NAME --project=PROJECT_ID --zone=ZONE --service-account=SERVICE_ACCOUNT_EMAIL --scopes=https://www.googleapis.com/auth/cloud-platform
```

## Notes

- Access methods: client libraries authenticate with Application Default Credentials (ADC); the gcloud CLI (`gcloud ai`) uses the credentials of the principal you authenticate as, with service account impersonation when security policies prevent user accounts from having the required permissions; REST uses gcloud CLI credentials or ADC.
- API keys associate a call with a project for billing and quota without identifying the caller, and work only with API methods that support them. Agent Platform supports API keys for `generateContent` and `streamGenerateContent`.
- Environments: local development uses user credentials for client libraries or third-party tools (ADC), user credentials for REST requests from the command line, or service account impersonation; on Google Cloud, attaching a service account to the compute resource is the preferred method; on-premises or on another cloud provider, workload identity federation is the preferred method.
- Roles used in the examples: Service Account Token Creator (`roles/iam.serviceAccountTokenCreator`, includes `iam.serviceAccounts.getAccessToken`, needed for impersonation); Create Service Accounts (`roles/iam.serviceAccountCreator`) and Project IAM Admin (`roles/resourcemanager.projectIamAdmin`) to create the service account and grant it roles; Service Account User (`roles/iam.serviceAccountUser`) for the principal that attaches the service account to resources.
- Impersonation for a local ADC file is supported only for the Go, Java, Node.js, and Python client libraries.
- Attach the service account when you create the resource; for most services you cannot add or replace it later (Compute Engine lets you attach one to a VM at any time).
- In production environments, do not grant the Owner, Editor, or Viewer roles; grant a predefined or custom role that meets your needs.
- The source also shows a PowerShell form of the REST request. If you use an external identity provider (IdP), sign in to the gcloud CLI with your federated identity first.
- IAM roles for Agent Platform: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control. General ADC, service account and Workload Identity Federation topics belong to the `gcp-foundation` skill.
- Not in the official docs: `--impersonate-service-account` applies to "this gcloud invocation" (gcloud 593.0.0 help); `gcloud config set` and `unset` act on the active configuration by default, and `gcloud auth application-default revoke` "deletes the local credential file" (gcloud 593.0.0 command descriptions). The unset command is from https://docs.cloud.google.com/sdk/docs/authorizing (retrieved 2026-11-24).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/authentication (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs. Measured on gcloud 593.0.0 only: `log_http=false` still logged the token.
- Role scope (not in the official docs): the roles on this page are granted on the project unless stated otherwise, and project-level grants apply to all resources in the project.
- Adapted from the official docs: added `--project=PROJECT_ID` to `gcloud iam service-accounts create` and `gcloud compute instances create`; without it they use the project of the active gcloud configuration (gcloud-wide flag, gcloud 593.0.0 help).
- Adapted from the official docs: added `--scopes=https://www.googleapis.com/auth/cloud-platform` to `gcloud compute instances create`. Compute Engine's default scopes do not include `cloud-platform`, and "an instance's access scopes determine the default OAuth scopes for requests made through the gcloud CLI and client libraries"; "The best practice is to set the full `cloud-platform` access scope on the instance, then control the service account's access using IAM roles." (https://docs.cloud.google.com/compute/docs/access/service-accounts, retrieved 2026-11-24). `--scopes=cloud-platform` is the alias that only the gcloud CLI recognizes (https://docs.cloud.google.com/compute/docs/access/create-enable-service-accounts-for-instances, retrieved 2026-11-24).
- Adapted from the official docs: added `--condition=None` to both grants (an unconditional binding); without it, gcloud 593.0.0 prompts for a condition, or fails in non-interactive mode, when the policy has conditional bindings.

## Related

- [gcp-auth.md](./gcp-auth.md)
- [api-keys.md](./api-keys.md)
