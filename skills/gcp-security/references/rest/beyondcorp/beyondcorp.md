---
source:
  - https://beyondcorp.googleapis.com/$discovery/rest?version=v1
  - https://beyondcorp.googleapis.com/$discovery/rest?version=v1alpha
---

# BeyondCorp API REST API (beyondcorp)

## Signature / Usage

Base URL: `https://beyondcorp.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `beyondcorp.organizations.locations.insights.configuredInsight`

- Versions: v1alpha
- `GET https://beyondcorp.googleapis.com/v1alpha/{+insight}:configuredInsight`
- Gets the value for a selected particular insight based on the provided filters. Use the organization level path for fetching at org level and project level path for fetching the insight value specific to a particular project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudBeyondcorpSaasplatformInsightsV1alphaConfiguredInsightResponse`

### `beyondcorp.organizations.locations.insights.get`

- Versions: v1alpha
- `GET https://beyondcorp.googleapis.com/v1alpha/{+name}`
- Gets the value for a selected particular insight with default configuration. The default aggregation level is 'DAILY' and no grouping will be applied or default grouping if applicable. The data will be returned for recent 7 days starting the day before. The insight data size will be limited to 50 rows. Use the organization level path for fetching at org level and project level path for fetching the insight value specific to a particular project. Setting the `view` to `BASIC` will only return the metadata for the insight.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudBeyondcorpSaasplatformInsightsV1alphaInsight`

### `beyondcorp.organizations.locations.insights.list`

- Versions: v1alpha
- `GET https://beyondcorp.googleapis.com/v1alpha/{+parent}/insights`
- Lists for all the available insights that could be fetched from the system. Allows to filter using category. Setting the `view` to `BASIC` will let you iterate over the list of insight metadatas.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudBeyondcorpSaasplatformInsightsV1alphaListInsightsResponse`

### `beyondcorp.organizations.locations.operations.cancel`

- Versions: v1, v1alpha
- `POST https://beyondcorp.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleLongrunningCancelOperationRequest`; Response: `Empty`

### `beyondcorp.organizations.locations.operations.delete`

- Versions: v1, v1alpha
- `DELETE https://beyondcorp.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `beyondcorp.organizations.locations.operations.get`

- Versions: v1, v1alpha
- `GET https://beyondcorp.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `beyondcorp.organizations.locations.operations.list`

- Versions: v1, v1alpha
- `GET https://beyondcorp.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `beyondcorp.organizations.locations.subscriptions.cancel`

- Versions: v1alpha
- `GET https://beyondcorp.googleapis.com/v1alpha/{+name}:cancel`
- Cancels an existing BeyondCorp Enterprise Subscription in a given organization. Location will always be global as BeyondCorp subscriptions are per organization. Returns the timestamp for when the cancellation will become effective
- Request: —; Response: `GoogleCloudBeyondcorpSaasplatformSubscriptionsV1alphaCancelSubscriptionResponse`

### `beyondcorp.organizations.locations.subscriptions.create`

- Versions: v1alpha
- `POST https://beyondcorp.googleapis.com/v1alpha/{+parent}/subscriptions`
- Creates a new BeyondCorp Enterprise Subscription in a given organization. Location will always be global as BeyondCorp subscriptions are per organization.
- Request: `GoogleCloudBeyondcorpSaasplatformSubscriptionsV1alphaSubscription`; Response: `GoogleCloudBeyondcorpSaasplatformSubscriptionsV1alphaSubscription`

### `beyondcorp.organizations.locations.subscriptions.get`

- Versions: v1alpha
- `GET https://beyondcorp.googleapis.com/v1alpha/{+name}`
- Gets details of a single Subscription.
- Request: —; Response: `GoogleCloudBeyondcorpSaasplatformSubscriptionsV1alphaSubscription`

### `beyondcorp.organizations.locations.subscriptions.list`

- Versions: v1alpha
- `GET https://beyondcorp.googleapis.com/v1alpha/{+parent}/subscriptions`
- Lists Subscriptions in a given organization and location.
- Request: —; Response: `GoogleCloudBeyondcorpSaasplatformSubscriptionsV1alphaListSubscriptionsResponse`

### `beyondcorp.organizations.locations.subscriptions.patch`

- Versions: v1alpha
- `PATCH https://beyondcorp.googleapis.com/v1alpha/{+name}`
- Updates an existing BeyondCorp Enterprise Subscription in a given organization. Location will always be global as BeyondCorp subscriptions are per organization.
- Request: `GoogleCloudBeyondcorpSaasplatformSubscriptionsV1alphaSubscription`; Response: `GoogleCloudBeyondcorpSaasplatformSubscriptionsV1alphaSubscription`

### `beyondcorp.organizations.locations.subscriptions.restart`

- Versions: v1alpha
- `GET https://beyondcorp.googleapis.com/v1alpha/{+name}:restart`
- Restarts an existing BeyondCorp Enterprise Subscription in a given organization, that is scheduled for cancellation. Location will always be global as BeyondCorp subscriptions are per organization. Returns the timestamp for when the cancellation will become effective
- Request: —; Response: `GoogleCloudBeyondcorpSaasplatformSubscriptionsV1alphaRestartSubscriptionResponse`

### `beyondcorp.projects.locations.appConnections.delete`

- Versions: v1, v1alpha
- `DELETE https://beyondcorp.googleapis.com/v1/{+name}`
- Deletes a single AppConnection.
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `beyondcorp.projects.locations.appConnections.get`

- Versions: v1, v1alpha
- `GET https://beyondcorp.googleapis.com/v1/{+name}`
- Gets details of a single AppConnection.
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudBeyondcorpAppconnectionsV1AppConnection` (v1)](../../rest-schemas/beyondcorp/beyondcorp-1.md#googlecloudbeyondcorpappconnectionsv1appconnection), [`GoogleCloudBeyondcorpAppconnectionsV1alphaAppConnection` (v1alpha)](../../rest-schemas/beyondcorp/beyondcorp-1.md#googlecloudbeyondcorpappconnectionsv1alphaappconnection)

### `beyondcorp.projects.locations.appConnections.getIamPolicy`

- Versions: v1, v1alpha
- `GET https://beyondcorp.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleIamV1Policy`

### `beyondcorp.projects.locations.appConnections.list`

- Versions: v1, v1alpha
- `GET https://beyondcorp.googleapis.com/v1/{+parent}/appConnections`
- Lists AppConnections in a given project and location.
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudBeyondcorpAppconnectionsV1ListAppConnectionsResponse` (v1)](../../rest-schemas/beyondcorp/beyondcorp-1.md#googlecloudbeyondcorpappconnectionsv1listappconnectionsresponse), [`GoogleCloudBeyondcorpAppconnectionsV1alphaListAppConnectionsResponse` (v1alpha)](../../rest-schemas/beyondcorp/beyondcorp-1.md#googlecloudbeyondcorpappconnectionsv1alphalistappconnectionsresponse)

### `beyondcorp.projects.locations.appConnections.resolve`

- Versions: v1, v1alpha
- `GET https://beyondcorp.googleapis.com/v1/{+parent}/appConnections:resolve`
- Resolves AppConnections details for a given AppConnector. An internal method called by a connector to find AppConnections to connect to.
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudBeyondcorpAppconnectionsV1ResolveAppConnectionsResponse` (v1)](../../rest-schemas/beyondcorp/beyondcorp-1.md#googlecloudbeyondcorpappconnectionsv1resolveappconnectionsresponse), [`GoogleCloudBeyondcorpAppconnectionsV1alphaResolveAppConnectionsResponse` (v1alpha)](../../rest-schemas/beyondcorp/beyondcorp-1.md#googlecloudbeyondcorpappconnectionsv1alpharesolveappconnectionsresponse)

### `beyondcorp.projects.locations.appConnections.setIamPolicy`

- Versions: v1, v1alpha
- `POST https://beyondcorp.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1SetIamPolicyRequest`; Response: `GoogleIamV1Policy`

### `beyondcorp.projects.locations.appConnections.testIamPermissions`

- Versions: v1, v1alpha
- `POST https://beyondcorp.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1TestIamPermissionsRequest`; Response: `GoogleIamV1TestIamPermissionsResponse`

### `beyondcorp.projects.locations.appConnectors.delete`

- Versions: v1, v1alpha
- `DELETE https://beyondcorp.googleapis.com/v1/{+name}`
- Deletes a single AppConnector.
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `beyondcorp.projects.locations.appConnectors.get`

- Versions: v1, v1alpha
- `GET https://beyondcorp.googleapis.com/v1/{+name}`
- Gets details of a single AppConnector.
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudBeyondcorpAppconnectorsV1AppConnector` (v1)](../../rest-schemas/beyondcorp/beyondcorp-1.md#googlecloudbeyondcorpappconnectorsv1appconnector), [`GoogleCloudBeyondcorpAppconnectorsV1alphaAppConnector` (v1alpha)](../../rest-schemas/beyondcorp/beyondcorp-1.md#googlecloudbeyondcorpappconnectorsv1alphaappconnector)

### `beyondcorp.projects.locations.appConnectors.getIamPolicy`

- Versions: v1, v1alpha
- `GET https://beyondcorp.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleIamV1Policy`

### `beyondcorp.projects.locations.appConnectors.list`

- Versions: v1, v1alpha
- `GET https://beyondcorp.googleapis.com/v1/{+parent}/appConnectors`
- Lists AppConnectors in a given project and location.
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudBeyondcorpAppconnectorsV1ListAppConnectorsResponse` (v1)](../../rest-schemas/beyondcorp/beyondcorp-1.md#googlecloudbeyondcorpappconnectorsv1listappconnectorsresponse), [`GoogleCloudBeyondcorpAppconnectorsV1alphaListAppConnectorsResponse` (v1alpha)](../../rest-schemas/beyondcorp/beyondcorp-1.md#googlecloudbeyondcorpappconnectorsv1alphalistappconnectorsresponse)

### `beyondcorp.projects.locations.appConnectors.resolveInstanceConfig`

- Versions: v1, v1alpha
- `GET https://beyondcorp.googleapis.com/v1/{+appConnector}:resolveInstanceConfig`
- Gets instance configuration for a given AppConnector. An internal method called by a AppConnector to get its container config.
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudBeyondcorpAppconnectorsV1ResolveInstanceConfigResponse` (v1)](../../rest-schemas/beyondcorp/beyondcorp-1.md#googlecloudbeyondcorpappconnectorsv1resolveinstanceconfigresponse), [`GoogleCloudBeyondcorpAppconnectorsV1alphaResolveInstanceConfigResponse` (v1alpha)](../../rest-schemas/beyondcorp/beyondcorp-1.md#googlecloudbeyondcorpappconnectorsv1alpharesolveinstanceconfigresponse)

### `beyondcorp.projects.locations.appConnectors.setIamPolicy`

- Versions: v1, v1alpha
- `POST https://beyondcorp.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1SetIamPolicyRequest`; Response: `GoogleIamV1Policy`

### `beyondcorp.projects.locations.appConnectors.testIamPermissions`

- Versions: v1, v1alpha
- `POST https://beyondcorp.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1TestIamPermissionsRequest`; Response: `GoogleIamV1TestIamPermissionsResponse`

### `beyondcorp.projects.locations.appGateways.delete`

- Versions: v1, v1alpha
- `DELETE https://beyondcorp.googleapis.com/v1/{+name}`
- Deletes a single AppGateway.
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `beyondcorp.projects.locations.appGateways.get`

- Versions: v1, v1alpha
- `GET https://beyondcorp.googleapis.com/v1/{+name}`
- Gets details of a single AppGateway.
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `AppGateway`

### `beyondcorp.projects.locations.appGateways.getIamPolicy`

- Versions: v1, v1alpha
- `GET https://beyondcorp.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleIamV1Policy`

### `beyondcorp.projects.locations.appGateways.list`

- Versions: v1, v1alpha
- `GET https://beyondcorp.googleapis.com/v1/{+parent}/appGateways`
- Lists AppGateways in a given project and location.
- Deprecated: `deprecated: true` in the Discovery document
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListAppGatewaysResponse`

### `beyondcorp.projects.locations.appGateways.setIamPolicy`

- Versions: v1, v1alpha
- `POST https://beyondcorp.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1SetIamPolicyRequest`; Response: `GoogleIamV1Policy`

### `beyondcorp.projects.locations.appGateways.testIamPermissions`

- Versions: v1, v1alpha
- `POST https://beyondcorp.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1TestIamPermissionsRequest`; Response: `GoogleIamV1TestIamPermissionsResponse`

### `beyondcorp.projects.locations.applicationDomains.getIamPolicy`

- Versions: v1alpha
- `GET https://beyondcorp.googleapis.com/v1alpha/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleIamV1Policy`

### `beyondcorp.projects.locations.applicationDomains.setIamPolicy`

- Versions: v1alpha
- `POST https://beyondcorp.googleapis.com/v1alpha/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1SetIamPolicyRequest`; Response: `GoogleIamV1Policy`

### `beyondcorp.projects.locations.applicationDomains.testIamPermissions`

- Versions: v1alpha
- `POST https://beyondcorp.googleapis.com/v1alpha/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1TestIamPermissionsRequest`; Response: `GoogleIamV1TestIamPermissionsResponse`

### `beyondcorp.projects.locations.applications.getIamPolicy`

- Versions: v1alpha
- `GET https://beyondcorp.googleapis.com/v1alpha/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleIamV1Policy`

### `beyondcorp.projects.locations.applications.setIamPolicy`

- Versions: v1alpha
- `POST https://beyondcorp.googleapis.com/v1alpha/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1SetIamPolicyRequest`; Response: `GoogleIamV1Policy`

### `beyondcorp.projects.locations.applications.testIamPermissions`

- Versions: v1alpha
- `POST https://beyondcorp.googleapis.com/v1alpha/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1TestIamPermissionsRequest`; Response: `GoogleIamV1TestIamPermissionsResponse`

### `beyondcorp.projects.locations.connections.delete`

- Versions: v1alpha
- `DELETE https://beyondcorp.googleapis.com/v1alpha/{+name}`
- Deletes a single Connection.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `beyondcorp.projects.locations.connections.get`

- Versions: v1alpha
- `GET https://beyondcorp.googleapis.com/v1alpha/{+name}`
- Gets details of a single Connection.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Connection`

### `beyondcorp.projects.locations.connections.getIamPolicy`

- Versions: v1alpha
- `GET https://beyondcorp.googleapis.com/v1alpha/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleIamV1Policy`

### `beyondcorp.projects.locations.connections.list`

- Versions: v1alpha
- `GET https://beyondcorp.googleapis.com/v1alpha/{+parent}/connections`
- Lists Connections in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListConnectionsResponse`

### `beyondcorp.projects.locations.connections.resolve`

- Versions: v1alpha
- `GET https://beyondcorp.googleapis.com/v1alpha/{+parent}/connections:resolve`
- Resolves connections details for a given connector. An internal method called by a connector to find connections to connect to.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ResolveConnectionsResponse`

### `beyondcorp.projects.locations.connections.setIamPolicy`

- Versions: v1alpha
- `POST https://beyondcorp.googleapis.com/v1alpha/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1SetIamPolicyRequest`; Response: `GoogleIamV1Policy`

### `beyondcorp.projects.locations.connectors.delete`

- Versions: v1alpha
- `DELETE https://beyondcorp.googleapis.com/v1alpha/{+name}`
- Deletes a single Connector.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `beyondcorp.projects.locations.connectors.get`

- Versions: v1alpha
- `GET https://beyondcorp.googleapis.com/v1alpha/{+name}`
- Gets details of a single Connector.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Connector`

### `beyondcorp.projects.locations.connectors.getIamPolicy`

- Versions: v1alpha
- `GET https://beyondcorp.googleapis.com/v1alpha/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleIamV1Policy`

### `beyondcorp.projects.locations.connectors.list`

- Versions: v1alpha
- `GET https://beyondcorp.googleapis.com/v1alpha/{+parent}/connectors`
- Lists Connectors in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListConnectorsResponse`

### `beyondcorp.projects.locations.connectors.resolveInstanceConfig`

- Versions: v1alpha
- `GET https://beyondcorp.googleapis.com/v1alpha/{+connector}:resolveInstanceConfig`
- Gets instance configuration for a given connector. An internal method called by a connector to get its container config.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ResolveInstanceConfigResponse`

### `beyondcorp.projects.locations.connectors.setIamPolicy`

- Versions: v1alpha
- `POST https://beyondcorp.googleapis.com/v1alpha/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1SetIamPolicyRequest`; Response: `GoogleIamV1Policy`

### `beyondcorp.projects.locations.get`

- Versions: v1, v1alpha
- `GET https://beyondcorp.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudLocationLocation`

### `beyondcorp.projects.locations.insights.configuredInsight`

- Versions: v1alpha
- `GET https://beyondcorp.googleapis.com/v1alpha/{+insight}:configuredInsight`
- Gets the value for a selected particular insight based on the provided filters. Use the organization level path for fetching at org level and project level path for fetching the insight value specific to a particular project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudBeyondcorpSaasplatformInsightsV1alphaConfiguredInsightResponse`

### `beyondcorp.projects.locations.insights.get`

- Versions: v1alpha
- `GET https://beyondcorp.googleapis.com/v1alpha/{+name}`
- Gets the value for a selected particular insight with default configuration. The default aggregation level is 'DAILY' and no grouping will be applied or default grouping if applicable. The data will be returned for recent 7 days starting the day before. The insight data size will be limited to 50 rows. Use the organization level path for fetching at org level and project level path for fetching the insight value specific to a particular project. Setting the `view` to `BASIC` will only return the metadata for the insight.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudBeyondcorpSaasplatformInsightsV1alphaInsight`

### `beyondcorp.projects.locations.insights.list`

- Versions: v1alpha
- `GET https://beyondcorp.googleapis.com/v1alpha/{+parent}/insights`
- Lists for all the available insights that could be fetched from the system. Allows to filter using category. Setting the `view` to `BASIC` will let you iterate over the list of insight metadatas.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudBeyondcorpSaasplatformInsightsV1alphaListInsightsResponse`

### `beyondcorp.projects.locations.list`

- Versions: v1, v1alpha
- `GET https://beyondcorp.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudLocationListLocationsResponse`

### `beyondcorp.projects.locations.operations.cancel`

- Versions: v1, v1alpha
- `POST https://beyondcorp.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleLongrunningCancelOperationRequest`; Response: `Empty`

### `beyondcorp.projects.locations.operations.delete`

- Versions: v1, v1alpha
- `DELETE https://beyondcorp.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `beyondcorp.projects.locations.operations.get`

- Versions: v1, v1alpha
- `GET https://beyondcorp.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `beyondcorp.projects.locations.operations.list`

- Versions: v1, v1alpha
- `GET https://beyondcorp.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `beyondcorp.projects.locations.securityGateways.applications.create`

- Versions: v1, v1alpha
- `POST https://beyondcorp.googleapis.com/v1/{+parent}/applications`
- Creates a new Application in the parent `projects/{projectsId}/locations/{locationsId}/securityGateways/{securityGatewaysId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudBeyondcorpSecuritygatewaysV1Application` (v1)](../../rest-schemas/beyondcorp/beyondcorp-1.md#googlecloudbeyondcorpsecuritygatewaysv1application), [`GoogleCloudBeyondcorpSecuritygatewaysV1alphaApplication` (v1alpha)](../../rest-schemas/beyondcorp/beyondcorp-1.md#googlecloudbeyondcorpsecuritygatewaysv1alphaapplication); Response: `GoogleLongrunningOperation`

### `beyondcorp.projects.locations.securityGateways.applications.delete`

- Versions: v1, v1alpha
- `DELETE https://beyondcorp.googleapis.com/v1/{+name}`
- Deletes a single application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `beyondcorp.projects.locations.securityGateways.applications.get`

- Versions: v1, v1alpha
- `GET https://beyondcorp.googleapis.com/v1/{+name}`
- Gets details of a single Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudBeyondcorpSecuritygatewaysV1Application` (v1)](../../rest-schemas/beyondcorp/beyondcorp-1.md#googlecloudbeyondcorpsecuritygatewaysv1application), [`GoogleCloudBeyondcorpSecuritygatewaysV1alphaApplication` (v1alpha)](../../rest-schemas/beyondcorp/beyondcorp-1.md#googlecloudbeyondcorpsecuritygatewaysv1alphaapplication)

### `beyondcorp.projects.locations.securityGateways.applications.getIamPolicy`

- Versions: v1, v1alpha
- `GET https://beyondcorp.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleIamV1Policy`

### `beyondcorp.projects.locations.securityGateways.applications.list`

- Versions: v1, v1alpha
- `GET https://beyondcorp.googleapis.com/v1/{+parent}/applications`
- Lists Applications in the parent `projects/{projectsId}/locations/{locationsId}/securityGateways/{securityGatewaysId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudBeyondcorpSecuritygatewaysV1ListApplicationsResponse` (v1)](../../rest-schemas/beyondcorp/beyondcorp-1.md#googlecloudbeyondcorpsecuritygatewaysv1listapplicationsresponse), [`GoogleCloudBeyondcorpSecuritygatewaysV1alphaListApplicationsResponse` (v1alpha)](../../rest-schemas/beyondcorp/beyondcorp-1.md#googlecloudbeyondcorpsecuritygatewaysv1alphalistapplicationsresponse)

### `beyondcorp.projects.locations.securityGateways.applications.patch`

- Versions: v1, v1alpha
- `PATCH https://beyondcorp.googleapis.com/v1/{+name}`
- Updates the parameters of a single Application.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudBeyondcorpSecuritygatewaysV1Application` (v1)](../../rest-schemas/beyondcorp/beyondcorp-1.md#googlecloudbeyondcorpsecuritygatewaysv1application), [`GoogleCloudBeyondcorpSecuritygatewaysV1alphaApplication` (v1alpha)](../../rest-schemas/beyondcorp/beyondcorp-1.md#googlecloudbeyondcorpsecuritygatewaysv1alphaapplication); Response: `GoogleLongrunningOperation`

### `beyondcorp.projects.locations.securityGateways.applications.setIamPolicy`

- Versions: v1, v1alpha
- `POST https://beyondcorp.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1SetIamPolicyRequest`; Response: `GoogleIamV1Policy`

### `beyondcorp.projects.locations.securityGateways.applications.testIamPermissions`

- Versions: v1, v1alpha
- `POST https://beyondcorp.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1TestIamPermissionsRequest`; Response: `GoogleIamV1TestIamPermissionsResponse`

### `beyondcorp.projects.locations.securityGateways.create`

- Versions: v1, v1alpha
- `POST https://beyondcorp.googleapis.com/v1/{+parent}/securityGateways`
- Creates a new Security Gateway in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudBeyondcorpSecuritygatewaysV1SecurityGateway` (v1)](../../rest-schemas/beyondcorp/beyondcorp-1.md#googlecloudbeyondcorpsecuritygatewaysv1securitygateway), [`GoogleCloudBeyondcorpSecuritygatewaysV1alphaSecurityGateway` (v1alpha)](../../rest-schemas/beyondcorp/beyondcorp-1.md#googlecloudbeyondcorpsecuritygatewaysv1alphasecuritygateway); Response: `GoogleLongrunningOperation`

### `beyondcorp.projects.locations.securityGateways.delete`

- Versions: v1, v1alpha
- `DELETE https://beyondcorp.googleapis.com/v1/{+name}`
- Deletes a single SecurityGateway.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `beyondcorp.projects.locations.securityGateways.get`

- Versions: v1, v1alpha
- `GET https://beyondcorp.googleapis.com/v1/{+name}`
- Gets details of a single SecurityGateway.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudBeyondcorpSecuritygatewaysV1SecurityGateway` (v1)](../../rest-schemas/beyondcorp/beyondcorp-1.md#googlecloudbeyondcorpsecuritygatewaysv1securitygateway), [`GoogleCloudBeyondcorpSecuritygatewaysV1alphaSecurityGateway` (v1alpha)](../../rest-schemas/beyondcorp/beyondcorp-1.md#googlecloudbeyondcorpsecuritygatewaysv1alphasecuritygateway)

### `beyondcorp.projects.locations.securityGateways.getIamPolicy`

- Versions: v1, v1alpha
- `GET https://beyondcorp.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleIamV1Policy`

### `beyondcorp.projects.locations.securityGateways.list`

- Versions: v1, v1alpha
- `GET https://beyondcorp.googleapis.com/v1/{+parent}/securityGateways`
- Lists SecurityGateways in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudBeyondcorpSecuritygatewaysV1ListSecurityGatewaysResponse` (v1)](../../rest-schemas/beyondcorp/beyondcorp-1.md#googlecloudbeyondcorpsecuritygatewaysv1listsecuritygatewaysresponse), [`GoogleCloudBeyondcorpSecuritygatewaysV1alphaListSecurityGatewaysResponse` (v1alpha)](../../rest-schemas/beyondcorp/beyondcorp-1.md#googlecloudbeyondcorpsecuritygatewaysv1alphalistsecuritygatewaysresponse)

### `beyondcorp.projects.locations.securityGateways.patch`

- Versions: v1, v1alpha
- `PATCH https://beyondcorp.googleapis.com/v1/{+name}`
- Updates the parameters of a single SecurityGateway.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudBeyondcorpSecuritygatewaysV1SecurityGateway` (v1)](../../rest-schemas/beyondcorp/beyondcorp-1.md#googlecloudbeyondcorpsecuritygatewaysv1securitygateway), [`GoogleCloudBeyondcorpSecuritygatewaysV1alphaSecurityGateway` (v1alpha)](../../rest-schemas/beyondcorp/beyondcorp-1.md#googlecloudbeyondcorpsecuritygatewaysv1alphasecuritygateway); Response: `GoogleLongrunningOperation`

### `beyondcorp.projects.locations.securityGateways.setIamPolicy`

- Versions: v1, v1alpha
- `POST https://beyondcorp.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1SetIamPolicyRequest`; Response: `GoogleIamV1Policy`

### `beyondcorp.projects.locations.securityGateways.testIamPermissions`

- Versions: v1, v1alpha
- `POST https://beyondcorp.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1TestIamPermissionsRequest`; Response: `GoogleIamV1TestIamPermissionsResponse`

### Example request

Generated from the Discovery entry of `beyondcorp.organizations.locations.operations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/organizations/ORGANIZATION/locations/LOCATION/operations/OPERATION HTTP/1.1
Host: beyondcorp.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `beyondcorp.organizations.locations.insights.configuredInsight` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `insight` | path | string | yes | Required. The resource name of the insight using the form: `organizations/{organization_id}/locations/{location_id}/insights/{insight_id}` `projects/{project_id}/locations/{location_id}/insights/{insight_id}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/insights/{insightsId}`. In the text, `projects/{project_id}/locations/{location_id}/insights/{insight_id}` (route of `beyondcorp.projects.locations.insights.configuredInsight`) names another route, not this method (see Notes). |
| `aggregation` | query | string enum | yes | Required. Aggregation type. Available aggregation could be fetched by calling insight list and get APIs in `BASIC` view. Values: `AGGREGATION_UNSPECIFIED`, `HOURLY`, `DAILY`, `WEEKLY`, `MONTHLY`, `CUSTOM_DATE_RANGE`. |
| `customGrouping.fieldFilter` | query | string | no | Optional. Filterable parameters to be added to the grouping clause. Available fields could be fetched by calling insight list and get APIs in `BASIC` view. `=` is the only comparison operator supported. `AND` is the only logical operator supported. Usage: field_filter="fieldName1=fieldVal1 AND fieldName2=fieldVal2". NOTE: Only `AND` conditions are allowed. NOTE: Use the `filter_alias` from `Insight.Metadata.Field` message for the filtering the corresponding fields in this filter field. (These expressions are based on the filter language described at https://google.aip.dev/160). |
| `customGrouping.groupFields` | query | repeated string | conditional | Required. Fields to be used for grouping. NOTE: Use the `filter_alias` from `Insight.Metadata.Field` message for declaring the fields to be grouped-by here. |
| `endTime` | query | string (google-datetime) | yes | Required. Ending time for the duration for which insight is to be pulled. |
| `fieldFilter` | query | string | no | Optional. Other filterable/configurable parameters as applicable to the selected insight. Available fields could be fetched by calling insight list and get APIs in `BASIC` view. `=` is the only comparison operator supported. `AND` is the only logical operator supported. Usage: field_filter="fieldName1=fieldVal1 AND fieldName2=fieldVal2". NOTE: Only `AND` conditions are allowed. NOTE: Use the `filter_alias` from `Insight.Metadata.Field` message for the filtering the corresponding fields in this filter field. (These expressions are based on the filter language described at https://google.aip.dev/160). |
| `group` | query | string | no | Optional. Group id of the available groupings for the insight. Available groupings could be fetched by calling insight list and get APIs in `BASIC` view. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. Used to fetch the page represented by the token. Fetches the first page when not set. In the REST JSON response the field is `nextPageToken` (`GoogleCloudBeyondcorpSaasplatformInsightsV1alphaConfiguredInsightResponse`); pass its value as `pageToken`. |
| `startTime` | query | string (google-datetime) | yes | Required. Starting time for the duration for which insight is to be pulled. |

### `beyondcorp.organizations.locations.insights.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the insight using the form: `organizations/{organization_id}/locations/{location_id}/insights/{insight_id}` `projects/{project_id}/locations/{location_id}/insights/{insight_id}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/insights/{insightsId}`. In the text, `projects/{project_id}/locations/{location_id}/insights/{insight_id}` (route of `beyondcorp.projects.locations.insights.get`) names another route, not this method (see Notes). |
| `view` | query | string enum | yes | Required. Metadata only or full data view. Values: `INSIGHT_VIEW_UNSPECIFIED`, `BASIC`, `FULL`. |

### `beyondcorp.organizations.locations.insights.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of InsightMetadata using the form: `organizations/{organization_id}/locations/{location}` `projects/{project_id}/locations/{location_id}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. In the text, `projects/{project_id}/locations/{location_id}` (route of `beyondcorp.projects.locations.insights.list`) names another route, not this method (see Notes). |
| `aggregation` | query | string enum | no | Optional. Aggregation type. The default is 'DAILY'. Values: `AGGREGATION_UNSPECIFIED`, `HOURLY`, `DAILY`, `WEEKLY`, `MONTHLY`, `CUSTOM_DATE_RANGE`. |
| `endTime` | query | string (google-datetime) | no | Optional. Ending time for the duration for which insights are to be pulled. The default is the current time. |
| `filter` | query | string | no | Optional. Filter expression to restrict the insights returned. Supported filter fields: \* `type` \* `category` \* `subCategory` Examples: \* "category = application AND type = count" \* "category = application AND subCategory = iap" \* "type = status" Allowed values: \* type: \[count, latency, status, list\] \* category: \[application, device, request, security\] \* subCategory: \[iap, caa, webprotect\] NOTE: Only equality based comparison is allowed. Only `AND` conjunction is allowed. NOTE: The 'AND' in the filter field needs to be in capital letters only. NOTE: Just filtering on `subCategory` is not allowed. It should be passed in with the parent `category` too. (These expressions are based on the filter language described at https://google.aip.dev/160). |
| `orderBy` | query | string | no | Optional. Hint for how to order the results. This is currently ignored. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. NOTE: Default page size is 50. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`GoogleCloudBeyondcorpSaasplatformInsightsV1alphaListInsightsResponse`); pass its value as `pageToken`. |
| `startTime` | query | string (google-datetime) | no | Optional. Starting time for the duration for which insights are to be pulled. The default is 7 days before the current time. |
| `view` | query | string enum | yes | Required. List only metadata or full data. Values: `INSIGHT_VIEW_UNSPECIFIED`, `BASIC`, `FULL`. |

### `beyondcorp.organizations.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/operations/{operationsId}`. |

### `beyondcorp.organizations.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/operations/{operationsId}`. |

### `beyondcorp.organizations.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/operations/{operationsId}`. |

### `beyondcorp.organizations.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `beyondcorp.organizations.locations.subscriptions.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/subscriptions/{subscriptionsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `beyondcorp.organizations.locations.subscriptions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the subscription location using the form: `organizations/{organization_id}/locations/{location}` |

### `beyondcorp.organizations.locations.subscriptions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of Subscription using the form: `organizations/{organization_id}/locations/{location}/subscriptions/{subscription_id}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/subscriptions/{subscriptionsId}`. |

### `beyondcorp.organizations.locations.subscriptions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of Subscription using the form: `organizations/{organization_id}/locations/{location}` |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of items to return. If not specified, a default value of 50 will be used by the service. Regardless of the page_size value, the response may include a partial list and a caller should only rely on response's next_page_token to determine if there are more instances left to be queried. In the REST JSON response the field is `nextPageToken` (`GoogleCloudBeyondcorpSaasplatformSubscriptionsV1alphaListSubscriptionsResponse`). |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous ListSubscriptionsRequest, if any. In the REST JSON response the field is `nextPageToken` (`GoogleCloudBeyondcorpSaasplatformSubscriptionsV1alphaListSubscriptionsResponse`); pass its value as `pageToken`. |

### `beyondcorp.organizations.locations.subscriptions.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Unique resource name of the Subscription. The name is ignored when creating a subscription. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/subscriptions/{subscriptionsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the Subscription resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. Mutable fields: seat_count. In the REST URL, send each path in lowerCamelCase: `seatCount` (see Notes). |

### `beyondcorp.organizations.locations.subscriptions.restart` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/subscriptions/{subscriptionsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `beyondcorp.projects.locations.appConnections.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. BeyondCorp Connector name using the form: `projects/{project_id}/locations/{location_id}/appConnections/{app_connection_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/appConnections/{appConnectionsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if the original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | Optional. If set, validates request by executing a dry-run which would not alter the resource in any way. |

### `beyondcorp.projects.locations.appConnections.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. BeyondCorp AppConnection name using the form: `projects/{project_id}/locations/{location_id}/appConnections/{app_connection_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/appConnections/{appConnectionsId}`. |

### `beyondcorp.projects.locations.appConnections.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/appConnections/{appConnectionsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `beyondcorp.projects.locations.appConnections.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the AppConnection location using the form: `projects/{project_id}/locations/{location_id}` |
| `filter` | query | string | no | Optional. A filter specifying constraints of a list operation. |
| `orderBy` | query | string | no | Optional. Specifies the ordering of results. See Sorting order (https://cloud.google.com/apis/design/design_patterns#sorting_order) for more information. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of items to return. If not specified, a default value of 50 will be used by the service. Regardless of the page_size value, the response may include a partial list and a caller should only rely on response's next_page_token to determine if there are more instances left to be queried. In the REST JSON response the field is `nextPageToken` (`GoogleCloudBeyondcorpAppconnectionsV1ListAppConnectionsResponse`). |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous ListAppConnectionsRequest, if any. In the REST JSON response the field is `nextPageToken` (`GoogleCloudBeyondcorpAppconnectionsV1ListAppConnectionsResponse`); pass its value as `pageToken`. |

### `beyondcorp.projects.locations.appConnections.resolve` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the AppConnection location using the form: `projects/{project_id}/locations/{location_id}` |
| `appConnectorId` | query | string | yes | Required. BeyondCorp Connector name of the connector associated with those AppConnections using the form: `projects/{project_id}/locations/{location_id}/appConnectors/{app_connector_id}` |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of items to return. If not specified, a default value of 50 will be used by the service. Regardless of the page_size value, the response may include a partial list and a caller should only rely on response's next_page_token to determine if there are more instances left to be queried. In the REST JSON response the field is `nextPageToken` (`GoogleCloudBeyondcorpAppconnectionsV1ResolveAppConnectionsResponse`). |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous ResolveAppConnectionsResponse, if any. In the REST JSON response the field is `nextPageToken` (`GoogleCloudBeyondcorpAppconnectionsV1ResolveAppConnectionsResponse`); pass its value as `pageToken`. |

### `beyondcorp.projects.locations.appConnections.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/appConnections/{appConnectionsId}`. |

### `beyondcorp.projects.locations.appConnections.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/appConnections/{appConnectionsId}`. |

### `beyondcorp.projects.locations.appConnectors.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. BeyondCorp AppConnector name using the form: `projects/{project_id}/locations/{location_id}/appConnectors/{app_connector_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/appConnectors/{appConnectorsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | Optional. If set, validates request by executing a dry-run which would not alter the resource in any way. |

### `beyondcorp.projects.locations.appConnectors.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. BeyondCorp AppConnector name using the form: `projects/{project_id}/locations/{location_id}/appConnectors/{app_connector_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/appConnectors/{appConnectorsId}`. |

### `beyondcorp.projects.locations.appConnectors.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/appConnectors/{appConnectorsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `beyondcorp.projects.locations.appConnectors.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the AppConnector location using the form: `projects/{project_id}/locations/{location_id}` |
| `filter` | query | string | no | Optional. A filter specifying constraints of a list operation. |
| `orderBy` | query | string | no | Optional. Specifies the ordering of results. See Sorting order (https://cloud.google.com/apis/design/design_patterns#sorting_order) for more information. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of items to return. If not specified, a default value of 50 will be used by the service. Regardless of the page_size value, the response may include a partial list and a caller should only rely on response's next_page_token to determine if there are more instances left to be queried. In the REST JSON response the field is `nextPageToken` (`GoogleCloudBeyondcorpAppconnectorsV1ListAppConnectorsResponse`). |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous ListAppConnectorsRequest, if any. In the REST JSON response the field is `nextPageToken` (`GoogleCloudBeyondcorpAppconnectorsV1ListAppConnectorsResponse`); pass its value as `pageToken`. |

### `beyondcorp.projects.locations.appConnectors.resolveInstanceConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `appConnector` | path | string | yes | Required. BeyondCorp AppConnector name using the form: `projects/{project_id}/locations/{location_id}/appConnectors/{app_connector}` |

### `beyondcorp.projects.locations.appConnectors.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/appConnectors/{appConnectorsId}`. |

### `beyondcorp.projects.locations.appConnectors.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/appConnectors/{appConnectorsId}`. |

### `beyondcorp.projects.locations.appGateways.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. BeyondCorp AppGateway name using the form: `projects/{project_id}/locations/{location_id}/appGateways/{app_gateway_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/appGateways/{appGatewaysId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | Optional. If set, validates request by executing a dry-run which would not alter the resource in any way. |

### `beyondcorp.projects.locations.appGateways.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. BeyondCorp AppGateway name using the form: `projects/{project_id}/locations/{location_id}/appGateways/{app_gateway_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/appGateways/{appGatewaysId}`. |

### `beyondcorp.projects.locations.appGateways.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/appGateways/{appGatewaysId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `beyondcorp.projects.locations.appGateways.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the AppGateway location using the form: `projects/{project_id}/locations/{location_id}` |
| `filter` | query | string | no | Optional. A filter specifying constraints of a list operation. |
| `orderBy` | query | string | no | Optional. Specifies the ordering of results. See Sorting order (https://cloud.google.com/apis/design/design_patterns#sorting_order) for more information. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of items to return. If not specified, a default value of 50 will be used by the service. Regardless of the page_size value, the response may include a partial list and a caller should only rely on response's next_page_token to determine if there are more instances left to be queried. In the REST JSON response the field is `nextPageToken` (`ListAppGatewaysResponse`). |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous ListAppGatewaysRequest, if any. In the REST JSON response the field is `nextPageToken` (`ListAppGatewaysResponse`); pass its value as `pageToken`. |

### `beyondcorp.projects.locations.appGateways.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/appGateways/{appGatewaysId}`. |

### `beyondcorp.projects.locations.appGateways.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/appGateways/{appGatewaysId}`. |

### `beyondcorp.projects.locations.applicationDomains.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/applicationDomains/{applicationDomainsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `beyondcorp.projects.locations.applicationDomains.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/applicationDomains/{applicationDomainsId}`. |

### `beyondcorp.projects.locations.applicationDomains.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/applicationDomains/{applicationDomainsId}`. |

### `beyondcorp.projects.locations.applications.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/applications/{applicationsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `beyondcorp.projects.locations.applications.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/applications/{applicationsId}`. |

### `beyondcorp.projects.locations.applications.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/applications/{applicationsId}`. |

### `beyondcorp.projects.locations.connections.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. BeyondCorp Connector name using the form: `projects/{project_id}/locations/{location_id}/connections/{connection_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/connections/{connectionsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | Optional. If set, validates request by executing a dry-run which would not alter the resource in any way. |

### `beyondcorp.projects.locations.connections.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. BeyondCorp Connection name using the form: `projects/{project_id}/locations/{location_id}/connections/{connection_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/connections/{connectionsId}`. |

### `beyondcorp.projects.locations.connections.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/connections/{connectionsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `beyondcorp.projects.locations.connections.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the connection location using the form: `projects/{project_id}/locations/{location_id}` |
| `filter` | query | string | no | Optional. A filter specifying constraints of a list operation. |
| `orderBy` | query | string | no | Optional. Specifies the ordering of results. See Sorting order (https://cloud.google.com/apis/design/design_patterns#sorting_order) for more information. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of items to return. If not specified, a default value of 50 will be used by the service. Regardless of the page_size value, the response may include a partial list and a caller should only rely on response's next_page_token to determine if there are more instances left to be queried. In the REST JSON response the field is `nextPageToken` (`ListConnectionsResponse`). |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous ListConnectionsRequest, if any. In the REST JSON response the field is `nextPageToken` (`ListConnectionsResponse`); pass its value as `pageToken`. |

### `beyondcorp.projects.locations.connections.resolve` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the connection location using the form: `projects/{project_id}/locations/{location_id}` |
| `connectorId` | query | string | yes | Required. BeyondCorp Connector name of the connector associated with those connections using the form: `projects/{project_id}/locations/{location_id}/connectors/{connector_id}` |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of items to return. If not specified, a default value of 50 will be used by the service. Regardless of the page_size value, the response may include a partial list and a caller should only rely on response's next_page_token to determine if there are more instances left to be queried. In the REST JSON response the field is `nextPageToken` (`ResolveConnectionsResponse`). |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous ResolveConnectionsResponse, if any. In the REST JSON response the field is `nextPageToken` (`ResolveConnectionsResponse`); pass its value as `pageToken`. |

### `beyondcorp.projects.locations.connections.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/connections/{connectionsId}`. |

### `beyondcorp.projects.locations.connectors.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. BeyondCorp Connector name using the form: `projects/{project_id}/locations/{location_id}/connectors/{connector_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/connectors/{connectorsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | Optional. If set, validates request by executing a dry-run which would not alter the resource in any way. |

### `beyondcorp.projects.locations.connectors.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. BeyondCorp Connector name using the form: `projects/{project_id}/locations/{location_id}/connectors/{connector_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/connectors/{connectorsId}`. |

### `beyondcorp.projects.locations.connectors.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/connectors/{connectorsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `beyondcorp.projects.locations.connectors.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the connector location using the form: `projects/{project_id}/locations/{location_id}` |
| `filter` | query | string | no | Optional. A filter specifying constraints of a list operation. |
| `orderBy` | query | string | no | Optional. Specifies the ordering of results. See Sorting order (https://cloud.google.com/apis/design/design_patterns#sorting_order) for more information. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of items to return. If not specified, a default value of 50 will be used by the service. Regardless of the page_size value, the response may include a partial list and a caller should only rely on response's next_page_token to determine if there are more instances left to be queried. In the REST JSON response the field is `nextPageToken` (`ListConnectorsResponse`). |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous ListConnectorsRequest, if any. In the REST JSON response the field is `nextPageToken` (`ListConnectorsResponse`); pass its value as `pageToken`. |

### `beyondcorp.projects.locations.connectors.resolveInstanceConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `connector` | path | string | yes | Required. BeyondCorp Connector name using the form: `projects/{project_id}/locations/{location_id}/connectors/{connector}` |

### `beyondcorp.projects.locations.connectors.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/connectors/{connectorsId}`. |

### `beyondcorp.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `beyondcorp.projects.locations.insights.configuredInsight` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `insight` | path | string | yes | Required. The resource name of the insight using the form: `organizations/{organization_id}/locations/{location_id}/insights/{insight_id}` `projects/{project_id}/locations/{location_id}/insights/{insight_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/insights/{insightsId}`. In the text, `organizations/{organization_id}/locations/{location_id}/insights/{insight_id}` (route of `beyondcorp.organizations.locations.insights.configuredInsight`) names another route, not this method (see Notes). |
| `aggregation` | query | string enum | yes | Required. Aggregation type. Available aggregation could be fetched by calling insight list and get APIs in `BASIC` view. Values: `AGGREGATION_UNSPECIFIED`, `HOURLY`, `DAILY`, `WEEKLY`, `MONTHLY`, `CUSTOM_DATE_RANGE`. |
| `customGrouping.fieldFilter` | query | string | no | Optional. Filterable parameters to be added to the grouping clause. Available fields could be fetched by calling insight list and get APIs in `BASIC` view. `=` is the only comparison operator supported. `AND` is the only logical operator supported. Usage: field_filter="fieldName1=fieldVal1 AND fieldName2=fieldVal2". NOTE: Only `AND` conditions are allowed. NOTE: Use the `filter_alias` from `Insight.Metadata.Field` message for the filtering the corresponding fields in this filter field. (These expressions are based on the filter language described at https://google.aip.dev/160). |
| `customGrouping.groupFields` | query | repeated string | conditional | Required. Fields to be used for grouping. NOTE: Use the `filter_alias` from `Insight.Metadata.Field` message for declaring the fields to be grouped-by here. |
| `endTime` | query | string (google-datetime) | yes | Required. Ending time for the duration for which insight is to be pulled. |
| `fieldFilter` | query | string | no | Optional. Other filterable/configurable parameters as applicable to the selected insight. Available fields could be fetched by calling insight list and get APIs in `BASIC` view. `=` is the only comparison operator supported. `AND` is the only logical operator supported. Usage: field_filter="fieldName1=fieldVal1 AND fieldName2=fieldVal2". NOTE: Only `AND` conditions are allowed. NOTE: Use the `filter_alias` from `Insight.Metadata.Field` message for the filtering the corresponding fields in this filter field. (These expressions are based on the filter language described at https://google.aip.dev/160). |
| `group` | query | string | no | Optional. Group id of the available groupings for the insight. Available groupings could be fetched by calling insight list and get APIs in `BASIC` view. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. Used to fetch the page represented by the token. Fetches the first page when not set. In the REST JSON response the field is `nextPageToken` (`GoogleCloudBeyondcorpSaasplatformInsightsV1alphaConfiguredInsightResponse`); pass its value as `pageToken`. |
| `startTime` | query | string (google-datetime) | yes | Required. Starting time for the duration for which insight is to be pulled. |

### `beyondcorp.projects.locations.insights.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the insight using the form: `organizations/{organization_id}/locations/{location_id}/insights/{insight_id}` `projects/{project_id}/locations/{location_id}/insights/{insight_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/insights/{insightsId}`. In the text, `organizations/{organization_id}/locations/{location_id}/insights/{insight_id}` (route of `beyondcorp.organizations.locations.insights.get`) names another route, not this method (see Notes). |
| `view` | query | string enum | yes | Required. Metadata only or full data view. Values: `INSIGHT_VIEW_UNSPECIFIED`, `BASIC`, `FULL`. |

### `beyondcorp.projects.locations.insights.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of InsightMetadata using the form: `organizations/{organization_id}/locations/{location}` `projects/{project_id}/locations/{location_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. In the text, `organizations/{organization_id}/locations/{location}` (route of `beyondcorp.organizations.locations.insights.list`) names another route, not this method (see Notes). |
| `aggregation` | query | string enum | no | Optional. Aggregation type. The default is 'DAILY'. Values: `AGGREGATION_UNSPECIFIED`, `HOURLY`, `DAILY`, `WEEKLY`, `MONTHLY`, `CUSTOM_DATE_RANGE`. |
| `endTime` | query | string (google-datetime) | no | Optional. Ending time for the duration for which insights are to be pulled. The default is the current time. |
| `filter` | query | string | no | Optional. Filter expression to restrict the insights returned. Supported filter fields: \* `type` \* `category` \* `subCategory` Examples: \* "category = application AND type = count" \* "category = application AND subCategory = iap" \* "type = status" Allowed values: \* type: \[count, latency, status, list\] \* category: \[application, device, request, security\] \* subCategory: \[iap, caa, webprotect\] NOTE: Only equality based comparison is allowed. Only `AND` conjunction is allowed. NOTE: The 'AND' in the filter field needs to be in capital letters only. NOTE: Just filtering on `subCategory` is not allowed. It should be passed in with the parent `category` too. (These expressions are based on the filter language described at https://google.aip.dev/160). |
| `orderBy` | query | string | no | Optional. Hint for how to order the results. This is currently ignored. |
| `pageSize` | query | integer (int32) | no | Optional. Requested page size. Server may return fewer items than requested. If unspecified, server will pick an appropriate default. NOTE: Default page size is 50. |
| `pageToken` | query | string | no | Optional. A token identifying a page of results the server should return. In the REST JSON response the field is `nextPageToken` (`GoogleCloudBeyondcorpSaasplatformInsightsV1alphaListInsightsResponse`); pass its value as `pageToken`. |
| `startTime` | query | string (google-datetime) | no | Optional. Starting time for the duration for which insights are to be pulled. The default is 7 days before the current time. |
| `view` | query | string enum | yes | Required. List only metadata or full data. Values: `INSIGHT_VIEW_UNSPECIFIED`, `BASIC`, `FULL`. |

### `beyondcorp.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudLocationListLocationsResponse`); pass its value as `pageToken`. |

### `beyondcorp.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `beyondcorp.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `beyondcorp.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `beyondcorp.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `beyondcorp.projects.locations.securityGateways.applications.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the parent SecurityGateway using the form: `projects/{project_id}/locations/global/securityGateways/{security_gateway_id}` |
| `applicationId` | query | string | no | Optional. User-settable Application resource ID. \* Must start with a letter. \* Must contain between 4-63 characters from `/a-z-/`. \* Must end with a number or letter. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. |

### `beyondcorp.projects.locations.securityGateways.applications.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/securityGateways/{securityGatewaysId}/applications/{applicationsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | Optional. If set, validates request by executing a dry-run which would not alter the resource in any way. |

### `beyondcorp.projects.locations.securityGateways.applications.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the Application using the form. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/securityGateways/{securityGatewaysId}/applications/{applicationsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `beyondcorp.projects.locations.securityGateways.applications.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/securityGateways/{securityGatewaysId}/applications/{applicationsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `beyondcorp.projects.locations.securityGateways.applications.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent location to which the resources belong. `projects/{project_id}/locations/global/securityGateways/{security_gateway_id}` |
| `filter` | query | string | no | Optional. A filter specifying constraints of a list operation. All fields in the Application message are supported. For example, the following query will return the Application with displayName "test-application" For more information, please refer to https://google.aip.dev/160. |
| `orderBy` | query | string | no | Optional. Specifies the ordering of results. See Sorting order (https://cloud.google.com/apis/design/design_patterns#sorting_order) for more information. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of items to return. If not specified, a default value of 50 will be used by the service. Regardless of the page_size value, the response may include a partial list and a caller should only rely on response's next_page_token to determine if there are more instances left to be queried. In the REST JSON response the field is `nextPageToken` (`GoogleCloudBeyondcorpSecuritygatewaysV1ListApplicationsResponse`). |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous ListApplicationsRequest, if any. In the REST JSON response the field is `nextPageToken` (`GoogleCloudBeyondcorpSecuritygatewaysV1ListApplicationsResponse`); pass its value as `pageToken`. |

### `beyondcorp.projects.locations.securityGateways.applications.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/securityGateways/{securityGatewaysId}/applications/{applicationsId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request timed out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Mutable fields include: display_name. In the REST URL, send each path in lowerCamelCase: `displayName` (see Notes). |

### `beyondcorp.projects.locations.securityGateways.applications.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/securityGateways/{securityGatewaysId}/applications/{applicationsId}`. |

### `beyondcorp.projects.locations.securityGateways.applications.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/securityGateways/{securityGatewaysId}/applications/{applicationsId}`. |

### `beyondcorp.projects.locations.securityGateways.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource project name of the SecurityGateway location using the form: `projects/{project_id}/locations/{location_id}` |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes since the first request. |
| `securityGatewayId` | query | string | no | Optional. User-settable SecurityGateway resource ID. \* Must start with a letter. \* Must contain between 4-63 characters from `/a-z-/`. \* Must end with a number or letter. |

### `beyondcorp.projects.locations.securityGateways.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. BeyondCorp SecurityGateway name using the form: `projects/{project_id}/locations/{location_id}/securityGateways/{security_gateway_id}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/securityGateways/{securityGatewaysId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `validateOnly` | query | boolean | no | Optional. If set, validates request by executing a dry-run which would not alter the resource in any way. |

### `beyondcorp.projects.locations.securityGateways.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the PartnerTenant using the form. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/securityGateways/{securityGatewaysId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `beyondcorp.projects.locations.securityGateways.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/securityGateways/{securityGatewaysId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `beyondcorp.projects.locations.securityGateways.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent location to which the resources belong. `projects/{project_id}/locations/{location_id}/` |
| `filter` | query | string | no | Optional. A filter specifying constraints of a list operation. All fields in the SecurityGateway message are supported. For example, the following query will return the SecurityGateway with displayName "test-security-gateway" For more information, please refer to https://google.aip.dev/160. |
| `orderBy` | query | string | no | Optional. Specifies the ordering of results. See Sorting order (https://cloud.google.com/apis/design/design_patterns#sorting_order) for more information. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of items to return. If not specified, a default value of 50 will be used by the service. Regardless of the page_size value, the response may include a partial list and a caller should only rely on response's next_page_token to determine if there are more instances left to be queried. In the REST JSON response the field is `nextPageToken` (`GoogleCloudBeyondcorpSecuritygatewaysV1ListSecurityGatewaysResponse`). |
| `pageToken` | query | string | no | Optional. The next_page_token value returned from a previous ListSecurityGatewayRequest, if any. In the REST JSON response the field is `nextPageToken` (`GoogleCloudBeyondcorpSecuritygatewaysV1ListSecurityGatewaysResponse`); pass its value as `pageToken`. |

### `beyondcorp.projects.locations.securityGateways.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of the resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/securityGateways/{securityGatewaysId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID so that if you must retry your request, the server will know to ignore the request if it has already been completed. The server will guarantee that for at least 60 minutes after the first request. For example, consider a situation where you make an initial request and the request timed out. If you make the request again with the same request ID, the server can check if original operation with the same request ID was received, and if so, will ignore the second request. This prevents clients from accidentally creating duplicate commitments. The request ID must be a valid UUID with the exception that zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Mutable fields include: display_name, hubs. In the REST URL, send each path in lowerCamelCase: `displayName` (see Notes). |

### `beyondcorp.projects.locations.securityGateways.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/securityGateways/{securityGatewaysId}`. |

### `beyondcorp.projects.locations.securityGateways.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/securityGateways/{securityGatewaysId}`. |

## Notes

- Generated from the Discovery document(s) v1, v1alpha of `beyondcorp` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/beyondcorp.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261014) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/beyondcorp.v1.json, v1alpha (revision 20261014) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/beyondcorp.v1alpha.json). Resources on this page: organizations, projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/beyondcorp/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Deprecated methods (`deprecated: true` in Discovery): `beyondcorp.projects.locations.appConnections.delete`, `beyondcorp.projects.locations.appConnections.get`, `beyondcorp.projects.locations.appConnections.list`, `beyondcorp.projects.locations.appConnections.resolve`, `beyondcorp.projects.locations.appConnectors.delete`, `beyondcorp.projects.locations.appConnectors.get`, `beyondcorp.projects.locations.appConnectors.list`, `beyondcorp.projects.locations.appConnectors.resolveInstanceConfig`, `beyondcorp.projects.locations.appGateways.delete`, `beyondcorp.projects.locations.appGateways.get`, `beyondcorp.projects.locations.appGateways.list`. Avoid them in new code.
- Corrected from the Discovery document: the description of `beyondcorp.projects.locations.securityGateways.applications.create` is "Creates a new Application in a given project and location.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/securityGateways/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `beyondcorp.projects.locations.securityGateways.applications.list` is "Lists Applications in a given project and location.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/securityGateways/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; the table omits that format and shows the format from the method's `flatPath`, which is the route that the method's URL takes. The original descriptions are in the Discovery documents under Source.
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.".
- Corrected from the Discovery document (the Discovery text is verbatim in the pinned files): the `name` description of `beyondcorp.projects.locations.securityGateways.get` calls the resource a "PartnerTenant" and gives the form `projects/{project_id}/locations/{location_id}/securityGateway/{security_gateway_id}` (singular); the Discovery path pattern is `projects/[^/]+/locations/[^/]+/securityGateways/[^/]+` (`securityGateways`, plural) and the method returns a `GoogleCloudBeyondcorpSecuritygatewaysV1SecurityGateway`, so the resource is a security gateway, not a PartnerTenant. The same singular form appears in the `name` description of `beyondcorp.projects.locations.securityGateways.applications.get` (pattern `projects/[^/]+/locations/[^/]+/securityGateways/[^/]+/applications/[^/]+`).
- Source: https://beyondcorp.googleapis.com/$discovery/rest?version=v1, https://beyondcorp.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
