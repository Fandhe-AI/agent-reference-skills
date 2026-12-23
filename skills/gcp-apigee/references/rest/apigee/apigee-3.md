---
source: https://apigee.googleapis.com/$discovery/rest?version=v1
---

# Apigee API REST API (apigee) (part 3/3)

## Signature / Usage

Base URL: `https://apigee.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `apigee.organizations.environments.update`

- Versions: v1
- `PUT https://apigee.googleapis.com/v1/{+name}`
- Updates an existing environment. When updating properties, you must pass all existing properties to the API, even if they are not being changed. If you omit properties from the payload, the properties are removed. To get the current list of properties for the environment, use the \[Get Environment API\](get). \*\*Note\*\*: Both `PUT` and `POST` methods are supported for updating an existing environment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1Environment`; Response: `GoogleCloudApigeeV1Environment`

### `apigee.organizations.environments.updateDebugmask`

- Versions: v1
- `PATCH https://apigee.googleapis.com/v1/{+name}`
- Updates the debug mask singleton resource for an environment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1DebugMask`; Response: `GoogleCloudApigeeV1DebugMask`

### `apigee.organizations.environments.updateEnvironment`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}`
- Updates an existing environment. When updating properties, you must pass all existing properties to the API, even if they are not being changed. If you omit properties from the payload, the properties are removed. To get the current list of properties for the environment, use the \[Get Environment API\](get). \*\*Note\*\*: Both `PUT` and `POST` methods are supported for updating an existing environment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1Environment`; Response: `GoogleCloudApigeeV1Environment`

### `apigee.organizations.environments.updateSecurityActionsConfig`

- Versions: v1
- `PATCH https://apigee.googleapis.com/v1/{+name}`
- UpdateSecurityActionConfig updates the current SecurityActions configuration. This method is used to enable/disable the feature at the environment level.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1SecurityActionsConfig`; Response: `GoogleCloudApigeeV1SecurityActionsConfig`

### `apigee.organizations.environments.updateTraceConfig`

- Versions: v1
- `PATCH https://apigee.googleapis.com/v1/{+name}`
- Updates the trace configurations in an environment. Note that the repeated fields have replace semantics when included in the field mask and that they will be overwritten by the value of the fields in the request body.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1TraceConfig`; Response: `GoogleCloudApigeeV1TraceConfig`

### `apigee.organizations.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets the profile for an Apigee organization. See Understanding organizations (https://cloud.google.com/apigee/docs/api-platform/fundamentals/organization-structure).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Organization`

### `apigee.organizations.getControlPlaneAccess`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Lists the service accounts allowed to access Apigee control plane directly for limited functionality. \*\*Note\*\*: Available to Apigee hybrid only.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ControlPlaneAccess`

### `apigee.organizations.getDeployedIngressConfig`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets the deployed ingress configuration for an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1IngressConfig`

### `apigee.organizations.getMcpServerConfig`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets the deployed MCP server configuration for an organization. McpServerConfig is an org-scoped singleton (one per organization). The returned configuration may be up to 30 seconds out of date by default.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1McpServerConfig`

### `apigee.organizations.getProjectMapping`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}:getProjectMapping`
- Gets the project ID and region for an Apigee organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1OrganizationProjectMapping`

### `apigee.organizations.getRuntimeConfig`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Get runtime config for an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1RuntimeConfig`

### `apigee.organizations.getSecuritySettings`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- GetSecuritySettings gets the security settings for API Security.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1SecuritySettings`

### `apigee.organizations.getSyncAuthorization`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}:getSyncAuthorization`
- Lists the service accounts with the permissions required to allow the Synchronizer to download environment data from the control plane. An ETag is returned in the response to `getSyncAuthorization`. Pass that ETag when calling \[setSyncAuthorization\](setSyncAuthorization) to ensure that you are updating the correct version. If you don't pass the ETag in the call to `setSyncAuthorization`, then the existing authorization is overwritten indiscriminately. For more information, see Configure the Synchronizer (https://cloud.google.com/apigee/docs/hybrid/latest/synchronizer-access). \*\*Note\*\*: Available to Apigee hybrid only.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1GetSyncAuthorizationRequest`; Response: `GoogleCloudApigeeV1SyncAuthorization`

### `apigee.organizations.hostQueries.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/hostQueries`
- Submit a query at host level to be processed in the background. If the submission of the query succeeds, the API returns a 201 status and an ID that refer to the query. In addition to the HTTP status 201, the `state` of "enqueued" means that the request succeeded.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1Query`; Response: `GoogleCloudApigeeV1AsyncQuery`

### `apigee.organizations.hostQueries.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Get status of a query submitted at host level. If the query is still in progress, the `state` is set to "running" After the query has completed successfully, `state` is set to "completed"
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1AsyncQuery`

### `apigee.organizations.hostQueries.getResult`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- After the query is completed, use this API to retrieve the results. If the request succeeds, and there is a non-zero result set, the result is downloaded to the client as a zipped JSON file. The name of the downloaded file will be: OfflineQueryResult-.zip Example: `OfflineQueryResult-9cfc0d85-0f30-46d6-ae6f-318d0cb961bd.zip`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleApiHttpBody`

### `apigee.organizations.hostQueries.getResultView`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
-
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1AsyncQueryResultView`

### `apigee.organizations.hostQueries.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/hostQueries`
- Return a list of Asynchronous Queries at host level.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListAsyncQueriesResponse`

### `apigee.organizations.hostSecurityReports.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/hostSecurityReports`
- Submit a query at host level to be processed in the background. If the submission of the query succeeds, the API returns a 201 status and an ID that refer to the query. In addition to the HTTP status 201, the `state` of "enqueued" means that the request succeeded.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1SecurityReportQuery`; Response: `GoogleCloudApigeeV1SecurityReport`

### `apigee.organizations.hostSecurityReports.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Get status of a query submitted at host level. If the query is still in progress, the `state` is set to "running" After the query has completed successfully, `state` is set to "completed"
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1SecurityReport`

### `apigee.organizations.hostSecurityReports.getResult`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- After the query is completed, use this API to retrieve the results. If the request succeeds, and there is a non-zero result set, the result is downloaded to the client as a zipped JSON file. The name of the downloaded file will be: OfflineQueryResult-.zip Example: `OfflineQueryResult-9cfc0d85-0f30-46d6-ae6f-318d0cb961bd.zip`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleApiHttpBody`

### `apigee.organizations.hostSecurityReports.getResultView`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- After the query is completed, use this API to view the query result when result size is small.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1SecurityReportResultView`

### `apigee.organizations.hostSecurityReports.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/hostSecurityReports`
- Return a list of Security Reports at host level.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListSecurityReportsResponse`

### `apigee.organizations.hostStats.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Retrieve metrics grouped by dimensions in host level. The types of metrics you can retrieve include traffic, message counts, API call latency, response size, and cache hits and counts. Dimensions let you view metrics in meaningful groups. You can optionally pass dimensions as path parameters to the `stats` API. If dimensions are not specified, the metrics are computed on the entire set of data for the given time range.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Stats`

### `apigee.organizations.instances.attachments.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/attachments`
- Creates a new attachment of an environment to an instance. \*\*Note:\*\* Not supported for Apigee hybrid.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1InstanceAttachment`; Response: `GoogleLongrunningOperation`

### `apigee.organizations.instances.attachments.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes an attachment. \*\*Note:\*\* Not supported for Apigee hybrid.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `apigee.organizations.instances.attachments.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets an attachment. \*\*Note:\*\* Not supported for Apigee hybrid.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1InstanceAttachment`

### `apigee.organizations.instances.attachments.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/attachments`
- Lists all attachments to an instance. \*\*Note:\*\* Not supported for Apigee hybrid.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListInstanceAttachmentsResponse`

### `apigee.organizations.instances.canaryevaluations.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/canaryevaluations`
- Creates a new canary evaluation for an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1CanaryEvaluation`; Response: `GoogleLongrunningOperation`

### `apigee.organizations.instances.canaryevaluations.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets a CanaryEvaluation for an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1CanaryEvaluation`

### `apigee.organizations.instances.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/instances`
- Creates an Apigee runtime instance. The instance is accessible from the authorized network configured on the organization. \*\*Note:\*\* Not supported for Apigee hybrid.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1Instance`; Response: `GoogleLongrunningOperation`

### `apigee.organizations.instances.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes an Apigee runtime instance. The instance stops serving requests and the runtime data is deleted. \*\*Note:\*\* Not supported for Apigee hybrid.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `apigee.organizations.instances.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets the details for an Apigee runtime instance. \*\*Note:\*\* Not supported for Apigee hybrid.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Instance`

### `apigee.organizations.instances.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/instances`
- Lists all Apigee runtime instances for the organization. \*\*Note:\*\* Not supported for Apigee hybrid.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListInstancesResponse`

### `apigee.organizations.instances.natAddresses.activate`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}:activate`
- Activates the NAT address. The Apigee instance can now use this for Internet egress traffic. \*\*Note:\*\* Not supported for Apigee hybrid.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1ActivateNatAddressRequest`; Response: `GoogleLongrunningOperation`

### `apigee.organizations.instances.natAddresses.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/natAddresses`
- Creates a NAT address. The address is created in the RESERVED state and a static external IP address will be provisioned. At this time, the instance will not use this IP address for Internet egress traffic. The address can be activated for use once any required firewall IP whitelisting has been completed. \*\*Note:\*\* Not supported for Apigee hybrid.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1NatAddress`; Response: `GoogleLongrunningOperation`

### `apigee.organizations.instances.natAddresses.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes the NAT address. Connections that are actively using the address are drained before it is removed. \*\*Note:\*\* Not supported for Apigee hybrid.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `apigee.organizations.instances.natAddresses.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets the details of a NAT address. \*\*Note:\*\* Not supported for Apigee hybrid.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1NatAddress`

### `apigee.organizations.instances.natAddresses.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/natAddresses`
- Lists the NAT addresses for an Apigee instance. \*\*Note:\*\* Not supported for Apigee hybrid.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListNatAddressesResponse`

### `apigee.organizations.instances.patch`

- Versions: v1
- `PATCH https://apigee.googleapis.com/v1/{+name}`
- Updates an Apigee runtime instance. You can update the fields described in NodeConfig. No other fields will be updated. \*\*Note:\*\* Not supported for Apigee hybrid.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1Instance`; Response: `GoogleLongrunningOperation`

### `apigee.organizations.instances.reportStatus`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+instance}:reportStatus`
- Reports the latest status for a runtime instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1ReportInstanceStatusRequest`; Response: `GoogleCloudApigeeV1ReportInstanceStatusResponse`

### `apigee.organizations.keyvaluemaps.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/keyvaluemaps`
- Creates a key value map in an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1KeyValueMap`; Response: `GoogleCloudApigeeV1KeyValueMap`

### `apigee.organizations.keyvaluemaps.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes a key value map from an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1KeyValueMap`

### `apigee.organizations.keyvaluemaps.entries.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/entries`
- Creates key value entries in a key value map scoped to an organization, environment, or API proxy. \*\*Note\*\*: Supported for Apigee hybrid 1.8.x and higher.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1KeyValueEntry`; Response: `GoogleCloudApigeeV1KeyValueEntry`

### `apigee.organizations.keyvaluemaps.entries.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes a key value entry from a key value map scoped to an organization, environment, or API proxy. \*\*Notes:\*\* \* After you delete the key value entry, the policy consuming the entry will continue to function with its cached values for a few minutes. This is expected behavior. \* Supported for Apigee hybrid 1.8.x and higher.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1KeyValueEntry`

### `apigee.organizations.keyvaluemaps.entries.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Get the key value entry value for a key value map scoped to an organization, environment, or API proxy. \*\*Note\*\*: Supported for Apigee hybrid 1.8.x and higher.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1KeyValueEntry`

### `apigee.organizations.keyvaluemaps.entries.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/entries`
- Lists key value entries for key values maps scoped to an organization, environment, or API proxy. \*\*Note\*\*: Supported for Apigee hybrid 1.8.x and higher.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListKeyValueEntriesResponse`

### `apigee.organizations.keyvaluemaps.entries.update`

- Versions: v1
- `PUT https://apigee.googleapis.com/v1/{+name}`
- Update key value entry scoped to an organization, environment, or API proxy for an existing key.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1KeyValueEntry`; Response: `GoogleCloudApigeeV1KeyValueEntry`

### `apigee.organizations.keyvaluemaps.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Get the key value map scoped to an organization, environment, or API proxy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1KeyValueMap`

### `apigee.organizations.keyvaluemaps.update`

- Versions: v1
- `PUT https://apigee.googleapis.com/v1/{+name}`
- Update the key value map scoped to an organization, environment, or API proxy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1KeyValueMap`; Response: `GoogleCloudApigeeV1KeyValueMap`

### `apigee.organizations.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}`
- Lists the Apigee organizations and associated Google Cloud projects that you have permission to access. See Understanding organizations (https://cloud.google.com/apigee/docs/api-platform/fundamentals/organization-structure).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListOrganizationsResponse`

### `apigee.organizations.operations.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `apigee.organizations.operations.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningListOperationsResponse`

### `apigee.organizations.optimizedHostStats.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Similar to GetHostStats except that the response is less verbose.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1OptimizedStats`

### `apigee.organizations.reports.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/reports`
- Creates a Custom Report for an Organization. A Custom Report provides Apigee Customers to create custom dashboards in addition to the standard dashboards which are provided. The Custom Report in its simplest form contains specifications about metrics, dimensions and filters. It is important to note that the custom report by itself does not provide an executable entity. The Edge UI converts the custom report definition into an analytics query and displays the result in a chart.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1CustomReport`; Response: `GoogleCloudApigeeV1CustomReport`

### `apigee.organizations.reports.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes an existing custom report definition
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1DeleteCustomReportResponse`

### `apigee.organizations.reports.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Retrieve a custom report definition.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1CustomReport`

### `apigee.organizations.reports.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/reports`
- Return a list of Custom Reports
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListCustomReportsResponse`

### `apigee.organizations.reports.update`

- Versions: v1
- `PUT https://apigee.googleapis.com/v1/{+name}`
- Update an existing custom report definition
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1CustomReport`; Response: `GoogleCloudApigeeV1CustomReport`

### `apigee.organizations.securityAssessmentResults.batchCompute`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}:batchCompute`
- Compute RAV2 security scores for a set of resources.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1BatchComputeSecurityAssessmentResultsRequest`; Response: `GoogleCloudApigeeV1BatchComputeSecurityAssessmentResultsResponse`

### `apigee.organizations.securityFeedback.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/securityFeedback`
- Creates a new report containing customer feedback.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1SecurityFeedback`; Response: `GoogleCloudApigeeV1SecurityFeedback`

### `apigee.organizations.securityFeedback.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes a specific feedback report. Used for "undo" of a feedback submission.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `apigee.organizations.securityFeedback.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets a specific customer feedback report.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1SecurityFeedback`

### `apigee.organizations.securityFeedback.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/securityFeedback`
- Lists all feedback reports which have already been submitted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListSecurityFeedbackResponse`

### `apigee.organizations.securityFeedback.patch`

- Versions: v1
- `PATCH https://apigee.googleapis.com/v1/{+name}`
- Updates a specific feedback report.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1SecurityFeedback`; Response: `GoogleCloudApigeeV1SecurityFeedback`

### `apigee.organizations.securityMonitoringConditions.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/securityMonitoringConditions`
- Create a security monitoring condition.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1SecurityMonitoringCondition`; Response: `GoogleCloudApigeeV1SecurityMonitoringCondition`

### `apigee.organizations.securityMonitoringConditions.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Delete a security monitoring condition.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `apigee.organizations.securityMonitoringConditions.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Get a security monitoring condition.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1SecurityMonitoringCondition`

### `apigee.organizations.securityMonitoringConditions.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/securityMonitoringConditions`
- List security monitoring conditions.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListSecurityMonitoringConditionsResponse`

### `apigee.organizations.securityMonitoringConditions.patch`

- Versions: v1
- `PATCH https://apigee.googleapis.com/v1/{+name}`
- Update a security monitoring condition.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1SecurityMonitoringCondition`; Response: `GoogleCloudApigeeV1SecurityMonitoringCondition`

### `apigee.organizations.securityProfiles.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/securityProfiles`
- CreateSecurityProfile create a new custom security profile.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1SecurityProfile`; Response: `GoogleCloudApigeeV1SecurityProfile`

### `apigee.organizations.securityProfiles.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- DeleteSecurityProfile delete a profile with all its revisions.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `apigee.organizations.securityProfiles.environments.computeEnvironmentScores`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+profileEnvironment}:computeEnvironmentScores`
- ComputeEnvironmentScores calculates scores for requested time range for the specified security profile and environment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1ComputeEnvironmentScoresRequest`; Response: `GoogleCloudApigeeV1ComputeEnvironmentScoresResponse`

### `apigee.organizations.securityProfiles.environments.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/environments`
- CreateSecurityProfileEnvironmentAssociation creates profile environment association i.e. attaches environment to security profile.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1SecurityProfileEnvironmentAssociation`; Response: `GoogleCloudApigeeV1SecurityProfileEnvironmentAssociation`

### `apigee.organizations.securityProfiles.environments.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- DeleteSecurityProfileEnvironmentAssociation removes profile environment association i.e. detaches environment from security profile.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `apigee.organizations.securityProfiles.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- GetSecurityProfile gets the specified security profile. Returns NOT_FOUND if security profile is not present for the specified organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1SecurityProfile`

### `apigee.organizations.securityProfiles.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/securityProfiles`
- ListSecurityProfiles lists all the security profiles associated with the org including attached and unattached profiles.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListSecurityProfilesResponse`

### `apigee.organizations.securityProfiles.listRevisions`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}:listRevisions`
- ListSecurityProfileRevisions lists all the revisions of the security profile.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListSecurityProfileRevisionsResponse`

### `apigee.organizations.securityProfiles.patch`

- Versions: v1
- `PATCH https://apigee.googleapis.com/v1/{+name}`
- UpdateSecurityProfile update the metadata of security profile.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1SecurityProfile`; Response: `GoogleCloudApigeeV1SecurityProfile`

### `apigee.organizations.securityProfilesV2.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/securityProfilesV2`
- Create a security profile v2.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1SecurityProfileV2`; Response: `GoogleCloudApigeeV1SecurityProfileV2`

### `apigee.organizations.securityProfilesV2.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Delete a security profile v2.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `apigee.organizations.securityProfilesV2.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Get a security profile v2.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1SecurityProfileV2`

### `apigee.organizations.securityProfilesV2.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/securityProfilesV2`
- List security profiles v2.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListSecurityProfilesV2Response`

### `apigee.organizations.securityProfilesV2.patch`

- Versions: v1
- `PATCH https://apigee.googleapis.com/v1/{+name}`
- Update a security profile V2.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1SecurityProfileV2`; Response: `GoogleCloudApigeeV1SecurityProfileV2`

### `apigee.organizations.setAddons`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+org}:setAddons`
- Configures the add-ons for the Apigee organization. The existing add-on configuration will be fully replaced.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1SetAddonsRequest`; Response: `GoogleLongrunningOperation`

### `apigee.organizations.setSyncAuthorization`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}:setSyncAuthorization`
- Sets the permissions required to allow the Synchronizer to download environment data from the control plane. You must call this API to enable proper functioning of hybrid. Pass the ETag when calling `setSyncAuthorization` to ensure that you are updating the correct version. To get an ETag, call \[getSyncAuthorization\](getSyncAuthorization). If you don't pass the ETag in the call to `setSyncAuthorization`, then the existing authorization is overwritten indiscriminately. For more information, see Configure the Synchronizer (https://cloud.google.com/apigee/docs/hybrid/latest/synchronizer-access). \*\*Note\*\*: Available to Apigee hybrid only.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1SyncAuthorization`; Response: `GoogleCloudApigeeV1SyncAuthorization`

### `apigee.organizations.sharedflows.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/sharedflows`
- Uploads a ZIP-formatted shared flow configuration bundle to an organization. If the shared flow already exists, this creates a new revision of it. If the shared flow does not exist, this creates it. Once imported, the shared flow revision must be deployed before it can be accessed at runtime. The size limit of a shared flow bundle is 15 MB.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleApiHttpBody`; Response: `GoogleCloudApigeeV1SharedFlowRevision`

### `apigee.organizations.sharedflows.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes a shared flow and all it's revisions. The shared flow must be undeployed before you can delete it.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1SharedFlow`

### `apigee.organizations.sharedflows.deployments.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/deployments`
- Lists all deployments of a shared flow.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListDeploymentsResponse`

### `apigee.organizations.sharedflows.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets a shared flow by name, including a list of its revisions.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1SharedFlow`

### `apigee.organizations.sharedflows.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/sharedflows`
- Lists all shared flows in the organization. If the resource has the `space` attribute set, the response may not return all resources. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListSharedFlowsResponse`

### `apigee.organizations.sharedflows.move`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}:move`
- Moves an shared flow to a different space.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1MoveSharedFlowRequest`; Response: `GoogleCloudApigeeV1SharedFlow`

### `apigee.organizations.sharedflows.revisions.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes a shared flow and all associated policies, resources, and revisions. You must undeploy the shared flow before deleting it.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1SharedFlowRevision`

### `apigee.organizations.sharedflows.revisions.deployments.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/deployments`
- Lists all deployments of a shared flow revision.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListDeploymentsResponse`

### `apigee.organizations.sharedflows.revisions.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets a revision of a shared flow. To download the shared flow configuration bundle for the specified revision as a zip file, set the `format` query parameter to `bundle`. If you are using curl, specify `-o filename.zip` to save the output to a file; otherwise, it displays to `stdout`. Then, develop the shared flow configuration locally and upload the updated sharedFlow configuration revision, as described in \[updateSharedFlowRevision\](updateSharedFlowRevision).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleApiHttpBody`

### `apigee.organizations.sharedflows.revisions.updateSharedFlowRevision`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}`
- Updates a shared flow revision. This operation is only allowed on revisions which have never been deployed. After deployment a revision becomes immutable, even if it becomes undeployed. The payload is a ZIP-formatted shared flow. Content type must be either multipart/form-data or application/octet-stream.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleApiHttpBody`; Response: `GoogleCloudApigeeV1SharedFlowRevision`

### `apigee.organizations.sites.apicategories.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/apicategories`
- Creates a new API category.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1ApiCategory`; Response: `GoogleCloudApigeeV1ApiCategoryResponse`

### `apigee.organizations.sites.apicategories.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes an API category.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1DeleteResponse`

### `apigee.organizations.sites.apicategories.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets an API category.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ApiCategoryResponse`

### `apigee.organizations.sites.apicategories.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/apicategories`
- Returns the API categories associated with a portal.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListApiCategoriesResponse`

### `apigee.organizations.sites.apicategories.patch`

- Versions: v1
- `PATCH https://apigee.googleapis.com/v1/{+name}`
- Updates an API category.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1ApiCategory`; Response: `GoogleCloudApigeeV1ApiCategoryResponse`

### `apigee.organizations.sites.apidocs.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/apidocs`
- Creates a new catalog item.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1ApiDoc`; Response: `GoogleCloudApigeeV1ApiDocResponse`

### `apigee.organizations.sites.apidocs.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes a catalog item.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1DeleteResponse`

### `apigee.organizations.sites.apidocs.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets a catalog item.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ApiDocResponse`

### `apigee.organizations.sites.apidocs.getDocumentation`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets the documentation for the specified catalog item.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ApiDocDocumentationResponse`

### `apigee.organizations.sites.apidocs.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/apidocs`
- Returns the catalog items associated with a portal.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListApiDocsResponse`

### `apigee.organizations.sites.apidocs.update`

- Versions: v1
- `PUT https://apigee.googleapis.com/v1/{+name}`
- Updates a catalog item.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1ApiDoc`; Response: `GoogleCloudApigeeV1ApiDocResponse`

### `apigee.organizations.sites.apidocs.updateDocumentation`

- Versions: v1
- `PATCH https://apigee.googleapis.com/v1/{+name}`
- Updates the documentation for the specified catalog item. Note that the documentation file contents will not be populated in the return message.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1ApiDocDocumentation`; Response: `GoogleCloudApigeeV1ApiDocDocumentationResponse`

### `apigee.organizations.spaces.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/spaces`
- Create a space under an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1Space`; Response: `GoogleCloudApigeeV1Space`

### `apigee.organizations.spaces.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes an organization space.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `apigee.organizations.spaces.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Get a space under an Organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Space`

### `apigee.organizations.spaces.getIamPolicy`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+resource}:getIamPolicy`
- Callers must have apigee.spaces.getIamPolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleIamV1Policy`

### `apigee.organizations.spaces.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/spaces`
- Lists spaces under an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListSpacesResponse`

### `apigee.organizations.spaces.patch`

- Versions: v1
- `PATCH https://apigee.googleapis.com/v1/{+name}`
- Updates a space.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1Space`; Response: `GoogleCloudApigeeV1Space`

### `apigee.organizations.spaces.setIamPolicy`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+resource}:setIamPolicy`
- IAM META APIs Callers must have apigee.spaces.setIamPolicy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1SetIamPolicyRequest`; Response: `GoogleIamV1Policy`

### `apigee.organizations.spaces.testIamPermissions`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+resource}:testIamPermissions`
- Callers don't need any permissions.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1TestIamPermissionsRequest`; Response: `GoogleIamV1TestIamPermissionsResponse`

### `apigee.organizations.update`

- Versions: v1
- `PUT https://apigee.googleapis.com/v1/{+name}`
- Updates the properties for an Apigee organization. No other fields in the organization profile will be updated.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1Organization`; Response: `GoogleCloudApigeeV1Organization`

### `apigee.organizations.updateControlPlaneAccess`

- Versions: v1
- `PATCH https://apigee.googleapis.com/v1/{+name}`
- Updates the permissions required to allow Apigee runtime-plane components access to the control plane. Currently, the permissions required are to: 1. Allow runtime components to publish analytics data to the control plane. \*\*Note\*\*: Available to Apigee hybrid only.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1ControlPlaneAccess`; Response: `GoogleLongrunningOperation`

### `apigee.organizations.updateSecuritySettings`

- Versions: v1
- `PATCH https://apigee.googleapis.com/v1/{+name}`
- UpdateSecuritySettings updates the current security settings for API Security.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1SecuritySettings`; Response: `GoogleCloudApigeeV1SecuritySettings`

### `apigee.projects.provisionOrganization`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+project}:provisionOrganization`
- Provisions a new Apigee organization with a functioning runtime. This is the standard way to create trial organizations for a free Apigee trial.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1ProvisionOrganizationRequest`; Response: `GoogleLongrunningOperation`

### Example request

Generated from the Discovery entry of `apigee.organizations.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/organizations/ORGANIZATION HTTP/1.1
Host: apigee.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `apigee.organizations.environments.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the environment. Use the following structure in your request: `organizations/{org}/environments/{env}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}`. |

### `apigee.organizations.environments.updateDebugmask` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Name of the debug mask. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/debugmask`. |
| `replaceRepeatedFields` | query | boolean | no | Boolean flag that specifies whether to replace existing values in the debug mask when doing an update. Set to true to replace existing values. The default behavior is to append the values (false). |
| `updateMask` | query | string (google-fieldmask) | no | Field debug mask to support partial updates. |

### `apigee.organizations.environments.updateEnvironment` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the environment. Use the following structure in your request: `organizations/{org}/environments/{env}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}`. |

### `apigee.organizations.environments.updateSecurityActionsConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | This is a singleton resource, the name will always be set by SecurityActions and any user input will be ignored. The name is always. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/securityActionsConfig`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |
| `updateMask` | query | string (google-fieldmask) | no | The list of fields to update. |

### `apigee.organizations.environments.updateTraceConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the trace configuration. Use the following structure in your request: "organizations/\*/environments/\*/traceConfig". Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/traceConfig`. |
| `updateMask` | query | string (google-fieldmask) | no | List of fields to be updated. |

### `apigee.organizations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Apigee organization name in the following format: `organizations/{org}` Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |

### `apigee.organizations.getControlPlaneAccess` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the Control Plane Access. Use the following structure in your request: `organizations/{org}/controlPlaneAccess` Format for this method (from its `flatPath`): `organizations/{organizationsId}/controlPlaneAccess`. |

### `apigee.organizations.getDeployedIngressConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the deployed configuration for the organization in the following format: 'organizations/{org}/deployedIngressConfig'. Format for this method (from its `flatPath`): `organizations/{organizationsId}/deployedIngressConfig`. |
| `view` | query | string enum | no | When set to FULL, additional details about the specific deployments receiving traffic will be included in the IngressConfig response's RoutingRules. Values: `INGRESS_CONFIG_VIEW_UNSPECIFIED`, `BASIC`, `FULL`. |

### `apigee.organizations.getMcpServerConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the deployed MCP server configuration for the organization in the singleton form: `organizations/{org}/mcpServerConfig`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/mcpServerConfig`. |

### `apigee.organizations.getProjectMapping` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Apigee organization name in the following format: `organizations/{org}` |

### `apigee.organizations.getRuntimeConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the runtime config for the organization in the following format: 'organizations/{org}/runtimeConfig'. Format for this method (from its `flatPath`): `organizations/{organizationsId}/runtimeConfig`. |

### `apigee.organizations.getSecuritySettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the SecuritySettings to retrieve. This will always be: 'organizations/{org}/securitySettings'. Format for this method (from its `flatPath`): `organizations/{organizationsId}/securitySettings`. |

### `apigee.organizations.getSyncAuthorization` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the Apigee organization. Use the following structure in your request: `organizations/{org}` |

### `apigee.organizations.hostQueries.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Must be of the form `organizations/{org}`. |

### `apigee.organizations.hostQueries.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the asynchronous query to get. Must be of the form `organizations/{org}/queries/{queryId}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/hostQueries/{hostQueriesId}`. |

### `apigee.organizations.hostQueries.getResult` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the asynchronous query result to get. Must be. Format for this method (from its `flatPath`): `organizations/{organizationsId}/hostQueries/{hostQueriesId}/result`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `apigee.organizations.hostQueries.getResultView` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the asynchronous query result view to get. Must be. Format for this method (from its `flatPath`): `organizations/{organizationsId}/hostQueries/{hostQueriesId}/resultView`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `apigee.organizations.hostQueries.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Must be of the form `organizations/{org}`. |
| `dataset` | query | string | no | Filter response list by dataset. Example: `api`, `mint` |
| `envgroupHostname` | query | string | yes | Required. Filter response list by hostname. |
| `from` | query | string | no | Filter response list by returning asynchronous queries that created after this date time. Time must be in ISO date-time format like '2011-12-03T10:15:30Z'. |
| `inclQueriesWithoutReport` | query | string | no | Flag to include asynchronous queries that don't have a report denifition. |
| `status` | query | string | no | Filter response list by asynchronous query status. |
| `submittedBy` | query | string | no | Filter response list by user who submitted queries. |
| `to` | query | string | no | Filter response list by returning asynchronous queries that created before this date time. Time must be in ISO date-time format like '2011-12-03T10:16:30Z'. |

### `apigee.organizations.hostSecurityReports.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Must be of the form `organizations/{org}`. |

### `apigee.organizations.hostSecurityReports.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the security report to get. Must be of the form `organizations/{org}/securityReports/{reportId}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/hostSecurityReports/{hostSecurityReportsId}`. |

### `apigee.organizations.hostSecurityReports.getResult` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the security report result to get. Must be. Format for this method (from its `flatPath`): `organizations/{organizationsId}/hostSecurityReports/{hostSecurityReportsId}/result`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `apigee.organizations.hostSecurityReports.getResultView` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the security report result view to get. Must be. Format for this method (from its `flatPath`): `organizations/{organizationsId}/hostSecurityReports/{hostSecurityReportsId}/resultView`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `apigee.organizations.hostSecurityReports.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Must be of the form `organizations/{org}`. |
| `dataset` | query | string | no | Filter response list by dataset. Example: `api`, `mint` |
| `envgroupHostname` | query | string | yes | Required. Filter response list by hostname. |
| `from` | query | string | no | Filter response list by returning security reports that created after this date time. Time must be in ISO date-time format like '2011-12-03T10:15:30Z'. |
| `pageSize` | query | integer (int32) | no | The maximum number of security report to return in the list response. |
| `pageToken` | query | string | no | Token returned from the previous list response to fetch the next page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApigeeV1ListSecurityReportsResponse`); pass its value as `pageToken`. |
| `status` | query | string | no | Filter response list by security report status. |
| `submittedBy` | query | string | no | Filter response list by user who submitted queries. |
| `to` | query | string | no | Filter response list by returning security reports that created before this date time. Time must be in ISO date-time format like '2011-12-03T10:16:30Z'. |

### `apigee.organizations.hostStats.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name for which the interactive query will be executed. Use the following format in your request: `organizations/{org}/hostStats/{dimensions}` Dimensions let you view metrics in meaningful groupings, such as `apiproxy`, `target_host`. The value of dimensions should be a comma-separated list as shown below `organizations/{org}/hostStats/apiproxy,request_verb` Format for this method (from its `flatPath`): `organizations/{organizationsId}/hostStats/{hostStatsId}`. |
| `accuracy` | query | string | no | No longer used by Apigee. Supported for backwards compatibility. |
| `envgroupHostname` | query | string | yes | Required. Hostname for which the interactive query will be executed. |
| `filter` | query | string | no | Flag that enables drill-down on specific dimension values. |
| `limit` | query | string | no | Maximum number of result items to return. |
| `offset` | query | string | no | Offset value. Use `offset` with `limit` to enable pagination of results. For example, to display results 11-20, set limit to `10` and offset to `10`. |
| `realtime` | query | boolean | no | No longer used by Apigee. Supported for backwards compatibility. |
| `select` | query | string | no | Comma-separated list of metrics. For example: `sum(message_count),sum(error_count)` |
| `sort` | query | string | no | Flag that specifies if the sort order should be ascending or descending. Valid values are `DESC` and `ASC`. |
| `sortby` | query | string | no | Comma-separated list of metrics to sort the final result. |
| `timeRange` | query | string | no | Time interval for the interactive query. Time range is specified in GMT as `start~end`. For example: `04/15/2017 00:00~05/15/2017 23:59` |
| `timeUnit` | query | string | no | Granularity of metrics returned. Valid values include: `second`, `minute`, `hour`, `day`, `week`, or `month`. |
| `topk` | query | string | no | Top number of results to return. For example, to return the top 5 results, set `topk=5`. |
| `tsAscending` | query | boolean | no | Flag that specifies whether to list timestamps in ascending (`true`) or descending (`false`) order. Apigee recommends that you set this value to `true` if you are using `sortby` with `sort=DESC`. |
| `tzo` | query | string | no | Timezone offset value. |

### `apigee.organizations.instances.attachments.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the instance. Use the following structure in your request: `organizations/{org}/instances/{instance}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/instances/{instancesId}`. |

### `apigee.organizations.instances.attachments.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the attachment. Use the following structure in your request: `organizations/{org}/instances/{instance}/attachments/{attachment}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/instances/{instancesId}/attachments/{attachmentsId}`. |

### `apigee.organizations.instances.attachments.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the attachment. Use the following structure in your request: `organizations/{org}/instances/{instance}/attachments/{attachment}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/instances/{instancesId}/attachments/{attachmentsId}`. |

### `apigee.organizations.instances.attachments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the organization. Use the following structure in your request: `organizations/{org}/instances/{instance}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/instances/{instancesId}`. |
| `pageSize` | query | integer (int32) | no | Maximum number of instance attachments to return. Defaults to 25. |
| `pageToken` | query | string | no | Page token, returned by a previous ListInstanceAttachments call, that you can use to retrieve the next page of content. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApigeeV1ListInstanceAttachmentsResponse`); pass its value as `pageToken`. |

### `apigee.organizations.instances.canaryevaluations.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the organization. Use the following structure in your request: `organizations/{org}/instances/{instance}`. |

### `apigee.organizations.instances.canaryevaluations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the CanaryEvaluation. Use the following structure in your request: `organizations/{org}/instances/*/canaryevaluations/{evaluation}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/instances/{instancesId}/canaryevaluations/{canaryevaluationsId}`. |

### `apigee.organizations.instances.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the organization. Use the following structure in your request: `organizations/{org}`. |

### `apigee.organizations.instances.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the instance. Use the following structure in your request: `organizations/{org}/instances/{instance}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/instances/{instancesId}`. |

### `apigee.organizations.instances.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the instance. Use the following structure in your request: `organizations/{org}/instances/{instance}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/instances/{instancesId}`. |

### `apigee.organizations.instances.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the organization. Use the following structure in your request: `organizations/{org}`. |
| `pageSize` | query | integer (int32) | no | Maximum number of instances to return. Defaults to 25. |
| `pageToken` | query | string | no | Page token, returned from a previous ListInstances call, that you can use to retrieve the next page of content. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApigeeV1ListInstancesResponse`); pass its value as `pageToken`. |

### `apigee.organizations.instances.natAddresses.activate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the nat address. Use the following structure in your request: `organizations/{org}/instances/{instances}/natAddresses/{nataddress}` |

### `apigee.organizations.instances.natAddresses.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the instance. Use the following structure in your request: `organizations/{org}/instances/{instance}` |

### `apigee.organizations.instances.natAddresses.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the nat address. Use the following structure in your request: `organizations/{org}/instances/{instances}/natAddresses/{nataddress}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/instances/{instancesId}/natAddresses/{natAddressesId}`. |

### `apigee.organizations.instances.natAddresses.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the nat address. Use the following structure in your request: `organizations/{org}/instances/{instances}/natAddresses/{nataddress}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/instances/{instancesId}/natAddresses/{natAddressesId}`. |

### `apigee.organizations.instances.natAddresses.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the instance. Use the following structure in your request: `organizations/{org}/instances/{instance}` |
| `pageSize` | query | integer (int32) | no | Maximum number of natAddresses to return. Defaults to 25. |
| `pageToken` | query | string | no | Page token, returned from a previous ListNatAddresses call, that you can use to retrieve the next page of content. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApigeeV1ListNatAddressesResponse`); pass its value as `pageToken`. |

### `apigee.organizations.instances.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the instance. Use the following structure in your request: `organizations/{org}/instances/{instance}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/instances/{instancesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | List of fields to be updated. |

### `apigee.organizations.instances.reportStatus` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `instance` | path | string | yes | The name of the instance reporting this status. For SaaS the request will be rejected if no instance exists under this name. Format is organizations/{org}/instances/{instance} |

### `apigee.organizations.keyvaluemaps.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the organization in which to create the key value map file. Use the following structure in your request: `organizations/{org}` Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |

### `apigee.organizations.keyvaluemaps.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the key value map. Use the following structure in your request: `organizations/{org}/keyvaluemaps/{keyvaluemap}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/keyvaluemaps/{keyvaluemapsId}`. |

### `apigee.organizations.keyvaluemaps.entries.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Scope as indicated by the URI in which to create the key value map entry. Use \*\*one\*\* of the following structures in your request: \* `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}`. \* `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}` \* `organizations/{organization}/keyvaluemaps/{keyvaluemap}`. If the KeyValueMap is under an API Proxy resource that has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/keyvaluemaps/{keyvaluemapsId}`. In the text, `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}` (route of `apigee.organizations.apis.keyvaluemaps.entries.create`), `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}` (route of `apigee.organizations.environments.keyvaluemaps.entries.create`) name other routes, not this method (see Notes). |

### `apigee.organizations.keyvaluemaps.entries.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Scope as indicated by the URI in which to delete the key value map entry. Use \*\*one\*\* of the following structures in your request: \* `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}/entries/{entry}`. \* `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}/entries/{entry}` \* `organizations/{organization}/keyvaluemaps/{keyvaluemap}/entries/{entry}`. If the KeyValueMap is under an API Proxy resource that has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/keyvaluemaps/{keyvaluemapsId}/entries/{entriesId}`. In the text, `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}/entries/{entry}` (route of `apigee.organizations.apis.keyvaluemaps.entries.delete`), `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}/entries/{entry}` (route of `apigee.organizations.environments.keyvaluemaps.entries.delete`) name other routes, not this method (see Notes). |

### `apigee.organizations.keyvaluemaps.entries.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Scope as indicated by the URI in which to fetch the key value map entry/value. Use \*\*one\*\* of the following structures in your request: \* `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}/entries/{entry}`. \* `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}/entries/{entry}` \* `organizations/{organization}/keyvaluemaps/{keyvaluemap}/entries/{entry}`. If the KeyValueMap is under an API Proxy resource that has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/keyvaluemaps/{keyvaluemapsId}/entries/{entriesId}`. In the text, `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}/entries/{entry}` (route of `apigee.organizations.apis.keyvaluemaps.entries.get`), `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}/entries/{entry}` (route of `apigee.organizations.environments.keyvaluemaps.entries.get`) name other routes, not this method (see Notes). |

### `apigee.organizations.keyvaluemaps.entries.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Scope as indicated by the URI in which to list key value maps. Use \*\*one\*\* of the following structures in your request: \* `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}`. \* `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}` \* `organizations/{organization}/keyvaluemaps/{keyvaluemap}`. If the KeyValueMap is under an API Proxy resource that has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/keyvaluemaps/{keyvaluemapsId}`. In the text, `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}` (route of `apigee.organizations.apis.keyvaluemaps.entries.list`), `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}` (route of `apigee.organizations.environments.keyvaluemaps.entries.list`) name other routes, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of key value entries to return. If unspecified, at most 100 entries will be returned. |
| `pageToken` | query | string | no | Optional. Page token. If provides, must be a valid key value entry returned from a previous call that can be used to retrieve the next page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApigeeV1ListKeyValueEntriesResponse`); pass its value as `pageToken`. |

### `apigee.organizations.keyvaluemaps.entries.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Scope as indicated by the URI in which to create the key value map entry. Use \*\*one\*\* of the following structures in your request: \* `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}`. \* `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}` \* `organizations/{organization}/keyvaluemaps/{keyvaluemap}`. If the KeyValueMap is under an API Proxy resource that has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/keyvaluemaps/{keyvaluemapsId}/entries/{entriesId}`. In the text, `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}` (route of `apigee.organizations.apis.keyvaluemaps.update`), `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}` (route of `apigee.organizations.environments.keyvaluemaps.update`) name other routes, not this method (see Notes). |

### `apigee.organizations.keyvaluemaps.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Scope as indicated by the URI in which to fetch the key value map. Use \*\*one\*\* of the following structures in your request: \* `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}`. \* `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}` \* `organizations/{organization}/keyvaluemaps/{keyvaluemap}`. If the KeyValueMap is under an API Proxy resource that has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/keyvaluemaps/{keyvaluemapsId}`. In the text, `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}` (route of `apigee.organizations.apis.keyvaluemaps.get`), `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}` (route of `apigee.organizations.environments.keyvaluemaps.get`) name other routes, not this method (see Notes). |

### `apigee.organizations.keyvaluemaps.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Scope as indicated by the URI in which to fetch the key value map. Use \*\*one\*\* of the following structures in your request: \* `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}`. \* `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}` \* `organizations/{organization}/keyvaluemaps/{keyvaluemap}`. If the KeyValueMap is under an API Proxy resource that has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/keyvaluemaps/{keyvaluemapsId}`. In the text, `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}` (route of `apigee.organizations.apis.keyvaluemaps.update`), `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}` (route of `apigee.organizations.environments.keyvaluemaps.update`) name other routes, not this method (see Notes). |

### `apigee.organizations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Use the following structure in your request: `organizations` |

### `apigee.organizations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `organizations/{organizationsId}/operations/{operationsId}`. |

### `apigee.organizations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`GoogleLongrunningListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.) |

### `apigee.organizations.optimizedHostStats.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name for which the interactive query will be executed. Use the following format in your request: `organizations/{organization_id}/optimizedHostStats/{dimensions}` Dimensions let you view metrics in meaningful groupings, such as `apiproxy`, `target_host`. The value of dimensions should be a comma-separated list as shown below: `organizations/{org}/optimizedHostStats/apiproxy,request_verb` Format for this method (from its `flatPath`): `organizations/{organizationsId}/optimizedHostStats/{optimizedHostStatsId}`. |
| `accuracy` | query | string | no | No longer used by Apigee. Supported for backwards compatibility. |
| `envgroupHostname` | query | string | yes | Required. Hostname for which the interactive query will be executed. |
| `filter` | query | string | no | Filter that enables you to drill-down on specific dimension values. |
| `limit` | query | string | no | Maximum number of result items to return. |
| `offset` | query | string | no | Offset value. Use `offset` with `limit` to enable pagination of results. For example, to display results 11-20, set limit to `10` and offset to `10`. |
| `realtime` | query | boolean | no | No longer used by Apigee. Supported for backwards compatibility. |
| `select` | query | string | yes | Required. Comma-separated list of metrics. For example: `sum(message_count),sum(error_count)` |
| `sort` | query | string | no | Flag that specifies whether the sort order should be ascending or descending. Valid values include `DESC` and `ASC`. |
| `sortby` | query | string | no | Comma-separated list of metrics used to sort the final result. |
| `timeRange` | query | string | yes | Required. Time interval for the interactive query. Time range is specified in GMT as `start~end`. For example: `04/15/2017 00:00~05/15/2017 23:59`. |
| `timeUnit` | query | string | no | Granularity of metrics returned. Valid values include: `second`, `minute`, `hour`, `day`, `week`, or `month`. |
| `topk` | query | string | no | Top number of results to return. For example, to return the top 5 results, set `topk=5`. |
| `tsAscending` | query | boolean | no | Flag that specifies whether to list timestamps in ascending (`true`) or descending (`false`) order. Apigee recommends that you set this value to `true` if you are using `sortby` with `sort=DESC`. |
| `tzo` | query | string | no | Timezone offset value. |

### `apigee.organizations.reports.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent organization name under which the Custom Report will be created. Must be of the form: `organizations/{organization_id}/reports` |

### `apigee.organizations.reports.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Custom Report name of the form: `organizations/{organization_id}/reports/{report_name}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/reports/{reportsId}`. |

### `apigee.organizations.reports.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Custom Report name of the form: `organizations/{organization_id}/reports/{report_name}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/reports/{reportsId}`. |

### `apigee.organizations.reports.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent organization name under which the API product will be listed `organizations/{organization_id}/reports` |
| `expand` | query | boolean | no | Set to 'true' to get expanded details about each custom report. |

### `apigee.organizations.reports.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Custom Report name of the form: `organizations/{organization_id}/reports/{report_name}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/reports/{reportsId}`. |

### `apigee.organizations.securityAssessmentResults.batchCompute` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the organization for which the score needs to be computed in the following format: `organizations/{org}/securityAssessmentResults` Format for this method (from its `flatPath`): `organizations/{organizationsId}/securityAssessmentResults`. |

### `apigee.organizations.securityFeedback.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the organization. Use the following structure in your request: `organizations/{org}`. |
| `securityFeedbackId` | query | string | no | Optional. The id for this feedback report. If not provided, it will be set to a system-generated UUID. |

### `apigee.organizations.securityFeedback.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the SecurityFeedback to delete. Use the following structure in your request: `organizations/{org}/securityFeedback/{feedback_id}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/securityFeedback/{securityFeedbackId}`. |

### `apigee.organizations.securityFeedback.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the SecurityFeedback. Format: `organizations/{org}/securityFeedback/{feedback_id}` Example: organizations/apigee-organization-name/securityFeedback/feedback-id Format for this method (from its `flatPath`): `organizations/{organizationsId}/securityFeedback/{securityFeedbackId}`. |

### `apigee.organizations.securityFeedback.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the organization. Format: `organizations/{org}`. Example: organizations/apigee-organization-name/securityFeedback |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of feedback reports to return. The service may return fewer than this value. If unspecified, at most 10 feedback reports will be returned. The maximum value is 100; values above 100 will be coerced to 100. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListSecurityFeedback` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListSecurityFeedback` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApigeeV1ListSecurityFeedbackResponse`); pass its value as `pageToken`. |

### `apigee.organizations.securityFeedback.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Identifier. The feedback name is intended to be a system-generated uuid. Format for this method (from its `flatPath`): `organizations/{organizationsId}/securityFeedback/{securityFeedbackId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. |

### `apigee.organizations.securityMonitoringConditions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format: `organizations/{org}` |
| `securityMonitoringConditionId` | query | string | no | Optional. Optional: The security monitoring condition id. If not specified, a monitoring condition uuid will be generated by the backend. This value should be 4-63 characters, and valid characters are /a-z-/. |

### `apigee.organizations.securityMonitoringConditions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the security monitoring condition to delete. Format: `organizations/{org}/securityMonitoringConditions/{security_monitoring_condition}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/securityMonitoringConditions/{securityMonitoringConditionsId}`. |
| `riskAssessmentType` | query | string enum | no | Optional. The risk assessment type of the security monitoring condition. Defaults to ADVANCED_API_SECURITY. Values: `RISK_ASSESSMENT_TYPE_UNSPECIFIED`, `APIGEE`, `API_HUB`. |

### `apigee.organizations.securityMonitoringConditions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the security monitoring condition to get. Format: `organizations/{org}/securityMonitoringConditions/{security_monitoring_condition}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/securityMonitoringConditions/{securityMonitoringConditionsId}`. |
| `riskAssessmentType` | query | string enum | no | Optional. The risk assessment type of the security monitoring condition. Defaults to ADVANCED_API_SECURITY. Values: `RISK_ASSESSMENT_TYPE_UNSPECIFIED`, `APIGEE`, `API_HUB`. |

### `apigee.organizations.securityMonitoringConditions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. For a specific organization, list all the security monitoring conditions. Format: `organizations/{org}` |
| `filter` | query | string | no | Optional. Filter for the monitoring conditions. When RiskAssessmentType is APIGEE, monitoring conditions can be filtered by profile and scope. For example: `profile=profile1 AND scope=env1` When RiskAssessmentType is API_HUB, monitoring conditions can be filtered by profile and api_hub_gateway. For example: `profile=profile1 AND api_hub_gateway=gateway1` |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of monitoring conditions to return. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListSecurityMonitoringConditions` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApigeeV1ListSecurityMonitoringConditionsResponse`); pass its value as `pageToken`. |
| `riskAssessmentType` | query | string enum | no | Optional. The risk assessment type of the security monitoring condition. Defaults to ADVANCED_API_SECURITY. Values: `RISK_ASSESSMENT_TYPE_UNSPECIFIED`, `APIGEE`, `API_HUB`. |

### `apigee.organizations.securityMonitoringConditions.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of the security monitoring condition resource. Format: organizations/{org}/securityMonitoringConditions/{security_monitoring_condition} Format for this method (from its `flatPath`): `organizations/{organizationsId}/securityMonitoringConditions/{securityMonitoringConditionsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. Valid fields to update are `include_all_resources` and `include`. In the REST URL, send each path in lowerCamelCase: `includeAllResources` (see Notes). |

### `apigee.organizations.securityProfiles.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of organization. Format: organizations/{org} |
| `securityProfileId` | query | string | yes | Required. The ID to use for the SecurityProfile, which will become the final component of the action's resource name. This value should be 1-63 characters and validated by "(^\[a-z\](\[a-z0-9-\]{0,61}\[a-z0-9\])?$)". |

### `apigee.organizations.securityProfiles.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of profile. Format: organizations/{org}/securityProfiles/{profile} Format for this method (from its `flatPath`): `organizations/{organizationsId}/securityProfiles/{securityProfilesId}`. |

### `apigee.organizations.securityProfiles.environments.computeEnvironmentScores` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `profileEnvironment` | path | string | yes | Required. Name of organization and environment and profile id for which score needs to be computed. Format: organizations/{org}/securityProfiles/{profile}/environments/{env} |

### `apigee.organizations.securityProfiles.environments.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of organization and security profile ID. Format: organizations/{org}/securityProfiles/{profile} Format for this method (from its `flatPath`): `organizations/{organizationsId}/securityProfiles/{securityProfilesId}`. |

### `apigee.organizations.securityProfiles.environments.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the environment attachment to delete. Format: organizations/{org}/securityProfiles/{profile}/environments/{env} Format for this method (from its `flatPath`): `organizations/{organizationsId}/securityProfiles/{securityProfilesId}/environments/{environmentsId}`. |

### `apigee.organizations.securityProfiles.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Security profile in the following format: `organizations/{org}/securityProfiles/{profile}`. Profile may optionally contain revision ID. If revision ID is not provided, the response will contain latest revision by default. Example: organizations/testOrg/securityProfiles/testProfile@5 Format for this method (from its `flatPath`): `organizations/{organizationsId}/securityProfiles/{securityProfilesId}`. |

### `apigee.organizations.securityProfiles.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. For a specific organization, list of all the security profiles. Format: `organizations/{org}` |
| `pageSize` | query | integer (int32) | no | The maximum number of profiles to return. The service may return fewer than this value. If unspecified, at most 50 profiles will be returned. |
| `pageToken` | query | string | no | A page token, received from a previous `ListSecurityProfiles` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApigeeV1ListSecurityProfilesResponse`); pass its value as `pageToken`. |

### `apigee.organizations.securityProfiles.listRevisions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. For a specific profile, list all the revisions. Format: `organizations/{org}/securityProfiles/{profile}` |
| `pageSize` | query | integer (int32) | no | The maximum number of profile revisions to return. The service may return fewer than this value. If unspecified, at most 50 revisions will be returned. |
| `pageToken` | query | string | no | A page token, received from a previous `ListSecurityProfileRevisions` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApigeeV1ListSecurityProfileRevisionsResponse`); pass its value as `pageToken`. |

### `apigee.organizations.securityProfiles.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Name of the security profile resource. Format: organizations/{org}/securityProfiles/{profile} Format for this method (from its `flatPath`): `organizations/{organizationsId}/securityProfiles/{securityProfilesId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The list of fields to update. |

### `apigee.organizations.securityProfilesV2.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Format: `organizations/{org}` |
| `securityProfileV2Id` | query | string | yes | Required. The security profile id. |

### `apigee.organizations.securityProfilesV2.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the security profile v2 to delete. Format: `organizations/{org}/securityProfilesV2/{profile}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/securityProfilesV2/{securityProfilesV2Id}`. |
| `riskAssessmentType` | query | string enum | no | Optional. The risk assessment type of the security profile. Defaults to ADVANCED_API_SECURITY. Values: `RISK_ASSESSMENT_TYPE_UNSPECIFIED`, `APIGEE`, `API_HUB`. |

### `apigee.organizations.securityProfilesV2.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the security profile v2 to get. Format: `organizations/{org}/securityProfilesV2/{profile}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/securityProfilesV2/{securityProfilesV2Id}`. |
| `riskAssessmentType` | query | string enum | no | Optional. The risk assessment type of the security profile. Defaults to ADVANCED_API_SECURITY. Values: `RISK_ASSESSMENT_TYPE_UNSPECIFIED`, `APIGEE`, `API_HUB`. |

### `apigee.organizations.securityProfilesV2.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. For a specific organization, list of all the security profiles. Format: `organizations/{org}` |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of profiles to return |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListSecurityProfilesV2` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApigeeV1ListSecurityProfilesV2Response`); pass its value as `pageToken`. |
| `riskAssessmentType` | query | string enum | no | Optional. The risk assessment type of the security profiles. Defaults to ADVANCED_API_SECURITY. Values: `RISK_ASSESSMENT_TYPE_UNSPECIFIED`, `APIGEE`, `API_HUB`. |

### `apigee.organizations.securityProfilesV2.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of the security profile v2 resource. Format: organizations/{org}/securityProfilesV2/{profile} Format for this method (from its `flatPath`): `organizations/{organizationsId}/securityProfilesV2/{securityProfilesV2Id}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. Valid fields to update are `description` and `profileAssessmentConfigs`. |

### `apigee.organizations.setAddons` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `org` | path | string | yes | Required. Name of the organization. Use the following structure in your request: `organizations/{org}` |

### `apigee.organizations.setSyncAuthorization` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the Apigee organization. Use the following structure in your request: `organizations/{org}` |

### `apigee.organizations.sharedflows.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the parent organization under which to create the shared flow. Must be of the form: `organizations/{organization_id}` If the resource has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). |
| `action` | query | string | yes | Required. Must be set to either `import` or `validate`. |
| `name` | query | string | yes | Required. The name to give the shared flow |
| `space` | query | string | no | Optional. The ID of the space to associated with this shared flow. Any IAM policies applied to the space will affect access to this shared flow. Note that this field is only respected when creating a new shared flow. It has no effect when creating a new revision for an existing shared flow. |

### `apigee.organizations.sharedflows.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. shared flow name of the form: `organizations/{organization_id}/sharedflows/{shared_flow_id}` If the resource has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/sharedflows/{sharedflowsId}`. |

### `apigee.organizations.sharedflows.deployments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the shared flow for which to return deployment information in the following format: `organizations/{org}/sharedflows/{sharedflow}` If the shared flow resource has the `space` attribute set, IAM permissions are checked differently . To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/sharedflows/{sharedflowsId}`. |

### `apigee.organizations.sharedflows.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the shared flow to get. Must be of the form: `organizations/{organization_id}/sharedflows/{shared_flow_id}` If the resource has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/sharedflows/{sharedflowsId}`. |

### `apigee.organizations.sharedflows.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the parent organization under which to get shared flows. Must be of the form: `organizations/{organization_id}` If the resource has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). |
| `includeMetaData` | query | boolean | no | Indicates whether to include shared flow metadata in the response. |
| `includeRevisions` | query | boolean | no | Indicates whether to include a list of revisions in the response. |
| `space` | query | string | no | Optional. The space ID used to filter the list of shared flows (optional). If unspecified, all shared flows in the organization will be listed. To learn how Spaces can be used to manage resources, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). |

### `apigee.organizations.sharedflows.move` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Shared Flow to move in the following format: `organizations/{org}/sharedflows/{shared_flow}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/sharedflows/{sharedflowsId}`. |

### `apigee.organizations.sharedflows.revisions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the shared flow revision to delete. Must be of the form: `organizations/{organization_id}/sharedflows/{shared_flow_id}/revisions/{revision_id}` If the Shared Flow resource has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/sharedflows/{sharedflowsId}/revisions/{revisionsId}`. |

### `apigee.organizations.sharedflows.revisions.deployments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the API proxy revision for which to return deployment information in the following format: `organizations/{org}/sharedflows/{sharedflow}/revisions/{rev}`. If the shared flow resource has the `space` attribute set, IAM permissions are checked differently . To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/sharedflows/{sharedflowsId}/revisions/{revisionsId}`. |

### `apigee.organizations.sharedflows.revisions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the shared flow revision to get. Must be of the form: `organizations/{organization_id}/sharedflows/{shared_flow_id}/revisions/{revision_id}` If the Shared Flow resource has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/sharedflows/{sharedflowsId}/revisions/{revisionsId}`. |
| `format` | query | string | no | Specify `bundle` to export the contents of the shared flow bundle. Otherwise, the bundle metadata is returned. |

### `apigee.organizations.sharedflows.revisions.updateSharedFlowRevision` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the shared flow revision to update. Must be of the form: `organizations/{organization_id}/sharedflows/{shared_flow_id}/revisions/{revision_id}` If the resource has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/sharedflows/{sharedflowsId}/revisions/{revisionsId}`. |
| `validate` | query | boolean | no | Ignored. All uploads are validated regardless of the value of this field. It is kept for compatibility with existing APIs. Must be `true` or `false` if provided. |

### `apigee.organizations.sites.apicategories.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the portal. Use the following structure in your request: `organizations/{org}/sites/{site}` |

### `apigee.organizations.sites.apicategories.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the category. Use the following structure in your request: `organizations/{org}/sites/{site}/apicategories/{apicategory}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/sites/{sitesId}/apicategories/{apicategoriesId}`. |

### `apigee.organizations.sites.apicategories.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the category. Use the following structure in your request: `organizations/{org}/sites/{site}/apicategories/{apicategory}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/sites/{sitesId}/apicategories/{apicategoriesId}`. |

### `apigee.organizations.sites.apicategories.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the portal. Use the following structure in your request: `organizations/{org}/sites/{site}` |

### `apigee.organizations.sites.apicategories.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the category. Use the following structure in your request: `organizations/{org}/sites/{site}/apicategories/{apicategory}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/sites/{sitesId}/apicategories/{apicategoriesId}`. |

### `apigee.organizations.sites.apidocs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the portal. Use the following structure in your request: `organizations/{org}/sites/{site}` |

### `apigee.organizations.sites.apidocs.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the catalog item. Use the following structure in your request: `organizations/{org}/sites/{site}/apidocs/{apidoc}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/sites/{sitesId}/apidocs/{apidocsId}`. |

### `apigee.organizations.sites.apidocs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the catalog item. Use the following structure in your request: `organizations/{org}/sites/{site}/apidocs/{apidoc}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/sites/{sitesId}/apidocs/{apidocsId}`. |

### `apigee.organizations.sites.apidocs.getDocumentation` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the catalog item documentation. Use the following structure in your request: `organizations/{org}/sites/{site}/apidocs/{apidoc}/documentation` Format for this method (from its `flatPath`): `organizations/{organizationsId}/sites/{sitesId}/apidocs/{apidocsId}/documentation`. |

### `apigee.organizations.sites.apidocs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the portal. Use the following structure in your request: `organizations/{org}/sites/{site}` |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of items to return. The service may return fewer than this value. If unspecified, at most 25 books will be returned. The maximum value is 100; values above 100 will be coerced to 100. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListApiDocs` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApigeeV1ListApiDocsResponse`); pass its value as `pageToken`. |

### `apigee.organizations.sites.apidocs.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the catalog item. Use the following structure in your request: `organizations/{org}/sites/{site}/apidocs/{apidoc}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/sites/{sitesId}/apidocs/{apidocsId}`. |

### `apigee.organizations.sites.apidocs.updateDocumentation` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the catalog item documentation. Use the following structure in your request: `organizations/{org}/sites/{site}/apidocs/{apidoc}/documentation` Format for this method (from its `flatPath`): `organizations/{organizationsId}/sites/{sitesId}/apidocs/{apidocsId}/documentation`. |

### `apigee.organizations.spaces.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the Google Cloud project in which to associate the Apigee space. Pass the information as a query parameter using the following structure in your request: `organizations/` |
| `spaceId` | query | string | yes | Required. Resource ID of the space. |

### `apigee.organizations.spaces.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Apigee organization space name in the following format: `organizations/{org}/spaces/{space}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/spaces/{spacesId}`. |

### `apigee.organizations.spaces.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Apigee organization space name in the following format: `organizations/{org}/spaces/{space}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/spaces/{spacesId}`. |

### `apigee.organizations.spaces.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `organizations/{organizationsId}/spaces/{spacesId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `apigee.organizations.spaces.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Use the following structure in your request: `organizations` Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of spaces to return. The service may return fewer than this value. If unspecified, at most 50 spaces will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListSpaces` call. Provide this to retrieve the subsequent page. When paginating, all parameters must match the original call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApigeeV1ListSpacesResponse`); pass its value as `pageToken`. |

### `apigee.organizations.spaces.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the space in the following format: `organizations/{org}/spaces/{space_id}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/spaces/{spacesId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. List of fields to be updated. Fields that can be updated: display_name. |

### `apigee.organizations.spaces.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `organizations/{organizationsId}/spaces/{spacesId}`. |

### `apigee.organizations.spaces.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `organizations/{organizationsId}/spaces/{spacesId}`. |

### `apigee.organizations.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Apigee organization name in the following format: `organizations/{org}` Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |

### `apigee.organizations.updateControlPlaneAccess` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The resource name of the ControlPlaneAccess. Format: "organizations/{org}/controlPlaneAccess" Format for this method (from its `flatPath`): `organizations/{organizationsId}/controlPlaneAccess`. |
| `updateMask` | query | string (google-fieldmask) | no | List of fields to be updated. Fields that can be updated: synchronizer_identities, analytics_publisher_identities, watcher_identities. |

### `apigee.organizations.updateSecuritySettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Full resource name is always `organizations/{org}/securitySettings`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/securitySettings`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. Allowed fields are: - ml_retraining_feedback_enabled |

### `apigee.projects.provisionOrganization` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Required. Name of the GCP project with which to associate the Apigee organization. Format for this method (from its `flatPath`): `projects/{projectsId}`. |

## Notes

- Generated from the Discovery document(s) v1 of `apigee` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/apigee.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/apigee.v1.json). Resources on this page: organizations, projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/apigee/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `apigee.organizations.securityFeedback.patch`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Corrected from the Discovery document: the description of `name` in `apigee.organizations.hostQueries.get` gives the resource name format `organizations/{org}/queries/{queryId}`, but the path pattern of `name` is `^organizations/[^/]+/hostQueries/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `apigee.organizations.hostQueries.getResult` gives the resource name format `organizations/{org}/queries/{queryId}/result`, but the path pattern of `name` is `^organizations/[^/]+/hostQueries/[^/]+/result$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `apigee.organizations.hostQueries.getResultView` gives the resource name format `organizations/{org}/queries/{queryId}/resultView`, but the path pattern of `name` is `^organizations/[^/]+/hostQueries/[^/]+/resultView$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `apigee.organizations.hostSecurityReports.get` gives the resource name format `organizations/{org}/securityReports/{reportId}`, but the path pattern of `name` is `^organizations/[^/]+/hostSecurityReports/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `apigee.organizations.hostSecurityReports.getResult` gives the resource name format `organizations/{org}/securityReports/{reportId}/result`, but the path pattern of `name` is `^organizations/[^/]+/hostSecurityReports/[^/]+/result$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `apigee.organizations.hostSecurityReports.getResultView` gives the resource name format `organizations/{org}/securityReports/{reportId}/resultView`, but the path pattern of `name` is `^organizations/[^/]+/hostSecurityReports/[^/]+/resultView$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `apigee.organizations.keyvaluemaps.entries.update` gives the resource name formats `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}`, `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}` and `organizations/{organization}/keyvaluemaps/{keyvaluemap}`, but the path pattern of `name` is `^organizations/[^/]+/keyvaluemaps/[^/]+/entries/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `apigee.organizations.reports.create` gives the resource name format `organizations/{organization_id}/reports`, but the path pattern of `parent` is `^organizations/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `apigee.organizations.reports.list` gives the resource name format `organizations/{organization_id}/reports`, but the path pattern of `parent` is `^organizations/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `apigee.organizations.reports.create` gives the resource name format `organizations/{organization_id}/reports`, but the path pattern of `parent` is `^organizations/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `apigee.organizations.reports.list` gives the resource name format `organizations/{organization_id}/reports`, but the path pattern of `parent` is `^organizations/[^/]+$`; a value must match the pattern to reach the route.
- Regional endpoints: the Discovery document (`apigee` v1, revision 20261201) also lists 5 endpoints of the form `https://apigee.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `ch`, `eu`, `in`, `sa`, `us`. The method URLs above use the global host `https://apigee.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://apigee.us.rep.googleapis.com/`) and keep the path.
- Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." On those routes the example value does not match the method's `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise").
- Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; the table omits that format and shows the format from the method's `flatPath`, which is the route that the method's URL takes. The original descriptions are in the Discovery documents under Source.
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.".
- Caution (the Discovery text above is verbatim): the `securityMonitoringConditionId` description of `apigee.organizations.securityMonitoringConditions.create` reads "valid characters are `/a-z-/`."; as a regular expression `a-z-` is literal text, not a character class (the same sentence in the `vmmigration` Discovery document lost the brackets of `/[a-z][0-9]-/`, see that API's pages); there is no Apigee API (`apigee.googleapis.com`) proto in googleapis (no `google/cloud/apigee` at commit `97f6460`, checked 2026-11-30), so the original is not known; do not use the expression as written to validate IDs.
- Caution (the Discovery text above is verbatim): the `parent` description of `apigee.organizations.spaces.create` ends with "the following structure in your request: `organizations/`", with the text after `organizations/` dropped, and says "Pass the information as a query parameter" although `parent` is a path parameter; the Discovery path pattern of `parent` is `^organizations/[^/]+$`, so the value has the form `organizations/{organization}`; there is no Apigee API (`apigee.googleapis.com`) proto in googleapis (no `google/cloud/apigee` at commit `97f6460`, checked 2026-11-30).
- Adapted from the Discovery document: the `name` description of `apigee.organizations.securityProfiles.get` opens the format `organizations/{org}/securityProfiles/{profile}` with a backtick (U+0060) and ends it with an apostrophe (U+0027); this page ends the code span with a backtick instead (an editorial change to close the span; the Discovery path pattern of the parameter is `^organizations/[^/]+/securityProfiles/[^/]+$`); there is no Apigee API (`apigee.googleapis.com`) proto in googleapis (no `google/cloud/apigee` at commit `97f6460`, checked 2026-11-30).
- Corrected from the Discovery document: the `name` descriptions of `apigee.organizations.instances.natAddresses.activate` and `apigee.organizations.instances.natAddresses.delete` end with two backticks (U+0060) after `organizations/{org}/instances/{instances}/natAddresses/{nataddress}`, one more than the one that closes the code span; this page drops the extra backtick, which gives the text of the `name` description of `apigee.organizations.instances.natAddresses.get`; there is no Apigee API (`apigee.googleapis.com`) proto in googleapis (no `google/cloud/apigee` at commit `97f6460`, checked 2026-11-30).
- Corrected from the Discovery document: the upstream tooling markers `LINT.IfChange(documented_page_size_limits)` and `LINT.ThenChange(...)` are removed from the `pageSize` description of `apigee.organizations.securityFeedback.list`; the `LINT.ThenChange` marker names a Google-internal source path, which is not reachable outside Google, and the markers are not part of the API contract.
- Source: https://apigee.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
