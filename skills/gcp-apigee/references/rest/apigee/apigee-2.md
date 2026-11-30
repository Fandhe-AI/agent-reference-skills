---
source: https://apigee.googleapis.com/$discovery/rest?version=v1
---

# Apigee API REST API (apigee) (part 2/3)

## Signature / Usage

Base URL: `https://apigee.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version (look the type name up in the `schemas` section of the pinned Discovery document of that version, linked on the `Generated from` line in Notes), a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `apigee.organizations.endpointAttachments.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes an endpoint attachment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `apigee.organizations.endpointAttachments.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets the endpoint attachment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1EndpointAttachment`

### `apigee.organizations.endpointAttachments.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/endpointAttachments`
- Lists the endpoint attachments in an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListEndpointAttachmentsResponse`

### `apigee.organizations.envgroups.attachments.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/attachments`
- Creates a new attachment of an environment to an environment group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1EnvironmentGroupAttachment`; Response: `GoogleLongrunningOperation`

### `apigee.organizations.envgroups.attachments.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes an environment group attachment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `apigee.organizations.envgroups.attachments.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets an environment group attachment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1EnvironmentGroupAttachment`

### `apigee.organizations.envgroups.attachments.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/attachments`
- Lists all attachments of an environment group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListEnvironmentGroupAttachmentsResponse`

### `apigee.organizations.envgroups.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/envgroups`
- Creates a new environment group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1EnvironmentGroup`; Response: `GoogleLongrunningOperation`

### `apigee.organizations.envgroups.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes an environment group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `apigee.organizations.envgroups.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets an environment group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1EnvironmentGroup`

### `apigee.organizations.envgroups.getDeployedIngressConfig`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets the deployed ingress configuration for an environment group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1EnvironmentGroupConfig`

### `apigee.organizations.envgroups.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/envgroups`
- Lists all environment groups.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListEnvironmentGroupsResponse`

### `apigee.organizations.envgroups.patch`

- Versions: v1
- `PATCH https://apigee.googleapis.com/v1/{+name}`
- Updates an environment group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1EnvironmentGroup`; Response: `GoogleLongrunningOperation`

### `apigee.organizations.environments.addonsConfig.setAddonEnablement`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}:setAddonEnablement`
- Updates an add-on enablement status of an environment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1SetAddonEnablementRequest`; Response: `GoogleLongrunningOperation`

### `apigee.organizations.environments.analytics.admin.getSchemav2`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets a list of metrics and dimensions that can be used to create analytics queries and reports. Each schema element contains the name of the field, its associated type, and a flag indicating whether it is a standard or custom field.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Schema`

### `apigee.organizations.environments.analytics.exports.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/analytics/exports`
- Submit a data export job to be processed in the background. If the request is successful, the API returns a 201 status, a URI that can be used to retrieve the status of the export job, and the `state` value of "enqueued".
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1ExportRequest`; Response: `GoogleCloudApigeeV1Export`

### `apigee.organizations.environments.analytics.exports.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets the details and status of an analytics export job. If the export job is still in progress, its `state` is set to "running". After the export job has completed successfully, its `state` is set to "completed". If the export job fails, its `state` is set to `failed`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Export`

### `apigee.organizations.environments.analytics.exports.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/analytics/exports`
- Lists the details and status of all analytics export jobs belonging to the parent organization and environment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListExportsResponse`

### `apigee.organizations.environments.apis.deployments.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/deployments`
- Lists all deployments of an API proxy in an environment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListDeploymentsResponse`

### `apigee.organizations.environments.apis.revisions.debugsessions.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/debugsessions`
- Creates a debug session for a deployed API Proxy revision.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1DebugSession`; Response: `GoogleCloudApigeeV1DebugSession`

### `apigee.organizations.environments.apis.revisions.debugsessions.data.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets the debug data from a transaction.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1DebugSessionTransaction`

### `apigee.organizations.environments.apis.revisions.debugsessions.deleteData`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}/data`
- Deletes the data from a debug session. This does not cancel the debug session or prevent further data from being collected if the session is still active in runtime pods.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `apigee.organizations.environments.apis.revisions.debugsessions.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Retrieves a debug session.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1DebugSession`

### `apigee.organizations.environments.apis.revisions.debugsessions.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/debugsessions`
- Lists debug sessions that are currently active in the given API Proxy revision.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListDebugSessionsResponse`

### `apigee.organizations.environments.apis.revisions.deploy`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}/deployments`
- Deploys a revision of an API proxy. If another revision of the same API proxy revision is currently deployed, set the `override` parameter to `true` to have this revision replace the currently deployed revision. You cannot invoke an API proxy until it has been deployed to an environment. After you deploy an API proxy revision, you cannot edit it. To edit the API proxy, you must create and deploy a new revision. For a request path `organizations/{org}/environments/{env}/apis/{api}/revisions/{rev}/deployments`, two permissions are required: \* `apigee.deployments.create` on the resource `organizations/{org}/environments/{env}` \* `apigee.proxyrevisions.deploy` on the resource `organizations/{org}/apis/{api}/revisions/{rev}` All successful API proxy deployments to Apigee are zero-downtime deployments (https://cloud.google.com/apigee/docs/api-platform/deploy/ui-deploy-overview#zero-downtime-deployment). Apigee hybrid validates the dependencies between shared flows and API proxies at deployment time. For example, if the Flow Callout policy in an API proxy references a shared flow that either doesn't exist or isn't deployed, the API proxy deployment fails.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Deployment`

### `apigee.organizations.environments.apis.revisions.deployments.generateDeployChangeReport`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}/deployments:generateDeployChangeReport`
- Generates a report for a dry run analysis of a DeployApiProxy request without committing the deployment. In addition to the standard validations performed when adding deployments, additional analysis will be done to detect possible traffic routing changes that would result from this deployment being created. Any potential routing conflicts or unsafe changes will be reported in the response. This routing analysis is not performed for a non-dry-run DeployApiProxy request. For a request path `organizations/{org}/environments/{env}/apis/{api}/revisions/{rev}/deployments:generateDeployChangeReport`, two permissions are required: \* `apigee.deployments.create` on the resource `organizations/{org}/environments/{env}` \* `apigee.proxyrevisions.deploy` on the resource `organizations/{org}/apis/{api}/revisions/{rev}`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1DeploymentChangeReport`

### `apigee.organizations.environments.apis.revisions.deployments.generateUndeployChangeReport`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}/deployments:generateUndeployChangeReport`
- Generates a report for a dry run analysis of an UndeployApiProxy request without committing the undeploy. In addition to the standard validations performed when removing deployments, additional analysis will be done to detect possible traffic routing changes that would result from this deployment being removed. Any potential routing conflicts or unsafe changes will be reported in the response. This routing analysis is not performed for a non-dry-run UndeployApiProxy request. For a request path `organizations/{org}/environments/{env}/apis/{api}/revisions/{rev}/deployments:generateUndeployChangeReport`, two permissions are required: \* `apigee.deployments.delete` on the resource `organizations/{org}/environments/{env}` \* `apigee.proxyrevisions.undeploy` on the resource `organizations/{org}/apis/{api}/revisions/{rev}`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1DeploymentChangeReport`

### `apigee.organizations.environments.apis.revisions.getDeployments`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}/deployments`
- Gets the deployment of an API proxy revision and actual state reported by runtime pods.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Deployment`

### `apigee.organizations.environments.apis.revisions.undeploy`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}/deployments`
- Undeploys an API proxy revision from an environment. For a request path `organizations/{org}/environments/{env}/apis/{api}/revisions/{rev}/deployments`, two permissions are required: \* `apigee.deployments.delete` on the resource `organizations/{org}/environments/{env}` \* `apigee.proxyrevisions.undeploy` on the resource `organizations/{org}/apis/{api}/revisions/{rev}`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `apigee.organizations.environments.archiveDeployments.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/archiveDeployments`
- Creates a new ArchiveDeployment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1ArchiveDeployment`; Response: `GoogleLongrunningOperation`

### `apigee.organizations.environments.archiveDeployments.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes an archive deployment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `apigee.organizations.environments.archiveDeployments.generateDownloadUrl`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}:generateDownloadUrl`
- Generates a signed URL for downloading the original zip file used to create an Archive Deployment. The URL is only valid for a limited period and should be used within minutes after generation. Each call returns a new upload URL.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1GenerateDownloadUrlRequest`; Response: `GoogleCloudApigeeV1GenerateDownloadUrlResponse`

### `apigee.organizations.environments.archiveDeployments.generateUploadUrl`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/archiveDeployments:generateUploadUrl`
- Generates a signed URL for uploading an Archive zip file to Google Cloud Storage. Once the upload is complete, the signed URL should be passed to CreateArchiveDeployment. When uploading to the generated signed URL, please follow these restrictions: \* Source file type should be a zip file. \* Source file size should not exceed 1GB limit. \* No credentials should be attached - the signed URLs provide access to the target bucket using internal service identity; if credentials were attached, the identity from the credentials would be used, but that identity does not have permissions to upload files to the URL. When making a HTTP PUT request, these two headers need to be specified: \* `content-type: application/zip` \* `x-goog-content-length-range: 0,1073741824` And this header SHOULD NOT be specified: \* `Authorization: Bearer YOUR_TOKEN`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1GenerateUploadUrlRequest`; Response: `GoogleCloudApigeeV1GenerateUploadUrlResponse`

### `apigee.organizations.environments.archiveDeployments.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets the specified ArchiveDeployment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ArchiveDeployment`

### `apigee.organizations.environments.archiveDeployments.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/archiveDeployments`
- Lists the ArchiveDeployments in the specified Environment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListArchiveDeploymentsResponse`

### `apigee.organizations.environments.archiveDeployments.patch`

- Versions: v1
- `PATCH https://apigee.googleapis.com/v1/{+name}`
- Updates an existing ArchiveDeployment. Labels can modified but most of the other fields are not modifiable.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1ArchiveDeployment`; Response: `GoogleCloudApigeeV1ArchiveDeployment`

### `apigee.organizations.environments.caches.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes a cache.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `apigee.organizations.environments.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/environments`
- Creates an environment in an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1Environment`; Response: `GoogleLongrunningOperation`

### `apigee.organizations.environments.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes an environment from an organization. \*\*Warning: You must delete all key value maps and key value entries before you delete an environment.\*\* Otherwise, if you re-create the environment the key value map entry operations will encounter encryption/decryption discrepancies.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `apigee.organizations.environments.deployments.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets a particular deployment of Api proxy or a shared flow in an environment
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Deployment`

### `apigee.organizations.environments.deployments.getIamPolicy`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the IAM policy on a deployment. For more information, see Manage users, roles, and permissions using the API (https://cloud.google.com/apigee/docs/api-platform/system-administration/manage-users-roles). You must have the `apigee.deployments.getIamPolicy` permission to call this API.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleIamV1Policy`

### `apigee.organizations.environments.deployments.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/deployments`
- Lists all deployments of API proxies or shared flows in an environment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListDeploymentsResponse`

### `apigee.organizations.environments.deployments.setIamPolicy`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the IAM policy on a deployment, if the policy already exists it will be replaced. For more information, see Manage users, roles, and permissions using the API (https://cloud.google.com/apigee/docs/api-platform/system-administration/manage-users-roles). You must have the `apigee.deployments.setIamPolicy` permission to call this API.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1SetIamPolicyRequest`; Response: `GoogleIamV1Policy`

### `apigee.organizations.environments.deployments.testIamPermissions`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+resource}:testIamPermissions`
- Tests the permissions of a user on a deployment, and returns a subset of permissions that the user has on the deployment. If the deployment does not exist, an empty permission set is returned (a NOT_FOUND error is not returned).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1TestIamPermissionsRequest`; Response: `GoogleIamV1TestIamPermissionsResponse`

### `apigee.organizations.environments.flowhooks.attachSharedFlowToFlowHook`

- Versions: v1
- `PUT https://apigee.googleapis.com/v1/{+name}`
- Attaches a shared flow to a flow hook.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1FlowHook`; Response: `GoogleCloudApigeeV1FlowHook`

### `apigee.organizations.environments.flowhooks.detachSharedFlowFromFlowHook`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Detaches a shared flow from a flow hook.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1FlowHook`

### `apigee.organizations.environments.flowhooks.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Returns the name of the shared flow attached to the specified flow hook. If there's no shared flow attached to the flow hook, the API does not return an error; it simply does not return a name in the response.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1FlowHook`

### `apigee.organizations.environments.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets environment details.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Environment`

### `apigee.organizations.environments.getAddonsConfig`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets the add-ons config of an environment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1AddonsConfig`

### `apigee.organizations.environments.getApiSecurityRuntimeConfig`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets the API Security runtime configuration for an environment. This named ApiSecurityRuntimeConfig to prevent conflicts with ApiSecurityConfig from addon config.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ApiSecurityRuntimeConfig`

### `apigee.organizations.environments.getDebugmask`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets the debug mask singleton resource for an environment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1DebugMask`

### `apigee.organizations.environments.getDeployedConfig`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets the deployed configuration for an environment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1EnvironmentConfig`

### `apigee.organizations.environments.getIamPolicy`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the IAM policy on an environment. For more information, see Manage users, roles, and permissions using the API (https://cloud.google.com/apigee/docs/api-platform/system-administration/manage-users-roles). You must have the `apigee.environments.getIamPolicy` permission to call this API.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleIamV1Policy`

### `apigee.organizations.environments.getSecurityActionsConfig`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- GetSecurityActionConfig returns the current SecurityActions configuration.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1SecurityActionsConfig`

### `apigee.organizations.environments.getTraceConfig`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Get distributed trace configuration in an environment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1TraceConfig`

### `apigee.organizations.environments.keystores.aliases.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/aliases`
- Creates an alias from a key/certificate pair. The structure of the request is controlled by the `format` query parameter: - `keycertfile` - Separate PEM-encoded key and certificate files are uploaded. Set `Content-Type: multipart/form-data` and include the `keyFile`, `certFile`, and `password` (if keys are encrypted) fields in the request body. If uploading to a truststore, omit `keyFile`. - `pkcs12` - A PKCS12 file is uploaded. Set `Content-Type: multipart/form-data`, provide the file in the `file` field, and include the `password` field if the file is encrypted in the request body. - `selfsignedcert` - A new private key and certificate are generated. Set `Content-Type: application/json` and include CertificateGenerationSpec in the request body.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleApiHttpBody`; Response: `GoogleCloudApigeeV1Alias`

### `apigee.organizations.environments.keystores.aliases.csr`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}/csr`
- Generates a PKCS #10 Certificate Signing Request for the private key in an alias.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleApiHttpBody`

### `apigee.organizations.environments.keystores.aliases.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes an alias.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Alias`

### `apigee.organizations.environments.keystores.aliases.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets an alias.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Alias`

### `apigee.organizations.environments.keystores.aliases.getCertificate`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}/certificate`
- Gets the certificate from an alias in PEM-encoded form.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleApiHttpBody`

### `apigee.organizations.environments.keystores.aliases.update`

- Versions: v1
- `PUT https://apigee.googleapis.com/v1/{+name}`
- Updates the certificate in an alias. The updated certificate must be in PEM- or DER-encoded X.509 format.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleApiHttpBody`; Response: `GoogleCloudApigeeV1Alias`

### `apigee.organizations.environments.keystores.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/keystores`
- Creates a keystore or truststore. - Keystore: Contains certificates and their associated keys. - Truststore: Contains trusted certificates used to validate a server's certificate. These certificates are typically self-signed certificates or certificates that are not signed by a trusted CA.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1Keystore`; Response: `GoogleCloudApigeeV1Keystore`

### `apigee.organizations.environments.keystores.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes a keystore or truststore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Keystore`

### `apigee.organizations.environments.keystores.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets a keystore or truststore.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Keystore`

### `apigee.organizations.environments.keyvaluemaps.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/keyvaluemaps`
- Creates a key value map in an environment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1KeyValueMap`; Response: `GoogleCloudApigeeV1KeyValueMap`

### `apigee.organizations.environments.keyvaluemaps.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes a key value map from an environment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1KeyValueMap`

### `apigee.organizations.environments.keyvaluemaps.entries.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/entries`
- Creates key value entries in a key value map scoped to an organization, environment, or API proxy. \*\*Note\*\*: Supported for Apigee hybrid 1.8.x and higher.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1KeyValueEntry`; Response: `GoogleCloudApigeeV1KeyValueEntry`

### `apigee.organizations.environments.keyvaluemaps.entries.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes a key value entry from a key value map scoped to an organization, environment, or API proxy. \*\*Notes:\*\* \* After you delete the key value entry, the policy consuming the entry will continue to function with its cached values for a few minutes. This is expected behavior. \* Supported for Apigee hybrid 1.8.x and higher.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1KeyValueEntry`

### `apigee.organizations.environments.keyvaluemaps.entries.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Get the key value entry value for a key value map scoped to an organization, environment, or API proxy. \*\*Note\*\*: Supported for Apigee hybrid 1.8.x and higher.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1KeyValueEntry`

### `apigee.organizations.environments.keyvaluemaps.entries.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/entries`
- Lists key value entries for key values maps scoped to an organization, environment, or API proxy. \*\*Note\*\*: Supported for Apigee hybrid 1.8.x and higher.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListKeyValueEntriesResponse`

### `apigee.organizations.environments.keyvaluemaps.entries.update`

- Versions: v1
- `PUT https://apigee.googleapis.com/v1/{+name}`
- Update key value entry scoped to an organization, environment, or API proxy for an existing key.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1KeyValueEntry`; Response: `GoogleCloudApigeeV1KeyValueEntry`

### `apigee.organizations.environments.keyvaluemaps.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Get the key value map scoped to an organization, environment, or API proxy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1KeyValueMap`

### `apigee.organizations.environments.keyvaluemaps.update`

- Versions: v1
- `PUT https://apigee.googleapis.com/v1/{+name}`
- Update the key value map scoped to an organization, environment, or API proxy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1KeyValueMap`; Response: `GoogleCloudApigeeV1KeyValueMap`

### `apigee.organizations.environments.modifyEnvironment`

- Versions: v1
- `PATCH https://apigee.googleapis.com/v1/{+name}`
- Updates properties for an Apigee environment with patch semantics using a field mask. \*\*Note:\*\* Not supported for Apigee hybrid.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1Environment`; Response: `GoogleLongrunningOperation`

### `apigee.organizations.environments.optimizedStats.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Similar to GetStats except that the response is less verbose.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1OptimizedStats`

### `apigee.organizations.environments.queries.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/queries`
- Submit a query to be processed in the background. If the submission of the query succeeds, the API returns a 201 status and an ID that refer to the query. In addition to the HTTP status 201, the `state` of "enqueued" means that the request succeeded.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1Query`; Response: `GoogleCloudApigeeV1AsyncQuery`

### `apigee.organizations.environments.queries.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Get query status If the query is still in progress, the `state` is set to "running" After the query has completed successfully, `state` is set to "completed"
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1AsyncQuery`

### `apigee.organizations.environments.queries.getResult`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- After the query is completed, use this API to retrieve the results. If the request succeeds, and there is a non-zero result set, the result is downloaded to the client as a zipped JSON file. The name of the downloaded file will be: OfflineQueryResult-.zip Example: `OfflineQueryResult-9cfc0d85-0f30-46d6-ae6f-318d0cb961bd.zip`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleApiHttpBody`

### `apigee.organizations.environments.queries.getResulturl`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- After the query is completed, use this API to retrieve the results. If the request succeeds, and there is a non-zero result set, the result is sent to the client as a list of urls to JSON files.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1GetAsyncQueryResultUrlResponse`

### `apigee.organizations.environments.queries.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/queries`
- Return a list of Asynchronous Queries
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListAsyncQueriesResponse`

### `apigee.organizations.environments.references.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/references`
- Creates a Reference in the specified environment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1Reference`; Response: `GoogleCloudApigeeV1Reference`

### `apigee.organizations.environments.references.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes a Reference from an environment. Returns the deleted Reference resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Reference`

### `apigee.organizations.environments.references.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets a Reference resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Reference`

### `apigee.organizations.environments.references.update`

- Versions: v1
- `PUT https://apigee.googleapis.com/v1/{+name}`
- Updates an existing Reference. Note that this operation has PUT semantics; it will replace the entirety of the existing Reference with the resource in the request body.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1Reference`; Response: `GoogleCloudApigeeV1Reference`

### `apigee.organizations.environments.resourcefiles.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/resourcefiles`
- Creates a resource file. Specify the `Content-Type` as `application/octet-stream` or `multipart/form-data`. For more information about resource files, see Resource files (https://cloud.google.com/apigee/docs/api-platform/develop/resource-files).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleApiHttpBody`; Response: `GoogleCloudApigeeV1ResourceFile`

### `apigee.organizations.environments.resourcefiles.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+parent}/resourcefiles/{type}/{name}`
- Deletes a resource file. For more information about resource files, see Resource files (https://cloud.google.com/apigee/docs/api-platform/develop/resource-files).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ResourceFile`

### `apigee.organizations.environments.resourcefiles.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/resourcefiles/{type}/{name}`
- Gets the contents of a resource file. For more information about resource files, see Resource files (https://cloud.google.com/apigee/docs/api-platform/develop/resource-files).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleApiHttpBody`

### `apigee.organizations.environments.resourcefiles.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/resourcefiles`
- Lists all resource files, optionally filtering by type. For more information about resource files, see Resource files (https://cloud.google.com/apigee/docs/api-platform/develop/resource-files).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListEnvironmentResourcesResponse`

### `apigee.organizations.environments.resourcefiles.listEnvironmentResources`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/resourcefiles/{type}`
- Lists all resource files, optionally filtering by type. For more information about resource files, see Resource files (https://cloud.google.com/apigee/docs/api-platform/develop/resource-files).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListEnvironmentResourcesResponse`

### `apigee.organizations.environments.resourcefiles.update`

- Versions: v1
- `PUT https://apigee.googleapis.com/v1/{+parent}/resourcefiles/{type}/{name}`
- Updates a resource file. Specify the `Content-Type` as `application/octet-stream` or `multipart/form-data`. For more information about resource files, see Resource files (https://cloud.google.com/apigee/docs/api-platform/develop/resource-files).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleApiHttpBody`; Response: `GoogleCloudApigeeV1ResourceFile`

### `apigee.organizations.environments.securityActions.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/securityActions`
- CreateSecurityAction creates a SecurityAction.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1SecurityAction`; Response: `GoogleCloudApigeeV1SecurityAction`

### `apigee.organizations.environments.securityActions.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Delete a SecurityAction.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `apigee.organizations.environments.securityActions.disable`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}:disable`
- Disable a SecurityAction. The `state` of the SecurityAction after disabling is `DISABLED`. `DisableSecurityAction` can be called on SecurityActions in the state `ENABLED`; SecurityActions in a different state (including `DISABLED`) return an error.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1DisableSecurityActionRequest`; Response: `GoogleCloudApigeeV1SecurityAction`

### `apigee.organizations.environments.securityActions.enable`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}:enable`
- Enable a SecurityAction. The `state` of the SecurityAction after enabling is `ENABLED`. `EnableSecurityAction` can be called on SecurityActions in the state `DISABLED`; SecurityActions in a different state (including `ENABLED`) return an error.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1EnableSecurityActionRequest`; Response: `GoogleCloudApigeeV1SecurityAction`

### `apigee.organizations.environments.securityActions.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Get a SecurityAction by name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1SecurityAction`

### `apigee.organizations.environments.securityActions.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/securityActions`
- Returns a list of SecurityActions. This returns both enabled and disabled actions.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListSecurityActionsResponse`

### `apigee.organizations.environments.securityActions.patch`

- Versions: v1
- `PATCH https://apigee.googleapis.com/v1/{+name}`
- Update a SecurityAction.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1SecurityAction`; Response: `GoogleCloudApigeeV1SecurityAction`

### `apigee.organizations.environments.securityIncidents.batchUpdate`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/securityIncidents:batchUpdate`
- BatchUpdateSecurityIncident updates multiple existing security incidents.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1BatchUpdateSecurityIncidentsRequest`; Response: `GoogleCloudApigeeV1BatchUpdateSecurityIncidentsResponse`

### `apigee.organizations.environments.securityIncidents.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- GetSecurityIncident gets the specified security incident. Returns NOT_FOUND if security incident is not present for the specified organization and environment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1SecurityIncident`

### `apigee.organizations.environments.securityIncidents.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/securityIncidents`
- ListSecurityIncidents lists all the security incident associated with the environment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListSecurityIncidentsResponse`

### `apigee.organizations.environments.securityIncidents.patch`

- Versions: v1
- `PATCH https://apigee.googleapis.com/v1/{+name}`
- UpdateSecurityIncidents updates an existing security incident.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1SecurityIncident`; Response: `GoogleCloudApigeeV1SecurityIncident`

### `apigee.organizations.environments.securityReports.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/securityReports`
- Submit a report request to be processed in the background. If the submission succeeds, the API returns a 200 status and an ID that refer to the report request. In addition to the HTTP status 200, the `state` of "enqueued" means that the request succeeded.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1SecurityReportQuery`; Response: `GoogleCloudApigeeV1SecurityReport`

### `apigee.organizations.environments.securityReports.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Get security report status If the query is still in progress, the `state` is set to "running" After the query has completed successfully, `state` is set to "completed"
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1SecurityReport`

### `apigee.organizations.environments.securityReports.getResult`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- After the query is completed, use this API to retrieve the results as file. If the request succeeds, and there is a non-zero result set, the result is downloaded to the client as a zipped JSON file. The name of the downloaded file will be: OfflineQueryResult-.zip Example: `OfflineQueryResult-9cfc0d85-0f30-46d6-ae6f-318d0cb961bd.zip`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleApiHttpBody`

### `apigee.organizations.environments.securityReports.getResultView`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- After the query is completed, use this API to view the query result when result size is small.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1SecurityReportResultView`

### `apigee.organizations.environments.securityReports.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/securityReports`
- Return a list of Security Reports
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListSecurityReportsResponse`

### `apigee.organizations.environments.securityStats.queryTabularStats`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+orgenv}/securityStats:queryTabularStats`
- Retrieve security statistics as tabular rows.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1QueryTabularStatsRequest`; Response: `GoogleCloudApigeeV1QueryTabularStatsResponse`

### `apigee.organizations.environments.securityStats.queryTimeSeriesStats`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+orgenv}/securityStats:queryTimeSeriesStats`
- Retrieve security statistics as a collection of time series.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1QueryTimeSeriesStatsRequest`; Response: `GoogleCloudApigeeV1QueryTimeSeriesStatsResponse`

### `apigee.organizations.environments.setIamPolicy`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the IAM policy on an environment, if the policy already exists it will be replaced. For more information, see Manage users, roles, and permissions using the API (https://cloud.google.com/apigee/docs/api-platform/system-administration/manage-users-roles). You must have the `apigee.environments.setIamPolicy` permission to call this API.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1SetIamPolicyRequest`; Response: `GoogleIamV1Policy`

### `apigee.organizations.environments.sharedflows.deployments.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/deployments`
- Lists all deployments of a shared flow in an environment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListDeploymentsResponse`

### `apigee.organizations.environments.sharedflows.revisions.deploy`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}/deployments`
- Deploys a revision of a shared flow. If another revision of the same shared flow is currently deployed, set the `override` parameter to `true` to have this revision replace the currently deployed revision. You cannot use a shared flow until it has been deployed to an environment. For a request path `organizations/{org}/environments/{env}/sharedflows/{sf}/revisions/{rev}/deployments`, two permissions are required: \* `apigee.deployments.create` on the resource `organizations/{org}/environments/{env}` \* `apigee.sharedflowrevisions.deploy` on the resource `organizations/{org}/sharedflows/{sf}/revisions/{rev}`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Deployment`

### `apigee.organizations.environments.sharedflows.revisions.getDeployments`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}/deployments`
- Gets the deployment of a shared flow revision and actual state reported by runtime pods.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Deployment`

### `apigee.organizations.environments.sharedflows.revisions.undeploy`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}/deployments`
- Undeploys a shared flow revision from an environment. For a request path `organizations/{org}/environments/{env}/sharedflows/{sf}/revisions/{rev}/deployments`, two permissions are required: \* `apigee.deployments.delete` on the resource `organizations/{org}/environments/{env}` \* `apigee.sharedflowrevisions.undeploy` on the resource `organizations/{org}/sharedflows/{sf}/revisions/{rev}`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `apigee.organizations.environments.stats.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Retrieve metrics grouped by dimensions. The types of metrics you can retrieve include traffic, message counts, API call latency, response size, and cache hits and counts. Dimensions let you view metrics in meaningful groups. You can optionally pass dimensions as path parameters to the `stats` API. If dimensions are not specified, the metrics are computed on the entire set of data for the given time range.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Stats`

### `apigee.organizations.environments.subscribe`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}:subscribe`
- Creates a subscription for the environment's Pub/Sub topic. The server will assign a random name for this subscription. The "name" and "push_config" must \*not\* be specified.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Subscription`

### `apigee.organizations.environments.targetservers.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/targetservers`
- Creates a TargetServer in the specified environment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1TargetServer`; Response: `GoogleCloudApigeeV1TargetServer`

### `apigee.organizations.environments.targetservers.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes a TargetServer from an environment. Returns the deleted TargetServer resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1TargetServer`

### `apigee.organizations.environments.targetservers.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets a TargetServer resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1TargetServer`

### `apigee.organizations.environments.targetservers.update`

- Versions: v1
- `PUT https://apigee.googleapis.com/v1/{+name}`
- Updates an existing TargetServer. Note that this operation has PUT semantics; it will replace the entirety of the existing TargetServer with the resource in the request body.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1TargetServer`; Response: `GoogleCloudApigeeV1TargetServer`

### `apigee.organizations.environments.testIamPermissions`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+resource}:testIamPermissions`
- Tests the permissions of a user on an environment, and returns a subset of permissions that the user has on the environment. If the environment does not exist, an empty permission set is returned (a NOT_FOUND error is not returned).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleIamV1TestIamPermissionsRequest`; Response: `GoogleIamV1TestIamPermissionsResponse`

### `apigee.organizations.environments.traceConfig.overrides.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/overrides`
- Creates a trace configuration override. The response contains a system-generated UUID, that can be used to view, update, or delete the configuration override. Use the List API to view the existing trace configuration overrides.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1TraceConfigOverride`; Response: `GoogleCloudApigeeV1TraceConfigOverride`

### `apigee.organizations.environments.traceConfig.overrides.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes a distributed trace configuration override.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `apigee.organizations.environments.traceConfig.overrides.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets a trace configuration override.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1TraceConfigOverride`

### `apigee.organizations.environments.traceConfig.overrides.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/overrides`
- Lists all of the distributed trace configuration overrides in an environment.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListTraceConfigOverridesResponse`

### `apigee.organizations.environments.traceConfig.overrides.patch`

- Versions: v1
- `PATCH https://apigee.googleapis.com/v1/{+name}`
- Updates a distributed trace configuration override. Note that the repeated fields have replace semantics when included in the field mask and that they will be overwritten by the value of the fields in the request body.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1TraceConfigOverride`; Response: `GoogleCloudApigeeV1TraceConfigOverride`

### `apigee.organizations.environments.unsubscribe`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}:unsubscribe`
- Deletes a subscription for the environment's Pub/Sub topic.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1Subscription`; Response: `GoogleProtobufEmpty`

### Example request

Generated from the Discovery entry of `apigee.organizations.endpointAttachments.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/organizations/ORGANIZATION/endpointAttachments/ENDPOINT_ATTACHMENT HTTP/1.1
Host: apigee.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `apigee.organizations.endpointAttachments.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the endpoint attachment. Use the following structure in your request: `organizations/{org}/endpointAttachments/{endpoint_attachment}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/endpointAttachments/{endpointAttachmentsId}`. |

### `apigee.organizations.endpointAttachments.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the endpoint attachment. Use the following structure in your request: `organizations/{org}/endpointAttachments/{endpoint_attachment}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/endpointAttachments/{endpointAttachmentsId}`. |

### `apigee.organizations.endpointAttachments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the organization for which to list endpoint attachments. Use the following structure in your request: `organizations/{org}` |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of endpoint attachments to return. If unspecified, at most 25 attachments will be returned. |
| `pageToken` | query | string | no | Optional. Page token, returned from a previous `ListEndpointAttachments` call, that you can use to retrieve the next page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApigeeV1ListEndpointAttachmentsResponse`); pass its value as `pageToken`. |

### `apigee.organizations.envgroups.attachments.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. EnvironmentGroup under which to create the attachment in the following format: `organizations/{org}/envgroups/{envgroup}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/envgroups/{envgroupsId}`. |

### `apigee.organizations.envgroups.attachments.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the environment group attachment to delete in the following format: `organizations/{org}/envgroups/{envgroup}/attachments/{attachment}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/envgroups/{envgroupsId}/attachments/{attachmentsId}`. |

### `apigee.organizations.envgroups.attachments.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the environment group attachment in the following format: `organizations/{org}/envgroups/{envgroup}/attachments/{attachment}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/envgroups/{envgroupsId}/attachments/{attachmentsId}`. |

### `apigee.organizations.envgroups.attachments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the environment group in the following format: `organizations/{org}/envgroups/{envgroup}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/envgroups/{envgroupsId}`. |
| `pageSize` | query | integer (int32) | no | Maximum number of environment group attachments to return. The page size defaults to 25. |
| `pageToken` | query | string | no | Page token, returned by a previous ListEnvironmentGroupAttachments call, that you can use to retrieve the next page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApigeeV1ListEnvironmentGroupAttachmentsResponse`); pass its value as `pageToken`. |

### `apigee.organizations.envgroups.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the organization in which to create the environment group in the following format: `organizations/{org}`. |
| `name` | query | string | no | Optional. ID of the environment group. Overrides any ID in the environment_group resource. |

### `apigee.organizations.envgroups.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the environment group in the following format: `organizations/{org}/envgroups/{envgroup}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/envgroups/{envgroupsId}`. |

### `apigee.organizations.envgroups.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the environment group in the following format: `organizations/{org}/envgroups/{envgroup}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/envgroups/{envgroupsId}`. |

### `apigee.organizations.envgroups.getDeployedIngressConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the deployed configuration for the environment group in the following format: 'organizations/{org}/envgroups/{envgroup}/deployedIngressConfig'. Format for this method (from its `flatPath`): `organizations/{organizationsId}/envgroups/{envgroupsId}/deployedIngressConfig`. |
| `view` | query | string enum | no | When set to FULL, additional details about the specific deployments receiving traffic will be included in the IngressConfig response's RoutingRules. Values: `INGRESS_CONFIG_VIEW_UNSPECIFIED`, `BASIC`, `FULL`. |

### `apigee.organizations.envgroups.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the organization for which to list environment groups in the following format: `organizations/{org}`. |
| `pageSize` | query | integer (int32) | no | Maximum number of environment groups to return. The page size defaults to 25. |
| `pageToken` | query | string | no | Page token, returned from a previous ListEnvironmentGroups call, that you can use to retrieve the next page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApigeeV1ListEnvironmentGroupsResponse`); pass its value as `pageToken`. |

### `apigee.organizations.envgroups.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the environment group to update in the format: `organizations/{org}/envgroups/{envgroup}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/envgroups/{envgroupsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. List of fields to be updated. |

### `apigee.organizations.environments.addonsConfig.setAddonEnablement` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the add-ons config. Must be in the format of `/organizations/{org}/environments/{env}/addonsConfig` Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/addonsConfig`. |

### `apigee.organizations.environments.analytics.admin.getSchemav2` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Path to the schema. Use the following structure in your request: `organizations/{org}/environments/{env}/analytics/admin/schemav2`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/analytics/admin/schemav2`. |
| `disableCache` | query | boolean | no | Flag that specifies whether the schema is be read from the database or cache. Set to `true` to read the schema from the database. Defaults to cache. |
| `type` | query | string | yes | Required. Name of the dataset for which you want to retrieve the schema. For example: `fact` or `agg_cus1` |

### `apigee.organizations.environments.analytics.exports.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Names of the parent organization and environment. Must be of the form `organizations/{org}/environments/{env}`. |

### `apigee.organizations.environments.analytics.exports.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the export to get. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/analytics/exports/{exportsId}`. |

### `apigee.organizations.environments.analytics.exports.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Names of the parent organization and environment. Must be of the form `organizations/{org}/environments/{env}`. |

### `apigee.organizations.environments.apis.deployments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name representing an API proxy in an environment in the following format: `organizations/{org}/environments/{env}/apis/{api}` If the API proxy resource has the `space` attribute set, IAM permissions are checked differently . To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/apis/{apisId}`. |

### `apigee.organizations.environments.apis.revisions.debugsessions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the API Proxy revision deployment for which to create the DebugSession. Must be of the form `organizations/{organization}/environments/{environment}/apis/{api}/revisions/{revision}`. If the API proxy resource has the `space` attribute set, IAM permissions are checked differently . To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). |
| `timeout` | query | string (int64) | no | Optional. The time in seconds after which this DebugSession should end. A timeout specified in DebugSession will overwrite this value. |

### `apigee.organizations.environments.apis.revisions.debugsessions.data.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the debug session transaction. Must be of the form: `organizations/{organization}/environments/{environment}/apis/{api}/revisions/{revision}/debugsessions/{debug_session}/data/{transaction}`. If the API proxy resource has the `space` attribute set, IAM permissions are checked differently . To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/apis/{apisId}/revisions/{revisionsId}/debugsessions/{debugsessionsId}/data/{dataId}`. |

### `apigee.organizations.environments.apis.revisions.debugsessions.deleteData` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the debug session to delete. Must be of the form: `organizations/{organization}/environments/{environment}/apis/{api}/revisions/{revision}/debugsessions/{debugsession}`. If the API proxy resource has the `space` attribute set, IAM permissions are checked differently . To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). |

### `apigee.organizations.environments.apis.revisions.debugsessions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the debug session to retrieve. Must be of the form: `organizations/{organization}/environments/{environment}/apis/{api}/revisions/{revision}/debugsessions/{debug_session}`. If the API proxy resource has the `space` attribute set, IAM permissions are checked differently . To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/apis/{apisId}/revisions/{revisionsId}/debugsessions/{debugsessionsId}`. |

### `apigee.organizations.environments.apis.revisions.debugsessions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the API Proxy revision deployment for which to list debug sessions. Must be of the form: `organizations/{organization}/environments/{environment}/apis/{api}/revisions/{revision}`. If the API proxy resource has the `space` attribute set, IAM permissions are checked differently . To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/apis/{apisId}/revisions/{revisionsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of debug sessions to return. The page size defaults to 25. |
| `pageToken` | query | string | no | Optional. Page token, returned from a previous ListDebugSessions call, that you can use to retrieve the next page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApigeeV1ListDebugSessionsResponse`); pass its value as `pageToken`. |

### `apigee.organizations.environments.apis.revisions.deploy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the API proxy revision deployment in the following format: `organizations/{org}/environments/{env}/apis/{api}/revisions/{rev}` If the API proxy resource being deployed has the `space` attribute set, IAM permissions are checked differently . To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/apis/{apisId}/revisions/{revisionsId}`. |
| `override` | query | boolean | no | Flag that specifies whether the new deployment replaces other deployed revisions of the API proxy in the environment. Set `override` to `true` to replace other deployed revisions. By default, `override` is `false` and the deployment is rejected if other revisions of the API proxy are deployed in the environment. |
| `sequencedRollout` | query | boolean | no | Flag that specifies whether to enable sequenced rollout. If set to `true`, the routing rules for this deployment and the environment changes to add the deployment will be rolled out in a safe order. This reduces the risk of downtime that could be caused by changing the environment group's routing before the new destination for the affected traffic is ready to receive it. This should only be necessary if the new deployment will be capturing traffic from another environment under a shared environment group or if traffic will be rerouted to a different environment due to a base path removal. The generateDeployChangeReport API may be used to examine routing changes before issuing the deployment request, and its response will indicate if a sequenced rollout is recommended for the deployment. |
| `serviceAccount` | query | string | no | Google Cloud IAM service account. The service account represents the identity of the deployed proxy, and determines what permissions it has. The format must be `{ACCOUNT_ID}@{PROJECT}.iam.gserviceaccount.com`. |

### `apigee.organizations.environments.apis.revisions.deployments.generateDeployChangeReport` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Name of the API proxy revision deployment in the following format: `organizations/{org}/environments/{env}/apis/{api}/revisions/{rev}` If the API proxy resource has the `space` attribute set, IAM permissions are checked differently . To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). |
| `override` | query | boolean | no | Flag that specifies whether to force the deployment of the new revision over the currently deployed revision by overriding conflict checks. |

### `apigee.organizations.environments.apis.revisions.deployments.generateUndeployChangeReport` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Name of the API proxy revision deployment in the following format: `organizations/{org}/environments/{env}/apis/{api}/revisions/{rev}` |

### `apigee.organizations.environments.apis.revisions.getDeployments` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name representing an API proxy revision in an environment in the following format: `organizations/{org}/environments/{env}/apis/{api}/revisions/{rev}` If the API proxy resource has the `space` attribute set, IAM permissions are checked differently . To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/apis/{apisId}/revisions/{revisionsId}`. |

### `apigee.organizations.environments.apis.revisions.undeploy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the API proxy revision deployment in the following format: `organizations/{org}/environments/{env}/apis/{api}/revisions/{rev}` If the API proxy resource has the `space` attribute set, IAM permissions are checked differently . To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/apis/{apisId}/revisions/{revisionsId}`. |
| `sequencedRollout` | query | boolean | no | Flag that specifies whether to enable sequenced rollout. If set to `true`, the environment group routing rules corresponding to this deployment will be removed before removing the deployment from the runtime. This is likely to be a rare use case; it is only needed when the intended effect of undeploying this proxy is to cause the traffic it currently handles to be rerouted to some other existing proxy in the environment group. The GenerateUndeployChangeReport API may be used to examine routing changes before issuing the undeployment request, and its response will indicate if a sequenced rollout is recommended for the undeployment. |

### `apigee.organizations.environments.archiveDeployments.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The Environment this Archive Deployment will be created in. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}`. |

### `apigee.organizations.environments.archiveDeployments.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the Archive Deployment in the following format: `organizations/{org}/environments/{env}/archiveDeployments/{id}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/archiveDeployments/{archiveDeploymentsId}`. |

### `apigee.organizations.environments.archiveDeployments.generateDownloadUrl` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Archive Deployment you want to download. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/archiveDeployments/{archiveDeploymentsId}`. |

### `apigee.organizations.environments.archiveDeployments.generateUploadUrl` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The organization and environment to upload to. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}`. |

### `apigee.organizations.environments.archiveDeployments.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the Archive Deployment in the following format: `organizations/{org}/environments/{env}/archiveDeployments/{id}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/archiveDeployments/{archiveDeploymentsId}`. |

### `apigee.organizations.environments.archiveDeployments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the Environment for which to list Archive Deployments in the format: `organizations/{org}/environments/{env}`. |
| `filter` | query | string | no | Optional. An optional query used to return a subset of Archive Deployments using the semantics defined in https://google.aip.dev/160. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of Archive Deployments to return. If unspecified, at most 25 deployments will be returned. |
| `pageToken` | query | string | no | Optional. Page token, returned from a previous ListArchiveDeployments call, that you can use to retrieve the next page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApigeeV1ListArchiveDeploymentsResponse`); pass its value as `pageToken`. |

### `apigee.organizations.environments.archiveDeployments.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Name of the Archive Deployment in the following format: `organizations/{org}/environments/{env}/archiveDeployments/{id}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/archiveDeployments/{archiveDeploymentsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The list of fields to be updated. |

### `apigee.organizations.environments.caches.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Cache resource name of the form: `organizations/{organization_id}/environments/{environment_id}/caches/{cache_id}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/caches/{cachesId}`. |

### `apigee.organizations.environments.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the organization in which the environment will be created. Use the following structure in your request: `organizations/{org}` Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `name` | query | string | no | Optional. Name of the environment. |

### `apigee.organizations.environments.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the environment. Use the following structure in your request: `organizations/{org}/environments/{env}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}`. |

### `apigee.organizations.environments.deployments.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the api proxy or the shared flow deployment. Use the following structure in your request: `organizations/{org}/environments/{env}/deployments/{deployment}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/deployments/{deploymentsId}`. |

### `apigee.organizations.environments.deployments.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/deployments/{deploymentsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `apigee.organizations.environments.deployments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the environment for which to return deployment information in the following format: `organizations/{org}/environments/{env}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}`. |
| `sharedFlows` | query | boolean | no | Optional. Flag that specifies whether to return shared flow or API proxy deployments. Set to `true` to return shared flow deployments; set to `false` to return API proxy deployments. Defaults to `false`. |

### `apigee.organizations.environments.deployments.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/deployments/{deploymentsId}`. |

### `apigee.organizations.environments.deployments.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/deployments/{deploymentsId}`. |

### `apigee.organizations.environments.flowhooks.attachSharedFlowToFlowHook` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the flow hook to which the shared flow should be attached in the following format: `organizations/{org}/environments/{env}/flowhooks/{flowhook}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/flowhooks/{flowhooksId}`. |

### `apigee.organizations.environments.flowhooks.detachSharedFlowFromFlowHook` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the flow hook to detach in the following format: `organizations/{org}/environments/{env}/flowhooks/{flowhook}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/flowhooks/{flowhooksId}`. |

### `apigee.organizations.environments.flowhooks.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the flow hook in the following format: `organizations/{org}/environments/{env}/flowhooks/{flowhook}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/flowhooks/{flowhooksId}`. |

### `apigee.organizations.environments.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the environment. Use the following structure in your request: `organizations/{org}/environments/{env}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}`. |

### `apigee.organizations.environments.getAddonsConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the add-ons config. Must be in the format of `/organizations/{org}/environments/{env}/addonsConfig` Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/addonsConfig`. |

### `apigee.organizations.environments.getApiSecurityRuntimeConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the environment API Security Runtime configuration resource. Use the following structure in your request: `organizations/{org}/environments/{env}/apiSecurityRuntimeConfig` Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/apiSecurityRuntimeConfig`. |

### `apigee.organizations.environments.getDebugmask` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the debug mask. Use the following structure in your request: `organizations/{org}/environments/{env}/debugmask`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/debugmask`. |

### `apigee.organizations.environments.getDeployedConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the environment deployed configuration resource. Use the following structure in your request: `organizations/{org}/environments/{env}/deployedConfig` Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/deployedConfig`. |

### `apigee.organizations.environments.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `apigee.organizations.environments.getSecurityActionsConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the SecurityActionsConfig to retrieve. This will always be. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/securityActionsConfig`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `apigee.organizations.environments.getTraceConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the trace configuration. Use the following structure in your request: "organizations/\*/environments/\*/traceConfig". Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/traceConfig`. |

### `apigee.organizations.environments.keystores.aliases.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the keystore. Use the following format in your request: `organizations/{org}/environments/{env}/keystores/{keystore}`. |
| `_password` | query | string | no | DEPRECATED: For improved security, specify the password in the request body instead of using the query parameter. To specify the password in the request body, set `Content-type: multipart/form-data` part with name `password`. Password for the private key file, if required. |
| `alias` | query | string | conditional | Alias for the key/certificate pair. Values must match the regular expression `[\w\s-.]{1,255}`. This must be provided for all formats except `selfsignedcert`; self-signed certs may specify the alias in either this parameter or the JSON body. |
| `format` | query | string | yes | Required. Format of the data. Valid values include: `selfsignedcert`, `keycertfile`, or `pkcs12` |
| `ignoreExpiryValidation` | query | boolean | no | Flag that specifies whether to ignore expiry validation. If set to `true`, no expiry validation will be performed. |
| `ignoreNewlineValidation` | query | boolean | no | Flag that specifies whether to ignore newline validation. If set to `true`, no error is thrown when the file contains a certificate chain with no newline between each certificate. Defaults to `false`. |

### `apigee.organizations.environments.keystores.aliases.csr` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the alias. Use the following format in your request: `organizations/{org}/environments/{env}/keystores/{keystore}/aliases/{alias}`. |

### `apigee.organizations.environments.keystores.aliases.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the alias. Use the following format in your request: `organizations/{org}/environments/{env}/keystores/{keystore}/aliases/{alias}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/keystores/{keystoresId}/aliases/{aliasesId}`. |

### `apigee.organizations.environments.keystores.aliases.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the alias. Use the following format in your request: `organizations/{org}/environments/{env}/keystores/{keystore}/aliases/{alias}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/keystores/{keystoresId}/aliases/{aliasesId}`. |

### `apigee.organizations.environments.keystores.aliases.getCertificate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the alias. Use the following format in your request: `organizations/{org}/environments/{env}/keystores/{keystore}/aliases/{alias}`. |

### `apigee.organizations.environments.keystores.aliases.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the alias. Use the following format in your request: `organizations/{org}/environments/{env}/keystores/{keystore}/aliases/{alias}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/keystores/{keystoresId}/aliases/{aliasesId}`. |
| `ignoreExpiryValidation` | query | boolean | yes | Required. Flag that specifies whether to ignore expiry validation. If set to `true`, no expiry validation will be performed. |
| `ignoreNewlineValidation` | query | boolean | no | Flag that specifies whether to ignore newline validation. If set to `true`, no error is thrown when the file contains a certificate chain with no newline between each certificate. Defaults to `false`. |

### `apigee.organizations.environments.keystores.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the environment in which to create the keystore. Use the following format in your request: `organizations/{org}/environments/{env}` |
| `name` | query | string | no | Optional. Name of the keystore. Overrides the value in Keystore. |

### `apigee.organizations.environments.keystores.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the keystore. Use the following format in your request: `organizations/{org}/environments/{env}/keystores/{keystore}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/keystores/{keystoresId}`. |

### `apigee.organizations.environments.keystores.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the keystore. Use the following format in your request: `organizations/{org}/environments/{env}/keystores/{keystore}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/keystores/{keystoresId}`. |

### `apigee.organizations.environments.keyvaluemaps.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the environment in which to create the key value map. Use the following structure in your request: `organizations/{org}/environments/{env}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}`. |

### `apigee.organizations.environments.keyvaluemaps.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the key value map. Use the following structure in your request: `organizations/{org}/environments/{env}/keyvaluemaps/{keyvaluemap}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/keyvaluemaps/{keyvaluemapsId}`. |

### `apigee.organizations.environments.keyvaluemaps.entries.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Scope as indicated by the URI in which to create the key value map entry. Use \*\*one\*\* of the following structures in your request: \* `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}`. \* `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}` \* `organizations/{organization}/keyvaluemaps/{keyvaluemap}`. If the KeyValueMap is under an API Proxy resource that has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/keyvaluemaps/{keyvaluemapsId}`. In the text, `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}` (route of `apigee.organizations.apis.keyvaluemaps.entries.create`), `organizations/{organization}/keyvaluemaps/{keyvaluemap}` (route of `apigee.organizations.keyvaluemaps.entries.create`) name other routes, not this method (see Notes). |

### `apigee.organizations.environments.keyvaluemaps.entries.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Scope as indicated by the URI in which to delete the key value map entry. Use \*\*one\*\* of the following structures in your request: \* `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}/entries/{entry}`. \* `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}/entries/{entry}` \* `organizations/{organization}/keyvaluemaps/{keyvaluemap}/entries/{entry}`. If the KeyValueMap is under an API Proxy resource that has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/keyvaluemaps/{keyvaluemapsId}/entries/{entriesId}`. In the text, `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}/entries/{entry}` (route of `apigee.organizations.apis.keyvaluemaps.entries.delete`), `organizations/{organization}/keyvaluemaps/{keyvaluemap}/entries/{entry}` (route of `apigee.organizations.keyvaluemaps.entries.delete`) name other routes, not this method (see Notes). |

### `apigee.organizations.environments.keyvaluemaps.entries.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Scope as indicated by the URI in which to fetch the key value map entry/value. Use \*\*one\*\* of the following structures in your request: \* `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}/entries/{entry}`. \* `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}/entries/{entry}` \* `organizations/{organization}/keyvaluemaps/{keyvaluemap}/entries/{entry}`. If the KeyValueMap is under an API Proxy resource that has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/keyvaluemaps/{keyvaluemapsId}/entries/{entriesId}`. In the text, `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}/entries/{entry}` (route of `apigee.organizations.apis.keyvaluemaps.entries.get`), `organizations/{organization}/keyvaluemaps/{keyvaluemap}/entries/{entry}` (route of `apigee.organizations.keyvaluemaps.entries.get`) name other routes, not this method (see Notes). |

### `apigee.organizations.environments.keyvaluemaps.entries.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Scope as indicated by the URI in which to list key value maps. Use \*\*one\*\* of the following structures in your request: \* `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}`. \* `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}` \* `organizations/{organization}/keyvaluemaps/{keyvaluemap}`. If the KeyValueMap is under an API Proxy resource that has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/keyvaluemaps/{keyvaluemapsId}`. In the text, `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}` (route of `apigee.organizations.apis.keyvaluemaps.entries.list`), `organizations/{organization}/keyvaluemaps/{keyvaluemap}` (route of `apigee.organizations.keyvaluemaps.entries.list`) name other routes, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of key value entries to return. If unspecified, at most 100 entries will be returned. |
| `pageToken` | query | string | no | Optional. Page token. If provides, must be a valid key value entry returned from a previous call that can be used to retrieve the next page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApigeeV1ListKeyValueEntriesResponse`); pass its value as `pageToken`. |

### `apigee.organizations.environments.keyvaluemaps.entries.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Scope as indicated by the URI in which to create the key value map entry. Use \*\*one\*\* of the following structures in your request: \* `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}`. \* `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}` \* `organizations/{organization}/keyvaluemaps/{keyvaluemap}`. If the KeyValueMap is under an API Proxy resource that has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/keyvaluemaps/{keyvaluemapsId}/entries/{entriesId}`. In the text, `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}` (route of `apigee.organizations.apis.keyvaluemaps.update`) names another route, not this method (see Notes). |

### `apigee.organizations.environments.keyvaluemaps.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Scope as indicated by the URI in which to fetch the key value map. Use \*\*one\*\* of the following structures in your request: \* `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}`. \* `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}` \* `organizations/{organization}/keyvaluemaps/{keyvaluemap}`. If the KeyValueMap is under an API Proxy resource that has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/keyvaluemaps/{keyvaluemapsId}`. In the text, `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}` (route of `apigee.organizations.apis.keyvaluemaps.get`), `organizations/{organization}/keyvaluemaps/{keyvaluemap}` (route of `apigee.organizations.keyvaluemaps.get`) name other routes, not this method (see Notes). |

### `apigee.organizations.environments.keyvaluemaps.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Scope as indicated by the URI in which to fetch the key value map. Use \*\*one\*\* of the following structures in your request: \* `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}`. \* `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}` \* `organizations/{organization}/keyvaluemaps/{keyvaluemap}`. If the KeyValueMap is under an API Proxy resource that has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/keyvaluemaps/{keyvaluemapsId}`. In the text, `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}` (route of `apigee.organizations.apis.keyvaluemaps.update`), `organizations/{organization}/keyvaluemaps/{keyvaluemap}` (route of `apigee.organizations.keyvaluemaps.update`) name other routes, not this method (see Notes). |

### `apigee.organizations.environments.modifyEnvironment` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the environment. Use the following structure in your request: `organizations/{org}/environments/{environment}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | List of fields to be updated. Fields that can be updated: node_config. |

### `apigee.organizations.environments.optimizedStats.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name for which the interactive query will be executed. Use the following format in your request: `organizations/{org}/environments/{env}/optimizedStats/{dimensions}` Dimensions let you view metrics in meaningful groupings, such as `apiproxy`, `target_host`. The value of `dimensions` should be a comma-separated list as shown below: `organizations/{org}/environments/{env}/optimizedStats/apiproxy,request_verb` Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/optimizedStats/{optimizedStatsId}`. |
| `accuracy` | query | string | no | No longer used by Apigee. Supported for backwards compatibility. |
| `aggTable` | query | string | no | Table name used to query custom aggregate tables. If this parameter is skipped, then Apigee will try to retrieve the data from fact tables which will be expensive. |
| `filter` | query | string | no | Filter that enables you to drill-down on specific dimension values. |
| `limit` | query | string | no | Maximum number of result items to return. |
| `offset` | query | string | no | Offset value. Use `offset` with `limit` to enable pagination of results. For example, to display results 11-20, set limit to `10` and offset to `10`. |
| `realtime` | query | boolean | no | No longer used by Apigee. Supported for backwards compatibility. |
| `select` | query | string | yes | Required. Comma-separated list of metrics. For example: `sum(message_count),sum(error_count)` |
| `sonar` | query | boolean | no | Routes the query to API Monitoring for the last hour. |
| `sort` | query | string | no | Flag that specifies whether the sort order should be ascending or descending. Valid values include `DESC` and `ASC`. |
| `sortby` | query | string | no | Comma-separated list of metrics to sort the final result. |
| `timeRange` | query | string | yes | Required. Time interval for the interactive query. Time range is specified in GMT as `start~end`. For example: `04/15/2017 00:00~05/15/2017 23:59` |
| `timeUnit` | query | string | no | Granularity of metrics returned. Valid values include: `second`, `minute`, `hour`, `day`, `week`, or `month`. |
| `topk` | query | string | no | Top number of results to return. For example, to return the top 5 results, set `topk=5`. |
| `tsAscending` | query | boolean | no | Flag that specifies whether to list timestamps in ascending (`true`) or descending (`false`) order. Apigee recommends setting this value to `true` if you are using `sortby` with `sort=DESC`. |
| `tzo` | query | string | no | Timezone offset value. |

### `apigee.organizations.environments.queries.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Must be of the form `organizations/{org}/environments/{env}`. |

### `apigee.organizations.environments.queries.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the asynchronous query to get. Must be of the form `organizations/{org}/environments/{env}/queries/{queryId}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/queries/{queriesId}`. |

### `apigee.organizations.environments.queries.getResult` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the asynchronous query result to get. Must be of the form `organizations/{org}/environments/{env}/queries/{queryId}/result`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/queries/{queriesId}/result`. |

### `apigee.organizations.environments.queries.getResulturl` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the asynchronous query result to get. Must be of the form `organizations/{org}/environments/{env}/queries/{queryId}/resulturl`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/queries/{queriesId}/resulturl`. |

### `apigee.organizations.environments.queries.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Must be of the form `organizations/{org}/environments/{env}`. |
| `dataset` | query | string | no | Filter response list by dataset. Example: `api`, `mint` |
| `from` | query | string | no | Filter response list by returning asynchronous queries that created after this date time. Time must be in ISO date-time format like '2011-12-03T10:15:30Z'. |
| `inclQueriesWithoutReport` | query | string | no | Flag to include asynchronous queries that don't have a report denifition. |
| `status` | query | string | no | Filter response list by asynchronous query status. |
| `submittedBy` | query | string | no | Filter response list by user who submitted queries. |
| `to` | query | string | no | Filter response list by returning asynchronous queries that created before this date time. Time must be in ISO date-time format like '2011-12-03T10:16:30Z'. |

### `apigee.organizations.environments.references.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent environment name under which the Reference will be created. Must be of the form `organizations/{org}/environments/{env}`. |

### `apigee.organizations.environments.references.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Reference to delete. Must be of the form `organizations/{org}/environments/{env}/references/{ref}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/references/{referencesId}`. |

### `apigee.organizations.environments.references.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Reference to get. Must be of the form `organizations/{org}/environments/{env}/references/{ref}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/references/{referencesId}`. |

### `apigee.organizations.environments.references.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Reference to update. Must be of the form `organizations/{org}/environments/{env}/references/{ref}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/references/{referencesId}`. |

### `apigee.organizations.environments.resourcefiles.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the environment in which to create the resource file in the following format: `organizations/{org}/environments/{env}`. |
| `name` | query | string | yes | Required. Name of the resource file. Must match the regular expression: \[a-zA-Z0-9:/\\!@#$%^&{}\\\[\\\]()+\-=,.~'\` \]{1,255} |
| `type` | query | string | yes | Required. Resource file type. {{ resource_file_type }} |

### `apigee.organizations.environments.resourcefiles.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the environment in the following format: `organizations/{org}/environments/{env}`. |
| `type` | path | string | yes | Required. Resource file type. {{ resource_file_type }} |
| `name` | path | string | yes | Required. ID of the resource file to delete. Must match the regular expression: \[a-zA-Z0-9:/\\!@#$%^&{}\\\[\\\]()+\-=,.~'\` \]{1,255} |

### `apigee.organizations.environments.resourcefiles.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the environment in the following format: `organizations/{org}/environments/{env}`. |
| `type` | path | string | yes | Required. Resource file type. {{ resource_file_type }} |
| `name` | path | string | yes | Required. ID of the resource file. Must match the regular expression: \[a-zA-Z0-9:/\\!@#$%^&{}\\\[\\\]()+\-=,.~'\` \]{1,255} |

### `apigee.organizations.environments.resourcefiles.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the environment in which to list resource files in the following format: `organizations/{org}/environments/{env}`. |
| `type` | query | string | no | Optional. Type of resource files to list. {{ resource_file_type }} |

### `apigee.organizations.environments.resourcefiles.listEnvironmentResources` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the environment in which to list resource files in the following format: `organizations/{org}/environments/{env}`. |
| `type` | path | string | yes | Required in the URL (corrected from the Discovery document, which begins with "Optional."; see Notes). Type of resource files to list. {{ resource_file_type }} |

### `apigee.organizations.environments.resourcefiles.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the environment in the following format: `organizations/{org}/environments/{env}`. |
| `type` | path | string | yes | Required. Resource file type. {{ resource_file_type }} |
| `name` | path | string | yes | Required. ID of the resource file to update. Must match the regular expression: \[a-zA-Z0-9:/\\!@#$%^&{}\\\[\\\]()+\-=,.~'\` \]{1,255} |

### `apigee.organizations.environments.securityActions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The organization and environment that this SecurityAction applies to. Format: organizations/{org}/environments/{env} |
| `securityActionId` | query | string | yes | Required. The ID to use for the SecurityAction, which will become the final component of the action's resource name. This value should be 0-61 characters, and valid format is (^\[a-z\](\[a-z0-9-\]{​0,61}\[a-z0-9\])?$). |

### `apigee.organizations.environments.securityActions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the security action to delete. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/securityActions/{securityActionsId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `apigee.organizations.environments.securityActions.disable` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the SecurityAction to disable. Format: organizations/{org}/environments/{env}/securityActions/{security_action} |

### `apigee.organizations.environments.securityActions.enable` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the SecurityAction to enable. Format: organizations/{org}/environments/{env}/securityActions/{security_action} |

### `apigee.organizations.environments.securityActions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The fully qualified name of the SecurityAction to retrieve. Format: organizations/{org}/environments/{env}/securityActions/{security_action} Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/securityActions/{securityActionsId}`. |

### `apigee.organizations.environments.securityActions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of SecurityActions. Format: organizations/{org}/environments/{env} |
| `filter` | query | string | no | The filter expression to filter List results. https://google.aip.dev/160. Allows for filtering over: state and api_proxies. E.g.: state = ACTIVE AND apiProxies:foo. Filtering by action is not supported https://github.com/aip-dev/google.aip.dev/issues/624 |
| `pageSize` | query | integer (int32) | no | The maximum number of SecurityActions to return. If unspecified, at most 50 SecurityActions will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | A page token, received from a previous `ListSecurityActions` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListSecurityActions` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApigeeV1ListSecurityActionsResponse`); pass its value as `pageToken`. |

### `apigee.organizations.environments.securityActions.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. This field is ignored during creation as per AIP-133. Please set the `security_action_id` field in the CreateSecurityActionRequest when creating a new SecurityAction. Format: organizations/{org}/environments/{env}/securityActions/{security_action} Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/securityActions/{securityActionsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. Valid fields to update are `description`, `state`, `allow`, `deny`, and `flag`, `expire_time`, and `ttl`, `api_proxies`, and `condition_config`. In the REST URL, send each path in lowerCamelCase: `expireTime`, `apiProxies`, `conditionConfig` (see Notes). |

### `apigee.organizations.environments.securityIncidents.batchUpdate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required in the URL (corrected from the Discovery document, which begins with "Optional."; see Notes). The parent resource shared by all security incidents being updated. If this is set, the parent field in the UpdateSecurityIncidentRequest messages must either be empty or match this field. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}`. |

### `apigee.organizations.environments.securityIncidents.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Security incident in the following format: `organizations/{org}/environments/{environment}/securityIncidents/{incident}`. Example: organizations/testOrg/environments/testEnv/securityIncidents/1234-4567-890-111 Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/securityIncidents/{securityIncidentsId}`. |

### `apigee.organizations.environments.securityIncidents.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. For a specific organization, list of all the security incidents. Format: `organizations/{org}/environments/{environment}` |
| `filter` | query | string | no | The filter expression to be used to get the list of security incidents, where filtering can be done on API Proxies. Example: filter = "api_proxy = /", "first_detected_time >", "last_detected_time <" |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of incidents to return. The service may return fewer than this value. If unspecified, at most 50 incidents will be returned. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListSecurityIncident` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApigeeV1ListSecurityIncidentsResponse`); pass its value as `pageToken`. |

### `apigee.organizations.environments.securityIncidents.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Immutable. Name of the security incident resource. Format: organizations/{org}/environments/{environment}/securityIncidents/{incident} Example: organizations/apigee-org/environments/dev/securityIncidents/1234-5678-9101-1111 Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/securityIncidents/{securityIncidentsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The list of fields to update. Allowed fields are: - observability |

### `apigee.organizations.environments.securityReports.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Must be of the form `organizations/{org}/environments/{env}`. |

### `apigee.organizations.environments.securityReports.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the security report to get. Must be of the form `organizations/{org}/environments/{env}/securityReports/{reportId}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/securityReports/{securityReportsId}`. |

### `apigee.organizations.environments.securityReports.getResult` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the security report result to get. Must be of the form `organizations/{org}/environments/{env}/securityReports/{reportId}/result`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/securityReports/{securityReportsId}/result`. |

### `apigee.organizations.environments.securityReports.getResultView` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the security report result view to get. Must be of the form `organizations/{org}/environments/{env}/securityReports/{reportId}/resultView`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/securityReports/{securityReportsId}/resultView`. |

### `apigee.organizations.environments.securityReports.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent resource name. Must be of the form `organizations/{org}/environments/{env}`. |
| `dataset` | query | string | no | Filter response list by dataset. Example: `api`, `mint` |
| `from` | query | string | no | Filter response list by returning security reports that created after this date time. Time must be in ISO date-time format like '2011-12-03T10:15:30Z'. |
| `pageSize` | query | integer (int32) | no | The maximum number of security report to return in the list response. |
| `pageToken` | query | string | no | Token returned from the previous list response to fetch the next page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApigeeV1ListSecurityReportsResponse`); pass its value as `pageToken`. |
| `status` | query | string | no | Filter response list by security reports status. |
| `submittedBy` | query | string | no | Filter response list by user who submitted queries. |
| `to` | query | string | no | Filter response list by returning security reports that created before this date time. Time must be in ISO date-time format like '2011-12-03T10:16:30Z'. |

### `apigee.organizations.environments.securityStats.queryTabularStats` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `orgenv` | path | string | yes | Required. Should be of the form organizations//environments/. |

### `apigee.organizations.environments.securityStats.queryTimeSeriesStats` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `orgenv` | path | string | yes | Required. Should be of the form organizations//environments/. |

### `apigee.organizations.environments.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}`. |

### `apigee.organizations.environments.sharedflows.deployments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name representing a shared flow in an environment in the following format: `organizations/{org}/environments/{env}/sharedflows/{sharedflow}` If the shared flow resource has the `space` attribute set, IAM permissions are checked differently . To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/sharedflows/{sharedflowsId}`. |

### `apigee.organizations.environments.sharedflows.revisions.deploy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the shared flow revision to deploy in the following format: `organizations/{org}/environments/{env}/sharedflows/{sharedflow}/revisions/{rev}` If the shared flow resource being deployed has the `space` attribute set, IAM permissions are checked differently . To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/sharedflows/{sharedflowsId}/revisions/{revisionsId}`. |
| `override` | query | boolean | no | Flag that specifies whether the new deployment replaces other deployed revisions of the shared flow in the environment. Set `override` to `true` to replace other deployed revisions. By default, `override` is `false` and the deployment is rejected if other revisions of the shared flow are deployed in the environment. |
| `serviceAccount` | query | string | no | Google Cloud IAM service account. The service account represents the identity of the deployed proxy, and determines what permissions it has. The format must be `{ACCOUNT_ID}@{PROJECT}.iam.gserviceaccount.com`. |

### `apigee.organizations.environments.sharedflows.revisions.getDeployments` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name representing a shared flow in an environment in the following format: `organizations/{org}/environments/{env}/sharedflows/{sharedflow}/revisions/{rev}` If the shared flow resource has the `space` attribute set, IAM permissions are checked differently . To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/sharedflows/{sharedflowsId}/revisions/{revisionsId}`. |

### `apigee.organizations.environments.sharedflows.revisions.undeploy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the shared flow revision to undeploy in the following format: `organizations/{org}/environments/{env}/sharedflows/{sharedflow}/revisions/{rev}` If the shared flow resource has the `space` attribute set, IAM permissions are checked differently . To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/sharedflows/{sharedflowsId}/revisions/{revisionsId}`. |

### `apigee.organizations.environments.stats.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name for which the interactive query will be executed. Use the following format in your request: `organizations/{org}/environments/{env}/stats/{dimensions}` Dimensions let you view metrics in meaningful groupings, such as `apiproxy` or `target_host`. The value of dimensions should be a comma-separated list, as shown below: `organizations/{org}/environments/{env}/stats/apiproxy,request_verb` Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/stats/{statsId}`. |
| `accuracy` | query | string | no | No longer used by Apigee. Supported for backwards compatibility. |
| `aggTable` | query | string | no | Table name used to query custom aggregate tables. If this parameter is skipped, then Apigee will try to retrieve the data from fact tables which will be expensive. |
| `filter` | query | string | no | Filter that enables you to drill down on specific dimension values. |
| `limit` | query | string | no | Maximum number of result items to return. |
| `offset` | query | string | no | Offset value. Use `offset` with `limit` to enable pagination of results. For example, to display results 11-20, set limit to `10` and offset to `10`. |
| `realtime` | query | boolean | no | No longer used by Apigee. Supported for backwards compatibility. |
| `select` | query | string | no | Comma-separated list of metrics. For example: `sum(message_count),sum(error_count)` |
| `sonar` | query | boolean | no | Routes the query to API Monitoring for the last hour. |
| `sort` | query | string | no | Flag that specifies whether the sort order should be ascending or descending. Valid values include: `DESC` and `ASC`. |
| `sortby` | query | string | no | Comma-separated list of metrics to sort the final result. |
| `timeRange` | query | string | no | Time interval for the interactive query. Time range is specified in GMT as `start~end`. For example: `04/15/2017 00:00~05/15/2017 23:59` |
| `timeUnit` | query | string | no | Granularity of metrics returned. Valid values include: `second`, `minute`, `hour`, `day`, `week`, or` month`. |
| `topk` | query | string | no | Top number of results to return. For example, to return the top 5 results, set `topk=5`. |
| `tsAscending` | query | boolean | no | Flag that specifies whether to list timestamps in ascending (`true`) or descending (`false`) order. Apigee recommends that you set this value to `true` if you are using `sortby` with `sort=DESC`. |
| `tzo` | query | string | no | Timezone offset value. |

### `apigee.organizations.environments.subscribe` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the environment. Use the following structure in your request: `organizations/{org}/environments/{env}` |

### `apigee.organizations.environments.targetservers.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent environment name under which the TargetServer will be created. Must be of the form `organizations/{org}/environments/{env}`. |
| `name` | query | string | no | Optional. The ID to give the TargetServer. This will overwrite the value in TargetServer. |

### `apigee.organizations.environments.targetservers.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the TargetServer to delete. Must be of the form `organizations/{org}/environments/{env}/targetservers/{target_server_id}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/targetservers/{targetserversId}`. |

### `apigee.organizations.environments.targetservers.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the TargetServer to get. Must be of the form `organizations/{org}/environments/{env}/targetservers/{target_server_id}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/targetservers/{targetserversId}`. |

### `apigee.organizations.environments.targetservers.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the TargetServer to replace. Must be of the form `organizations/{org}/environments/{env}/targetservers/{target_server_id}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/targetservers/{targetserversId}`. |

### `apigee.organizations.environments.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}`. |

### `apigee.organizations.environments.traceConfig.overrides.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource of the trace configuration override. Use the following structure in your request. "organizations/\*/environments/\*/traceConfig". Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/traceConfig`. |

### `apigee.organizations.environments.traceConfig.overrides.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the trace configuration override. Use the following structure in your request: "organizations/\*/environments/\*/traceConfig/overrides/\*". Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/traceConfig/overrides/{overridesId}`. |

### `apigee.organizations.environments.traceConfig.overrides.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the trace configuration override. Use the following structure in your request: "organizations/\*/environments/\*/traceConfig/overrides/\*". Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/traceConfig/overrides/{overridesId}`. |

### `apigee.organizations.environments.traceConfig.overrides.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent resource of the trace configuration override. Use the following structure in your request: "organizations/\*/environments/\*/traceConfig". Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/traceConfig`. |
| `pageSize` | query | integer (int32) | no | Maximum number of trace configuration overrides to return. If not specified, the maximum number returned is 25. The maximum number cannot exceed 100. |
| `pageToken` | query | string | no | A page token, returned from a previous `ListTraceConfigOverrides` call. Token value that can be used to retrieve the subsequent page. When paginating, all other parameters provided to `ListTraceConfigOverrides` must match those specified in the call to obtain the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApigeeV1ListTraceConfigOverridesResponse`); pass its value as `pageToken`. |

### `apigee.organizations.environments.traceConfig.overrides.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the trace configuration override. Use the following structure in your request: "organizations/\*/environments/\*/traceConfig/overrides/\*". Format for this method (from its `flatPath`): `organizations/{organizationsId}/environments/{environmentsId}/traceConfig/overrides/{overridesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | List of fields to be updated. |

### `apigee.organizations.environments.unsubscribe` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the environment. Use the following structure in your request: `organizations/{org}/environments/{env}` |

## Notes

- Generated from the Discovery document(s) v1 of `apigee` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/apigee.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261006) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/apigee.v1.json). Resources on this page: organizations.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are defined in the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Path variables described as "Optional" in the Discovery document are still required by the route shown, so they are `yes` in the Required column: `type` in `apigee.organizations.environments.resourcefiles.listEnvironmentResources`, `parent` in `apigee.organizations.environments.securityIncidents.batchUpdate`. Their "Optional" disagrees with the URL template, and the Discovery document defines no URL without that segment; their descriptions in the table are corrected to say that they are required. Where a sibling method covers an alternative parent (another resource's method listed separately), call that method's route instead.
- Corrected from the Discovery document: the description of `name` in `apigee.organizations.environments.keyvaluemaps.entries.update` gives the resource name formats `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}`, `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}` and `organizations/{organization}/keyvaluemaps/{keyvaluemap}`, but the path pattern of `name` is `^organizations/[^/]+/environments/[^/]+/keyvaluemaps/[^/]+/entries/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `apigee.organizations.environments.securityActions.delete` gives the resource name format `organizations/{org}/environment/{env}/securityActions/{security_action}`, but the path pattern of `name` is `^organizations/[^/]+/environments/[^/]+/securityActions/[^/]+$`; a value must match the pattern to reach the route.
- Regional endpoints: the Discovery document (`apigee` v1, revision 20261006) also lists 5 endpoints of the form `https://apigee.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `ch`, `eu`, `in`, `sa`, `us`. The method URLs above use the global host `https://apigee.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://apigee.us.rep.googleapis.com/`) and keep the path.
- Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; the table omits that format and shows the format from the method's `flatPath`, which is the route that the method's URL takes. The original descriptions are in the Discovery documents under Source.
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.".
- Caution (the Discovery text above is verbatim): the `orgenv` description of `apigee.organizations.environments.securityStats.queryTabularStats` and `queryTimeSeriesStats` reads "Should be of the form organizations//environments/." with the placeholders dropped; the Discovery path pattern of `orgenv` is `^organizations/[^/]+/environments/[^/]+$`, so the value has the form `organizations/{organization}/environments/{environment}`; there is no Apigee API (`apigee.googleapis.com`) proto in googleapis (no `google/cloud/apigee` at commit `97f6460`, checked 2026-11-30), so the dropped text is not known.
- Corrected from the Discovery document: the description of `apigee.organizations.environments.securityActions.enable` has a backtick (U+0060) before `ENABLED` in "(including ENABLED) return an error." and none after it, so the code span is not closed; this page closes it after `ENABLED`, as the description of `apigee.organizations.environments.securityActions.disable` does around `DISABLED` in the same sentence; there is no Apigee API (`apigee.googleapis.com`) proto in googleapis (no `google/cloud/apigee` at commit `97f6460`, checked 2026-11-30).
- Corrected from the Discovery document: the `name` description of `apigee.organizations.envgroups.patch` has a backtick (U+0060) before `organizations/{org}/envgroups/{envgroup}` and none before the final period, so the code span is not closed; this page closes it after `{envgroup}` (the Discovery path pattern of the parameter is `^organizations/[^/]+/envgroups/[^/]+$`); there is no Apigee API (`apigee.googleapis.com`) proto in googleapis (no `google/cloud/apigee` at commit `97f6460`, checked 2026-11-30).
- Adapted from the Discovery document: the `name` description of `apigee.organizations.environments.securityIncidents.get` opens the format `organizations/{org}/environments/{environment}/securityIncidents/{incident}` with a backtick (U+0060) and ends it with an apostrophe (U+0027); this page ends the code span with a backtick instead (an editorial change to close the span; the Discovery path pattern of the parameter is `^organizations/[^/]+/environments/[^/]+/securityIncidents/[^/]+$`); there is no Apigee API (`apigee.googleapis.com`) proto in googleapis (no `google/cloud/apigee` at commit `97f6460`, checked 2026-11-30).
- Corrected from the Discovery document: the upstream tooling markers `LINT.IfChange(allowed_update_fields_comment)` and `LINT.ThenChange()` are removed from the `updateMask` description of `apigee.organizations.environments.securityIncidents.patch` and of `GoogleCloudApigeeV1UpdateSecurityIncidentRequest` (the remaining text, "Allowed fields are: - observability", is verbatim); they are not part of the API contract.
- Descriptions not marked as corrected are verbatim from Discovery, which drops angle-bracket placeholders of the source comments (on this page: `apigee.organizations.environments.securityStats.queryTabularStats.orgenv`, `apigee.organizations.environments.securityStats.queryTimeSeriesStats.orgenv`): a format such as `projects//locations/global` stands for `projects/{project}/locations/global` (likewise `"@.iam.gserviceaccount.com"` lost the account ID before `@`, and a name format ending in a collection such as `projects/*/locations/*/registrations/` lost its last ID), and an expression such as `... && in labels` lost its left operand (for example `'label_value' in labels`). Check the method or field in the product's REST reference before relying on such a format.
- Source: https://apigee.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
