---
source: https://gkeonprem.googleapis.com/$discovery/rest?version=v1
---

# GKE On-Prem API REST API (gkeonprem)

## Signature / Usage

Base URL: `https://gkeonprem.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `gkeonprem.projects.locations.bareMetalAdminClusters.create`

- Versions: v1
- `POST https://gkeonprem.googleapis.com/v1/{+parent}/bareMetalAdminClusters`
- Creates a new bare metal admin cluster in a given project and location. The API needs to be combined with creating a bootstrap cluster to work. See: https://cloud.google.com/anthos/clusters/docs/bare-metal/latest/installing/creating-clusters/create-admin-cluster-api#prepare_bootstrap_environment
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `BareMetalAdminCluster`; Response: `Operation`

### `gkeonprem.projects.locations.bareMetalAdminClusters.enroll`

- Versions: v1
- `POST https://gkeonprem.googleapis.com/v1/{+parent}/bareMetalAdminClusters:enroll`
- Enrolls an existing bare metal admin cluster to the Anthos On-Prem API within a given project and location. Through enrollment, an existing admin cluster will become Anthos On-Prem API managed. The corresponding GCP resources will be created and all future modifications to the cluster will be expected to be performed through the API.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `EnrollBareMetalAdminClusterRequest`; Response: `Operation`

### `gkeonprem.projects.locations.bareMetalAdminClusters.get`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+name}`
- Gets details of a single bare metal admin cluster.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `BareMetalAdminCluster`

### `gkeonprem.projects.locations.bareMetalAdminClusters.getIamPolicy`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `gkeonprem.projects.locations.bareMetalAdminClusters.list`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+parent}/bareMetalAdminClusters`
- Lists bare metal admin clusters in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListBareMetalAdminClustersResponse`

### `gkeonprem.projects.locations.bareMetalAdminClusters.operations.get`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `gkeonprem.projects.locations.bareMetalAdminClusters.operations.list`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `gkeonprem.projects.locations.bareMetalAdminClusters.patch`

- Versions: v1
- `PATCH https://gkeonprem.googleapis.com/v1/{+name}`
- Updates the parameters of a single bare metal admin cluster.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `BareMetalAdminCluster`; Response: `Operation`

### `gkeonprem.projects.locations.bareMetalAdminClusters.queryVersionConfig`

- Versions: v1
- `POST https://gkeonprem.googleapis.com/v1/{+parent}/bareMetalAdminClusters:queryVersionConfig`
- Queries the bare metal admin cluster version config.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `QueryBareMetalAdminVersionConfigResponse`

### `gkeonprem.projects.locations.bareMetalAdminClusters.setIamPolicy`

- Versions: v1
- `POST https://gkeonprem.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `gkeonprem.projects.locations.bareMetalAdminClusters.testIamPermissions`

- Versions: v1
- `POST https://gkeonprem.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `gkeonprem.projects.locations.bareMetalAdminClusters.unenroll`

- Versions: v1
- `DELETE https://gkeonprem.googleapis.com/v1/{+name}:unenroll`
- Unenrolls an existing bare metal admin cluster from the Anthos On-Prem API within a given project and location. Unenrollment removes the Cloud reference to the cluster without modifying the underlying OnPrem Resources. Clusters will continue to run; however, they will no longer be accessible through the Anthos On-Prem API or its clients.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `gkeonprem.projects.locations.bareMetalClusters.bareMetalNodePools.create`

- Versions: v1
- `POST https://gkeonprem.googleapis.com/v1/{+parent}/bareMetalNodePools`
- Creates a new bare metal node pool in the parent `projects/{projectsId}/locations/{locationsId}/bareMetalClusters/{bareMetalClustersId}`, location and Bare Metal cluster. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `BareMetalNodePool`; Response: `Operation`

### `gkeonprem.projects.locations.bareMetalClusters.bareMetalNodePools.delete`

- Versions: v1
- `DELETE https://gkeonprem.googleapis.com/v1/{+name}`
- Deletes a single bare metal node pool.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `gkeonprem.projects.locations.bareMetalClusters.bareMetalNodePools.enroll`

- Versions: v1
- `POST https://gkeonprem.googleapis.com/v1/{+parent}/bareMetalNodePools:enroll`
- Enrolls an existing bare metal node pool to the Anthos On-Prem API within a given project and location. Through enrollment, an existing node pool will become Anthos On-Prem API managed. The corresponding GCP resources will be created.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `EnrollBareMetalNodePoolRequest`; Response: `Operation`

### `gkeonprem.projects.locations.bareMetalClusters.bareMetalNodePools.get`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+name}`
- Gets details of a single bare metal node pool.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `BareMetalNodePool`

### `gkeonprem.projects.locations.bareMetalClusters.bareMetalNodePools.getIamPolicy`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `gkeonprem.projects.locations.bareMetalClusters.bareMetalNodePools.list`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+parent}/bareMetalNodePools`
- Lists bare metal node pools in the parent `projects/{projectsId}/locations/{locationsId}/bareMetalClusters/{bareMetalClustersId}`, location and bare metal cluster. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListBareMetalNodePoolsResponse`

### `gkeonprem.projects.locations.bareMetalClusters.bareMetalNodePools.operations.get`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `gkeonprem.projects.locations.bareMetalClusters.bareMetalNodePools.operations.list`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `gkeonprem.projects.locations.bareMetalClusters.bareMetalNodePools.patch`

- Versions: v1
- `PATCH https://gkeonprem.googleapis.com/v1/{+name}`
- Updates the parameters of a single bare metal node pool.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `BareMetalNodePool`; Response: `Operation`

### `gkeonprem.projects.locations.bareMetalClusters.bareMetalNodePools.setIamPolicy`

- Versions: v1
- `POST https://gkeonprem.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `gkeonprem.projects.locations.bareMetalClusters.bareMetalNodePools.testIamPermissions`

- Versions: v1
- `POST https://gkeonprem.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `gkeonprem.projects.locations.bareMetalClusters.bareMetalNodePools.unenroll`

- Versions: v1
- `DELETE https://gkeonprem.googleapis.com/v1/{+name}:unenroll`
- Unenrolls a bare metal node pool from Anthos On-Prem API.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `gkeonprem.projects.locations.bareMetalClusters.create`

- Versions: v1
- `POST https://gkeonprem.googleapis.com/v1/{+parent}/bareMetalClusters`
- Creates a new bare metal cluster in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `BareMetalCluster`; Response: `Operation`

### `gkeonprem.projects.locations.bareMetalClusters.delete`

- Versions: v1
- `DELETE https://gkeonprem.googleapis.com/v1/{+name}`
- Deletes a single bare metal Cluster.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `gkeonprem.projects.locations.bareMetalClusters.enroll`

- Versions: v1
- `POST https://gkeonprem.googleapis.com/v1/{+parent}/bareMetalClusters:enroll`
- Enrolls an existing bare metal user cluster and its node pools to the Anthos On-Prem API within a given project and location. Through enrollment, an existing cluster will become Anthos On-Prem API managed. The corresponding GCP resources will be created and all future modifications to the cluster and/or its node pools will be expected to be performed through the API.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `EnrollBareMetalClusterRequest`; Response: `Operation`

### `gkeonprem.projects.locations.bareMetalClusters.get`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+name}`
- Gets details of a single bare metal Cluster.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `BareMetalCluster`

### `gkeonprem.projects.locations.bareMetalClusters.getIamPolicy`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `gkeonprem.projects.locations.bareMetalClusters.list`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+parent}/bareMetalClusters`
- Lists bare metal clusters in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListBareMetalClustersResponse`

### `gkeonprem.projects.locations.bareMetalClusters.operations.get`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `gkeonprem.projects.locations.bareMetalClusters.operations.list`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `gkeonprem.projects.locations.bareMetalClusters.patch`

- Versions: v1
- `PATCH https://gkeonprem.googleapis.com/v1/{+name}`
- Updates the parameters of a single bare metal Cluster.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `BareMetalCluster`; Response: `Operation`

### `gkeonprem.projects.locations.bareMetalClusters.queryVersionConfig`

- Versions: v1
- `POST https://gkeonprem.googleapis.com/v1/{+parent}/bareMetalClusters:queryVersionConfig`
- Queries the bare metal user cluster version config.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `QueryBareMetalVersionConfigResponse`

### `gkeonprem.projects.locations.bareMetalClusters.setIamPolicy`

- Versions: v1
- `POST https://gkeonprem.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `gkeonprem.projects.locations.bareMetalClusters.testIamPermissions`

- Versions: v1
- `POST https://gkeonprem.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `gkeonprem.projects.locations.bareMetalClusters.unenroll`

- Versions: v1
- `DELETE https://gkeonprem.googleapis.com/v1/{+name}:unenroll`
- Unenrolls an existing bare metal user cluster and its node pools from the Anthos On-Prem API within a given project and location. Unenrollment removes the Cloud reference to the cluster without modifying the underlying OnPrem Resources. Clusters and node pools will continue to run; however, they will no longer be accessible through the Anthos On-Prem API or its clients.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `gkeonprem.projects.locations.get`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `gkeonprem.projects.locations.list`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `gkeonprem.projects.locations.operations.cancel`

- Versions: v1
- `POST https://gkeonprem.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `gkeonprem.projects.locations.operations.delete`

- Versions: v1
- `DELETE https://gkeonprem.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `gkeonprem.projects.locations.operations.get`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `gkeonprem.projects.locations.operations.list`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `gkeonprem.projects.locations.vmwareAdminClusters.create`

- Versions: v1
- `POST https://gkeonprem.googleapis.com/v1/{+parent}/vmwareAdminClusters`
- Creates a new VMware admin cluster in a given project and location. The API needs to be combined with creating a bootstrap cluster to work.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `VmwareAdminCluster`; Response: `Operation`

### `gkeonprem.projects.locations.vmwareAdminClusters.enroll`

- Versions: v1
- `POST https://gkeonprem.googleapis.com/v1/{+parent}/vmwareAdminClusters:enroll`
- Enrolls an existing VMware admin cluster to the Anthos On-Prem API within a given project and location. Through enrollment, an existing admin cluster will become Anthos On-Prem API managed. The corresponding GCP resources will be created and all future modifications to the cluster will be expected to be performed through the API.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `EnrollVmwareAdminClusterRequest`; Response: `Operation`

### `gkeonprem.projects.locations.vmwareAdminClusters.get`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+name}`
- Gets details of a single VMware admin cluster.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `VmwareAdminCluster`

### `gkeonprem.projects.locations.vmwareAdminClusters.getIamPolicy`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `gkeonprem.projects.locations.vmwareAdminClusters.list`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+parent}/vmwareAdminClusters`
- Lists VMware admin clusters in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListVmwareAdminClustersResponse`

### `gkeonprem.projects.locations.vmwareAdminClusters.operations.get`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `gkeonprem.projects.locations.vmwareAdminClusters.operations.list`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `gkeonprem.projects.locations.vmwareAdminClusters.patch`

- Versions: v1
- `PATCH https://gkeonprem.googleapis.com/v1/{+name}`
- Updates the parameters of a single VMware admin cluster.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `VmwareAdminCluster`; Response: `Operation`

### `gkeonprem.projects.locations.vmwareAdminClusters.setIamPolicy`

- Versions: v1
- `POST https://gkeonprem.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `gkeonprem.projects.locations.vmwareAdminClusters.testIamPermissions`

- Versions: v1
- `POST https://gkeonprem.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `gkeonprem.projects.locations.vmwareAdminClusters.unenroll`

- Versions: v1
- `DELETE https://gkeonprem.googleapis.com/v1/{+name}:unenroll`
- Unenrolls an existing VMware admin cluster from the Anthos On-Prem API within a given project and location. Unenrollment removes the Cloud reference to the cluster without modifying the underlying OnPrem Resources. Clusters will continue to run; however, they will no longer be accessible through the Anthos On-Prem API or its clients.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `gkeonprem.projects.locations.vmwareClusters.create`

- Versions: v1
- `POST https://gkeonprem.googleapis.com/v1/{+parent}/vmwareClusters`
- Creates a new VMware user cluster in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `VmwareCluster`; Response: `Operation`

### `gkeonprem.projects.locations.vmwareClusters.delete`

- Versions: v1
- `DELETE https://gkeonprem.googleapis.com/v1/{+name}`
- Deletes a single VMware Cluster.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `gkeonprem.projects.locations.vmwareClusters.enroll`

- Versions: v1
- `POST https://gkeonprem.googleapis.com/v1/{+parent}/vmwareClusters:enroll`
- Enrolls an existing VMware user cluster and its node pools to the Anthos On-Prem API within a given project and location. Through enrollment, an existing cluster will become Anthos On-Prem API managed. The corresponding GCP resources will be created and all future modifications to the cluster and/or its node pools will be expected to be performed through the API.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `EnrollVmwareClusterRequest`; Response: `Operation`

### `gkeonprem.projects.locations.vmwareClusters.get`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+name}`
- Gets details of a single VMware Cluster.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `VmwareCluster`

### `gkeonprem.projects.locations.vmwareClusters.getIamPolicy`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `gkeonprem.projects.locations.vmwareClusters.list`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+parent}/vmwareClusters`
- Lists VMware Clusters in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListVmwareClustersResponse`

### `gkeonprem.projects.locations.vmwareClusters.operations.get`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `gkeonprem.projects.locations.vmwareClusters.operations.list`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `gkeonprem.projects.locations.vmwareClusters.patch`

- Versions: v1
- `PATCH https://gkeonprem.googleapis.com/v1/{+name}`
- Updates the parameters of a single VMware cluster.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `VmwareCluster`; Response: `Operation`

### `gkeonprem.projects.locations.vmwareClusters.queryVersionConfig`

- Versions: v1
- `POST https://gkeonprem.googleapis.com/v1/{+parent}/vmwareClusters:queryVersionConfig`
- Queries the VMware user cluster version config.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `QueryVmwareVersionConfigResponse`

### `gkeonprem.projects.locations.vmwareClusters.setIamPolicy`

- Versions: v1
- `POST https://gkeonprem.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `gkeonprem.projects.locations.vmwareClusters.testIamPermissions`

- Versions: v1
- `POST https://gkeonprem.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `gkeonprem.projects.locations.vmwareClusters.unenroll`

- Versions: v1
- `DELETE https://gkeonprem.googleapis.com/v1/{+name}:unenroll`
- Unenrolls an existing VMware user cluster and its node pools from the Anthos On-Prem API within a given project and location. Unenrollment removes the Cloud reference to the cluster without modifying the underlying OnPrem Resources. Clusters and node pools will continue to run; however, they will no longer be accessible through the Anthos On-Prem API or UI.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `gkeonprem.projects.locations.vmwareClusters.vmwareNodePools.create`

- Versions: v1
- `POST https://gkeonprem.googleapis.com/v1/{+parent}/vmwareNodePools`
- Creates a new VMware node pool in the parent `projects/{projectsId}/locations/{locationsId}/vmwareClusters/{vmwareClustersId}`, location and VMWare cluster. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `VmwareNodePool`; Response: `Operation`

### `gkeonprem.projects.locations.vmwareClusters.vmwareNodePools.delete`

- Versions: v1
- `DELETE https://gkeonprem.googleapis.com/v1/{+name}`
- Deletes a single VMware node pool.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `gkeonprem.projects.locations.vmwareClusters.vmwareNodePools.enroll`

- Versions: v1
- `POST https://gkeonprem.googleapis.com/v1/{+parent}/vmwareNodePools:enroll`
- Enrolls a VMware node pool to Anthos On-Prem API
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `EnrollVmwareNodePoolRequest`; Response: `Operation`

### `gkeonprem.projects.locations.vmwareClusters.vmwareNodePools.get`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+name}`
- Gets details of a single VMware node pool.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `VmwareNodePool`

### `gkeonprem.projects.locations.vmwareClusters.vmwareNodePools.getIamPolicy`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Policy`

### `gkeonprem.projects.locations.vmwareClusters.vmwareNodePools.list`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+parent}/vmwareNodePools`
- Lists VMware node pools in the parent `projects/{projectsId}/locations/{locationsId}/vmwareClusters/{vmwareClustersId}`, location and VMWare cluster. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListVmwareNodePoolsResponse`

### `gkeonprem.projects.locations.vmwareClusters.vmwareNodePools.operations.get`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `gkeonprem.projects.locations.vmwareClusters.vmwareNodePools.operations.list`

- Versions: v1
- `GET https://gkeonprem.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `gkeonprem.projects.locations.vmwareClusters.vmwareNodePools.patch`

- Versions: v1
- `PATCH https://gkeonprem.googleapis.com/v1/{+name}`
- Updates the parameters of a single VMware node pool.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `VmwareNodePool`; Response: `Operation`

### `gkeonprem.projects.locations.vmwareClusters.vmwareNodePools.setIamPolicy`

- Versions: v1
- `POST https://gkeonprem.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `gkeonprem.projects.locations.vmwareClusters.vmwareNodePools.testIamPermissions`

- Versions: v1
- `POST https://gkeonprem.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `gkeonprem.projects.locations.vmwareClusters.vmwareNodePools.unenroll`

- Versions: v1
- `DELETE https://gkeonprem.googleapis.com/v1/{+name}:unenroll`
- Unenrolls a VMware node pool to Anthos On-Prem API
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### Example request

Generated from the Discovery entry of `gkeonprem.projects.locations.bareMetalAdminClusters.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/bareMetalAdminClusters/BARE_METAL_ADMIN_CLUSTER HTTP/1.1
Host: gkeonprem.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `gkeonprem.projects.locations.bareMetalAdminClusters.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the project and location where the cluster is created in. Format: "projects/{project}/locations/{location}" |
| `allowPreflightFailure` | query | boolean | no | Optional. If set to true, CLM will force CCFE to persist the cluster resource in RMS when the creation fails during standalone preflight checks. In that case the subsequent create call will fail with "cluster already exists" error and hence a update cluster is required to fix the cluster. |
| `bareMetalAdminClusterId` | query | string | yes | Required. User provided identifier that is used as part of the resource name; must conform to RFC-1034 and additionally restrict to lower-cased letters. This comes out roughly to: /^a-z+\[a-z0-9\]$/ |
| `validateOnly` | query | boolean | no | Validate the request without actually doing any updates. |

### `gkeonprem.projects.locations.bareMetalAdminClusters.enroll` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the project and location where the cluster is enrolled in. Format: "projects/{project}/locations/{location}" |

### `gkeonprem.projects.locations.bareMetalAdminClusters.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the bare metal admin cluster to get. Format: "projects/{project}/locations/{location}/bareMetalAdminClusters/{bare_metal_admin_cluster}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/bareMetalAdminClusters/{bareMetalAdminClustersId}`. |
| `allowMissing` | query | boolean | no | Optional. If true, return BareMetal Admin Cluster including the one that only exists in RMS. |
| `view` | query | string enum | no | View for bare metal admin cluster. When `BASIC` is specified, only the cluster resource name and membership are returned. The default/unset value `CLUSTER_VIEW_UNSPECIFIED` is the same as \`FULL', which returns the complete cluster configuration details. Values: `CLUSTER_VIEW_UNSPECIFIED`, `BASIC`, `FULL`. |

### `gkeonprem.projects.locations.bareMetalAdminClusters.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/bareMetalAdminClusters/{bareMetalAdminClustersId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `gkeonprem.projects.locations.bareMetalAdminClusters.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the project and location where the clusters are listed in. Format: "projects/{project}/locations/{location}" |
| `allowMissing` | query | boolean | no | Optional. If true, return list of BareMetal Admin Clusters including the ones that only exists in RMS. |
| `pageSize` | query | integer (int32) | no | Requested page size. Server may return fewer items than requested. If unspecified, at most 50 clusters will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListBareMetalAdminClustersResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | View for bare metal admin clusters. When `BASIC` is specified, only the admin cluster resource name and membership are returned. The default/unset value `CLUSTER_VIEW_UNSPECIFIED` is the same as \`FULL', which returns the complete admin cluster configuration details. Values: `CLUSTER_VIEW_UNSPECIFIED`, `BASIC`, `FULL`. |

### `gkeonprem.projects.locations.bareMetalAdminClusters.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/bareMetalAdminClusters/{bareMetalAdminClustersId}/operations/{operationsId}`. |

### `gkeonprem.projects.locations.bareMetalAdminClusters.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/bareMetalAdminClusters/{bareMetalAdminClustersId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `gkeonprem.projects.locations.bareMetalAdminClusters.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The bare metal admin cluster resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/bareMetalAdminClusters/{bareMetalAdminClustersId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the BareMetalAdminCluster resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all populated fields in the BareMetalAdminCluster message will be updated. Empty fields will be ignored unless a field mask is used. |
| `validateOnly` | query | boolean | no | Validate the request without actually doing any updates. |

### `gkeonprem.projects.locations.bareMetalAdminClusters.queryVersionConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the project and location to query for version config. Format: "projects/{project}/locations/{location}" |
| `upgradeConfig.clusterName` | query | string | no | The admin cluster resource name. This is the full resource name of the admin cluster resource. Format: "projects/{project}/locations/{location}/bareMetalAdminClusters/{bare_metal_admin_cluster}" |

### `gkeonprem.projects.locations.bareMetalAdminClusters.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/bareMetalAdminClusters/{bareMetalAdminClustersId}`. |

### `gkeonprem.projects.locations.bareMetalAdminClusters.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/bareMetalAdminClusters/{bareMetalAdminClustersId}`. |

### `gkeonprem.projects.locations.bareMetalAdminClusters.unenroll` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the bare metal admin cluster to be unenrolled. Format: "projects/{project}/locations/{location}/bareMetalAdminClusters/{cluster}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/bareMetalAdminClusters/{bareMetalAdminClustersId}`. |
| `allowMissing` | query | boolean | no | If set to true, and the bare metal admin cluster is not found, the request will succeed but no action will be taken on the server and return a completed LRO. |
| `etag` | query | string | no | The current etag of the bare metal admin cluster. If an etag is provided and does not match the current etag of the cluster, deletion will be blocked and an ABORTED error will be returned. |
| `ignoreErrors` | query | boolean | no | If set to true, the unenrollment of a bare metal admin cluster resource will succeed even if errors occur during unenrollment. This parameter can be used when you want to unenroll admin cluster resource and the on-prem admin cluster is disconnected / unreachable. WARNING: Using this parameter when your admin cluster still exists may result in a deleted GCP admin cluster but existing resourcelink in on-prem admin cluster and membership. |
| `validateOnly` | query | boolean | no | Validate the request without actually doing any updates. |

### `gkeonprem.projects.locations.bareMetalClusters.bareMetalNodePools.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where this node pool will be created. projects/{project}/locations/{location}/bareMetalClusters/{cluster} |
| `bareMetalNodePoolId` | query | string | no | The ID to use for the node pool, which will become the final component of the node pool's resource name. This value must be up to 63 characters, and valid characters are /a-z-/. The value must not be permitted to be a UUID (or UUID-like: anything matching /^\[0-9a-f\]{8}(-\[0-9a-f\]{4}){3}-\[0-9a-f\]{12}$/i). |
| `validateOnly` | query | boolean | no | If set, only validate the request, but do not actually create the node pool. |

### `gkeonprem.projects.locations.bareMetalClusters.bareMetalNodePools.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the node pool to delete. Format: projects/{project}/locations/{location}/bareMetalClusters/{cluster}/bareMetalNodePools/{nodepool} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/bareMetalClusters/{bareMetalClustersId}/bareMetalNodePools/{bareMetalNodePoolsId}`. |
| `allowMissing` | query | boolean | no | If set to true, and the bare metal node pool is not found, the request will succeed but no action will be taken on the server and return a completed LRO. |
| `etag` | query | string | no | The current etag of the BareMetalNodePool. If an etag is provided and does not match the current etag of the node pool, deletion will be blocked and an ABORTED error will be returned. |
| `ignoreErrors` | query | boolean | no | If set to true, the deletion of a bare metal node pool resource will succeed even if errors occur during deletion. This parameter can be used when you want to delete GCP's node pool resource and you've already deleted the on-prem admin cluster that hosted your node pool. WARNING: Using this parameter when your user cluster still exists may result in a deleted GCP node pool but an existing on-prem node pool. |
| `validateOnly` | query | boolean | no | If set, only validate the request, but do not actually delete the node pool. |

### `gkeonprem.projects.locations.bareMetalClusters.bareMetalNodePools.enroll` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where this node pool will be created. projects/{project}/locations/{location}/bareMetalClusters/{cluster} |

### `gkeonprem.projects.locations.bareMetalClusters.bareMetalNodePools.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the node pool to retrieve. projects/{project}/locations/{location}/bareMetalClusters/{cluster}/bareMetalNodePools/{nodepool} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/bareMetalClusters/{bareMetalClustersId}/bareMetalNodePools/{bareMetalNodePoolsId}`. |
| `view` | query | string enum | no | View for bare metal node pool. When `BASIC` is specified, only the node pool resource name is returned. The default/unset value `NODE_POOL_VIEW_UNSPECIFIED` is the same as \`FULL', which returns the complete node pool configuration details. Values: `NODE_POOL_VIEW_UNSPECIFIED`, `BASIC`, `FULL`. |

### `gkeonprem.projects.locations.bareMetalClusters.bareMetalNodePools.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/bareMetalClusters/{bareMetalClustersId}/bareMetalNodePools/{bareMetalNodePoolsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `gkeonprem.projects.locations.bareMetalClusters.bareMetalNodePools.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of node pools. Format: projects/{project}/locations/{location}/bareMetalClusters/{bareMetalCluster} |
| `pageSize` | query | integer (int32) | no | The maximum number of node pools to return. The service may return fewer than this value. If unspecified, at most 50 node pools will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | A page token, received from a previous `ListBareMetalNodePools` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListBareMetalNodePools` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListBareMetalNodePoolsResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | View for bare metal node pools. When `BASIC` is specified, only the node pool resource name is returned. The default/unset value `NODE_POOL_VIEW_UNSPECIFIED` is the same as \`FULL', which returns the complete node pool configuration details. Values: `NODE_POOL_VIEW_UNSPECIFIED`, `BASIC`, `FULL`. |

### `gkeonprem.projects.locations.bareMetalClusters.bareMetalNodePools.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/bareMetalClusters/{bareMetalClustersId}/bareMetalNodePools/{bareMetalNodePoolsId}/operations/{operationsId}`. |

### `gkeonprem.projects.locations.bareMetalClusters.bareMetalNodePools.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/bareMetalClusters/{bareMetalClustersId}/bareMetalNodePools/{bareMetalNodePoolsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `gkeonprem.projects.locations.bareMetalClusters.bareMetalNodePools.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The bare metal node pool resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/bareMetalClusters/{bareMetalClustersId}/bareMetalNodePools/{bareMetalNodePoolsId}`. |
| `allowMissing` | query | boolean | no | If set to true, and the bare metal node pool is not found, the request will create a new bare metal node pool with the provided configuration. The user must have both create and update permission to call Update with allow_missing set to true. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the BareMetalNodePool resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all populated fields in the BareMetalNodePool message will be updated. Empty fields will be ignored unless a field mask is used. |
| `validateOnly` | query | boolean | no | Validate the request without actually doing any updates. |

### `gkeonprem.projects.locations.bareMetalClusters.bareMetalNodePools.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/bareMetalClusters/{bareMetalClustersId}/bareMetalNodePools/{bareMetalNodePoolsId}`. |

### `gkeonprem.projects.locations.bareMetalClusters.bareMetalNodePools.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/bareMetalClusters/{bareMetalClustersId}/bareMetalNodePools/{bareMetalNodePoolsId}`. |

### `gkeonprem.projects.locations.bareMetalClusters.bareMetalNodePools.unenroll` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the node pool to unenroll. Format: projects/{project}/locations/{location}/bareMetalClusters/{cluster}/bareMetalNodePools/{nodepool} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/bareMetalClusters/{bareMetalClustersId}/bareMetalNodePools/{bareMetalNodePoolsId}`. |
| `allowMissing` | query | boolean | no | If set to true, and the bare metal node pool is not found, the request will succeed but no action will be taken on the server and return a completed LRO. |
| `etag` | query | string | no | The current etag of the bare metal node pool. If an etag is provided and does not match the current etag of node pool, deletion will be blocked and an ABORTED error will be returned. |
| `validateOnly` | query | boolean | no | If set, only validate the request, but do not actually unenroll the node pool. |

### `gkeonprem.projects.locations.bareMetalClusters.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the project and location where the cluster is created in. Format: "projects/{project}/locations/{location}" |
| `allowPreflightFailure` | query | boolean | no | Optional. If set to true, CLM will force CCFE to persist the cluster resource in RMS when the creation fails during standalone preflight checks. In that case the subsequent create call will fail with "cluster already exists" error and hence a update cluster is required to fix the cluster. |
| `bareMetalClusterId` | query | string | yes | Required. User provided identifier that is used as part of the resource name; must conform to RFC-1034 and additionally restrict to lower-cased letters. This comes out roughly to: /^a-z+\[a-z0-9\]$/ |
| `validateOnly` | query | boolean | no | Validate the request without actually doing any updates. |

### `gkeonprem.projects.locations.bareMetalClusters.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the bare metal user cluster to be deleted. Format: "projects/{project}/locations/{location}/bareMetalClusters/{bare_metal_cluster}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/bareMetalClusters/{bareMetalClustersId}`. |
| `allowMissing` | query | boolean | no | If set to true, and the bare metal cluster is not found, the request will succeed but no action will be taken on the server and return a completed LRO. |
| `etag` | query | string | no | The current etag of the bare metal Cluster. If an etag is provided and does not match the current etag of the cluster, deletion will be blocked and an ABORTED error will be returned. |
| `force` | query | boolean | no | If set to true, any node pools from the cluster will also be deleted. |
| `ignoreErrors` | query | boolean | no | If set to true, the deletion of a bare metal user cluster resource will succeed even if errors occur during deletion. This parameter can be used when you want to delete GCP's cluster resource and the on-prem admin cluster that hosts your user cluster is disconnected / unreachable or deleted. WARNING: Using this parameter when your user cluster still exists may result in a deleted GCP user cluster but an existing on-prem user cluster. |
| `validateOnly` | query | boolean | no | Validate the request without actually doing any updates. |

### `gkeonprem.projects.locations.bareMetalClusters.enroll` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the project and location where the cluster is enrolled in. Format: "projects/{project}/locations/{location}" |

### `gkeonprem.projects.locations.bareMetalClusters.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the bare metal user cluster to get. Format: "projects/{project}/locations/{location}/bareMetalClusters/{bare_metal_cluster}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/bareMetalClusters/{bareMetalClustersId}`. |
| `allowMissing` | query | boolean | no | Optional. If true, return BareMetal Cluster including the one that only exists in RMS. |
| `view` | query | string enum | no | View for bare metal user cluster. When `BASIC` is specified, only the cluster resource name and admin cluster membership are returned. The default/unset value `CLUSTER_VIEW_UNSPECIFIED` is the same as \`FULL', which returns the complete cluster configuration details. Values: `CLUSTER_VIEW_UNSPECIFIED`, `BASIC`, `FULL`. |

### `gkeonprem.projects.locations.bareMetalClusters.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/bareMetalClusters/{bareMetalClustersId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `gkeonprem.projects.locations.bareMetalClusters.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the project and location where the clusters are listed in. Format: "projects/{project}/locations/{location}" |
| `allowMissing` | query | boolean | no | Optional. If true, return list of BareMetal Clusters including the ones that only exists in RMS. |
| `filter` | query | string | no | A resource filtering expression following https://google.aip.dev/160. When non-empty, only resource's whose attributes field matches the filter are returned. |
| `pageSize` | query | integer (int32) | no | Requested page size. Server may return fewer items than requested. If unspecified, at most 50 clusters will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListBareMetalClustersResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | View for bare metal Clusters. When `BASIC` is specified, only the cluster resource name and admin cluster membership are returned. The default/unset value `CLUSTER_VIEW_UNSPECIFIED` is the same as \`FULL', which returns the complete cluster configuration details. Values: `CLUSTER_VIEW_UNSPECIFIED`, `BASIC`, `FULL`. |

### `gkeonprem.projects.locations.bareMetalClusters.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/bareMetalClusters/{bareMetalClustersId}/operations/{operationsId}`. |

### `gkeonprem.projects.locations.bareMetalClusters.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/bareMetalClusters/{bareMetalClustersId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `gkeonprem.projects.locations.bareMetalClusters.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The bare metal user cluster resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/bareMetalClusters/{bareMetalClustersId}`. |
| `allowMissing` | query | boolean | no | If set to true, and the bare metal cluster is not found, the request will create a new bare metal cluster with the provided configuration. The user must have both create and update permission to call Update with allow_missing set to true. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the BareMetalCluster resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all populated fields in the BareMetalCluster message will be updated. Empty fields will be ignored unless a field mask is used. |
| `validateOnly` | query | boolean | no | Validate the request without actually doing any updates. |

### `gkeonprem.projects.locations.bareMetalClusters.queryVersionConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the project and location to query for version config. Format: "projects/{project}/locations/{location}" |
| `createConfig.adminClusterMembership` | query | string | no | The admin cluster membership. This is the full resource name of the admin cluster's fleet membership. Format: "projects/{project}/locations/{location}/memberships/{membership}" |
| `createConfig.adminClusterName` | query | string | no | The admin cluster resource name. This is the full resource name of the admin cluster resource. Format: "projects/{project}/locations/{location}/bareMetalAdminClusters/{bare_metal_admin_cluster}" |
| `upgradeConfig.clusterName` | query | string | no | The user cluster resource name. This is the full resource name of the user cluster resource. Format: "projects/{project}/locations/{location}/bareMetalClusters/{bare_metal_cluster}" |

### `gkeonprem.projects.locations.bareMetalClusters.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/bareMetalClusters/{bareMetalClustersId}`. |

### `gkeonprem.projects.locations.bareMetalClusters.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/bareMetalClusters/{bareMetalClustersId}`. |

### `gkeonprem.projects.locations.bareMetalClusters.unenroll` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the bare metal user cluster to be unenrolled. Format: "projects/{project}/locations/{location}/bareMetalClusters/{cluster}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/bareMetalClusters/{bareMetalClustersId}`. |
| `allowMissing` | query | boolean | no | If set to true, and the bare metal cluster is not found, the request will succeed but no action will be taken on the server and return a completed LRO. |
| `etag` | query | string | no | The current etag of the bare metal Cluster. If an etag is provided and does not match the current etag of the cluster, deletion will be blocked and an ABORTED error will be returned. |
| `force` | query | boolean | conditional | This is required if the cluster has any associated node pools. When set, any child node pools will also be unenrolled. |
| `validateOnly` | query | boolean | no | Validate the request without actually doing any updates. |

### `gkeonprem.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `gkeonprem.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `gkeonprem.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `gkeonprem.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `gkeonprem.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `gkeonprem.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `gkeonprem.projects.locations.vmwareAdminClusters.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the project and location where the cluster is created in. Format: "projects/{project}/locations/{location}" |
| `allowPreflightFailure` | query | boolean | no | Optional. If set to true, CLM will force CCFE to persist the cluster resource in RMS when the creation fails during standalone preflight checks. In that case the subsequent create call will fail with "cluster already exists" error and hence a update cluster is required to fix the cluster. |
| `skipValidations` | query | repeated string | no | Optional. If set, skip the specified validations. |
| `validateOnly` | query | boolean | no | Validate the request without actually doing any updates. |
| `vmwareAdminClusterId` | query | string | yes | Required. User provided identifier that is used as part of the resource name; must conform to RFC-1034 and additionally restrict to lower-cased letters. This comes out roughly to: /^a-z+\[a-z0-9\]$/ |

### `gkeonprem.projects.locations.vmwareAdminClusters.enroll` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the project and location where the cluster is enrolled in. Format: "projects/{project}/locations/{location}" |

### `gkeonprem.projects.locations.vmwareAdminClusters.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the VMware admin cluster to be returned. Format: "projects/{project}/locations/{location}/vmwareAdminClusters/{vmware_admin_cluster}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vmwareAdminClusters/{vmwareAdminClustersId}`. |
| `allowMissing` | query | boolean | no | Optional. If true, return Vmware Admin Cluster including the one that only exists in RMS. |
| `view` | query | string enum | no | View for VMware admin cluster. When `BASIC` is specified, only the cluster resource name and membership are returned. The default/unset value `CLUSTER_VIEW_UNSPECIFIED` is the same as \`FULL', which returns the complete cluster configuration details. Values: `CLUSTER_VIEW_UNSPECIFIED`, `BASIC`, `FULL`. |

### `gkeonprem.projects.locations.vmwareAdminClusters.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vmwareAdminClusters/{vmwareAdminClustersId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `gkeonprem.projects.locations.vmwareAdminClusters.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the project and location where the clusters are listed in. Format: "projects/{project}/locations/{location}" |
| `allowMissing` | query | boolean | no | Optional. If true, return list of Vmware Admin Clusters including the ones that only exists in RMS. |
| `pageSize` | query | integer (int32) | no | Requested page size. Server may return fewer items than requested. If unspecified, at most 50 clusters will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListVmwareAdminClustersResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | View for VMware admin clusters. When `BASIC` is specified, only the admin cluster resource name and membership are returned. The default/unset value `CLUSTER_VIEW_UNSPECIFIED` is the same as \`FULL', which returns the complete admin cluster configuration details. Values: `CLUSTER_VIEW_UNSPECIFIED`, `BASIC`, `FULL`. |

### `gkeonprem.projects.locations.vmwareAdminClusters.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vmwareAdminClusters/{vmwareAdminClustersId}/operations/{operationsId}`. |

### `gkeonprem.projects.locations.vmwareAdminClusters.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vmwareAdminClusters/{vmwareAdminClustersId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `gkeonprem.projects.locations.vmwareAdminClusters.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The VMware admin cluster resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vmwareAdminClusters/{vmwareAdminClustersId}`. |
| `skipValidations` | query | repeated string | no | Optional. If set, the server-side preflight checks will be skipped. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the VMwareAdminCluster resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all populated fields in the VmwareAdminCluster message will be updated. Empty fields will be ignored unless a field mask is used. |
| `validateOnly` | query | boolean | no | Validate the request without actually doing any updates. |

### `gkeonprem.projects.locations.vmwareAdminClusters.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vmwareAdminClusters/{vmwareAdminClustersId}`. |

### `gkeonprem.projects.locations.vmwareAdminClusters.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vmwareAdminClusters/{vmwareAdminClustersId}`. |

### `gkeonprem.projects.locations.vmwareAdminClusters.unenroll` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the VMware admin cluster to be unenrolled. Format: "projects/{project}/locations/{location}/vmwareAdminClusters/{cluster}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vmwareAdminClusters/{vmwareAdminClustersId}`. |
| `allowMissing` | query | boolean | no | If set to true, and the VMware admin cluster is not found, the request will succeed but no action will be taken on the server and return a completed LRO. |
| `etag` | query | string | no | The current etag of the VMware admin cluster. If an etag is provided and does not match the current etag of the cluster, deletion will be blocked and an ABORTED error will be returned. |
| `ignoreErrors` | query | boolean | no | Optional. If set to true, the unenrollment of a vmware admin cluster resource will succeed even if errors occur during unenrollment. This parameter can be used when you want to unenroll admin cluster resource and the on-prem admin cluster is disconnected / unreachable. WARNING: Using this parameter when your admin cluster still exists may result in a deleted GCP admin cluster but existing resourcelink in on-prem admin cluster and membership. |
| `validateOnly` | query | boolean | no | Validate the request without actually doing any updates. |

### `gkeonprem.projects.locations.vmwareClusters.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the project and location where this cluster is created in. Format: "projects/{project}/locations/{location}" |
| `allowPreflightFailure` | query | boolean | no | Optional. If set to true, CLM will force CCFE to persist the cluster resource in RMS when the creation fails during standalone preflight checks. In that case the subsequent create call will fail with "cluster already exists" error and hence a update cluster is required to fix the cluster. |
| `skipValidations` | query | repeated string | no | Optional. List of validations to skip during cluster creation. |
| `validateOnly` | query | boolean | no | Validate the request without actually doing any updates. |
| `vmwareClusterId` | query | string | no | User provided identifier that is used as part of the resource name; This value must be up to 40 characters and follow RFC-1123 (https://tools.ietf.org/html/rfc1123) format. |

### `gkeonprem.projects.locations.vmwareClusters.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the VMware user cluster to be deleted. Format: "projects/{project}/locations/{location}/vmwareClusters/{vmware_cluster}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vmwareClusters/{vmwareClustersId}`. |
| `allowMissing` | query | boolean | no | If set to true, and the VMware cluster is not found, the request will succeed but no action will be taken on the server and return a completed LRO. |
| `etag` | query | string | no | The current etag of the VMware cluster. If an etag is provided and does not match the current etag of the cluster, deletion will be blocked and an ABORTED error will be returned. |
| `force` | query | boolean | no | If set to true, any node pools from the cluster will also be deleted. |
| `ignoreErrors` | query | boolean | no | If set to true, the deletion of a VMware user cluster resource will succeed even if errors occur during deletion. This parameter can be used when you want to delete GCP's cluster resource and the on-prem admin cluster that hosts your user cluster is disconnected / unreachable or deleted. WARNING: Using this parameter when your user cluster still exists may result in a deleted GCP user cluster but an existing on-prem user cluster. |
| `validateOnly` | query | boolean | no | Validate the request without actually doing any updates. |

### `gkeonprem.projects.locations.vmwareClusters.enroll` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the project and location where the cluster is Enrolled in. Format: "projects/{project}/locations/{location}" |

### `gkeonprem.projects.locations.vmwareClusters.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the VMware user cluster to be returned. Format: "projects/{project}/locations/{location}/vmwareClusters/{vmware_cluster}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vmwareClusters/{vmwareClustersId}`. |
| `allowMissing` | query | boolean | no | Optional. If true, return Vmware Cluster including the one that only exists in RMS. |
| `view` | query | string enum | no | View for VMware user cluster. When `BASIC` is specified, only the cluster resource name and admin cluster membership are returned. The default/unset value `CLUSTER_VIEW_UNSPECIFIED` is the same as \`FULL', which returns the complete cluster configuration details. Values: `CLUSTER_VIEW_UNSPECIFIED`, `BASIC`, `FULL`. |

### `gkeonprem.projects.locations.vmwareClusters.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vmwareClusters/{vmwareClustersId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `gkeonprem.projects.locations.vmwareClusters.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the project and location where the clusters are listed in. Format: "projects/{project}/locations/{location}" |
| `allowMissing` | query | boolean | no | Optional. If true, return list of Vmware Clusters including the ones that only exists in RMS. |
| `filter` | query | string | no | A resource filtering expression following https://google.aip.dev/160. When non-empty, only resource's whose attributes field matches the filter are returned. |
| `pageSize` | query | integer (int32) | no | Requested page size. Server may return fewer items than requested. If unspecified, at most 50 clusters will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListVmwareClustersResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | View for VMware clusters. When `BASIC` is specified, only the cluster resource name and admin cluster membership are returned. The default/unset value `CLUSTER_VIEW_UNSPECIFIED` is the same as \`FULL', which returns the complete cluster configuration details. Values: `CLUSTER_VIEW_UNSPECIFIED`, `BASIC`, `FULL`. |

### `gkeonprem.projects.locations.vmwareClusters.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vmwareClusters/{vmwareClustersId}/operations/{operationsId}`. |

### `gkeonprem.projects.locations.vmwareClusters.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vmwareClusters/{vmwareClustersId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `gkeonprem.projects.locations.vmwareClusters.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The VMware user cluster resource name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vmwareClusters/{vmwareClustersId}`. |
| `skipValidations` | query | repeated string | no | — |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the VMwareCluster resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all populated fields in the VmwareCluster message will be updated. Empty fields will be ignored unless a field mask is used. |
| `validateOnly` | query | boolean | no | Validate the request without actually doing any updates. |

### `gkeonprem.projects.locations.vmwareClusters.queryVersionConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the project and location to query for version config. Format: "projects/{project}/locations/{location}" |
| `createConfig.adminClusterMembership` | query | string | no | The admin cluster membership. This is the full resource name of the admin cluster's fleet membership. Format: "projects/{project}/locations/{location}/memberships/{membership}" |
| `createConfig.adminClusterName` | query | string | no | The admin cluster resource name. This is the full resource name of the admin cluster resource. Format: "projects/{project}/locations/{location}/vmwareAdminClusters/{vmware_admin_cluster}" |
| `upgradeConfig.clusterName` | query | string | no | The user cluster resource name. This is the full resource name of the user cluster resource. Format: "projects/{project}/locations/{location}/vmwareClusters/{vmware_cluster}" |

### `gkeonprem.projects.locations.vmwareClusters.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vmwareClusters/{vmwareClustersId}`. |

### `gkeonprem.projects.locations.vmwareClusters.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vmwareClusters/{vmwareClustersId}`. |

### `gkeonprem.projects.locations.vmwareClusters.unenroll` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the VMware user cluster to be unenrolled. Format: "projects/{project}/locations/{location}/vmwareClusters/{vmware_cluster}" Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vmwareClusters/{vmwareClustersId}`. |
| `allowMissing` | query | boolean | no | If set to true, and the VMware cluster is not found, the request will succeed but no action will be taken on the server and return a completed LRO. |
| `etag` | query | string | no | The current etag of the VMware Cluster. If an etag is provided and does not match the current etag of the cluster, deletion will be blocked and an ABORTED error will be returned. |
| `force` | query | boolean | conditional | This is required if the cluster has any associated node pools. When set, any child node pools will also be unenrolled. |
| `validateOnly` | query | boolean | no | Validate the request without actually doing any updates. |

### `gkeonprem.projects.locations.vmwareClusters.vmwareNodePools.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where this node pool will be created. projects/{project}/locations/{location}/vmwareClusters/{cluster} |
| `validateOnly` | query | boolean | no | If set, only validate the request, but do not actually create the node pool. |
| `vmwareNodePoolId` | query | string | no | The ID to use for the node pool, which will become the final component of the node pool's resource name. This value must be up to 40 characters and follow RFC-1123 (https://tools.ietf.org/html/rfc1123) format. The value must not be permitted to be a UUID (or UUID-like: anything matching /^\[0-9a-f\]{8}(-\[0-9a-f\]{4}){3}-\[0-9a-f\]{12}$/i). |

### `gkeonprem.projects.locations.vmwareClusters.vmwareNodePools.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the node pool to delete. Format: projects/{project}/locations/{location}/vmwareClusters/{cluster}/vmwareNodePools/{nodepool} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vmwareClusters/{vmwareClustersId}/vmwareNodePools/{vmwareNodePoolsId}`. |
| `allowMissing` | query | boolean | no | If set to true, and the VMware node pool is not found, the request will succeed but no action will be taken on the server and return a completed LRO. |
| `etag` | query | string | no | The current etag of the VmwareNodePool. If an etag is provided and does not match the current etag of the node pool, deletion will be blocked and an ABORTED error will be returned. |
| `ignoreErrors` | query | boolean | no | If set to true, the deletion of a VMware node pool resource will succeed even if errors occur during deletion. This parameter can be used when you want to delete GCP's node pool resource and you've already deleted the on-prem admin cluster that hosted your node pool. WARNING: Using this parameter when your user cluster still exists may result in a deleted GCP node pool but an existing on-prem node pool. |
| `validateOnly` | query | boolean | no | If set, only validate the request, but do not actually delete the node pool. |

### `gkeonprem.projects.locations.vmwareClusters.vmwareNodePools.enroll` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource where the node pool is enrolled in. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vmwareClusters/{vmwareClustersId}`. |

### `gkeonprem.projects.locations.vmwareClusters.vmwareNodePools.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the node pool to retrieve. projects/{project}/locations/{location}/vmwareClusters/{cluster}/vmwareNodePools/{nodepool} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vmwareClusters/{vmwareClustersId}/vmwareNodePools/{vmwareNodePoolsId}`. |
| `view` | query | string enum | no | View for VMware node pool. When `BASIC` is specified, only the node pool resource name is returned. The default/unset value `NODE_POOL_VIEW_UNSPECIFIED` is the same as \`FULL', which returns the complete node pool configuration details. Values: `NODE_POOL_VIEW_UNSPECIFIED`, `BASIC`, `FULL`. |

### `gkeonprem.projects.locations.vmwareClusters.vmwareNodePools.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vmwareClusters/{vmwareClustersId}/vmwareNodePools/{vmwareNodePoolsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `gkeonprem.projects.locations.vmwareClusters.vmwareNodePools.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of node pools. Format: projects/{project}/locations/{location}/vmwareClusters/{vmwareCluster} |
| `pageSize` | query | integer (int32) | no | The maximum number of node pools to return. The service may return fewer than this value. If unspecified, at most 50 node pools will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | A page token, received from a previous `ListVmwareNodePools` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListVmwareNodePools` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListVmwareNodePoolsResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | View for VMware node pools. When `BASIC` is specified, only the node pool resource name is returned. The default/unset value `NODE_POOL_VIEW_UNSPECIFIED` is the same as \`FULL', which returns the complete node pool configuration details. Values: `NODE_POOL_VIEW_UNSPECIFIED`, `BASIC`, `FULL`. |

### `gkeonprem.projects.locations.vmwareClusters.vmwareNodePools.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vmwareClusters/{vmwareClustersId}/vmwareNodePools/{vmwareNodePoolsId}/operations/{operationsId}`. |

### `gkeonprem.projects.locations.vmwareClusters.vmwareNodePools.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vmwareClusters/{vmwareClustersId}/vmwareNodePools/{vmwareNodePoolsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `gkeonprem.projects.locations.vmwareClusters.vmwareNodePools.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. The resource name of this node pool. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vmwareClusters/{vmwareClustersId}/vmwareNodePools/{vmwareNodePoolsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the VMwareNodePool resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all populated fields in the VMwareNodePool message will be updated. Empty fields will be ignored unless a field mask is used. |
| `validateOnly` | query | boolean | no | Validate the request without actually doing any updates. |

### `gkeonprem.projects.locations.vmwareClusters.vmwareNodePools.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vmwareClusters/{vmwareClustersId}/vmwareNodePools/{vmwareNodePoolsId}`. |

### `gkeonprem.projects.locations.vmwareClusters.vmwareNodePools.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vmwareClusters/{vmwareClustersId}/vmwareNodePools/{vmwareNodePoolsId}`. |

### `gkeonprem.projects.locations.vmwareClusters.vmwareNodePools.unenroll` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the node pool to unenroll. Format: projects/{project}/locations/{location}/vmwareClusters/{cluster}/vmwareNodePools/{nodepool} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/vmwareClusters/{vmwareClustersId}/vmwareNodePools/{vmwareNodePoolsId}`. |
| `allowMissing` | query | boolean | no | If set to true, and the VMware node pool is not found, the request will succeed but no action will be taken on the server and return a completed LRO. |
| `etag` | query | string | no | The current etag of the VMware node pool. If an etag is provided and does not match the current etag of node pool, deletion will be blocked and an ABORTED error will be returned. |
| `validateOnly` | query | boolean | no | If set, only validate the request, but do not actually unenroll the node pool. |

## Notes

- Generated from the Discovery document(s) v1 of `gkeonprem` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/gkeonprem.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261029) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/gkeonprem.v1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/gkeonprem/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `gkeonprem.projects.locations.bareMetalClusters.bareMetalNodePools.create` is "Creates a new bare metal node pool in a given project, location and Bare Metal cluster.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/bareMetalClusters/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `gkeonprem.projects.locations.bareMetalClusters.bareMetalNodePools.list` is "Lists bare metal node pools in a given project, location and bare metal cluster.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/bareMetalClusters/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `gkeonprem.projects.locations.vmwareClusters.vmwareNodePools.create` is "Creates a new VMware node pool in a given project, location and VMWare cluster.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/vmwareClusters/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `gkeonprem.projects.locations.vmwareClusters.vmwareNodePools.list` is "Lists VMware node pools in a given project, location and VMWare cluster.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/vmwareClusters/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Source: https://gkeonprem.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
