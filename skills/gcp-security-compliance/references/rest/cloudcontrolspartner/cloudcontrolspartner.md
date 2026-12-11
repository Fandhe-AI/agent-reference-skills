---
source:
  - https://cloudcontrolspartner.googleapis.com/$discovery/rest?version=v1
  - https://cloudcontrolspartner.googleapis.com/$discovery/rest?version=v1beta
---

# Cloud Controls Partner API REST API (cloudcontrolspartner)

## Signature / Usage

Base URL: `https://cloudcontrolspartner.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `cloudcontrolspartner.organizations.locations.customers.create`

- Versions: v1, v1beta
- `POST https://cloudcontrolspartner.googleapis.com/v1/{+parent}/customers`
- Creates a new customer.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Customer`; Response: `Customer`

### `cloudcontrolspartner.organizations.locations.customers.delete`

- Versions: v1, v1beta
- `DELETE https://cloudcontrolspartner.googleapis.com/v1/{+name}`
- Delete details of a single customer
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `cloudcontrolspartner.organizations.locations.customers.get`

- Versions: v1, v1beta
- `GET https://cloudcontrolspartner.googleapis.com/v1/{+name}`
- Gets details of a single customer
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Customer`

### `cloudcontrolspartner.organizations.locations.customers.list`

- Versions: v1, v1beta
- `GET https://cloudcontrolspartner.googleapis.com/v1/{+parent}/customers`
- Lists customers of a partner identified by its Google Cloud organization ID
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListCustomersResponse`

### `cloudcontrolspartner.organizations.locations.customers.patch`

- Versions: v1, v1beta
- `PATCH https://cloudcontrolspartner.googleapis.com/v1/{+name}`
- Update details of a single customer
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Customer`; Response: `Customer`

### `cloudcontrolspartner.organizations.locations.customers.workloads.accessApprovalRequests.list`

- Versions: v1, v1beta
- `GET https://cloudcontrolspartner.googleapis.com/v1/{+parent}/accessApprovalRequests`
- Deprecated: Only returns access approval requests directly associated with an assured workload folder.
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListAccessApprovalRequestsResponse`

### `cloudcontrolspartner.organizations.locations.customers.workloads.get`

- Versions: v1, v1beta
- `GET https://cloudcontrolspartner.googleapis.com/v1/{+name}`
- Gets details of a single workload
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Workload`

### `cloudcontrolspartner.organizations.locations.customers.workloads.getEkmConnections`

- Versions: v1, v1beta
- `GET https://cloudcontrolspartner.googleapis.com/v1/{+name}`
- Gets the EKM connections associated with a workload
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `EkmConnections`

### `cloudcontrolspartner.organizations.locations.customers.workloads.getPartnerPermissions`

- Versions: v1, v1beta
- `GET https://cloudcontrolspartner.googleapis.com/v1/{+name}`
- Gets the partner permissions granted for a workload
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `PartnerPermissions`

### `cloudcontrolspartner.organizations.locations.customers.workloads.list`

- Versions: v1, v1beta
- `GET https://cloudcontrolspartner.googleapis.com/v1/{+parent}/workloads`
- Lists customer workloads for a given customer org id
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListWorkloadsResponse`

### `cloudcontrolspartner.organizations.locations.customers.workloads.violations.get`

- Versions: v1, v1beta
- `GET https://cloudcontrolspartner.googleapis.com/v1/{+name}`
- Gets details of a single Violation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Violation`

### `cloudcontrolspartner.organizations.locations.customers.workloads.violations.list`

- Versions: v1, v1beta
- `GET https://cloudcontrolspartner.googleapis.com/v1/{+parent}/violations`
- Lists Violations for a workload Callers may also choose to read across multiple Customers or for a single customer as per AIP-159 (https://google.aip.dev/159) by using '-' (the hyphen or dash character) as a wildcard character instead of {customer} & {workload}. Format: `organizations/{organization}/locations/{location}/customers/{customer}/workloads/{workload}`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListViolationsResponse`

### `cloudcontrolspartner.organizations.locations.getPartner`

- Versions: v1, v1beta
- `GET https://cloudcontrolspartner.googleapis.com/v1/{+name}`
- Get details of a Partner.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Partner`

### Example request

Generated from the Discovery entry of `cloudcontrolspartner.organizations.locations.customers.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/organizations/ORGANIZATION/locations/LOCATION/customers/CUSTOMER HTTP/1.1
Host: cloudcontrolspartner.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `cloudcontrolspartner.organizations.locations.customers.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource Format: `organizations/{organization}/locations/{location}` |
| `customerId` | query | string | yes | Required. The customer id to use for the customer, which will become the final component of the customer's resource name. The specified value must be a valid Google cloud organization id. |

### `cloudcontrolspartner.organizations.locations.customers.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. name of the resource to be deleted format: name=organizations/\*/locations/\*/customers/\* |

### `cloudcontrolspartner.organizations.locations.customers.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `organizations/{organization}/locations/{location}/customers/{customer}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/customers/{customersId}`. |

### `cloudcontrolspartner.organizations.locations.customers.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource Format: `organizations/{organization}/locations/{location}` |
| `filter` | query | string | no | Optional. Filtering results |
| `orderBy` | query | string | no | Optional. Hint for how to order the results |
| `pageSize` | query | integer (int32) | no | The maximum number of Customers to return. The service may return fewer than this value. If unspecified, at most 500 Customers will be returned. |
| `pageToken` | query | string | no | A page token, received from a previous `ListCustomers` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListCustomersResponse`); pass its value as `pageToken`. |

### `cloudcontrolspartner.organizations.locations.customers.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Format: `organizations/{organization}/locations/{location}/customers/{customer}` |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update |

### `cloudcontrolspartner.organizations.locations.customers.workloads.accessApprovalRequests.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource Format: `organizations/{organization}/locations/{location}/customers/{customer}/workloads/{workload}` |
| `filter` | query | string | no | Optional. Filtering results. |
| `orderBy` | query | string | no | Optional. Hint for how to order the results. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of access requests to return. The service may return fewer than this value. If unspecified, at most 500 access requests will be returned. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListAccessApprovalRequests` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListAccessApprovalRequestsResponse`); pass its value as `pageToken`. |

### `cloudcontrolspartner.organizations.locations.customers.workloads.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `organizations/{organization}/locations/{location}/customers/{customer}/workloads/{workload}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/customers/{customersId}/workloads/{workloadsId}`. |

### `cloudcontrolspartner.organizations.locations.customers.workloads.getEkmConnections` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `organizations/{organization}/locations/{location}/customers/{customer}/workloads/{workload}/ekmConnections` Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/customers/{customersId}/workloads/{workloadsId}/ekmConnections`. |

### `cloudcontrolspartner.organizations.locations.customers.workloads.getPartnerPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource to get in the format: `organizations/{organization}/locations/{location}/customers/{customer}/workloads/{workload}/partnerPermissions` Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/customers/{customersId}/workloads/{workloadsId}/partnerPermissions`. |

### `cloudcontrolspartner.organizations.locations.customers.workloads.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource Format: `organizations/{organization}/locations/{location}/customers/{customer}` |
| `filter` | query | string | no | Optional. Filtering results. |
| `orderBy` | query | string | no | Optional. Hint for how to order the results. |
| `pageSize` | query | integer (int32) | no | The maximum number of workloads to return. The service may return fewer than this value. If unspecified, at most 500 workloads will be returned. |
| `pageToken` | query | string | no | A page token, received from a previous `ListWorkloads` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListWorkloadsResponse`); pass its value as `pageToken`. |

### `cloudcontrolspartner.organizations.locations.customers.workloads.violations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `organizations/{organization}/locations/{location}/customers/{customer}/workloads/{workload}/violations/{violation}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/customers/{customersId}/workloads/{workloadsId}/violations/{violationsId}`. |

### `cloudcontrolspartner.organizations.locations.customers.workloads.violations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource Format `organizations/{organization}/locations/{location}/customers/{customer}/workloads/{workload}` |
| `filter` | query | string | no | Optional. Filtering results |
| `interval.endTime` | query | string (google-datetime) | no | Optional. Exclusive end of the interval. If specified, a Timestamp matching this interval will have to be before the end. |
| `interval.startTime` | query | string (google-datetime) | no | Optional. Inclusive start of the interval. If specified, a Timestamp matching this interval will have to be the same or after the start. |
| `orderBy` | query | string | no | Optional. Hint for how to order the results |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of customers row to return. The service may return fewer than this value. If unspecified, at most 10 customers will be returned. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListViolations` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListViolationsResponse`); pass its value as `pageToken`. |

### `cloudcontrolspartner.organizations.locations.getPartner` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format: `organizations/{organization}/locations/{location}/partner` Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/partner`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta of `cloudcontrolspartner` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/cloudcontrolspartner.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260128) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/cloudcontrolspartner.v1.json, v1beta (revision 20260128) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/cloudcontrolspartner.v1beta.json). Resources on this page: organizations.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/cloudcontrolspartner/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Deprecated methods (`deprecated: true` in Discovery): `cloudcontrolspartner.organizations.locations.customers.workloads.accessApprovalRequests.list`. Avoid them in new code.
- Source: https://cloudcontrolspartner.googleapis.com/$discovery/rest?version=v1, https://cloudcontrolspartner.googleapis.com/$discovery/rest?version=v1beta (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
