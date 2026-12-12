---
source:
  - https://policysimulator.googleapis.com/$discovery/rest?version=v1
  - https://policysimulator.googleapis.com/$discovery/rest?version=v1beta
  - https://policysimulator.googleapis.com/$discovery/rest?version=v1alpha
---

# Policy Simulator API REST API (policysimulator)

## Signature / Usage

Base URL: `https://policysimulator.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `policysimulator.folders.locations.accessPolicySimulations.operations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://policysimulator.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `policysimulator.folders.locations.orgPolicyViolationsPreviews.operations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://policysimulator.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `policysimulator.folders.locations.replays.create`

- Versions: v1, v1beta
- `POST https://policysimulator.googleapis.com/v1/{+parent}/replays`
- Creates and starts a Replay using the given ReplayConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudPolicysimulatorV1Replay` (v1)](../../rest-schemas/policysimulator/policysimulator.md#googlecloudpolicysimulatorv1replay), [`GoogleCloudPolicysimulatorV1betaReplay` (v1beta)](../../rest-schemas/policysimulator/policysimulator.md#googlecloudpolicysimulatorv1betareplay); Response: `GoogleLongrunningOperation`

### `policysimulator.folders.locations.replays.get`

- Versions: v1, v1beta
- `GET https://policysimulator.googleapis.com/v1/{+name}`
- Gets the specified Replay. Each `Replay` is available for at least 7 days.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudPolicysimulatorV1Replay` (v1)](../../rest-schemas/policysimulator/policysimulator.md#googlecloudpolicysimulatorv1replay), [`GoogleCloudPolicysimulatorV1betaReplay` (v1beta)](../../rest-schemas/policysimulator/policysimulator.md#googlecloudpolicysimulatorv1betareplay)

### `policysimulator.folders.locations.replays.list`

- Versions: v1beta
- `GET https://policysimulator.googleapis.com/v1beta/{+parent}/replays`
- Lists each Replay in the parent `folders/{foldersId}/locations/{locationsId}`. Each `Replay` is available for at least 7 days. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudPolicysimulatorV1betaListReplaysResponse`

### `policysimulator.folders.locations.replays.operations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://policysimulator.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `policysimulator.folders.locations.replays.operations.list`

- Versions: v1, v1beta, v1alpha
- `GET https://policysimulator.googleapis.com/v1/{+name}`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `policysimulator.folders.locations.replays.results.list`

- Versions: v1, v1beta
- `GET https://policysimulator.googleapis.com/v1/{+parent}/results`
- Lists the results of running a Replay.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudPolicysimulatorV1ListReplayResultsResponse` (v1)](../../rest-schemas/policysimulator/policysimulator.md#googlecloudpolicysimulatorv1listreplayresultsresponse), [`GoogleCloudPolicysimulatorV1betaListReplayResultsResponse` (v1beta)](../../rest-schemas/policysimulator/policysimulator.md#googlecloudpolicysimulatorv1betalistreplayresultsresponse)

### `policysimulator.operations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://policysimulator.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `policysimulator.operations.list`

- Versions: v1, v1beta, v1alpha
- `GET https://policysimulator.googleapis.com/v1/{+name}`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `policysimulator.organizations.locations.accessPolicySimulations.operations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://policysimulator.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `policysimulator.organizations.locations.orgPolicyViolationsPreviews.create`

- Versions: v1, v1beta
- `POST https://policysimulator.googleapis.com/v1/{+parent}/orgPolicyViolationsPreviews`
- CreateOrgPolicyViolationsPreview creates an OrgPolicyViolationsPreview for the proposed changes in the provided OrgPolicyViolationsPreview.OrgPolicyOverlay. The changes to OrgPolicy are specified by this `OrgPolicyOverlay`. The resources to scan are inferred from these specified changes.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudPolicysimulatorV1OrgPolicyViolationsPreview` (v1)](../../rest-schemas/policysimulator/policysimulator.md#googlecloudpolicysimulatorv1orgpolicyviolationspreview), [`GoogleCloudPolicysimulatorV1betaOrgPolicyViolationsPreview` (v1beta)](../../rest-schemas/policysimulator/policysimulator.md#googlecloudpolicysimulatorv1betaorgpolicyviolationspreview); Response: `GoogleLongrunningOperation`

### `policysimulator.organizations.locations.orgPolicyViolationsPreviews.generate`

- Versions: v1beta
- `POST https://policysimulator.googleapis.com/v1beta/{+parent}/orgPolicyViolationsPreviews:generate`
- GenerateOrgPolicyViolationsPreview generates an OrgPolicyViolationsPreview for the proposed changes in the provided OrgPolicyViolationsPreview.OrgPolicyOverlay. The changes to OrgPolicy are specified by this `OrgPolicyOverlay`. The resources to scan are inferred from these specified changes.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudPolicysimulatorV1betaOrgPolicyViolationsPreview`; Response: `GoogleLongrunningOperation`

### `policysimulator.organizations.locations.orgPolicyViolationsPreviews.get`

- Versions: v1, v1beta
- `GET https://policysimulator.googleapis.com/v1/{+name}`
- GetOrgPolicyViolationsPreview gets the specified OrgPolicyViolationsPreview. Each OrgPolicyViolationsPreview is available for at least 7 days.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudPolicysimulatorV1OrgPolicyViolationsPreview` (v1)](../../rest-schemas/policysimulator/policysimulator.md#googlecloudpolicysimulatorv1orgpolicyviolationspreview), [`GoogleCloudPolicysimulatorV1betaOrgPolicyViolationsPreview` (v1beta)](../../rest-schemas/policysimulator/policysimulator.md#googlecloudpolicysimulatorv1betaorgpolicyviolationspreview)

### `policysimulator.organizations.locations.orgPolicyViolationsPreviews.list`

- Versions: v1, v1beta
- `GET https://policysimulator.googleapis.com/v1/{+parent}/orgPolicyViolationsPreviews`
- ListOrgPolicyViolationsPreviews lists each OrgPolicyViolationsPreview in an organization. Each OrgPolicyViolationsPreview is available for at least 7 days.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudPolicysimulatorV1ListOrgPolicyViolationsPreviewsResponse` (v1)](../../rest-schemas/policysimulator/policysimulator.md#googlecloudpolicysimulatorv1listorgpolicyviolationspreviewsresponse), [`GoogleCloudPolicysimulatorV1betaListOrgPolicyViolationsPreviewsResponse` (v1beta)](../../rest-schemas/policysimulator/policysimulator.md#googlecloudpolicysimulatorv1betalistorgpolicyviolationspreviewsresponse)

### `policysimulator.organizations.locations.orgPolicyViolationsPreviews.operations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://policysimulator.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `policysimulator.organizations.locations.orgPolicyViolationsPreviews.orgPolicyViolations.list`

- Versions: v1, v1beta
- `GET https://policysimulator.googleapis.com/v1/{+parent}/orgPolicyViolations`
- ListOrgPolicyViolations lists the OrgPolicyViolations that are present in an OrgPolicyViolationsPreview.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudPolicysimulatorV1ListOrgPolicyViolationsResponse` (v1)](../../rest-schemas/policysimulator/policysimulator.md#googlecloudpolicysimulatorv1listorgpolicyviolationsresponse), [`GoogleCloudPolicysimulatorV1betaListOrgPolicyViolationsResponse` (v1beta)](../../rest-schemas/policysimulator/policysimulator.md#googlecloudpolicysimulatorv1betalistorgpolicyviolationsresponse)

### `policysimulator.organizations.locations.replays.create`

- Versions: v1, v1beta
- `POST https://policysimulator.googleapis.com/v1/{+parent}/replays`
- Creates and starts a Replay using the given ReplayConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudPolicysimulatorV1Replay` (v1)](../../rest-schemas/policysimulator/policysimulator.md#googlecloudpolicysimulatorv1replay), [`GoogleCloudPolicysimulatorV1betaReplay` (v1beta)](../../rest-schemas/policysimulator/policysimulator.md#googlecloudpolicysimulatorv1betareplay); Response: `GoogleLongrunningOperation`

### `policysimulator.organizations.locations.replays.get`

- Versions: v1, v1beta
- `GET https://policysimulator.googleapis.com/v1/{+name}`
- Gets the specified Replay. Each `Replay` is available for at least 7 days.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudPolicysimulatorV1Replay` (v1)](../../rest-schemas/policysimulator/policysimulator.md#googlecloudpolicysimulatorv1replay), [`GoogleCloudPolicysimulatorV1betaReplay` (v1beta)](../../rest-schemas/policysimulator/policysimulator.md#googlecloudpolicysimulatorv1betareplay)

### `policysimulator.organizations.locations.replays.list`

- Versions: v1beta
- `GET https://policysimulator.googleapis.com/v1beta/{+parent}/replays`
- Lists each Replay in the parent `organizations/{organizationsId}/locations/{locationsId}`. Each `Replay` is available for at least 7 days. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudPolicysimulatorV1betaListReplaysResponse`

### `policysimulator.organizations.locations.replays.operations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://policysimulator.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `policysimulator.organizations.locations.replays.operations.list`

- Versions: v1, v1beta, v1alpha
- `GET https://policysimulator.googleapis.com/v1/{+name}`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `policysimulator.organizations.locations.replays.results.list`

- Versions: v1, v1beta
- `GET https://policysimulator.googleapis.com/v1/{+parent}/results`
- Lists the results of running a Replay.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudPolicysimulatorV1ListReplayResultsResponse` (v1)](../../rest-schemas/policysimulator/policysimulator.md#googlecloudpolicysimulatorv1listreplayresultsresponse), [`GoogleCloudPolicysimulatorV1betaListReplayResultsResponse` (v1beta)](../../rest-schemas/policysimulator/policysimulator.md#googlecloudpolicysimulatorv1betalistreplayresultsresponse)

### `policysimulator.projects.locations.accessPolicySimulations.operations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://policysimulator.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `policysimulator.projects.locations.orgPolicyViolationsPreviews.operations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://policysimulator.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `policysimulator.projects.locations.replays.create`

- Versions: v1, v1beta
- `POST https://policysimulator.googleapis.com/v1/{+parent}/replays`
- Creates and starts a Replay using the given ReplayConfig.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudPolicysimulatorV1Replay` (v1)](../../rest-schemas/policysimulator/policysimulator.md#googlecloudpolicysimulatorv1replay), [`GoogleCloudPolicysimulatorV1betaReplay` (v1beta)](../../rest-schemas/policysimulator/policysimulator.md#googlecloudpolicysimulatorv1betareplay); Response: `GoogleLongrunningOperation`

### `policysimulator.projects.locations.replays.get`

- Versions: v1, v1beta
- `GET https://policysimulator.googleapis.com/v1/{+name}`
- Gets the specified Replay. Each `Replay` is available for at least 7 days.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudPolicysimulatorV1Replay` (v1)](../../rest-schemas/policysimulator/policysimulator.md#googlecloudpolicysimulatorv1replay), [`GoogleCloudPolicysimulatorV1betaReplay` (v1beta)](../../rest-schemas/policysimulator/policysimulator.md#googlecloudpolicysimulatorv1betareplay)

### `policysimulator.projects.locations.replays.list`

- Versions: v1beta
- `GET https://policysimulator.googleapis.com/v1beta/{+parent}/replays`
- Lists each Replay in the parent `projects/{projectsId}/locations/{locationsId}`. Each `Replay` is available for at least 7 days. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudPolicysimulatorV1betaListReplaysResponse`

### `policysimulator.projects.locations.replays.operations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://policysimulator.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `policysimulator.projects.locations.replays.operations.list`

- Versions: v1, v1beta, v1alpha
- `GET https://policysimulator.googleapis.com/v1/{+name}`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `policysimulator.projects.locations.replays.results.list`

- Versions: v1, v1beta
- `GET https://policysimulator.googleapis.com/v1/{+parent}/results`
- Lists the results of running a Replay.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudPolicysimulatorV1ListReplayResultsResponse` (v1)](../../rest-schemas/policysimulator/policysimulator.md#googlecloudpolicysimulatorv1listreplayresultsresponse), [`GoogleCloudPolicysimulatorV1betaListReplayResultsResponse` (v1beta)](../../rest-schemas/policysimulator/policysimulator.md#googlecloudpolicysimulatorv1betalistreplayresultsresponse)

### Example request

Generated from the Discovery entry of `policysimulator.folders.locations.accessPolicySimulations.operations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/folders/FOLDER/locations/LOCATION/accessPolicySimulations/ACCESS_POLICY_SIMULATION/operations/OPERATION HTTP/1.1
Host: policysimulator.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `policysimulator.folders.locations.accessPolicySimulations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/accessPolicySimulations/{accessPolicySimulationsId}/operations/{operationsId}`. |

### `policysimulator.folders.locations.orgPolicyViolationsPreviews.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/orgPolicyViolationsPreviews/{orgPolicyViolationsPreviewsId}/operations/{operationsId}`. |

### `policysimulator.folders.locations.replays.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}`. The Discovery description reads "The parent resource where this Replay will be created. This resource must be a project, folder, or organization with a location. Example: `projects/my-example-project/locations/global`"; in it, `projects/my-example-project/locations/global` (route of `policysimulator.projects.locations.replays.create`) names another route, not this method (see Notes). |

### `policysimulator.folders.locations.replays.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Replay to retrieve, in the following format: `{projects\|folders\|organizations}/{resource-id}/locations/global/replays/{replay-id}`, where `{resource-id}` is the ID of the project, folder, or organization that owns the `Replay`. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/replays/{replaysId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `policysimulator.folders.locations.replays.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}`. The Discovery description reads "The parent resource, in the following format: `{projects\|folders\|organizations}/{resource-id}/locations/global`, where `{resource-id}` is the ID of the project, folder, or organization that owns the Replay. Example: `projects/my-example-project/locations/global` Only `Replay` objects that are direct children of the provided parent are listed. In other words, `Replay` objects that are children of a project will not be included when the parent is a folder of that project."; in it, `projects/my-example-project/locations/global` (route of `policysimulator.projects.locations.replays.list`) names another route, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | The maximum number of Replay objects to return. Defaults to 50. The maximum value is 1000; values above 1000 are rounded down to 1000. |
| `pageToken` | query | string | no | A page token, received from a previous Simulator.ListReplays call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to Simulator.ListReplays must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudPolicysimulatorV1betaListReplaysResponse`); pass its value as `pageToken`. |

### `policysimulator.folders.locations.replays.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/replays/{replaysId}/operations/{operationsId}`. |

### `policysimulator.folders.locations.replays.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/replays/{replaysId}/operations`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `policysimulator.folders.locations.replays.results.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The Replay whose results are listed, in the following format: `{projects\|folders\|organizations}/{resource-id}/locations/global/replays/{replay-id}`. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/replays/{replaysId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `pageSize` | query | integer (int32) | no | The maximum number of ReplayResult objects to return. Defaults to 5000. The maximum value is 5000; values above 5000 are rounded down to 5000. |
| `pageToken` | query | string | no | A page token, received from a previous Simulator.ListReplayResults call. Provide this token to retrieve the next page of results. When paginating, all other parameters provided to \[Simulator.ListReplayResults\[\] must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudPolicysimulatorV1ListReplayResultsResponse`); pass its value as `pageToken`. |

### `policysimulator.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `operations/{operationsId}`. |

### `policysimulator.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `operations`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `policysimulator.organizations.locations.accessPolicySimulations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/accessPolicySimulations/{accessPolicySimulationsId}/operations/{operationsId}`. |

### `policysimulator.organizations.locations.orgPolicyViolationsPreviews.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The organization under which this OrgPolicyViolationsPreview will be created. Example: `organizations/my-example-org/locations/global` |
| `orgPolicyViolationsPreviewId` | query | string | no | Optional. An optional user-specified ID for the OrgPolicyViolationsPreview. If not provided, a random ID will be generated. |

### `policysimulator.organizations.locations.orgPolicyViolationsPreviews.generate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The organization under which this OrgPolicyViolationsPreview will be created. Example: `organizations/my-example-org/locations/global` |

### `policysimulator.organizations.locations.orgPolicyViolationsPreviews.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the OrgPolicyViolationsPreview to get. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/orgPolicyViolationsPreviews/{orgPolicyViolationsPreviewsId}`. |

### `policysimulator.organizations.locations.orgPolicyViolationsPreviews.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent the violations are scoped to. Format: `organizations/{organization}/locations/{location}` Example: `organizations/my-example-org/locations/global` |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of items to return. The service may return fewer than this value. If unspecified, at most 5 items will be returned. The maximum value is 10; values above 10 will be coerced to 10. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous call. Provide this to retrieve the subsequent page. When paginating, all other parameters must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudPolicysimulatorV1ListOrgPolicyViolationsPreviewsResponse`); pass its value as `pageToken`. |

### `policysimulator.organizations.locations.orgPolicyViolationsPreviews.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/orgPolicyViolationsPreviews/{orgPolicyViolationsPreviewsId}/operations/{operationsId}`. |

### `policysimulator.organizations.locations.orgPolicyViolationsPreviews.orgPolicyViolations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The OrgPolicyViolationsPreview to get OrgPolicyViolations from. Format: organizations/{organization}/locations/{location}/orgPolicyViolationsPreviews/{orgPolicyViolationsPreview} |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of items to return. The service may return fewer than this value. If unspecified, at most 1000 items will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous call. Provide this to retrieve the subsequent page. When paginating, all other parameters must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudPolicysimulatorV1ListOrgPolicyViolationsResponse`); pass its value as `pageToken`. |

### `policysimulator.organizations.locations.replays.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. The Discovery description reads "The parent resource where this Replay will be created. This resource must be a project, folder, or organization with a location. Example: `projects/my-example-project/locations/global`"; in it, `projects/my-example-project/locations/global` (route of `policysimulator.projects.locations.replays.create`) names another route, not this method (see Notes). |

### `policysimulator.organizations.locations.replays.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Replay to retrieve, in the following format: `{projects\|folders\|organizations}/{resource-id}/locations/global/replays/{replay-id}`, where `{resource-id}` is the ID of the project, folder, or organization that owns the `Replay`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/replays/{replaysId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `policysimulator.organizations.locations.replays.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. The Discovery description reads "The parent resource, in the following format: `{projects\|folders\|organizations}/{resource-id}/locations/global`, where `{resource-id}` is the ID of the project, folder, or organization that owns the Replay. Example: `projects/my-example-project/locations/global` Only `Replay` objects that are direct children of the provided parent are listed. In other words, `Replay` objects that are children of a project will not be included when the parent is a folder of that project."; in it, `projects/my-example-project/locations/global` (route of `policysimulator.projects.locations.replays.list`) names another route, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | The maximum number of Replay objects to return. Defaults to 50. The maximum value is 1000; values above 1000 are rounded down to 1000. |
| `pageToken` | query | string | no | A page token, received from a previous Simulator.ListReplays call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to Simulator.ListReplays must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudPolicysimulatorV1betaListReplaysResponse`); pass its value as `pageToken`. |

### `policysimulator.organizations.locations.replays.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/replays/{replaysId}/operations/{operationsId}`. |

### `policysimulator.organizations.locations.replays.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/replays/{replaysId}/operations`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `policysimulator.organizations.locations.replays.results.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The Replay whose results are listed, in the following format: `{projects\|folders\|organizations}/{resource-id}/locations/global/replays/{replay-id}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/replays/{replaysId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `pageSize` | query | integer (int32) | no | The maximum number of ReplayResult objects to return. Defaults to 5000. The maximum value is 5000; values above 5000 are rounded down to 5000. |
| `pageToken` | query | string | no | A page token, received from a previous Simulator.ListReplayResults call. Provide this token to retrieve the next page of results. When paginating, all other parameters provided to \[Simulator.ListReplayResults\[\] must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudPolicysimulatorV1ListReplayResultsResponse`); pass its value as `pageToken`. |

### `policysimulator.projects.locations.accessPolicySimulations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/accessPolicySimulations/{accessPolicySimulationsId}/operations/{operationsId}`. |

### `policysimulator.projects.locations.orgPolicyViolationsPreviews.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/orgPolicyViolationsPreviews/{orgPolicyViolationsPreviewsId}/operations/{operationsId}`. |

### `policysimulator.projects.locations.replays.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where this Replay will be created. This resource must be a project, folder, or organization with a location. Example: `projects/my-example-project/locations/global`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `policysimulator.projects.locations.replays.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Replay to retrieve, in the following format: `{projects\|folders\|organizations}/{resource-id}/locations/global/replays/{replay-id}`, where `{resource-id}` is the ID of the project, folder, or organization that owns the `Replay`. Example: `projects/my-example-project/locations/global/replays/506a5f7f-38ce-4d7d-8e03-479ce1833c36`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/replays/{replaysId}`. |

### `policysimulator.projects.locations.replays.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource, in the following format: `{projects\|folders\|organizations}/{resource-id}/locations/global`, where `{resource-id}` is the ID of the project, folder, or organization that owns the Replay. Example: `projects/my-example-project/locations/global` Only `Replay` objects that are direct children of the provided parent are listed. In other words, `Replay` objects that are children of a project will not be included when the parent is a folder of that project. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | The maximum number of Replay objects to return. Defaults to 50. The maximum value is 1000; values above 1000 are rounded down to 1000. |
| `pageToken` | query | string | no | A page token, received from a previous Simulator.ListReplays call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to Simulator.ListReplays must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudPolicysimulatorV1betaListReplaysResponse`); pass its value as `pageToken`. |

### `policysimulator.projects.locations.replays.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/replays/{replaysId}/operations/{operationsId}`. |

### `policysimulator.projects.locations.replays.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/replays/{replaysId}/operations`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `policysimulator.projects.locations.replays.results.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The Replay whose results are listed, in the following format: `{projects\|folders\|organizations}/{resource-id}/locations/global/replays/{replay-id}` Example: `projects/my-project/locations/global/replays/506a5f7f-38ce-4d7d-8e03-479ce1833c36`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/replays/{replaysId}`. |
| `pageSize` | query | integer (int32) | no | The maximum number of ReplayResult objects to return. Defaults to 5000. The maximum value is 5000; values above 5000 are rounded down to 5000. |
| `pageToken` | query | string | no | A page token, received from a previous Simulator.ListReplayResults call. Provide this token to retrieve the next page of results. When paginating, all other parameters provided to \[Simulator.ListReplayResults\[\] must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudPolicysimulatorV1ListReplayResultsResponse`); pass its value as `pageToken`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta, v1alpha of `policysimulator` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/policysimulator.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260716) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/policysimulator.v1.json, v1beta (revision 20260716) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/policysimulator.v1beta.json, v1alpha (revision 20260716) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/policysimulator.v1alpha.json). Resources on this page: folders, operations, organizations, projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/policysimulator/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `policysimulator.folders.locations.replays.list` is "Lists each Replay in a project, folder, or organization. Each `Replay` is available for at least 7 days.", but the path pattern of `parent` is `^folders/[^/]+/locations/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `policysimulator.organizations.locations.replays.list` is "Lists each Replay in a project, folder, or organization. Each `Replay` is available for at least 7 days.", but the path pattern of `parent` is `^organizations/[^/]+/locations/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `policysimulator.projects.locations.replays.list` is "Lists each Replay in a project, folder, or organization. Each `Replay` is available for at least 7 days.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Added to the Discovery description: the `pageToken` rows of 12 methods (`policysimulator.folders.locations.replays.list` … `policysimulator.projects.locations.replays.results.list`) end with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; the table omits that format and shows the format from the method's `flatPath`, which is the route that the method's URL takes. The original descriptions are in the Discovery documents under Source.
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Source: https://policysimulator.googleapis.com/$discovery/rest?version=v1, https://policysimulator.googleapis.com/$discovery/rest?version=v1beta, https://policysimulator.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
