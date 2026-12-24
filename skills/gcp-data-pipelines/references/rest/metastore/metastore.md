---
source:
  - https://metastore.googleapis.com/$discovery/rest?version=v1
  - https://metastore.googleapis.com/$discovery/rest?version=v1beta
  - https://metastore.googleapis.com/$discovery/rest?version=v1alpha
---

# Dataproc Metastore API REST API (metastore)

## Signature / Usage

Base URL: `https://metastore.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `metastore.projects.locations.federations.create`

- Versions: v1, v1beta, v1alpha
- `POST https://metastore.googleapis.com/v1/{+parent}/federations`
- Creates a metastore federation in a project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Federation`](../../rest-schemas/metastore/metastore.md#federation) (same fields in v1, v1beta, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `Operation`

### `metastore.projects.locations.federations.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://metastore.googleapis.com/v1/{+name}`
- Deletes a single federation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `metastore.projects.locations.federations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://metastore.googleapis.com/v1/{+name}`
- Gets the details of a single federation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Federation`](../../rest-schemas/metastore/metastore.md#federation) (same fields in v1, v1beta, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `metastore.projects.locations.federations.getIamPolicy`

- Versions: v1, v1beta, v1alpha
- `GET https://metastore.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `metastore.projects.locations.federations.list`

- Versions: v1, v1beta, v1alpha
- `GET https://metastore.googleapis.com/v1/{+parent}/federations`
- Lists federations in a project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListFederationsResponse`](../../rest-schemas/metastore/metastore.md#listfederationsresponse) (same fields in v1, v1beta, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `metastore.projects.locations.federations.patch`

- Versions: v1, v1beta, v1alpha
- `PATCH https://metastore.googleapis.com/v1/{+name}`
- Updates the fields of a federation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Federation`](../../rest-schemas/metastore/metastore.md#federation) (same fields in v1, v1beta, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `Operation`

### `metastore.projects.locations.federations.setIamPolicy`

- Versions: v1, v1beta, v1alpha
- `POST https://metastore.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy.Can return NOT_FOUND, INVALID_ARGUMENT, and PERMISSION_DENIED errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `metastore.projects.locations.federations.testIamPermissions`

- Versions: v1, v1beta, v1alpha
- `POST https://metastore.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a NOT_FOUND error.Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `metastore.projects.locations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://metastore.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `metastore.projects.locations.list`

- Versions: v1, v1beta, v1alpha
- `GET https://metastore.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service.This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: Global locations: If name is empty, the method lists the public locations available to all projects. Project-specific locations: If name follows the format projects/{project}, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project.For gRPC and client library implementations, the resource name is passed as the name field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `metastore.projects.locations.operations.cancel`

- Versions: v1, v1beta, v1alpha
- `POST https://metastore.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns google.rpc.Code.UNIMPLEMENTED. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of 1, corresponding to Code.CANCELLED.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `metastore.projects.locations.operations.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://metastore.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns google.rpc.Code.UNIMPLEMENTED.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `metastore.projects.locations.operations.get`

- Versions: v1, v1beta, v1alpha
- `GET https://metastore.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `metastore.projects.locations.operations.list`

- Versions: v1, v1beta, v1alpha
- `GET https://metastore.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns UNIMPLEMENTED.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `metastore.projects.locations.services.alterLocation`

- Versions: v1, v1beta, v1alpha
- `POST https://metastore.googleapis.com/v1/{+service}:alterLocation`
- Alter metadata resource location. The metadata resource can be a database, table, or partition. This functionality only updates the parent directory for the respective metadata resource and does not transfer any existing data to the new location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AlterMetadataResourceLocationRequest`; Response: `Operation`

### `metastore.projects.locations.services.alterTableProperties`

- Versions: v1, v1beta, v1alpha
- `POST https://metastore.googleapis.com/v1/{+service}:alterTableProperties`
- Alter metadata table properties.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AlterTablePropertiesRequest`; Response: `Operation`

### `metastore.projects.locations.services.backups.create`

- Versions: v1, v1beta, v1alpha
- `POST https://metastore.googleapis.com/v1/{+parent}/backups`
- Creates a new backup in the parent `projects/{projectsId}/locations/{locationsId}/services/{servicesId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Backup`](../../rest-schemas/metastore/metastore.md#backup) (same fields in v1, v1beta, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `Operation`

### `metastore.projects.locations.services.backups.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://metastore.googleapis.com/v1/{+name}`
- Deletes a single backup.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `metastore.projects.locations.services.backups.get`

- Versions: v1, v1beta, v1alpha
- `GET https://metastore.googleapis.com/v1/{+name}`
- Gets details of a single backup.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Backup`](../../rest-schemas/metastore/metastore.md#backup) (same fields in v1, v1beta, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `metastore.projects.locations.services.backups.getIamPolicy`

- Versions: v1, v1beta, v1alpha
- `GET https://metastore.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `metastore.projects.locations.services.backups.list`

- Versions: v1, v1beta, v1alpha
- `GET https://metastore.googleapis.com/v1/{+parent}/backups`
- Lists backups in a service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListBackupsResponse`](../../rest-schemas/metastore/metastore.md#listbackupsresponse) (same fields in v1, v1beta, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `metastore.projects.locations.services.backups.setIamPolicy`

- Versions: v1, v1beta, v1alpha
- `POST https://metastore.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy.Can return NOT_FOUND, INVALID_ARGUMENT, and PERMISSION_DENIED errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `metastore.projects.locations.services.backups.testIamPermissions`

- Versions: v1beta, v1alpha
- `POST https://metastore.googleapis.com/v1beta/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a NOT_FOUND error.Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `metastore.projects.locations.services.cancelMigration`

- Versions: v1, v1beta, v1alpha
- `POST https://metastore.googleapis.com/v1/{+service}:cancelMigration`
- Cancels the ongoing Managed Migration process.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelMigrationRequest`; Response: `Operation`

### `metastore.projects.locations.services.completeMigration`

- Versions: v1, v1beta, v1alpha
- `POST https://metastore.googleapis.com/v1/{+service}:completeMigration`
- Completes the managed migration process. The Dataproc Metastore service will switch to using its own backend database after successful migration.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CompleteMigrationRequest`; Response: `Operation`

### `metastore.projects.locations.services.create`

- Versions: v1, v1beta, v1alpha
- `POST https://metastore.googleapis.com/v1/{+parent}/services`
- Creates a metastore service in a project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Service` (v1)](../../rest-schemas/metastore/metastore.md#service), [`Service` (v1beta, v1alpha)](../../rest-schemas/metastore/metastore.md#service-v1beta); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `multiRegionConfig` (v1beta, v1alpha only). Send only the fields of the version you call.

### `metastore.projects.locations.services.databases.getIamPolicy`

- Versions: v1, v1beta, v1alpha
- `GET https://metastore.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `metastore.projects.locations.services.databases.setIamPolicy`

- Versions: v1, v1beta, v1alpha
- `POST https://metastore.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy.Can return NOT_FOUND, INVALID_ARGUMENT, and PERMISSION_DENIED errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `metastore.projects.locations.services.databases.tables.getIamPolicy`

- Versions: v1, v1beta, v1alpha
- `GET https://metastore.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `metastore.projects.locations.services.databases.tables.setIamPolicy`

- Versions: v1, v1beta, v1alpha
- `POST https://metastore.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy.Can return NOT_FOUND, INVALID_ARGUMENT, and PERMISSION_DENIED errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `metastore.projects.locations.services.databases.tables.testIamPermissions`

- Versions: v1beta, v1alpha
- `POST https://metastore.googleapis.com/v1beta/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a NOT_FOUND error.Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `metastore.projects.locations.services.databases.testIamPermissions`

- Versions: v1beta, v1alpha
- `POST https://metastore.googleapis.com/v1beta/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a NOT_FOUND error.Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `metastore.projects.locations.services.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://metastore.googleapis.com/v1/{+name}`
- Deletes a single service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `metastore.projects.locations.services.exportMetadata`

- Versions: v1, v1beta, v1alpha
- `POST https://metastore.googleapis.com/v1/{+service}:exportMetadata`
- Exports metadata from a service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ExportMetadataRequest`; Response: `Operation`

### `metastore.projects.locations.services.get`

- Versions: v1, v1beta, v1alpha
- `GET https://metastore.googleapis.com/v1/{+name}`
- Gets the details of a single service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Service` (v1)](../../rest-schemas/metastore/metastore.md#service), [`Service` (v1beta, v1alpha)](../../rest-schemas/metastore/metastore.md#service-v1beta)

### `metastore.projects.locations.services.getIamPolicy`

- Versions: v1, v1beta, v1alpha
- `GET https://metastore.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `metastore.projects.locations.services.list`

- Versions: v1, v1beta, v1alpha
- `GET https://metastore.googleapis.com/v1/{+parent}/services`
- Lists services in a project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListServicesResponse`](../../rest-schemas/metastore/metastore.md#listservicesresponse) (same fields in v1, v1beta, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `metastore.projects.locations.services.metadataImports.create`

- Versions: v1, v1beta, v1alpha
- `POST https://metastore.googleapis.com/v1/{+parent}/metadataImports`
- Creates a new MetadataImport in the parent `projects/{projectsId}/locations/{locationsId}/services/{servicesId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `MetadataImport`; Response: `Operation`

### `metastore.projects.locations.services.metadataImports.get`

- Versions: v1, v1beta, v1alpha
- `GET https://metastore.googleapis.com/v1/{+name}`
- Gets details of a single import.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `MetadataImport`

### `metastore.projects.locations.services.metadataImports.list`

- Versions: v1, v1beta, v1alpha
- `GET https://metastore.googleapis.com/v1/{+parent}/metadataImports`
- Lists imports in a service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListMetadataImportsResponse`

### `metastore.projects.locations.services.metadataImports.patch`

- Versions: v1, v1beta, v1alpha
- `PATCH https://metastore.googleapis.com/v1/{+name}`
- Updates a single import. Only the description field of MetadataImport is supported to be updated.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `MetadataImport`; Response: `Operation`

### `metastore.projects.locations.services.migrationExecutions.delete`

- Versions: v1, v1beta, v1alpha
- `DELETE https://metastore.googleapis.com/v1/{+name}`
- Deletes a single migration execution.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `metastore.projects.locations.services.migrationExecutions.get`

- Versions: v1, v1beta, v1alpha
- `GET https://metastore.googleapis.com/v1/{+name}`
- Gets details of a single migration execution.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`MigrationExecution`](../../rest-schemas/metastore/metastore.md#migrationexecution) (same fields in v1, v1beta, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `metastore.projects.locations.services.migrationExecutions.list`

- Versions: v1, v1beta, v1alpha
- `GET https://metastore.googleapis.com/v1/{+parent}/migrationExecutions`
- Lists migration executions on a service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListMigrationExecutionsResponse`](../../rest-schemas/metastore/metastore.md#listmigrationexecutionsresponse) (same fields in v1, v1beta, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `metastore.projects.locations.services.moveTableToDatabase`

- Versions: v1, v1beta, v1alpha
- `POST https://metastore.googleapis.com/v1/{+service}:moveTableToDatabase`
- Move a table to another database.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `MoveTableToDatabaseRequest`; Response: `Operation`

### `metastore.projects.locations.services.patch`

- Versions: v1, v1beta, v1alpha
- `PATCH https://metastore.googleapis.com/v1/{+name}`
- Updates the parameters of a single service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Service` (v1)](../../rest-schemas/metastore/metastore.md#service), [`Service` (v1beta, v1alpha)](../../rest-schemas/metastore/metastore.md#service-v1beta); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `multiRegionConfig` (v1beta, v1alpha only). Send only the fields of the version you call.

### `metastore.projects.locations.services.queryMetadata`

- Versions: v1, v1beta, v1alpha
- `POST https://metastore.googleapis.com/v1/{+service}:queryMetadata`
- Query Dataproc Metastore metadata.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `QueryMetadataRequest`; Response: `Operation`

### `metastore.projects.locations.services.removeIamPolicy`

- Versions: v1beta, v1alpha
- `POST https://metastore.googleapis.com/v1beta/{+resource}:removeIamPolicy`
- Removes the attached IAM policies for a resource
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RemoveIamPolicyRequest`; Response: `RemoveIamPolicyResponse`

### `metastore.projects.locations.services.restore`

- Versions: v1, v1beta, v1alpha
- `POST https://metastore.googleapis.com/v1/{+service}:restore`
- Restores a service from a backup.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RestoreServiceRequest`; Response: `Operation`

### `metastore.projects.locations.services.setIamPolicy`

- Versions: v1, v1beta, v1alpha
- `POST https://metastore.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy.Can return NOT_FOUND, INVALID_ARGUMENT, and PERMISSION_DENIED errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `metastore.projects.locations.services.startMigration`

- Versions: v1, v1beta, v1alpha
- `POST https://metastore.googleapis.com/v1/{+service}:startMigration`
- Starts the Managed Migration process.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`StartMigrationRequest`](../../rest-schemas/metastore/metastore.md#startmigrationrequest) (same fields in v1, v1beta, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `Operation`

### `metastore.projects.locations.services.testIamPermissions`

- Versions: v1, v1beta, v1alpha
- `POST https://metastore.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a NOT_FOUND error.Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### Example request

Generated from the Discovery entry of `metastore.projects.locations.federations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/federations/FEDERATION HTTP/1.1
Host: metastore.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `metastore.projects.locations.federations.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The relative resource name of the location in which to create a federation service, in the following form:projects/{project_number}/locations/{location_id}. |
| `federationId` | query | string | yes | Required. The ID of the metastore federation, which is used as the final component of the metastore federation's name.This value must be between 2 and 63 characters long inclusive, begin with a letter, end with a letter or number, and consist of alpha-numeric ASCII characters or hyphens. |
| `requestId` | query | string | no | Optional. A request ID. Specify a unique request ID to allow the server to ignore the request if it has completed. The server will ignore subsequent requests that provide a duplicate request ID for at least 60 minutes after the first request.For example, if an initial request times out, followed by another request with the same request ID, the server ignores the second request to prevent the creation of duplicate commitments.The request ID must be a valid UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier#Format) A zero UUID (00000000-0000-0000-0000-000000000000) is not supported. |

### `metastore.projects.locations.federations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The relative resource name of the metastore federation to delete, in the following form:projects/{project_number}/locations/{location_id}/federations/{federation_id}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/federations/{federationsId}`. |
| `requestId` | query | string | no | Optional. A request ID. Specify a unique request ID to allow the server to ignore the request if it has completed. The server will ignore subsequent requests that provide a duplicate request ID for at least 60 minutes after the first request.For example, if an initial request times out, followed by another request with the same request ID, the server ignores the second request to prevent the creation of duplicate commitments.The request ID must be a valid UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier#Format) A zero UUID (00000000-0000-0000-0000-000000000000) is not supported. |

### `metastore.projects.locations.federations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The relative resource name of the metastore federation to retrieve, in the following form:projects/{project_number}/locations/{location_id}/federations/{federation_id}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/federations/{federationsId}`. |

### `metastore.projects.locations.federations.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/federations/{federationsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy.Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected.Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset.The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1.To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `metastore.projects.locations.federations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The relative resource name of the location of metastore federations to list, in the following form: projects/{project_number}/locations/{location_id}. |
| `filter` | query | string | no | Optional. The filter to apply to list results. |
| `orderBy` | query | string | no | Optional. Specify the ordering of results as described in Sorting Order (https://cloud.google.com/apis/design/design_patterns#sorting_order). If not specified, the results will be sorted in the default order. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of federations to return. The response may contain less than the maximum number. If unspecified, no more than 500 services are returned. The maximum value is 1000; values above 1000 are changed to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous ListFederationServices call. Provide this token to retrieve the subsequent page.To retrieve the first page, supply an empty page token.When paginating, other parameters provided to ListFederationServices must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListFederationsResponse`); pass its value as `pageToken`. |

### `metastore.projects.locations.federations.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The relative resource name of the federation, of the form: projects/{project_number}/locations/{location_id}/federations/{federation_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/federations/{federationsId}\`. |
| `requestId` | query | string | no | Optional. A request ID. Specify a unique request ID to allow the server to ignore the request if it has completed. The server will ignore subsequent requests that provide a duplicate request ID for at least 60 minutes after the first request.For example, if an initial request times out, followed by another request with the same request ID, the server ignores the second request to prevent the creation of duplicate commitments.The request ID must be a valid UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier#Format) A zero UUID (00000000-0000-0000-0000-000000000000) is not supported. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. A field mask used to specify the fields to be overwritten in the metastore federation resource by the update. Fields specified in the update_mask are relative to the resource (not to the full request). A field is overwritten if it is in the mask. |

### `metastore.projects.locations.federations.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/federations/{federationsId}`. |

### `metastore.projects.locations.federations.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/federations/{federationsId}`. |

### `metastore.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `metastore.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like "displayName=tokyo", and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the next_page_token field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `metastore.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `metastore.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `metastore.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `metastore.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to true, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field.This can only be true when reading across collections. For example, when parent is set to "projects/example/locations/-".This field is not supported by default and will result in an UNIMPLEMENTED error if set unless explicitly documented otherwise in service or product specific documentation. |

### `metastore.projects.locations.services.alterLocation` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `service` | path | string | yes | Required. The relative resource name of the metastore service to mutate metadata, in the following format:projects/{project_id}/locations/{location_id}/services/{service_id}. |

### `metastore.projects.locations.services.alterTableProperties` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `service` | path | string | yes | Required. The relative resource name of the Dataproc Metastore service that's being used to mutate metadata table properties, in the following format:projects/{project_id}/locations/{location_id}/services/{service_id}. |

### `metastore.projects.locations.services.backups.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The relative resource name of the service in which to create a backup of the following form:projects/{project_number}/locations/{location_id}/services/{service_id}. |
| `backupId` | query | string | yes | Required. The ID of the backup, which is used as the final component of the backup's name.This value must be between 1 and 64 characters long, begin with a letter, end with a letter or number, and consist of alpha-numeric ASCII characters or hyphens. |
| `requestId` | query | string | no | Optional. A request ID. Specify a unique request ID to allow the server to ignore the request if it has completed. The server will ignore subsequent requests that provide a duplicate request ID for at least 60 minutes after the first request.For example, if an initial request times out, followed by another request with the same request ID, the server ignores the second request to prevent the creation of duplicate commitments.The request ID must be a valid UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier#Format) A zero UUID (00000000-0000-0000-0000-000000000000) is not supported. |

### `metastore.projects.locations.services.backups.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The relative resource name of the backup to delete, in the following form:projects/{project_number}/locations/{location_id}/services/{service_id}/backups/{backup_id}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/services/{servicesId}/backups/{backupsId}`. |
| `requestId` | query | string | no | Optional. A request ID. Specify a unique request ID to allow the server to ignore the request if it has completed. The server will ignore subsequent requests that provide a duplicate request ID for at least 60 minutes after the first request.For example, if an initial request times out, followed by another request with the same request ID, the server ignores the second request to prevent the creation of duplicate commitments.The request ID must be a valid UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier#Format) A zero UUID (00000000-0000-0000-0000-000000000000) is not supported. |

### `metastore.projects.locations.services.backups.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The relative resource name of the backup to retrieve, in the following form:projects/{project_number}/locations/{location_id}/services/{service_id}/backups/{backup_id}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/services/{servicesId}/backups/{backupsId}`. |

### `metastore.projects.locations.services.backups.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/services/{servicesId}/backups/{backupsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy.Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected.Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset.The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1.To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `metastore.projects.locations.services.backups.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The relative resource name of the service whose backups to list, in the following form:projects/{project_number}/locations/{location_id}/services/{service_id}/backups. |
| `filter` | query | string | no | Optional. The filter to apply to list results. |
| `orderBy` | query | string | no | Optional. Specify the ordering of results as described in Sorting Order (https://cloud.google.com/apis/design/design_patterns#sorting_order). If not specified, the results will be sorted in the default order. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of backups to return. The response may contain less than the maximum number. If unspecified, no more than 500 backups are returned. The maximum value is 1000; values above 1000 are changed to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous DataprocMetastore.ListBackups call. Provide this token to retrieve the subsequent page.To retrieve the first page, supply an empty page token.When paginating, other parameters provided to DataprocMetastore.ListBackups must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListBackupsResponse`); pass its value as `pageToken`. |

### `metastore.projects.locations.services.backups.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/services/{servicesId}/backups/{backupsId}`. |

### `metastore.projects.locations.services.backups.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/services/{servicesId}/backups/{backupsId}`. |

### `metastore.projects.locations.services.cancelMigration` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `service` | path | string | yes | Required. The relative resource name of the metastore service to cancel the ongoing migration to, in the following format:projects/{project_id}/locations/{location_id}/services/{service_id}. |

### `metastore.projects.locations.services.completeMigration` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `service` | path | string | yes | Required. The relative resource name of the metastore service to complete the migration to, in the following format:projects/{project_id}/locations/{location_id}/services/{service_id}. |

### `metastore.projects.locations.services.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The relative resource name of the location in which to create a metastore service, in the following form:projects/{project_number}/locations/{location_id}. |
| `requestId` | query | string | no | Optional. A request ID. Specify a unique request ID to allow the server to ignore the request if it has completed. The server will ignore subsequent requests that provide a duplicate request ID for at least 60 minutes after the first request.For example, if an initial request times out, followed by another request with the same request ID, the server ignores the second request to prevent the creation of duplicate commitments.The request ID must be a valid UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier#Format) A zero UUID (00000000-0000-0000-0000-000000000000) is not supported. |
| `serviceId` | query | string | yes | Required. The ID of the metastore service, which is used as the final component of the metastore service's name.This value must be between 2 and 63 characters long inclusive, begin with a letter, end with a letter or number, and consist of alpha-numeric ASCII characters or hyphens. |

### `metastore.projects.locations.services.databases.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/services/{servicesId}/databases/{databasesId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy.Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected.Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset.The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1.To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `metastore.projects.locations.services.databases.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/services/{servicesId}/databases/{databasesId}`. |

### `metastore.projects.locations.services.databases.tables.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/services/{servicesId}/databases/{databasesId}/tables/{tablesId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy.Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected.Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset.The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1.To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `metastore.projects.locations.services.databases.tables.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/services/{servicesId}/databases/{databasesId}/tables/{tablesId}`. |

### `metastore.projects.locations.services.databases.tables.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/services/{servicesId}/databases/{databasesId}/tables/{tablesId}`. |

### `metastore.projects.locations.services.databases.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/services/{servicesId}/databases/{databasesId}`. |

### `metastore.projects.locations.services.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The relative resource name of the metastore service to delete, in the following form:projects/{project_number}/locations/{location_id}/services/{service_id}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/services/{servicesId}`. |
| `requestId` | query | string | no | Optional. A request ID. Specify a unique request ID to allow the server to ignore the request if it has completed. The server will ignore subsequent requests that provide a duplicate request ID for at least 60 minutes after the first request.For example, if an initial request times out, followed by another request with the same request ID, the server ignores the second request to prevent the creation of duplicate commitments.The request ID must be a valid UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier#Format) A zero UUID (00000000-0000-0000-0000-000000000000) is not supported. |

### `metastore.projects.locations.services.exportMetadata` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `service` | path | string | yes | Required. The relative resource name of the metastore service to run export, in the following form:projects/{project_id}/locations/{location_id}/services/{service_id}. |

### `metastore.projects.locations.services.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The relative resource name of the metastore service to retrieve, in the following form:projects/{project_number}/locations/{location_id}/services/{service_id}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/services/{servicesId}`. |

### `metastore.projects.locations.services.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/services/{servicesId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy.Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected.Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset.The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1.To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `metastore.projects.locations.services.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The relative resource name of the location of metastore services to list, in the following form:projects/{project_number}/locations/{location_id}. |
| `filter` | query | string | no | Optional. The filter to apply to list results. |
| `orderBy` | query | string | no | Optional. Specify the ordering of results as described in Sorting Order (https://cloud.google.com/apis/design/design_patterns#sorting_order). If not specified, the results will be sorted in the default order. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of services to return. The response may contain less than the maximum number. If unspecified, no more than 500 services are returned. The maximum value is 1000; values above 1000 are changed to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous DataprocMetastore.ListServices call. Provide this token to retrieve the subsequent page.To retrieve the first page, supply an empty page token.When paginating, other parameters provided to DataprocMetastore.ListServices must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListServicesResponse`); pass its value as `pageToken`. |

### `metastore.projects.locations.services.metadataImports.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The relative resource name of the service in which to create a metastore import, in the following form:projects/{project_number}/locations/{location_id}/services/{service_id}. |
| `metadataImportId` | query | string | yes | Required. The ID of the metadata import, which is used as the final component of the metadata import's name.This value must be between 1 and 64 characters long, begin with a letter, end with a letter or number, and consist of alpha-numeric ASCII characters or hyphens. |
| `requestId` | query | string | no | Optional. A request ID. Specify a unique request ID to allow the server to ignore the request if it has completed. The server will ignore subsequent requests that provide a duplicate request ID for at least 60 minutes after the first request.For example, if an initial request times out, followed by another request with the same request ID, the server ignores the second request to prevent the creation of duplicate commitments.The request ID must be a valid UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier#Format) A zero UUID (00000000-0000-0000-0000-000000000000) is not supported. |

### `metastore.projects.locations.services.metadataImports.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The relative resource name of the metadata import to retrieve, in the following form:projects/{project_number}/locations/{location_id}/services/{service_id}/metadataImports/{import_id}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/services/{servicesId}/metadataImports/{metadataImportsId}`. |

### `metastore.projects.locations.services.metadataImports.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The relative resource name of the service whose metadata imports to list, in the following form:projects/{project_number}/locations/{location_id}/services/{service_id}/metadataImports. |
| `filter` | query | string | no | Optional. The filter to apply to list results. |
| `orderBy` | query | string | no | Optional. Specify the ordering of results as described in Sorting Order (https://cloud.google.com/apis/design/design_patterns#sorting_order). If not specified, the results will be sorted in the default order. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of imports to return. The response may contain less than the maximum number. If unspecified, no more than 500 imports are returned. The maximum value is 1000; values above 1000 are changed to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous DataprocMetastore.ListServices call. Provide this token to retrieve the subsequent page.To retrieve the first page, supply an empty page token.When paginating, other parameters provided to DataprocMetastore.ListServices must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListMetadataImportsResponse`); pass its value as `pageToken`. |

### `metastore.projects.locations.services.metadataImports.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Identifier. The relative resource name of the metadata import, of the form:projects/{project_number}/locations/{location_id}/services/{service_id}/metadataImports/{metadata_import_id}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/services/{servicesId}/metadataImports/{metadataImportsId}`. |
| `requestId` | query | string | no | Optional. A request ID. Specify a unique request ID to allow the server to ignore the request if it has completed. The server will ignore subsequent requests that provide a duplicate request ID for at least 60 minutes after the first request.For example, if an initial request times out, followed by another request with the same request ID, the server ignores the second request to prevent the creation of duplicate commitments.The request ID must be a valid UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier#Format) A zero UUID (00000000-0000-0000-0000-000000000000) is not supported. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. A field mask used to specify the fields to be overwritten in the metadata import resource by the update. Fields specified in the update_mask are relative to the resource (not to the full request). A field is overwritten if it is in the mask. |

### `metastore.projects.locations.services.migrationExecutions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The relative resource name of the migrationExecution to delete, in the following form:projects/{project_number}/locations/{location_id}/services/{service_id}/migrationExecutions/{migration_execution_id}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/services/{servicesId}/migrationExecutions/{migrationExecutionsId}`. |
| `requestId` | query | string | no | Optional. A request ID. Specify a unique request ID to allow the server to ignore the request if it has completed. The server will ignore subsequent requests that provide a duplicate request ID for at least 60 minutes after the first request.For example, if an initial request times out, followed by another request with the same request ID, the server ignores the second request to prevent the creation of duplicate commitments.The request ID must be a valid UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier#Format) A zero UUID (00000000-0000-0000-0000-000000000000) is not supported. |

### `metastore.projects.locations.services.migrationExecutions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The relative resource name of the migration execution to retrieve, in the following form:projects/{project_number}/locations/{location_id}/services/{service_id}/migrationExecutions/{migration_execution_id}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/services/{servicesId}/migrationExecutions/{migrationExecutionsId}`. |

### `metastore.projects.locations.services.migrationExecutions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The relative resource name of the service whose migration executions to list, in the following form:projects/{project_number}/locations/{location_id}/services/{service_id}/migrationExecutions. |
| `filter` | query | string | no | Optional. The filter to apply to list results. |
| `orderBy` | query | string | no | Optional. Specify the ordering of results as described in Sorting Order (https://cloud.google.com/apis/design/design_patterns#sorting_order). If not specified, the results will be sorted in the default order. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of migration executions to return. The response may contain less than the maximum number. If unspecified, no more than 500 migration executions are returned. The maximum value is 1000; values above 1000 are changed to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous DataprocMetastore.ListMigrationExecutions call. Provide this token to retrieve the subsequent page.To retrieve the first page, supply an empty page token.When paginating, other parameters provided to DataprocMetastore.ListMigrationExecutions must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListMigrationExecutionsResponse`); pass its value as `pageToken`. |

### `metastore.projects.locations.services.moveTableToDatabase` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `service` | path | string | yes | Required. The relative resource name of the metastore service to mutate metadata, in the following format:projects/{project_id}/locations/{location_id}/services/{service_id}. |

### `metastore.projects.locations.services.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Identifier. The relative resource name of the metastore service, in the following format:projects/{project_number}/locations/{location_id}/services/{service_id}. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/services/{servicesId}`. |
| `requestId` | query | string | no | Optional. A request ID. Specify a unique request ID to allow the server to ignore the request if it has completed. The server will ignore subsequent requests that provide a duplicate request ID for at least 60 minutes after the first request.For example, if an initial request times out, followed by another request with the same request ID, the server ignores the second request to prevent the creation of duplicate commitments.The request ID must be a valid UUID (https://en.wikipedia.org/wiki/Universally_unique_identifier#Format) A zero UUID (00000000-0000-0000-0000-000000000000) is not supported. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. A field mask used to specify the fields to be overwritten in the metastore service resource by the update. Fields specified in the update_mask are relative to the resource (not to the full request). A field is overwritten if it is in the mask. |

### `metastore.projects.locations.services.queryMetadata` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `service` | path | string | yes | Required. The relative resource name of the metastore service to query metadata, in the following format:projects/{project_id}/locations/{location_id}/services/{service_id}. |

### `metastore.projects.locations.services.removeIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | Required. The relative resource name of the dataplane resource to remove IAM policy, in the following form:projects/{project_id}/locations/{location_id}/services/{service_id}/databases/{database_id} or projects/{project_id}/locations/{location_id}/services/{service_id}/databases/{database_id}/tables/{table_id}. |

### `metastore.projects.locations.services.restore` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `service` | path | string | yes | Required. The relative resource name of the metastore service to run restore, in the following form:projects/{project_id}/locations/{location_id}/services/{service_id}. |

### `metastore.projects.locations.services.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/services/{servicesId}`. |

### `metastore.projects.locations.services.startMigration` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `service` | path | string | yes | Required. The relative resource name of the metastore service to start migrating to, in the following format:projects/{project_id}/locations/{location_id}/services/{service_id}. |

### `metastore.projects.locations.services.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/services/{servicesId}`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta, v1alpha of `metastore` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/metastore.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260916) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/metastore.v1.json, v1beta (revision 20260916) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/metastore.v1beta.json, v1alpha (revision 20260916) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/metastore.v1alpha.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/metastore/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `metastore.projects.locations.services.backups.create` is "Creates a new backup in a given project and location.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/services/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `metastore.projects.locations.services.metadataImports.create` is "Creates a new MetadataImport in a given project and location.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/services/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `parent` in `metastore.projects.locations.services.backups.list` gives the resource name format `projects/{project_number}/locations/{location_id}/services/{service_id}/backups`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/services/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `metastore.projects.locations.services.metadataImports.list` gives the resource name format `projects/{project_number}/locations/{location_id}/services/{service_id}/metadataImports`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/services/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `metastore.projects.locations.services.migrationExecutions.list` gives the resource name format `projects/{project_number}/locations/{location_id}/services/{service_id}/migrationExecutions`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/services/[^/]+$`; a value must match the pattern to reach the route.
- Source: https://metastore.googleapis.com/$discovery/rest?version=v1, https://metastore.googleapis.com/$discovery/rest?version=v1beta, https://metastore.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
