---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-enable-control-plane-access
---

# Enable control plane access for Apigee hybrid (v1.17)

Step 8 of the Apigee hybrid v1.17 installation: grant the Synchronizer and analytics publisher service accounts access to the control plane with the `updateControlPlaneAccess` API so the runtime plane and the management plane can communicate.

## Signature / Usage

`PROJECT_ID` is your Google Cloud project ID.

### Get an authorization token (Apigee Organization Admin role)

Check the roles assigned to your account (the output should include `roles/apigee.admin`):

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud projects get-iam-policy "${PROJECT_ID}"  \
  --flatten="bindings[].members" \
  --format='table(bindings.role)' \
  --filter="bindings.members:your_account_email"
```

If you are not the owner of the Google Cloud project that is associated with your Apigee hybrid organization, be sure that your Google Cloud user account has the `roles/apigee.admin` (Apigee Organization Admin) role. If it does not, add the role to your user account:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud projects add-iam-policy-binding "${PROJECT_ID}" \
  --member user:your_account_email \
  --role roles/apigee.admin
```

Linux / MacOS:

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
export TOKEN="$(gcloud auth print-access-token)"
```

### Enable Synchronizer access

Get the service account email (production uses `apigee-synchronizer`; non-production uses `apigee-non-prod`):

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud iam service-accounts list --project "${PROJECT_ID}" --filter "apigee-synchronizer"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud iam service-accounts list --project "${PROJECT_ID}" --filter "apigee-non-prod"
```

For a non-production installation, put `serviceAccount:apigee-non-prod@${PROJECT_ID}.iam.gserviceaccount.com` in the request body in place of the `apigee-synchronizer` account.

Call `updateControlPlaneAccess` (no data residency):

Adapted (not in the official docs): the service account emails use `${PROJECT_ID}` instead of `${ORG_NAME}`, because the service accounts are created in your Google Cloud project.

```bash
curl -X PATCH -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type:application/json" \
  "https://apigee.googleapis.com/v1/organizations/${ORG_NAME}/controlPlaneAccess?update_mask=synchronizer_identities" \
  -d "{\"synchronizer_identities\": [\"serviceAccount:apigee-synchronizer@${PROJECT_ID}.iam.gserviceaccount.com\"]}"
```

Data residency:

Adapted (not in the official docs): the service account emails use `${PROJECT_ID}` instead of `${ORG_NAME}`, because the service accounts are created in your Google Cloud project.

```bash
curl -X PATCH -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type:application/json" \
  "https://$CONTROL_PLANE_LOCATION-apigee.googleapis.com/v1/organizations/${ORG_NAME}/controlPlaneAccess?update_mask=synchronizer_identities" \
  -d "{\"synchronizer_identities\": [\"serviceAccount:apigee-synchronizer@${PROJECT_ID}.iam.gserviceaccount.com\"]}"
```

Verify (no data residency, then data residency):

```bash
curl -X GET -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type:application/json" \
  "https://apigee.googleapis.com/v1/organizations/${ORG_NAME}/controlPlaneAccess"
```

Adapted (not in the official docs): the host uses the variable `${CONTROL_PLANE_LOCATION}`; the source writes the literal text `CONTROL_PLANE_LOCATION` in this command, while its PATCH calls use `$CONTROL_PLANE_LOCATION`.

```bash
curl -X GET -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type:application/json" \
  "https://${CONTROL_PLANE_LOCATION}-apigee.googleapis.com/v1/organizations/${ORG_NAME}/controlPlaneAccess"
```

The output should look similar to the following:

```json
{
  "synchronizerIdentities": [
    "serviceAccount:apigee-synchronizer@YOUR_ORG_NAME.iam.gserviceaccount.com"
  ]
}
```

### Enable analytics publisher access

Get the service account emails (production: `apigee-runtime`, `apigee-mart`, and `apigee-mint-task-scheduler` if you enable Monetization for Apigee hybrid; non-production: `apigee-non-prod`):

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud iam service-accounts list --project "${PROJECT_ID}" --filter "apigee-runtime OR apigee-mart OR apigee-mint-task-scheduler"
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud iam service-accounts list --project "${PROJECT_ID}" --filter "apigee-non-prod"
```

For a non-production installation, the list holds only `serviceAccount:apigee-non-prod@${PROJECT_ID}.iam.gserviceaccount.com`.

No data residency: enable permissions for the runtime and MART service accounts:

Adapted (not in the official docs): the service account emails use `${PROJECT_ID}` instead of `${ORG_NAME}`, because the service accounts are created in your Google Cloud project.

```bash
curl -X PATCH -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type:application/json" \
  "https://apigee.googleapis.com/v1/organizations/$ORG_NAME/controlPlaneAccess?update_mask=analytics_publisher_identities" \
  -d "{\"analytics_publisher_identities\": [\"serviceAccount:apigee-mart@${PROJECT_ID}.iam.gserviceaccount.com\",\"serviceAccount:apigee-runtime@${PROJECT_ID}.iam.gserviceaccount.com\"]}"
```

No data residency, with Monetization for Apigee hybrid (adds the mint task scheduler account):

Adapted (not in the official docs): the service account emails use `${PROJECT_ID}` instead of `${ORG_NAME}`, because the service accounts are created in your Google Cloud project.

```bash
curl -X PATCH -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type:application/json" \
  "https://apigee.googleapis.com/v1/organizations/$ORG_NAME/controlPlaneAccess?update_mask=analytics_publisher_identities" \
  -d "{\"analytics_publisher_identities\": [\"serviceAccount:apigee-mart@${PROJECT_ID}.iam.gserviceaccount.com\",\"serviceAccount:apigee-runtime@${PROJECT_ID}.iam.gserviceaccount.com\",\"serviceAccount:apigee-mint-task-scheduler@${PROJECT_ID}.iam.gserviceaccount.com\"]}"
```

Data residency:

Adapted (not in the official docs): the service account emails use `${PROJECT_ID}` instead of `${ORG_NAME}`, because the service accounts are created in your Google Cloud project.

```bash
curl -X PATCH -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type:application/json" \
  "https://$CONTROL_PLANE_LOCATION-apigee.googleapis.com/v1/organizations/$ORG_NAME/controlPlaneAccess?update_mask=analytics_publisher_identities" \
  -d "{\"analytics_publisher_identities\": [\"serviceAccount:apigee-mart@${PROJECT_ID}.iam.gserviceaccount.com\",\"serviceAccount:apigee-runtime@${PROJECT_ID}.iam.gserviceaccount.com\"]}"
```

Data residency, with Monetization for Apigee hybrid:

Adapted (not in the official docs): the service account emails use `${PROJECT_ID}` instead of `${ORG_NAME}`, because the service accounts are created in your Google Cloud project.

```bash
curl -X PATCH -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type:application/json" \
  "https://$CONTROL_PLANE_LOCATION-apigee.googleapis.com/v1/organizations/$ORG_NAME/controlPlaneAccess?update_mask=analytics_publisher_identities" \
  -d "{\"analytics_publisher_identities\": [\"serviceAccount:apigee-mart@${PROJECT_ID}.iam.gserviceaccount.com\",\"serviceAccount:apigee-runtime@${PROJECT_ID}.iam.gserviceaccount.com\",\"serviceAccount:apigee-mint-task-scheduler@${PROJECT_ID}.iam.gserviceaccount.com\"]}"
```

The response should look similar to the following:

```json
{
  "name": "organizations/YOUR_ORG_NAME/operations/8316aa78-c137-4733-92ec-cc0d2d92fd29",
  "metadata": {
    "@type": "type.googleapis.com/google.cloud.apigee.v1.OperationMetadata",
    "operationType": "UPDATE",
    "targetResourceName": "organizations/YOUR_ORG_NAME/controlPlaneAccess",
    "state": "IN_PROGRESS"
  }
}
```

Verify the state of the operation using the identifier in the `name` field (no data residency):

```bash
curl -X GET -H "Authorization: Bearer $(gcloud auth print-access-token)"  \
  -H "Content-Type:application/json"  \
  "https://apigee.googleapis.com/v1/organizations/$ORG_NAME/operations/$OPERATION_ID"
```

Data residency:

Adapted (not in the official docs): the host uses the variable `${CONTROL_PLANE_LOCATION}`; the source writes the literal text `CONTROL_PLANE_LOCATION` in this command, while its PATCH calls use `$CONTROL_PLANE_LOCATION`.

```bash
curl -X GET -H "Authorization: Bearer $(gcloud auth print-access-token)"  \
  -H "Content-Type:application/json"  \
  "https://${CONTROL_PLANE_LOCATION}-apigee.googleapis.com/v1/organizations/$ORG_NAME/operations/$OPERATION_ID"
```

Verify the organization's ControlPlaneAccess configuration (no data residency):

```bash
curl "https://apigee.googleapis.com/v1/organizations/$ORG_NAME/controlPlaneAccess" \
-H "Authorization: Bearer $(gcloud auth print-access-token)"
```

Data residency:

Adapted (not in the official docs): the host uses the variable `${CONTROL_PLANE_LOCATION}`; the source writes the literal text `CONTROL_PLANE_LOCATION` in this command, while its PATCH calls use `$CONTROL_PLANE_LOCATION`.

```bash
curl "https://${CONTROL_PLANE_LOCATION}-apigee.googleapis.com/v1/organizations/$ORG_NAME/controlPlaneAccess" \
-H "Authorization: Bearer $(gcloud auth print-access-token)"
```

The response should look like the following:

```json
{
  "synchronizerIdentities": [
    "serviceAccount:apigee-synchronizer@YOUR_ORG_NAME.iam.gserviceaccount.com"
  ],
  "analyticsPublisherIdentities": [
    "serviceAccount:apigee-mart@YOUR_ORG_NAME.iam.gserviceaccount.com",
    "serviceAccount:apigee-mint-task-scheduler@YOUR_ORG_NAME.iam.gserviceaccount.com",
    "serviceAccount:apigee-runtime@YOUR_ORG_NAME.iam.gserviceaccount.com"
  ]
}
```

## Options / Props

| Name | Description |
|---|---|
| `${ORG_NAME}` / `$ORG_NAME` | The name of your hybrid organization. |
| `${CONTROL_PLANE_LOCATION}` / `$CONTROL_PLANE_LOCATION` | Location for your control plane data if your hybrid installation uses data residency; where customer core content such as proxy bundles is stored. See "Available Apigee API control plane regions" in the official docs. |
| `update_mask=synchronizer_identities` | Field mask for the Synchronizer service accounts (`apigee-synchronizer@${PROJECT_ID}.iam.gserviceaccount.com`; non-prod: `apigee-non-prod@${PROJECT_ID}.iam.gserviceaccount.com`). |
| `update_mask=analytics_publisher_identities` | Field mask for the analytics publisher service accounts (`apigee-mart@${PROJECT_ID}.iam.gserviceaccount.com`, `apigee-runtime@${PROJECT_ID}.iam.gserviceaccount.com`, and `apigee-mint-task-scheduler@${PROJECT_ID}.iam.gserviceaccount.com` for Monetization; non-prod: `apigee-non-prod@${PROJECT_ID}.iam.gserviceaccount.com` only). |
| `OPERATION_ID` | The identifier in the `name` field of the update response. |

### Required roles

| Role | Used for |
|---|---|
| `roles/apigee.admin` (Apigee Organization Admin) | The account that obtains the token for these API calls. |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Applies to Apigee hybrid v1.17. REST: `organizations.updateControlPlaneAccess` and `organizations.getControlPlaneAccess` on `apigee.googleapis.com` v1 (https://docs.cloud.google.com/apigee/docs/reference/apis/apigee/rest/v1/organizations/updateControlPlaneAccess); the response fields `synchronizerIdentities` and `analyticsPublisherIdentities` exist in the Apigee v1 Discovery document.
- The Apigee v1 Discovery document also lists a ControlPlaneAccess field that this procedure does not set: `watcherIdentities` ("Optional. Service accounts granted access to control plane resources for the apigee-watcher component."). Its `synchronizerIdentities` description adds: "The service accounts must have **Apigee Synchronizer Manager** role." The procedure above is copied as the source writes it.
- Permissive: if you are not the project owner, the procedure has you grant `roles/apigee.admin` (Apigee Organization Admin, an administrator role on the project) to your own user account if you do not have it. Use it only for this setup.
- Corrected from the official docs: the request bodies wrote the service account emails as `apigee-synchronizer@${ORG_NAME}.iam.gserviceaccount.com` (and the same form for `apigee-mart`, `apigee-runtime` and `apigee-mint-task-scheduler`). The accounts are created in your Google Cloud project (see install-service-accounts.md, whose verification output lists `apigee-synchronizer@my-project.iam.gserviceaccount.com`), so the emails now use `${PROJECT_ID}`. The source itself notes: "The call to the Apigee API uses ${ORG_NAME}, and the results from the IAM service account mappings use PROJECT_ID. In most cases, the values are the same. One uncommon exception is when using a multi-org cluster, where there would be more than one org name, and the service accounts could be different per org."
- Corrected from the official docs: three data-residency `GET` calls wrote the host as `https://CONTROL_PLANE_LOCATION-apigee.googleapis.com/...` (literal text without `$`); they now use `${CONTROL_PLANE_LOCATION}`.
- The sample outputs show the service account emails with `YOUR_ORG_NAME`, as the source writes them.
- Omitted: the Windows token commands, the "For example" variants of the IAM commands, and the FINISHED operation response. The source shows only the production accounts in the curl commands; for non-production it says the account should be `apigee-non-prod`, and the body says where to put it.
- Adapted from the official docs: the source's `echo $TOKEN` check is left out so the access token is not printed to the terminal or captured in logs.
- The first calls use `$TOKEN`; the later calls use `$(gcloud auth print-access-token)`, as the source writes them.
- The source writes the query parameter as `update_mask`; the Discovery document names it `updateMask`.
- IAM in general is covered by `gcp-foundation`; `gcp-apigee` holds the machine-generated Apigee REST reference. This page only covers the hybrid installation step.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-enable-control-plane-access (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [install-service-accounts.md](./install-service-accounts.md)
- [install-cert-manager.md](./install-cert-manager.md)
- updateControlPlaneAccess (official): https://docs.cloud.google.com/apigee/docs/reference/apis/apigee/rest/v1/organizations/updateControlPlaneAccess
