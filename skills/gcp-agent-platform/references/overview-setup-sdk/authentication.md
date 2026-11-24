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

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero). The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments, trace and environment (Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X GET \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     "https://iam.googleapis.com/v1/projects/PROJECT_ID/serviceAccounts" )
```

### Local development: service account impersonation

For a single command, add `--impersonate-service-account=SERVICE_ACCT_EMAIL` to that command. The command below instead writes the property to the active gcloud configuration, so every later gcloud command that uses that configuration impersonates the service account until you run `gcloud config unset auth/impersonate_service_account` (Notes; this needs Token Creator on the service account).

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

Adapted (not in the official docs): added `--project=PROJECT_ID` and `--condition=None` (Notes).

```bash
gcloud iam service-accounts add-iam-policy-binding SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com --project=PROJECT_ID --member="user:USER_EMAIL" --role=roles/iam.serviceAccountUser --condition=None
```

Adapted (not in the official docs): added `--project=PROJECT_ID` and `--scopes=https://www.googleapis.com/auth/cloud-platform` (Notes).

```bash
gcloud compute instances create INSTANCE_NAME --project=PROJECT_ID --zone=ZONE --service-account=SERVICE_ACCOUNT_EMAIL --scopes=https://www.googleapis.com/auth/cloud-platform
```

## Notes

- Access methods: client libraries authenticate with Application Default Credentials (ADC); the gcloud CLI (`gcloud ai`) uses the credentials of the principal you authenticate as, with service account impersonation when security policies prevent user accounts from having the required permissions; REST uses gcloud CLI credentials or ADC.
- API keys associate a call with a project for billing and quota without identifying the caller, and work only with API methods that support them. Agent Platform supports API keys for `generateContent` and `streamGenerateContent`. Source inconsistency: the API Keys docs say this of standard keys only; "An authorization key authenticates as a service account." ([api-keys.md](./api-keys.md)).
- Environments: local development uses user credentials for client libraries or third-party tools (ADC), user credentials for REST requests from the command line, or service account impersonation; on Google Cloud, attaching a service account to the compute resource is the preferred method; on-premises or on another cloud provider, workload identity federation is the preferred method.
- Roles used in the examples: Service Account Token Creator (`roles/iam.serviceAccountTokenCreator`, includes `iam.serviceAccounts.getAccessToken`, needed for impersonation); Create Service Accounts (`roles/iam.serviceAccountCreator`) and Project IAM Admin (`roles/resourcemanager.projectIamAdmin`) to create the service account and grant it roles; Service Account User (`roles/iam.serviceAccountUser`) for the principal that attaches the service account to resources.
- Impersonation for a local ADC file is supported only for the Go, Java, Node.js, and Python client libraries.
- Attach the service account when you create the resource; for most services you cannot add or replace it later (Compute Engine lets you attach one to a VM at any time).
- In production environments, do not grant the Owner, Editor, or Viewer roles; grant a predefined or custom role that meets your needs.
- The source also shows a PowerShell form of the REST request. Not in the official docs: the request tests the token on the IAM API (needs `iam.serviceAccounts.list`); to confirm Agent Platform access, send the `generateContent` request in [get-started-with-gemini-4.md](./get-started-with-gemini-4.md). If you use an external identity provider (IdP), sign in to the gcloud CLI with your federated identity first.
- IAM roles for Agent Platform: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control. General ADC, service account and Workload Identity Federation topics belong to the `gcp-foundation` skill.
- Not in the official docs: `--impersonate-service-account` applies to "this gcloud invocation" (gcloud 593.0.0 help); `gcloud config set` and `unset` act on the active configuration by default, and `gcloud auth application-default revoke` "deletes the local credential file" (same help). The unset command is from https://docs.cloud.google.com/sdk/docs/authorizing (retrieved 2026-11-24).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/authentication (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples pass `TOKEN` as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style"; `printf` is a shell builtin, `<(...)` needs bash or zsh). `--fail-with-body` needs curl 7.76.0 or later (same manual: "Added in 7.76.0."). `-q` comes first (`-q, --disable`: "If used as the first parameter on the command line, the curlrc config file is not read or used."), so a `.curlrc` `trace` line cannot log the headers. The subshell starts with `set +x` (no token tracing), `set +a` (an inherited `set -a` would export `TOKEN` to `curl`) and `unset` (drops an inherited `export TOKEN`). On gcloud 593.0.0, `log_http=false` still logged the token.
- Role scope (not in the official docs): grant Token Creator (impersonation) and Service Account User (attaching) on the service account (`SERVICE_ACCT_EMAIL`), not on the project; the `gcloud iam service-accounts add-iam-policy-binding` command grants only the latter (`gcp-foundation` skill, service account best practices). That command needs `iam.serviceAccounts.setIamPolicy`, as in Service Account Admin (`roles/iam.serviceAccountAdmin`). Other roles here are project-level, so they cover all its resources.
- Adapted from the official docs: added `--project=PROJECT_ID` to `gcloud iam service-accounts create`, `gcloud iam service-accounts add-iam-policy-binding` and `gcloud compute instances create`; without it they use the project of the active gcloud configuration (gcloud-wide flag, gcloud 593.0.0 help).
- Adapted from the official docs: added `--scopes=https://www.googleapis.com/auth/cloud-platform` to `gcloud compute instances create`. Compute Engine's default scopes do not include `cloud-platform`, and "an instance's access scopes determine the default OAuth scopes for requests made through the gcloud CLI and client libraries"; "The best practice is to set the full `cloud-platform` access scope on the instance, then control the service account's access using IAM roles." (https://docs.cloud.google.com/compute/docs/access/service-accounts, retrieved 2026-11-24). `--scopes=cloud-platform` is the alias that only the gcloud CLI recognizes (https://docs.cloud.google.com/compute/docs/access/create-enable-service-accounts-for-instances, retrieved 2026-11-24).
- Adapted from the official docs: added `--condition=None` to both grants (an unconditional binding); without it, gcloud 593.0.0 prompts (or fails non-interactively) when the policy has conditional bindings.

## Related

- [gcp-auth.md](./gcp-auth.md)
- [api-keys.md](./api-keys.md)
