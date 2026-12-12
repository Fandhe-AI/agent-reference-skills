---
source:
  - https://managedidentities.googleapis.com/$discovery/rest?version=v1
  - https://managedidentities.googleapis.com/$discovery/rest?version=v1beta1
  - https://managedidentities.googleapis.com/$discovery/rest?version=v1alpha1
---

# Managed Service for Microsoft Active Directory API REST API (managedidentities)

## Signature / Usage

Base URL: `https://managedidentities.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `managedidentities.projects.locations.get`

- Versions: v1, v1beta1, v1alpha1
- `GET https://managedidentities.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `managedidentities.projects.locations.global.domains.attachTrust`

- Versions: v1, v1beta1, v1alpha1
- `POST https://managedidentities.googleapis.com/v1/{+name}:attachTrust`
- Adds an AD trust to a domain.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`AttachTrustRequest`](../../rest-schemas/managedidentities/managedidentities.md#attachtrustrequest) (same fields in v1, v1beta1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `Operation`

### `managedidentities.projects.locations.global.domains.backups.create`

- Versions: v1, v1beta1, v1alpha1
- `POST https://managedidentities.googleapis.com/v1/{+parent}/backups`
- Creates a Backup for a domain.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Backup` (v1)](../../rest-schemas/managedidentities/managedidentities.md#backup), [`Backup` (v1beta1, v1alpha1)](../../rest-schemas/managedidentities/managedidentities.md#backup-v1beta1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `description` (v1beta1, v1alpha1 only). Send only the fields of the version you call.

### `managedidentities.projects.locations.global.domains.backups.delete`

- Versions: v1, v1beta1, v1alpha1
- `DELETE https://managedidentities.googleapis.com/v1/{+name}`
- Deletes identified Backup.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `managedidentities.projects.locations.global.domains.backups.get`

- Versions: v1, v1beta1, v1alpha1
- `GET https://managedidentities.googleapis.com/v1/{+name}`
- Gets details of a single Backup.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Backup` (v1)](../../rest-schemas/managedidentities/managedidentities.md#backup), [`Backup` (v1beta1, v1alpha1)](../../rest-schemas/managedidentities/managedidentities.md#backup-v1beta1)

### `managedidentities.projects.locations.global.domains.backups.getIamPolicy`

- Versions: v1, v1beta1, v1alpha1
- `GET https://managedidentities.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `managedidentities.projects.locations.global.domains.backups.list`

- Versions: v1, v1beta1, v1alpha1
- `GET https://managedidentities.googleapis.com/v1/{+parent}/backups`
- Lists Backup in the parent `projects/{projectsId}/locations/global/domains/{domainsId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListBackupsResponse`](../../rest-schemas/managedidentities/managedidentities.md#listbackupsresponse) (same fields in v1, v1beta1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `managedidentities.projects.locations.global.domains.backups.patch`

- Versions: v1, v1beta1, v1alpha1
- `PATCH https://managedidentities.googleapis.com/v1/{+name}`
- Updates the labels for specified Backup.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Backup` (v1)](../../rest-schemas/managedidentities/managedidentities.md#backup), [`Backup` (v1beta1, v1alpha1)](../../rest-schemas/managedidentities/managedidentities.md#backup-v1beta1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `description` (v1beta1, v1alpha1 only). Send only the fields of the version you call.

### `managedidentities.projects.locations.global.domains.backups.setIamPolicy`

- Versions: v1, v1beta1, v1alpha1
- `POST https://managedidentities.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `managedidentities.projects.locations.global.domains.backups.testIamPermissions`

- Versions: v1, v1beta1, v1alpha1
- `POST https://managedidentities.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `managedidentities.projects.locations.global.domains.checkMigrationPermission`

- Versions: v1, v1beta1, v1alpha1
- `POST https://managedidentities.googleapis.com/v1/{+domain}:checkMigrationPermission`
- CheckMigrationPermission API gets the current state of DomainMigration
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CheckMigrationPermissionRequest`; Response: `CheckMigrationPermissionResponse`

### `managedidentities.projects.locations.global.domains.create`

- Versions: v1, v1beta1, v1alpha1
- `POST https://managedidentities.googleapis.com/v1/{+parent}/domains`
- Creates a Microsoft AD domain.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Domain` (v1, v1beta1)](../../rest-schemas/managedidentities/managedidentities.md#domain), [`Domain` (v1alpha1)](../../rest-schemas/managedidentities/managedidentities.md#domain-v1alpha1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `managedIdentitiesAdminName` (v1alpha1 only); `admin` (v1, v1beta1 only). Send only the fields of the version you call.

### `managedidentities.projects.locations.global.domains.delete`

- Versions: v1, v1beta1, v1alpha1
- `DELETE https://managedidentities.googleapis.com/v1/{+name}`
- Deletes a domain.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `managedidentities.projects.locations.global.domains.detachTrust`

- Versions: v1, v1beta1, v1alpha1
- `POST https://managedidentities.googleapis.com/v1/{+name}:detachTrust`
- Removes an AD trust.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`DetachTrustRequest`](../../rest-schemas/managedidentities/managedidentities.md#detachtrustrequest) (same fields in v1, v1beta1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `Operation`

### `managedidentities.projects.locations.global.domains.disableMigration`

- Versions: v1, v1beta1, v1alpha1
- `POST https://managedidentities.googleapis.com/v1/{+domain}:disableMigration`
- Disable Domain Migration
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `DisableMigrationRequest`; Response: `Operation`

### `managedidentities.projects.locations.global.domains.domainJoinMachine`

- Versions: v1, v1beta1, v1alpha1
- `POST https://managedidentities.googleapis.com/v1/{+domain}:domainJoinMachine`
- DomainJoinMachine API joins a Compute Engine VM to the domain
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `DomainJoinMachineRequest`; Response: `DomainJoinMachineResponse`

### `managedidentities.projects.locations.global.domains.enableMigration`

- Versions: v1, v1beta1, v1alpha1
- `POST https://managedidentities.googleapis.com/v1/{+domain}:enableMigration`
- Enable Domain Migration
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`EnableMigrationRequest` (v1)](../../rest-schemas/managedidentities/managedidentities.md#enablemigrationrequest), [`EnableMigrationRequest` (v1beta1, v1alpha1)](../../rest-schemas/managedidentities/managedidentities.md#enablemigrationrequest-v1beta1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `enableDuration` (v1beta1, v1alpha1 only). Send only the fields of the version you call.

### `managedidentities.projects.locations.global.domains.extendSchema`

- Versions: v1, v1beta1, v1alpha1
- `POST https://managedidentities.googleapis.com/v1/{+domain}:extendSchema`
- Extend Schema for Domain
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ExtendSchemaRequest`; Response: `Operation`

### `managedidentities.projects.locations.global.domains.get`

- Versions: v1, v1beta1, v1alpha1
- `GET https://managedidentities.googleapis.com/v1/{+name}`
- Gets information about a domain.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Domain` (v1, v1beta1)](../../rest-schemas/managedidentities/managedidentities.md#domain), [`Domain` (v1alpha1)](../../rest-schemas/managedidentities/managedidentities.md#domain-v1alpha1)

### `managedidentities.projects.locations.global.domains.getIamPolicy`

- Versions: v1, v1beta1, v1alpha1
- `GET https://managedidentities.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `managedidentities.projects.locations.global.domains.getLdapssettings`

- Versions: v1, v1beta1, v1alpha1
- `GET https://managedidentities.googleapis.com/v1/{+name}/ldapssettings`
- Gets the domain ldaps settings.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `LDAPSSettings`

### `managedidentities.projects.locations.global.domains.list`

- Versions: v1, v1beta1, v1alpha1
- `GET https://managedidentities.googleapis.com/v1/{+parent}/domains`
- Lists domains in the parent `projects/{projectsId}/locations/global`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListDomainsResponse`](../../rest-schemas/managedidentities/managedidentities.md#listdomainsresponse) (same fields in v1, v1beta1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `managedidentities.projects.locations.global.domains.patch`

- Versions: v1, v1beta1, v1alpha1
- `PATCH https://managedidentities.googleapis.com/v1/{+name}`
- Updates the metadata and configuration of a domain.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Domain` (v1, v1beta1)](../../rest-schemas/managedidentities/managedidentities.md#domain), [`Domain` (v1alpha1)](../../rest-schemas/managedidentities/managedidentities.md#domain-v1alpha1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `managedIdentitiesAdminName` (v1alpha1 only); `admin` (v1, v1beta1 only). Send only the fields of the version you call.

### `managedidentities.projects.locations.global.domains.reconfigureTrust`

- Versions: v1, v1beta1, v1alpha1
- `POST https://managedidentities.googleapis.com/v1/{+name}:reconfigureTrust`
- Updates the DNS conditional forwarder.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`ReconfigureTrustRequest` (v1, v1beta1)](../../rest-schemas/managedidentities/managedidentities.md#reconfiguretrustrequest), [`ReconfigureTrustRequest` (v1alpha1)](../../rest-schemas/managedidentities/managedidentities.md#reconfiguretrustrequest-v1alpha1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `trust` (v1alpha1 only); `targetDnsIpAddresses`, `targetDomainName` (v1, v1beta1 only). Send only the fields of the version you call.

### `managedidentities.projects.locations.global.domains.resetAdminPassword`

- Versions: v1, v1beta1, v1alpha1
- `POST https://managedidentities.googleapis.com/v1/{+name}:resetAdminPassword`
- Resets a domain's administrator password.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ResetAdminPasswordRequest`; Response: `ResetAdminPasswordResponse`

### `managedidentities.projects.locations.global.domains.restore`

- Versions: v1, v1beta1, v1alpha1
- `POST https://managedidentities.googleapis.com/v1/{+name}:restore`
- RestoreDomain restores domain backup mentioned in the RestoreDomainRequest
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RestoreDomainRequest`; Response: `Operation`

### `managedidentities.projects.locations.global.domains.setIamPolicy`

- Versions: v1, v1beta1, v1alpha1
- `POST https://managedidentities.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `managedidentities.projects.locations.global.domains.sqlIntegrations.get`

- Versions: v1, v1beta1, v1alpha1
- `GET https://managedidentities.googleapis.com/v1/{+name}`
- Gets details of a single sqlIntegration.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`SqlIntegration` (v1, v1beta1)](../../rest-schemas/managedidentities/managedidentities.md#sqlintegration-1), [`SQLIntegration` (v1alpha1)](../../rest-schemas/managedidentities/managedidentities.md#sqlintegration)

### `managedidentities.projects.locations.global.domains.sqlIntegrations.list`

- Versions: v1, v1beta1, v1alpha1
- `GET https://managedidentities.googleapis.com/v1/{+parent}/sqlIntegrations`
- Lists SqlIntegrations in a given domain.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListSqlIntegrationsResponse` (v1, v1beta1)](../../rest-schemas/managedidentities/managedidentities.md#listsqlintegrationsresponse-1), [`ListSQLIntegrationsResponse` (v1alpha1)](../../rest-schemas/managedidentities/managedidentities.md#listsqlintegrationsresponse)

### `managedidentities.projects.locations.global.domains.testIamPermissions`

- Versions: v1, v1beta1, v1alpha1
- `POST https://managedidentities.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `managedidentities.projects.locations.global.domains.updateLdapssettings`

- Versions: v1, v1beta1, v1alpha1
- `PATCH https://managedidentities.googleapis.com/v1/{+name}/ldapssettings`
- Patches a single ldaps settings.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `LDAPSSettings`; Response: `Operation`

### `managedidentities.projects.locations.global.domains.validateTrust`

- Versions: v1, v1beta1, v1alpha1
- `POST https://managedidentities.googleapis.com/v1/{+name}:validateTrust`
- Validates a trust state, that the target domain is reachable, and that the target domain is able to accept incoming trust requests.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`ValidateTrustRequest`](../../rest-schemas/managedidentities/managedidentities.md#validatetrustrequest) (same fields in v1, v1beta1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `Operation`

### `managedidentities.projects.locations.global.operations.cancel`

- Versions: v1, v1beta1, v1alpha1
- `POST https://managedidentities.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `managedidentities.projects.locations.global.operations.delete`

- Versions: v1, v1beta1, v1alpha1
- `DELETE https://managedidentities.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `managedidentities.projects.locations.global.operations.get`

- Versions: v1, v1beta1, v1alpha1
- `GET https://managedidentities.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `managedidentities.projects.locations.global.operations.list`

- Versions: v1, v1beta1, v1alpha1
- `GET https://managedidentities.googleapis.com/v1/{+name}`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `managedidentities.projects.locations.global.peerings.create`

- Versions: v1, v1beta1, v1alpha1
- `POST https://managedidentities.googleapis.com/v1/{+parent}/peerings`
- Creates a Peering for Managed AD instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Peering`; Response: `Operation`

### `managedidentities.projects.locations.global.peerings.delete`

- Versions: v1, v1beta1, v1alpha1
- `DELETE https://managedidentities.googleapis.com/v1/{+name}`
- Deletes identified Peering.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `managedidentities.projects.locations.global.peerings.get`

- Versions: v1, v1beta1, v1alpha1
- `GET https://managedidentities.googleapis.com/v1/{+name}`
- Gets details of a single Peering.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Peering`

### `managedidentities.projects.locations.global.peerings.getIamPolicy`

- Versions: v1, v1beta1, v1alpha1
- `GET https://managedidentities.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `managedidentities.projects.locations.global.peerings.list`

- Versions: v1, v1beta1, v1alpha1
- `GET https://managedidentities.googleapis.com/v1/{+parent}/peerings`
- Lists Peerings in the parent `projects/{projectsId}/locations/global`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListPeeringsResponse`

### `managedidentities.projects.locations.global.peerings.patch`

- Versions: v1, v1beta1, v1alpha1
- `PATCH https://managedidentities.googleapis.com/v1/{+name}`
- Updates the labels for specified Peering.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Peering`; Response: `Operation`

### `managedidentities.projects.locations.global.peerings.setIamPolicy`

- Versions: v1, v1beta1, v1alpha1
- `POST https://managedidentities.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `managedidentities.projects.locations.global.peerings.testIamPermissions`

- Versions: v1, v1beta1, v1alpha1
- `POST https://managedidentities.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `managedidentities.projects.locations.list`

- Versions: v1, v1beta1, v1alpha1
- `GET https://managedidentities.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### Example request

Generated from the Discovery entry of `managedidentities.projects.locations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION HTTP/1.1
Host: managedidentities.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `managedidentities.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `managedidentities.projects.locations.global.domains.attachTrust` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource domain name, project name and location using the form: `projects/{project_id}/locations/global/domains/{domain_name}` |

### `managedidentities.projects.locations.global.domains.backups.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The domain resource name using the form: `projects/{project_id}/locations/global/domains/{domain_name}` |
| `backupId` | query | string | yes | Required. Backup Id, unique name to identify the backups with the following restrictions: \* Must be lowercase letters, numbers, and hyphens \* Must start with a letter. \* Must contain between 1-63 characters. \* Must end with a number or a letter. \* Must be unique within the domain. |

### `managedidentities.projects.locations.global.domains.backups.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The backup resource name using the form: `projects/{project_id}/locations/global/domains/{domain_name}/backups/{backup_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/domains/{domainsId}/backups/{backupsId}`. |

### `managedidentities.projects.locations.global.domains.backups.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The backup resource name using the form: `projects/{project_id}/locations/global/domains/{domain_name}/backups/{backup_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/domains/{domainsId}/backups/{backupsId}`. |

### `managedidentities.projects.locations.global.domains.backups.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/domains/{domainsId}/backups/{backupsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `managedidentities.projects.locations.global.domains.backups.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The domain resource name using the form: `projects/{project_id}/locations/global/domains/{domain_name}` |
| `filter` | query | string | no | Optional. Filter specifying constraints of a list operation. |
| `orderBy` | query | string | no | Optional. Specifies the ordering of results following syntax at https://cloud.google.com/apis/design/design_patterns#sorting_order. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of items to return. If not specified, a default value of 1000 will be used by the service. Regardless of the page_size value, the response may include a partial list and a caller should only rely on response's next_page_token to determine if there are more instances left to be queried. In the REST JSON response the field is `nextPageToken` (`ListBackupsResponse`). |
| `pageToken` | query | string | no | Optional. The `next_page_token` value returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`ListBackupsResponse`); pass its value as `pageToken`. |

### `managedidentities.projects.locations.global.domains.backups.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The unique name of the Backup in the form of `projects/{project_id}/locations/global/domains/{domain_name}/backups/{name}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/domains/{domainsId}/backups/{backupsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Mask of fields to update. At least one path must be supplied in this field. The elements of the repeated paths field may only include these fields from Backup: \* `labels` |

### `managedidentities.projects.locations.global.domains.backups.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/domains/{domainsId}/backups/{backupsId}`. |

### `managedidentities.projects.locations.global.domains.backups.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/domains/{domainsId}/backups/{backupsId}`. |

### `managedidentities.projects.locations.global.domains.checkMigrationPermission` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `domain` | path | string | yes | Required. The domain resource name using the form: `projects/{project_id}/locations/global/domains/{domain_name}` |

### `managedidentities.projects.locations.global.domains.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource project name and location using the form: `projects/{project_id}/locations/global`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global`. |
| `domainName` | query | string | yes | Required. The fully qualified domain name. e.g. mydomain.myorganization.com, with the following restrictions: \* Must contain only lowercase letters, numbers, periods and hyphens. \* Must start with a letter. \* Must contain between 2-64 characters. \* Must end with a number or a letter. \* Must not start with period. \* First segment length (mydomain for example above) shouldn't exceed 15 chars. \* The last segment cannot be fully numeric. \* Must be unique within the customer project. |

### `managedidentities.projects.locations.global.domains.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The domain resource name using the form: `projects/{project_id}/locations/global/domains/{domain_name}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/domains/{domainsId}`. |

### `managedidentities.projects.locations.global.domains.detachTrust` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource domain name, project name, and location using the form: `projects/{project_id}/locations/global/domains/{domain_name}` |

### `managedidentities.projects.locations.global.domains.disableMigration` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `domain` | path | string | yes | Required. The domain resource name using the form: `projects/{project_id}/locations/global/domains/{domain_name}` |

### `managedidentities.projects.locations.global.domains.domainJoinMachine` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `domain` | path | string | yes | Required. The domain resource name using the form: projects/{project_id}/locations/global/domains/{domain_name} |

### `managedidentities.projects.locations.global.domains.enableMigration` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `domain` | path | string | yes | Required. The domain resource name using the form: `projects/{project_id}/locations/global/domains/{domain_name}` |

### `managedidentities.projects.locations.global.domains.extendSchema` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `domain` | path | string | yes | Required. The domain resource name using the form: `projects/{project_id}/locations/global/domains/{domain_name}` |

### `managedidentities.projects.locations.global.domains.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The domain resource name using the form: `projects/{project_id}/locations/global/domains/{domain_name}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/domains/{domainsId}`. |

### `managedidentities.projects.locations.global.domains.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/domains/{domainsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `managedidentities.projects.locations.global.domains.getLdapssettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The domain resource name using the form: `projects/{project_id}/locations/global/domains/{domain_name}` |

### `managedidentities.projects.locations.global.domains.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the domain location using the form: `projects/{project_id}/locations/global`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global`. |
| `filter` | query | string | no | Optional. A filter specifying constraints of a list operation. For example, `Domain.fqdn="mydomain.myorginization"`. |
| `orderBy` | query | string | no | Optional. Specifies the ordering of results. See Sorting order (https://cloud.google.com/apis/design/design_patterns#sorting_order) for more information. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of items to return. If not specified, a default value of 1000 will be used. Regardless of the page_size value, the response may include a partial list. Callers should rely on a response's next_page_token to determine if there are additional results to list. In the REST JSON response the field is `nextPageToken` (`ListDomainsResponse`). |
| `pageToken` | query | string | no | Optional. The `next_page_token` value returned from a previous ListDomainsRequest request, if any. In the REST JSON response the field is `nextPageToken` (`ListDomainsResponse`); pass its value as `pageToken`. |

### `managedidentities.projects.locations.global.domains.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The unique name of the domain using the form: `projects/{project_id}/locations/global/domains/{domain_name}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/domains/{domainsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Mask of fields to update. At least one path must be supplied in this field. The elements of the repeated paths field may only include fields from Domain: \* `labels` \* `locations` \* `authorized_networks` \* `audit_logs_enabled`. In the REST URL, send each path in lowerCamelCase: `authorizedNetworks`, `auditLogsEnabled` (see Notes). |

### `managedidentities.projects.locations.global.domains.reconfigureTrust` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource domain name, project name and location using the form: `projects/{project_id}/locations/global/domains/{domain_name}` |

### `managedidentities.projects.locations.global.domains.resetAdminPassword` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The domain resource name using the form: `projects/{project_id}/locations/global/domains/{domain_name}` |

### `managedidentities.projects.locations.global.domains.restore` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name for the domain to which the backup belongs. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/domains/{domainsId}`. |

### `managedidentities.projects.locations.global.domains.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/domains/{domainsId}`. |

### `managedidentities.projects.locations.global.domains.sqlIntegrations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. SQLIntegration resource name using the form: `projects/{project_id}/locations/global/domains/{domain}/sqlIntegrations/{name}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/domains/{domainsId}/sqlIntegrations/{sqlIntegrationsId}`. |

### `managedidentities.projects.locations.global.domains.sqlIntegrations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the SqlIntegrations using the form: `projects/{project_id}/locations/global/domains/*` |
| `filter` | query | string | no | Optional. Filter specifying constraints of a list operation. For example, `SqlIntegration.name="sql"`. |
| `orderBy` | query | string | no | Optional. Specifies the ordering of results following syntax at https://cloud.google.com/apis/design/design_patterns#sorting_order. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of items to return. If not specified, a default value of 1000 will be used by the service. Regardless of the page_size value, the response may include a partial list and a caller should only rely on response's next_page_token to determine if there are more instances left to be queried. In the REST JSON response the field is `nextPageToken` (`ListSqlIntegrationsResponse`). |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`ListSqlIntegrationsResponse`); pass its value as `pageToken`. |

### `managedidentities.projects.locations.global.domains.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/domains/{domainsId}`. |

### `managedidentities.projects.locations.global.domains.updateLdapssettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource name of the LDAPS settings. Uses the form: `projects/{project}/locations/{location}/domains/{domain}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/domains/{domainsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Mask of fields to update. At least one path must be supplied in this field. For the `FieldMask` definition, see https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#fieldmask |

### `managedidentities.projects.locations.global.domains.validateTrust` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource domain name, project name, and location using the form: `projects/{project_id}/locations/global/domains/{domain_name}` |

### `managedidentities.projects.locations.global.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/operations/{operationsId}`. |

### `managedidentities.projects.locations.global.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/operations/{operationsId}`. |

### `managedidentities.projects.locations.global.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/operations/{operationsId}`. |

### `managedidentities.projects.locations.global.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/operations`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `managedidentities.projects.locations.global.peerings.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource project name and location using the form: `projects/{project_id}/locations/global`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global`. |
| `peeringId` | query | string | yes | Required. Peering Id, unique name to identify peering. It should follow the regex format "^(?:\[a-z\](?:\[-a-z0-9\]{0,61}\[a-z0-9\])?)$" |

### `managedidentities.projects.locations.global.peerings.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Peering resource name using the form: `projects/{project_id}/locations/global/peerings/{peering_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/peerings/{peeringsId}`. |

### `managedidentities.projects.locations.global.peerings.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Peering resource name using the form: `projects/{project_id}/locations/global/peerings/{peering_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/peerings/{peeringsId}`. |

### `managedidentities.projects.locations.global.peerings.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/peerings/{peeringsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `managedidentities.projects.locations.global.peerings.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the peering location using the form: `projects/{project_id}/locations/global`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global`. |
| `filter` | query | string | no | Optional. Filter specifying constraints of a list operation. For example, `peering.authorized_network="projects/myprojectid/global/networks/mynetwork"`. |
| `orderBy` | query | string | no | Optional. Specifies the ordering of results following syntax at https://cloud.google.com/apis/design/design_patterns#sorting_order. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of items to return. If not specified, a default value of 1000 will be used by the service. Regardless of the page_size value, the response may include a partial list and a caller should only rely on response's next_page_token to determine if there are more instances left to be queried. In the REST JSON response the field is `nextPageToken` (`ListPeeringsResponse`). |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`ListPeeringsResponse`); pass its value as `pageToken`. |

### `managedidentities.projects.locations.global.peerings.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Unique name of the peering in this scope including projects and location using the form: `projects/{project_id}/locations/global/peerings/{peering_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/peerings/{peeringsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Mask of fields to update. At least one path must be supplied in this field. The elements of the repeated paths field may only include these fields from Peering: \* `labels` |

### `managedidentities.projects.locations.global.peerings.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/peerings/{peeringsId}`. |

### `managedidentities.projects.locations.global.peerings.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/peerings/{peeringsId}`. |

### `managedidentities.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1, v1alpha1 of `managedidentities` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/managedidentities.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260424) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/managedidentities.v1.json, v1beta1 (revision 20260424) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/managedidentities.v1beta1.json, v1alpha1 (revision 20260424) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/managedidentities.v1alpha1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/managedidentities/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `managedidentities.projects.locations.global.domains.backups.list` is "Lists Backup in a given project.", but the path pattern of `parent` is `^projects/[^/]+/locations/global/domains/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `managedidentities.projects.locations.global.domains.list` is "Lists domains in a project.", but the path pattern of `parent` is `^projects/[^/]+/locations/global$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `managedidentities.projects.locations.global.peerings.list` is "Lists Peerings in a given project.", but the path pattern of `parent` is `^projects/[^/]+/locations/global$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `managedidentities.projects.locations.global.domains.backups.patch`, `name` in `managedidentities.projects.locations.global.peerings.patch`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Added to the Discovery description: the `pageToken` rows of `managedidentities.projects.locations.global.domains.backups.list`, `managedidentities.projects.locations.global.domains.list`, `managedidentities.projects.locations.global.domains.sqlIntegrations.list`, `managedidentities.projects.locations.global.operations.list`, `managedidentities.projects.locations.global.peerings.list` and `managedidentities.projects.locations.list` end with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Added to the Discovery description: the `pageSize` rows of `managedidentities.projects.locations.global.domains.backups.list`, `managedidentities.projects.locations.global.domains.list`, `managedidentities.projects.locations.global.domains.sqlIntegrations.list` and `managedidentities.projects.locations.global.peerings.list` end with "In the REST JSON response the field is `nextPageToken` (...)."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.".
- Source: https://managedidentities.googleapis.com/$discovery/rest?version=v1, https://managedidentities.googleapis.com/$discovery/rest?version=v1beta1, https://managedidentities.googleapis.com/$discovery/rest?version=v1alpha1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
