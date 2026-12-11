---
source: https://spanner.googleapis.com/$discovery/rest?version=v1
---

# Cloud Spanner API REST API (spanner)

## Signature / Usage

Base URL: `https://spanner.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `spanner.projects.instanceConfigOperations.list`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+parent}/instanceConfigOperations`
- Lists the user-managed instance configuration long-running operations in the given project. An instance configuration operation has a name of the form `projects//instanceConfigs//operations/`. The long-running operation metadata field type `metadata.type_url` describes the type of the metadata. Operations returned include those that have completed/failed/canceled within the last 7 days, and pending operations. Operations returned are ordered by `operation.metadata.value.start_time` in descending order starting from the most recently started operation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `ListInstanceConfigOperationsResponse`

### `spanner.projects.instanceConfigs.create`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+parent}/instanceConfigs`
- Creates an instance configuration and begins preparing it to be used. The returned long-running operation can be used to track the progress of preparing the new instance configuration. The instance configuration name is assigned by the caller. If the named instance configuration already exists, `CreateInstanceConfig` returns `ALREADY_EXISTS`. Immediately after the request returns: \* The instance configuration is readable via the API, with all requested attributes. The instance configuration's reconciling field is set to true. Its state is `CREATING`. While the operation is pending: \* Cancelling the operation renders the instance configuration immediately unreadable via the API. \* Except for deleting the creating resource, all other attempts to modify the instance configuration are rejected. Upon completion of the returned operation: \* Instances can be created using the instance configuration. \* The instance configuration's reconciling field becomes false. Its state becomes `READY`. The returned long-running operation will have a name of the format `/operations/` and can be used to track creation of the instance configuration. The metadata field type is CreateInstanceConfigMetadata. The response field type is InstanceConfig, if successful. Authorization requires `spanner.instanceConfigs.create` permission on the resource parent.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: `CreateInstanceConfigRequest`; Response: `Operation`

### `spanner.projects.instanceConfigs.delete`

- Versions: v1
- `DELETE https://spanner.googleapis.com/v1/{+name}`
- Deletes the instance configuration. Deletion is only allowed when no instances are using the configuration. If any instances are using the configuration, returns `FAILED_PRECONDITION`. Only user-managed configurations can be deleted. Authorization requires `spanner.instanceConfigs.delete` permission on the resource name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `Empty`

### `spanner.projects.instanceConfigs.get`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+name}`
- Gets information about a particular instance configuration.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `InstanceConfig`

### `spanner.projects.instanceConfigs.list`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+parent}/instanceConfigs`
- Lists the supported instance configurations for a given project. Returns both Google-managed configurations and user-managed configurations.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `ListInstanceConfigsResponse`

### `spanner.projects.instanceConfigs.operations.cancel`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `Empty`

### `spanner.projects.instanceConfigs.operations.delete`

- Versions: v1
- `DELETE https://spanner.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `Empty`

### `spanner.projects.instanceConfigs.operations.get`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `Operation`

### `spanner.projects.instanceConfigs.operations.list`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+name}`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `ListOperationsResponse`

### `spanner.projects.instanceConfigs.patch`

- Versions: v1
- `PATCH https://spanner.googleapis.com/v1/{+name}`
- Updates an instance configuration. The returned long-running operation can be used to track the progress of updating the instance. If the named instance configuration does not exist, returns `NOT_FOUND`. Only user-managed configurations can be updated. Immediately after the request returns: \* The instance configuration's reconciling field is set to true. While the operation is pending: \* Cancelling the operation sets its metadata's cancel_time. The operation is guaranteed to succeed at undoing all changes, after which point it terminates with a `CANCELLED` status. \* All other attempts to modify the instance configuration are rejected. \* Reading the instance configuration via the API continues to give the pre-request values. Upon completion of the returned operation: \* Creating instances using the instance configuration uses the new values. \* The new values of the instance configuration are readable via the API. \* The instance configuration's reconciling field becomes false. The returned long-running operation will have a name of the format `/operations/` and can be used to track the instance configuration modification. The metadata field type is UpdateInstanceConfigMetadata. The response field type is InstanceConfig, if successful. Authorization requires `spanner.instanceConfigs.update` permission on the resource name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: `UpdateInstanceConfigRequest`; Response: `Operation`

### `spanner.projects.instanceConfigs.ssdCaches.operations.cancel`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `Empty`

### `spanner.projects.instanceConfigs.ssdCaches.operations.delete`

- Versions: v1
- `DELETE https://spanner.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `Empty`

### `spanner.projects.instanceConfigs.ssdCaches.operations.get`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `Operation`

### `spanner.projects.instanceConfigs.ssdCaches.operations.list`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+name}`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `ListOperationsResponse`

### `spanner.projects.instances.backupOperations.list`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+parent}/backupOperations`
- Lists the backup long-running operations in the given instance. A backup operation has a name of the form `projects//instances//backups//operations/`. The long-running operation metadata field type `metadata.type_url` describes the type of the metadata. Operations returned include those that have completed/failed/canceled within the last 7 days, and pending operations. Operations returned are ordered by `operation.metadata.value.progress.start_time` in descending order starting from the most recently started operation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `ListBackupOperationsResponse`

### `spanner.projects.instances.backups.copy`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+parent}/backups:copy`
- Starts copying a Cloud Spanner Backup. The returned backup long-running operation will have a name of the format `projects//instances//backups//operations/` and can be used to track copying of the backup. The operation is associated with the destination backup. The metadata field type is CopyBackupMetadata. The response field type is Backup, if successful. Cancelling the returned operation will stop the copying and delete the destination backup. Concurrent CopyBackup requests can run on the same source backup.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: `CopyBackupRequest`; Response: `Operation`

### `spanner.projects.instances.backups.create`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+parent}/backups`
- Starts creating a new Cloud Spanner Backup. The returned backup long-running operation will have a name of the format `projects//instances//backups//operations/` and can be used to track creation of the backup. The metadata field type is CreateBackupMetadata. The response field type is Backup, if successful. Cancelling the returned operation will stop the creation and delete the backup. There can be only one pending backup creation per database. Backup creation of different databases can run concurrently.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: `Backup`; Response: `Operation`

### `spanner.projects.instances.backups.delete`

- Versions: v1
- `DELETE https://spanner.googleapis.com/v1/{+name}`
- Deletes a pending or completed Backup.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `Empty`

### `spanner.projects.instances.backups.get`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+name}`
- Gets metadata on a pending or completed Backup.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `Backup`

### `spanner.projects.instances.backups.getIamPolicy`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a database or backup resource. Returns an empty policy if a database or backup exists but does not have a policy set. Authorization requires `spanner.databases.getIamPolicy` permission on resource. For backups, authorization requires `spanner.backups.getIamPolicy` permission on resource. For backup schedules, authorization requires `spanner.backupSchedules.getIamPolicy` permission on resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: `GetIamPolicyRequest`; Response: `Policy`

### `spanner.projects.instances.backups.list`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+parent}/backups`
- Lists completed and pending backups. Backups returned are ordered by `create_time` in descending order, starting from the most recent `create_time`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `ListBackupsResponse`

### `spanner.projects.instances.backups.operations.cancel`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `Empty`

### `spanner.projects.instances.backups.operations.delete`

- Versions: v1
- `DELETE https://spanner.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `Empty`

### `spanner.projects.instances.backups.operations.get`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `Operation`

### `spanner.projects.instances.backups.operations.list`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+name}`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `ListOperationsResponse`

### `spanner.projects.instances.backups.patch`

- Versions: v1
- `PATCH https://spanner.googleapis.com/v1/{+name}`
- Updates a pending or completed Backup.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: `Backup`; Response: `Backup`

### `spanner.projects.instances.backups.setIamPolicy`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on a database or backup resource. Replaces any existing policy. Authorization requires `spanner.databases.setIamPolicy` permission on resource. For backups, authorization requires `spanner.backups.setIamPolicy` permission on resource. For backup schedules, authorization requires `spanner.backupSchedules.setIamPolicy` permission on resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `spanner.projects.instances.backups.testIamPermissions`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that the caller has on the specified database or backup resource. Attempting this RPC on a non-existent Cloud Spanner database will result in a NOT_FOUND error if the user has `spanner.databases.list` permission on the containing Cloud Spanner instance. Otherwise returns an empty set of permissions. Calling this method on a backup that does not exist will result in a NOT_FOUND error if the user has `spanner.backups.list` permission on the containing instance. Calling this method on a backup schedule that does not exist will result in a NOT_FOUND error if the user has `spanner.backupSchedules.list` permission on the containing database.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `spanner.projects.instances.create`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+parent}/instances`
- Creates an instance and begins preparing it to begin serving. The returned long-running operation can be used to track the progress of preparing the new instance. The instance name is assigned by the caller. If the named instance already exists, `CreateInstance` returns `ALREADY_EXISTS`. Immediately upon completion of this request: \* The instance is readable via the API, with all requested attributes but no allocated resources. Its state is `CREATING`. Until completion of the returned operation: \* Cancelling the operation renders the instance immediately unreadable via the API. \* The instance can be deleted. \* All other attempts to modify the instance are rejected. Upon completion of the returned operation: \* Billing for all successfully-allocated resources begins (some types may have lower than the requested levels). \* Databases can be created in the instance. \* The instance's allocated resource levels are readable via the API. \* The instance's state becomes `READY`. The returned long-running operation will have a name of the format `/operations/` and can be used to track creation of the instance. The metadata field type is CreateInstanceMetadata. The response field type is Instance, if successful.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: `CreateInstanceRequest`; Response: `Operation`

### `spanner.projects.instances.databaseOperations.list`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+parent}/databaseOperations`
- Lists database longrunning-operations. A database operation has a name of the form `projects//instances//databases//operations/`. The long-running operation metadata field type `metadata.type_url` describes the type of the metadata. Operations returned include those that have completed/failed/canceled within the last 7 days, and pending operations.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `ListDatabaseOperationsResponse`

### `spanner.projects.instances.databases.addSplitPoints`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+database}:addSplitPoints`
- Adds split points to specified tables and indexes of a database.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: `AddSplitPointsRequest`; Response: `AddSplitPointsResponse`

### `spanner.projects.instances.databases.backupSchedules.create`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+parent}/backupSchedules`
- Creates a new backup schedule.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: `BackupSchedule`; Response: `BackupSchedule`

### `spanner.projects.instances.databases.backupSchedules.delete`

- Versions: v1
- `DELETE https://spanner.googleapis.com/v1/{+name}`
- Deletes a backup schedule.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `Empty`

### `spanner.projects.instances.databases.backupSchedules.get`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+name}`
- Gets backup schedule for the input schedule name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `BackupSchedule`

### `spanner.projects.instances.databases.backupSchedules.getIamPolicy`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a database or backup resource. Returns an empty policy if a database or backup exists but does not have a policy set. Authorization requires `spanner.databases.getIamPolicy` permission on resource. For backups, authorization requires `spanner.backups.getIamPolicy` permission on resource. For backup schedules, authorization requires `spanner.backupSchedules.getIamPolicy` permission on resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: `GetIamPolicyRequest`; Response: `Policy`

### `spanner.projects.instances.databases.backupSchedules.list`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+parent}/backupSchedules`
- Lists all the backup schedules for the database.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `ListBackupSchedulesResponse`

### `spanner.projects.instances.databases.backupSchedules.patch`

- Versions: v1
- `PATCH https://spanner.googleapis.com/v1/{+name}`
- Updates a backup schedule.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: `BackupSchedule`; Response: `BackupSchedule`

### `spanner.projects.instances.databases.backupSchedules.setIamPolicy`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on a database or backup resource. Replaces any existing policy. Authorization requires `spanner.databases.setIamPolicy` permission on resource. For backups, authorization requires `spanner.backups.setIamPolicy` permission on resource. For backup schedules, authorization requires `spanner.backupSchedules.setIamPolicy` permission on resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `spanner.projects.instances.databases.backupSchedules.testIamPermissions`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that the caller has on the specified database or backup resource. Attempting this RPC on a non-existent Cloud Spanner database will result in a NOT_FOUND error if the user has `spanner.databases.list` permission on the containing Cloud Spanner instance. Otherwise returns an empty set of permissions. Calling this method on a backup that does not exist will result in a NOT_FOUND error if the user has `spanner.backups.list` permission on the containing instance. Calling this method on a backup schedule that does not exist will result in a NOT_FOUND error if the user has `spanner.backupSchedules.list` permission on the containing database.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `spanner.projects.instances.databases.changequorum`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+name}:changequorum`
- `ChangeQuorum` is strictly restricted to databases that use dual-region instance configurations. Initiates a background operation to change the quorum of a database from dual-region mode to single-region mode or vice versa. The returned long-running operation has a name of the format `projects//instances//databases//operations/` and can be used to track execution of the `ChangeQuorum`. The metadata field type is ChangeQuorumMetadata. Authorization requires `spanner.databases.changequorum` permission on the resource database.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: `ChangeQuorumRequest`; Response: `Operation`

### `spanner.projects.instances.databases.create`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+parent}/databases`
- Creates a new Spanner database and starts to prepare it for serving. The returned long-running operation will have a name of the format `/operations/` and can be used to track preparation of the database. The metadata field type is CreateDatabaseMetadata. The response field type is Database, if successful.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: `CreateDatabaseRequest`; Response: `Operation`

### `spanner.projects.instances.databases.databaseRoles.list`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+parent}/databaseRoles`
- Lists Cloud Spanner database roles.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `ListDatabaseRolesResponse`

### `spanner.projects.instances.databases.databaseRoles.testIamPermissions`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that the caller has on the specified database or backup resource. Attempting this RPC on a non-existent Cloud Spanner database will result in a NOT_FOUND error if the user has `spanner.databases.list` permission on the containing Cloud Spanner instance. Otherwise returns an empty set of permissions. Calling this method on a backup that does not exist will result in a NOT_FOUND error if the user has `spanner.backups.list` permission on the containing instance. Calling this method on a backup schedule that does not exist will result in a NOT_FOUND error if the user has `spanner.backupSchedules.list` permission on the containing database.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `spanner.projects.instances.databases.dropDatabase`

- Versions: v1
- `DELETE https://spanner.googleapis.com/v1/{+database}`
- Drops (aka deletes) a Cloud Spanner database. Completed backups for the database will be retained according to their `expire_time`. Note: Cloud Spanner might continue to accept requests for a few seconds after the database has been deleted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `Empty`

### `spanner.projects.instances.databases.get`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+name}`
- Gets the state of a Cloud Spanner database.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `Database`

### `spanner.projects.instances.databases.getDdl`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+database}/ddl`
- Returns the schema of a Cloud Spanner database as a list of formatted DDL statements. This method does not show pending schema updates, those may be queried using the Operations API.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `GetDatabaseDdlResponse`

### `spanner.projects.instances.databases.getIamPolicy`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a database or backup resource. Returns an empty policy if a database or backup exists but does not have a policy set. Authorization requires `spanner.databases.getIamPolicy` permission on resource. For backups, authorization requires `spanner.backups.getIamPolicy` permission on resource. For backup schedules, authorization requires `spanner.backupSchedules.getIamPolicy` permission on resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: `GetIamPolicyRequest`; Response: `Policy`

### `spanner.projects.instances.databases.getScans`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+name}/scans`
- Request a specific scan with Database-specific data for Cloud Key Visualizer.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.data`
- Request: —; Response: `Scan`

### `spanner.projects.instances.databases.list`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+parent}/databases`
- Lists Cloud Spanner databases.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `ListDatabasesResponse`

### `spanner.projects.instances.databases.operations.cancel`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `Empty`

### `spanner.projects.instances.databases.operations.delete`

- Versions: v1
- `DELETE https://spanner.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `Empty`

### `spanner.projects.instances.databases.operations.get`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `Operation`

### `spanner.projects.instances.databases.operations.list`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+name}`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `ListOperationsResponse`

### `spanner.projects.instances.databases.patch`

- Versions: v1
- `PATCH https://spanner.googleapis.com/v1/{+name}`
- Updates a Cloud Spanner database. The returned long-running operation can be used to track the progress of updating the database. If the named database does not exist, returns `NOT_FOUND`. While the operation is pending: \* The database's reconciling field is set to true. \* Cancelling the operation is best-effort. If the cancellation succeeds, the operation metadata's cancel_time is set, the updates are reverted, and the operation terminates with a `CANCELLED` status. \* New UpdateDatabase requests will return a `FAILED_PRECONDITION` error until the pending operation is done (returns successfully or with error). \* Reading the database via the API continues to give the pre-request values. Upon completion of the returned operation: \* The new values are in effect and readable via the API. \* The database's reconciling field becomes false. The returned long-running operation will have a name of the format `projects//instances//databases//operations/` and can be used to track the database modification. The metadata field type is UpdateDatabaseMetadata. The response field type is Database, if successful.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: `Database`; Response: `Operation`

### `spanner.projects.instances.databases.restore`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+parent}/databases:restore`
- Create a new database by restoring from a completed backup. The new database must be in the same project and in an instance with the same instance configuration as the instance containing the backup. The returned database long-running operation has a name of the format `projects//instances//databases//operations/`, and can be used to track the progress of the operation, and to cancel it. The metadata field type is RestoreDatabaseMetadata. The response type is Database, if successful. Cancelling the returned operation will stop the restore and delete the database. There can be only one database being restored into an instance at a time. Once the restore operation completes, a new restore operation can be initiated, without waiting for the optimize operation associated with the first restore to complete.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: `RestoreDatabaseRequest`; Response: `Operation`

### `spanner.projects.instances.databases.sessions.adaptMessage`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+name}:adaptMessage`
- Handles a single message from the client and returns the result as a stream. The server will interpret the message frame and respond with message frames to the client.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.data`
- Request: `AdaptMessageRequest`; Response: `AdaptMessageResponse`

### `spanner.projects.instances.databases.sessions.adapter`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+parent}/sessions:adapter`
- Creates a new session to be used for requests made by the adapter. A session identifies a specific incarnation of a database resource and is meant to be reused across many `AdaptMessage` calls.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.data`
- Request: `AdapterSession`; Response: `AdapterSession`

### `spanner.projects.instances.databases.sessions.batchCreate`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+database}/sessions:batchCreate`
- Creates multiple new sessions. This API can be used to initialize a session cache on the clients. See https://goo.gl/TgSFN2 for best practices on session cache management.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.data`
- Request: `BatchCreateSessionsRequest`; Response: `BatchCreateSessionsResponse`

### `spanner.projects.instances.databases.sessions.batchWrite`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+session}:batchWrite`
- Batches the supplied mutation groups in a collection of efficient transactions. All mutations in a group are committed atomically. However, mutations across groups can be committed non-atomically in an unspecified order and thus, they must be independent of each other. Partial failure is possible, that is, some groups might have been committed successfully, while some might have failed. The results of individual batches are streamed into the response as the batches are applied. `BatchWrite` requests are not replay protected, meaning that each mutation group can be applied more than once. Replays of non-idempotent mutations can have undesirable effects. For example, replays of an insert mutation can produce an already exists error or if you use generated or commit timestamp-based keys, it can result in additional rows being added to the mutation's table. We recommend structuring your mutation groups to be idempotent to avoid this issue.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.data`
- Request: `BatchWriteRequest`; Response: `BatchWriteResponse`

### `spanner.projects.instances.databases.sessions.beginTransaction`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+session}:beginTransaction`
- Begins a new transaction. This step can often be skipped: Read, ExecuteSql and Commit can begin a new transaction as a side-effect.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.data`
- Request: `BeginTransactionRequest`; Response: `Transaction`

### `spanner.projects.instances.databases.sessions.commit`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+session}:commit`
- Commits a transaction. The request includes the mutations to be applied to rows in the database. `Commit` might return an `ABORTED` error. This can occur at any time; commonly, the cause is conflicts with concurrent transactions. However, it can also happen for a variety of other reasons. If `Commit` returns `ABORTED`, the caller should retry the transaction from the beginning, reusing the same session. On very rare occasions, `Commit` might return `UNKNOWN`. This can happen, for example, if the client job experiences a 1+ hour networking failure. At that point, Cloud Spanner has lost track of the transaction outcome and we recommend that you perform another read from the database to see the state of things as they are now.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.data`
- Request: `CommitRequest`; Response: `CommitResponse`

### `spanner.projects.instances.databases.sessions.create`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+database}/sessions`
- Creates a new session. A session can be used to perform transactions that read and/or modify data in a Cloud Spanner database. Sessions are meant to be reused for many consecutive transactions. Sessions can only execute one transaction at a time. To execute multiple concurrent read-write/write-only transactions, create multiple sessions. Note that standalone reads and queries use a transaction internally, and count toward the one transaction limit. Active sessions use additional server resources, so it's a good idea to delete idle and unneeded sessions. Aside from explicit deletes, Cloud Spanner can delete sessions when no operations are sent for more than an hour. If a session is deleted, requests to it return `NOT_FOUND`. Idle sessions can be kept alive by sending a trivial SQL query periodically, for example, `"SELECT 1"`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.data`
- Request: `CreateSessionRequest`; Response: `Session`

### `spanner.projects.instances.databases.sessions.delete`

- Versions: v1
- `DELETE https://spanner.googleapis.com/v1/{+name}`
- Ends a session, releasing server resources associated with it. This asynchronously triggers the cancellation of any operations that are running with this session.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.data`
- Request: —; Response: `Empty`

### `spanner.projects.instances.databases.sessions.executeBatchDml`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+session}:executeBatchDml`
- Executes a batch of SQL DML statements. This method allows many statements to be run with lower latency than submitting them sequentially with ExecuteSql. Statements are executed in sequential order. A request can succeed even if a statement fails. The ExecuteBatchDmlResponse.status field in the response provides information about the statement that failed. Clients must inspect this field to determine whether an error occurred. Execution stops after the first failed statement; the remaining statements are not executed.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.data`
- Request: `ExecuteBatchDmlRequest`; Response: `ExecuteBatchDmlResponse`

### `spanner.projects.instances.databases.sessions.executeSql`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+session}:executeSql`
- Executes an SQL statement, returning all results in a single reply. This method can't be used to return a result set larger than 10 MiB; if the query yields more data than that, the query fails with a `FAILED_PRECONDITION` error. Operations inside read-write transactions might return `ABORTED`. If this occurs, the application should restart the transaction from the beginning. See Transaction for more details. Larger result sets can be fetched in streaming fashion by calling ExecuteStreamingSql instead. The query string can be SQL or Graph Query Language (GQL) (https://cloud.google.com/spanner/docs/reference/standard-sql/graph-intro).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.data`
- Request: `ExecuteSqlRequest`; Response: `ResultSet`

### `spanner.projects.instances.databases.sessions.executeStreamingSql`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+session}:executeStreamingSql`
- Like ExecuteSql, except returns the result set as a stream. Unlike ExecuteSql, there is no limit on the size of the returned result set. However, no individual row in the result set can exceed 100 MiB, and no column value can exceed 10 MiB. The query string can be SQL or Graph Query Language (GQL) (https://cloud.google.com/spanner/docs/reference/standard-sql/graph-intro).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.data`
- Request: `ExecuteSqlRequest`; Response: `PartialResultSet`

### `spanner.projects.instances.databases.sessions.get`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+name}`
- Gets a session. Returns `NOT_FOUND` if the session doesn't exist. This is mainly useful for determining whether a session is still alive.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.data`
- Request: —; Response: `Session`

### `spanner.projects.instances.databases.sessions.list`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+database}/sessions`
- Lists all sessions in a given database.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.data`
- Request: —; Response: `ListSessionsResponse`

### `spanner.projects.instances.databases.sessions.partitionQuery`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+session}:partitionQuery`
- Creates a set of partition tokens that can be used to execute a query operation in parallel. Each of the returned partition tokens can be used by ExecuteStreamingSql to specify a subset of the query result to read. The same session and read-only transaction must be used by the `PartitionQueryRequest` used to create the partition tokens and the `ExecuteSqlRequests` that use the partition tokens. Partition tokens become invalid when the session used to create them is deleted, is idle for too long, begins a new transaction, or becomes too old. When any of these happen, it isn't possible to resume the query, and the whole operation must be restarted from the beginning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.data`
- Request: `PartitionQueryRequest`; Response: `PartitionResponse`

### `spanner.projects.instances.databases.sessions.partitionRead`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+session}:partitionRead`
- Creates a set of partition tokens that can be used to execute a read operation in parallel. Each of the returned partition tokens can be used by StreamingRead to specify a subset of the read result to read. The same session and read-only transaction must be used by the `PartitionReadRequest` used to create the partition tokens and the `ReadRequests` that use the partition tokens. There are no ordering guarantees on rows returned among the returned partition tokens, or even within each individual `StreamingRead` call issued with a `partition_token`. Partition tokens become invalid when the session used to create them is deleted, is idle for too long, begins a new transaction, or becomes too old. When any of these happen, it isn't possible to resume the read, and the whole operation must be restarted from the beginning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.data`
- Request: `PartitionReadRequest`; Response: `PartitionResponse`

### `spanner.projects.instances.databases.sessions.read`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+session}:read`
- Reads rows from the database using key lookups and scans, as a simple key/value style alternative to ExecuteSql. This method can't be used to return a result set larger than 10 MiB; if the read matches more data than that, the read fails with a `FAILED_PRECONDITION` error. Reads inside read-write transactions might return `ABORTED`. If this occurs, the application should restart the transaction from the beginning. See Transaction for more details. Larger result sets can be yielded in streaming fashion by calling StreamingRead instead.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.data`
- Request: `ReadRequest`; Response: `ResultSet`

### `spanner.projects.instances.databases.sessions.rollback`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+session}:rollback`
- Rolls back a transaction, releasing any locks it holds. It's a good idea to call this for any transaction that includes one or more Read or ExecuteSql requests and ultimately decides not to commit. `Rollback` returns `OK` if it successfully aborts the transaction, the transaction was already aborted, or the transaction isn't found. `Rollback` never returns `ABORTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.data`
- Request: `RollbackRequest`; Response: `Empty`

### `spanner.projects.instances.databases.sessions.streamingRead`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+session}:streamingRead`
- Like Read, except returns the result set as a stream. Unlike Read, there is no limit on the size of the returned result set. However, no individual row in the result set can exceed 100 MiB, and no column value can exceed 10 MiB.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.data`
- Request: `ReadRequest`; Response: `PartialResultSet`

### `spanner.projects.instances.databases.setIamPolicy`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on a database or backup resource. Replaces any existing policy. Authorization requires `spanner.databases.setIamPolicy` permission on resource. For backups, authorization requires `spanner.backups.setIamPolicy` permission on resource. For backup schedules, authorization requires `spanner.backupSchedules.setIamPolicy` permission on resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `spanner.projects.instances.databases.testIamPermissions`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that the caller has on the specified database or backup resource. Attempting this RPC on a non-existent Cloud Spanner database will result in a NOT_FOUND error if the user has `spanner.databases.list` permission on the containing Cloud Spanner instance. Otherwise returns an empty set of permissions. Calling this method on a backup that does not exist will result in a NOT_FOUND error if the user has `spanner.backups.list` permission on the containing instance. Calling this method on a backup schedule that does not exist will result in a NOT_FOUND error if the user has `spanner.backupSchedules.list` permission on the containing database.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `spanner.projects.instances.databases.updateDdl`

- Versions: v1
- `PATCH https://spanner.googleapis.com/v1/{+database}/ddl`
- Updates the schema of a Cloud Spanner database by creating/altering/dropping tables, columns, indexes, etc. The returned long-running operation will have a name of the format `/operations/` and can be used to track execution of the schema changes. The metadata field type is UpdateDatabaseDdlMetadata. The operation has no response.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: `UpdateDatabaseDdlRequest`; Response: `Operation`

### `spanner.projects.instances.delete`

- Versions: v1
- `DELETE https://spanner.googleapis.com/v1/{+name}`
- Deletes an instance. Immediately upon completion of the request: \* Billing ceases for all of the instance's reserved resources. Soon afterward: \* The instance and \*all of its databases\* immediately and irrevocably disappear from the API. All data in the databases is permanently deleted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `Empty`

### `spanner.projects.instances.get`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+name}`
- Gets information about a particular instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `Instance`

### `spanner.projects.instances.getIamPolicy`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for an instance resource. Returns an empty policy if an instance exists but does not have a policy set. Authorization requires `spanner.instances.getIamPolicy` on resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: `GetIamPolicyRequest`; Response: `Policy`

### `spanner.projects.instances.instancePartitionOperations.list`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+parent}/instancePartitionOperations`
- Lists instance partition long-running operations in the given instance. An instance partition operation has a name of the form `projects//instances//instancePartitions//operations/`. The long-running operation metadata field type `metadata.type_url` describes the type of the metadata. Operations returned include those that have completed/failed/canceled within the last 7 days, and pending operations. Operations returned are ordered by `operation.metadata.value.start_time` in descending order starting from the most recently started operation. Authorization requires `spanner.instancePartitionOperations.list` permission on the resource parent.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `ListInstancePartitionOperationsResponse`

### `spanner.projects.instances.instancePartitions.create`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+parent}/instancePartitions`
- Creates an instance partition and begins preparing it to be used. The returned long-running operation can be used to track the progress of preparing the new instance partition. The instance partition name is assigned by the caller. If the named instance partition already exists, `CreateInstancePartition` returns `ALREADY_EXISTS`. Immediately upon completion of this request: \* The instance partition is readable via the API, with all requested attributes but no allocated resources. Its state is `CREATING`. Until completion of the returned operation: \* Cancelling the operation renders the instance partition immediately unreadable via the API. \* The instance partition can be deleted. \* All other attempts to modify the instance partition are rejected. Upon completion of the returned operation: \* Billing for all successfully-allocated resources begins (some types may have lower than the requested levels). \* Databases can start using this instance partition. \* The instance partition's allocated resource levels are readable via the API. \* The instance partition's state becomes `READY`. The returned long-running operation will have a name of the format `/operations/` and can be used to track creation of the instance partition. The metadata field type is CreateInstancePartitionMetadata. The response field type is InstancePartition, if successful.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: `CreateInstancePartitionRequest`; Response: `Operation`

### `spanner.projects.instances.instancePartitions.delete`

- Versions: v1
- `DELETE https://spanner.googleapis.com/v1/{+name}`
- Deletes an existing instance partition. Requires that the instance partition is not used by any database or backup and is not the default instance partition of an instance. Authorization requires `spanner.instancePartitions.delete` permission on the resource name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `Empty`

### `spanner.projects.instances.instancePartitions.get`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+name}`
- Gets information about a particular instance partition.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `InstancePartition`

### `spanner.projects.instances.instancePartitions.list`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+parent}/instancePartitions`
- Lists all instance partitions for the given instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `ListInstancePartitionsResponse`

### `spanner.projects.instances.instancePartitions.operations.cancel`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `Empty`

### `spanner.projects.instances.instancePartitions.operations.delete`

- Versions: v1
- `DELETE https://spanner.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `Empty`

### `spanner.projects.instances.instancePartitions.operations.get`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `Operation`

### `spanner.projects.instances.instancePartitions.operations.list`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+name}`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `ListOperationsResponse`

### `spanner.projects.instances.instancePartitions.patch`

- Versions: v1
- `PATCH https://spanner.googleapis.com/v1/{+name}`
- Updates an instance partition, and begins allocating or releasing resources as requested. The returned long-running operation can be used to track the progress of updating the instance partition. If the named instance partition does not exist, returns `NOT_FOUND`. Immediately upon completion of this request: \* For resource types for which a decrease in the instance partition's allocation has been requested, billing is based on the newly-requested level. Until completion of the returned operation: \* Cancelling the operation sets its metadata's cancel_time, and begins restoring resources to their pre-request values. The operation is guaranteed to succeed at undoing all resource changes, after which point it terminates with a `CANCELLED` status. \* All other attempts to modify the instance partition are rejected. \* Reading the instance partition via the API continues to give the pre-request resource levels. Upon completion of the returned operation: \* Billing begins for all successfully-allocated resources (some types may have lower than the requested levels). \* All newly-reserved resources are available for serving the instance partition's tables. \* The instance partition's new resource levels are readable via the API. The returned long-running operation will have a name of the format `/operations/` and can be used to track the instance partition modification. The metadata field type is UpdateInstancePartitionMetadata. The response field type is InstancePartition, if successful. Authorization requires `spanner.instancePartitions.update` permission on the resource name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: `UpdateInstancePartitionRequest`; Response: `Operation`

### `spanner.projects.instances.list`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+parent}/instances`
- Lists all instances in the given project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `ListInstancesResponse`

### `spanner.projects.instances.move`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+name}:move`
- Moves an instance to the target instance configuration. You can use the returned long-running operation to track the progress of moving the instance. `MoveInstance` returns `FAILED_PRECONDITION` if the instance meets any of the following criteria: \* Is undergoing a move to a different instance configuration \* Has backups \* Has an ongoing update \* Contains any CMEK-enabled databases \* Is a free trial instance While the operation is pending: \* All other attempts to modify the instance, including changes to its compute capacity, are rejected. \* The following database and backup admin operations are rejected: \* `DatabaseAdmin.CreateDatabase` \* `DatabaseAdmin.UpdateDatabaseDdl` (disabled if default_leader is specified in the request.) \* `DatabaseAdmin.RestoreDatabase` \* `DatabaseAdmin.CreateBackup` \* `DatabaseAdmin.CopyBackup` \* Both the source and target instance configurations are subject to hourly compute and storage charges. \* The instance might experience higher read-write latencies and a higher transaction abort rate. However, moving an instance doesn't cause any downtime. The returned long-running operation has a name of the format `/operations/` and can be used to track the move instance operation. The metadata field type is MoveInstanceMetadata. The response field type is Instance, if successful. Cancelling the operation sets its metadata's cancel_time. Cancellation is not immediate because it involves moving any data previously moved to the target instance configuration back to the original instance configuration. You can use this operation to track the progress of the cancellation. Upon successful completion of the cancellation, the operation terminates with `CANCELLED` status. If not cancelled, upon completion of the returned operation: \* The instance successfully moves to the target instance configuration. \* You are billed for compute and storage in target instance configuration. Authorization requires the `spanner.instances.update` permission on the resource instance. For more details, see Move an instance (https://cloud.google.com/spanner/docs/move-instance).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: `MoveInstanceRequest`; Response: `Operation`

### `spanner.projects.instances.operations.cancel`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `Empty`

### `spanner.projects.instances.operations.delete`

- Versions: v1
- `DELETE https://spanner.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `Empty`

### `spanner.projects.instances.operations.get`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `Operation`

### `spanner.projects.instances.operations.list`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+name}`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: —; Response: `ListOperationsResponse`

### `spanner.projects.instances.patch`

- Versions: v1
- `PATCH https://spanner.googleapis.com/v1/{+name}`
- Updates an instance, and begins allocating or releasing resources as requested. The returned long-running operation can be used to track the progress of updating the instance. If the named instance does not exist, returns `NOT_FOUND`. Immediately upon completion of this request: \* For resource types for which a decrease in the instance's allocation has been requested, billing is based on the newly-requested level. Until completion of the returned operation: \* Cancelling the operation sets its metadata's cancel_time, and begins restoring resources to their pre-request values. The operation is guaranteed to succeed at undoing all resource changes, after which point it terminates with a `CANCELLED` status. \* All other attempts to modify the instance are rejected. \* Reading the instance via the API continues to give the pre-request resource levels. Upon completion of the returned operation: \* Billing begins for all successfully-allocated resources (some types may have lower than the requested levels). \* All newly-reserved resources are available for serving the instance's tables. \* The instance's new resource levels are readable via the API. The returned long-running operation will have a name of the format `/operations/` and can be used to track the instance modification. The metadata field type is UpdateInstanceMetadata. The response field type is Instance, if successful. Authorization requires `spanner.instances.update` permission on the resource name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: `UpdateInstanceRequest`; Response: `Operation`

### `spanner.projects.instances.setIamPolicy`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on an instance resource. Replaces any existing policy. Authorization requires `spanner.instances.setIamPolicy` on resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `spanner.projects.instances.testIamPermissions`

- Versions: v1
- `POST https://spanner.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that the caller has on the specified instance resource. Attempting this RPC on a non-existent Cloud Spanner instance resource will result in a NOT_FOUND error if the user has `spanner.instances.list` permission on the containing Google Cloud Project. Otherwise returns an empty set of permissions.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.admin`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `spanner.scans.list`

- Versions: v1
- `GET https://spanner.googleapis.com/v1/{+parent}`
- Return available scans given a Database-specific resource name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/spanner.data`
- Request: —; Response: `ListScansResponse`

### Example request

Generated from the Discovery entry of `spanner.projects.instanceConfigOperations.list` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/instanceConfigOperations HTTP/1.1
Host: spanner.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `spanner.projects.instanceConfigOperations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project of the instance configuration operations. Values are of the form `projects/`. |
| `filter` | query | string | no | An expression that filters the list of returned operations. A filter expression consists of a field name, a comparison operator, and a value for filtering. The value must be a string, a number, or a boolean. The comparison operator must be one of: `<`, `>`, `<=`, `>=`, `!=`, `=`, or `:`. Colon `:` is the contains operator. Filter rules are not case sensitive. The following fields in the Operation are eligible for filtering: \* `name` - The name of the long-running operation \* `done` - False if the operation is in progress, else true. \* `metadata.@type` - the type of metadata. For example, the type string for CreateInstanceConfigMetadata is `type.googleapis.com/google.spanner.admin.instance.v1.CreateInstanceConfigMetadata`. \* `metadata.` - any field in metadata.value. `metadata.@type` must be specified first, if filtering on metadata fields. \* `error` - Error associated with the long-running operation. \* `response.@type` - the type of response. \* `response.` - any field in response.value. You can combine multiple expressions by enclosing each expression in parentheses. By default, expressions are combined with AND logic. However, you can specify AND, OR, and NOT logic explicitly. Here are a few examples: \* `done:true` - The operation is complete. \* `(metadata.@type=` \ `type.googleapis.com/google.spanner.admin.instance.v1.CreateInstanceConfigMetadata) AND` \ `(metadata.instance_config.name:custom-config) AND` \ `(metadata.progress.start_time < \"2021-03-28T14:50:00Z\") AND` \ `(error:*)` - Return operations where: \* The operation's metadata type is CreateInstanceConfigMetadata. \* The instance configuration name contains "custom-config". \* The operation started before 2021-03-28T14:50:00Z. \* The operation resulted in an error. |
| `pageSize` | query | integer (int32) | no | Number of operations to be returned in the response. If 0 or less, defaults to the server's maximum allowed page size. |
| `pageToken` | query | string | no | If non-empty, `page_token` should contain a next_page_token from a previous ListInstanceConfigOperationsResponse to the same `parent` and with the same `filter`. In the REST JSON response the field is `nextPageToken` (`ListInstanceConfigOperationsResponse`); pass its value as `pageToken`. |

### `spanner.projects.instanceConfigs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the project in which to create the instance configuration. Values are of the form `projects/`. |

### `spanner.projects.instanceConfigs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the instance configuration to be deleted. Values are of the form `projects//instanceConfigs/` Format for this method (from its `flatPath`): `projects/{projectsId}/instanceConfigs/{instanceConfigsId}`. |
| `etag` | query | string | no | Used for optimistic concurrency control as a way to help prevent simultaneous deletes of an instance configuration from overwriting each other. If not empty, the API only deletes the instance configuration when the etag provided matches the current status of the requested instance configuration. Otherwise, deletes the instance configuration without checking the current status of the requested instance configuration. |
| `validateOnly` | query | boolean | no | An option to validate, but not actually execute, a request, and provide the same response. |

### `spanner.projects.instanceConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the requested instance configuration. Values are of the form `projects//instanceConfigs/`. Format for this method (from its `flatPath`): `projects/{projectsId}/instanceConfigs/{instanceConfigsId}`. |

### `spanner.projects.instanceConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the project for which a list of supported instance configurations is requested. Values are of the form `projects/`. |
| `pageSize` | query | integer (int32) | no | Number of instance configurations to be returned in the response. If 0 or less, defaults to the server's maximum allowed page size. |
| `pageToken` | query | string | no | If non-empty, `page_token` should contain a next_page_token from a previous ListInstanceConfigsResponse. In the REST JSON response the field is `nextPageToken` (`ListInstanceConfigsResponse`); pass its value as `pageToken`. |

### `spanner.projects.instanceConfigs.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/instanceConfigs/{instanceConfigsId}/operations/{operationsId}`. |

### `spanner.projects.instanceConfigs.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/instanceConfigs/{instanceConfigsId}/operations/{operationsId}`. |

### `spanner.projects.instanceConfigs.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/instanceConfigs/{instanceConfigsId}/operations/{operationsId}`. |

### `spanner.projects.instanceConfigs.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/instanceConfigs/{instanceConfigsId}/operations`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `spanner.projects.instanceConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | A unique identifier for the instance configuration. Values are of the form `projects//instanceConfigs/a-z*`. User instance configuration must start with `custom-`. Format for this method (from its `flatPath`): `projects/{projectsId}/instanceConfigs/{instanceConfigsId}`. |

### `spanner.projects.instanceConfigs.ssdCaches.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/instanceConfigs/{instanceConfigsId}/ssdCaches/{ssdCachesId}/operations/{operationsId}`. |

### `spanner.projects.instanceConfigs.ssdCaches.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/instanceConfigs/{instanceConfigsId}/ssdCaches/{ssdCachesId}/operations/{operationsId}`. |

### `spanner.projects.instanceConfigs.ssdCaches.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/instanceConfigs/{instanceConfigsId}/ssdCaches/{ssdCachesId}/operations/{operationsId}`. |

### `spanner.projects.instanceConfigs.ssdCaches.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/instanceConfigs/{instanceConfigsId}/ssdCaches/{ssdCachesId}/operations`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `spanner.projects.instances.backupOperations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The instance of the backup operations. Values are of the form `projects/{project}/instances/{instance}`. |
| `filter` | query | string | no | An expression that filters the list of returned backup operations. A filter expression consists of a field name, a comparison operator, and a value for filtering. The value must be a string, a number, or a boolean. The comparison operator must be one of: `<`, `>`, `<=`, `>=`, `!=`, `=`, or `:`. Colon `:` is the contains operator. Filter rules are not case sensitive. The following fields in the operation are eligible for filtering: \* `name` - The name of the long-running operation \* `done` - False if the operation is in progress, else true. \* `metadata.@type` - the type of metadata. For example, the type string for CreateBackupMetadata is `type.googleapis.com/google.spanner.admin.database.v1.CreateBackupMetadata`. \* `metadata.` - any field in metadata.value. `metadata.@type` must be specified first if filtering on metadata fields. \* `error` - Error associated with the long-running operation. \* `response.@type` - the type of response. \* `response.` - any field in response.value. You can combine multiple expressions by enclosing each expression in parentheses. By default, expressions are combined with AND logic, but you can specify AND, OR, and NOT logic explicitly. Here are a few examples: \* `done:true` - The operation is complete. \* `(metadata.@type=type.googleapis.com/google.spanner.admin.database.v1.CreateBackupMetadata) AND` \ `metadata.database:prod` - Returns operations where: \* The operation's metadata type is CreateBackupMetadata. \* The source database name of backup contains the string "prod". \* `(metadata.@type=type.googleapis.com/google.spanner.admin.database.v1.CreateBackupMetadata) AND` \ `(metadata.name:howl) AND` \ `(metadata.progress.start_time < \"2018-03-28T14:50:00Z\") AND` \ `(error:*)` - Returns operations where: \* The operation's metadata type is CreateBackupMetadata. \* The backup name contains the string "howl". \* The operation started before 2018-03-28T14:50:00Z. \* The operation resulted in an error. \* `(metadata.@type=type.googleapis.com/google.spanner.admin.database.v1.CopyBackupMetadata) AND` \ `(metadata.source_backup:test) AND` \ `(metadata.progress.start_time < \"2022-01-18T14:50:00Z\") AND` \ `(error:*)` - Returns operations where: \* The operation's metadata type is CopyBackupMetadata. \* The source backup name contains the string "test". \* The operation started before 2022-01-18T14:50:00Z. \* The operation resulted in an error. \* `((metadata.@type=type.googleapis.com/google.spanner.admin.database.v1.CreateBackupMetadata) AND` \ `(metadata.database:test_db)) OR` \ `((metadata.@type=type.googleapis.com/google.spanner.admin.database.v1.CopyBackupMetadata) AND` \ `(metadata.source_backup:test_bkp)) AND` \ `(error:*)` - Returns operations where: \* The operation's metadata matches either of criteria: \* The operation's metadata type is CreateBackupMetadata AND the source database name of the backup contains the string "test_db" \* The operation's metadata type is CopyBackupMetadata AND the source backup name contains the string "test_bkp" \* The operation resulted in an error. |
| `pageSize` | query | integer (int32) | no | Number of operations to be returned in the response. If 0 or less, defaults to the server's maximum allowed page size. |
| `pageToken` | query | string | no | If non-empty, `page_token` should contain a next_page_token from a previous ListBackupOperationsResponse to the same `parent` and with the same `filter`. In the REST JSON response the field is `nextPageToken` (`ListBackupOperationsResponse`); pass its value as `pageToken`. |

### `spanner.projects.instances.backups.copy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the destination instance that will contain the backup copy. Values are of the form: `projects/{project}/instances/{instance}`. |

### `spanner.projects.instances.backups.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the instance in which the backup is created. This must be the same instance that contains the database the backup is created from. The backup will be stored in the locations specified in the instance configuration of this instance. Values are of the form `projects/{project}/instances/{instance}`. |
| `backupId` | query | string | yes | Required. The id of the backup to be created. The `backup_id` appended to `parent` forms the full backup name of the form `projects/{project}/instances/{instance}/backups/{backup_id}`. |
| `encryptionConfig.encryptionType` | query | string enum | conditional | Required. The encryption type of the backup. Values: `ENCRYPTION_TYPE_UNSPECIFIED`, `USE_DATABASE_ENCRYPTION`, `GOOGLE_DEFAULT_ENCRYPTION`, `CUSTOMER_MANAGED_ENCRYPTION`. |
| `encryptionConfig.kmsKeyName` | query | string | no | Optional. This field is maintained for backwards compatibility. For new callers, we recommend using `kms_key_names` to specify the KMS key. Only use `kms_key_name` if the location of the KMS key matches the database instance's configuration (location) exactly. For example, if the KMS location is in `us-central1` or `nam3`, then the database instance must also be in `us-central1` or `nam3`. The Cloud KMS key that is used to encrypt and decrypt the restored database. Set this field only when encryption_type is `CUSTOMER_MANAGED_ENCRYPTION`. Values are of the form `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{kms_key_name}`. |
| `encryptionConfig.kmsKeyNames` | query | repeated string | no | Optional. Specifies the KMS configuration for the one or more keys used to protect the backup. Values are of the form `projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{kms_key_name}`. The keys referenced by `kms_key_names` must fully cover all regions of the backup's instance configuration. Some examples: \* For regional (single-region) instance configurations, specify a regional location KMS key. \* For multi-region instance configurations of type `GOOGLE_MANAGED`, either specify a multi-region location KMS key or multiple regional location KMS keys that cover all regions in the instance configuration. \* For an instance configuration of type `USER_MANAGED`, specify only regional location KMS keys to cover each region in the instance configuration. Multi-region location KMS keys aren't supported for `USER_MANAGED` type instance configurations. |

### `spanner.projects.instances.backups.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the backup to delete. Values are of the form `projects/{project}/instances/{instance}/backups/{backup}`. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/backups/{backupsId}`. |

### `spanner.projects.instances.backups.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the backup. Values are of the form `projects/{project}/instances/{instance}/backups/{backup}`. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/backups/{backupsId}`. |

### `spanner.projects.instances.backups.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The Cloud Spanner resource for which the policy is being retrieved. The format is `projects//instances/` for instance resources and `projects//instances//databases/` for database resources. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/backups/{backupsId}`. In the text, `projects//instances//databases/` (route of `spanner.projects.instances.databases.getIamPolicy`) names another route, not this method (see Notes). |

### `spanner.projects.instances.backups.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The instance to list backups from. Values are of the form `projects/{project}/instances/{instance}`. |
| `filter` | query | string | no | An expression that filters the list of returned backups. A filter expression consists of a field name, a comparison operator, and a value for filtering. The value must be a string, a number, or a boolean. The comparison operator must be one of: `<`, `>`, `<=`, `>=`, `!=`, `=`, or `:`. Colon `:` is the contains operator. Filter rules are not case sensitive. The following fields in the Backup are eligible for filtering: \* `name` \* `database` \* `state` \* `create_time` (and values are of the format YYYY-MM-DDTHH:MM:SSZ) \* `expire_time` (and values are of the format YYYY-MM-DDTHH:MM:SSZ) \* `version_time` (and values are of the format YYYY-MM-DDTHH:MM:SSZ) \* `size_bytes` \* `backup_schedules` You can combine multiple expressions by enclosing each expression in parentheses. By default, expressions are combined with AND logic, but you can specify AND, OR, and NOT logic explicitly. Here are a few examples: \* `name:Howl` - The backup's name contains the string "howl". \* `database:prod` - The database's name contains the string "prod". \* `state:CREATING` - The backup is pending creation. \* `state:READY` - The backup is fully created and ready for use. \* `(name:howl) AND (create_time < \"2018-03-28T14:50:00Z\")` - The backup name contains the string "howl" and `create_time` of the backup is before 2018-03-28T14:50:00Z. \* `expire_time < \"2018-03-28T14:50:00Z\"` - The backup `expire_time` is before 2018-03-28T14:50:00Z. \* `size_bytes > 10000000000` - The backup's size is greater than 10GB \* `backup_schedules:daily` - The backup is created from a schedule with "daily" in its name. |
| `pageSize` | query | integer (int32) | no | Number of backups to be returned in the response. If 0 or less, defaults to the server's maximum allowed page size. |
| `pageToken` | query | string | no | If non-empty, `page_token` should contain a next_page_token from a previous ListBackupsResponse to the same `parent` and with the same `filter`. In the REST JSON response the field is `nextPageToken` (`ListBackupsResponse`); pass its value as `pageToken`. |

### `spanner.projects.instances.backups.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/backups/{backupsId}/operations/{operationsId}`. |

### `spanner.projects.instances.backups.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/backups/{backupsId}/operations/{operationsId}`. |

### `spanner.projects.instances.backups.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/backups/{backupsId}/operations/{operationsId}`. |

### `spanner.projects.instances.backups.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/backups/{backupsId}/operations`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `spanner.projects.instances.backups.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Output only for the CreateBackup operation. Required for the UpdateBackup operation. A globally unique identifier for the backup which cannot be changed. Values are of the form `projects/{project}/instances/{instance}/backups/a-z*[a-z0-9]` The final segment of the name must be between 2 and 60 characters in length. The backup is stored in the location(s) specified in the instance configuration of the instance containing the backup, identified by the prefix of the backup name of the form `projects/{project}/instances/{instance}`. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/backups/{backupsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. A mask specifying which fields (for example, `expire_time`) in the backup resource should be updated. This mask is relative to the backup resource, not to the request message. The field mask must always be specified; this prevents any future fields from being erased accidentally by clients that do not know about them. In the REST URL, send each path in lowerCamelCase: `expireTime` (see Notes). |

### `spanner.projects.instances.backups.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The Cloud Spanner resource for which the policy is being set. The format is `projects//instances/` for instance resources and `projects//instances//databases/` for databases resources. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/backups/{backupsId}`. In the text, `projects//instances//databases/` (route of `spanner.projects.instances.databases.setIamPolicy`) names another route, not this method (see Notes). |

### `spanner.projects.instances.backups.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The Cloud Spanner resource for which permissions are being tested. The format is `projects//instances/` for instance resources and `projects//instances//databases/` for database resources. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/backups/{backupsId}`. In the text, `projects//instances//databases/` (route of `spanner.projects.instances.databases.testIamPermissions`) names another route, not this method (see Notes). |

### `spanner.projects.instances.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the project in which to create the instance. Values are of the form `projects/`. |

### `spanner.projects.instances.databaseOperations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The instance of the database operations. Values are of the form `projects//instances/`. |
| `filter` | query | string | no | An expression that filters the list of returned operations. A filter expression consists of a field name, a comparison operator, and a value for filtering. The value must be a string, a number, or a boolean. The comparison operator must be one of: `<`, `>`, `<=`, `>=`, `!=`, `=`, or `:`. Colon `:` is the contains operator. Filter rules are not case sensitive. The following fields in the operation are eligible for filtering: \* `name` - The name of the long-running operation \* `done` - False if the operation is in progress, else true. \* `metadata.@type` - the type of metadata. For example, the type string for RestoreDatabaseMetadata is `type.googleapis.com/google.spanner.admin.database.v1.RestoreDatabaseMetadata`. \* `metadata.` - any field in metadata.value. `metadata.@type` must be specified first, if filtering on metadata fields. \* `error` - Error associated with the long-running operation. \* `response.@type` - the type of response. \* `response.` - any field in response.value. You can combine multiple expressions by enclosing each expression in parentheses. By default, expressions are combined with AND logic. However, you can specify AND, OR, and NOT logic explicitly. Here are a few examples: \* `done:true` - The operation is complete. \* `(metadata.@type=type.googleapis.com/google.spanner.admin.database.v1.RestoreDatabaseMetadata) AND` \ `(metadata.source_type:BACKUP) AND` \ `(metadata.backup_info.backup:backup_howl) AND` \ `(metadata.name:restored_howl) AND` \ `(metadata.progress.start_time < \"2018-03-28T14:50:00Z\") AND` \ `(error:*)` - Return operations where: \* The operation's metadata type is RestoreDatabaseMetadata. \* The database is restored from a backup. \* The backup name contains "backup_howl". \* The restored database's name contains "restored_howl". \* The operation started before 2018-03-28T14:50:00Z. \* The operation resulted in an error. |
| `pageSize` | query | integer (int32) | no | Number of operations to be returned in the response. If 0 or less, defaults to the server's maximum allowed page size. |
| `pageToken` | query | string | no | If non-empty, `page_token` should contain a next_page_token from a previous ListDatabaseOperationsResponse to the same `parent` and with the same `filter`. In the REST JSON response the field is `nextPageToken` (`ListDatabaseOperationsResponse`); pass its value as `pageToken`. |

### `spanner.projects.instances.databases.addSplitPoints` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `database` | path | string | yes | Required. The database on whose tables or indexes the split points are to be added. Values are of the form `projects//instances//databases/`. |

### `spanner.projects.instances.databases.backupSchedules.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the database that this backup schedule applies to. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}`. |
| `backupScheduleId` | query | string | yes | Required. The Id to use for the backup schedule. The `backup_schedule_id` appended to `parent` forms the full backup schedule name of the form `projects//instances//databases//backupSchedules/`. |

### `spanner.projects.instances.databases.backupSchedules.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the schedule to delete. Values are of the form `projects//instances//databases//backupSchedules/`. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}/backupSchedules/{backupSchedulesId}`. |

### `spanner.projects.instances.databases.backupSchedules.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the schedule to retrieve. Values are of the form `projects//instances//databases//backupSchedules/`. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}/backupSchedules/{backupSchedulesId}`. |

### `spanner.projects.instances.databases.backupSchedules.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The Cloud Spanner resource for which the policy is being retrieved. The format is `projects//instances/` for instance resources and `projects//instances//databases/` for database resources. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}/backupSchedules/{backupSchedulesId}`. |

### `spanner.projects.instances.databases.backupSchedules.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Database is the parent resource whose backup schedules should be listed. Values are of the form projects//instances//databases/ |
| `pageSize` | query | integer (int32) | no | Optional. Number of backup schedules to be returned in the response. If 0 or less, defaults to the server's maximum allowed page size. |
| `pageToken` | query | string | no | Optional. If non-empty, `page_token` should contain a next_page_token from a previous ListBackupSchedulesResponse to the same `parent`. In the REST JSON response the field is `nextPageToken` (`ListBackupSchedulesResponse`); pass its value as `pageToken`. |

### `spanner.projects.instances.databases.backupSchedules.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Output only for the CreateBackupSchedule operation. Required for the UpdateBackupSchedule operation. A globally unique identifier for the backup schedule which cannot be changed. Values are of the form `projects//instances//databases//backupSchedules/a-z*[a-z0-9]` The final segment of the name must be between 2 and 60 characters in length. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}/backupSchedules/{backupSchedulesId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. A mask specifying which fields in the BackupSchedule resource should be updated. This mask is relative to the BackupSchedule resource, not to the request message. The field mask must always be specified; this prevents any future fields from being erased accidentally. |

### `spanner.projects.instances.databases.backupSchedules.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The Cloud Spanner resource for which the policy is being set. The format is `projects//instances/` for instance resources and `projects//instances//databases/` for databases resources. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}/backupSchedules/{backupSchedulesId}`. |

### `spanner.projects.instances.databases.backupSchedules.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The Cloud Spanner resource for which permissions are being tested. The format is `projects//instances/` for instance resources and `projects//instances//databases/` for database resources. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}/backupSchedules/{backupSchedulesId}`. |

### `spanner.projects.instances.databases.changequorum` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the database in which to apply `ChangeQuorum`. Values are of the form `projects//instances//databases/`. |

### `spanner.projects.instances.databases.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the instance that will serve the new database. Values are of the form `projects//instances/`. |

### `spanner.projects.instances.databases.databaseRoles.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The database whose roles should be listed. Values are of the form `projects//instances//databases/`. |
| `pageSize` | query | integer (int32) | no | Number of database roles to be returned in the response. If 0 or less, defaults to the server's maximum allowed page size. |
| `pageToken` | query | string | no | If non-empty, `page_token` should contain a next_page_token from a previous ListDatabaseRolesResponse. In the REST JSON response the field is `nextPageToken` (`ListDatabaseRolesResponse`); pass its value as `pageToken`. |

### `spanner.projects.instances.databases.databaseRoles.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The Cloud Spanner resource for which permissions are being tested. The format is `projects//instances/` for instance resources and `projects//instances//databases/` for database resources. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}/databaseRoles/{databaseRolesId}`. |

### `spanner.projects.instances.databases.dropDatabase` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `database` | path | string | yes | Required. The database to be dropped. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}`. |

### `spanner.projects.instances.databases.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the requested database. Values are of the form `projects//instances//databases/`. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}`. |

### `spanner.projects.instances.databases.getDdl` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `database` | path | string | yes | Required. The database whose schema we wish to get. Values are of the form `projects//instances//databases/` |

### `spanner.projects.instances.databases.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The Cloud Spanner resource for which the policy is being retrieved. The format is `projects//instances/` for instance resources and `projects//instances//databases/` for database resources. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}`. |

### `spanner.projects.instances.databases.getScans` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The unique name of the scan containing the requested information, specific to the Database service implementing this interface. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}`. |
| `endTime` | query | string (google-datetime) | no | The upper bound for the time range to retrieve Scan data for. |
| `startTime` | query | string (google-datetime) | no | These fields restrict the Database-specific information returned in the `Scan.data` field. If a `View` is provided that does not include the `Scan.data` field, these are ignored. This range of time must be entirely contained within the defined time range of the targeted scan. The lower bound for the time range to retrieve Scan data for. |
| `view` | query | string enum | no | Specifies which parts of the Scan should be returned in the response. Note, if left unspecified, the FULL view is assumed. Values: `VIEW_UNSPECIFIED`, `SUMMARY`, `FULL`. |

### `spanner.projects.instances.databases.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The instance whose databases should be listed. Values are of the form `projects//instances/`. |
| `pageSize` | query | integer (int32) | no | Number of databases to be returned in the response. If 0 or less, defaults to the server's maximum allowed page size. |
| `pageToken` | query | string | no | If non-empty, `page_token` should contain a next_page_token from a previous ListDatabasesResponse. In the REST JSON response the field is `nextPageToken` (`ListDatabasesResponse`); pass its value as `pageToken`. |

### `spanner.projects.instances.databases.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}/operations/{operationsId}`. |

### `spanner.projects.instances.databases.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}/operations/{operationsId}`. |

### `spanner.projects.instances.databases.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}/operations/{operationsId}`. |

### `spanner.projects.instances.databases.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}/operations`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `spanner.projects.instances.databases.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the database. Values are of the form `projects//instances//databases/`, where \`\` is as specified in the `CREATE DATABASE` statement. This name can be passed to other API methods to identify the database. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The list of fields to update. Currently, only `enable_drop_protection` field can be updated. In the REST URL, send each path in lowerCamelCase: `enableDropProtection` (see Notes). |

### `spanner.projects.instances.databases.restore` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the instance in which to create the restored database. This instance must be in the same project and have the same instance configuration as the instance containing the source backup. Values are of the form `projects//instances/`. |

### `spanner.projects.instances.databases.sessions.adaptMessage` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The database session in which the adapter request is processed. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}/sessions/{sessionsId}`. |

### `spanner.projects.instances.databases.sessions.adapter` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The database in which the new session is created. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}`. |

### `spanner.projects.instances.databases.sessions.batchCreate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `database` | path | string | yes | Required. The database in which the new sessions are created. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}`. |

### `spanner.projects.instances.databases.sessions.batchWrite` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `session` | path | string | yes | Required. The session in which the batch request is to be run. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}/sessions/{sessionsId}`. |

### `spanner.projects.instances.databases.sessions.beginTransaction` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `session` | path | string | yes | Required. The session in which the transaction runs. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}/sessions/{sessionsId}`. |

### `spanner.projects.instances.databases.sessions.commit` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `session` | path | string | yes | Required. The session in which the transaction to be committed is running. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}/sessions/{sessionsId}`. |

### `spanner.projects.instances.databases.sessions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `database` | path | string | yes | Required. The database in which the new session is created. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}`. |

### `spanner.projects.instances.databases.sessions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the session to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}/sessions/{sessionsId}`. |

### `spanner.projects.instances.databases.sessions.executeBatchDml` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `session` | path | string | yes | Required. The session in which the DML statements should be performed. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}/sessions/{sessionsId}`. |

### `spanner.projects.instances.databases.sessions.executeSql` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `session` | path | string | yes | Required. The session in which the SQL query should be performed. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}/sessions/{sessionsId}`. |

### `spanner.projects.instances.databases.sessions.executeStreamingSql` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `session` | path | string | yes | Required. The session in which the SQL query should be performed. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}/sessions/{sessionsId}`. |

### `spanner.projects.instances.databases.sessions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the session to retrieve. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}/sessions/{sessionsId}`. |

### `spanner.projects.instances.databases.sessions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `database` | path | string | yes | Required. The database in which to list sessions. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}`. |
| `filter` | query | string | no | An expression for filtering the results of the request. Filter rules are case insensitive. The fields eligible for filtering are: \* `labels.key` where key is the name of a label Some examples of using filters are: \* `labels.env:*` --> The session has the label "env". \* `labels.env:dev` --> The session has the label "env" and the value of the label contains the string "dev". |
| `pageSize` | query | integer (int32) | no | Number of sessions to be returned in the response. If 0 or less, defaults to the server's maximum allowed page size. |
| `pageToken` | query | string | no | If non-empty, `page_token` should contain a next_page_token from a previous ListSessionsResponse. In the REST JSON response the field is `nextPageToken` (`ListSessionsResponse`); pass its value as `pageToken`. |

### `spanner.projects.instances.databases.sessions.partitionQuery` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `session` | path | string | yes | Required. The session used to create the partitions. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}/sessions/{sessionsId}`. |

### `spanner.projects.instances.databases.sessions.partitionRead` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `session` | path | string | yes | Required. The session used to create the partitions. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}/sessions/{sessionsId}`. |

### `spanner.projects.instances.databases.sessions.read` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `session` | path | string | yes | Required. The session in which the read should be performed. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}/sessions/{sessionsId}`. |

### `spanner.projects.instances.databases.sessions.rollback` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `session` | path | string | yes | Required. The session in which the transaction to roll back is running. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}/sessions/{sessionsId}`. |

### `spanner.projects.instances.databases.sessions.streamingRead` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `session` | path | string | yes | Required. The session in which the read should be performed. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}/sessions/{sessionsId}`. |

### `spanner.projects.instances.databases.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The Cloud Spanner resource for which the policy is being set. The format is `projects//instances/` for instance resources and `projects//instances//databases/` for databases resources. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}`. |

### `spanner.projects.instances.databases.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The Cloud Spanner resource for which permissions are being tested. The format is `projects//instances/` for instance resources and `projects//instances//databases/` for database resources. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}`. |

### `spanner.projects.instances.databases.updateDdl` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `database` | path | string | yes | Required. The database to update. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/databases/{databasesId}`. |

### `spanner.projects.instances.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the instance to be deleted. Values are of the form `projects//instances/` Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}`. |

### `spanner.projects.instances.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the requested instance. Values are of the form `projects//instances/`. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}`. |
| `fieldMask` | query | string (google-fieldmask) | no | If field_mask is present, specifies the subset of Instance fields that should be returned. If absent, all Instance fields are returned. |

### `spanner.projects.instances.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The Cloud Spanner resource for which the policy is being retrieved. The format is `projects//instances/` for instance resources and `projects//instances//databases/` for database resources. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}`. |

### `spanner.projects.instances.instancePartitionOperations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent instance of the instance partition operations. Values are of the form `projects//instances/`. |
| `filter` | query | string | no | Optional. An expression that filters the list of returned operations. A filter expression consists of a field name, a comparison operator, and a value for filtering. The value must be a string, a number, or a boolean. The comparison operator must be one of: `<`, `>`, `<=`, `>=`, `!=`, `=`, or `:`. Colon `:` is the contains operator. Filter rules are not case sensitive. The following fields in the Operation are eligible for filtering: \* `name` - The name of the long-running operation \* `done` - False if the operation is in progress, else true. \* `metadata.@type` - the type of metadata. For example, the type string for CreateInstancePartitionMetadata is `type.googleapis.com/google.spanner.admin.instance.v1.CreateInstancePartitionMetadata`. \* `metadata.` - any field in metadata.value. `metadata.@type` must be specified first, if filtering on metadata fields. \* `error` - Error associated with the long-running operation. \* `response.@type` - the type of response. \* `response.` - any field in response.value. You can combine multiple expressions by enclosing each expression in parentheses. By default, expressions are combined with AND logic. However, you can specify AND, OR, and NOT logic explicitly. Here are a few examples: \* `done:true` - The operation is complete. \* `(metadata.@type=` \ `type.googleapis.com/google.spanner.admin.instance.v1.CreateInstancePartitionMetadata) AND` \ `(metadata.instance_partition.name:custom-instance-partition) AND` \ `(metadata.start_time < \"2021-03-28T14:50:00Z\") AND` \ `(error:*)` - Return operations where: \* The operation's metadata type is CreateInstancePartitionMetadata. \* The instance partition name contains "custom-instance-partition". \* The operation started before 2021-03-28T14:50:00Z. \* The operation resulted in an error. |
| `instancePartitionDeadline` | query | string (google-datetime) | no | Optional. Deadline used while retrieving metadata for instance partition operations. Instance partitions whose operation metadata cannot be retrieved within this deadline will be added to unreachable_instance_partitions in ListInstancePartitionOperationsResponse. |
| `pageSize` | query | integer (int32) | no | Optional. Number of operations to be returned in the response. If 0 or less, defaults to the server's maximum allowed page size. |
| `pageToken` | query | string | no | Optional. If non-empty, `page_token` should contain a next_page_token from a previous ListInstancePartitionOperationsResponse to the same `parent` and with the same `filter`. In the REST JSON response the field is `nextPageToken` (`ListInstancePartitionOperationsResponse`); pass its value as `pageToken`. |

### `spanner.projects.instances.instancePartitions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the instance in which to create the instance partition. Values are of the form `projects//instances/`. |

### `spanner.projects.instances.instancePartitions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the instance partition to be deleted. Values are of the form `projects/{project}/instances/{instance}/instancePartitions/{instance_partition}` Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/instancePartitions/{instancePartitionsId}`. |
| `etag` | query | string | no | Optional. If not empty, the API only deletes the instance partition when the etag provided matches the current status of the requested instance partition. Otherwise, deletes the instance partition without checking the current status of the requested instance partition. |

### `spanner.projects.instances.instancePartitions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the requested instance partition. Values are of the form `projects/{project}/instances/{instance}/instancePartitions/{instance_partition}`. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/instancePartitions/{instancePartitionsId}`. |

### `spanner.projects.instances.instancePartitions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The instance whose instance partitions should be listed. Values are of the form `projects//instances/`. Use `{instance} = '-'` to list instance partitions for all Instances in a project, e.g., `projects/myproject/instances/-`. |
| `instancePartitionDeadline` | query | string (google-datetime) | no | Optional. Deadline used while retrieving metadata for instance partitions. Instance partitions whose metadata cannot be retrieved within this deadline will be added to unreachable in ListInstancePartitionsResponse. |
| `pageSize` | query | integer (int32) | no | Number of instance partitions to be returned in the response. If 0 or less, defaults to the server's maximum allowed page size. |
| `pageToken` | query | string | no | If non-empty, `page_token` should contain a next_page_token from a previous ListInstancePartitionsResponse. In the REST JSON response the field is `nextPageToken` (`ListInstancePartitionsResponse`); pass its value as `pageToken`. |

### `spanner.projects.instances.instancePartitions.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/instancePartitions/{instancePartitionsId}/operations/{operationsId}`. |

### `spanner.projects.instances.instancePartitions.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/instancePartitions/{instancePartitionsId}/operations/{operationsId}`. |

### `spanner.projects.instances.instancePartitions.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/instancePartitions/{instancePartitionsId}/operations/{operationsId}`. |

### `spanner.projects.instances.instancePartitions.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/instancePartitions/{instancePartitionsId}/operations`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `spanner.projects.instances.instancePartitions.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A unique identifier for the instance partition. Values are of the form `projects//instances//instancePartitions/a-z*[a-z0-9]`. The final segment of the name must be between 2 and 64 characters in length. An instance partition's name cannot be changed after the instance partition is created. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/instancePartitions/{instancePartitionsId}`. |

### `spanner.projects.instances.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the project for which a list of instances is requested. Values are of the form `projects/`. |
| `filter` | query | string | no | An expression for filtering the results of the request. Filter rules are case insensitive. The fields eligible for filtering are: \* `name` \* `display_name` \* `labels.key` where key is the name of a label Some examples of using filters are: \* `name:*` --> The instance has a name. \* `name:Howl` --> The instance's name contains the string "howl". \* `name:HOWL` --> Equivalent to above. \* `NAME:howl` --> Equivalent to above. \* `labels.env:*` --> The instance has the label "env". \* `labels.env:dev` --> The instance has the label "env" and the value of the label contains the string "dev". \* `name:howl labels.env:dev` --> The instance's name contains "howl" and it has the label "env" with its value containing "dev". |
| `instanceDeadline` | query | string (google-datetime) | no | Deadline used while retrieving metadata for instances. Instances whose metadata cannot be retrieved within this deadline will be added to unreachable in ListInstancesResponse. |
| `pageSize` | query | integer (int32) | no | Number of instances to be returned in the response. If 0 or less, defaults to the server's maximum allowed page size. |
| `pageToken` | query | string | no | If non-empty, `page_token` should contain a next_page_token from a previous ListInstancesResponse. In the REST JSON response the field is `nextPageToken` (`ListInstancesResponse`); pass its value as `pageToken`. |

### `spanner.projects.instances.move` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The instance to move. Values are of the form `projects//instances/`. |

### `spanner.projects.instances.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/operations/{operationsId}`. |

### `spanner.projects.instances.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/operations/{operationsId}`. |

### `spanner.projects.instances.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/operations/{operationsId}`. |

### `spanner.projects.instances.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}/operations`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `spanner.projects.instances.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. A unique identifier for the instance, which cannot be changed after the instance is created. Values are of the form `projects//instances/a-z*[a-z0-9]`. The final segment of the name must be between 2 and 64 characters in length. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}`. |

### `spanner.projects.instances.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The Cloud Spanner resource for which the policy is being set. The format is `projects//instances/` for instance resources and `projects//instances//databases/` for databases resources. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}`. |

### `spanner.projects.instances.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The Cloud Spanner resource for which permissions are being tested. The format is `projects//instances/` for instance resources and `projects//instances//databases/` for database resources. Format for this method (from its `flatPath`): `projects/{projectsId}/instances/{instancesId}`. |

### `spanner.scans.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The unique name of the parent resource, specific to the Database service implementing this interface. Format for this method (from its `flatPath`): `scans`. |
| `filter` | query | string | no | A filter expression to restrict the results based on information present in the available Scan collection. The filter applies to all fields within the Scan message except for `data`. |
| `pageSize` | query | integer (int32) | no | The maximum number of items to return. |
| `pageToken` | query | string | no | The next_page_token value returned from a previous List request, if any. In the REST JSON response the field is `nextPageToken` (`ListScansResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | Specifies which parts of the Scan should be returned in the response. Note, only the SUMMARY view (the default) is currently supported for ListScans. Values: `VIEW_UNSPECIFIED`, `SUMMARY`, `FULL`. |

## Notes

- Generated from the Discovery document(s) v1 of `spanner` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/spanner.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261006) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/spanner.v1.json). Resources on this page: projects, scans.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/spanner/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `spanner.projects.instances.backups.patch`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Corrected from the Discovery document: the description of `resource` in `spanner.projects.instances.backups.getIamPolicy` gives the resource name format `projects//instances/`, but the path pattern of `resource` is `^projects/[^/]+/instances/[^/]+/backups/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `resource` in `spanner.projects.instances.backups.setIamPolicy` gives the resource name format `projects//instances/`, but the path pattern of `resource` is `^projects/[^/]+/instances/[^/]+/backups/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `resource` in `spanner.projects.instances.backups.testIamPermissions` gives the resource name format `projects//instances/`, but the path pattern of `resource` is `^projects/[^/]+/instances/[^/]+/backups/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `resource` in `spanner.projects.instances.databases.backupSchedules.getIamPolicy` gives the resource name format `projects//instances/`, but the path pattern of `resource` is `^projects/[^/]+/instances/[^/]+/databases/[^/]+/backupSchedules/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `resource` in `spanner.projects.instances.databases.backupSchedules.setIamPolicy` gives the resource name format `projects//instances/`, but the path pattern of `resource` is `^projects/[^/]+/instances/[^/]+/databases/[^/]+/backupSchedules/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `resource` in `spanner.projects.instances.databases.backupSchedules.testIamPermissions` gives the resource name format `projects//instances/`, but the path pattern of `resource` is `^projects/[^/]+/instances/[^/]+/databases/[^/]+/backupSchedules/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `resource` in `spanner.projects.instances.databases.databaseRoles.testIamPermissions` gives the resource name format `projects//instances/`, but the path pattern of `resource` is `^projects/[^/]+/instances/[^/]+/databases/[^/]+/databaseRoles/[^/]+$`; a value must match the pattern to reach the route.
- Regional endpoints: the Discovery document (`spanner` v1, revision 20261006) also lists 16 endpoints of the form `https://spanner.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `europe-southwest1`, `europe-west8`, `me-central2`, `us`, `us-central1`, `us-central2`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`, `us-west8`. The method URLs above use the global host `https://spanner.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://spanner.europe-west8.rep.googleapis.com/`) and keep the path.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.".
- Descriptions not marked as corrected are verbatim from Discovery, which drops angle-bracket placeholders of the source comments (on this page: `spanner.projects.instanceConfigOperations.list`, `spanner.projects.instances.backupOperations.list`, `spanner.projects.instances.backups.copy`, `spanner.projects.instances.backups.create`, `spanner.projects.instances.databaseOperations.list`, `spanner.projects.instances.databases.changequorum`, `spanner.projects.instances.databases.patch`, `spanner.projects.instances.databases.restore`, `spanner.projects.instances.instancePartitionOperations.list`, `spanner.projects.instanceConfigs.delete.name`, `spanner.projects.instanceConfigs.get.name`, `spanner.projects.instanceConfigs.patch.name`, ...): a format such as `projects//locations/global` stands for `projects/{project}/locations/global` (likewise `"@.iam.gserviceaccount.com"` lost the account ID before `@`, and a name format ending in a collection such as `projects/*/locations/*/registrations/` lost its last ID), and an expression such as `... && in labels` lost its left operand (for example `'label_value' in labels`). Check the method or field in the product's REST reference before relying on such a format.
- Source: https://spanner.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
