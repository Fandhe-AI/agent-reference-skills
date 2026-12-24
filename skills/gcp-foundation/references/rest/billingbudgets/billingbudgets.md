---
source:
  - https://billingbudgets.googleapis.com/$discovery/rest?version=v1
  - https://billingbudgets.googleapis.com/$discovery/rest?version=v1beta1
---

# Cloud Billing Budget API REST API (billingbudgets)

## Signature / Usage

Base URL: `https://billingbudgets.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `billingbudgets.billingAccounts.budgets.create`

- Versions: v1, v1beta1
- `POST https://billingbudgets.googleapis.com/v1/{+parent}/budgets`
- Creates a new budget. See Quotas and limits (https://cloud.google.com/billing/quotas) for more information on the limits of the number of budgets you can create.
- Scopes: `https://www.googleapis.com/auth/cloud-billing`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudBillingBudgetsV1Budget` (v1)](../../rest-schemas/billingbudgets/billingbudgets.md#googlecloudbillingbudgetsv1budget), [`GoogleCloudBillingBudgetsV1beta1CreateBudgetRequest` (v1beta1)](../../rest-schemas/billingbudgets/billingbudgets.md#googlecloudbillingbudgetsv1beta1createbudgetrequest); Response: [`GoogleCloudBillingBudgetsV1Budget` (v1)](../../rest-schemas/billingbudgets/billingbudgets.md#googlecloudbillingbudgetsv1budget), [`GoogleCloudBillingBudgetsV1beta1Budget` (v1beta1)](../../rest-schemas/billingbudgets/billingbudgets.md#googlecloudbillingbudgetsv1beta1budget)
- Request body fields that not every version has (Discovery documents): `amount`, `budgetFilter`, `displayName`, `etag`, `notificationsRule`, `ownershipScope`, `spendCap`, `thresholdRules` (v1 only); `budget` (v1beta1 only). Send only the fields of the version you call. The v1 request schema (`GoogleCloudBillingBudgetsV1Budget`) also has an output-only field, so do not send it in a request body: `name`.

### `billingbudgets.billingAccounts.budgets.delete`

- Versions: v1, v1beta1
- `DELETE https://billingbudgets.googleapis.com/v1/{+name}`
- Deletes a budget. Returns successfully if already deleted.
- Scopes: `https://www.googleapis.com/auth/cloud-billing`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `billingbudgets.billingAccounts.budgets.get`

- Versions: v1, v1beta1
- `GET https://billingbudgets.googleapis.com/v1/{+name}`
- Returns a budget. WARNING: There are some fields exposed on the Google Cloud Console that aren't available on this API. When reading from the API, you will not see these fields in the return value, though they may have been set in the Cloud Console.
- Scopes: `https://www.googleapis.com/auth/cloud-billing`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudBillingBudgetsV1Budget` (v1)](../../rest-schemas/billingbudgets/billingbudgets.md#googlecloudbillingbudgetsv1budget), [`GoogleCloudBillingBudgetsV1beta1Budget` (v1beta1)](../../rest-schemas/billingbudgets/billingbudgets.md#googlecloudbillingbudgetsv1beta1budget)

### `billingbudgets.billingAccounts.budgets.list`

- Versions: v1, v1beta1
- `GET https://billingbudgets.googleapis.com/v1/{+parent}/budgets`
- Returns a list of budgets for a billing account. WARNING: There are some fields exposed on the Google Cloud Console that aren't available on this API. When reading from the API, you will not see these fields in the return value, though they may have been set in the Cloud Console.
- Scopes: `https://www.googleapis.com/auth/cloud-billing`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudBillingBudgetsV1ListBudgetsResponse` (v1)](../../rest-schemas/billingbudgets/billingbudgets.md#googlecloudbillingbudgetsv1listbudgetsresponse), [`GoogleCloudBillingBudgetsV1beta1ListBudgetsResponse` (v1beta1)](../../rest-schemas/billingbudgets/billingbudgets.md#googlecloudbillingbudgetsv1beta1listbudgetsresponse)

### `billingbudgets.billingAccounts.budgets.patch`

- Versions: v1, v1beta1
- `PATCH https://billingbudgets.googleapis.com/v1/{+name}`
- Updates a budget and returns the updated budget. WARNING: There are some fields exposed on the Google Cloud Console that aren't available on this API. Budget fields that are not exposed in this API will not be changed by this method.
- Scopes: `https://www.googleapis.com/auth/cloud-billing`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudBillingBudgetsV1Budget` (v1)](../../rest-schemas/billingbudgets/billingbudgets.md#googlecloudbillingbudgetsv1budget), [`GoogleCloudBillingBudgetsV1beta1UpdateBudgetRequest` (v1beta1)](../../rest-schemas/billingbudgets/billingbudgets.md#googlecloudbillingbudgetsv1beta1updatebudgetrequest); Response: [`GoogleCloudBillingBudgetsV1Budget` (v1)](../../rest-schemas/billingbudgets/billingbudgets.md#googlecloudbillingbudgetsv1budget), [`GoogleCloudBillingBudgetsV1beta1Budget` (v1beta1)](../../rest-schemas/billingbudgets/billingbudgets.md#googlecloudbillingbudgetsv1beta1budget)
- Request body fields that not every version has (Discovery documents): `amount`, `budgetFilter`, `displayName`, `etag`, `notificationsRule`, `ownershipScope`, `spendCap`, `thresholdRules` (v1 only); `budget`, `updateMask` (v1beta1 only). Send only the fields of the version you call. The v1 request schema (`GoogleCloudBillingBudgetsV1Budget`) also has an output-only field, so do not send it in a request body: `name`.

### Example request

Generated from the Discovery entry of `billingbudgets.billingAccounts.budgets.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/billingAccounts/BILLING_ACCOUNT/budgets/BUDGET HTTP/1.1
Host: billingbudgets.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `billingbudgets.billingAccounts.budgets.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the billing account to create the budget in. Values are of the form `billingAccounts/{billingAccountId}`. |

### `billingbudgets.billingAccounts.budgets.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the budget to delete. Values are of the form `billingAccounts/{billingAccountId}/budgets/{budgetId}`. |

### `billingbudgets.billingAccounts.budgets.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of budget to get. Values are of the form `billingAccounts/{billingAccountId}/budgets/{budgetId}`. |

### `billingbudgets.billingAccounts.budgets.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of billing account to list budgets under. Values are of the form `billingAccounts/{billingAccountId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of budgets to return per page. The default and maximum value are 100. |
| `pageToken` | query | string | no | Optional. The value returned by the last `ListBudgetsResponse` which indicates that this is a continuation of a prior `ListBudgets` call, and that the system should return the next page of data. In the REST JSON response the field is `nextPageToken` (`GoogleCloudBillingBudgetsV1ListBudgetsResponse`); pass its value as `pageToken`. |
| `scope` | query | string | no | Optional. Set the scope of the budgets to be returned, in the format of the resource name. The scope of a budget is the cost that it tracks, such as costs for a single project, or the costs for all projects in a folder. Only project scope (in the format of "projects/project-id" or "projects/123") is supported in this field. When this field is set to a project's resource name, the budgets returned are tracking the costs for that project. |

### `billingbudgets.billingAccounts.budgets.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Resource name of the budget. The resource name implies the scope of a budget. Values are of the form `billingAccounts/{billingAccountId}/budgets/{budgetId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Indicates which fields in the provided budget to update. Read-only fields (such as `name`) cannot be changed. If this is not provided, then only fields with non-default values from the request are updated. See https://developers.google.com/protocol-buffers/docs/proto3#default for more details about default values. Only in v1 (not in v1beta1). |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `billingbudgets` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/billingbudgets.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261011) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/billingbudgets.v1.json, v1beta1 (revision 20240707) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/billingbudgets.v1beta1.json). Resources on this page: billingAccounts.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/billingbudgets/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `billingbudgets.billingAccounts.budgets.patch`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Added to the Discovery description: the `pageToken` row of `billingbudgets.billingAccounts.budgets.list` ends with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery description does not say this. The name and the response type come from the same method in the Discovery document.
- Source: https://billingbudgets.googleapis.com/$discovery/rest?version=v1, https://billingbudgets.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
