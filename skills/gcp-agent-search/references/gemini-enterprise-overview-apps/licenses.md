---
source: https://docs.cloud.google.com/gemini/enterprise/docs/licenses
---

# Get licenses for Gemini Enterprise

How to buy a Gemini Enterprise (formerly Agentspace) subscription, distribute licenses to projects and locations, and assign them to users. The flow is procure (subscription for a billing account), distribute (licenses to projects and locations), assign (licenses to users, manually or automatically).

## Signature / Usage

### View subscription details (billing account license configs, `v1alpha`)

Adapted (not in the official docs): The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs. The header `X-Goog-User-Project` takes `QUOTA_PROJECT`, the project that is billed for quota (the source writes `PROJECT_NUMBER`, the same placeholder as the project number in the `licenseConfig` names of the assign call; see Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X GET \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "Content-Type: application/json" \
  -H "X-Goog-User-Project: QUOTA_PROJECT" \
  "https://discoveryengine.googleapis.com/v1alpha/billingAccounts/BILLING_ACCOUNT_ID/billingAccountLicenseConfigs" )
```

Sample output:

```text
{
  "billingAccountLicenseConfigs": [{
    "name": "billingAccounts/BILLING_ACCOUNT_ID/billingAccountLicenseConfigs/BILLING_ACCOUNT_LICENSE_CONFIG_ID",
    "licenseCount": "2",
    "licenseConfigDistributions": {"projects/PROJECT_NUMBER/locations/global/licenseConfigs/LICENSE_CONFIG_ID": "1"
    },
    "subscriptionName": "subscriptions/SUBSCRIPTION_NAME",
    "subscriptionTier": "SUBSCRIPTION_TIER",
    "subscriptionTerm": "SUBSCRIPTION_TERM",
    "startDate": ...,
    "endDate": ...,
    "state": "ACTIVE",
    "procurementEntitlementId": "...",
    "subscriptionDisplayName": "...",
    "geminiBundle": true
  }]
}
```

### Distribute licenses to a project (`v1alpha`)

This request has no `licenseConfigId`, so it creates a new license configuration; the source says "If you omit the `LICENSE_CONFIG_ID` from this API request, the API creates a new license configuration for the specified project number and location. To update an existing license configuration, you must include the `LICENSE_CONFIG_ID`." To add licenses to an existing distribution, use the next example, with `licenseConfigId` set to the last segment (`{license_config}`) of that distribution's key in `licenseConfigDistributions` of the billing account license config (`BillingAccountLicenseConfig.licenseConfigDistributions` in the `v1alpha` Discovery document: "The key is the full resource name of the LicenseConfig, such as `projects/{project}/locations/{location}/licenseConfigs/{license_config}`.").

Adapted (not in the official docs): the body is the first-distribution form without the source's `"licenseConfigId": "LICENSE_CONFIG_ID"` (see Notes). The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs. The header `X-Goog-User-Project` takes `QUOTA_PROJECT`, the project that is billed for quota (the source writes `PROJECT_NUMBER`, the same placeholder as the project number in the `licenseConfig` names of the assign call; see Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "Content-Type: application/json" \
  -H "X-Goog-User-Project: QUOTA_PROJECT" \
  -d '{
    "projectNumber": "TARGET_PROJECT_NUMBER",
    "location": "LOCATION",
    "licenseCount": LICENSE_COUNT
  }' \
  "https://ENDPOINT_LOCATION-discoveryengine.googleapis.com/v1alpha/billingAccounts/BILLING_ACCOUNT_ID/billingAccountLicenseConfigs/BILLING_ACCOUNT_LICENSE_CONFIG_ID:distributeLicenseConfig" )
```

### Add licenses to an existing project-level license configuration (`v1alpha`)

Adapted (not in the official docs): this is the source's body, with `"licenseConfigId": "LICENSE_CONFIG_ID"`. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs. The header `X-Goog-User-Project` takes `QUOTA_PROJECT`, the project that is billed for quota (the source writes `PROJECT_NUMBER`, the same placeholder as the project number in the `licenseConfig` names of the assign call; see Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "Content-Type: application/json" \
  -H "X-Goog-User-Project: QUOTA_PROJECT" \
  -d '{
    "projectNumber": "TARGET_PROJECT_NUMBER",
    "location": "LOCATION",
    "licenseCount": LICENSE_COUNT,
    "licenseConfigId": "LICENSE_CONFIG_ID"
  }' \
  "https://ENDPOINT_LOCATION-discoveryengine.googleapis.com/v1alpha/billingAccounts/BILLING_ACCOUNT_ID/billingAccountLicenseConfigs/BILLING_ACCOUNT_LICENSE_CONFIG_ID:distributeLicenseConfig" )
```

### Reclaim unassigned licenses (`v1alpha`)

Adapted (not in the official docs): The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs. The header `X-Goog-User-Project` takes `QUOTA_PROJECT`, the project that is billed for quota (the source writes `PROJECT_NUMBER`, the same placeholder as the project number in the `licenseConfig` names of the assign call; see Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "Content-Type: application/json" \
  -H "X-Goog-User-Project: QUOTA_PROJECT" \
  -d '{
    "licenseConfig": "projects/TARGET_PROJECT_NUMBER/locations/LOCATION/licenseConfigs/LICENSE_CONFIG_ID",
    "licenseCount": LICENSE_COUNT
  }' \
  "https://ENDPOINT_LOCATION-discoveryengine.googleapis.com/v1alpha/billingAccounts/BILLING_ACCOUNT_ID/billingAccountLicenseConfigs/BILLING_ACCOUNT_LICENSE_CONFIG_ID:retractLicenseConfig" )
```

### Assign licenses to users manually (`v1`)

Run the command by itself and type each value on its own line at the prompts, in this order: `USER_EMAIL_1`, `USER_EMAIL_2`; `jq` (required) encodes each one as a JSON string, and nothing is sent if a value is missing or empty, or if `jq` fails. When you paste, paste the command alone: lines pasted together with it are read as values. In a script run as `bash script.sh`, `read` reads the standard input of the script, not the next lines of the script (they run as commands, and with no input nothing is sent), so pass the 2 values on standard input, one per line in the order above (each value must be a single line: a value with a line break shifts the values after it, and input after the last value is not read; the last line must end with a newline, because `read` fails on a last line without one), for example `printf '%s\n' "$USER_EMAIL_1" "$USER_EMAIL_2" | bash script.sh`, or `bash script.sh <<'EOF'` followed by the 2 lines and a line `EOF`.

Adapted (not in the official docs): the request body is built with `printf '%s\n' ... | jq -Rn '[inputs] as [...] | {...}'` from the values read by one `IFS= read -r` per placeholder (`USER_EMAIL_1`, `USER_EMAIL_2`), rejected with `[ -n ... ]` when empty, and sent on standard input with `--data @-`, instead of putting `"USER_EMAIL_1"` and `"USER_EMAIL_2"` inside the single-quoted `-d '{...}'` argument, so an apostrophe, double quote or backslash in an address cannot break the shell quoting or the JSON. The `licenseConfig` values are `LICENSE_CONFIG_NAME`, the full resource name of the license configuration copied from the `licenseConfigDistributions` keys of the subscription details, instead of the source's `projects/PROJECT_NUMBER/locations/LOCATION/licenseConfigs/SUBSCRIPTION_ID` (see Notes); every other field is unchanged. `printf` is a shell builtin, so these values reach `jq` on standard input, not in its arguments (the process list). The body is built in its own step (`BODY=$(... | jq ...) &&`) and piped to `curl` with the `printf` builtin, so a `jq` error stops the command before `curl` runs. Also, the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs. Each `read` is preceded by `printf '%s: ' NAME >&2` (`(hidden)` before a secret read with `-s`), so the field name is shown as a prompt on standard error and never reaches standard output or the request body. The header `X-Goog-User-Project` takes `QUOTA_PROJECT`, the project that is billed for quota (the source writes `PROJECT_ID`, the same placeholder as the user store project in the URL; see Notes).

```bash
( set +x; set +a; unset TOKEN USER_EMAIL_1 USER_EMAIL_2 BODY; printf '%s: ' USER_EMAIL_1 >&2 && IFS= read -r USER_EMAIL_1 && printf '%s: ' USER_EMAIL_2 >&2 && IFS= read -r USER_EMAIL_2 &&
[ -n "$USER_EMAIL_1" ] && [ -n "$USER_EMAIL_2" ] &&
BODY=$(printf '%s\n' "$USER_EMAIL_1" "$USER_EMAIL_2" |
jq -Rn '[inputs] as [$user_email_1, $user_email_2] | {
   "inlineSource":{
      "userLicenses":[
         {
            "userPrincipal":$user_email_1,
            "licenseConfig":"LICENSE_CONFIG_NAME"
         },
         {
            "userPrincipal":$user_email_2,
            "licenseConfig":"LICENSE_CONFIG_NAME"
         }
      ],
      "updateMask": "userPrincipal,licenseConfig"
   },
   "deleteUnassignedUserLicenses":false
  }') &&
TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" |
curl -q --fail-with-body -X POST \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "Content-Type: application/json" \
  -H "X-Goog-User-Project: QUOTA_PROJECT" \
  "https://ENDPOINT_LOCATION-discoveryengine.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/userStores/default_user_store:batchUpdateUserLicenses" \
  --data @- )
```

### List the licenses (`v1`)

Adapted (not in the official docs): The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs. The header `X-Goog-User-Project` takes `QUOTA_PROJECT`, the project that is billed for quota (the source writes `PROJECT_ID`, the same placeholder as the user store project in the URL; see Notes).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X GET \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "Content-Type: application/json" \
  -H "X-Goog-User-Project: QUOTA_PROJECT" \
  "https://ENDPOINT_LOCATION-discoveryengine.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/userStores/default_user_store/userLicenses" )
```

Not in the official docs: `userLicenses.list` returns one page of user licenses; `pageSize` is "Optional. Requested page size. Server may return fewer items than requested. If unspecified, defaults to 100." If the response has `nextPageToken`, repeat the same request with the query parameter `pageToken` set to that value (`?pageToken=NEXT_PAGE_TOKEN`) until `nextPageToken` is absent ("If this field is omitted, there are no subsequent pages."; `discoveryengine` `v1` Discovery document).

### Remove users from a license (`v1`)

Run the command by itself and type each value on its own line at the prompts, in this order: `USER_EMAIL_1`, `USER_EMAIL_2`; `jq` (required) encodes each one as a JSON string, and nothing is sent if a value is missing or empty, or if `jq` fails. When you paste, paste the command alone: lines pasted together with it are read as values. In a script run as `bash script.sh`, `read` reads the standard input of the script, not the next lines of the script (they run as commands, and with no input nothing is sent), so pass the 2 values on standard input, one per line in the order above (each value must be a single line: a value with a line break shifts the values after it, and input after the last value is not read; the last line must end with a newline, because `read` fails on a last line without one), for example `printf '%s\n' "$USER_EMAIL_1" "$USER_EMAIL_2" | bash script.sh`, or `bash script.sh <<'EOF'` followed by the 2 lines and a line `EOF`.

Adapted (not in the official docs): the request body is built with `printf '%s\n' ... | jq -Rn '[inputs] as [...] | {...}'` from the values read by one `IFS= read -r` per placeholder (`USER_EMAIL_1`, `USER_EMAIL_2`), rejected with `[ -n ... ]` when empty, and sent on standard input with `--data @-`, instead of putting `"USER_EMAIL_1"` and `"USER_EMAIL_2"` inside the single-quoted `-d '{...}'` argument, so an apostrophe, double quote or backslash in an address cannot break the shell quoting or the JSON; every other field is unchanged. `printf` is a shell builtin, so these values reach `jq` on standard input, not in its arguments (the process list). The body is built in its own step (`BODY=$(... | jq ...) &&`) and piped to `curl` with the `printf` builtin, so a `jq` error stops the command before `curl` runs. Also, the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs. Each `read` is preceded by `printf '%s: ' NAME >&2` (`(hidden)` before a secret read with `-s`), so the field name is shown as a prompt on standard error and never reaches standard output or the request body. The header `X-Goog-User-Project` takes `QUOTA_PROJECT`, the project that is billed for quota (the source writes `PROJECT_ID`, the same placeholder as the user store project in the URL; see Notes).

```bash
( set +x; set +a; unset TOKEN USER_EMAIL_1 USER_EMAIL_2 BODY; printf '%s: ' USER_EMAIL_1 >&2 && IFS= read -r USER_EMAIL_1 && printf '%s: ' USER_EMAIL_2 >&2 && IFS= read -r USER_EMAIL_2 &&
[ -n "$USER_EMAIL_1" ] && [ -n "$USER_EMAIL_2" ] &&
BODY=$(printf '%s\n' "$USER_EMAIL_1" "$USER_EMAIL_2" |
jq -Rn '[inputs] as [$user_email_1, $user_email_2] | {
   "inlineSource":{
      "userLicenses":[
         {
            "userPrincipal":$user_email_1
         },
         {
            "userPrincipal":$user_email_2
         }
      ],
      "updateMask": "userPrincipal,licenseConfig"
   },
   "deleteUnassignedUserLicenses":true
  }') &&
TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" |
curl -q --fail-with-body -X POST \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "Content-Type: application/json" \
  -H "X-Goog-User-Project: QUOTA_PROJECT" \
  "https://ENDPOINT_LOCATION-discoveryengine.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/userStores/default_user_store:batchUpdateUserLicenses" \
  --data @- )
```

## Options / Props

### Request placeholders

| Name | Description |
|---|---|
| `QUOTA_PROJECT` | The project number or ID that you use to attribute billing and quota for the API call (`X-Goog-User-Project` header); you must have the Service Usage Consumer role (`roles/serviceusage.serviceUsageConsumer`) on it. For distribute and reclaim you can use `TARGET_PROJECT_NUMBER` if you enabled Discovery Engine on that project; for the user license calls the source uses the project of the user store (`PROJECT_ID`). Renamed from the source's `PROJECT_NUMBER` / `PROJECT_ID` in the header (see Notes). |
| `PROJECT_ID` | The ID of the project whose user store (`userStores/default_user_store`) you assign, list or remove licenses in (user license calls, request URL). |
| `PROJECT_NUMBER` | In the sample output and in the `license_config` CSV column, the number of the project that owns the license configuration (the project that the licenses were distributed to). |
| `BILLING_ACCOUNT_ID` | ID of your Google Cloud billing account. |
| `BILLING_ACCOUNT_LICENSE_CONFIG_ID` | The Billing Account License Config ID, found in the subscription detail. |
| `ENDPOINT_LOCATION` | The multi-region for your API request: `us` for the US multi-region, `eu` for the EU multi-region, `global` for the Global location. |
| `LOCATION` | The location of the resource that the call operates on: in distribute, the `location` of the license configuration to create or update in `TARGET_PROJECT_NUMBER`; in reclaim, the location in the license configuration's name; in the user license calls, the location of the user store in the URL. `global`, `us` or `eu` (see Notes). |
| `TARGET_PROJECT_NUMBER` | The project number you want to distribute licenses to, or reclaim licenses from (the project where you allocated the licenses). |
| `LICENSE_COUNT` | The number of licenses to distribute or reclaim. |
| `LICENSE_CONFIG_ID` | The ID of an existing project-level license configuration, the last segment of a key in the `licenseConfigDistributions` field of the subscription details. Optional for distribute: if you omit it, the API creates a new license configuration for the specified project number and location; to update an existing one you must include it. Required for reclaim. |
| `LICENSE_CONFIG_NAME` | The full resource name of the license configuration to assign, copied unchanged from a key of `licenseConfigDistributions` in the subscription details (form `projects/{project}/locations/{location}/licenseConfigs/{license_config}`); take the key whose project and location are those of the user store, because licenses are specific to a project and a location (see Notes). Added; the source builds the name from `PROJECT_NUMBER`, `LOCATION` and `SUBSCRIPTION_ID`. |
| `USER_EMAIL` | The email address of the user to add to or remove from the license (`USER_EMAIL_1`, `USER_EMAIL_2`). |

### Subscription states

| State | Description |
|---|---|
| Not started | Purchased but not yet active. You can distribute licenses, but users assigned them can't access Gemini Enterprise until the subscription becomes active. |
| Active | Users who have a license in this subscription can access Gemini Enterprise. |
| Deactivating | Licenses are ending early. Users keep access for a grace period of one week; after that the licenses become Expired. |
| Expired | Users lose access when the subscription term ends or when licenses move from Deactivating to Expired. |

### Custom role permissions (instead of Billing Account Administrator)

| Resource | Service | Permissions |
|---|---|---|
| Cloud Billing account | Cloud Billing | `billing.billingAccountPrices.list` |
| Cloud Billing account | Consumer Procurement | `consumerprocurement.orders.get` `consumerprocurement.orders.place` `consumerprocurement.licensePools.assign` `consumerprocurement.licensePools.unassign` `consumerprocurement.licensePools.enumerateLicensedUsers` |
| Cloud Billing account | Discovery Engine | `discoveryengine.billingAccountLicenseConfigs.distribute` `discoveryengine.billingAccountLicenseConfigs.get` `discoveryengine.billingAccountLicenseConfigs.list` `discoveryengine.billingAccountLicenseConfigs.retract` |
| Project | Discovery Engine | `discoveryengine.licenseConfigs.create` `discoveryengine.licenseConfigs.get` `discoveryengine.licenseConfigs.list` `discoveryengine.licenseConfigs.update` `discoveryengine.projects.get` `discoveryengine.projects.provision` `discoveryengine.projects.reportConsentChange` `discoveryengine.userStores.batchUpdateUserLicenses` `discoveryengine.userStores.listUserLicenses` |
| Project | Resource Manager | `resourcemanager.projects.get` `resourcemanager.projects.list` |
| Project | Service Usage | `serviceusage.services.get` `serviceusage.services.list` |

### Exported user CSV columns (up to 1,000,000 user records)

| Column name | Description |
|---|---|
| `user_principal` | The email address of the user. |
| `license_config` | Full resource name of the user's assigned subscription (for example `projects/PROJECT_NUMBER/locations/LOCATION/licenseConfigs/LICENSE_CONFIG_ID`); the ID corresponds to the Gemini Enterprise edition (for example Standard or Plus). |
| `assignment_time` | Timestamp (UTC) when an administrator assigned the license. |
| `last_login_time` | Timestamp (UTC) when the user last signed in. |
| `license_assignment_state` | `ASSIGNED`: the user has an assigned license. `NO_LICENSE`: no license assigned, or an existing one removed. `BLOCKED`: a policy or administrator blocks the user from receiving a license. |

### Troubleshoot export issues

| Issue | Resolution |
|---|---|
| The **Export all users** button is hidden | Make sure that you assigned licenses to users in the selected multi-region. If no users have assigned licenses, the **Export all users** button doesn't appear. |
| The export request fails with a limit-exceeded error | If your user list exceeds the export limit of 1,000,000 users, the Google Cloud console rejects the export request and displays a limit-exceeded error message. |
| The export request fails with a permission denied error | Make sure that your account has the Gemini Enterprise Admin role (`roles/discoveryengine.agentspaceAdmin`), which includes the required `discoveryengine.userStores.listUserLicenses` permission. |

## Notes

- Licenses are specific to a Google Cloud project and a location: users who need an app in both the US and global multi-regions of one project need two separate licenses. Subscriptions are specific to a billing account.
- Required roles: the Gemini Enterprise Admin role (`roles/discoveryengine.agentspaceAdmin`) on the project; to purchase and manage subscriptions, on the Cloud Billing account either Billing Account Administrator (`roles/billing.admin`) or both Consumer Procurement Order Administrator (`roles/consumerprocurement.orderAdmin`) and Billing Account Viewer (`roles/billing.viewer`), plus Service Usage Consumer (`roles/serviceusage.serviceUsageConsumer`) on the project. Users to be licensed need at least the Gemini Enterprise User role (`roles/discoveryengine.agentspaceUser`): granted at the project level, it opens all apps in that project; to restrict a user to specific apps, grant the Gemini Enterprise Restricted User role (`roles/discoveryengine.agentspaceRestrictedUser`) on the project and the Gemini Enterprise User role on each app they need (the iam-policy-for-apps page of the gemini-enterprise-agents-admin category; https://docs.cloud.google.com/gemini/enterprise/docs/iam-policy-for-apps).
- Console purchase enforces an automatic seat quantity cap that depends on your Cloud Billing account; for more seats or when the maximum-seat error appears, contact Google Cloud sales for an offline order or an allowlist exemption. Standard, Plus and Pay-as-you-go can be bought in the console; subscriptions are monthly or year-long and can renew automatically. Pay-as-you-go licenses can be distributed only to projects linked to the owning billing account; Standard or Plus licenses can go to projects linked to any billing account.
- Cancel a subscription by turning off auto renewal; it stays active until the term ends and Google might charge you until that date.
- Reclaiming licenses (delete a distribution row or lower its count) is limited to once per day.
- Removing a license immediately removes the user's access. `deleteUnassignedUserLicenses` set to `true` deletes the user license instead of leaving it unassigned (the Discovery document: by default `false` updates it to unassigned state). The remove-users example is destructive; try it with a test user first.
- The host pattern `ENDPOINT_LOCATION-discoveryengine.googleapis.com` is the source's; the Discovery documents also list a `us` regional endpoint `https://discoveryengine.us.rep.googleapis.com/`.
- API versions: the `billingAccountLicenseConfigs` get / list calls exist only in `v1alpha`; `distributeLicenseConfig` and `retractLicenseConfig` exist in `v1`, `v1beta` and `v1alpha` but the source uses `v1alpha`; `batchUpdateUserLicenses` and `userLicenses` are used with `v1`. `LICENSE_COUNT` is unquoted in the source JSON bodies (int64).
- The sample output is a fragment (`...` placeholders), so it is tagged `text`. Auto-assignment: when a user without a manual license signs in, a license is taken from the chosen subscription; with no licenses left the user sees a no-access message. "Automatically update expired license" moves users with expired licenses; a previously blocked user gets access within 30 minutes after a new license. Console export (Manage users, select the multi-region, **Export all users**) takes up to 2.5 minutes.
- The source also shows Console steps, FAQs and prepaid-credit purchase steps.
- Source inconsistency (global host): for `ENDPOINT_LOCATION` = `global`, the Gemini Enterprise pages on app IAM policies and ADK / A2A agent registration show example commands with `https://global-discoveryengine.googleapis.com/...`, while the streamAssist page says "If your app resides in the `global` location, omit the location prefix from the hostname (`discoveryengine.googleapis.com`)." The `discoveryengine` `v1` / `v1beta` / `v1alpha` Discovery documents give the `rootUrl` `https://discoveryengine.googleapis.com/`. Both forms are kept as written. `ENDPOINT_LOCATION` (or the `LOCATION` prefix of the host) sets only the hostname; the `locations/...` segment of the resource path is a separate value.
- Corrected from the official docs: the source's assign and remove commands write `"userPrincipal":"USER_EMAIL_1"` and `"userPrincipal":"USER_EMAIL_2"` inside the single-quoted `curl -d '{...}'` body. An address that contains an apostrophe ends the shell quoting, and `"` or `\` breaks the JSON, so the addresses are read with `IFS= read -r`, passed to `jq -Rn` on standard input by the `printf` builtin (not as arguments) and sent with `--data @-` (`man jq` 1.7.1: `--raw-input / -R` "each line of text is passed to the filter as a string"; `inputs` "Outputs all remaining inputs, one by one.").
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. The command runs in a subshell that starts with `set +x`, so `set -x` tracing does not print the token, and `TOKEN` does not stay in the calling shell. `unset` at its start also drops an `export` of the variables it sets in the calling shell, so their values are not put in the environment of `curl` and the other commands.
- Corrected from the official docs: the source's assign command writes `"licenseConfig":"projects/PROJECT_NUMBER/locations/LOCATION/licenseConfigs/SUBSCRIPTION_ID"` and defines `SUBSCRIPTION_ID` as "the ID of your Gemini Enterprise subscription". In the `discoveryengine` Discovery documents (`v1`, `v1alpha`) `UserLicense.licenseConfig` is "The full resource name of the Subscription(LicenseConfig) assigned to the user" and `LicenseConfig.name` has the format `projects/{project}/locations/{location}/licenseConfigs/{license_config}`; in `v1alpha` the `licenseConfigDistributions` keys of `BillingAccountLicenseConfig` are such names. The last segment is therefore the `LicenseConfig` ID, which this page calls `LICENSE_CONFIG_ID` and reads from `licenseConfigDistributions`; the source's own `license_config` field description also writes `licenseConfigs/LICENSE_CONFIG_ID`. The assign example takes the whole name as `LICENSE_CONFIG_NAME`: the `v1alpha` `BillingAccountLicenseConfig.licenseConfigDistributions` field is "A map of LicenseConfig names to the number of licenses distributed to each. The key is the full resource name of the LicenseConfig, such as `projects/{project}/locations/{location}/licenseConfigs/{license_config}`.", so a key copied unchanged already carries the project and location of the distributed license configuration.
- Adapted from the official docs: the source's distribute example always sends `licenseConfigId`. This page splits it into two examples: the first omits it (a new license configuration) and the second ("Add licenses to an existing project-level license configuration") keeps the source's body. `DistributeLicenseConfigRequest.licenseConfigId` (`v1alpha` Discovery) is "Optional. Distribute seats to this license config instead of creating a new one. If not specified, a new license config will be created from the billing account license config."
- Corrected from the official docs: the source writes `X-Goog-User-Project: PROJECT_NUMBER` in the subscription and distribute / reclaim calls and also `projects/PROJECT_NUMBER/...` in the assign call's `licenseConfig` names, and `X-Goog-User-Project: PROJECT_ID` with the same `PROJECT_ID` as the user store URL. It defines `PROJECT_NUMBER` for the header as "the project number or ID that you use to attribute billing and quota for this API call" (with "You can use `TARGET_PROJECT_NUMBER` if you enabled Discovery Engine on that project." for distribute and reclaim) and, for the assign call, as "the number of your Google Cloud project". The quota project can differ from the project that owns the license configuration, so the header placeholder is renamed `QUOTA_PROJECT` in every command.
- Corrected from the official docs: the source defines `LOCATION` as "the multi-region of your data store: `global`, `us`, or `eu`." for the distribute and reclaim calls and as "the multi-region of your data store: `global`, `us` or `eu`" for the user license calls (the subscription details call has no `LOCATION`). In the `discoveryengine` Discovery documents the value is the location of the resource operated on: `DistributeLicenseConfigRequest.location` (`v1alpha`) is "Required. The target GCP project region to distribute the license config to.", `RetractLicenseConfigRequest.licenseConfig` is "Full resource name of LicenseConfig. Format: `projects/{project}/locations/{location}/licenseConfigs/{license_config_id}`.", and `batchUpdateUserLicenses` (`v1`) takes "The parent UserStore resource name, format: `projects/{project}/locations/{location}/userStores/{user_store_id}`.". `LOCATION` is described per call accordingly.
- Adapted from the official docs: the commands that read values print each field name as a prompt on standard error (`printf '%s: ' NAME >&2`, `(hidden)` for a secret read with `-s`) before each `read`; the source commands take no input.
- Not in the official docs: the paging sentence after the `userLicenses.list` example (repeat with `pageToken` while the response has `nextPageToken`) is added here; the source calls the list once. Field names and descriptions are from the `discoveryengine` `v1` Discovery document (`userStores.userLicenses.list`, `ListUserLicensesResponse.nextPageToken`).
- Source: https://docs.cloud.google.com/gemini/enterprise/docs/licenses (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: every `curl` call starts with `-q`, because the curl manual says for `-q, --disable` "If used as the first parameter on the command line, the curlrc config file is not read or used." (`man curl`, curl 8.7.1); without it, a `trace` or `trace-ascii` line in `.curlrc` writes the request headers, including the token or API key, to a file (checked with curl 8.7.1 against a local 127.0.0.1 server).
- Adapted from the official docs: the subshell starts with `set +a` because it inherits `set -a` from the calling shell. With it on, in bash "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands." (`man bash`, GNU bash 5.3.9), and in zsh "All parameters subsequently defined are automatically exported." (`ALL_EXPORT`, `man zshoptions`, zsh 5.9), so `TOKEN`, `API_KEY` or `BODY` would reach the environment of `curl` and `jq`.

## Related

- [editions.md](./editions.md)
- [create-app.md](./create-app.md)
