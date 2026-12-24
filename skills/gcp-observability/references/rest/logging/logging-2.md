---
source: https://logging.googleapis.com/$discovery/rest?version=v2
---

# Cloud Logging API REST API (logging) (part 2/3)

## Signature / Usage

Base URL: `https://logging.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v2). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `logging.locations.list`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+name}/locations`
- Lists information about the supported locations for this service.This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: Global locations: If name is empty, the method lists the public locations available to all projects. Project-specific locations: If name follows the format projects/{project}, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project.For gRPC and client library implementations, the resource name is passed as the name field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `ListLocationsResponse`

### `logging.locations.operations.cancel`

- Versions: v2
- `POST https://logging.googleapis.com/v2/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns google.rpc.Code.UNIMPLEMENTED. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of 1, corresponding to Code.CANCELLED.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `CancelOperationRequest`; Response: `Empty`

### `logging.locations.operations.get`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `Operation`

### `logging.locations.operations.list`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns UNIMPLEMENTED.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `ListOperationsResponse`

### `logging.logs.delete`

- Versions: v2
- `DELETE https://logging.googleapis.com/v2/{+logName}`
- Deletes all the log entries in a log for the global \_Default Log Bucket. The log reappears if it receives new entries. Log entries written shortly before the delete operation might not be deleted. Entries received after the delete operation with a timestamp before the operation will be deleted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: —; Response: `Empty`

### `logging.logs.list`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+parent}/logs`
- Lists the logs in projects, organizations, folders, or billing accounts. Only logs that have entries are listed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `ListLogsResponse`

### `logging.monitoredResourceDescriptors.list`

- Versions: v2
- `GET https://logging.googleapis.com/v2/monitoredResourceDescriptors`
- Lists the descriptors for monitored resource types used by Logging.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `ListMonitoredResourceDescriptorsResponse`

### `logging.organizations.exclusions.create`

- Versions: v2
- `POST https://logging.googleapis.com/v2/{+parent}/exclusions`
- Creates a new exclusion in the \_Default sink in a specified parent resource. Only log entries belonging to that resource can be excluded. You can have up to 10 exclusions in a resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `LogExclusion`; Response: `LogExclusion`

### `logging.organizations.exclusions.delete`

- Versions: v2
- `DELETE https://logging.googleapis.com/v2/{+name}`
- Deletes an exclusion in the \_Default sink.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: —; Response: `Empty`

### `logging.organizations.exclusions.get`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+name}`
- Gets the description of an exclusion in the \_Default sink.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `LogExclusion`

### `logging.organizations.exclusions.list`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+parent}/exclusions`
- Lists all the exclusions on the \_Default sink in a parent resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `ListExclusionsResponse`

### `logging.organizations.exclusions.patch`

- Versions: v2
- `PATCH https://logging.googleapis.com/v2/{+name}`
- Changes one or more properties of an existing exclusion in the \_Default sink.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `LogExclusion`; Response: `LogExclusion`

### `logging.organizations.getCmekSettings`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+name}/cmekSettings`
- Gets the Logging CMEK settings for the given resource.Note: CMEK for the Log Router can be configured for Google Cloud projects, folders, organizations, and billing accounts. Once configured for an organization, it applies to all projects and folders in the Google Cloud organization.See Configure CMEK for Cloud Logging (https://docs.cloud.google.com/logging/docs/routing/managed-encryption) for more information.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `CmekSettings`

### `logging.organizations.getSettings`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+name}/settings`
- Gets the settings for the given resource.Note: Settings can be retrieved for Google Cloud projects, folders, organizations, and billing accounts.See View default resource settings for Logging (https://docs.cloud.google.com/logging/docs/default-settings#view-org-settings) for more information.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `Settings`

### `logging.organizations.locations.buckets.create`

- Versions: v2
- `POST https://logging.googleapis.com/v2/{+parent}/buckets`
- Creates a log bucket that can be used to store log entries. After a bucket has been created, the bucket's location cannot be changed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `LogBucket`; Response: `LogBucket`

### `logging.organizations.locations.buckets.createAsync`

- Versions: v2
- `POST https://logging.googleapis.com/v2/{+parent}/buckets:createAsync`
- Creates a log bucket asynchronously that can be used to store log entries.After a bucket has been created, the bucket's location cannot be changed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `LogBucket`; Response: `Operation`

### `logging.organizations.locations.buckets.delete`

- Versions: v2
- `DELETE https://logging.googleapis.com/v2/{+name}`
- Deletes a log bucket.Changes the bucket's lifecycle_state to the DELETE_REQUESTED state. After 7 days, the bucket will be purged and all log entries in the bucket will be permanently deleted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: —; Response: `Empty`

### `logging.organizations.locations.buckets.get`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+name}`
- Gets a log bucket.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `LogBucket`

### `logging.organizations.locations.buckets.links.create`

- Versions: v2
- `POST https://logging.googleapis.com/v2/{+parent}/links`
- Asynchronously creates a linked dataset in BigQuery which makes it possible to use BigQuery to read the logs stored in the log bucket. A log bucket may currently only contain one link.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `Link`; Response: `Operation`

### `logging.organizations.locations.buckets.links.delete`

- Versions: v2
- `DELETE https://logging.googleapis.com/v2/{+name}`
- Deletes a link. This will also delete the corresponding BigQuery linked dataset.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: —; Response: `Operation`

### `logging.organizations.locations.buckets.links.get`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+name}`
- Gets a link.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `Link`

### `logging.organizations.locations.buckets.links.list`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+parent}/links`
- Lists links.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `ListLinksResponse`

### `logging.organizations.locations.buckets.list`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+parent}/buckets`
- Lists log buckets.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `ListBucketsResponse`

### `logging.organizations.locations.buckets.patch`

- Versions: v2
- `PATCH https://logging.googleapis.com/v2/{+name}`
- Updates a log bucket.If the bucket has a lifecycle_state of DELETE_REQUESTED, then FAILED_PRECONDITION will be returned.After a bucket has been created, the bucket's location cannot be changed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `LogBucket`; Response: `LogBucket`

### `logging.organizations.locations.buckets.undelete`

- Versions: v2
- `POST https://logging.googleapis.com/v2/{+name}:undelete`
- Undeletes a log bucket. A bucket that has been deleted can be undeleted within the grace period of 7 days.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `UndeleteBucketRequest`; Response: `Empty`

### `logging.organizations.locations.buckets.updateAsync`

- Versions: v2
- `POST https://logging.googleapis.com/v2/{+name}:updateAsync`
- Updates a log bucket asynchronously.If the bucket has a lifecycle_state of DELETE_REQUESTED, then FAILED_PRECONDITION will be returned.After a bucket has been created, the bucket's location cannot be changed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `LogBucket`; Response: `Operation`

### `logging.organizations.locations.buckets.views.create`

- Versions: v2
- `POST https://logging.googleapis.com/v2/{+parent}/views`
- Creates a view over log entries in a log bucket. A bucket may contain a maximum of 30 views.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `LogView`; Response: `LogView`

### `logging.organizations.locations.buckets.views.delete`

- Versions: v2
- `DELETE https://logging.googleapis.com/v2/{+name}`
- Deletes a view on a log bucket. If an UNAVAILABLE error is returned, this indicates that system is not in a state where it can delete the view. If this occurs, please try again in a few minutes.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: —; Response: `Empty`

### `logging.organizations.locations.buckets.views.get`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+name}`
- Gets a view on a log bucket.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `LogView`

### `logging.organizations.locations.buckets.views.getIamPolicy`

- Versions: v2
- `POST https://logging.googleapis.com/v2/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: `GetIamPolicyRequest`; Response: `Policy`

### `logging.organizations.locations.buckets.views.list`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+parent}/views`
- Lists views on a log bucket.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `ListViewsResponse`

### `logging.organizations.locations.buckets.views.logs.list`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+parent}/logs`
- Lists the logs in projects, organizations, folders, or billing accounts. Only logs that have entries are listed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `ListLogsResponse`

### `logging.organizations.locations.buckets.views.patch`

- Versions: v2
- `PATCH https://logging.googleapis.com/v2/{+name}`
- Updates a view on a log bucket. This method replaces the value of the filter field from the existing view with the corresponding value from the new view. If an UNAVAILABLE error is returned, this indicates that system is not in a state where it can update the view. If this occurs, please try again in a few minutes.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `LogView`; Response: `LogView`

### `logging.organizations.locations.buckets.views.setIamPolicy`

- Versions: v2
- `POST https://logging.googleapis.com/v2/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy.Can return NOT_FOUND, INVALID_ARGUMENT, and PERMISSION_DENIED errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `logging.organizations.locations.buckets.views.testIamPermissions`

- Versions: v2
- `POST https://logging.googleapis.com/v2/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a NOT_FOUND error.Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `logging.organizations.locations.get`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `Location`

### `logging.organizations.locations.list`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+name}/locations`
- Lists information about the supported locations for this service.This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: Global locations: If name is empty, the method lists the public locations available to all projects. Project-specific locations: If name follows the format projects/{project}, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project.For gRPC and client library implementations, the resource name is passed as the name field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `ListLocationsResponse`

### `logging.organizations.locations.logScopes.create`

- Versions: v2
- `POST https://logging.googleapis.com/v2/{+parent}/logScopes`
- Creates a log scope.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `LogScope`; Response: `LogScope`

### `logging.organizations.locations.logScopes.delete`

- Versions: v2
- `DELETE https://logging.googleapis.com/v2/{+name}`
- Deletes a log scope.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: —; Response: `Empty`

### `logging.organizations.locations.logScopes.get`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+name}`
- Gets a log scope.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `LogScope`

### `logging.organizations.locations.logScopes.list`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+parent}/logScopes`
- Lists log scopes.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `ListLogScopesResponse`

### `logging.organizations.locations.logScopes.patch`

- Versions: v2
- `PATCH https://logging.googleapis.com/v2/{+name}`
- Updates a log scope.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `LogScope`; Response: `LogScope`

### `logging.organizations.locations.operations.cancel`

- Versions: v2
- `POST https://logging.googleapis.com/v2/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns google.rpc.Code.UNIMPLEMENTED. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of 1, corresponding to Code.CANCELLED.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `CancelOperationRequest`; Response: `Empty`

### `logging.organizations.locations.operations.get`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `Operation`

### `logging.organizations.locations.operations.list`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns UNIMPLEMENTED.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `ListOperationsResponse`

### `logging.organizations.locations.recentQueries.list`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+parent}/recentQueries`
- Lists the RecentQueries that were created by the user making the request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `ListRecentQueriesResponse`

### `logging.organizations.locations.savedQueries.create`

- Versions: v2
- `POST https://logging.googleapis.com/v2/{+parent}/savedQueries`
- Creates a new SavedQuery for the user making the request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `SavedQuery`; Response: `SavedQuery`

### `logging.organizations.locations.savedQueries.delete`

- Versions: v2
- `DELETE https://logging.googleapis.com/v2/{+name}`
- Deletes an existing SavedQuery that was created by the user making the request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: —; Response: `Empty`

### `logging.organizations.locations.savedQueries.get`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+name}`
- Returns all data associated with the requested query.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `SavedQuery`

### `logging.organizations.locations.savedQueries.list`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+parent}/savedQueries`
- Lists the SavedQueries that were created by the user making the request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `ListSavedQueriesResponse`

### `logging.organizations.locations.savedQueries.patch`

- Versions: v2
- `PATCH https://logging.googleapis.com/v2/{+name}`
- Updates an existing SavedQuery.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `SavedQuery`; Response: `SavedQuery`

### `logging.organizations.logs.delete`

- Versions: v2
- `DELETE https://logging.googleapis.com/v2/{+logName}`
- Deletes all the log entries in a log for the global \_Default Log Bucket. The log reappears if it receives new entries. Log entries written shortly before the delete operation might not be deleted. Entries received after the delete operation with a timestamp before the operation will be deleted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: —; Response: `Empty`

### `logging.organizations.logs.list`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+parent}/logs`
- Lists the logs in projects, organizations, folders, or billing accounts. Only logs that have entries are listed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `ListLogsResponse`

### `logging.organizations.sinks.create`

- Versions: v2
- `POST https://logging.googleapis.com/v2/{+parent}/sinks`
- Creates a sink that exports specified log entries to a destination. The export begins upon ingress, unless the sink's writer_identity is not permitted to write to the destination. A sink can export log entries only from the resource owning the sink.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `LogSink`; Response: `LogSink`

### `logging.organizations.sinks.delete`

- Versions: v2
- `DELETE https://logging.googleapis.com/v2/{+sinkName}`
- Deletes a sink. If the sink has a unique writer_identity, then that service account is also deleted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: —; Response: `Empty`

### `logging.organizations.sinks.get`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+sinkName}`
- Gets a sink.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `LogSink`

### `logging.organizations.sinks.list`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+parent}/sinks`
- Lists sinks.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `ListSinksResponse`

### `logging.organizations.sinks.patch`

- Versions: v2
- `PATCH https://logging.googleapis.com/v2/{+sinkName}`
- Updates a sink. This method replaces the values of the destination and filter fields of the existing sink with the corresponding values from the new sink.The updated sink might also have a new writer_identity; see the unique_writer_identity field.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `LogSink`; Response: `LogSink`

### `logging.organizations.sinks.update`

- Versions: v2
- `PUT https://logging.googleapis.com/v2/{+sinkName}`
- Updates a sink. This method replaces the values of the destination and filter fields of the existing sink with the corresponding values from the new sink.The updated sink might also have a new writer_identity; see the unique_writer_identity field.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `LogSink`; Response: `LogSink`

### `logging.organizations.updateCmekSettings`

- Versions: v2
- `PATCH https://logging.googleapis.com/v2/{+name}/cmekSettings`
- Updates the Log Router CMEK settings for the given resource.Note: CMEK for the Log Router can currently only be configured for Google Cloud organizations. Once configured, it applies to all projects and folders in the Google Cloud organization.UpdateCmekSettings fails when any of the following are true: The value of kms_key_name is invalid. The associated service account doesn't have the required roles/cloudkms.cryptoKeyEncrypterDecrypter role assigned for the key. Access to the key is disabled.See Configure CMEK for Cloud Logging (https://docs.cloud.google.com/logging/docs/routing/managed-encryption) for more information.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `CmekSettings`; Response: `CmekSettings`

### `logging.organizations.updateSettings`

- Versions: v2
- `PATCH https://logging.googleapis.com/v2/{+name}/settings`
- Updates the settings for the given resource. This method applies to all feature configurations for organization and folders.UpdateSettings fails when any of the following are true: The value of storage_location either isn't supported by Logging or violates the location OrgPolicy. The default_sink_config field is set, but it has an unspecified filter write mode. The value of kms_key_name is invalid. The associated service account doesn't have the required roles/cloudkms.cryptoKeyEncrypterDecrypter role assigned for the key. Access to the key is disabled.See Configure default settings for organizations and folders (https://docs.cloud.google.com/logging/docs/default-settings) for more information.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `Settings`; Response: `Settings`

### `logging.projects.exclusions.create`

- Versions: v2
- `POST https://logging.googleapis.com/v2/{+parent}/exclusions`
- Creates a new exclusion in the \_Default sink in a specified parent resource. Only log entries belonging to that resource can be excluded. You can have up to 10 exclusions in a resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `LogExclusion`; Response: `LogExclusion`

### `logging.projects.exclusions.delete`

- Versions: v2
- `DELETE https://logging.googleapis.com/v2/{+name}`
- Deletes an exclusion in the \_Default sink.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: —; Response: `Empty`

### `logging.projects.exclusions.get`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+name}`
- Gets the description of an exclusion in the \_Default sink.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `LogExclusion`

### `logging.projects.exclusions.list`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+parent}/exclusions`
- Lists all the exclusions on the \_Default sink in a parent resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `ListExclusionsResponse`

### `logging.projects.exclusions.patch`

- Versions: v2
- `PATCH https://logging.googleapis.com/v2/{+name}`
- Changes one or more properties of an existing exclusion in the \_Default sink.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `LogExclusion`; Response: `LogExclusion`

### `logging.projects.getCmekSettings`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+name}/cmekSettings`
- Gets the Logging CMEK settings for the given resource.Note: CMEK for the Log Router can be configured for Google Cloud projects, folders, organizations, and billing accounts. Once configured for an organization, it applies to all projects and folders in the Google Cloud organization.See Configure CMEK for Cloud Logging (https://docs.cloud.google.com/logging/docs/routing/managed-encryption) for more information.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `CmekSettings`

### `logging.projects.getSettings`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+name}/settings`
- Gets the settings for the given resource.Note: Settings can be retrieved for Google Cloud projects, folders, organizations, and billing accounts.See View default resource settings for Logging (https://docs.cloud.google.com/logging/docs/default-settings#view-org-settings) for more information.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `Settings`

### `logging.projects.locations.buckets.create`

- Versions: v2
- `POST https://logging.googleapis.com/v2/{+parent}/buckets`
- Creates a log bucket that can be used to store log entries. After a bucket has been created, the bucket's location cannot be changed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `LogBucket`; Response: `LogBucket`

### `logging.projects.locations.buckets.createAsync`

- Versions: v2
- `POST https://logging.googleapis.com/v2/{+parent}/buckets:createAsync`
- Creates a log bucket asynchronously that can be used to store log entries.After a bucket has been created, the bucket's location cannot be changed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `LogBucket`; Response: `Operation`

### `logging.projects.locations.buckets.delete`

- Versions: v2
- `DELETE https://logging.googleapis.com/v2/{+name}`
- Deletes a log bucket.Changes the bucket's lifecycle_state to the DELETE_REQUESTED state. After 7 days, the bucket will be purged and all log entries in the bucket will be permanently deleted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: —; Response: `Empty`

### `logging.projects.locations.buckets.get`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+name}`
- Gets a log bucket.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `LogBucket`

### `logging.projects.locations.buckets.links.create`

- Versions: v2
- `POST https://logging.googleapis.com/v2/{+parent}/links`
- Asynchronously creates a linked dataset in BigQuery which makes it possible to use BigQuery to read the logs stored in the log bucket. A log bucket may currently only contain one link.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `Link`; Response: `Operation`

### `logging.projects.locations.buckets.links.delete`

- Versions: v2
- `DELETE https://logging.googleapis.com/v2/{+name}`
- Deletes a link. This will also delete the corresponding BigQuery linked dataset.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: —; Response: `Operation`

### `logging.projects.locations.buckets.links.get`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+name}`
- Gets a link.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `Link`

### `logging.projects.locations.buckets.links.list`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+parent}/links`
- Lists links.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `ListLinksResponse`

### `logging.projects.locations.buckets.list`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+parent}/buckets`
- Lists log buckets.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `ListBucketsResponse`

### `logging.projects.locations.buckets.patch`

- Versions: v2
- `PATCH https://logging.googleapis.com/v2/{+name}`
- Updates a log bucket.If the bucket has a lifecycle_state of DELETE_REQUESTED, then FAILED_PRECONDITION will be returned.After a bucket has been created, the bucket's location cannot be changed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `LogBucket`; Response: `LogBucket`

### `logging.projects.locations.buckets.undelete`

- Versions: v2
- `POST https://logging.googleapis.com/v2/{+name}:undelete`
- Undeletes a log bucket. A bucket that has been deleted can be undeleted within the grace period of 7 days.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `UndeleteBucketRequest`; Response: `Empty`

### `logging.projects.locations.buckets.updateAsync`

- Versions: v2
- `POST https://logging.googleapis.com/v2/{+name}:updateAsync`
- Updates a log bucket asynchronously.If the bucket has a lifecycle_state of DELETE_REQUESTED, then FAILED_PRECONDITION will be returned.After a bucket has been created, the bucket's location cannot be changed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `LogBucket`; Response: `Operation`

### `logging.projects.locations.buckets.views.create`

- Versions: v2
- `POST https://logging.googleapis.com/v2/{+parent}/views`
- Creates a view over log entries in a log bucket. A bucket may contain a maximum of 30 views.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `LogView`; Response: `LogView`

### `logging.projects.locations.buckets.views.delete`

- Versions: v2
- `DELETE https://logging.googleapis.com/v2/{+name}`
- Deletes a view on a log bucket. If an UNAVAILABLE error is returned, this indicates that system is not in a state where it can delete the view. If this occurs, please try again in a few minutes.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: —; Response: `Empty`

### `logging.projects.locations.buckets.views.get`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+name}`
- Gets a view on a log bucket.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `LogView`

### `logging.projects.locations.buckets.views.getIamPolicy`

- Versions: v2
- `POST https://logging.googleapis.com/v2/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: `GetIamPolicyRequest`; Response: `Policy`

### `logging.projects.locations.buckets.views.list`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+parent}/views`
- Lists views on a log bucket.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `ListViewsResponse`

### `logging.projects.locations.buckets.views.logs.list`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+parent}/logs`
- Lists the logs in projects, organizations, folders, or billing accounts. Only logs that have entries are listed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `ListLogsResponse`

### `logging.projects.locations.buckets.views.patch`

- Versions: v2
- `PATCH https://logging.googleapis.com/v2/{+name}`
- Updates a view on a log bucket. This method replaces the value of the filter field from the existing view with the corresponding value from the new view. If an UNAVAILABLE error is returned, this indicates that system is not in a state where it can update the view. If this occurs, please try again in a few minutes.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `LogView`; Response: `LogView`

### `logging.projects.locations.buckets.views.setIamPolicy`

- Versions: v2
- `POST https://logging.googleapis.com/v2/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy.Can return NOT_FOUND, INVALID_ARGUMENT, and PERMISSION_DENIED errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `logging.projects.locations.buckets.views.testIamPermissions`

- Versions: v2
- `POST https://logging.googleapis.com/v2/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a NOT_FOUND error.Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `logging.projects.locations.get`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `Location`

### `logging.projects.locations.list`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+name}/locations`
- Lists information about the supported locations for this service.This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: Global locations: If name is empty, the method lists the public locations available to all projects. Project-specific locations: If name follows the format projects/{project}, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project.For gRPC and client library implementations, the resource name is passed as the name field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `ListLocationsResponse`

### `logging.projects.locations.logScopes.create`

- Versions: v2
- `POST https://logging.googleapis.com/v2/{+parent}/logScopes`
- Creates a log scope.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `LogScope`; Response: `LogScope`

### `logging.projects.locations.logScopes.delete`

- Versions: v2
- `DELETE https://logging.googleapis.com/v2/{+name}`
- Deletes a log scope.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: —; Response: `Empty`

### `logging.projects.locations.logScopes.get`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+name}`
- Gets a log scope.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `LogScope`

### `logging.projects.locations.logScopes.list`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+parent}/logScopes`
- Lists log scopes.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `ListLogScopesResponse`

### `logging.projects.locations.logScopes.patch`

- Versions: v2
- `PATCH https://logging.googleapis.com/v2/{+name}`
- Updates a log scope.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `LogScope`; Response: `LogScope`

### `logging.projects.locations.operations.cancel`

- Versions: v2
- `POST https://logging.googleapis.com/v2/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns google.rpc.Code.UNIMPLEMENTED. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of 1, corresponding to Code.CANCELLED.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `CancelOperationRequest`; Response: `Empty`

### `logging.projects.locations.operations.get`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `Operation`

### `logging.projects.locations.operations.list`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns UNIMPLEMENTED.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `ListOperationsResponse`

### `logging.projects.locations.recentQueries.list`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+parent}/recentQueries`
- Lists the RecentQueries that were created by the user making the request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `ListRecentQueriesResponse`

### `logging.projects.locations.savedQueries.create`

- Versions: v2
- `POST https://logging.googleapis.com/v2/{+parent}/savedQueries`
- Creates a new SavedQuery for the user making the request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `SavedQuery`; Response: `SavedQuery`

### `logging.projects.locations.savedQueries.delete`

- Versions: v2
- `DELETE https://logging.googleapis.com/v2/{+name}`
- Deletes an existing SavedQuery that was created by the user making the request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: —; Response: `Empty`

### `logging.projects.locations.savedQueries.get`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+name}`
- Returns all data associated with the requested query.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `SavedQuery`

### `logging.projects.locations.savedQueries.list`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+parent}/savedQueries`
- Lists the SavedQueries that were created by the user making the request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `ListSavedQueriesResponse`

### `logging.projects.locations.savedQueries.patch`

- Versions: v2
- `PATCH https://logging.googleapis.com/v2/{+name}`
- Updates an existing SavedQuery.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `SavedQuery`; Response: `SavedQuery`

### `logging.projects.logs.delete`

- Versions: v2
- `DELETE https://logging.googleapis.com/v2/{+logName}`
- Deletes all the log entries in a log for the global \_Default Log Bucket. The log reappears if it receives new entries. Log entries written shortly before the delete operation might not be deleted. Entries received after the delete operation with a timestamp before the operation will be deleted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: —; Response: `Empty`

### `logging.projects.logs.list`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+parent}/logs`
- Lists the logs in projects, organizations, folders, or billing accounts. Only logs that have entries are listed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `ListLogsResponse`

### `logging.projects.metrics.create`

- Versions: v2
- `POST https://logging.googleapis.com/v2/{+parent}/metrics`
- Creates a logs-based metric.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.write`
- Request: `LogMetric`; Response: `LogMetric`

### `logging.projects.metrics.delete`

- Versions: v2
- `DELETE https://logging.googleapis.com/v2/{+metricName}`
- Deletes a logs-based metric.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.write`
- Request: —; Response: `Empty`

### `logging.projects.metrics.get`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+metricName}`
- Gets a logs-based metric.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `LogMetric`

### `logging.projects.metrics.list`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+parent}/metrics`
- Lists logs-based metrics.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `ListLogMetricsResponse`

### `logging.projects.metrics.update`

- Versions: v2
- `PUT https://logging.googleapis.com/v2/{+metricName}`
- Creates or updates a logs-based metric.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.write`
- Request: `LogMetric`; Response: `LogMetric`

### `logging.projects.sinks.create`

- Versions: v2
- `POST https://logging.googleapis.com/v2/{+parent}/sinks`
- Creates a sink that exports specified log entries to a destination. The export begins upon ingress, unless the sink's writer_identity is not permitted to write to the destination. A sink can export log entries only from the resource owning the sink.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `LogSink`; Response: `LogSink`

### `logging.projects.sinks.delete`

- Versions: v2
- `DELETE https://logging.googleapis.com/v2/{+sinkName}`
- Deletes a sink. If the sink has a unique writer_identity, then that service account is also deleted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: —; Response: `Empty`

### `logging.projects.sinks.get`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+sinkName}`
- Gets a sink.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `LogSink`

### `logging.projects.sinks.list`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+parent}/sinks`
- Lists sinks.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `ListSinksResponse`

### `logging.projects.sinks.patch`

- Versions: v2
- `PATCH https://logging.googleapis.com/v2/{+sinkName}`
- Updates a sink. This method replaces the values of the destination and filter fields of the existing sink with the corresponding values from the new sink.The updated sink might also have a new writer_identity; see the unique_writer_identity field.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `LogSink`; Response: `LogSink`

### `logging.projects.sinks.update`

- Versions: v2
- `PUT https://logging.googleapis.com/v2/{+sinkName}`
- Updates a sink. This method replaces the values of the destination and filter fields of the existing sink with the corresponding values from the new sink.The updated sink might also have a new writer_identity; see the unique_writer_identity field.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `LogSink`; Response: `LogSink`

### `logging.sinks.create`

- Versions: v2
- `POST https://logging.googleapis.com/v2/{+parent}/sinks`
- Creates a sink that exports specified log entries to a destination. The export begins upon ingress, unless the sink's writer_identity is not permitted to write to the destination. A sink can export log entries only from the resource owning the sink.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `LogSink`; Response: `LogSink`

### `logging.sinks.delete`

- Versions: v2
- `DELETE https://logging.googleapis.com/v2/{+sinkName}`
- Deletes a sink. If the sink has a unique writer_identity, then that service account is also deleted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: —; Response: `Empty`

### `logging.sinks.get`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+sinkName}`
- Gets a sink.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `LogSink`

### `logging.sinks.list`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+parent}/sinks`
- Lists sinks.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `ListSinksResponse`

### `logging.sinks.update`

- Versions: v2
- `PUT https://logging.googleapis.com/v2/{+sinkName}`
- Updates a sink. This method replaces the values of the destination and filter fields of the existing sink with the corresponding values from the new sink.The updated sink might also have a new writer_identity; see the unique_writer_identity field.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/logging.admin`
- Request: `LogSink`; Response: `LogSink`

### `logging.getCmekSettings`

- Versions: v2
- `GET https://logging.googleapis.com/v2/{+name}/cmekSettings`
- Gets the Logging CMEK settings for the given resource.Note: CMEK for the Log Router can be configured for Google Cloud projects, folders, organizations, and billing accounts. Once configured for an organization, it applies to all projects and folders in the Google Cloud organization.See Configure CMEK for Cloud Logging (https://docs.cloud.google.com/logging/docs/routing/managed-encryption) for more information.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`, `https://www.googleapis.com/auth/logging.admin`, `https://www.googleapis.com/auth/logging.read`
- Request: —; Response: `CmekSettings`

### Example request

Generated from the Discovery entry of `logging.locations.list` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v2/V2_ID/V2_ID1/locations HTTP/1.1
Host: logging.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `logging.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `{v2Id}/{v2Id1}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like "displayName=tokyo", and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the next_page_token field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `logging.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `{v2Id}/{v2Id1}/locations/{locationsId}/operations/{operationsId}`. |

### `logging.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `{v2Id}/{v2Id1}/locations/{locationsId}/operations/{operationsId}`. |

### `logging.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `{v2Id}/{v2Id1}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to true, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field.This can only be true when reading across collections. For example, when parent is set to "projects/example/locations/-".This field is not supported by default and will result in an UNIMPLEMENTED error if set unless explicitly documented otherwise in service or product specific documentation. |

### `logging.logs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `logName` | path | string | yes | Required. The resource name of the log to delete: projects/\[PROJECT_ID\]/logs/\[LOG_ID\] organizations/\[ORGANIZATION_ID\]/logs/\[LOG_ID\] billingAccounts/\[BILLING_ACCOUNT_ID\]/logs/\[LOG_ID\] folders/\[FOLDER_ID\]/logs/\[LOG_ID\]\[LOG_ID\] must be URL-encoded. For example, "projects/my-project-id/logs/syslog", "organizations/123/logs/cloudaudit.googleapis.com%2Factivity".For more information about log names, see LogEntry. Format for this method (from its `flatPath`): `{v2Id}/{v2Id1}/logs/{logsId}`. |

### `logging.logs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name to list logs for: projects/\[PROJECT_ID\] organizations/\[ORGANIZATION_ID\] billingAccounts/\[BILLING_ACCOUNT_ID\] folders/\[FOLDER_ID\] Format for this method (from its `flatPath`): `{v2Id}/{v2Id1}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Non-positive values are ignored. The presence of nextPageToken in the response indicates that more results might be available. |
| `pageToken` | query | string | no | Optional. If present, then retrieve the next batch of results from the preceding call to this method. pageToken must be the value of nextPageToken from the previous response. The values of other method parameters should be identical to those in the previous call. |
| `resourceNames` | query | repeated string | no | Optional. List of resource names to list logs for: projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/views/\[VIEW_ID\] organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/views/\[VIEW_ID\] billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/views/\[VIEW_ID\] folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/views/\[VIEW_ID\]To support legacy queries, it could also be: projects/\[PROJECT_ID\] organizations/\[ORGANIZATION_ID\] billingAccounts/\[BILLING_ACCOUNT_ID\] folders/\[FOLDER_ID\]The resource name in the parent field is added to this list. |

### `logging.monitoredResourceDescriptors.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Non-positive values are ignored. The presence of nextPageToken in the response indicates that more results might be available. |
| `pageToken` | query | string | no | Optional. If present, then retrieve the next batch of results from the preceding call to this method. pageToken must be the value of nextPageToken from the previous response. The values of other method parameters should be identical to those in the previous call. |

### `logging.organizations.exclusions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource in which to create the exclusion: "projects/\[PROJECT_ID\]" "organizations/\[ORGANIZATION_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]" "folders/\[FOLDER_ID\]" For examples:"projects/my-logging-project" "organizations/123456789" Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |

### `logging.organizations.exclusions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of an existing exclusion to delete: "projects/\[PROJECT_ID\]/exclusions/\[EXCLUSION_ID\]" "organizations/\[ORGANIZATION_ID\]/exclusions/\[EXCLUSION_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/exclusions/\[EXCLUSION_ID\]" "folders/\[FOLDER_ID\]/exclusions/\[EXCLUSION_ID\]" For example:"projects/my-project/exclusions/my-exclusion" Format for this method (from its `flatPath`): `organizations/{organizationsId}/exclusions/{exclusionsId}`. |

### `logging.organizations.exclusions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of an existing exclusion: "projects/\[PROJECT_ID\]/exclusions/\[EXCLUSION_ID\]" "organizations/\[ORGANIZATION_ID\]/exclusions/\[EXCLUSION_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/exclusions/\[EXCLUSION_ID\]" "folders/\[FOLDER_ID\]/exclusions/\[EXCLUSION_ID\]" For example:"projects/my-project/exclusions/my-exclusion" Format for this method (from its `flatPath`): `organizations/{organizationsId}/exclusions/{exclusionsId}`. |

### `logging.organizations.exclusions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource whose exclusions are to be listed. "projects/\[PROJECT_ID\]" "organizations/\[ORGANIZATION_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]" "folders/\[FOLDER_ID\]" Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Non-positive values are ignored. The presence of nextPageToken in the response indicates that more results might be available. |
| `pageToken` | query | string | no | Optional. If present, then retrieve the next batch of results from the preceding call to this method. pageToken must be the value of nextPageToken from the previous response. The values of other method parameters should be identical to those in the previous call. |

### `logging.organizations.exclusions.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the exclusion to update: "projects/\[PROJECT_ID\]/exclusions/\[EXCLUSION_ID\]" "organizations/\[ORGANIZATION_ID\]/exclusions/\[EXCLUSION_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/exclusions/\[EXCLUSION_ID\]" "folders/\[FOLDER_ID\]/exclusions/\[EXCLUSION_ID\]" For example:"projects/my-project/exclusions/my-exclusion" Format for this method (from its `flatPath`): `organizations/{organizationsId}/exclusions/{exclusionsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. A non-empty list of fields to change in the existing exclusion. New values for the fields are taken from the corresponding fields in the LogExclusion included in this request. Fields not mentioned in update_mask are not changed and are ignored in the request.For example, to change the filter and description of an exclusion, specify an update_mask of "filter,description". |

### `logging.organizations.getCmekSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource for which to retrieve CMEK settings. "projects/\[PROJECT_ID\]/cmekSettings" "organizations/\[ORGANIZATION_ID\]/cmekSettings" "billingAccounts/\[BILLING_ACCOUNT_ID\]/cmekSettings" "folders/\[FOLDER_ID\]/cmekSettings" For example:"organizations/12345/cmekSettings"Note: CMEK for the Log Router can be configured for Google Cloud projects, folders, organizations, and billing accounts. Once configured for an organization, it applies to all projects and folders in the Google Cloud organization. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |

### `logging.organizations.getSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource for which to retrieve settings. "projects/\[PROJECT_ID\]/settings" "organizations/\[ORGANIZATION_ID\]/settings" "billingAccounts/\[BILLING_ACCOUNT_ID\]/settings" "folders/\[FOLDER_ID\]/settings" For example:"organizations/12345/settings"Note: Settings can be retrieved for Google Cloud projects, folders, organizations, and billing accounts. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |

### `logging.organizations.locations.buckets.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource in which to create the log bucket: "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]" For example:"projects/my-project/locations/global" Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. |
| `bucketId` | query | string | yes | Required. A client-assigned identifier such as "my-bucket". Identifiers are limited to 100 characters and can include only letters, digits, underscores, hyphens, and periods. Bucket identifiers must start with an alphanumeric character. |

### `logging.organizations.locations.buckets.createAsync` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource in which to create the log bucket: "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]" For example:"projects/my-project/locations/global" Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. |
| `bucketId` | query | string | yes | Required. A client-assigned identifier such as "my-bucket". Identifiers are limited to 100 characters and can include only letters, digits, underscores, hyphens, and periods. Bucket identifiers must start with an alphanumeric character. |

### `logging.organizations.locations.buckets.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource name of the bucket to delete. "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" For example:"projects/my-project/locations/global/buckets/my-bucket" Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/buckets/{bucketsId}`. |

### `logging.organizations.locations.buckets.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the bucket: "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" For example:"projects/my-project/locations/global/buckets/my-bucket" Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/buckets/{bucketsId}`. |

### `logging.organizations.locations.buckets.links.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The full resource name of the bucket to create a link for. "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/buckets/{bucketsId}`. |
| `linkId` | query | string | yes | Required. The ID to use for the link. The link_id can have up to 100 characters. A valid link_id must only have alphanumeric characters and underscores within it. |

### `logging.organizations.locations.buckets.links.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource name of the link to delete. "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/links/\[LINK_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/links/\[LINK_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/links/\[LINK_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/links/\[LINK_ID\]" Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/buckets/{bucketsId}/links/{linksId}`. |

### `logging.organizations.locations.buckets.links.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the link: "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/links/\[LINK_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/links/\[LINK_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/links/\[LINK_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/links/\[LINK_ID\]" Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/buckets/{bucketsId}/links/{linksId}`. |

### `logging.organizations.locations.buckets.links.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource whose links are to be listed: "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/buckets/{bucketsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. |
| `pageToken` | query | string | no | Optional. If present, then retrieve the next batch of results from the preceding call to this method. pageToken must be the value of nextPageToken from the previous response. |

### `logging.organizations.locations.buckets.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource whose buckets are to be listed: "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]" Note: The locations portion of the resource must be specified, but supplying the character - in place of LOCATION_ID will return all buckets. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Non-positive values are ignored. The presence of nextPageToken in the response indicates that more results might be available. |
| `pageToken` | query | string | no | Optional. If present, then retrieve the next batch of results from the preceding call to this method. pageToken must be the value of nextPageToken from the previous response. The values of other method parameters should be identical to those in the previous call. |

### `logging.organizations.locations.buckets.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource name of the bucket to update. "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" For example:"projects/my-project/locations/global/buckets/my-bucket" Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/buckets/{bucketsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask that specifies the fields in bucket that need an update. A bucket field will be overwritten if, and only if, it is in the update mask. name and output only fields cannot be updated.For a detailed FieldMask definition, see: https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#google.protobuf.FieldMaskFor example: updateMask=retention_days |

### `logging.organizations.locations.buckets.undelete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource name of the bucket to undelete. "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" For example:"projects/my-project/locations/global/buckets/my-bucket" Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/buckets/{bucketsId}`. |

### `logging.organizations.locations.buckets.updateAsync` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource name of the bucket to update. "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" For example:"projects/my-project/locations/global/buckets/my-bucket" Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/buckets/{bucketsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask that specifies the fields in bucket that need an update. A bucket field will be overwritten if, and only if, it is in the update mask. name and output only fields cannot be updated.For a detailed FieldMask definition, see: https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#google.protobuf.FieldMaskFor example: updateMask=retention_days |

### `logging.organizations.locations.buckets.views.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The bucket in which to create the view `"projects/[PROJECT_ID]/locations/[LOCATION_ID]/buckets/[BUCKET_ID]"` For example:"projects/my-project/locations/global/buckets/my-bucket" Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/buckets/{bucketsId}`. |
| `viewId` | query | string | yes | Required. A client-assigned identifier such as "my-view". Identifiers are limited to 100 characters and can include only letters, digits, underscores, and hyphens. |

### `logging.organizations.locations.buckets.views.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource name of the view to delete: "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/views/\[VIEW_ID\]" For example:"projects/my-project/locations/global/buckets/my-bucket/views/my-view" Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/buckets/{bucketsId}/views/{viewsId}`. |

### `logging.organizations.locations.buckets.views.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the policy: "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/views/\[VIEW_ID\]" For example:"projects/my-project/locations/global/buckets/my-bucket/views/my-view" Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/buckets/{bucketsId}/views/{viewsId}`. |

### `logging.organizations.locations.buckets.views.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/buckets/{bucketsId}/views/{viewsId}`. |

### `logging.organizations.locations.buckets.views.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The bucket whose views are to be listed: "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/buckets/{bucketsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request.Non-positive values are ignored. The presence of nextPageToken in the response indicates that more results might be available. |
| `pageToken` | query | string | no | Optional. If present, then retrieve the next batch of results from the preceding call to this method. pageToken must be the value of nextPageToken from the previous response. The values of other method parameters should be identical to those in the previous call. |

### `logging.organizations.locations.buckets.views.logs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name to list logs for: projects/\[PROJECT_ID\] organizations/\[ORGANIZATION_ID\] billingAccounts/\[BILLING_ACCOUNT_ID\] folders/\[FOLDER_ID\] Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/buckets/{bucketsId}/views/{viewsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Non-positive values are ignored. The presence of nextPageToken in the response indicates that more results might be available. |
| `pageToken` | query | string | no | Optional. If present, then retrieve the next batch of results from the preceding call to this method. pageToken must be the value of nextPageToken from the previous response. The values of other method parameters should be identical to those in the previous call. |
| `resourceNames` | query | repeated string | no | Optional. List of resource names to list logs for: projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/views/\[VIEW_ID\] organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/views/\[VIEW_ID\] billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/views/\[VIEW_ID\] folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/views/\[VIEW_ID\]To support legacy queries, it could also be: projects/\[PROJECT_ID\] organizations/\[ORGANIZATION_ID\] billingAccounts/\[BILLING_ACCOUNT_ID\] folders/\[FOLDER_ID\]The resource name in the parent field is added to this list. |

### `logging.organizations.locations.buckets.views.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource name of the view to update "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/views/\[VIEW_ID\]" For example:"projects/my-project/locations/global/buckets/my-bucket/views/my-view" Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/buckets/{bucketsId}/views/{viewsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask that specifies the fields in view that need an update. A field will be overwritten if, and only if, it is in the update mask. name and output only fields cannot be updated.For a detailed FieldMask definition, see https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#google.protobuf.FieldMaskFor example: updateMask=filter |

### `logging.organizations.locations.buckets.views.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/buckets/{bucketsId}/views/{viewsId}`. |

### `logging.organizations.locations.buckets.views.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/buckets/{bucketsId}/views/{viewsId}`. |

### `logging.organizations.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. |

### `logging.organizations.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like "displayName=tokyo", and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the next_page_token field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `logging.organizations.locations.logScopes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource in which to create the log scope: "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]" For example:"projects/my-project/locations/global" Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. |
| `logScopeId` | query | string | yes | Required. A client-assigned identifier such as "log-scope". Identifiers are limited to 100 characters and can include only letters, digits, underscores, hyphens, and periods. First character has to be alphanumeric. |

### `logging.organizations.locations.logScopes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the log scope to delete: "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]" For example:"projects/my-project/locations/global/logScopes/my-log-scope" Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/logScopes/{logScopesId}`. |

### `logging.organizations.locations.logScopes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the log scope: "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]" For example:"projects/my-project/locations/global/logScopes/my-log-scope" Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/logScopes/{logScopesId}`. |

### `logging.organizations.locations.logScopes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource whose log scopes are to be listed: "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]" Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request.Non-positive values are ignored. The presence of nextPageToken in the response indicates that more results might be available. |
| `pageToken` | query | string | no | Optional. If present, then retrieve the next batch of results from the preceding call to this method. pageToken must be the value of nextPageToken from the previous response. The values of other method parameters should be identical to those in the previous call. |

### `logging.organizations.locations.logScopes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The resource name of the log scope.Log scopes are only available in the global location. For example:projects/my-project/locations/global/logScopes/my-log-scope Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/logScopes/{logScopesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask that specifies the fields in log_scope that need an update. A field will be overwritten if, and only if, it is in the update mask. name and output only fields cannot be updated.For a detailed FieldMask definition, see https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#google.protobuf.FieldMaskFor example: updateMask=description |

### `logging.organizations.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/operations/{operationsId}`. |

### `logging.organizations.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/operations/{operationsId}`. |

### `logging.organizations.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to true, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be true when reading across collections. This field is not supported by default and will result in an UNIMPLEMENTED error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `logging.organizations.locations.recentQueries.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource to which the listed queries belong. "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]" For example:projects/my-project/locations/us-central1Note: The location portion of the resource must be specified, but supplying the character - in place of LOCATION_ID will return all recent queries. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. Specifies the type ("Logging" or "OpsAnalytics") of the recent queries to list. The only valid value for this field is one of the two allowable type function calls, which are the following: type("Logging") type("OpsAnalytics") |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Non-positive values are ignored. The presence of nextPageToken in the response indicates that more results might be available. |
| `pageToken` | query | string | no | Optional. If present, then retrieve the next batch of results from the preceding call to this method. pageToken must be the value of nextPageToken from the previous response. The values of other method parameters should be identical to those in the previous call. |

### `logging.organizations.locations.savedQueries.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource in which to create the saved query: "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]" For example: "projects/my-project/locations/global" "organizations/123456789/locations/us-central1" Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. |
| `savedQueryId` | query | string | no | Optional. The ID to use for the saved query, which will become the final component of the saved query's resource name.If the saved_query_id is not provided, the system will generate an alphanumeric ID.The saved_query_id is limited to 100 characters and can include only the following characters: upper and lower-case alphanumeric characters, underscores, hyphens, periods.First character has to be alphanumeric. |

### `logging.organizations.locations.savedQueries.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource name of the saved query to delete. "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/savedQueries/\[QUERY_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]/savedQueries/\[QUERY_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]/savedQueries/\[QUERY_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]/savedQueries/\[QUERY_ID\]" For example: "projects/my-project/locations/global/savedQueries/my-saved-query" Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/savedQueries/{savedQueriesId}`. |

### `logging.organizations.locations.savedQueries.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the saved query. "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/savedQueries/\[QUERY_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]/savedQueries/\[QUERY_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]/savedQueries/\[QUERY_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]/savedQueries/\[QUERY_ID\]" For example: "projects/my-project/locations/global/savedQueries/my-saved-query" Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/savedQueries/{savedQueriesId}`. |

### `logging.organizations.locations.savedQueries.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource to which the listed queries belong. "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]" For example: "projects/my-project/locations/us-central1" Note: The locations portion of the resource must be specified. To get a list of all saved queries, a wildcard character - can be used for LOCATION_ID, for example: "projects/my-project/locations/-" Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. Specifies the type ("Logging" or "OpsAnalytics") and the visibility (PRIVATE or SHARED) of the saved queries to list. If provided, the filter must contain either the type function or a visibility token, or both. If both are chosen, they can be placed in any order, but they must be joined by the AND operator or the empty character.The two supported type function calls are: type("Logging") type("OpsAnalytics")The two supported visibility tokens are: visibility = PRIVATE visibility = SHAREDFor example:type("Logging") AND visibility = PRIVATE visibility=SHARED type("OpsAnalytics") type("OpsAnalytics)" visibility = PRIVATE visibility = SHARED |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request.Non-positive values are ignored. The presence of nextPageToken in the response indicates that more results might be available. |
| `pageToken` | query | string | no | Optional. If present, then retrieve the next batch of results from the preceding call to this method. pageToken must be the value of nextPageToken from the previous response. The values of other method parameters should be identical to those in the previous call. |

### `logging.organizations.locations.savedQueries.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Resource name of the saved query.In the format: "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/savedQueries/\[QUERY_ID\]" For a list of supported locations, see Supported Regions (https://docs.cloud.google.com/logging/docs/region-support#bucket-regions)After the saved query is created, the location cannot be changed.If the user doesn't provide a QUERY_ID, the system will generate an alphanumeric ID. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/savedQueries/{savedQueriesId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. A non-empty list of fields to change in the existing saved query. Fields are relative to the saved_query and new values for the fields are taken from the corresponding fields in the SavedQuery included in this request. Fields not mentioned in update_mask are not changed and are ignored in the request.To update all mutable fields, specify an update_mask of \*.For example, to change the description and query filter text of a saved query, specify an update_mask of "description, query.filter". |

### `logging.organizations.logs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `logName` | path | string | yes | Required. The resource name of the log to delete: projects/\[PROJECT_ID\]/logs/\[LOG_ID\] organizations/\[ORGANIZATION_ID\]/logs/\[LOG_ID\] billingAccounts/\[BILLING_ACCOUNT_ID\]/logs/\[LOG_ID\] folders/\[FOLDER_ID\]/logs/\[LOG_ID\]\[LOG_ID\] must be URL-encoded. For example, "projects/my-project-id/logs/syslog", "organizations/123/logs/cloudaudit.googleapis.com%2Factivity".For more information about log names, see LogEntry. Format for this method (from its `flatPath`): `organizations/{organizationsId}/logs/{logsId}`. |

### `logging.organizations.logs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name to list logs for: projects/\[PROJECT_ID\] organizations/\[ORGANIZATION_ID\] billingAccounts/\[BILLING_ACCOUNT_ID\] folders/\[FOLDER_ID\] Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Non-positive values are ignored. The presence of nextPageToken in the response indicates that more results might be available. |
| `pageToken` | query | string | no | Optional. If present, then retrieve the next batch of results from the preceding call to this method. pageToken must be the value of nextPageToken from the previous response. The values of other method parameters should be identical to those in the previous call. |
| `resourceNames` | query | repeated string | no | Optional. List of resource names to list logs for: projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/views/\[VIEW_ID\] organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/views/\[VIEW_ID\] billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/views/\[VIEW_ID\] folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/views/\[VIEW_ID\]To support legacy queries, it could also be: projects/\[PROJECT_ID\] organizations/\[ORGANIZATION_ID\] billingAccounts/\[BILLING_ACCOUNT_ID\] folders/\[FOLDER_ID\]The resource name in the parent field is added to this list. |

### `logging.organizations.sinks.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource in which to create the sink: "projects/\[PROJECT_ID\]" "organizations/\[ORGANIZATION_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]" "folders/\[FOLDER_ID\]" For examples:"projects/my-project" "organizations/123456789" Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `customWriterIdentity` | query | string | no | Optional. The service account provided by the caller that will be used to write the log entries. The format must be serviceAccount:some@email. This field can only be specified when you are routing logs to a log bucket that is in a different project than the sink. When not specified, a Logging service account will automatically be generated. |
| `uniqueWriterIdentity` | query | boolean | no | Optional. Determines the kind of IAM identity returned as writer_identity in the new sink. If this value is omitted or set to false, and if the sink's parent is a project, then the value returned as writer_identity is the same group or service account used by Cloud Logging before the addition of writer identities to this API. The sink's destination must be in the same project as the sink itself.If this field is set to true, or if the sink is owned by a non-project resource such as an organization, then the value of writer_identity will be a service agent (https://docs.cloud.google.com/iam/docs/service-account-types#service-agents) used by the sinks with the same parent. For more information, see writer_identity in LogSink. |

### `logging.organizations.sinks.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `sinkName` | path | string | yes | Required. The full resource name of the sink to delete, including the parent resource and the sink identifier: "projects/\[PROJECT_ID\]/sinks/\[SINK_ID\]" "organizations/\[ORGANIZATION_ID\]/sinks/\[SINK_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/sinks/\[SINK_ID\]" "folders/\[FOLDER_ID\]/sinks/\[SINK_ID\]" For example:"projects/my-project/sinks/my-sink" Format for this method (from its `flatPath`): `organizations/{organizationsId}/sinks/{sinksId}`. |

### `logging.organizations.sinks.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `sinkName` | path | string | yes | Required. The resource name of the sink: "projects/\[PROJECT_ID\]/sinks/\[SINK_ID\]" "organizations/\[ORGANIZATION_ID\]/sinks/\[SINK_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/sinks/\[SINK_ID\]" "folders/\[FOLDER_ID\]/sinks/\[SINK_ID\]" For example:"projects/my-project/sinks/my-sink" Format for this method (from its `flatPath`): `organizations/{organizationsId}/sinks/{sinksId}`. |

### `logging.organizations.sinks.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource whose sinks are to be listed: "projects/\[PROJECT_ID\]" "organizations/\[ORGANIZATION_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]" "folders/\[FOLDER_ID\]" Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `filter` | query | string | no | Optional. A filter expression to constrain the sinks returned. Today, this only supports the following strings: '' 'in_scope("ALL")', 'in_scope("ANCESTOR")', 'in_scope("DEFAULT")'.Description of scopes below. ALL: Includes all of the sinks which can be returned in any other scope. ANCESTOR: Includes intercepting sinks owned by ancestor resources. DEFAULT: Includes sinks owned by parent.When the empty string is provided, then the filter 'in_scope("DEFAULT")' is applied. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Non-positive values are ignored. The presence of nextPageToken in the response indicates that more results might be available. |
| `pageToken` | query | string | no | Optional. If present, then retrieve the next batch of results from the preceding call to this method. pageToken must be the value of nextPageToken from the previous response. The values of other method parameters should be identical to those in the previous call. |

### `logging.organizations.sinks.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `sinkName` | path | string | yes | Required. The full resource name of the sink to update, including the parent resource and the sink identifier: "projects/\[PROJECT_ID\]/sinks/\[SINK_ID\]" "organizations/\[ORGANIZATION_ID\]/sinks/\[SINK_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/sinks/\[SINK_ID\]" "folders/\[FOLDER_ID\]/sinks/\[SINK_ID\]" For example:"projects/my-project/sinks/my-sink" Format for this method (from its `flatPath`): `organizations/{organizationsId}/sinks/{sinksId}`. |
| `customWriterIdentity` | query | string | no | Optional. The service account provided by the caller that will be used to write the log entries. The format must be serviceAccount:some@email. This field can only be specified when you are routing logs to a log bucket that is in a different project than the sink. When not specified, a Logging service account will automatically be generated. |
| `uniqueWriterIdentity` | query | boolean | no | Optional. See sinks.create for a description of this field. When updating a sink, the effect of this field on the value of writer_identity in the updated sink depends on both the old and new values of this field: If the old and new values of this field are both false or both true, then there is no change to the sink's writer_identity. If the old value is false and the new value is true, then writer_identity is changed to a service agent (https://docs.cloud.google.com/iam/docs/service-account-types#service-agents) owned by Cloud Logging. It is an error if the old value is true and the new value is set to false or defaulted to false. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask that specifies the fields in sink that need an update. A sink field will be overwritten if, and only if, it is in the update mask. name and output only fields cannot be updated.An empty updateMask is temporarily treated as using the following mask for backwards compatibility purposes:destination,filter,includeChildrenAt some point in the future, behavior will be removed and specifying an empty updateMask will be an error.For a detailed FieldMask definition, see https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#google.protobuf.FieldMaskFor example: updateMask=filter |

### `logging.organizations.sinks.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `sinkName` | path | string | yes | Required. The full resource name of the sink to update, including the parent resource and the sink identifier: "projects/\[PROJECT_ID\]/sinks/\[SINK_ID\]" "organizations/\[ORGANIZATION_ID\]/sinks/\[SINK_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/sinks/\[SINK_ID\]" "folders/\[FOLDER_ID\]/sinks/\[SINK_ID\]" For example:"projects/my-project/sinks/my-sink" Format for this method (from its `flatPath`): `organizations/{organizationsId}/sinks/{sinksId}`. |
| `customWriterIdentity` | query | string | no | Optional. The service account provided by the caller that will be used to write the log entries. The format must be serviceAccount:some@email. This field can only be specified when you are routing logs to a log bucket that is in a different project than the sink. When not specified, a Logging service account will automatically be generated. |
| `uniqueWriterIdentity` | query | boolean | no | Optional. See sinks.create for a description of this field. When updating a sink, the effect of this field on the value of writer_identity in the updated sink depends on both the old and new values of this field: If the old and new values of this field are both false or both true, then there is no change to the sink's writer_identity. If the old value is false and the new value is true, then writer_identity is changed to a service agent (https://docs.cloud.google.com/iam/docs/service-account-types#service-agents) owned by Cloud Logging. It is an error if the old value is true and the new value is set to false or defaulted to false. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask that specifies the fields in sink that need an update. A sink field will be overwritten if, and only if, it is in the update mask. name and output only fields cannot be updated.An empty updateMask is temporarily treated as using the following mask for backwards compatibility purposes:destination,filter,includeChildrenAt some point in the future, behavior will be removed and specifying an empty updateMask will be an error.For a detailed FieldMask definition, see https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#google.protobuf.FieldMaskFor example: updateMask=filter |

### `logging.organizations.updateCmekSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name for the CMEK settings to update. "projects/\[PROJECT_ID\]/cmekSettings" "organizations/\[ORGANIZATION_ID\]/cmekSettings" "billingAccounts/\[BILLING_ACCOUNT_ID\]/cmekSettings" "folders/\[FOLDER_ID\]/cmekSettings" For example:"organizations/12345/cmekSettings"Note: CMEK for the Log Router can currently only be configured for Google Cloud organizations. Once configured, it applies to all projects and folders in the Google Cloud organization. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask identifying which fields from cmek_settings should be updated. A field will be overwritten if and only if it is in the update mask. Output only fields cannot be updated.See FieldMask for more information.For example: "updateMask=kmsKeyName" |

### `logging.organizations.updateSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name for the settings to update. "organizations/\[ORGANIZATION_ID\]/settings" "folders/\[FOLDER_ID\]/settings" For example:"organizations/12345/settings" Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask identifying which fields from settings should be updated. A field will be overwritten if and only if it is in the update mask. Output only fields cannot be updated.See FieldMask for more information.For example: "updateMask=kmsKeyName" |

### `logging.projects.exclusions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource in which to create the exclusion: "projects/\[PROJECT_ID\]" "organizations/\[ORGANIZATION_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]" "folders/\[FOLDER_ID\]" For examples:"projects/my-logging-project" "organizations/123456789" Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `logging.projects.exclusions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of an existing exclusion to delete: "projects/\[PROJECT_ID\]/exclusions/\[EXCLUSION_ID\]" "organizations/\[ORGANIZATION_ID\]/exclusions/\[EXCLUSION_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/exclusions/\[EXCLUSION_ID\]" "folders/\[FOLDER_ID\]/exclusions/\[EXCLUSION_ID\]" For example:"projects/my-project/exclusions/my-exclusion" Format for this method (from its `flatPath`): `projects/{projectsId}/exclusions/{exclusionsId}`. |

### `logging.projects.exclusions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of an existing exclusion: "projects/\[PROJECT_ID\]/exclusions/\[EXCLUSION_ID\]" "organizations/\[ORGANIZATION_ID\]/exclusions/\[EXCLUSION_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/exclusions/\[EXCLUSION_ID\]" "folders/\[FOLDER_ID\]/exclusions/\[EXCLUSION_ID\]" For example:"projects/my-project/exclusions/my-exclusion" Format for this method (from its `flatPath`): `projects/{projectsId}/exclusions/{exclusionsId}`. |

### `logging.projects.exclusions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource whose exclusions are to be listed. "projects/\[PROJECT_ID\]" "organizations/\[ORGANIZATION_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]" "folders/\[FOLDER_ID\]" Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Non-positive values are ignored. The presence of nextPageToken in the response indicates that more results might be available. |
| `pageToken` | query | string | no | Optional. If present, then retrieve the next batch of results from the preceding call to this method. pageToken must be the value of nextPageToken from the previous response. The values of other method parameters should be identical to those in the previous call. |

### `logging.projects.exclusions.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the exclusion to update: "projects/\[PROJECT_ID\]/exclusions/\[EXCLUSION_ID\]" "organizations/\[ORGANIZATION_ID\]/exclusions/\[EXCLUSION_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/exclusions/\[EXCLUSION_ID\]" "folders/\[FOLDER_ID\]/exclusions/\[EXCLUSION_ID\]" For example:"projects/my-project/exclusions/my-exclusion" Format for this method (from its `flatPath`): `projects/{projectsId}/exclusions/{exclusionsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. A non-empty list of fields to change in the existing exclusion. New values for the fields are taken from the corresponding fields in the LogExclusion included in this request. Fields not mentioned in update_mask are not changed and are ignored in the request.For example, to change the filter and description of an exclusion, specify an update_mask of "filter,description". |

### `logging.projects.getCmekSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource for which to retrieve CMEK settings. "projects/\[PROJECT_ID\]/cmekSettings" "organizations/\[ORGANIZATION_ID\]/cmekSettings" "billingAccounts/\[BILLING_ACCOUNT_ID\]/cmekSettings" "folders/\[FOLDER_ID\]/cmekSettings" For example:"organizations/12345/cmekSettings"Note: CMEK for the Log Router can be configured for Google Cloud projects, folders, organizations, and billing accounts. Once configured for an organization, it applies to all projects and folders in the Google Cloud organization. Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `logging.projects.getSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource for which to retrieve settings. "projects/\[PROJECT_ID\]/settings" "organizations/\[ORGANIZATION_ID\]/settings" "billingAccounts/\[BILLING_ACCOUNT_ID\]/settings" "folders/\[FOLDER_ID\]/settings" For example:"organizations/12345/settings"Note: Settings can be retrieved for Google Cloud projects, folders, organizations, and billing accounts. Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `logging.projects.locations.buckets.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource in which to create the log bucket: "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]" For example:"projects/my-project/locations/global" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `bucketId` | query | string | yes | Required. A client-assigned identifier such as "my-bucket". Identifiers are limited to 100 characters and can include only letters, digits, underscores, hyphens, and periods. Bucket identifiers must start with an alphanumeric character. |

### `logging.projects.locations.buckets.createAsync` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource in which to create the log bucket: "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]" For example:"projects/my-project/locations/global" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `bucketId` | query | string | yes | Required. A client-assigned identifier such as "my-bucket". Identifiers are limited to 100 characters and can include only letters, digits, underscores, hyphens, and periods. Bucket identifiers must start with an alphanumeric character. |

### `logging.projects.locations.buckets.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource name of the bucket to delete. "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" For example:"projects/my-project/locations/global/buckets/my-bucket" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/buckets/{bucketsId}`. |

### `logging.projects.locations.buckets.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the bucket: "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" For example:"projects/my-project/locations/global/buckets/my-bucket" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/buckets/{bucketsId}`. |

### `logging.projects.locations.buckets.links.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The full resource name of the bucket to create a link for. "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/buckets/{bucketsId}`. |
| `linkId` | query | string | yes | Required. The ID to use for the link. The link_id can have up to 100 characters. A valid link_id must only have alphanumeric characters and underscores within it. |

### `logging.projects.locations.buckets.links.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource name of the link to delete. "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/links/\[LINK_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/links/\[LINK_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/links/\[LINK_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/links/\[LINK_ID\]" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/buckets/{bucketsId}/links/{linksId}`. |

### `logging.projects.locations.buckets.links.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the link: "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/links/\[LINK_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/links/\[LINK_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/links/\[LINK_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/links/\[LINK_ID\]" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/buckets/{bucketsId}/links/{linksId}`. |

### `logging.projects.locations.buckets.links.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource whose links are to be listed: "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/buckets/{bucketsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. |
| `pageToken` | query | string | no | Optional. If present, then retrieve the next batch of results from the preceding call to this method. pageToken must be the value of nextPageToken from the previous response. |

### `logging.projects.locations.buckets.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource whose buckets are to be listed: "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]" Note: The locations portion of the resource must be specified, but supplying the character - in place of LOCATION_ID will return all buckets. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Non-positive values are ignored. The presence of nextPageToken in the response indicates that more results might be available. |
| `pageToken` | query | string | no | Optional. If present, then retrieve the next batch of results from the preceding call to this method. pageToken must be the value of nextPageToken from the previous response. The values of other method parameters should be identical to those in the previous call. |

### `logging.projects.locations.buckets.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource name of the bucket to update. "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" For example:"projects/my-project/locations/global/buckets/my-bucket" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/buckets/{bucketsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask that specifies the fields in bucket that need an update. A bucket field will be overwritten if, and only if, it is in the update mask. name and output only fields cannot be updated.For a detailed FieldMask definition, see: https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#google.protobuf.FieldMaskFor example: updateMask=retention_days |

### `logging.projects.locations.buckets.undelete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource name of the bucket to undelete. "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" For example:"projects/my-project/locations/global/buckets/my-bucket" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/buckets/{bucketsId}`. |

### `logging.projects.locations.buckets.updateAsync` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource name of the bucket to update. "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" For example:"projects/my-project/locations/global/buckets/my-bucket" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/buckets/{bucketsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask that specifies the fields in bucket that need an update. A bucket field will be overwritten if, and only if, it is in the update mask. name and output only fields cannot be updated.For a detailed FieldMask definition, see: https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#google.protobuf.FieldMaskFor example: updateMask=retention_days |

### `logging.projects.locations.buckets.views.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The bucket in which to create the view `"projects/[PROJECT_ID]/locations/[LOCATION_ID]/buckets/[BUCKET_ID]"` For example:"projects/my-project/locations/global/buckets/my-bucket" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/buckets/{bucketsId}`. |
| `viewId` | query | string | yes | Required. A client-assigned identifier such as "my-view". Identifiers are limited to 100 characters and can include only letters, digits, underscores, and hyphens. |

### `logging.projects.locations.buckets.views.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource name of the view to delete: "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/views/\[VIEW_ID\]" For example:"projects/my-project/locations/global/buckets/my-bucket/views/my-view" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/buckets/{bucketsId}/views/{viewsId}`. |

### `logging.projects.locations.buckets.views.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the policy: "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/views/\[VIEW_ID\]" For example:"projects/my-project/locations/global/buckets/my-bucket/views/my-view" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/buckets/{bucketsId}/views/{viewsId}`. |

### `logging.projects.locations.buckets.views.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/buckets/{bucketsId}/views/{viewsId}`. |

### `logging.projects.locations.buckets.views.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The bucket whose views are to be listed: "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/buckets/{bucketsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request.Non-positive values are ignored. The presence of nextPageToken in the response indicates that more results might be available. |
| `pageToken` | query | string | no | Optional. If present, then retrieve the next batch of results from the preceding call to this method. pageToken must be the value of nextPageToken from the previous response. The values of other method parameters should be identical to those in the previous call. |

### `logging.projects.locations.buckets.views.logs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name to list logs for: projects/\[PROJECT_ID\] organizations/\[ORGANIZATION_ID\] billingAccounts/\[BILLING_ACCOUNT_ID\] folders/\[FOLDER_ID\] Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/buckets/{bucketsId}/views/{viewsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Non-positive values are ignored. The presence of nextPageToken in the response indicates that more results might be available. |
| `pageToken` | query | string | no | Optional. If present, then retrieve the next batch of results from the preceding call to this method. pageToken must be the value of nextPageToken from the previous response. The values of other method parameters should be identical to those in the previous call. |
| `resourceNames` | query | repeated string | no | Optional. List of resource names to list logs for: projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/views/\[VIEW_ID\] organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/views/\[VIEW_ID\] billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/views/\[VIEW_ID\] folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/views/\[VIEW_ID\]To support legacy queries, it could also be: projects/\[PROJECT_ID\] organizations/\[ORGANIZATION_ID\] billingAccounts/\[BILLING_ACCOUNT_ID\] folders/\[FOLDER_ID\]The resource name in the parent field is added to this list. |

### `logging.projects.locations.buckets.views.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource name of the view to update "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/views/\[VIEW_ID\]" For example:"projects/my-project/locations/global/buckets/my-bucket/views/my-view" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/buckets/{bucketsId}/views/{viewsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask that specifies the fields in view that need an update. A field will be overwritten if, and only if, it is in the update mask. name and output only fields cannot be updated.For a detailed FieldMask definition, see https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#google.protobuf.FieldMaskFor example: updateMask=filter |

### `logging.projects.locations.buckets.views.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/buckets/{bucketsId}/views/{viewsId}`. |

### `logging.projects.locations.buckets.views.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/buckets/{bucketsId}/views/{viewsId}`. |

### `logging.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `logging.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like "displayName=tokyo", and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the next_page_token field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `logging.projects.locations.logScopes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource in which to create the log scope: "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]" For example:"projects/my-project/locations/global" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `logScopeId` | query | string | yes | Required. A client-assigned identifier such as "log-scope". Identifiers are limited to 100 characters and can include only letters, digits, underscores, hyphens, and periods. First character has to be alphanumeric. |

### `logging.projects.locations.logScopes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the log scope to delete: "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]" For example:"projects/my-project/locations/global/logScopes/my-log-scope" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/logScopes/{logScopesId}`. |

### `logging.projects.locations.logScopes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the log scope: "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]" For example:"projects/my-project/locations/global/logScopes/my-log-scope" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/logScopes/{logScopesId}`. |

### `logging.projects.locations.logScopes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource whose log scopes are to be listed: "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request.Non-positive values are ignored. The presence of nextPageToken in the response indicates that more results might be available. |
| `pageToken` | query | string | no | Optional. If present, then retrieve the next batch of results from the preceding call to this method. pageToken must be the value of nextPageToken from the previous response. The values of other method parameters should be identical to those in the previous call. |

### `logging.projects.locations.logScopes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The resource name of the log scope.Log scopes are only available in the global location. For example:projects/my-project/locations/global/logScopes/my-log-scope Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/logScopes/{logScopesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask that specifies the fields in log_scope that need an update. A field will be overwritten if, and only if, it is in the update mask. name and output only fields cannot be updated.For a detailed FieldMask definition, see https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#google.protobuf.FieldMaskFor example: updateMask=description |

### `logging.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `logging.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `logging.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to true, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field.This can only be true when reading across collections. For example, when parent is set to "projects/example/locations/-".This field is not supported by default and will result in an UNIMPLEMENTED error if set unless explicitly documented otherwise in service or product specific documentation. |

### `logging.projects.locations.recentQueries.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource to which the listed queries belong. "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]" For example:projects/my-project/locations/us-central1Note: The location portion of the resource must be specified, but supplying the character - in place of LOCATION_ID will return all recent queries. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. Specifies the type ("Logging" or "OpsAnalytics") of the recent queries to list. The only valid value for this field is one of the two allowable type function calls, which are the following: type("Logging") type("OpsAnalytics") |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Non-positive values are ignored. The presence of nextPageToken in the response indicates that more results might be available. |
| `pageToken` | query | string | no | Optional. If present, then retrieve the next batch of results from the preceding call to this method. pageToken must be the value of nextPageToken from the previous response. The values of other method parameters should be identical to those in the previous call. |

### `logging.projects.locations.savedQueries.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource in which to create the saved query: "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]" For example: "projects/my-project/locations/global" "organizations/123456789/locations/us-central1" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `savedQueryId` | query | string | no | Optional. The ID to use for the saved query, which will become the final component of the saved query's resource name.If the saved_query_id is not provided, the system will generate an alphanumeric ID.The saved_query_id is limited to 100 characters and can include only the following characters: upper and lower-case alphanumeric characters, underscores, hyphens, periods.First character has to be alphanumeric. |

### `logging.projects.locations.savedQueries.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The full resource name of the saved query to delete. "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/savedQueries/\[QUERY_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]/savedQueries/\[QUERY_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]/savedQueries/\[QUERY_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]/savedQueries/\[QUERY_ID\]" For example: "projects/my-project/locations/global/savedQueries/my-saved-query" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/savedQueries/{savedQueriesId}`. |

### `logging.projects.locations.savedQueries.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the saved query. "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/savedQueries/\[QUERY_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]/savedQueries/\[QUERY_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]/savedQueries/\[QUERY_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]/savedQueries/\[QUERY_ID\]" For example: "projects/my-project/locations/global/savedQueries/my-saved-query" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/savedQueries/{savedQueriesId}`. |

### `logging.projects.locations.savedQueries.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource to which the listed queries belong. "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]" "organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]" "folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]" For example: "projects/my-project/locations/us-central1" Note: The locations portion of the resource must be specified. To get a list of all saved queries, a wildcard character - can be used for LOCATION_ID, for example: "projects/my-project/locations/-" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. Specifies the type ("Logging" or "OpsAnalytics") and the visibility (PRIVATE or SHARED) of the saved queries to list. If provided, the filter must contain either the type function or a visibility token, or both. If both are chosen, they can be placed in any order, but they must be joined by the AND operator or the empty character.The two supported type function calls are: type("Logging") type("OpsAnalytics")The two supported visibility tokens are: visibility = PRIVATE visibility = SHAREDFor example:type("Logging") AND visibility = PRIVATE visibility=SHARED type("OpsAnalytics") type("OpsAnalytics)" visibility = PRIVATE visibility = SHARED |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request.Non-positive values are ignored. The presence of nextPageToken in the response indicates that more results might be available. |
| `pageToken` | query | string | no | Optional. If present, then retrieve the next batch of results from the preceding call to this method. pageToken must be the value of nextPageToken from the previous response. The values of other method parameters should be identical to those in the previous call. |

### `logging.projects.locations.savedQueries.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Resource name of the saved query.In the format: "projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/savedQueries/\[QUERY_ID\]" For a list of supported locations, see Supported Regions (https://docs.cloud.google.com/logging/docs/region-support#bucket-regions)After the saved query is created, the location cannot be changed.If the user doesn't provide a QUERY_ID, the system will generate an alphanumeric ID. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/savedQueries/{savedQueriesId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. A non-empty list of fields to change in the existing saved query. Fields are relative to the saved_query and new values for the fields are taken from the corresponding fields in the SavedQuery included in this request. Fields not mentioned in update_mask are not changed and are ignored in the request.To update all mutable fields, specify an update_mask of \*.For example, to change the description and query filter text of a saved query, specify an update_mask of "description, query.filter". |

### `logging.projects.logs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `logName` | path | string | yes | Required. The resource name of the log to delete: projects/\[PROJECT_ID\]/logs/\[LOG_ID\] organizations/\[ORGANIZATION_ID\]/logs/\[LOG_ID\] billingAccounts/\[BILLING_ACCOUNT_ID\]/logs/\[LOG_ID\] folders/\[FOLDER_ID\]/logs/\[LOG_ID\]\[LOG_ID\] must be URL-encoded. For example, "projects/my-project-id/logs/syslog", "organizations/123/logs/cloudaudit.googleapis.com%2Factivity".For more information about log names, see LogEntry. Format for this method (from its `flatPath`): `projects/{projectsId}/logs/{logsId}`. |

### `logging.projects.logs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name to list logs for: projects/\[PROJECT_ID\] organizations/\[ORGANIZATION_ID\] billingAccounts/\[BILLING_ACCOUNT_ID\] folders/\[FOLDER_ID\] Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Non-positive values are ignored. The presence of nextPageToken in the response indicates that more results might be available. |
| `pageToken` | query | string | no | Optional. If present, then retrieve the next batch of results from the preceding call to this method. pageToken must be the value of nextPageToken from the previous response. The values of other method parameters should be identical to those in the previous call. |
| `resourceNames` | query | repeated string | no | Optional. List of resource names to list logs for: projects/\[PROJECT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/views/\[VIEW_ID\] organizations/\[ORGANIZATION_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/views/\[VIEW_ID\] billingAccounts/\[BILLING_ACCOUNT_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/views/\[VIEW_ID\] folders/\[FOLDER_ID\]/locations/\[LOCATION_ID\]/buckets/\[BUCKET_ID\]/views/\[VIEW_ID\]To support legacy queries, it could also be: projects/\[PROJECT_ID\] organizations/\[ORGANIZATION_ID\] billingAccounts/\[BILLING_ACCOUNT_ID\] folders/\[FOLDER_ID\]The resource name in the parent field is added to this list. |

### `logging.projects.metrics.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the project in which to create the metric: "projects/\[PROJECT_ID\]" The new metric must be provided in the request. |

### `logging.projects.metrics.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `metricName` | path | string | yes | Required. The resource name of the metric to delete: "projects/\[PROJECT_ID\]/metrics/\[METRIC_ID\]" |

### `logging.projects.metrics.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `metricName` | path | string | yes | Required. The resource name of the desired metric: "projects/\[PROJECT_ID\]/metrics/\[METRIC_ID\]" |

### `logging.projects.metrics.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the project containing the metrics: "projects/\[PROJECT_ID\]" |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Non-positive values are ignored. The presence of nextPageToken in the response indicates that more results might be available. |
| `pageToken` | query | string | no | Optional. If present, then retrieve the next batch of results from the preceding call to this method. pageToken must be the value of nextPageToken from the previous response. The values of other method parameters should be identical to those in the previous call. |

### `logging.projects.metrics.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `metricName` | path | string | yes | Required. The resource name of the metric to update: "projects/\[PROJECT_ID\]/metrics/\[METRIC_ID\]" The updated metric must be provided in the request and it's name field must be the same as \[METRIC_ID\] If the metric does not exist in \[PROJECT_ID\], then a new metric is created. |

### `logging.projects.sinks.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource in which to create the sink: "projects/\[PROJECT_ID\]" "organizations/\[ORGANIZATION_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]" "folders/\[FOLDER_ID\]" For examples:"projects/my-project" "organizations/123456789" Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `customWriterIdentity` | query | string | no | Optional. The service account provided by the caller that will be used to write the log entries. The format must be serviceAccount:some@email. This field can only be specified when you are routing logs to a log bucket that is in a different project than the sink. When not specified, a Logging service account will automatically be generated. |
| `uniqueWriterIdentity` | query | boolean | no | Optional. Determines the kind of IAM identity returned as writer_identity in the new sink. If this value is omitted or set to false, and if the sink's parent is a project, then the value returned as writer_identity is the same group or service account used by Cloud Logging before the addition of writer identities to this API. The sink's destination must be in the same project as the sink itself.If this field is set to true, or if the sink is owned by a non-project resource such as an organization, then the value of writer_identity will be a service agent (https://docs.cloud.google.com/iam/docs/service-account-types#service-agents) used by the sinks with the same parent. For more information, see writer_identity in LogSink. |

### `logging.projects.sinks.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `sinkName` | path | string | yes | Required. The full resource name of the sink to delete, including the parent resource and the sink identifier: "projects/\[PROJECT_ID\]/sinks/\[SINK_ID\]" "organizations/\[ORGANIZATION_ID\]/sinks/\[SINK_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/sinks/\[SINK_ID\]" "folders/\[FOLDER_ID\]/sinks/\[SINK_ID\]" For example:"projects/my-project/sinks/my-sink" Format for this method (from its `flatPath`): `projects/{projectsId}/sinks/{sinksId}`. |

### `logging.projects.sinks.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `sinkName` | path | string | yes | Required. The resource name of the sink: "projects/\[PROJECT_ID\]/sinks/\[SINK_ID\]" "organizations/\[ORGANIZATION_ID\]/sinks/\[SINK_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/sinks/\[SINK_ID\]" "folders/\[FOLDER_ID\]/sinks/\[SINK_ID\]" For example:"projects/my-project/sinks/my-sink" Format for this method (from its `flatPath`): `projects/{projectsId}/sinks/{sinksId}`. |

### `logging.projects.sinks.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource whose sinks are to be listed: "projects/\[PROJECT_ID\]" "organizations/\[ORGANIZATION_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]" "folders/\[FOLDER_ID\]" Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `filter` | query | string | no | Optional. A filter expression to constrain the sinks returned. Today, this only supports the following strings: '' 'in_scope("ALL")', 'in_scope("ANCESTOR")', 'in_scope("DEFAULT")'.Description of scopes below. ALL: Includes all of the sinks which can be returned in any other scope. ANCESTOR: Includes intercepting sinks owned by ancestor resources. DEFAULT: Includes sinks owned by parent.When the empty string is provided, then the filter 'in_scope("DEFAULT")' is applied. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Non-positive values are ignored. The presence of nextPageToken in the response indicates that more results might be available. |
| `pageToken` | query | string | no | Optional. If present, then retrieve the next batch of results from the preceding call to this method. pageToken must be the value of nextPageToken from the previous response. The values of other method parameters should be identical to those in the previous call. |

### `logging.projects.sinks.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `sinkName` | path | string | yes | Required. The full resource name of the sink to update, including the parent resource and the sink identifier: "projects/\[PROJECT_ID\]/sinks/\[SINK_ID\]" "organizations/\[ORGANIZATION_ID\]/sinks/\[SINK_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/sinks/\[SINK_ID\]" "folders/\[FOLDER_ID\]/sinks/\[SINK_ID\]" For example:"projects/my-project/sinks/my-sink" Format for this method (from its `flatPath`): `projects/{projectsId}/sinks/{sinksId}`. |
| `customWriterIdentity` | query | string | no | Optional. The service account provided by the caller that will be used to write the log entries. The format must be serviceAccount:some@email. This field can only be specified when you are routing logs to a log bucket that is in a different project than the sink. When not specified, a Logging service account will automatically be generated. |
| `uniqueWriterIdentity` | query | boolean | no | Optional. See sinks.create for a description of this field. When updating a sink, the effect of this field on the value of writer_identity in the updated sink depends on both the old and new values of this field: If the old and new values of this field are both false or both true, then there is no change to the sink's writer_identity. If the old value is false and the new value is true, then writer_identity is changed to a service agent (https://docs.cloud.google.com/iam/docs/service-account-types#service-agents) owned by Cloud Logging. It is an error if the old value is true and the new value is set to false or defaulted to false. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask that specifies the fields in sink that need an update. A sink field will be overwritten if, and only if, it is in the update mask. name and output only fields cannot be updated.An empty updateMask is temporarily treated as using the following mask for backwards compatibility purposes:destination,filter,includeChildrenAt some point in the future, behavior will be removed and specifying an empty updateMask will be an error.For a detailed FieldMask definition, see https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#google.protobuf.FieldMaskFor example: updateMask=filter |

### `logging.projects.sinks.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `sinkName` | path | string | yes | Required. The full resource name of the sink to update, including the parent resource and the sink identifier: "projects/\[PROJECT_ID\]/sinks/\[SINK_ID\]" "organizations/\[ORGANIZATION_ID\]/sinks/\[SINK_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/sinks/\[SINK_ID\]" "folders/\[FOLDER_ID\]/sinks/\[SINK_ID\]" For example:"projects/my-project/sinks/my-sink" Format for this method (from its `flatPath`): `projects/{projectsId}/sinks/{sinksId}`. |
| `customWriterIdentity` | query | string | no | Optional. The service account provided by the caller that will be used to write the log entries. The format must be serviceAccount:some@email. This field can only be specified when you are routing logs to a log bucket that is in a different project than the sink. When not specified, a Logging service account will automatically be generated. |
| `uniqueWriterIdentity` | query | boolean | no | Optional. See sinks.create for a description of this field. When updating a sink, the effect of this field on the value of writer_identity in the updated sink depends on both the old and new values of this field: If the old and new values of this field are both false or both true, then there is no change to the sink's writer_identity. If the old value is false and the new value is true, then writer_identity is changed to a service agent (https://docs.cloud.google.com/iam/docs/service-account-types#service-agents) owned by Cloud Logging. It is an error if the old value is true and the new value is set to false or defaulted to false. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask that specifies the fields in sink that need an update. A sink field will be overwritten if, and only if, it is in the update mask. name and output only fields cannot be updated.An empty updateMask is temporarily treated as using the following mask for backwards compatibility purposes:destination,filter,includeChildrenAt some point in the future, behavior will be removed and specifying an empty updateMask will be an error.For a detailed FieldMask definition, see https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#google.protobuf.FieldMaskFor example: updateMask=filter |

### `logging.sinks.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource in which to create the sink: "projects/\[PROJECT_ID\]" "organizations/\[ORGANIZATION_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]" "folders/\[FOLDER_ID\]" For examples:"projects/my-project" "organizations/123456789" Format for this method (from its `flatPath`): `{v2Id}/{v2Id1}`. |
| `customWriterIdentity` | query | string | no | Optional. The service account provided by the caller that will be used to write the log entries. The format must be serviceAccount:some@email. This field can only be specified when you are routing logs to a log bucket that is in a different project than the sink. When not specified, a Logging service account will automatically be generated. |
| `uniqueWriterIdentity` | query | boolean | no | Optional. Determines the kind of IAM identity returned as writer_identity in the new sink. If this value is omitted or set to false, and if the sink's parent is a project, then the value returned as writer_identity is the same group or service account used by Cloud Logging before the addition of writer identities to this API. The sink's destination must be in the same project as the sink itself.If this field is set to true, or if the sink is owned by a non-project resource such as an organization, then the value of writer_identity will be a service agent (https://docs.cloud.google.com/iam/docs/service-account-types#service-agents) used by the sinks with the same parent. For more information, see writer_identity in LogSink. |

### `logging.sinks.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `sinkName` | path | string | yes | Required. The full resource name of the sink to delete, including the parent resource and the sink identifier: "projects/\[PROJECT_ID\]/sinks/\[SINK_ID\]" "organizations/\[ORGANIZATION_ID\]/sinks/\[SINK_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/sinks/\[SINK_ID\]" "folders/\[FOLDER_ID\]/sinks/\[SINK_ID\]" For example:"projects/my-project/sinks/my-sink" Format for this method (from its `flatPath`): `{v2Id}/{v2Id1}/sinks/{sinksId}`. |

### `logging.sinks.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `sinkName` | path | string | yes | Required. The resource name of the sink: "projects/\[PROJECT_ID\]/sinks/\[SINK_ID\]" "organizations/\[ORGANIZATION_ID\]/sinks/\[SINK_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/sinks/\[SINK_ID\]" "folders/\[FOLDER_ID\]/sinks/\[SINK_ID\]" For example:"projects/my-project/sinks/my-sink" Format for this method (from its `flatPath`): `{v2Id}/{v2Id1}/sinks/{sinksId}`. |

### `logging.sinks.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource whose sinks are to be listed: "projects/\[PROJECT_ID\]" "organizations/\[ORGANIZATION_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]" "folders/\[FOLDER_ID\]" Format for this method (from its `flatPath`): `{v2Id}/{v2Id1}`. |
| `filter` | query | string | no | Optional. A filter expression to constrain the sinks returned. Today, this only supports the following strings: '' 'in_scope("ALL")', 'in_scope("ANCESTOR")', 'in_scope("DEFAULT")'.Description of scopes below. ALL: Includes all of the sinks which can be returned in any other scope. ANCESTOR: Includes intercepting sinks owned by ancestor resources. DEFAULT: Includes sinks owned by parent.When the empty string is provided, then the filter 'in_scope("DEFAULT")' is applied. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Non-positive values are ignored. The presence of nextPageToken in the response indicates that more results might be available. |
| `pageToken` | query | string | no | Optional. If present, then retrieve the next batch of results from the preceding call to this method. pageToken must be the value of nextPageToken from the previous response. The values of other method parameters should be identical to those in the previous call. |

### `logging.sinks.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `sinkName` | path | string | yes | Required. The full resource name of the sink to update, including the parent resource and the sink identifier: "projects/\[PROJECT_ID\]/sinks/\[SINK_ID\]" "organizations/\[ORGANIZATION_ID\]/sinks/\[SINK_ID\]" "billingAccounts/\[BILLING_ACCOUNT_ID\]/sinks/\[SINK_ID\]" "folders/\[FOLDER_ID\]/sinks/\[SINK_ID\]" For example:"projects/my-project/sinks/my-sink" Format for this method (from its `flatPath`): `{v2Id}/{v2Id1}/sinks/{sinksId}`. |
| `customWriterIdentity` | query | string | no | Optional. The service account provided by the caller that will be used to write the log entries. The format must be serviceAccount:some@email. This field can only be specified when you are routing logs to a log bucket that is in a different project than the sink. When not specified, a Logging service account will automatically be generated. |
| `uniqueWriterIdentity` | query | boolean | no | Optional. See sinks.create for a description of this field. When updating a sink, the effect of this field on the value of writer_identity in the updated sink depends on both the old and new values of this field: If the old and new values of this field are both false or both true, then there is no change to the sink's writer_identity. If the old value is false and the new value is true, then writer_identity is changed to a service agent (https://docs.cloud.google.com/iam/docs/service-account-types#service-agents) owned by Cloud Logging. It is an error if the old value is true and the new value is set to false or defaulted to false. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask that specifies the fields in sink that need an update. A sink field will be overwritten if, and only if, it is in the update mask. name and output only fields cannot be updated.An empty updateMask is temporarily treated as using the following mask for backwards compatibility purposes:destination,filter,includeChildrenAt some point in the future, behavior will be removed and specifying an empty updateMask will be an error.For a detailed FieldMask definition, see https://developers.google.com/protocol-buffers/docs/reference/google.protobuf#google.protobuf.FieldMaskFor example: updateMask=filter |

### `logging.getCmekSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource for which to retrieve CMEK settings. "projects/\[PROJECT_ID\]/cmekSettings" "organizations/\[ORGANIZATION_ID\]/cmekSettings" "billingAccounts/\[BILLING_ACCOUNT_ID\]/cmekSettings" "folders/\[FOLDER_ID\]/cmekSettings" For example:"organizations/12345/cmekSettings"Note: CMEK for the Log Router can be configured for Google Cloud projects, folders, organizations, and billing accounts. Once configured for an organization, it applies to all projects and folders in the Google Cloud organization. Format for this method (from its `flatPath`): `{v2Id}/{v2Id1}`. |

## Notes

- Generated from the Discovery document(s) v2 of `logging` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/logging.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v2 (revision 20260911) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/logging.v2.json). Resources on this page: locations, logs, monitoredResourceDescriptors, organizations, projects, sinks, v2.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/logging/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `logging.organizations.locations.logScopes.patch`, `name` in `logging.organizations.locations.savedQueries.patch`, `name` in `logging.projects.locations.logScopes.patch`, `name` in `logging.projects.locations.savedQueries.patch`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Regional endpoints: the Discovery document (`logging` v2, revision 20260911) also lists 50 endpoints of the form `https://logging.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `asia-southeast3`, `australia-southeast1`, `australia-southeast2`, `ca`, `ch`, `eu`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-north3`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `in`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `northamerica-south1`, `sa`, `southamerica-east1`, `southamerica-west1`, `us`, `us-central1`, `us-east1`, `us-east4`, `us-east5`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`. The method URLs above use the global host `https://logging.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://logging.africa-south1.rep.googleapis.com/`) and keep the path.
- Corrected from the official docs (the Discovery text above is verbatim): the `name` descriptions of `getCmekSettings` / `updateCmekSettings` and `getSettings` / `updateSettings` give the value with a trailing `/cmekSettings` or `/settings` (for example `"organizations/12345/cmekSettings"`), but the HTTP paths are `v2/{+name}/cmekSettings` and `v2/{+name}/settings` and the path patterns of `name` end at the parent resource (for example `^organizations/[^/]+$`). Pass the parent resource as `name` (`organizations/12345`); the path appends `/cmekSettings` or `/settings`.
- Source: https://logging.googleapis.com/$discovery/rest?version=v2 (https://developers.google.com/discovery)
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be true when reading across collections. For example, when parent is set to "projects/example/locations/-"." On these routes the example value does not match the method's `flatPath` (the form of `name` in the table), and the Discovery document does not say whether they support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise.

## Related

- [README.md](./README.md)
