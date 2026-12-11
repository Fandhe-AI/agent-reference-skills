---
source:
  - https://osconfig.googleapis.com/$discovery/rest?version=v2
  - https://osconfig.googleapis.com/$discovery/rest?version=v1
  - https://osconfig.googleapis.com/$discovery/rest?version=v2beta
  - https://osconfig.googleapis.com/$discovery/rest?version=v1beta
  - https://osconfig.googleapis.com/$discovery/rest?version=v1alpha
---

# OS Config API REST API (osconfig)

## Signature / Usage

Base URL: `https://osconfig.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v2). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `osconfig.folders.locations.global.policyOrchestrators.create`

- Versions: v2, v2beta
- `POST https://osconfig.googleapis.com/v2/{+parent}/policyOrchestrators`
- Creates a new policy orchestrator under the given folder resource. `name` field of the given orchestrator are ignored and instead replaced by a product of `parent` and `policy_orchestrator_id`. Orchestrator state field might be only set to `ACTIVE`, `STOPPED` or omitted (in which case, the created resource will be in `ACTIVE` state anyway).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudOsconfigV2__PolicyOrchestrator` (v2)](../../rest-schemas/osconfig/osconfig-1.md#googlecloudosconfigv2__policyorchestrator), [`GoogleCloudOsconfigV2beta__PolicyOrchestrator` (v2beta)](../../rest-schemas/osconfig/osconfig-1.md#googlecloudosconfigv2beta__policyorchestrator); Response: `Operation`

### `osconfig.folders.locations.global.policyOrchestrators.delete`

- Versions: v2, v2beta
- `DELETE https://osconfig.googleapis.com/v2/{+name}`
- Deletes an existing policy orchestrator resource, parented by a folder.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `osconfig.folders.locations.global.policyOrchestrators.get`

- Versions: v2, v2beta
- `GET https://osconfig.googleapis.com/v2/{+name}`
- Retrieves an existing policy orchestrator, parented by a folder.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudOsconfigV2__PolicyOrchestrator` (v2)](../../rest-schemas/osconfig/osconfig-1.md#googlecloudosconfigv2__policyorchestrator), [`GoogleCloudOsconfigV2beta__PolicyOrchestrator` (v2beta)](../../rest-schemas/osconfig/osconfig-1.md#googlecloudosconfigv2beta__policyorchestrator)

### `osconfig.folders.locations.global.policyOrchestrators.list`

- Versions: v2, v2beta
- `GET https://osconfig.googleapis.com/v2/{+parent}/policyOrchestrators`
- Lists the policy orchestrators under the given parent folder resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudOsconfigV2__ListPolicyOrchestratorsResponse` (v2)](../../rest-schemas/osconfig/osconfig-1.md#googlecloudosconfigv2__listpolicyorchestratorsresponse), [`GoogleCloudOsconfigV2beta__ListPolicyOrchestratorsResponse` (v2beta)](../../rest-schemas/osconfig/osconfig-1.md#googlecloudosconfigv2beta__listpolicyorchestratorsresponse)

### `osconfig.folders.locations.global.policyOrchestrators.patch`

- Versions: v2, v2beta
- `PATCH https://osconfig.googleapis.com/v2/{+name}`
- Updates an existing policy orchestrator, parented by a folder.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudOsconfigV2__PolicyOrchestrator` (v2)](../../rest-schemas/osconfig/osconfig-1.md#googlecloudosconfigv2__policyorchestrator), [`GoogleCloudOsconfigV2beta__PolicyOrchestrator` (v2beta)](../../rest-schemas/osconfig/osconfig-1.md#googlecloudosconfigv2beta__policyorchestrator); Response: `Operation`

### `osconfig.folders.locations.operations.cancel`

- Versions: v2, v2beta
- `POST https://osconfig.googleapis.com/v2/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `osconfig.folders.locations.operations.delete`

- Versions: v2, v2beta
- `DELETE https://osconfig.googleapis.com/v2/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `osconfig.folders.locations.operations.get`

- Versions: v2, v2beta
- `GET https://osconfig.googleapis.com/v2/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `osconfig.folders.locations.operations.list`

- Versions: v2, v2beta
- `GET https://osconfig.googleapis.com/v2/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `osconfig.organizations.locations.global.policyOrchestrators.create`

- Versions: v2, v2beta
- `POST https://osconfig.googleapis.com/v2/{+parent}/policyOrchestrators`
- Creates a new policy orchestrator under the given organizations resource. `name` field of the given orchestrator are ignored and instead replaced by a product of `parent` and `policy_orchestrator_id`. Orchestrator state field might be only set to `ACTIVE`, `STOPPED` or omitted (in which case, the created resource will be in `ACTIVE` state anyway).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudOsconfigV2__PolicyOrchestrator` (v2)](../../rest-schemas/osconfig/osconfig-1.md#googlecloudosconfigv2__policyorchestrator), [`GoogleCloudOsconfigV2beta__PolicyOrchestrator` (v2beta)](../../rest-schemas/osconfig/osconfig-1.md#googlecloudosconfigv2beta__policyorchestrator); Response: `Operation`

### `osconfig.organizations.locations.global.policyOrchestrators.delete`

- Versions: v2, v2beta
- `DELETE https://osconfig.googleapis.com/v2/{+name}`
- Deletes an existing policy orchestrator resource, parented by an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `osconfig.organizations.locations.global.policyOrchestrators.get`

- Versions: v2, v2beta
- `GET https://osconfig.googleapis.com/v2/{+name}`
- Retrieves an existing policy orchestrator, parented by an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudOsconfigV2__PolicyOrchestrator` (v2)](../../rest-schemas/osconfig/osconfig-1.md#googlecloudosconfigv2__policyorchestrator), [`GoogleCloudOsconfigV2beta__PolicyOrchestrator` (v2beta)](../../rest-schemas/osconfig/osconfig-1.md#googlecloudosconfigv2beta__policyorchestrator)

### `osconfig.organizations.locations.global.policyOrchestrators.list`

- Versions: v2, v2beta
- `GET https://osconfig.googleapis.com/v2/{+parent}/policyOrchestrators`
- Lists the policy orchestrators under the given parent organization resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudOsconfigV2__ListPolicyOrchestratorsResponse` (v2)](../../rest-schemas/osconfig/osconfig-1.md#googlecloudosconfigv2__listpolicyorchestratorsresponse), [`GoogleCloudOsconfigV2beta__ListPolicyOrchestratorsResponse` (v2beta)](../../rest-schemas/osconfig/osconfig-1.md#googlecloudosconfigv2beta__listpolicyorchestratorsresponse)

### `osconfig.organizations.locations.global.policyOrchestrators.patch`

- Versions: v2, v2beta
- `PATCH https://osconfig.googleapis.com/v2/{+name}`
- Updates an existing policy orchestrator, parented by an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudOsconfigV2__PolicyOrchestrator` (v2)](../../rest-schemas/osconfig/osconfig-1.md#googlecloudosconfigv2__policyorchestrator), [`GoogleCloudOsconfigV2beta__PolicyOrchestrator` (v2beta)](../../rest-schemas/osconfig/osconfig-1.md#googlecloudosconfigv2beta__policyorchestrator); Response: `Operation`

### `osconfig.organizations.locations.operations.cancel`

- Versions: v2, v2beta
- `POST https://osconfig.googleapis.com/v2/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `osconfig.organizations.locations.operations.delete`

- Versions: v2, v2beta
- `DELETE https://osconfig.googleapis.com/v2/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `osconfig.organizations.locations.operations.get`

- Versions: v2, v2beta
- `GET https://osconfig.googleapis.com/v2/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `osconfig.organizations.locations.operations.list`

- Versions: v2, v2beta
- `GET https://osconfig.googleapis.com/v2/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `osconfig.projects.guestPolicies.create`

- Versions: v1beta
- `POST https://osconfig.googleapis.com/v1beta/{+parent}/guestPolicies`
- Create an OS Config guest policy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GuestPolicy`; Response: `GuestPolicy`

### `osconfig.projects.guestPolicies.delete`

- Versions: v1beta
- `DELETE https://osconfig.googleapis.com/v1beta/{+name}`
- Delete an OS Config guest policy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `osconfig.projects.guestPolicies.get`

- Versions: v1beta
- `GET https://osconfig.googleapis.com/v1beta/{+name}`
- Get an OS Config guest policy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GuestPolicy`

### `osconfig.projects.guestPolicies.list`

- Versions: v1beta
- `GET https://osconfig.googleapis.com/v1beta/{+parent}/guestPolicies`
- Get a page of OS Config guest policies.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListGuestPoliciesResponse`

### `osconfig.projects.guestPolicies.patch`

- Versions: v1beta
- `PATCH https://osconfig.googleapis.com/v1beta/{+name}`
- Update an OS Config guest policy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GuestPolicy`; Response: `GuestPolicy`

### `osconfig.projects.locations.global.getProjectFeatureSettings`

- Versions: v1
- `GET https://osconfig.googleapis.com/v1/{+name}`
- GetProjectFeatureSettings returns the VM Manager feature settings for a project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ProjectFeatureSettings`

### `osconfig.projects.locations.global.policyOrchestrators.create`

- Versions: v2, v2beta
- `POST https://osconfig.googleapis.com/v2/{+parent}/policyOrchestrators`
- Creates a new policy orchestrator in the parent `projects/{projectsId}/locations/global` resource. `name` field of the given orchestrator are ignored and instead replaced by a product of `parent` and `policy_orchestrator_id`. Orchestrator state field might be only set to `ACTIVE`, `STOPPED` or omitted (in which case, the created resource will be in `ACTIVE` state anyway). (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudOsconfigV2__PolicyOrchestrator` (v2)](../../rest-schemas/osconfig/osconfig-1.md#googlecloudosconfigv2__policyorchestrator), [`GoogleCloudOsconfigV2beta__PolicyOrchestrator` (v2beta)](../../rest-schemas/osconfig/osconfig-1.md#googlecloudosconfigv2beta__policyorchestrator); Response: `Operation`

### `osconfig.projects.locations.global.policyOrchestrators.delete`

- Versions: v2, v2beta
- `DELETE https://osconfig.googleapis.com/v2/{+name}`
- Deletes an existing policy orchestrator resource, parented by a project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `osconfig.projects.locations.global.policyOrchestrators.get`

- Versions: v2, v2beta
- `GET https://osconfig.googleapis.com/v2/{+name}`
- Retrieves an existing policy orchestrator, parented by a project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudOsconfigV2__PolicyOrchestrator` (v2)](../../rest-schemas/osconfig/osconfig-1.md#googlecloudosconfigv2__policyorchestrator), [`GoogleCloudOsconfigV2beta__PolicyOrchestrator` (v2beta)](../../rest-schemas/osconfig/osconfig-1.md#googlecloudosconfigv2beta__policyorchestrator)

### `osconfig.projects.locations.global.policyOrchestrators.list`

- Versions: v2, v2beta
- `GET https://osconfig.googleapis.com/v2/{+parent}/policyOrchestrators`
- Lists the policy orchestrators in the parent `projects/{projectsId}/locations/global` resource. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudOsconfigV2__ListPolicyOrchestratorsResponse` (v2)](../../rest-schemas/osconfig/osconfig-1.md#googlecloudosconfigv2__listpolicyorchestratorsresponse), [`GoogleCloudOsconfigV2beta__ListPolicyOrchestratorsResponse` (v2beta)](../../rest-schemas/osconfig/osconfig-1.md#googlecloudosconfigv2beta__listpolicyorchestratorsresponse)

### `osconfig.projects.locations.global.policyOrchestrators.patch`

- Versions: v2, v2beta
- `PATCH https://osconfig.googleapis.com/v2/{+name}`
- Updates an existing policy orchestrator, parented by a project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudOsconfigV2__PolicyOrchestrator` (v2)](../../rest-schemas/osconfig/osconfig-1.md#googlecloudosconfigv2__policyorchestrator), [`GoogleCloudOsconfigV2beta__PolicyOrchestrator` (v2beta)](../../rest-schemas/osconfig/osconfig-1.md#googlecloudosconfigv2beta__policyorchestrator); Response: `Operation`

### `osconfig.projects.locations.global.updateProjectFeatureSettings`

- Versions: v1
- `PATCH https://osconfig.googleapis.com/v1/{+name}`
- UpdateProjectFeatureSettings sets the VM Manager features for a project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ProjectFeatureSettings`; Response: `ProjectFeatureSettings`

### `osconfig.projects.locations.instanceOSPoliciesCompliances.get`

- Versions: v1alpha
- `GET https://osconfig.googleapis.com/v1alpha/{+name}`
- Deprecated: Use GetOSPolicyAssignmentReport instead. Get OS policies compliance data for the specified Compute Engine VM instance.
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `InstanceOSPoliciesCompliance`

### `osconfig.projects.locations.instanceOSPoliciesCompliances.list`

- Versions: v1alpha
- `GET https://osconfig.googleapis.com/v1alpha/{+parent}/instanceOSPoliciesCompliances`
- Deprecated: Use ListOSPolicyAssignmentReports instead. List OS policies compliance data for all Compute Engine VM instances in the specified zone.
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListInstanceOSPoliciesCompliancesResponse`

### `osconfig.projects.locations.instances.inventories.get`

- Versions: v1, v1alpha
- `GET https://osconfig.googleapis.com/v1/{+name}`
- Get inventory data for the specified VM instance. If the VM has no associated inventory, the message `NOT_FOUND` is returned.
- Route of this method (from its `flatPath`; another method shares the URL template above): `GET https://osconfig.googleapis.com/v1/projects/{projectsId}/locations/{locationsId}/instances/{instancesId}/inventory`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Inventory`

### `osconfig.projects.locations.instances.inventories.list`

- Versions: v1, v1alpha
- `GET https://osconfig.googleapis.com/v1/{+parent}/inventories`
- List inventory data for all VM instances in the specified zone.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListInventoriesResponse`

### `osconfig.projects.locations.instances.osPolicyAssignments.reports.get`

- Versions: v1, v1alpha
- `GET https://osconfig.googleapis.com/v1/{+name}`
- Get the OS policy assignment report for the specified Compute Engine VM instance.
- Route of this method (from its `flatPath`; another method shares the URL template above): `GET https://osconfig.googleapis.com/v1/projects/{projectsId}/locations/{locationsId}/instances/{instancesId}/osPolicyAssignments/{osPolicyAssignmentsId}/report`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `OSPolicyAssignmentReport`

### `osconfig.projects.locations.instances.osPolicyAssignments.reports.list`

- Versions: v1, v1alpha
- `GET https://osconfig.googleapis.com/v1/{+parent}/reports`
- List OS policy assignment reports for all Compute Engine VM instances in the specified zone.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOSPolicyAssignmentReportsResponse`

### `osconfig.projects.locations.instances.vulnerabilityReports.get`

- Versions: v1, v1alpha
- `GET https://osconfig.googleapis.com/v1/{+name}`
- Gets the vulnerability report for the specified VM instance. Only VMs with inventory data have vulnerability reports associated with them.
- Route of this method (from its `flatPath`; another method shares the URL template above): `GET https://osconfig.googleapis.com/v1/projects/{projectsId}/locations/{locationsId}/instances/{instancesId}/vulnerabilityReport`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `VulnerabilityReport`

### `osconfig.projects.locations.instances.vulnerabilityReports.list`

- Versions: v1, v1alpha
- `GET https://osconfig.googleapis.com/v1/{+parent}/vulnerabilityReports`
- List vulnerability reports for all VM instances in the specified zone.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListVulnerabilityReportsResponse`

### `osconfig.projects.locations.operations.cancel`

- Versions: v2, v2beta
- `POST https://osconfig.googleapis.com/v2/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `osconfig.projects.locations.operations.delete`

- Versions: v2, v2beta
- `DELETE https://osconfig.googleapis.com/v2/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `osconfig.projects.locations.operations.get`

- Versions: v2, v2beta
- `GET https://osconfig.googleapis.com/v2/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `osconfig.projects.locations.operations.list`

- Versions: v2, v2beta
- `GET https://osconfig.googleapis.com/v2/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `osconfig.projects.locations.osPolicyAssignments.create`

- Versions: v1, v1alpha
- `POST https://osconfig.googleapis.com/v1/{+parent}/osPolicyAssignments`
- Create an OS policy assignment. This method also creates the first revision of the OS policy assignment. This method returns a long running operation (LRO) that contains the rollout details. The rollout can be cancelled by cancelling the LRO. For more information, see Method: projects.locations.osPolicyAssignments.operations.cancel (https://cloud.google.com/compute/docs/osconfig/rest/v1/projects.locations.osPolicyAssignments.operations/cancel).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`OSPolicyAssignment`](../../rest-schemas/osconfig/osconfig-1.md#ospolicyassignment) (same fields in v1, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `Operation`

### `osconfig.projects.locations.osPolicyAssignments.delete`

- Versions: v1, v1alpha
- `DELETE https://osconfig.googleapis.com/v1/{+name}`
- Delete the OS policy assignment. This method creates a new revision of the OS policy assignment. This method returns a long running operation (LRO) that contains the rollout details. The rollout can be cancelled by cancelling the LRO. If the LRO completes and is not cancelled, all revisions associated with the OS policy assignment are deleted. For more information, see Method: projects.locations.osPolicyAssignments.operations.cancel (https://cloud.google.com/compute/docs/osconfig/rest/v1/projects.locations.osPolicyAssignments.operations/cancel).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `osconfig.projects.locations.osPolicyAssignments.get`

- Versions: v1, v1alpha
- `GET https://osconfig.googleapis.com/v1/{+name}`
- Retrieve an existing OS policy assignment. This method always returns the latest revision. In order to retrieve a previous revision of the assignment, also provide the revision ID in the `name` parameter.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`OSPolicyAssignment`](../../rest-schemas/osconfig/osconfig-1.md#ospolicyassignment) (same fields in v1, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `osconfig.projects.locations.osPolicyAssignments.list`

- Versions: v1, v1alpha
- `GET https://osconfig.googleapis.com/v1/{+parent}/osPolicyAssignments`
- List the OS policy assignments under the parent resource. For each OS policy assignment, the latest revision is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListOSPolicyAssignmentsResponse`](../../rest-schemas/osconfig/osconfig-1.md#listospolicyassignmentsresponse) (same fields in v1, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `osconfig.projects.locations.osPolicyAssignments.listRevisions`

- Versions: v1, v1alpha
- `GET https://osconfig.googleapis.com/v1/{+name}:listRevisions`
- List the OS policy assignment revisions for a given OS policy assignment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListOSPolicyAssignmentRevisionsResponse`](../../rest-schemas/osconfig/osconfig-1.md#listospolicyassignmentrevisionsresponse) (same fields in v1, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `osconfig.projects.locations.osPolicyAssignments.operations.cancel`

- Versions: v1, v1alpha
- `POST https://osconfig.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `osconfig.projects.locations.osPolicyAssignments.operations.get`

- Versions: v1, v1alpha
- `GET https://osconfig.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `osconfig.projects.locations.osPolicyAssignments.patch`

- Versions: v1, v1alpha
- `PATCH https://osconfig.googleapis.com/v1/{+name}`
- Update an existing OS policy assignment. This method creates a new revision of the OS policy assignment. This method returns a long running operation (LRO) that contains the rollout details. The rollout can be cancelled by cancelling the LRO. For more information, see Method: projects.locations.osPolicyAssignments.operations.cancel (https://cloud.google.com/compute/docs/osconfig/rest/v1/projects.locations.osPolicyAssignments.operations/cancel).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`OSPolicyAssignment`](../../rest-schemas/osconfig/osconfig-1.md#ospolicyassignment) (same fields in v1, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: `Operation`

### `osconfig.projects.patchDeployments.create`

- Versions: v1, v1beta
- `POST https://osconfig.googleapis.com/v1/{+parent}/patchDeployments`
- Create an OS Config patch deployment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `PatchDeployment`; Response: `PatchDeployment`

### `osconfig.projects.patchDeployments.delete`

- Versions: v1, v1beta
- `DELETE https://osconfig.googleapis.com/v1/{+name}`
- Delete an OS Config patch deployment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `osconfig.projects.patchDeployments.get`

- Versions: v1, v1beta
- `GET https://osconfig.googleapis.com/v1/{+name}`
- Get an OS Config patch deployment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `PatchDeployment`

### `osconfig.projects.patchDeployments.list`

- Versions: v1, v1beta
- `GET https://osconfig.googleapis.com/v1/{+parent}/patchDeployments`
- Get a page of OS Config patch deployments.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListPatchDeploymentsResponse`

### `osconfig.projects.patchDeployments.patch`

- Versions: v1, v1beta
- `PATCH https://osconfig.googleapis.com/v1/{+name}`
- Update an OS Config patch deployment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `PatchDeployment`; Response: `PatchDeployment`

### `osconfig.projects.patchDeployments.pause`

- Versions: v1, v1beta
- `POST https://osconfig.googleapis.com/v1/{+name}:pause`
- Change state of patch deployment to "PAUSED". Patch deployment in paused state doesn't generate patch jobs.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `PausePatchDeploymentRequest`; Response: `PatchDeployment`

### `osconfig.projects.patchDeployments.resume`

- Versions: v1, v1beta
- `POST https://osconfig.googleapis.com/v1/{+name}:resume`
- Change state of patch deployment back to "ACTIVE". Patch deployment in active state continues to generate patch jobs.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ResumePatchDeploymentRequest`; Response: `PatchDeployment`

### `osconfig.projects.patchJobs.cancel`

- Versions: v1, v1beta
- `POST https://osconfig.googleapis.com/v1/{+name}:cancel`
- Cancel a patch job. The patch job must be active. Canceled patch jobs cannot be restarted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelPatchJobRequest`; Response: `PatchJob`

### `osconfig.projects.patchJobs.execute`

- Versions: v1, v1beta
- `POST https://osconfig.googleapis.com/v1/{+parent}/patchJobs:execute`
- Patch VM instances by creating and running a patch job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ExecutePatchJobRequest`; Response: `PatchJob`

### `osconfig.projects.patchJobs.get`

- Versions: v1, v1beta
- `GET https://osconfig.googleapis.com/v1/{+name}`
- Get the patch job. This can be used to track the progress of an ongoing patch job or review the details of completed jobs.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `PatchJob`

### `osconfig.projects.patchJobs.instanceDetails.list`

- Versions: v1, v1beta
- `GET https://osconfig.googleapis.com/v1/{+parent}/instanceDetails`
- Get a list of instance details for a given patch job.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListPatchJobInstanceDetailsResponse`

### `osconfig.projects.patchJobs.list`

- Versions: v1, v1beta
- `GET https://osconfig.googleapis.com/v1/{+parent}/patchJobs`
- Get a list of patch jobs.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListPatchJobsResponse`

### `osconfig.projects.zones.instances.lookupEffectiveGuestPolicy`

- Versions: v1beta
- `POST https://osconfig.googleapis.com/v1beta/{+instance}:lookupEffectiveGuestPolicy`
- Lookup the effective guest policy that applies to a VM instance. This lookup merges all policies that are assigned to the instance ancestry.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `LookupEffectiveGuestPolicyRequest`; Response: `EffectiveGuestPolicy`

### Example request

Generated from the Discovery entry of `osconfig.folders.locations.global.policyOrchestrators.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v2/folders/FOLDER/locations/global/policyOrchestrators/POLICY_ORCHESTRATOR HTTP/1.1
Host: osconfig.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `osconfig.folders.locations.global.policyOrchestrators.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name in the form of: \* `organizations/{organization_id}/locations/global` \* `folders/{folder_id}/locations/global` \* `projects/{project_id_or_number}/locations/global` Format for this method (from its `flatPath`): `folders/{foldersId}/locations/global`. In the text, `organizations/{organization_id}/locations/global` (route of `osconfig.organizations.locations.global.policyOrchestrators.create`), `projects/{project_id_or_number}/locations/global` (route of `osconfig.projects.locations.global.policyOrchestrators.create`) name other routes, not this method (see Notes). |
| `policyOrchestratorId` | query | string | yes | Required. The logical identifier of the policy orchestrator, with the following restrictions: \* Must contain only lowercase letters, numbers, and hyphens. \* Must start with a letter. \* Must be between 1-63 characters. \* Must end with a number or a letter. \* Must be unique within the parent. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `osconfig.folders.locations.global.policyOrchestrators.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource to be deleted. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/global/policyOrchestrators/{policyOrchestratorsId}`. |
| `etag` | query | string | no | Optional. The current etag of the policy orchestrator. If an etag is provided and does not match the current etag of the policy orchestrator, deletion will be blocked and an ABORTED error will be returned. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `osconfig.folders.locations.global.policyOrchestrators.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/global/policyOrchestrators/{policyOrchestratorsId}`. |

### `osconfig.folders.locations.global.policyOrchestrators.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/global`. |
| `filter` | query | string | no | Optional. Filtering results |
| `orderBy` | query | string | no | Optional. Hint for how to order the results |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`GoogleCloudOsconfigV2__ListPolicyOrchestratorsResponse`); pass its value as `pageToken`. |

### `osconfig.folders.locations.global.policyOrchestrators.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Identifier. In the following format: \* `organizations/{organization_id}/locations/global/policyOrchestrators/{orchestrator_id}` \* `folders/{folder_id}/locations/global/policyOrchestrators/{orchestrator_id}` \* `projects/{project_id_or_number}/locations/global/policyOrchestrators/{orchestrator_id}` Format for this method (from its `flatPath`): `folders/{foldersId}/locations/global/policyOrchestrators/{policyOrchestratorsId}`. In the text, `organizations/{organization_id}/locations/global/policyOrchestrators/{orchestrator_id}` (route of `osconfig.organizations.locations.global.policyOrchestrators.patch`), `projects/{project_id_or_number}/locations/global/policyOrchestrators/{orchestrator_id}` (route of `osconfig.projects.locations.global.policyOrchestrators.patch`) name other routes, not this method (see Notes). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to merge into the existing policy orchestrator. A special \["\*"\] field mask can be used to simply replace the entire resource. Otherwise, for all paths referenced in the mask, following merge rules are used: \* output only fields are ignored, \* primitive fields are replaced, \* repeated fields are replaced, \* map fields are merged key by key, \* message fields are cleared if not set in the request, otherwise they are merged recursively (in particular - message fields set to an empty message has no side effects) If field mask (or its paths) is not specified, it is automatically inferred from the request using following rules: \* primitive fields are listed, if set to a non-default value (as there is no way to distinguish between default and unset value), \* map and repeated fields are listed, \* `google.protobuf.Any` fields are listed, \* other message fields are traversed recursively. Note: implicit mask does not allow clearing fields. |

### `osconfig.folders.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/operations/{operationsId}`. |

### `osconfig.folders.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/operations/{operationsId}`. |

### `osconfig.folders.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/operations/{operationsId}`. |

### `osconfig.folders.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `osconfig.organizations.locations.global.policyOrchestrators.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name in the form of: \* `organizations/{organization_id}/locations/global` \* `folders/{folder_id}/locations/global` \* `projects/{project_id_or_number}/locations/global` Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/global`. In the text, `folders/{folder_id}/locations/global` (route of `osconfig.folders.locations.global.policyOrchestrators.create`), `projects/{project_id_or_number}/locations/global` (route of `osconfig.projects.locations.global.policyOrchestrators.create`) name other routes, not this method (see Notes). |
| `policyOrchestratorId` | query | string | yes | Required. The logical identifier of the policy orchestrator, with the following restrictions: \* Must contain only lowercase letters, numbers, and hyphens. \* Must start with a letter. \* Must be between 1-63 characters. \* Must end with a number or a letter. \* Must be unique within the parent. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `osconfig.organizations.locations.global.policyOrchestrators.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource to be deleted. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/global/policyOrchestrators/{policyOrchestratorsId}`. |
| `etag` | query | string | no | Optional. The current etag of the policy orchestrator. If an etag is provided and does not match the current etag of the policy orchestrator, deletion will be blocked and an ABORTED error will be returned. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `osconfig.organizations.locations.global.policyOrchestrators.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/global/policyOrchestrators/{policyOrchestratorsId}`. |

### `osconfig.organizations.locations.global.policyOrchestrators.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/global`. |
| `filter` | query | string | no | Optional. Filtering results |
| `orderBy` | query | string | no | Optional. Hint for how to order the results |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`GoogleCloudOsconfigV2__ListPolicyOrchestratorsResponse`); pass its value as `pageToken`. |

### `osconfig.organizations.locations.global.policyOrchestrators.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Identifier. In the following format: \* `organizations/{organization_id}/locations/global/policyOrchestrators/{orchestrator_id}` \* `folders/{folder_id}/locations/global/policyOrchestrators/{orchestrator_id}` \* `projects/{project_id_or_number}/locations/global/policyOrchestrators/{orchestrator_id}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/global/policyOrchestrators/{policyOrchestratorsId}`. In the text, `folders/{folder_id}/locations/global/policyOrchestrators/{orchestrator_id}` (route of `osconfig.folders.locations.global.policyOrchestrators.patch`), `projects/{project_id_or_number}/locations/global/policyOrchestrators/{orchestrator_id}` (route of `osconfig.projects.locations.global.policyOrchestrators.patch`) name other routes, not this method (see Notes). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to merge into the existing policy orchestrator. A special \["\*"\] field mask can be used to simply replace the entire resource. Otherwise, for all paths referenced in the mask, following merge rules are used: \* output only fields are ignored, \* primitive fields are replaced, \* repeated fields are replaced, \* map fields are merged key by key, \* message fields are cleared if not set in the request, otherwise they are merged recursively (in particular - message fields set to an empty message has no side effects) If field mask (or its paths) is not specified, it is automatically inferred from the request using following rules: \* primitive fields are listed, if set to a non-default value (as there is no way to distinguish between default and unset value), \* map and repeated fields are listed, \* `google.protobuf.Any` fields are listed, \* other message fields are traversed recursively. Note: implicit mask does not allow clearing fields. |

### `osconfig.organizations.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/operations/{operationsId}`. |

### `osconfig.organizations.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/operations/{operationsId}`. |

### `osconfig.organizations.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/operations/{operationsId}`. |

### `osconfig.organizations.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `osconfig.projects.guestPolicies.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the parent using one of the following forms: `projects/{project_number}`. |
| `guestPolicyId` | query | string | yes | Required. The logical name of the guest policy in the project with the following restrictions: \* Must contain only lowercase letters, numbers, and hyphens. \* Must start with a letter. \* Must be between 1-63 characters. \* Must end with a number or a letter. \* Must be unique within the project. |

### `osconfig.projects.guestPolicies.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the guest policy using one of the following forms: `projects/{project_number}/guestPolicies/{guest_policy_id}`. |

### `osconfig.projects.guestPolicies.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the guest policy using one of the following forms: `projects/{project_number}/guestPolicies/{guest_policy_id}`. |

### `osconfig.projects.guestPolicies.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the parent using one of the following forms: `projects/{project_number}`. |
| `pageSize` | query | integer (int32) | no | The maximum number of guest policies to return. |
| `pageToken` | query | string | no | A pagination token returned from a previous call to `ListGuestPolicies` that indicates where this listing should continue from. In the REST JSON response the field is `nextPageToken` (`ListGuestPoliciesResponse`); pass its value as `pageToken`. |

### `osconfig.projects.guestPolicies.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Unique name of the resource in this project using one of the following forms: `projects/{project_number}/guestPolicies/{guest_policy_id}`. |
| `updateMask` | query | string (google-fieldmask) | no | Field mask that controls which fields of the guest policy should be updated. |

### `osconfig.projects.locations.global.getProjectFeatureSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name specifies the URL for the ProjectFeatureSettings resource: projects/project_id/locations/global/projectFeatureSettings. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/projectFeatureSettings`. |

### `osconfig.projects.locations.global.policyOrchestrators.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name in the form of: \* `organizations/{organization_id}/locations/global` \* `folders/{folder_id}/locations/global` \* `projects/{project_id_or_number}/locations/global` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global`. In the text, `organizations/{organization_id}/locations/global` (route of `osconfig.organizations.locations.global.policyOrchestrators.create`), `folders/{folder_id}/locations/global` (route of `osconfig.folders.locations.global.policyOrchestrators.create`) name other routes, not this method (see Notes). |
| `policyOrchestratorId` | query | string | yes | Required. The logical identifier of the policy orchestrator, with the following restrictions: \* Must contain only lowercase letters, numbers, and hyphens. \* Must start with a letter. \* Must be between 1-63 characters. \* Must end with a number or a letter. \* Must be unique within the parent. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `osconfig.projects.locations.global.policyOrchestrators.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/policyOrchestrators/{policyOrchestratorsId}`. |
| `etag` | query | string | no | Optional. The current etag of the policy orchestrator. If an etag is provided and does not match the current etag of the policy orchestrator, deletion will be blocked and an ABORTED error will be returned. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `osconfig.projects.locations.global.policyOrchestrators.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/policyOrchestrators/{policyOrchestratorsId}`. |

### `osconfig.projects.locations.global.policyOrchestrators.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global`. |
| `filter` | query | string | no | Optional. Filtering results |
| `orderBy` | query | string | no | Optional. Hint for how to order the results |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`GoogleCloudOsconfigV2__ListPolicyOrchestratorsResponse`); pass its value as `pageToken`. |

### `osconfig.projects.locations.global.policyOrchestrators.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Identifier. In the following format: \* `organizations/{organization_id}/locations/global/policyOrchestrators/{orchestrator_id}` \* `folders/{folder_id}/locations/global/policyOrchestrators/{orchestrator_id}` \* `projects/{project_id_or_number}/locations/global/policyOrchestrators/{orchestrator_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/policyOrchestrators/{policyOrchestratorsId}`. In the text, `organizations/{organization_id}/locations/global/policyOrchestrators/{orchestrator_id}` (route of `osconfig.organizations.locations.global.policyOrchestrators.patch`), `folders/{folder_id}/locations/global/policyOrchestrators/{orchestrator_id}` (route of `osconfig.folders.locations.global.policyOrchestrators.patch`) name other routes, not this method (see Notes). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to merge into the existing policy orchestrator. A special \["\*"\] field mask can be used to simply replace the entire resource. Otherwise, for all paths referenced in the mask, following merge rules are used: \* output only fields are ignored, \* primitive fields are replaced, \* repeated fields are replaced, \* map fields are merged key by key, \* message fields are cleared if not set in the request, otherwise they are merged recursively (in particular - message fields set to an empty message has no side effects) If field mask (or its paths) is not specified, it is automatically inferred from the request using following rules: \* primitive fields are listed, if set to a non-default value (as there is no way to distinguish between default and unset value), \* map and repeated fields are listed, \* `google.protobuf.Any` fields are listed, \* other message fields are traversed recursively. Note: implicit mask does not allow clearing fields. |

### `osconfig.projects.locations.global.updateProjectFeatureSettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Immutable. Name specifies the URL for the ProjectFeatureSettings resource: projects/project_id/locations/global/projectFeatureSettings. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/global/projectFeatureSettings`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask that controls which fields of the ProjectFeatureSettings should be updated. |

### `osconfig.projects.locations.instanceOSPoliciesCompliances.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. API resource name for instance OS policies compliance resource. Format: `projects/{project}/locations/{location}/instanceOSPoliciesCompliances/{instance}` For `{project}`, either Compute Engine project-number or project-id can be provided. For `{instance}`, either Compute Engine VM instance-id or instance-name can be provided. |

### `osconfig.projects.locations.instanceOSPoliciesCompliances.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format: `projects/{project}/locations/{location}` For `{project}`, either Compute Engine project-number or project-id can be provided. |
| `filter` | query | string | no | If provided, this field specifies the criteria that must be met by a `InstanceOSPoliciesCompliance` API resource to be included in the response. |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. |
| `pageToken` | query | string | no | A pagination token returned from a previous call to `ListInstanceOSPoliciesCompliances` that indicates where this listing should continue from. In the REST JSON response the field is `nextPageToken` (`ListInstanceOSPoliciesCompliancesResponse`); pass its value as `pageToken`. |

### `osconfig.projects.locations.instances.inventories.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. API resource name for inventory resource. Format: `projects/{project}/locations/{location}/instances/{instance}/inventory` For `{project}`, either `project-number` or `project-id` can be provided. For `{instance}`, either Compute Engine `instance-id` or `instance-name` can be provided. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}/inventory`. |
| `view` | query | string enum | no | Optional. Inventory view indicating what information should be included in the inventory resource. If unspecified, the default view is BASIC. Values: `INVENTORY_VIEW_UNSPECIFIED`, `BASIC`, `FULL`. |

### `osconfig.projects.locations.instances.inventories.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format: `projects/{project}/locations/{location}/instances/-` For `{project}`, either `project-number` or `project-id` can be provided. |
| `filter` | query | string | no | Optional. If provided, this field specifies the criteria that must be met by a `Inventory` API resource to be included in the response. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return. |
| `pageToken` | query | string | no | Optional. A pagination token returned from a previous call to `ListInventories` that indicates where this listing should continue from. In the REST JSON response the field is `nextPageToken` (`ListInventoriesResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | Optional. Inventory view indicating what information should be included in the inventory resource. If unspecified, the default view is BASIC. Values: `INVENTORY_VIEW_UNSPECIFIED`, `BASIC`, `FULL`. |

### `osconfig.projects.locations.instances.osPolicyAssignments.reports.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. API resource name for OS policy assignment report. Format: `/projects/{project}/locations/{location}/instances/{instance}/osPolicyAssignments/{assignment}/report` For `{project}`, either `project-number` or `project-id` can be provided. For `{instance_id}`, either Compute Engine `instance-id` or `instance-name` can be provided. For `{assignment_id}`, the OSPolicyAssignment id must be provided. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}/osPolicyAssignments/{osPolicyAssignmentsId}/report`. |

### `osconfig.projects.locations.instances.osPolicyAssignments.reports.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format: `projects/{project}/locations/{location}/instances/{instance}/osPolicyAssignments/{assignment}/reports` For `{project}`, either `project-number` or `project-id` can be provided. For `{instance}`, either `instance-name`, `instance-id`, or `-` can be provided. If '-' is provided, the response will include OSPolicyAssignmentReports for all instances in the project/location. For `{assignment}`, either `assignment-id` or `-` can be provided. If '-' is provided, the response will include OSPolicyAssignmentReports for all OSPolicyAssignments in the project/location. Either {instance} or {assignment} must be `-`. For example: `projects/{project}/locations/{location}/instances/{instance}/osPolicyAssignments/-/reports` returns all reports for the instance `projects/{project}/locations/{location}/instances/-/osPolicyAssignments/{assignment-id}/reports` returns all the reports for the given assignment across all instances. `projects/{project}/locations/{location}/instances/-/osPolicyAssignments/-/reports` returns all the reports for all assignments across all instances. |
| `filter` | query | string | no | If provided, this field specifies the criteria that must be met by the `OSPolicyAssignmentReport` API resource that is included in the response. |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. |
| `pageToken` | query | string | no | A pagination token returned from a previous call to the `ListOSPolicyAssignmentReports` method that indicates where this listing should continue from. In the REST JSON response the field is `nextPageToken` (`ListOSPolicyAssignmentReportsResponse`); pass its value as `pageToken`. |

### `osconfig.projects.locations.instances.vulnerabilityReports.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. API resource name for vulnerability resource. Format: `projects/{project}/locations/{location}/instances/{instance}/vulnerabilityReport` For `{project}`, either `project-number` or `project-id` can be provided. For `{instance}`, either Compute Engine `instance-id` or `instance-name` can be provided. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/instances/{instancesId}/vulnerabilityReport`. |

### `osconfig.projects.locations.instances.vulnerabilityReports.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format: `projects/{project}/locations/{location}/instances/-` For `{project}`, either `project-number` or `project-id` can be provided. |
| `filter` | query | string | no | This field supports filtering by the severity level for the vulnerability. For a list of severity levels, see Severity levels for vulnerabilities (https://cloud.google.com/container-analysis/docs/container-scanning-overview#severity_levels_for_vulnerabilities). The filter field follows the rules described in the AIP-160 (https://google.aip.dev/160) guidelines as follows: + \*\*Filter for a specific severity type\*\*: you can list reports that contain vulnerabilities that are classified as medium by specifying `vulnerabilities.details.severity:MEDIUM`. + \*\*Filter for a range of severities\*\* : you can list reports that have vulnerabilities that are classified as critical or high by specifying `vulnerabilities.details.severity:HIGH OR vulnerabilities.details.severity:CRITICAL` |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. |
| `pageToken` | query | string | no | A pagination token returned from a previous call to `ListVulnerabilityReports` that indicates where this listing should continue from. In the REST JSON response the field is `nextPageToken` (`ListVulnerabilityReportsResponse`); pass its value as `pageToken`. |

### `osconfig.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `osconfig.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `osconfig.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `osconfig.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `osconfig.projects.locations.osPolicyAssignments.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name in the form: projects/{project}/locations/{location}. Note: Specify the zone of your VMs as the location. |
| `osPolicyAssignmentId` | query | string | yes | Required. The logical name of the OS policy assignment in the project with the following restrictions: \* Must contain only lowercase letters, numbers, and hyphens. \* Must start with a letter. \* Must be between 1-63 characters. \* Must end with a number or a letter. \* Must be unique within the project. |
| `requestId` | query | string | no | Optional. A unique identifier for this request. Restricted to 36 ASCII characters. A random UUID is recommended. This request is only idempotent if a `request_id` is provided. |

### `osconfig.projects.locations.osPolicyAssignments.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the OS policy assignment to be deleted Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/osPolicyAssignments/{osPolicyAssignmentsId}`. |
| `requestId` | query | string | no | Optional. A unique identifier for this request. Restricted to 36 ASCII characters. A random UUID is recommended. This request is only idempotent if a `request_id` is provided. |

### `osconfig.projects.locations.osPolicyAssignments.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of OS policy assignment. Format: `projects/{project}/locations/{location}/osPolicyAssignments/{os_policy_assignment}@{revisionId}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/osPolicyAssignments/{osPolicyAssignmentsId}`. |

### `osconfig.projects.locations.osPolicyAssignments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `pageSize` | query | integer (int32) | no | The maximum number of assignments to return. |
| `pageToken` | query | string | no | A pagination token returned from a previous call to `ListOSPolicyAssignments` that indicates where this listing should continue from. In the REST JSON response the field is `nextPageToken` (`ListOSPolicyAssignmentsResponse`); pass its value as `pageToken`. |

### `osconfig.projects.locations.osPolicyAssignments.listRevisions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the OS policy assignment to list revisions for. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/osPolicyAssignments/{osPolicyAssignmentsId}`. |
| `pageSize` | query | integer (int32) | no | The maximum number of revisions to return. |
| `pageToken` | query | string | no | A pagination token returned from a previous call to `ListOSPolicyAssignmentRevisions` that indicates where this listing should continue from. In the REST JSON response the field is `nextPageToken` (`ListOSPolicyAssignmentRevisionsResponse`); pass its value as `pageToken`. |

### `osconfig.projects.locations.osPolicyAssignments.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/osPolicyAssignments/{osPolicyAssignmentsId}/operations/{operationsId}`. |

### `osconfig.projects.locations.osPolicyAssignments.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/osPolicyAssignments/{osPolicyAssignmentsId}/operations/{operationsId}`. |

### `osconfig.projects.locations.osPolicyAssignments.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name. Format: `projects/{project_number}/locations/{location}/osPolicyAssignments/{os_policy_assignment_id}` This field is ignored when you create an OS policy assignment. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/osPolicyAssignments/{osPolicyAssignmentsId}`. |
| `allowMissing` | query | boolean | no | Optional. If set to true, and the OS policy assignment is not found, a new OS policy assignment will be created. In this situation, `update_mask` is ignored. |
| `requestId` | query | string | no | Optional. A unique identifier for this request. Restricted to 36 ASCII characters. A random UUID is recommended. This request is only idempotent if a `request_id` is provided. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask that controls which fields of the assignment should be updated. |

### `osconfig.projects.patchDeployments.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project to apply this patch deployment to in the form `projects/*`. |
| `patchDeploymentId` | query | string | yes | Required. A name for the patch deployment in the project. When creating a name the following rules apply: \* Must contain only lowercase letters, numbers, and hyphens. \* Must start with a letter. \* Must be between 1-63 characters. \* Must end with a number or a letter. \* Must be unique within the project. |

### `osconfig.projects.patchDeployments.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the patch deployment in the form `projects/*/patchDeployments/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/patchDeployments/{patchDeploymentsId}`. |

### `osconfig.projects.patchDeployments.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the patch deployment in the form `projects/*/patchDeployments/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/patchDeployments/{patchDeploymentsId}`. |

### `osconfig.projects.patchDeployments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the parent in the form `projects/*`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of patch deployments to return. Default is 100. |
| `pageToken` | query | string | no | Optional. A pagination token returned from a previous call to ListPatchDeployments that indicates where this listing should continue from. In the REST JSON response the field is `nextPageToken` (`ListPatchDeploymentsResponse`); pass its value as `pageToken`. |

### `osconfig.projects.patchDeployments.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Unique name for the patch deployment resource in a project. The patch deployment name is in the form: `projects/{project_id}/patchDeployments/{patch_deployment_id}`. This field is ignored when you create a new patch deployment. Format for this method (from its `flatPath`): `projects/{projectsId}/patchDeployments/{patchDeploymentsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask that controls which fields of the patch deployment should be updated. |

### `osconfig.projects.patchDeployments.pause` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the patch deployment in the form `projects/*/patchDeployments/*`. |

### `osconfig.projects.patchDeployments.resume` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the patch deployment in the form `projects/*/patchDeployments/*`. |

### `osconfig.projects.patchJobs.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the patch in the form `projects/*/patchJobs/*` Format for this method (from its `flatPath`): `projects/{projectsId}/patchJobs/{patchJobsId}`. |

### `osconfig.projects.patchJobs.execute` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project in which to run this patch in the form `projects/*` |

### `osconfig.projects.patchJobs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the patch in the form `projects/*/patchJobs/*` Format for this method (from its `flatPath`): `projects/{projectsId}/patchJobs/{patchJobsId}`. |

### `osconfig.projects.patchJobs.instanceDetails.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent for the instances are in the form of `projects/*/patchJobs/*`. |
| `filter` | query | string | no | A filter expression that filters results listed in the response. This field supports filtering results by instance zone, name, state, or `failure_reason`. |
| `pageSize` | query | integer (int32) | no | The maximum number of instance details records to return. Default is 100. |
| `pageToken` | query | string | no | A pagination token returned from a previous call that indicates where this listing should continue from. In the REST JSON response the field is `nextPageToken` (`ListPatchJobInstanceDetailsResponse`); pass its value as `pageToken`. |

### `osconfig.projects.patchJobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. In the form of `projects/*` |
| `filter` | query | string | no | If provided, this field specifies the criteria that must be met by patch jobs to be included in the response. Currently, filtering is only available on the patch_deployment field. |
| `pageSize` | query | integer (int32) | no | The maximum number of instance status to return. |
| `pageToken` | query | string | no | A pagination token returned from a previous call that indicates where this listing should continue from. In the REST JSON response the field is `nextPageToken` (`ListPatchJobsResponse`); pass its value as `pageToken`. |

### `osconfig.projects.zones.instances.lookupEffectiveGuestPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `instance` | path | string | yes | Required. The VM instance whose policies are being looked up. Format for this method (from its `flatPath`): `projects/{projectsId}/zones/{zonesId}/instances/{instancesId}`. |

## Notes

- Generated from the Discovery document(s) v2, v1, v2beta, v1beta, v1alpha of `osconfig` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/osconfig.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v2 (revision 20261022) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/osconfig.v2.json, v1 (revision 20261022) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/osconfig.v1.json, v2beta (revision 20261022) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/osconfig.v2beta.json, v1beta (revision 20261022) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/osconfig.v1beta.json, v1alpha (revision 20261022) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/osconfig.v1alpha.json). Resources on this page: folders, organizations, projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/osconfig/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Deprecated methods (`deprecated: true` in Discovery): `osconfig.projects.locations.instanceOSPoliciesCompliances.get`, `osconfig.projects.locations.instanceOSPoliciesCompliances.list`. Avoid them in new code.
- Corrected from the Discovery document: the description of `osconfig.projects.locations.global.policyOrchestrators.create` is "Creates a new policy orchestrator under the given project resource. `name` field of the given orchestrator are ignored and instead replaced by a product of `parent` and `policy_orchestrator_id`. Orchestrator state field might be only set to `ACTIVE`, `STOPPED` or omitted (in which case, the created resource will be in `ACTIVE` state anyway).", but the path pattern of `parent` is `^projects/[^/]+/locations/global$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `osconfig.projects.locations.global.policyOrchestrators.list` is "Lists the policy orchestrators under the given parent project resource.", but the path pattern of `parent` is `^projects/[^/]+/locations/global$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Regional endpoints: the Discovery documents (`osconfig` v2 revision 20261022, v1 revision 20261022, v2beta revision 20261022, v1beta revision 20261022, v1alpha revision 20261022) each list 49 endpoints of the form `https://osconfig.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `asia-southeast3`, `asia-southeast4`, `australia-southeast1`, `australia-southeast2`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west15`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `northamerica-south1`, `southamerica-east1`, `southamerica-west1`, `us-central1`, `us-central2`, `us-central6`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`, `us-west8`. The method URLs above use the global host `https://osconfig.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://osconfig.africa-south1.rep.googleapis.com/`) and keep the path.
- Corrected from the official docs (the Discovery text above is verbatim): the `parent` of `osconfig.projects.locations.instances.osPolicyAssignments.reports.list` is described with a trailing `/reports`, but its Discovery path pattern is `projects/[^/]+/locations/[^/]+/instances/[^/]+/osPolicyAssignments/[^/]+` and the method path `v1/{+parent}/reports` adds `/reports` itself; pass `projects/{project}/locations/{location}/instances/{instance}/osPolicyAssignments/{assignment}` (`-` is accepted for `{instance}` and `{assignment}` as described).
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Source: https://osconfig.googleapis.com/$discovery/rest?version=v2, https://osconfig.googleapis.com/$discovery/rest?version=v1, https://osconfig.googleapis.com/$discovery/rest?version=v2beta, https://osconfig.googleapis.com/$discovery/rest?version=v1beta, https://osconfig.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
