---
source:
  - https://saasservicemgmt.googleapis.com/$discovery/rest?version=v1
  - https://saasservicemgmt.googleapis.com/$discovery/rest?version=v1beta1
---

# App Lifecycle Manager API REST API (saasservicemgmt)

## Signature / Usage

Base URL: `https://saasservicemgmt.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `saasservicemgmt.projects.locations.flagAttributes.create`

- Versions: v1beta1
- `POST https://saasservicemgmt.googleapis.com/v1beta1/{+parent}/flagAttributes`
- Create a new flag attribute.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: `FlagAttribute`; Response: `FlagAttribute`

### `saasservicemgmt.projects.locations.flagAttributes.delete`

- Versions: v1beta1
- `DELETE https://saasservicemgmt.googleapis.com/v1beta1/{+name}`
- Delete a single flag attribute.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: —; Response: `Empty`

### `saasservicemgmt.projects.locations.flagAttributes.get`

- Versions: v1beta1
- `GET https://saasservicemgmt.googleapis.com/v1beta1/{+name}`
- Retrieve a single flag attribute.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`, `https://www.googleapis.com/auth/saasservicemgmt.readonly`
- Request: —; Response: `FlagAttribute`

### `saasservicemgmt.projects.locations.flagAttributes.list`

- Versions: v1beta1
- `GET https://saasservicemgmt.googleapis.com/v1beta1/{+parent}/flagAttributes`
- Retrieve a collection of flag attributes.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`, `https://www.googleapis.com/auth/saasservicemgmt.readonly`
- Request: —; Response: `ListFlagAttributesResponse`

### `saasservicemgmt.projects.locations.flagAttributes.patch`

- Versions: v1beta1
- `PATCH https://saasservicemgmt.googleapis.com/v1beta1/{+name}`
- Update a single flag attribute.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: `FlagAttribute`; Response: `FlagAttribute`

### `saasservicemgmt.projects.locations.flagReleases.create`

- Versions: v1beta1
- `POST https://saasservicemgmt.googleapis.com/v1beta1/{+parent}/flagReleases`
- Create a new flag release.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: `FlagRelease`; Response: `FlagRelease`

### `saasservicemgmt.projects.locations.flagReleases.delete`

- Versions: v1beta1
- `DELETE https://saasservicemgmt.googleapis.com/v1beta1/{+name}`
- Delete a single flag release.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: —; Response: `Empty`

### `saasservicemgmt.projects.locations.flagReleases.get`

- Versions: v1beta1
- `GET https://saasservicemgmt.googleapis.com/v1beta1/{+name}`
- Retrieve a single flag release.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`, `https://www.googleapis.com/auth/saasservicemgmt.readonly`
- Request: —; Response: `FlagRelease`

### `saasservicemgmt.projects.locations.flagReleases.list`

- Versions: v1beta1
- `GET https://saasservicemgmt.googleapis.com/v1beta1/{+parent}/flagReleases`
- Retrieve a collection of flag releases.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`, `https://www.googleapis.com/auth/saasservicemgmt.readonly`
- Request: —; Response: `ListFlagReleasesResponse`

### `saasservicemgmt.projects.locations.flagReleases.patch`

- Versions: v1beta1
- `PATCH https://saasservicemgmt.googleapis.com/v1beta1/{+name}`
- Update a single flag release.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: `FlagRelease`; Response: `FlagRelease`

### `saasservicemgmt.projects.locations.flagRevisions.create`

- Versions: v1beta1
- `POST https://saasservicemgmt.googleapis.com/v1beta1/{+parent}/flagRevisions`
- Create a new flag revision.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: `FlagRevision`; Response: `FlagRevision`

### `saasservicemgmt.projects.locations.flagRevisions.delete`

- Versions: v1beta1
- `DELETE https://saasservicemgmt.googleapis.com/v1beta1/{+name}`
- Delete a single flag revision.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: —; Response: `Empty`

### `saasservicemgmt.projects.locations.flagRevisions.get`

- Versions: v1beta1
- `GET https://saasservicemgmt.googleapis.com/v1beta1/{+name}`
- Retrieve a single flag revision.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`, `https://www.googleapis.com/auth/saasservicemgmt.readonly`
- Request: —; Response: `FlagRevision`

### `saasservicemgmt.projects.locations.flagRevisions.list`

- Versions: v1beta1
- `GET https://saasservicemgmt.googleapis.com/v1beta1/{+parent}/flagRevisions`
- Retrieve a collection of flag revisions.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`, `https://www.googleapis.com/auth/saasservicemgmt.readonly`
- Request: —; Response: `ListFlagRevisionsResponse`

### `saasservicemgmt.projects.locations.flagRevisions.patch`

- Versions: v1beta1
- `PATCH https://saasservicemgmt.googleapis.com/v1beta1/{+name}`
- Update a single flag revision.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: `FlagRevision`; Response: `FlagRevision`

### `saasservicemgmt.projects.locations.flags.create`

- Versions: v1beta1
- `POST https://saasservicemgmt.googleapis.com/v1beta1/{+parent}/flags`
- Create a new flag.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: `Flag`; Response: `Flag`

### `saasservicemgmt.projects.locations.flags.delete`

- Versions: v1beta1
- `DELETE https://saasservicemgmt.googleapis.com/v1beta1/{+name}`
- Delete a single flag.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: —; Response: `Empty`

### `saasservicemgmt.projects.locations.flags.get`

- Versions: v1beta1
- `GET https://saasservicemgmt.googleapis.com/v1beta1/{+name}`
- Retrieve a single flag.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`, `https://www.googleapis.com/auth/saasservicemgmt.readonly`
- Request: —; Response: `Flag`

### `saasservicemgmt.projects.locations.flags.list`

- Versions: v1beta1
- `GET https://saasservicemgmt.googleapis.com/v1beta1/{+parent}/flags`
- Retrieve a collection of flags.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`, `https://www.googleapis.com/auth/saasservicemgmt.readonly`
- Request: —; Response: `ListFlagsResponse`

### `saasservicemgmt.projects.locations.flags.patch`

- Versions: v1beta1
- `PATCH https://saasservicemgmt.googleapis.com/v1beta1/{+name}`
- Update a single flag.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: `Flag`; Response: `Flag`

### `saasservicemgmt.projects.locations.get`

- Versions: v1, v1beta1
- `GET https://saasservicemgmt.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudLocationLocation`

### `saasservicemgmt.projects.locations.list`

- Versions: v1, v1beta1
- `GET https://saasservicemgmt.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `saasservicemgmt.projects.locations.releases.create`

- Versions: v1, v1beta1
- `POST https://saasservicemgmt.googleapis.com/v1/{+parent}/releases`
- Create a new release.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: `Release`; Response: `Release`

### `saasservicemgmt.projects.locations.releases.delete`

- Versions: v1, v1beta1
- `DELETE https://saasservicemgmt.googleapis.com/v1/{+name}`
- Delete a single release.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: —; Response: `Empty`

### `saasservicemgmt.projects.locations.releases.get`

- Versions: v1, v1beta1
- `GET https://saasservicemgmt.googleapis.com/v1/{+name}`
- Retrieve a single release.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`, `https://www.googleapis.com/auth/saasservicemgmt.readonly`
- Request: —; Response: `Release`

### `saasservicemgmt.projects.locations.releases.list`

- Versions: v1, v1beta1
- `GET https://saasservicemgmt.googleapis.com/v1/{+parent}/releases`
- Retrieve a collection of releases.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`, `https://www.googleapis.com/auth/saasservicemgmt.readonly`
- Request: —; Response: `ListReleasesResponse`

### `saasservicemgmt.projects.locations.releases.patch`

- Versions: v1, v1beta1
- `PATCH https://saasservicemgmt.googleapis.com/v1/{+name}`
- Update a single release.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: `Release`; Response: `Release`

### `saasservicemgmt.projects.locations.rolloutKinds.create`

- Versions: v1, v1beta1
- `POST https://saasservicemgmt.googleapis.com/v1/{+parent}/rolloutKinds`
- Create a new rollout kind.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: [`RolloutKind` (v1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#rolloutkind), [`RolloutKind` (v1beta1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#rolloutkind-v1beta1); Response: [`RolloutKind` (v1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#rolloutkind), [`RolloutKind` (v1beta1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#rolloutkind-v1beta1)
- Request body fields that not every version has (Discovery documents): `locationType` (v1beta1 only). Send only the fields of the version you call.

### `saasservicemgmt.projects.locations.rolloutKinds.delete`

- Versions: v1, v1beta1
- `DELETE https://saasservicemgmt.googleapis.com/v1/{+name}`
- Delete a single rollout kind.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: —; Response: `Empty`

### `saasservicemgmt.projects.locations.rolloutKinds.get`

- Versions: v1, v1beta1
- `GET https://saasservicemgmt.googleapis.com/v1/{+name}`
- Retrieve a single rollout kind.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`, `https://www.googleapis.com/auth/saasservicemgmt.readonly`
- Request: —; Response: [`RolloutKind` (v1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#rolloutkind), [`RolloutKind` (v1beta1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#rolloutkind-v1beta1)

### `saasservicemgmt.projects.locations.rolloutKinds.list`

- Versions: v1, v1beta1
- `GET https://saasservicemgmt.googleapis.com/v1/{+parent}/rolloutKinds`
- Retrieve a collection of rollout kinds.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`, `https://www.googleapis.com/auth/saasservicemgmt.readonly`
- Request: —; Response: [`ListRolloutKindsResponse`](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#listrolloutkindsresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `saasservicemgmt.projects.locations.rolloutKinds.patch`

- Versions: v1, v1beta1
- `PATCH https://saasservicemgmt.googleapis.com/v1/{+name}`
- Update a single rollout kind.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: [`RolloutKind` (v1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#rolloutkind), [`RolloutKind` (v1beta1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#rolloutkind-v1beta1); Response: [`RolloutKind` (v1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#rolloutkind), [`RolloutKind` (v1beta1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#rolloutkind-v1beta1)
- Request body fields that not every version has (Discovery documents): `locationType` (v1beta1 only). Send only the fields of the version you call.

### `saasservicemgmt.projects.locations.rollouts.create`

- Versions: v1, v1beta1
- `POST https://saasservicemgmt.googleapis.com/v1/{+parent}/rollouts`
- Create a new rollout.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: [`Rollout` (v1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#rollout), [`Rollout` (v1beta1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#rollout-v1beta1); Response: [`Rollout` (v1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#rollout), [`Rollout` (v1beta1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#rollout-v1beta1)
- Request body fields that not every version has (Discovery documents): `flagRelease` (v1beta1 only). Send only the fields of the version you call.

### `saasservicemgmt.projects.locations.rollouts.delete`

- Versions: v1, v1beta1
- `DELETE https://saasservicemgmt.googleapis.com/v1/{+name}`
- Delete a single rollout.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: —; Response: `Empty`

### `saasservicemgmt.projects.locations.rollouts.get`

- Versions: v1, v1beta1
- `GET https://saasservicemgmt.googleapis.com/v1/{+name}`
- Retrieve a single rollout.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`, `https://www.googleapis.com/auth/saasservicemgmt.readonly`
- Request: —; Response: [`Rollout` (v1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#rollout), [`Rollout` (v1beta1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#rollout-v1beta1)

### `saasservicemgmt.projects.locations.rollouts.list`

- Versions: v1, v1beta1
- `GET https://saasservicemgmt.googleapis.com/v1/{+parent}/rollouts`
- Retrieve a collection of rollouts.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`, `https://www.googleapis.com/auth/saasservicemgmt.readonly`
- Request: —; Response: [`ListRolloutsResponse`](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#listrolloutsresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `saasservicemgmt.projects.locations.rollouts.patch`

- Versions: v1, v1beta1
- `PATCH https://saasservicemgmt.googleapis.com/v1/{+name}`
- Update a single rollout.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: [`Rollout` (v1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#rollout), [`Rollout` (v1beta1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#rollout-v1beta1); Response: [`Rollout` (v1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#rollout), [`Rollout` (v1beta1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#rollout-v1beta1)
- Request body fields that not every version has (Discovery documents): `flagRelease` (v1beta1 only). Send only the fields of the version you call.

### `saasservicemgmt.projects.locations.saas.create`

- Versions: v1, v1beta1
- `POST https://saasservicemgmt.googleapis.com/v1/{+parent}/saas`
- Create a new saas.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: [`Saas`](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#saas) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: [`Saas`](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#saas) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `saasservicemgmt.projects.locations.saas.delete`

- Versions: v1, v1beta1
- `DELETE https://saasservicemgmt.googleapis.com/v1/{+name}`
- Delete a single saas.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: —; Response: `Empty`

### `saasservicemgmt.projects.locations.saas.get`

- Versions: v1, v1beta1
- `GET https://saasservicemgmt.googleapis.com/v1/{+name}`
- Retrieve a single saas.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`, `https://www.googleapis.com/auth/saasservicemgmt.readonly`
- Request: —; Response: [`Saas`](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#saas) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `saasservicemgmt.projects.locations.saas.list`

- Versions: v1, v1beta1
- `GET https://saasservicemgmt.googleapis.com/v1/{+parent}/saas`
- Retrieve a collection of saas.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`, `https://www.googleapis.com/auth/saasservicemgmt.readonly`
- Request: —; Response: [`ListSaasResponse`](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#listsaasresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `saasservicemgmt.projects.locations.saas.patch`

- Versions: v1, v1beta1
- `PATCH https://saasservicemgmt.googleapis.com/v1/{+name}`
- Update a single saas.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: [`Saas`](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#saas) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: [`Saas`](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#saas) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `saasservicemgmt.projects.locations.tenants.create`

- Versions: v1, v1beta1
- `POST https://saasservicemgmt.googleapis.com/v1/{+parent}/tenants`
- Create a new tenant.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: `Tenant`; Response: `Tenant`

### `saasservicemgmt.projects.locations.tenants.delete`

- Versions: v1, v1beta1
- `DELETE https://saasservicemgmt.googleapis.com/v1/{+name}`
- Delete a single tenant.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: —; Response: `Empty`

### `saasservicemgmt.projects.locations.tenants.get`

- Versions: v1, v1beta1
- `GET https://saasservicemgmt.googleapis.com/v1/{+name}`
- Retrieve a single tenant.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`, `https://www.googleapis.com/auth/saasservicemgmt.readonly`
- Request: —; Response: `Tenant`

### `saasservicemgmt.projects.locations.tenants.list`

- Versions: v1, v1beta1
- `GET https://saasservicemgmt.googleapis.com/v1/{+parent}/tenants`
- Retrieve a collection of tenants.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`, `https://www.googleapis.com/auth/saasservicemgmt.readonly`
- Request: —; Response: `ListTenantsResponse`

### `saasservicemgmt.projects.locations.tenants.patch`

- Versions: v1, v1beta1
- `PATCH https://saasservicemgmt.googleapis.com/v1/{+name}`
- Update a single tenant.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: `Tenant`; Response: `Tenant`

### `saasservicemgmt.projects.locations.unitGroupOperations.get`

- Versions: v1beta1
- `GET https://saasservicemgmt.googleapis.com/v1beta1/{+name}`
- Retrieve a single unit group operation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: —; Response: `UnitGroupOperation`

### `saasservicemgmt.projects.locations.unitGroupOperations.list`

- Versions: v1beta1
- `GET https://saasservicemgmt.googleapis.com/v1beta1/{+parent}/unitGroupOperations`
- Retrieve a collection of unit group operations.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: —; Response: `ListUnitGroupOperationsResponse`

### `saasservicemgmt.projects.locations.unitGroups.get`

- Versions: v1beta1
- `GET https://saasservicemgmt.googleapis.com/v1beta1/{+name}`
- Retrieve a single unit group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: —; Response: `UnitGroup`

### `saasservicemgmt.projects.locations.unitGroups.list`

- Versions: v1beta1
- `GET https://saasservicemgmt.googleapis.com/v1beta1/{+parent}/unitGroups`
- Retrieve a collection of unit groups.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: —; Response: `ListUnitGroupsResponse`

### `saasservicemgmt.projects.locations.unitKinds.create`

- Versions: v1, v1beta1
- `POST https://saasservicemgmt.googleapis.com/v1/{+parent}/unitKinds`
- Create a new unit kind.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: [`UnitKind` (v1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#unitkind), [`UnitKind` (v1beta1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#unitkind-v1beta1); Response: [`UnitKind` (v1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#unitkind), [`UnitKind` (v1beta1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#unitkind-v1beta1)
- Request body fields that not every version has (Discovery documents): `defaultFlagRevisions` (v1beta1 only). Send only the fields of the version you call.

### `saasservicemgmt.projects.locations.unitKinds.delete`

- Versions: v1, v1beta1
- `DELETE https://saasservicemgmt.googleapis.com/v1/{+name}`
- Delete a single unit kind.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: —; Response: `Empty`

### `saasservicemgmt.projects.locations.unitKinds.get`

- Versions: v1, v1beta1
- `GET https://saasservicemgmt.googleapis.com/v1/{+name}`
- Retrieve a single unit kind.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`, `https://www.googleapis.com/auth/saasservicemgmt.readonly`
- Request: —; Response: [`UnitKind` (v1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#unitkind), [`UnitKind` (v1beta1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#unitkind-v1beta1)

### `saasservicemgmt.projects.locations.unitKinds.list`

- Versions: v1, v1beta1
- `GET https://saasservicemgmt.googleapis.com/v1/{+parent}/unitKinds`
- Retrieve a collection of unit kinds.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`, `https://www.googleapis.com/auth/saasservicemgmt.readonly`
- Request: —; Response: [`ListUnitKindsResponse`](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#listunitkindsresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `saasservicemgmt.projects.locations.unitKinds.patch`

- Versions: v1, v1beta1
- `PATCH https://saasservicemgmt.googleapis.com/v1/{+name}`
- Update a single unit kind.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: [`UnitKind` (v1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#unitkind), [`UnitKind` (v1beta1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#unitkind-v1beta1); Response: [`UnitKind` (v1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#unitkind), [`UnitKind` (v1beta1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#unitkind-v1beta1)
- Request body fields that not every version has (Discovery documents): `defaultFlagRevisions` (v1beta1 only). Send only the fields of the version you call.

### `saasservicemgmt.projects.locations.unitOperations.create`

- Versions: v1, v1beta1
- `POST https://saasservicemgmt.googleapis.com/v1/{+parent}/unitOperations`
- Create a new unit operation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: [`UnitOperation` (v1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#unitoperation), [`UnitOperation` (v1beta1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#unitoperation-v1beta1); Response: [`UnitOperation` (v1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#unitoperation), [`UnitOperation` (v1beta1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#unitoperation-v1beta1)
- Request body fields that not every version has (Discovery documents): `flagUpdate` (v1beta1 only). Send only the fields of the version you call. Output-only response field that not every version has (Discovery documents): `error` (v1beta1 only; defined as `Output only` in the v1beta1 schema, so do not send it in a request body).

### `saasservicemgmt.projects.locations.unitOperations.delete`

- Versions: v1, v1beta1
- `DELETE https://saasservicemgmt.googleapis.com/v1/{+name}`
- Delete a single unit operation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: —; Response: `Empty`

### `saasservicemgmt.projects.locations.unitOperations.get`

- Versions: v1, v1beta1
- `GET https://saasservicemgmt.googleapis.com/v1/{+name}`
- Retrieve a single unit operation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`, `https://www.googleapis.com/auth/saasservicemgmt.readonly`
- Request: —; Response: [`UnitOperation` (v1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#unitoperation), [`UnitOperation` (v1beta1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#unitoperation-v1beta1)

### `saasservicemgmt.projects.locations.unitOperations.list`

- Versions: v1, v1beta1
- `GET https://saasservicemgmt.googleapis.com/v1/{+parent}/unitOperations`
- Retrieve a collection of unit operations.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`, `https://www.googleapis.com/auth/saasservicemgmt.readonly`
- Request: —; Response: [`ListUnitOperationsResponse`](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#listunitoperationsresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `saasservicemgmt.projects.locations.unitOperations.patch`

- Versions: v1, v1beta1
- `PATCH https://saasservicemgmt.googleapis.com/v1/{+name}`
- Update a single unit operation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: [`UnitOperation` (v1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#unitoperation), [`UnitOperation` (v1beta1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#unitoperation-v1beta1); Response: [`UnitOperation` (v1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#unitoperation), [`UnitOperation` (v1beta1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#unitoperation-v1beta1)
- Request body fields that not every version has (Discovery documents): `flagUpdate` (v1beta1 only). Send only the fields of the version you call. Output-only response field that not every version has (Discovery documents): `error` (v1beta1 only; defined as `Output only` in the v1beta1 schema, so do not send it in a request body).

### `saasservicemgmt.projects.locations.units.create`

- Versions: v1, v1beta1
- `POST https://saasservicemgmt.googleapis.com/v1/{+parent}/units`
- Create a new unit.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: [`Unit` (v1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#unit), [`Unit` (v1beta1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#unit-v1beta1); Response: [`Unit` (v1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#unit), [`Unit` (v1beta1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#unit-v1beta1)
- Request body fields that not every version has (Discovery documents): `deploymentLocation` (v1beta1 only). Send only the fields of the version you call. Output-only response fields that not every version has (Discovery documents): `engine`, `flagConfigName`, `flagRevisions`, `unitGroup` (v1beta1 only; defined as `Output only` in the v1beta1 schema, so do not send them in a request body).

### `saasservicemgmt.projects.locations.units.delete`

- Versions: v1, v1beta1
- `DELETE https://saasservicemgmt.googleapis.com/v1/{+name}`
- Delete a single unit.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: —; Response: `Empty`

### `saasservicemgmt.projects.locations.units.get`

- Versions: v1, v1beta1
- `GET https://saasservicemgmt.googleapis.com/v1/{+name}`
- Retrieve a single unit.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`, `https://www.googleapis.com/auth/saasservicemgmt.readonly`
- Request: —; Response: [`Unit` (v1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#unit), [`Unit` (v1beta1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#unit-v1beta1)

### `saasservicemgmt.projects.locations.units.list`

- Versions: v1, v1beta1
- `GET https://saasservicemgmt.googleapis.com/v1/{+parent}/units`
- Retrieve a collection of units.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`, `https://www.googleapis.com/auth/saasservicemgmt.readonly`
- Request: —; Response: [`ListUnitsResponse`](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#listunitsresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `saasservicemgmt.projects.locations.units.patch`

- Versions: v1, v1beta1
- `PATCH https://saasservicemgmt.googleapis.com/v1/{+name}`
- Update a single unit.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/saasservicemgmt.read-write`
- Request: [`Unit` (v1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#unit), [`Unit` (v1beta1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#unit-v1beta1); Response: [`Unit` (v1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#unit), [`Unit` (v1beta1)](../../rest-schemas/saasservicemgmt/saasservicemgmt.md#unit-v1beta1)
- Request body fields that not every version has (Discovery documents): `deploymentLocation` (v1beta1 only). Send only the fields of the version you call. Output-only response fields that not every version has (Discovery documents): `engine`, `flagConfigName`, `flagRevisions`, `unitGroup` (v1beta1 only; defined as `Output only` in the v1beta1 schema, so do not send them in a request body).

### Example request

Generated from the Discovery entry of `saasservicemgmt.projects.locations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION HTTP/1.1
Host: saasservicemgmt.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `saasservicemgmt.projects.locations.flagAttributes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the flag attribute. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `flagAttributeId` | query | string | yes | Required. The ID value for the new flag attribute. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.flagAttributes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the resource within a service. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/flagAttributes/{flagAttributesId}`. |
| `etag` | query | string | no | The etag known to the client for the expected state of the flag attribute. This is used with state-changing methods to prevent accidental overwrites when multiple user agents might be acting in parallel on the same resource. An etag wildcard provide optimistic concurrency based on the expected existence of the flag attribute. The Any wildcard (`*`) requires that the resource must already exists, and the Not Any wildcard (`!*`) requires that it must not. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.flagAttributes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the resource within a service. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/flagAttributes/{flagAttributesId}`. |

### `saasservicemgmt.projects.locations.flagAttributes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the flag attribute. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Filter the list as specified in https://google.aip.dev/160. |
| `orderBy` | query | string | no | Order results as specified in https://google.aip.dev/132. |
| `pageSize` | query | integer (int32) | no | The maximum number of flag attributes to send per page. |
| `pageToken` | query | string | no | The page token: If the next_page_token from a previous response is provided, this request will send the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListFlagAttributesResponse`); pass its value as `pageToken`. |

### `saasservicemgmt.projects.locations.flagAttributes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name (full URI of the resource) following the standard naming scheme: "projects/{project}/locations/{location}/flagAttributes/{flag_attribute_id}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/flagAttributes/{flagAttributesId}`. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Field mask is used to specify the fields to be overwritten in the FlagAttribute resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields in the FlagAttribute will be overwritten. |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.flagReleases.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the flag release. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `flagReleaseId` | query | string | yes | Required. The ID value for the new flag release. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.flagReleases.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the resource within a service. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/flagReleases/{flagReleasesId}`. |
| `etag` | query | string | no | The etag known to the client for the expected state of the flag release. This is used with state-changing methods to prevent accidental overwrites when multiple user agents might be acting in parallel on the same resource. An etag wildcard provide optimistic concurrency based on the expected existence of the flag release. The Any wildcard (`*`) requires that the resource must already exists, and the Not Any wildcard (`!*`) requires that it must not. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.flagReleases.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the resource within a service. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/flagReleases/{flagReleasesId}`. |

### `saasservicemgmt.projects.locations.flagReleases.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the flag release. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Filter the list as specified in https://google.aip.dev/160. |
| `orderBy` | query | string | no | Order results as specified in https://google.aip.dev/132. |
| `pageSize` | query | integer (int32) | no | The maximum number of flag releases to send per page. |
| `pageToken` | query | string | no | The page token: If the next_page_token from a previous response is provided, this request will send the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListFlagReleasesResponse`); pass its value as `pageToken`. |

### `saasservicemgmt.projects.locations.flagReleases.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name (full URI of the resource) following the standard naming scheme: "projects/{project}/locations/{location}/flagReleases/{flag_release_id}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/flagReleases/{flagReleasesId}`. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Field mask is used to specify the fields to be overwritten in the FlagRelease resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields in the FlagRelease will be overwritten. |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.flagRevisions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the flag revision. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `flagRevisionId` | query | string | yes | Required. The ID value for the new flag revision. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.flagRevisions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the resource within a service. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/flagRevisions/{flagRevisionsId}`. |
| `etag` | query | string | no | The etag known to the client for the expected state of the flag revision. This is used with state-changing methods to prevent accidental overwrites when multiple user agents might be acting in parallel on the same resource. An etag wildcard provide optimistic concurrency based on the expected existence of the flag revision. The Any wildcard (`*`) requires that the resource must already exists, and the Not Any wildcard (`!*`) requires that it must not. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.flagRevisions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the resource within a service. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/flagRevisions/{flagRevisionsId}`. |

### `saasservicemgmt.projects.locations.flagRevisions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the flag revision. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Filter the list as specified in https://google.aip.dev/160. |
| `orderBy` | query | string | no | Order results as specified in https://google.aip.dev/132. |
| `pageSize` | query | integer (int32) | no | The maximum number of flag revisions to send per page. |
| `pageToken` | query | string | no | The page token: If the next_page_token from a previous response is provided, this request will send the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListFlagRevisionsResponse`); pass its value as `pageToken`. |

### `saasservicemgmt.projects.locations.flagRevisions.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name (full URI of the resource) following the standard naming scheme: "projects/{project}/locations/{location}/flagRevisions/{flag_revision_id}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/flagRevisions/{flagRevisionsId}`. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Field mask is used to specify the fields to be overwritten in the FlagRevision resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields in the FlagRevision will be overwritten. |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.flags.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the flag. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `flagId` | query | string | yes | Required. The ID value for the new flag. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.flags.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the resource within a service. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/flags/{flagsId}`. |
| `etag` | query | string | no | The etag known to the client for the expected state of the flag. This is used with state-changing methods to prevent accidental overwrites when multiple user agents might be acting in parallel on the same resource. An etag wildcard provide optimistic concurrency based on the expected existence of the flag. The Any wildcard (`*`) requires that the resource must already exists, and the Not Any wildcard (`!*`) requires that it must not. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.flags.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the resource within a service. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/flags/{flagsId}`. |

### `saasservicemgmt.projects.locations.flags.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the flag. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Filter the list as specified in https://google.aip.dev/160. |
| `orderBy` | query | string | no | Order results as specified in https://google.aip.dev/132. |
| `pageSize` | query | integer (int32) | no | The maximum number of flags to send per page. |
| `pageToken` | query | string | no | The page token: If the next_page_token from a previous response is provided, this request will send the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListFlagsResponse`); pass its value as `pageToken`. |

### `saasservicemgmt.projects.locations.flags.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name (full URI of the resource) following the standard naming scheme: "projects/{project}/locations/{location}/flags/{flag_id}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/flags/{flagsId}`. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Field mask is used to specify the fields to be overwritten in the Flag resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields in the Flag will be overwritten. |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `saasservicemgmt.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `saasservicemgmt.projects.locations.releases.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the release. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `releaseId` | query | string | yes | Required. The ID value for the new release. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.releases.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the resource within a service. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/releases/{releasesId}`. |
| `etag` | query | string | no | The etag known to the client for the expected state of the release. This is used with state-changing methods to prevent accidental overwrites when multiple user agents might be acting in parallel on the same resource. An etag wildcard provide optimistic concurrency based on the expected existence of the release. The Any wildcard (`*`) requires that the resource must already exists, and the Not Any wildcard (`!*`) requires that it must not. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.releases.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the resource within a service. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/releases/{releasesId}`. |

### `saasservicemgmt.projects.locations.releases.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the release. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Filter the list as specified in https://google.aip.dev/160. |
| `orderBy` | query | string | no | Order results as specified in https://google.aip.dev/132. |
| `pageSize` | query | integer (int32) | no | The maximum number of releases to send per page. |
| `pageToken` | query | string | no | The page token: If the next_page_token from a previous response is provided, this request will send the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListReleasesResponse`); pass its value as `pageToken`. |

### `saasservicemgmt.projects.locations.releases.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name (full URI of the resource) following the standard naming scheme: "projects/{project}/locations/{location}/releases/{release}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/releases/{releasesId}`. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Field mask is used to specify the fields to be overwritten in the Release resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields in the Release will be overwritten. |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.rolloutKinds.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the rollout kind. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `rolloutKindId` | query | string | yes | Required. The ID value for the new rollout kind. |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.rolloutKinds.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the resource within a service. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/rolloutKinds/{rolloutKindsId}`. |
| `etag` | query | string | no | The etag known to the client for the expected state of the rollout kind. This is used with state-changing methods to prevent accidental overwrites when multiple user agents might be acting in parallel on the same resource. An etag wildcard provide optimistic concurrency based on the expected existence of the rollout kind. The Any wildcard (`*`) requires that the resource must already exists, and the Not Any wildcard (`!*`) requires that it must not. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.rolloutKinds.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the resource within a service. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/rolloutKinds/{rolloutKindsId}`. |

### `saasservicemgmt.projects.locations.rolloutKinds.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the rollout kind. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Filter the list as specified in https://google.aip.dev/160. |
| `orderBy` | query | string | no | Order results as specified in https://google.aip.dev/132. |
| `pageSize` | query | integer (int32) | no | The maximum number of rollout kinds to send per page. |
| `pageToken` | query | string | no | The page token: If the next_page_token from a previous response is provided, this request will send the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListRolloutKindsResponse`); pass its value as `pageToken`. |

### `saasservicemgmt.projects.locations.rolloutKinds.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name (full URI of the resource) following the standard naming scheme: "projects/{project}/locations/{location}/rolloutKinds/{rollout_kind_id}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/rolloutKinds/{rolloutKindsId}`. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Field mask is used to specify the fields to be overwritten in the RolloutKind resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields in the RolloutKind will be overwritten. |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.rollouts.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the rollout. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `rolloutId` | query | string | yes | Required. The ID value for the new rollout. |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.rollouts.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the resource within a service. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/rollouts/{rolloutsId}`. |
| `etag` | query | string | no | The etag known to the client for the expected state of the rollout. This is used with state-changing methods to prevent accidental overwrites when multiple user agents might be acting in parallel on the same resource. An etag wildcard provide optimistic concurrency based on the expected existence of the rollout. The Any wildcard (`*`) requires that the resource must already exists, and the Not Any wildcard (`!*`) requires that it must not. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.rollouts.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the resource within a service. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/rollouts/{rolloutsId}`. |

### `saasservicemgmt.projects.locations.rollouts.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the rollout. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Filter the list as specified in https://google.aip.dev/160. |
| `orderBy` | query | string | no | Order results as specified in https://google.aip.dev/132. |
| `pageSize` | query | integer (int32) | no | The maximum number of rollouts to send per page. |
| `pageToken` | query | string | no | The page token: If the next_page_token from a previous response is provided, this request will send the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListRolloutsResponse`); pass its value as `pageToken`. |

### `saasservicemgmt.projects.locations.rollouts.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name (full URI of the resource) following the standard naming scheme. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/rollouts/{rolloutsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Field mask is used to specify the fields to be overwritten in the Rollout resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields in the Rollout will be overwritten. |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.saas.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the saas. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `saasId` | query | string | yes | Required. The ID value for the new saas. |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.saas.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the resource within a service. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/saas/{saasId}`. |
| `etag` | query | string | no | The etag known to the client for the expected state of the saas. This is used with state-changing methods to prevent accidental overwrites when multiple user agents might be acting in parallel on the same resource. An etag wildcard provide optimistic concurrency based on the expected existence of the saas. The Any wildcard (`*`) requires that the resource must already exists, and the Not Any wildcard (`!*`) requires that it must not. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.saas.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the resource within a service. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/saas/{saasId}`. |

### `saasservicemgmt.projects.locations.saas.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the saas. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Filter the list as specified in https://google.aip.dev/160. |
| `orderBy` | query | string | no | Order results as specified in https://google.aip.dev/132. |
| `pageSize` | query | integer (int32) | no | The maximum number of saas to send per page. |
| `pageToken` | query | string | no | The page token: If the next_page_token from a previous response is provided, this request will send the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListSaasResponse`); pass its value as `pageToken`. |

### `saasservicemgmt.projects.locations.saas.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name (full URI of the resource) following the standard naming scheme: "projects/{project}/locations/{location}/saas/{saas}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/saas/{saasId}`. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Field mask is used to specify the fields to be overwritten in the Saas resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields in the Saas will be overwritten. |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.tenants.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the tenant. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `tenantId` | query | string | yes | Required. The ID value for the new tenant. |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.tenants.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the resource within a service. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tenants/{tenantsId}`. |
| `etag` | query | string | no | The etag known to the client for the expected state of the tenant. This is used with state-changing methods to prevent accidental overwrites when multiple user agents might be acting in parallel on the same resource. An etag wildcard provide optimistic concurrency based on the expected existence of the tenant. The Any wildcard (`*`) requires that the resource must already exists, and the Not Any wildcard (`!*`) requires that it must not. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.tenants.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the resource within a service. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tenants/{tenantsId}`. |

### `saasservicemgmt.projects.locations.tenants.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the tenant. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Filter the list as specified in https://google.aip.dev/160. |
| `orderBy` | query | string | no | Order results as specified in https://google.aip.dev/132. |
| `pageSize` | query | integer (int32) | no | The maximum number of tenants to send per page. |
| `pageToken` | query | string | no | The page token: If the next_page_token from a previous response is provided, this request will send the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListTenantsResponse`); pass its value as `pageToken`. |

### `saasservicemgmt.projects.locations.tenants.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name (full URI of the resource) following the standard naming scheme: "projects/{project}/locations/{location}/tenants/{tenant}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/tenants/{tenantsId}`. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Field mask is used to specify the fields to be overwritten in the Tenant resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields in the Tenant will be overwritten. |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.unitGroupOperations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the resource within a service. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/unitGroupOperations/{unitGroupOperationsId}`. |

### `saasservicemgmt.projects.locations.unitGroupOperations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the unit group operation. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Filter the list as specified in https://google.aip.dev/160. |
| `orderBy` | query | string | no | Order results as specified in https://google.aip.dev/132. |
| `pageSize` | query | integer (int32) | no | The maximum number of unit group operations to send per page. |
| `pageToken` | query | string | no | The page token: If the next_page_token from a previous response is provided, this request will send the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListUnitGroupOperationsResponse`); pass its value as `pageToken`. |

### `saasservicemgmt.projects.locations.unitGroups.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the resource within a service. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/unitGroups/{unitGroupsId}`. |

### `saasservicemgmt.projects.locations.unitGroups.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the unit group. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Filter the list as specified in https://google.aip.dev/160. |
| `orderBy` | query | string | no | Order results as specified in https://google.aip.dev/132. |
| `pageSize` | query | integer (int32) | no | The maximum number of unit groups to send per page. |
| `pageToken` | query | string | no | The page token: If the next_page_token from a previous response is provided, this request will send the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListUnitGroupsResponse`); pass its value as `pageToken`. |

### `saasservicemgmt.projects.locations.unitKinds.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the unit kind. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `unitKindId` | query | string | yes | Required. The ID value for the new unit kind. |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.unitKinds.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the resource within a service. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/unitKinds/{unitKindsId}`. |
| `etag` | query | string | no | The etag known to the client for the expected state of the unit kind. This is used with state-changing methods to prevent accidental overwrites when multiple user agents might be acting in parallel on the same resource. An etag wildcard provide optimistic concurrency based on the expected existence of the unit kind. The Any wildcard (`*`) requires that the resource must already exists, and the Not Any wildcard (`!*`) requires that it must not. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.unitKinds.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the resource within a service. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/unitKinds/{unitKindsId}`. |

### `saasservicemgmt.projects.locations.unitKinds.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the unit kind. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Filter the list as specified in https://google.aip.dev/160. |
| `orderBy` | query | string | no | Order results as specified in https://google.aip.dev/132. |
| `pageSize` | query | integer (int32) | no | The maximum number of unit kinds to send per page. |
| `pageToken` | query | string | no | The page token: If the next_page_token from a previous response is provided, this request will send the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListUnitKindsResponse`); pass its value as `pageToken`. |

### `saasservicemgmt.projects.locations.unitKinds.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name (full URI of the resource) following the standard naming scheme: "projects/{project}/locations/{location}/unitKinds/{unitKind}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/unitKinds/{unitKindsId}`. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Field mask is used to specify the fields to be overwritten in the UnitKind resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields in the UnitKind will be overwritten. |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.unitOperations.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the unit operation. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `unitOperationId` | query | string | yes | Required. The ID value for the new unit operation. |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.unitOperations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the resource within a service. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/unitOperations/{unitOperationsId}`. |
| `etag` | query | string | no | The etag known to the client for the expected state of the unit operation. This is used with state-changing methods to prevent accidental overwrites when multiple user agents might be acting in parallel on the same resource. An etag wildcard provide optimistic concurrency based on the expected existence of the unit operation. The Any wildcard (`*`) requires that the resource must already exists, and the Not Any wildcard (`!*`) requires that it must not. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.unitOperations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the resource within a service. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/unitOperations/{unitOperationsId}`. |

### `saasservicemgmt.projects.locations.unitOperations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the unit operation. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Filter the list as specified in https://google.aip.dev/160. |
| `orderBy` | query | string | no | Order results as specified in https://google.aip.dev/132. |
| `pageSize` | query | integer (int32) | no | The maximum number of unit operations to send per page. |
| `pageToken` | query | string | no | The page token: If the next_page_token from a previous response is provided, this request will send the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListUnitOperationsResponse`); pass its value as `pageToken`. |

### `saasservicemgmt.projects.locations.unitOperations.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name (full URI of the resource) following the standard naming scheme: "projects/{project}/locations/{location}/unitOperations/{unitOperation}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/unitOperations/{unitOperationsId}`. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Field mask is used to specify the fields to be overwritten in the UnitOperation resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields in the UnitOperation will be overwritten. |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.units.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the unit. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `unitId` | query | string | yes | Required. The ID value for the new unit. |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.units.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the resource within a service. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/units/{unitsId}`. |
| `etag` | query | string | no | The etag known to the client for the expected state of the unit. This is used with state-changing methods to prevent accidental overwrites when multiple user agents might be acting in parallel on the same resource. An etag wildcard provide optimistic concurrency based on the expected existence of the unit. The Any wildcard (`*`) requires that the resource must already exists, and the Not Any wildcard (`!*`) requires that it must not. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

### `saasservicemgmt.projects.locations.units.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the resource within a service. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/units/{unitsId}`. |

### `saasservicemgmt.projects.locations.units.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the unit. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Filter the list as specified in https://google.aip.dev/160. |
| `orderBy` | query | string | no | Order results as specified in https://google.aip.dev/132. |
| `pageSize` | query | integer (int32) | no | The maximum number of units to send per page. |
| `pageToken` | query | string | no | The page token: If the next_page_token from a previous response is provided, this request will send the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListUnitsResponse`); pass its value as `pageToken`. |

### `saasservicemgmt.projects.locations.units.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name (full URI of the resource) following the standard naming scheme: "projects/{project}/locations/{location}/units/{unit}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/units/{unitsId}`. |
| `requestId` | query | string | no | An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Field mask is used to specify the fields to be overwritten in the Unit resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields in the Unit will be overwritten. |
| `validateOnly` | query | boolean | no | If "validate_only" is set to true, the service will try to validate that this request would succeed, but will not actually make changes. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `saasservicemgmt` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/saasservicemgmt.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261111) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/saasservicemgmt.v1.json, v1beta1 (revision 20261111) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/saasservicemgmt.v1beta1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/saasservicemgmt/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Regional endpoints: the Discovery documents (`saasservicemgmt` v1 revision 20261111, v1beta1 revision 20261111) each list 23 endpoints of the form `https://saasservicemgmt.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-southeast2`, `australia-southeast2`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west15`, `europe-west3`, `europe-west6`, `me-central1`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `northamerica-south1`, `us-east1`, `us-east4`, `us-south1`, `us-west2`. The method URLs above use the global host `https://saasservicemgmt.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://saasservicemgmt.africa-south1.rep.googleapis.com/`) and keep the path.
- Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; the table omits that format and shows the format from the method's `flatPath`, which is the route that the method's URL takes. The original descriptions are in the Discovery documents under Source.
- Source: https://saasservicemgmt.googleapis.com/$discovery/rest?version=v1, https://saasservicemgmt.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
