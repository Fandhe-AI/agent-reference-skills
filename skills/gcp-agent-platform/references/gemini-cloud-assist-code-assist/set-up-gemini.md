---
source: https://docs.cloud.google.com/cloud-assist/set-up-gemini
---

# Set Up Gemini Cloud Assist

An administrator must complete initial setup for a project or a folder before team members can use Gemini Cloud Assist (Preview). Project setup can use the console, gcloud or the REST API; folder setup is console only.

## Signature / Usage

Caution (from the source): Gemini Cloud Assist can store data in any Google Cloud data center globally. You shouldn't enable the Gemini Cloud Assist API for projects that have data residency or [customer-managed encryption key](https://docs.cloud.google.com/kms/docs/cmek) requirements.

### Enable APIs and grant roles with gcloud (project)

```bash
gcloud services enable geminicloudassist.googleapis.com --project PROJECT_ID
```

```text
Waiting for async operation operations/acf.2e2fcfce-8327-4984-9040-a67777082687 to complete...
Operation finished successfully.
```

Adapted (not in the official docs): grants only if all five APIs enable (`&&`); added `--condition=None` (Notes).

```bash
gcloud services enable geminicloudassist.googleapis.com cloudasset.googleapis.com designcenter.googleapis.com appoptimize.googleapis.com apphub.googleapis.com --project PROJECT_ID &&
gcloud projects add-iam-policy-binding PROJECT_ID \
  --member=PRINCIPAL --role=roles/geminicloudassist.user --condition=None
```

Repeat the grant for `roles/cloudasset.viewer`.

### Enable the API and grant roles with REST (project)

This enables only `geminicloudassist.googleapis.com`; also enable `cloudasset`, `designcenter`, `appoptimize` and `apphub` (`.googleapis.com`), as the gcloud step above does (not in the official docs for the REST steps).

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell. The URL uses `PROJECT_NUMBER`, which `gcloud projects describe PROJECT_ID --format='value(projectNumber)'` prints (Notes). It then reads the returned operation until `done` (up to 60 reads, 5 s apart) and stops on `error` (Notes).

```bash
( set +x; set +a; unset TOKEN OP NAME
api() { curl -q -sS --fail-with-body --max-time 30 -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") "$@"; }
fail() { printf '%s\n' "${OP:-enable failed}" >&2; exit 1; }
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || fail
OP=$(api -X POST "https://serviceusage.googleapis.com/v1/projects/PROJECT_NUMBER/services/geminicloudassist.googleapis.com:enable") || fail
NAME=$(printf '%s' "$OP" | jq -er '.name | select(test("^operations/[^/?#\\s]+\\z"))') || fail
i=0
until printf '%s' "$OP" | jq -e '.done == true' >/dev/null 2>&1; do
  i=$((i + 1)); [ "$i" -le 60 ] || { OP="enable timed out"; fail; }
  sleep 5; OP=$(api "https://serviceusage.googleapis.com/v1/$NAME") || fail
done
printf '%s' "$OP" | jq -e '.error == null' >/dev/null || fail )
```

Request body for `getIamPolicy`, saved as `GET_POLICY_JSON_FILE`:

```json
{
  "options": {
    "requestedPolicyVersion": 3
  }
}
```

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell. The source's `JSON_FILE_NAME` is split into two names because the two requests take different bodies (Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST --data-binary @GET_POLICY_JSON_FILE \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "Content-Type: application/json" \
  "https://cloudresourcemanager.googleapis.com/v1/projects/PROJECT_ID:getIamPolicy" )
```

Copy the policy returned by `getIamPolicy` to a new file, `CURRENT_POLICY_JSON_FILE`, then build `SET_POLICY_JSON_FILE` from it. This keeps the fetched `etag`, `version` and every other field inside `policy`: `{"policy": {"version": ..., "etag": "...", "bindings": [...]}}`.

Adapted (not in the official docs): the source does not build this file or show the `policy` wrapper; the command fails if the copied policy has no `etag`, and does not overwrite an existing `SET_POLICY_JSON_FILE`, which holds your edits; use a new name to rebuild (Notes).

```bash
set_policy=$(jq -e 'if (.etag | type == "string" and length > 0) then {policy: .} else error("no etag in policy") end' CURRENT_POLICY_JSON_FILE) &&
(set -C; printf '%s\n' "$set_policy" > SET_POLICY_JSON_FILE)
```

In `.policy.bindings` of `SET_POLICY_JSON_FILE`, for each role below, add `PRINCIPAL` to the `members` of an existing binding for that role that has no `condition`; if there is none, add the binding as shown. Leave bindings that have a `condition` unchanged:

```text
{
  "role": "roles/geminicloudassist.user",
  "members": [
    "PRINCIPAL"
  ]
},
{
  "role": "roles/cloudasset.viewer",
  "members": [
    "PRINCIPAL"
  ]
}
```

Apply the updated policy with `setIamPolicy`. It replaces the project's whole allow policy, so try it in a disposable project first. The request body must wrap the policy in a `policy` object (see Notes):

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell. It first reads `services:batchGet` for `PROJECT_ID` and writes nothing unless all five APIs are `ENABLED` and the file has `policy.etag` and a `policy.bindings` array (Notes).

```bash
( set +x; set +a; unset TOKEN N R; Q=
jq -e '(.policy.etag | type == "string" and length > 0) and (.policy.bindings | type == "array")' SET_POLICY_JSON_FILE >/dev/null ||
{ echo "SET_POLICY_JSON_FILE needs policy.etag and policy.bindings" >&2; exit 1; }
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
N=$(gcloud projects describe PROJECT_ID --format='value(projectNumber)') &&
case "$N" in ""|*[^0-9]*) false ;; esac &&
for s in apphub appoptimize cloudasset designcenter geminicloudassist; do Q="$Q&names=projects/$N/services/$s.googleapis.com"; done &&
R=$(curl -q -sS --fail-with-body --max-time 30 -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  "https://serviceusage.googleapis.com/v1/projects/$N/services:batchGet?${Q#&}") &&
printf '%s' "$R" | jq -e --arg q "$Q" '[.services[]? | select(.state == "ENABLED") | "&names=" + .name] | sort | add == $q' >/dev/null ||
{ echo "APIs not all ENABLED" >&2; exit 1; }
curl -q --fail-with-body -X POST --data-binary @SET_POLICY_JSON_FILE \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "Content-Type: application/json" \
  "https://cloudresourcemanager.googleapis.com/v1/projects/PROJECT_ID:setIamPolicy" )
```

## Notes

- Important: projects added to a configured folder later do not automatically have Gemini Cloud Assist enabled; enable it for each new project.
- At folder level, API enablement applies to all existing projects in the folder; block exceptions with the "Restrict Resource Service Usage" organization policy constraint on those projects.
- Adapted from the official docs: the source does not poll the long-running operation that `services:enable` returns. The example reads `GET https://serviceusage.googleapis.com/v1/{+name}` (`serviceusage.operations.get`) unless the response is already `done`. Before `setIamPolicy` it reads `serviceusage.services.batchGet` (`parent` is `projects/123`, at most 30 `names`) and requires exactly the five `name`s with `state` `ENABLED`. Needs `jq`.
- Adapted from the official docs: the build step uses `set -C` so that a rerun cannot erase edits already made in `SET_POLICY_JSON_FILE`.
- The source says to copy the project's IAM policy to a JSON file, add the two role bindings and POST that file to `setIamPolicy`. The Resource Manager v1 Discovery document (`cloudresourcemanager.v1`) defines the `projects.setIamPolicy` request body as `SetIamPolicyRequest` with the fields `policy` and `updateMask`, so the file must contain `{"policy": {...}}` with the edited policy (including its `etag`) inside `policy`; the source does not show this wrapper. `getIamPolicy` takes `GetIamPolicyRequest` with `options` (the `requestedPolicyVersion` body above).
- Adapted from the official docs: the source names both request files `JSON_FILE_NAME`, each "the path for the JSON file that you created in the previous step"; the examples use `GET_POLICY_JSON_FILE` for the `options` body and `SET_POLICY_JSON_FILE`, built from the fetched policy, for the `policy` body. `Policy.etag` (`cloudresourcemanager.v1`): "If you use IAM Conditions, you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost." The file check is not from the docs; it does not compare the file with the current policy.
- Required APIs: `geminicloudassist.googleapis.com` (enabling it also enables the Gemini for Google Cloud API, `cloudaicompanion.googleapis.com`), plus `cloudasset.googleapis.com`, `designcenter.googleapis.com`, `appoptimize.googleapis.com` and `apphub.googleapis.com`. Roles to grant: Gemini Cloud Assist User (`roles/geminicloudassist.user`) and Cloud Asset Viewer (`roles/cloudasset.viewer`).
- Folder setup is console only; the gcloud CLI and the API can't set up folders. In folder setup, grant the same two roles on the folder. For applications in a folder, also enable application management at the folder level (this creates a management project linked to a billing account) and grant the same roles on the management project.
- If the organization uses custom constraints, check the "Permissions required for chat" section of the IAM requirements page so chat is not blocked.
- The source also shows Console steps for project and folder setup and links to optional "recommended APIs".
- Optional: configure project settings at https://docs.cloud.google.com/gemini/docs/admin-settings
- The source first shows `gcloud services enable geminicloudassist.googleapis.com` without `--project` (the current gcloud configuration's project), then the form with `--project PROJECT_ID` "in a different Google Cloud project"; only the `--project` form is kept.
- Source: https://docs.cloud.google.com/cloud-assist/set-up-gemini (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: a failed enable stops the grant (`&&`). Added `--condition=None`. In non-interactive mode gcloud 593.0.0 rejects a binding without `--condition` on a policy that has conditions (`iam_util.py`); its help says "When the condition is explicitly specified as None (--condition=None), a binding without a condition is added."
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`. The `services.enable` URL had `PROJECT_ID`; the Service Usage v1 Discovery describes `name` with "An example name would be: `projects/123/services/serviceusage.googleapis.com` where `123` is the project number.", so the example uses `PROJECT_NUMBER`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs. Measured on gcloud 593.0.0 only: `log_http=false` still logged the token.
- Role scope (not in the official docs): the roles on this page are granted on the project unless stated otherwise, and project-level grants apply to all resources in the project.

## Related

- [iam-requirements.md](./iam-requirements.md)
- [overview.md](./overview.md)
- [chat-panel.md](./chat-panel.md)
