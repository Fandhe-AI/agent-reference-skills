---
source:
  - https://agentregistry.googleapis.com/$discovery/rest?version=v1
  - https://agentregistry.googleapis.com/$discovery/rest?version=v1alpha
---

# Agent Registry API REST API (agentregistry)

## Signature / Usage

Base URL: `https://agentregistry.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `agentregistry.projects.locations.agents.get`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+name}`
- Gets details of a single Agent.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `Agent`

### `agentregistry.projects.locations.agents.list`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+parent}/agents`
- Lists Agents in a given project and location.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `ListAgentsResponse`

### `agentregistry.projects.locations.agents.search`

- Versions: v1, v1alpha
- `POST https://agentregistry.googleapis.com/v1/{+parent}/agents:search`
- Searches Agents in a given project and location.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `SearchAgentsRequest`; Response: `SearchAgentsResponse`

### `agentregistry.projects.locations.aiApplications.agents.get`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+name}`
- Gets details of a single Agent under an AI Application.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `Agent`

### `agentregistry.projects.locations.aiApplications.agents.list`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+parent}/agents`
- Lists Agents under an AI Application.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `ListAiApplicationAgentsResponse`

### `agentregistry.projects.locations.aiApplications.endpoints.get`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+name}`
- Gets details of a single Endpoint under an AI Application.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `Endpoint`

### `agentregistry.projects.locations.aiApplications.endpoints.list`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+parent}/endpoints`
- Lists Endpoints under an AI Application.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `ListAiApplicationEndpointsResponse`

### `agentregistry.projects.locations.aiApplications.get`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+name}`
- Gets details of a single AI Application.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: [`AiApplication`](../../rest-schemas/agentregistry/agentregistry.md#aiapplication) (same fields in v1, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `agentregistry.projects.locations.aiApplications.getIamPolicy`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `GoogleIamV1Policy`

### `agentregistry.projects.locations.aiApplications.list`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+parent}/aiApplications`
- Lists AI Applications in a given project and location.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: [`ListAiApplicationsResponse`](../../rest-schemas/agentregistry/agentregistry.md#listaiapplicationsresponse) (same fields in v1, v1alpha; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `agentregistry.projects.locations.aiApplications.mcpServers.get`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+name}`
- Gets details of a single McpServer under an AI Application.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `McpServer`

### `agentregistry.projects.locations.aiApplications.mcpServers.list`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+parent}/mcpServers`
- Lists McpServers under an AI Application.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `ListAiApplicationMcpServersResponse`

### `agentregistry.projects.locations.aiApplications.setIamPolicy`

- Versions: v1, v1alpha
- `POST https://agentregistry.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1SetIamPolicyRequest`; Response: `GoogleIamV1Policy`

### `agentregistry.projects.locations.aiApplications.testIamPermissions`

- Versions: v1, v1alpha
- `POST https://agentregistry.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `GoogleIamV1TestIamPermissionsRequest`; Response: `GoogleIamV1TestIamPermissionsResponse`

### `agentregistry.projects.locations.bindings.create`

- Versions: v1, v1alpha
- `POST https://agentregistry.googleapis.com/v1/{+parent}/bindings`
- Creates a new Binding in a given project and location.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `Binding`; Response: `Operation`

### `agentregistry.projects.locations.bindings.delete`

- Versions: v1, v1alpha
- `DELETE https://agentregistry.googleapis.com/v1/{+name}`
- Deletes a single Binding.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `Operation`

### `agentregistry.projects.locations.bindings.fetchAvailable`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+parent}/bindings:fetchAvailable`
- Fetches available Bindings.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `FetchAvailableBindingsResponse`

### `agentregistry.projects.locations.bindings.get`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+name}`
- Gets details of a single Binding.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `Binding`

### `agentregistry.projects.locations.bindings.list`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+parent}/bindings`
- Lists Bindings in a given project and location.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `ListBindingsResponse`

### `agentregistry.projects.locations.bindings.patch`

- Versions: v1, v1alpha
- `PATCH https://agentregistry.googleapis.com/v1/{+name}`
- Updates the parameters of a single Binding.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `Binding`; Response: `Operation`

### `agentregistry.projects.locations.endpoints.get`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+name}`
- Gets details of a single Endpoint.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `Endpoint`

### `agentregistry.projects.locations.endpoints.list`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+parent}/endpoints`
- Lists Endpoints in a given project and location.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `ListEndpointsResponse`

### `agentregistry.projects.locations.findings.get`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+name}`
- Gets details of a single Finding.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `Finding`

### `agentregistry.projects.locations.findings.list`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+parent}/findings`
- Lists Findings in a given project and location.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `ListFindingsResponse`

### `agentregistry.projects.locations.get`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `Location`

### `agentregistry.projects.locations.getSkillEncryptionSpec`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+name}`
- Gets the customer-managed encryption key (CMEK) configuration for Skills in a specific project and location.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `SkillEncryptionSpec`

### `agentregistry.projects.locations.list`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `ListLocationsResponse`

### `agentregistry.projects.locations.mcpServers.get`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+name}`
- Gets details of a single McpServer.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `McpServer`

### `agentregistry.projects.locations.mcpServers.list`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+parent}/mcpServers`
- Lists McpServers in a given project and location.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `ListMcpServersResponse`

### `agentregistry.projects.locations.mcpServers.search`

- Versions: v1, v1alpha
- `POST https://agentregistry.googleapis.com/v1/{+parent}/mcpServers:search`
- Searches McpServers in a given project and location.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `SearchMcpServersRequest`; Response: `SearchMcpServersResponse`

### `agentregistry.projects.locations.operations.cancel`

- Versions: v1, v1alpha
- `POST https://agentregistry.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `agentregistry.projects.locations.operations.delete`

- Versions: v1, v1alpha
- `DELETE https://agentregistry.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `agentregistry.projects.locations.operations.get`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `Operation`

### `agentregistry.projects.locations.operations.list`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `ListOperationsResponse`

### `agentregistry.projects.locations.publishers.get`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+name}`
- Fetches details of a specific Publisher.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `Publisher`

### `agentregistry.projects.locations.publishers.list`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+parent}/publishers`
- Lists all Publishers in a location.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `ListPublishersResponse`

### `agentregistry.projects.locations.services.create`

- Versions: v1, v1alpha
- `POST https://agentregistry.googleapis.com/v1/{+parent}/services`
- Creates a new Service in a given project and location.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `Service`; Response: `Operation`

### `agentregistry.projects.locations.services.delete`

- Versions: v1, v1alpha
- `DELETE https://agentregistry.googleapis.com/v1/{+name}`
- Deletes a single Service.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `Operation`

### `agentregistry.projects.locations.services.get`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+name}`
- Gets details of a single Service.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `Service`

### `agentregistry.projects.locations.services.list`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+parent}/services`
- Lists Services in a given project and location.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `ListServicesResponse`

### `agentregistry.projects.locations.services.patch`

- Versions: v1, v1alpha
- `PATCH https://agentregistry.googleapis.com/v1/{+name}`
- Updates the parameters of a single Service.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `Service`; Response: `Operation`

### `agentregistry.projects.locations.skills.create`

- Versions: v1, v1alpha
- `POST https://agentregistry.googleapis.com/v1/{+parent}/skills`
- Creates a Skill resource container, optionally publishing the initial SkillRevision inline in a single, atomic CRUD roundtrip.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `Skill`; Response: `Operation`

### `agentregistry.projects.locations.skills.delete`

- Versions: v1, v1alpha
- `DELETE https://agentregistry.googleapis.com/v1/{+name}`
- Deletes a Skill container along with all its revisions.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `Operation`

### `agentregistry.projects.locations.skills.get`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+name}`
- Fetches the active configuration and metadata of a Skill.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `Skill`

### `agentregistry.projects.locations.skills.getIamPolicy`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `GoogleIamV1Policy`

### `agentregistry.projects.locations.skills.list`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+parent}/skills`
- Lists logical Skills available in the parent `projects/{projectsId}/locations/{locationsId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `ListSkillsResponse`

### `agentregistry.projects.locations.skills.patch`

- Versions: v1, v1alpha
- `PATCH https://agentregistry.googleapis.com/v1/{+name}`
- Updates Skill metadata or overrides active pointers/state using REST standard PATCH.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `Skill`; Response: `Operation`

### `agentregistry.projects.locations.skills.revisions.create`

- Versions: v1, v1alpha
- `POST https://agentregistry.googleapis.com/v1/{+parent}/revisions`
- Creates a new immutable revision and triggers validation pipelines.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `SkillRevision`; Response: `Operation`

### `agentregistry.projects.locations.skills.revisions.delete`

- Versions: v1, v1alpha
- `DELETE https://agentregistry.googleapis.com/v1/{+name}`
- Deletes a specific revision (restricted to admins to purge accidentally committed secrets).
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `Operation`

### `agentregistry.projects.locations.skills.revisions.get`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+name}`
- Gets details of a single immutable Revision.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `SkillRevision`

### `agentregistry.projects.locations.skills.revisions.list`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+parent}/revisions`
- Lists all revisions belonging to a parent Skill.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `ListSkillRevisionsResponse`

### `agentregistry.projects.locations.skills.search`

- Versions: v1, v1alpha
- `GET https://agentregistry.googleapis.com/v1/{+parent}/skills:search`
- Custom deep-search method to filter by frontmatter or query SKILL.md text blobs.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: —; Response: `SearchSkillsResponse`

### `agentregistry.projects.locations.skills.setIamPolicy`

- Versions: v1, v1alpha
- `POST https://agentregistry.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1SetIamPolicyRequest`; Response: `GoogleIamV1Policy`

### `agentregistry.projects.locations.skills.testIamPermissions`

- Versions: v1, v1alpha
- `POST https://agentregistry.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `GoogleIamV1TestIamPermissionsRequest`; Response: `GoogleIamV1TestIamPermissionsResponse`

### `agentregistry.projects.locations.updateSkillEncryptionSpec`

- Versions: v1, v1alpha
- `PATCH https://agentregistry.googleapis.com/v1/{+name}`
- Updates the customer-managed encryption key (CMEK) configuration for Skills in a specific project and location. This method is only allowed when no Skills exist in the target project and location. If any Skill already exists in the location, the request fails with `FAILED_PRECONDITION`.
- Scopes: `https://www.googleapis.com/auth/agentregistry.read-only`, `https://www.googleapis.com/auth/agentregistry.read-write`, `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloud-platform.read-only`
- Request: `SkillEncryptionSpec`; Response: `Operation`

### Example request

Generated from the Discovery entry of `agentregistry.projects.locations.agents.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/agents/AGENT HTTP/1.1
Host: agentregistry.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `agentregistry.projects.locations.agents.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/agents/{agentsId}`. |

### `agentregistry.projects.locations.agents.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for ListAgentsRequest Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. Filtering results |
| `orderBy` | query | string | no | Optional. Hint for how to order the results |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListAgentsResponse`); pass its value as `pageToken`. |

### `agentregistry.projects.locations.agents.search` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for SearchAgentsRequest. Format: `projects/{project}/locations/{location}`. |

### `agentregistry.projects.locations.aiApplications.agents.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format: `projects/{project}/locations/{location}/aiApplications/{ai_application}/agents/{agent}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/aiApplications/{aiApplicationsId}/agents/{agentsId}`. |

### `agentregistry.projects.locations.aiApplications.agents.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value (AI Application) for ListAiApplicationAgentsRequest. Format: `projects/{project}/locations/{location}/aiApplications/{ai_application}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/aiApplications/{aiApplicationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListAiApplicationAgentsResponse`); pass its value as `pageToken`. |

### `agentregistry.projects.locations.aiApplications.endpoints.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format: `projects/{project}/locations/{location}/aiApplications/{ai_application}/endpoints/{endpoint}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/aiApplications/{aiApplicationsId}/endpoints/{endpointsId}`. |

### `agentregistry.projects.locations.aiApplications.endpoints.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value (AI Application) for ListAiApplicationEndpointsRequest. Format: `projects/{project}/locations/{location}/aiApplications/{ai_application}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/aiApplications/{aiApplicationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListAiApplicationEndpointsResponse`); pass its value as `pageToken`. |

### `agentregistry.projects.locations.aiApplications.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Target AI Application resource name. Format: `projects/{project}/locations/{location}/aiApplications/{ai_application}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/aiApplications/{aiApplicationsId}`. |

### `agentregistry.projects.locations.aiApplications.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/aiApplications/{aiApplicationsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `agentregistry.projects.locations.aiApplications.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent project and location to query. Format: `projects/{project}/locations/{location}` |
| `filter` | query | string | no | Optional. Filtering results. |
| `orderBy` | query | string | no | Optional. Hint for how to order the results. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListAiApplicationsResponse`); pass its value as `pageToken`. |

### `agentregistry.projects.locations.aiApplications.mcpServers.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format: `projects/{project}/locations/{location}/aiApplications/{ai_application}/mcpServers/{mcp_server}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/aiApplications/{aiApplicationsId}/mcpServers/{mcpServersId}`. |

### `agentregistry.projects.locations.aiApplications.mcpServers.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value (AI Application) for ListAiApplicationMcpServersRequest. Format: `projects/{project}/locations/{location}/aiApplications/{ai_application}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/aiApplications/{aiApplicationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListAiApplicationMcpServersResponse`); pass its value as `pageToken`. |

### `agentregistry.projects.locations.aiApplications.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/aiApplications/{aiApplicationsId}`. |

### `agentregistry.projects.locations.aiApplications.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/aiApplications/{aiApplicationsId}`. |

### `agentregistry.projects.locations.bindings.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location to create the Binding in. Expected format: `projects/{project}/locations/{location}`. |
| `bindingId` | query | string | yes | Required. The ID to use for the binding, which will become the final component of the binding's resource name. This value should be 4-63 characters, and must conform to RFC-1034. Specifically, it must match the regular expression `^[a-z]([a-z0-9-]{0,61}[a-z0-9])?$`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `agentregistry.projects.locations.bindings.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Binding. Format: `projects/{project}/locations/{location}/bindings/{binding}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/bindings/{bindingsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `agentregistry.projects.locations.bindings.fetchAvailable` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, in the format `projects/{project}/locations/{location}`. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. Page size is 500 if unspecified and is capped at `500` even if a larger value is given. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`FetchAvailableBindingsResponse`); pass its value as `pageToken`. |
| `sourceIdentifier` | query | string | no | The identifier of the source Agent. Format: \* `urn:agent:{publisher}:{namespace}:{name}` |
| `targetIdentifier` | query | string | no | Optional. The identifier of the target Agent, MCP Server, or Endpoint. Format: \* `urn:agent:{publisher}:{namespace}:{name}` \* `urn:mcp:{publisher}:{namespace}:{name}` \* `urn:endpoint:{publisher}:{namespace}:{name}` |

### `agentregistry.projects.locations.bindings.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Binding. Format: `projects/{project}/locations/{location}/bindings/{binding}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/bindings/{bindingsId}`. |

### `agentregistry.projects.locations.bindings.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location to list bindings in. Expected format: `projects/{project}/locations/{location}`. |
| `filter` | query | string | no | Optional. A query string used to filter the list of bindings returned. The filter expression must follow AIP-160 syntax. |
| `orderBy` | query | string | no | Optional. Hint for how to order the results |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. Page size is 500 if unspecified and is capped at `500` even if a larger value is given. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListBindingsResponse`); pass its value as `pageToken`. |

### `agentregistry.projects.locations.bindings.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Identifier. The resource name of the Binding. Format: `projects/{project}/locations/{location}/bindings/{binding}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/bindings/{bindingsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the Binding resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields present in the request will be overwritten. |

### `agentregistry.projects.locations.endpoints.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the endpoint to retrieve. Format: `projects/{project}/locations/{location}/endpoints/{endpoint}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/endpoints/{endpointsId}`. |

### `agentregistry.projects.locations.endpoints.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location to list endpoints in. Expected format: `projects/{project}/locations/{location}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. A query string used to filter the list of endpoints returned. The filter expression must follow AIP-160 syntax. Filtering is supported on the `name`, `display_name`, `description`, `version`, and `interfaces` fields. Some examples: \* `name = "projects/p1/locations/l1/endpoints/e1"` \* `display_name = "my-endpoint"` \* `description = "my-endpoint-description"` \* `version = "v1"` \* `interfaces.transport = "HTTP_JSON"` |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListEndpointsResponse`); pass its value as `pageToken`. |

### `agentregistry.projects.locations.findings.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Finding to retrieve. Format: `projects/{project}/locations/{location}/findings/{finding}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/findings/{findingsId}`. |

### `agentregistry.projects.locations.findings.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for ListFindingsRequest. Format: `projects/{project}/locations/{location}`. |
| `filter` | query | string | no | Optional. Filtering results |
| `orderBy` | query | string | no | Optional. Hint for how to order the results |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListFindingsResponse`); pass its value as `pageToken`. |

### `agentregistry.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `agentregistry.projects.locations.getSkillEncryptionSpec` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the SkillEncryptionSpec to retrieve. Format: `projects/{project}/locations/{location}/skillEncryptionSpec`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/skillEncryptionSpec`. |

### `agentregistry.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `agentregistry.projects.locations.mcpServers.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/mcpServers/{mcpServersId}`. |

### `agentregistry.projects.locations.mcpServers.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for ListMcpServersRequest. Format: `projects/{project}/locations/{location}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. Filtering results |
| `orderBy` | query | string | no | Optional. Hint for how to order the results |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListMcpServersResponse`); pass its value as `pageToken`. |

### `agentregistry.projects.locations.mcpServers.search` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for SearchMcpServersRequest. Format: `projects/{project}/locations/{location}`. |

### `agentregistry.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `agentregistry.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `agentregistry.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `agentregistry.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `agentregistry.projects.locations.publishers.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Target publisher resource name. Format: `projects/{project}/locations/{location}/publishers/{publisher}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/publishers/{publishersId}`. |

### `agentregistry.projects.locations.publishers.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent location to query. Format: `projects/{project}/locations/{location}` |
| `pageSize` | query | integer (int32) | no | Optional. Page limit size. |
| `pageToken` | query | string | no | Optional. Page offset token. In the REST JSON response the field is `nextPageToken` (`ListPublishersResponse`); pass its value as `pageToken`. |

### `agentregistry.projects.locations.services.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location to create the Service in. Expected format: `projects/{project}/locations/{location}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `serviceId` | query | string | yes | Required. The ID to use for the service, which will become the final component of the service's resource name. This value should be 4-63 characters, and valid characters are `/a-z-/`. |

### `agentregistry.projects.locations.services.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Service. Format: `projects/{project}/locations/{location}/services/{service}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/services/{servicesId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `agentregistry.projects.locations.services.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Service. Format: `projects/{project}/locations/{location}/services/{service}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/services/{servicesId}`. |

### `agentregistry.projects.locations.services.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location to list services in. Expected format: `projects/{project}/locations/{location}`. |
| `filter` | query | string | no | Optional. A query string used to filter the list of services returned. The filter expression must follow AIP-160 syntax. Filtering is supported on the `name`, `display_name`, `description`, and `labels` fields. Some examples: \* `name = "projects/p1/locations/l1/services/s1"` \* `display_name = "my-service"` \* `description : "myservice description"` \* `labels.env = "prod"` |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListServicesResponse`); pass its value as `pageToken`. |

### `agentregistry.projects.locations.services.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the Service. Format: `projects/{project}/locations/{location}/services/{service}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/services/{servicesId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the Service resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields present in the request will be overwritten. |

### `agentregistry.projects.locations.skills.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project and location location to bootstrap. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `requestId` | query | string | no | Optional. Signed UUID request idempotency token. |
| `skillId` | query | string | yes | Required. Custom, user-defined unique container identifier. Must be unique within the parent project and location. This value should be 4-64 characters, and valid characters are `/a-z-/`. |

### `agentregistry.projects.locations.skills.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Target Skill container name to remove. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/skills/{skillsId}`. |
| `force` | query | boolean | no | Optional. If set to true, any child SkillRevisions under this Skill will also be deleted. Otherwise, the request will only succeed if the Skill has no child SkillRevisions. |
| `requestId` | query | string | no | Optional. Signed UUID request idempotency token. |

### `agentregistry.projects.locations.skills.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Target resource container name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/skills/{skillsId}`. |

### `agentregistry.projects.locations.skills.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/skills/{skillsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `agentregistry.projects.locations.skills.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for ListSkillsRequest Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | Optional. Use this field to specify filter criteria on list results. Filter expressions can be used to restrict results based upon filterable fields, where equality operators can be used. See instructions (https://docs.cloud.google.com/agent-registry/search-agents-and-tools) for more details. Allowed operators: `=`, `<`, `>`, `NOT`, `AND`, `OR`, and `()`. \| Field \| `=` \| `<`, `>` \| \|--------------\|-----\|----------\| \| state \| Yes \| No \| \| targetState \| Yes \| No \| \| createTime \| Yes \| Yes \| \| updateTime \| Yes \| Yes \| Examples: \* `state=ACTIVE` to restrict results to skills in the `ACTIVE` state. |
| `orderBy` | query | string | no | Optional. Hint for how to order the results |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`ListSkillsResponse`); pass its value as `pageToken`. |

### `agentregistry.projects.locations.skills.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Resource name of the Skill. Format: `projects/{project}/locations/{location}/skills/{skill}` The `{skill}` segment acts as the resource ID. If the skill is associated with a Publisher, this segment typically uses a hyphenated namespace prefix corresponding to the publisher (e.g., `google-workspace-create-docs`). Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/skills/{skillsId}`. |
| `requestId` | query | string | no | Optional. Signed UUID request idempotency token. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Standard update target mask mapping relative fields. |

### `agentregistry.projects.locations.skills.revisions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent logical container name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/skills/{skillsId}`. |
| `requestId` | query | string | no | Optional. Signed UUID request idempotency token. |
| `skillRevisionId` | query | string | no | Optional. Custom, user-defined unique revision identifier. Format: 4-63 characters, matching regex `^[a-z]([a-z0-9-]{0,61}[a-z0-9])?$` |

### `agentregistry.projects.locations.skills.revisions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Target revision name to remove. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/skills/{skillsId}/revisions/{revisionsId}`. |
| `requestId` | query | string | no | Optional. Signed UUID request idempotency token. |

### `agentregistry.projects.locations.skills.revisions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Target revision name. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/skills/{skillsId}/revisions/{revisionsId}`. |

### `agentregistry.projects.locations.skills.revisions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent logical container name to query. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/skills/{skillsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. Page limit size. |
| `pageToken` | query | string | no | Optional. Page offset token. In the REST JSON response the field is `nextPageToken` (`ListSkillRevisionsResponse`); pass its value as `pageToken`. |

### `agentregistry.projects.locations.skills.search` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent value for SearchSkillsRequest. Format: `projects/{project}/locations/{location}`. |
| `filter` | query | string | no | Optional. Use this field to specify additional filter criteria on search results. Filter expressions can be used to restrict results based upon filterable fields, where equality operators can be used. See instructions (https://docs.cloud.google.com/agent-registry/search-agents-and-tools) for more details. Allowed operators: `=`, `<`, `>`, `NOT`, `AND`, `OR`, and `()`. \| Field \| `=` \| `<`, `>` \| \|--------------\|-----\|----------\| \| state \| Yes \| No \| \| targetState \| Yes \| No \| \| createTime \| Yes \| Yes \| \| updateTime \| Yes \| Yes \| Examples: \* `state=ACTIVE` to restrict results to skills in the `ACTIVE` state. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of search results to return per page. The page size is capped at `100`, even if a larger value is specified. A negative value will result in an `INVALID_ARGUMENT` error. If unspecified or set to `0`, a default value of `20` will be used. The server may return fewer results than requested. |
| `pageToken` | query | string | no | Optional. If present, retrieve the next batch of results from the preceding call to this method. `page_token` must be the value of `next_page_token` from the previous response. The values of all other method parameters, must be identical to those in the previous call. In the REST JSON response the field is `nextPageToken` (`SearchSkillsResponse`); pass its value as `pageToken`. |
| `searchString` | query | string | no | Optional. Search criteria used to select the Skills to return. If no search criteria is specified then all accessible Skills will be returned. Search expressions can be used to restrict results based upon searchable fields, where the operators can be used along with the suffix wildcard symbol `*`. See instructions (https://docs.cloud.google.com/agent-registry/search-agents-and-tools) for more details. Allowed operators: `=`, `:`, `NOT`, `AND`, `OR`, and `()`. Searchable fields: \| Field \| `=` \| `:` \| `*` \| Keyword Search \| \|---------------------------\|-----\|-----\|-----\|----------------\| \| skillId \| Yes \| Yes \| Yes \| Included \| \| name \| No \| Yes \| Yes \| Included \| \| displayName \| No \| Yes \| Yes \| Included \| \| description \| No \| Yes \| No \| Included \| \| frontmatter.name \| No \| Yes \| No \| Included \| \| frontmatter.description \| No \| Yes \| No \| Included \| \| frontmatter.compatibility \| No \| Yes \| No \| Included \| \| frontmatter.license \| No \| Yes \| No \| Included \| Examples: \* `skillId="urn:skill:projects-1234:locations:global:private-important-skill"` to find the skill with the specified skill ID. \* `name:important` to find skills whose name contains `important` as a word. \* `displayName:works*` to find skills whose display name contains words that start with `works`. |
| `searchType` | query | string enum | no | Optional. The type of search. Values: `SEARCH_TYPE_UNSPECIFIED`, `KEYWORD`, `SEMANTIC`. |

### `agentregistry.projects.locations.skills.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/skills/{skillsId}`. |

### `agentregistry.projects.locations.skills.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/skills/{skillsId}`. |

### `agentregistry.projects.locations.updateSkillEncryptionSpec` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Resource name of the SkillEncryptionSpec. Format: `projects/{project}/locations/{location}/skillEncryptionSpec`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/skillEncryptionSpec`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the SkillEncryptionSpec resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. If the user does not provide a mask then all fields present in the request will be overwritten. |

## Notes

- Generated from the Discovery document(s) v1, v1alpha of `agentregistry` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/agentregistry.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261204) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/agentregistry.v1.json, v1alpha (revision 20261114) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/agentregistry.v1alpha.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/agentregistry/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `agentregistry.projects.locations.skills.list` is "Lists logical Skills available in a project.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Source: https://agentregistry.googleapis.com/$discovery/rest?version=v1, https://agentregistry.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
