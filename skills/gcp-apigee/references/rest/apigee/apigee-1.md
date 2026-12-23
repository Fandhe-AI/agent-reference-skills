---
source: https://apigee.googleapis.com/$discovery/rest?version=v1
---

# Apigee API REST API (apigee) (part 1/3)

## Signature / Usage

Base URL: `https://apigee.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `apigee.hybrid.issuers.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Lists hybrid services and its trusted issuers service account ids. This api is authenticated and unauthorized(allow all the users) and used by runtime authn-authz service to query control plane's issuer service account ids.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListHybridIssuersResponse`

### `apigee.organizations.analytics.datastores.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/analytics/datastores`
- Create a Datastore for an org
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1Datastore`; Response: `GoogleCloudApigeeV1Datastore`

### `apigee.organizations.analytics.datastores.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Delete a Datastore from an org.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `apigee.organizations.analytics.datastores.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Get a Datastore
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Datastore`

### `apigee.organizations.analytics.datastores.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/analytics/datastores`
- List Datastores
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListDatastoresResponse`

### `apigee.organizations.analytics.datastores.test`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/analytics/datastores:test`
- Test if Datastore configuration is correct. This includes checking if credentials provided by customer have required permissions in target destination storage
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1Datastore`; Response: `GoogleCloudApigeeV1TestDatastoreResponse`

### `apigee.organizations.analytics.datastores.update`

- Versions: v1
- `PUT https://apigee.googleapis.com/v1/{+name}`
- Update a Datastore
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1Datastore`; Response: `GoogleCloudApigeeV1Datastore`

### `apigee.organizations.apimServiceExtensions.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/apimServiceExtensions`
- Creates an APIM ServiceExtension in an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1ApimServiceExtension`; Response: `GoogleLongrunningOperation`

### `apigee.organizations.apimServiceExtensions.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes APIM service extension from an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `apigee.organizations.apimServiceExtensions.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets APIM service extension details.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ApimServiceExtension`

### `apigee.organizations.apimServiceExtensions.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/apimServiceExtensions`
- Lists all APIM service extensions in an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListApimServiceExtensionsResponse`

### `apigee.organizations.apimServiceExtensions.patch`

- Versions: v1
- `PATCH https://apigee.googleapis.com/v1/{+name}`
- Updates an APIM service extension in an organization.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1ApimServiceExtension`; Response: `GoogleLongrunningOperation`

### `apigee.organizations.apiproducts.attributes`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}/attributes`
- Updates or creates API product attributes. This API \*\*replaces\*\* the current list of attributes with the attributes specified in the request body. In this way, you can update existing attributes, add new attributes, or delete existing attributes by omitting them from the request body. \*\*Note\*\*: OAuth access tokens and Key Management Service (KMS) entities (apps, developers, and API products) are cached for 180 seconds (current default). Any custom attributes associated with entities also get cached for at least 180 seconds after entity is accessed during runtime. In this case, the `ExpiresIn` element on the OAuthV2 policy won't be able to expire an access token in less than 180 seconds.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1Attributes`; Response: `GoogleCloudApigeeV1Attributes`

### `apigee.organizations.apiproducts.attributes.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes an API product attribute.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Attribute`

### `apigee.organizations.apiproducts.attributes.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets the value of an API product attribute.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Attribute`

### `apigee.organizations.apiproducts.attributes.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/attributes`
- Lists all API product attributes.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Attributes`

### `apigee.organizations.apiproducts.attributes.updateApiProductAttribute`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}`
- Updates the value of an API product attribute. \*\*Note\*\*: OAuth access tokens and Key Management Service (KMS) entities (apps, developers, and API products) are cached for 180 seconds (current default). Any custom attributes associated with entities also get cached for at least 180 seconds after entity is accessed during runtime. In this case, the `ExpiresIn` element on the OAuthV2 policy won't be able to expire an access token in less than 180 seconds.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1Attribute`; Response: `GoogleCloudApigeeV1Attribute`

### `apigee.organizations.apiproducts.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/apiproducts`
- Creates an API product in an organization. You create API products after you have proxied backend services using API proxies. An API product is a collection of API resources combined with quota settings and metadata that you can use to deliver customized and productized API bundles to your developer community. This metadata can include: - Scope - Environments - API proxies - Extensible profile API products enable you repackage APIs on the fly, without having to do any additional coding or configuration. Apigee recommends that you start with a simple API product including only required elements. You then provision credentials to apps to enable them to start testing your APIs. After you have authentication and authorization working against a simple API product, you can iterate to create finer-grained API products, defining different sets of API resources for each API product. \*\*WARNING:\*\* - If you don't specify an API proxy in the request body, \*any\* app associated with the product can make calls to \*any\* API in your entire organization. - If you don't specify an environment in the request body, the product allows access to all environments. For more information, see What is an API product?
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1ApiProduct`; Response: `GoogleCloudApigeeV1ApiProduct`

### `apigee.organizations.apiproducts.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes an API product from an organization. Deleting an API product causes app requests to the resource URIs defined in the API product to fail. Ensure that you create a new API product to serve existing apps, unless your intention is to disable access to the resources defined in the API product. The API product name required in the request URL is the internal name of the product, not the display name. While they may be the same, it depends on whether the API product was created via the UI or the API. View the list of API products to verify the internal name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ApiProduct`

### `apigee.organizations.apiproducts.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets configuration details for an API product. The API product name required in the request URL is the internal name of the product, not the display name. While they may be the same, it depends on whether the API product was created via the UI or the API. View the list of API products to verify the internal name.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ApiProduct`

### `apigee.organizations.apiproducts.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/apiproducts`
- Lists all API product names for an organization. Filter the list by passing an `attributename` and `attibutevalue`. The maximum number of API products returned is 1000. You can paginate the list of API products returned using the `startKey` and `count` query parameters. If the resource has the `space` attribute set, the response may not return all resources. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListApiProductsResponse`

### `apigee.organizations.apiproducts.move`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}:move`
- Moves an API product to a different space.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1MoveApiProductRequest`; Response: `GoogleCloudApigeeV1ApiProduct`

### `apigee.organizations.apiproducts.rateplans.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/rateplans`
- Create a rate plan that is associated with an API product in an organization. Using rate plans, API product owners can monetize their API products by configuring one or more of the following: - Billing frequency - Initial setup fees for using an API product - Payment funding model (postpaid only) - Fixed recurring or consumption-based charges for using an API product - Revenue sharing with developer partners An API product can have multiple rate plans associated with it but \*only one\* rate plan can be active at any point of time. \*\*Note: From the developer's perspective, they purchase API products not rate plans.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1RatePlan`; Response: `GoogleCloudApigeeV1RatePlan`

### `apigee.organizations.apiproducts.rateplans.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes a rate plan.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1RatePlan`

### `apigee.organizations.apiproducts.rateplans.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets the details of a rate plan.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1RatePlan`

### `apigee.organizations.apiproducts.rateplans.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/rateplans`
- Lists all the rate plans for an API product.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListRatePlansResponse`

### `apigee.organizations.apiproducts.rateplans.update`

- Versions: v1
- `PUT https://apigee.googleapis.com/v1/{+name}`
- Updates an existing rate plan.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1RatePlan`; Response: `GoogleCloudApigeeV1RatePlan`

### `apigee.organizations.apiproducts.update`

- Versions: v1
- `PUT https://apigee.googleapis.com/v1/{+name}`
- Updates an existing API product. You must include all required values, whether or not you are updating them, as well as any optional values that you are updating. The API product name required in the request URL is the internal name of the product, not the display name. While they may be the same, it depends on whether the API product was created via UI or API. View the list of API products to identify their internal names. \*\*Note:\*\* We recommend that you avoid making concurrent update requests for the same resource. Near-simultaneous writes to the same entity can result in conflicts and unexpected behavior. Ensure operations are sequential when modifying a single resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1ApiProduct`; Response: `GoogleCloudApigeeV1ApiProduct`

### `apigee.organizations.apis.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/apis`
- Creates an API proxy. The API proxy created will not be accessible at runtime until it is deployed to an environment. Create a new API proxy by setting the `name` query parameter to the name of the API proxy. Import an API proxy configuration bundle stored in zip format on your local machine to your organization by doing the following: \* Set the `name` query parameter to the name of the API proxy. \* Set the `action` query parameter to `import`. \* Set the `Content-Type` header to `multipart/form-data`. \* Pass as a file the name of API proxy configuration bundle stored in zip format on your local machine using the `file` form field. \*\*Note\*\*: To validate the API proxy configuration bundle only without importing it, set the `action` query parameter to `validate`. When importing an API proxy configuration bundle, if the API proxy does not exist, it will be created. If the API proxy exists, then a new revision is created. Invalid API proxy configurations are rejected, and a list of validation errors is returned to the client.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleApiHttpBody`; Response: `GoogleCloudApigeeV1ApiProxyRevision`

### `apigee.organizations.apis.debugsessions.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/debugsessions`
- Lists debug sessions that are currently active in the given API Proxy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListApiDebugSessionsResponse`

### `apigee.organizations.apis.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes an API proxy and all associated endpoints, policies, resources, and revisions. The API proxy must be undeployed before you can delete it.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ApiProxy`

### `apigee.organizations.apis.deployments.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/deployments`
- Lists all deployments of an API proxy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListDeploymentsResponse`

### `apigee.organizations.apis.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets an API proxy including a list of existing revisions.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ApiProxy`

### `apigee.organizations.apis.keyvaluemaps.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/keyvaluemaps`
- Creates a key value map in an API proxy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1KeyValueMap`; Response: `GoogleCloudApigeeV1KeyValueMap`

### `apigee.organizations.apis.keyvaluemaps.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes a key value map from an API proxy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1KeyValueMap`

### `apigee.organizations.apis.keyvaluemaps.entries.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/entries`
- Creates key value entries in a key value map scoped to an organization, environment, or API proxy. \*\*Note\*\*: Supported for Apigee hybrid 1.8.x and higher.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1KeyValueEntry`; Response: `GoogleCloudApigeeV1KeyValueEntry`

### `apigee.organizations.apis.keyvaluemaps.entries.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes a key value entry from a key value map scoped to an organization, environment, or API proxy. \*\*Notes:\*\* \* After you delete the key value entry, the policy consuming the entry will continue to function with its cached values for a few minutes. This is expected behavior. \* Supported for Apigee hybrid 1.8.x and higher.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1KeyValueEntry`

### `apigee.organizations.apis.keyvaluemaps.entries.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Get the key value entry value for a key value map scoped to an organization, environment, or API proxy. \*\*Note\*\*: Supported for Apigee hybrid 1.8.x and higher.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1KeyValueEntry`

### `apigee.organizations.apis.keyvaluemaps.entries.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/entries`
- Lists key value entries for key values maps scoped to an organization, environment, or API proxy. \*\*Note\*\*: Supported for Apigee hybrid 1.8.x and higher.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListKeyValueEntriesResponse`

### `apigee.organizations.apis.keyvaluemaps.entries.update`

- Versions: v1
- `PUT https://apigee.googleapis.com/v1/{+name}`
- Update key value entry scoped to an organization, environment, or API proxy for an existing key.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1KeyValueEntry`; Response: `GoogleCloudApigeeV1KeyValueEntry`

### `apigee.organizations.apis.keyvaluemaps.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Get the key value map scoped to an organization, environment, or API proxy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1KeyValueMap`

### `apigee.organizations.apis.keyvaluemaps.update`

- Versions: v1
- `PUT https://apigee.googleapis.com/v1/{+name}`
- Update the key value map scoped to an organization, environment, or API proxy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1KeyValueMap`; Response: `GoogleCloudApigeeV1KeyValueMap`

### `apigee.organizations.apis.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/apis`
- Lists the names of all API proxies in an organization. The names returned correspond to the names defined in the configuration files for each API proxy. If the resource has the `space` attribute set, the response may not return all resources. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListApiProxiesResponse`

### `apigee.organizations.apis.move`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}:move`
- Moves an API proxy to a different space.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1MoveApiProxyRequest`; Response: `GoogleCloudApigeeV1ApiProxy`

### `apigee.organizations.apis.patch`

- Versions: v1
- `PATCH https://apigee.googleapis.com/v1/{+name}`
- Updates an existing API proxy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1ApiProxy`; Response: `GoogleCloudApigeeV1ApiProxy`

### `apigee.organizations.apis.revisions.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes an API proxy revision and all policies, resources, endpoints, and revisions associated with it. The API proxy revision must be undeployed before you can delete it.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ApiProxyRevision`

### `apigee.organizations.apis.revisions.deployments.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/deployments`
- Lists all deployments of an API proxy revision.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListDeploymentsResponse`

### `apigee.organizations.apis.revisions.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets an API proxy revision. To download the API proxy configuration bundle for the specified revision as a zip file, set the `format` query parameter to `bundle`. If you are using curl, specify `-o filename.zip` to save the output to a file; otherwise, it displays to `stdout`. Then, develop the API proxy configuration locally and upload the updated API proxy configuration revision, as described in \[updateApiProxyRevision\](updateApiProxyRevision).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleApiHttpBody`

### `apigee.organizations.apis.revisions.updateApiProxyRevision`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}`
- Updates an existing API proxy revision by uploading the API proxy configuration bundle as a zip file from your local machine. You can update only API proxy revisions that have never been deployed. After deployment, an API proxy revision becomes immutable, even if it is undeployed. Set the `Content-Type` header to either `multipart/form-data` or `application/octet-stream`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleApiHttpBody`; Response: `GoogleCloudApigeeV1ApiProxyRevision`

### `apigee.organizations.appgroups.apps.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/apps`
- Creates an app and associates it with an AppGroup. This API associates the AppGroup app with the specified API product and auto-generates an API key for the app to use in calls to API proxies inside that API product. The `name` is the unique ID of the app that you can use in API calls.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1AppGroupApp`; Response: `GoogleCloudApigeeV1AppGroupApp`

### `apigee.organizations.appgroups.apps.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes an AppGroup app. \*\*Note\*\*: The delete operation is asynchronous. The AppGroup app is deleted immediately, but its associated resources, such as app keys or access tokens, may take anywhere from a few seconds to a few minutes to be deleted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1AppGroupApp`

### `apigee.organizations.appgroups.apps.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Returns the details for an AppGroup app.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1AppGroupApp`

### `apigee.organizations.appgroups.apps.keys.apiproducts.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Removes an API product from an app's consumer key. After the API product is removed, the app cannot access the API resources defined in that API product. \*\*Note\*\*: The consumer key is not removed, only its association with the API product.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1AppGroupAppKey`

### `apigee.organizations.appgroups.apps.keys.apiproducts.updateAppGroupAppKeyApiProduct`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}`
- Approves or revokes the consumer key for an API product. After a consumer key is approved, the app can use it to access APIs. A consumer key that is revoked or pending cannot be used to access an API. Any access tokens associated with a revoked consumer key will remain active. However, Apigee checks the status of the consumer key and if set to `revoked` will not allow access to the API.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `apigee.organizations.appgroups.apps.keys.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/keys`
- Creates a custom consumer key and secret for a AppGroup app. This is particularly useful if you want to migrate existing consumer keys and secrets to Apigee from another system. Consumer keys and secrets can contain letters, numbers, underscores, and hyphens. No other special characters are allowed. To avoid service disruptions, a consumer key and secret should not exceed 2 KBs each. \*\*Note\*\*: When creating the consumer key and secret, an association to API products will not be made. Therefore, you should not specify the associated API products in your request. Instead, use the UpdateAppGroupAppKey API to make the association after the consumer key and secret are created. If a consumer key and secret already exist, you can keep them or delete them using the DeleteAppGroupAppKey API.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1AppGroupAppKey`; Response: `GoogleCloudApigeeV1AppGroupAppKey`

### `apigee.organizations.appgroups.apps.keys.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes an app's consumer key and removes all API products associated with the app. After the consumer key is deleted, it cannot be used to access any APIs.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1AppGroupAppKey`

### `apigee.organizations.appgroups.apps.keys.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets details for a consumer key for a AppGroup app, including the key and secret value, associated API products, and other information.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1AppGroupAppKey`

### `apigee.organizations.appgroups.apps.keys.updateAppGroupAppKey`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}`
- Adds an API product to an AppGroupAppKey, enabling the app that holds the key to access the API resources bundled in the API product. In addition, you can add attributes and scopes to the AppGroupAppKey. This API replaces the existing attributes with those specified in the request. Include or exclude any existing attributes that you want to retain or delete, respectively. You can use the same key to access all API products associated with the app.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1UpdateAppGroupAppKeyRequest`; Response: `GoogleCloudApigeeV1AppGroupAppKey`

### `apigee.organizations.appgroups.apps.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/apps`
- Lists all apps created by an AppGroup in an Apigee organization. Optionally, you can request an expanded view of the AppGroup apps. Lists all AppGroupApps in an AppGroup. A maximum of 1000 AppGroup apps are returned in the response if PageSize is not specified, or if the PageSize is greater than 1000.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListAppGroupAppsResponse`

### `apigee.organizations.appgroups.apps.update`

- Versions: v1
- `PUT https://apigee.googleapis.com/v1/{+name}`
- Updates the details for an AppGroup app. In addition, you can add an API product to an AppGroup app and automatically generate an API key for the app to use when calling APIs in the API product. If you want to use an existing API key for the API product, add the API product to the API key using the UpdateAppGroupAppKey API. Using this API, you cannot update the app name, as it is the primary key used to identify the app and cannot be changed. This API replaces the existing attributes with those specified in the request. Include or exclude any existing attributes that you want to retain or delete, respectively. \*\*Note:\*\* We recommend that you avoid making concurrent update requests for the same resource. Near-simultaneous writes to the same entity can result in conflicts and unexpected behavior. Ensure operations are sequential when modifying a single resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1AppGroupApp`; Response: `GoogleCloudApigeeV1AppGroupApp`

### `apigee.organizations.appgroups.balance.adjust`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}:adjust`
- Adjust the prepaid balance for the AppGroup. This API will be used in scenarios where the AppGroup has been under-charged or over-charged.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1AdjustAppGroupBalanceRequest`; Response: `GoogleCloudApigeeV1AppGroupBalance`

### `apigee.organizations.appgroups.balance.credit`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}:credit`
- Credits the account balance for the AppGroup.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1CreditAppGroupBalanceRequest`; Response: `GoogleCloudApigeeV1AppGroupBalance`

### `apigee.organizations.appgroups.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/appgroups`
- Creates an AppGroup. Once created, user can register apps under the AppGroup to obtain secret key and password. At creation time, the AppGroup's state is set as `active`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1AppGroup`; Response: `GoogleCloudApigeeV1AppGroup`

### `apigee.organizations.appgroups.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes an AppGroup. All app and API keys associations with the AppGroup are also removed. \*\*Warning\*\*: This API will permanently delete the AppGroup and related artifacts. \*\*Note\*\*: The delete operation is asynchronous. The AppGroup is deleted immediately, but its associated resources, such as apps and API keys, may take anywhere from a few seconds to a few minutes to be deleted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1AppGroup`

### `apigee.organizations.appgroups.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Returns the AppGroup details for the provided AppGroup name in the request URI.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1AppGroup`

### `apigee.organizations.appgroups.getBalance`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets the account balance for the AppGroup.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1AppGroupBalance`

### `apigee.organizations.appgroups.getMonetizationConfig`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets the monetization configuration for the AppGroup.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1AppGroupMonetizationConfig`

### `apigee.organizations.appgroups.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/appgroups`
- Lists all AppGroups in an organization. A maximum of 1000 AppGroups are returned in the response if PageSize is not specified, or if the PageSize is greater than 1000.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListAppGroupsResponse`

### `apigee.organizations.appgroups.subscriptions.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/subscriptions`
- Creates a subscription to an API product.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1AppGroupSubscription`; Response: `GoogleCloudApigeeV1AppGroupSubscription`

### `apigee.organizations.appgroups.subscriptions.expire`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}:expire`
- Expires an API product subscription immediately.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1ExpireAppGroupSubscriptionRequest`; Response: `GoogleCloudApigeeV1AppGroupSubscription`

### `apigee.organizations.appgroups.subscriptions.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Get an api product subscription for an appgroup.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1AppGroupSubscription`

### `apigee.organizations.appgroups.subscriptions.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/subscriptions`
- List all api product subscriptions for an appgroup.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListAppGroupSubscriptionsResponse`

### `apigee.organizations.appgroups.update`

- Versions: v1
- `PUT https://apigee.googleapis.com/v1/{+name}`
- Updates an AppGroup. This API replaces the existing AppGroup details with those specified in the request. Include or exclude any existing details that you want to retain or delete, respectively. Note that the state of the AppGroup should be updated using `action`, and not via AppGroup. \*\*Note:\*\* We recommend that you avoid making concurrent update requests for the same resource. Near-simultaneous writes to the same entity can result in conflicts and unexpected behavior. Ensure operations are sequential when modifying a single resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1AppGroup`; Response: `GoogleCloudApigeeV1AppGroup`

### `apigee.organizations.appgroups.updateMonetizationConfig`

- Versions: v1
- `PUT https://apigee.googleapis.com/v1/{+name}`
- Updates the monetization configuration for the AppGroup. \*\*Note:\*\* We recommend that you avoid making concurrent update requests for the same resource. Near-simultaneous writes to the same entity can result in conflicts and unexpected behavior. Ensure operations are sequential when modifying a single resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1AppGroupMonetizationConfig`; Response: `GoogleCloudApigeeV1AppGroupMonetizationConfig`

### `apigee.organizations.apps.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets the app profile for the specified app ID.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1App`

### `apigee.organizations.apps.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/apps`
- Lists IDs of apps within an organization that have the specified app status (approved or revoked) or are of the specified app type (developer or company).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListAppsResponse`

### `apigee.organizations.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/organizations`
- Creates an Apigee organization. See Create an Apigee organization (https://cloud.google.com/apigee/docs/api-platform/get-started/create-org).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1Organization`; Response: `GoogleLongrunningOperation`

### `apigee.organizations.datacollectors.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/datacollectors`
- Creates a new data collector.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1DataCollector`; Response: `GoogleCloudApigeeV1DataCollector`

### `apigee.organizations.datacollectors.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes a data collector.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `apigee.organizations.datacollectors.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets a data collector.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1DataCollector`

### `apigee.organizations.datacollectors.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/datacollectors`
- Lists all data collectors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListDataCollectorsResponse`

### `apigee.organizations.datacollectors.patch`

- Versions: v1
- `PATCH https://apigee.googleapis.com/v1/{+name}`
- Updates a data collector.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1DataCollector`; Response: `GoogleCloudApigeeV1DataCollector`

### `apigee.organizations.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Delete an Apigee organization. For organizations with BillingType EVALUATION, an immediate deletion is performed. For paid organizations (Subscription or Pay-as-you-go), a soft-deletion is performed by default. The organization can be restored within the soft-deletion period, which is specified using the `retention` field in the request or by filing a support ticket with Apigee. During the data retention period specified in the request, the Apigee organization cannot be recreated in the same Google Cloud project. \*\*IMPORTANT: The default data retention setting for this operation is 7 days. To permanently delete the organization in 24 hours, set the retention parameter to `MINIMUM`.\*\*
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `apigee.organizations.deployments.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/deployments`
- Lists all deployments of API proxies or shared flows.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListDeploymentsResponse`

### `apigee.organizations.developers.apps.attributes`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}/attributes`
- Updates attributes for a developer app. This API replaces the current attributes with those specified in the request.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1Attributes`; Response: `GoogleCloudApigeeV1Attributes`

### `apigee.organizations.developers.apps.attributes.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes a developer app attribute.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Attribute`

### `apigee.organizations.developers.apps.attributes.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Returns a developer app attribute.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Attribute`

### `apigee.organizations.developers.apps.attributes.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/attributes`
- Returns a list of all developer app attributes.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Attributes`

### `apigee.organizations.developers.apps.attributes.updateDeveloperAppAttribute`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}`
- Updates a developer app attribute. \*\*Note\*\*: OAuth access tokens and Key Management Service (KMS) entities (apps, developers, and API products) are cached for 180 seconds (current default). Any custom attributes associated with these entities are cached for at least 180 seconds after the entity is accessed at runtime. Therefore, an `ExpiresIn` element on the OAuthV2 policy won't be able to expire an access token in less than 180 seconds.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1Attribute`; Response: `GoogleCloudApigeeV1Attribute`

### `apigee.organizations.developers.apps.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/apps`
- Creates an app associated with a developer. This API associates the developer app with the specified API product and auto-generates an API key for the app to use in calls to API proxies inside that API product. The `name` is the unique ID of the app that you can use in API calls. The `DisplayName` (set as an attribute) appears in the UI. If you don't set the `DisplayName` attribute, the `name` appears in the UI.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1DeveloperApp`; Response: `GoogleCloudApigeeV1DeveloperApp`

### `apigee.organizations.developers.apps.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes a developer app. \*\*Note\*\*: The delete operation is asynchronous. The developer app is deleted immediately, but its associated resources, such as app keys or access tokens, may take anywhere from a few seconds to a few minutes to be deleted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1DeveloperApp`

### `apigee.organizations.developers.apps.generateKeyPairOrUpdateDeveloperAppStatus`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}`
- Manages access to a developer app by enabling you to: \* Approve or revoke a developer app \* Generate a new consumer key and secret for a developer app To approve or revoke a developer app, set the `action` query parameter to `approve` or `revoke`, respectively, and the `Content-Type` header to `application/octet-stream`. If a developer app is revoked, none of its API keys are valid for API calls even though the keys are still approved. If successful, the API call returns the following HTTP status code: `204 No Content` To generate a new consumer key and secret for a developer app, pass the new key/secret details. Rather than replace an existing key, this API generates a new key. In this case, multiple key pairs may be associated with a single developer app. Each key pair has an independent status (`approve` or `revoke`) and expiration time. Any approved, non-expired key can be used in an API call. For example, if you're using API key rotation, you can generate new keys with expiration times that overlap keys that are going to expire. You might also generate a new consumer key/secret if the security of the original key/secret is compromised. The `keyExpiresIn` property defines the expiration time for the API key in milliseconds. If you don't set this property or set it to `-1`, the API key never expires. \*\*Notes\*\*: \* When generating a new key/secret, this API replaces the existing attributes, notes, and callback URLs with those specified in the request. Include or exclude any existing information that you want to retain or delete, respectively. \* To migrate existing consumer keys and secrets to hybrid from another system, see the CreateDeveloperAppKey API.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1DeveloperApp`; Response: `GoogleCloudApigeeV1DeveloperApp`

### `apigee.organizations.developers.apps.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Returns the details for a developer app.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1DeveloperApp`

### `apigee.organizations.developers.apps.keys.apiproducts.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Removes an API product from an app's consumer key. After the API product is removed, the app cannot access the API resources defined in that API product. \*\*Note\*\*: The consumer key is not removed, only its association with the API product.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1DeveloperAppKey`

### `apigee.organizations.developers.apps.keys.apiproducts.updateDeveloperAppKeyApiProduct`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}`
- Approves or revokes the consumer key for an API product. After a consumer key is approved, the app can use it to access APIs. A consumer key that is revoked or pending cannot be used to access an API. Any access tokens associated with a revoked consumer key will remain active. However, Apigee checks the status of the consumer key and if set to `revoked` will not allow access to the API.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `apigee.organizations.developers.apps.keys.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/keys`
- Creates a custom consumer key and secret for a developer app. This is particularly useful if you want to migrate existing consumer keys and secrets to Apigee from another system. Consumer keys and secrets can contain letters, numbers, underscores, and hyphens. No other special characters are allowed. To avoid service disruptions, a consumer key and secret should not exceed 2 KBs each. \*\*Note\*\*: When creating the consumer key and secret, an association to API products will not be made. Therefore, you should not specify the associated API products in your request. Instead, use the UpdateDeveloperAppKey API to make the association after the consumer key and secret are created. If a consumer key and secret already exist, you can keep them or delete them using the DeleteDeveloperAppKey API. \*\*Note\*\*: All keys start out with status=approved, even if status=revoked is passed when the key is created. To revoke a key, use the UpdateDeveloperAppKey API.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1DeveloperAppKey`; Response: `GoogleCloudApigeeV1DeveloperAppKey`

### `apigee.organizations.developers.apps.keys.create.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/keys/create`
- Creates a custom consumer key and secret for a developer app. This is particularly useful if you want to migrate existing consumer keys and secrets to Apigee from another system. Consumer keys and secrets can contain letters, numbers, underscores, and hyphens. No other special characters are allowed. To avoid service disruptions, a consumer key and secret should not exceed 2 KBs each. \*\*Note\*\*: When creating the consumer key and secret, an association to API products will not be made. Therefore, you should not specify the associated API products in your request. Instead, use the UpdateDeveloperAppKey API to make the association after the consumer key and secret are created. If a consumer key and secret already exist, you can keep them or delete them using the DeleteDeveloperAppKey API. \*\*Note\*\*: All keys start out with status=approved, even if status=revoked is passed when the key is created. To revoke a key, use the UpdateDeveloperAppKey API.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1DeveloperAppKey`; Response: `GoogleCloudApigeeV1DeveloperAppKey`

### `apigee.organizations.developers.apps.keys.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes an app's consumer key and removes all API products associated with the app. After the consumer key is deleted, it cannot be used to access any APIs. \*\*Note\*\*: After you delete a consumer key, you may want to: 1. Create a new consumer key and secret for the developer app using the CreateDeveloperAppKey API, and subsequently add an API product to the key using the UpdateDeveloperAppKey API. 2. Delete the developer app, if it is no longer required.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1DeveloperAppKey`

### `apigee.organizations.developers.apps.keys.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets details for a consumer key for a developer app, including the key and secret value, associated API products, and other information.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1DeveloperAppKey`

### `apigee.organizations.developers.apps.keys.replaceDeveloperAppKey`

- Versions: v1
- `PUT https://apigee.googleapis.com/v1/{+name}`
- Updates the scope of an app. This API replaces the existing scopes with those specified in the request. Include or exclude any existing scopes that you want to retain or delete, respectively. The specified scopes must already be defined for the API products associated with the app. This API sets the `scopes` element under the `apiProducts` element in the attributes of the app.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1DeveloperAppKey`; Response: `GoogleCloudApigeeV1DeveloperAppKey`

### `apigee.organizations.developers.apps.keys.updateDeveloperAppKey`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}`
- Adds an API product to a developer app key, enabling the app that holds the key to access the API resources bundled in the API product. In addition, you can add attributes and scopes associated with the API product to the developer app key. The status of the key can be updated via "action" Query Parameter. None of the other fields can be updated via this API. This API replaces the existing attributes with those specified in the request. Include or exclude any existing attributes that you want to retain or delete, respectively. None of the other fields can be updated. You can use the same key to access all API products associated with the app.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1DeveloperAppKey`; Response: `GoogleCloudApigeeV1DeveloperAppKey`

### `apigee.organizations.developers.apps.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/apps`
- Lists all apps created by a developer in an Apigee organization. Optionally, you can request an expanded view of the developer apps. A maximum of 100 developer apps are returned per API call. You can paginate the list of deveoper apps returned using the `startKey` and `count` query parameters.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListDeveloperAppsResponse`

### `apigee.organizations.developers.apps.update`

- Versions: v1
- `PUT https://apigee.googleapis.com/v1/{+name}`
- Updates the details for a developer app. In addition, you can add an API product to a developer app and automatically generate an API key for the app to use when calling APIs in the API product. If you want to use an existing API key for the API product, add the API product to the API key using the UpdateDeveloperAppKey API. Using this API, you cannot update the following: \* App name as it is the primary key used to identify the app and cannot be changed. \* Scopes associated with the app. Instead, use the ReplaceDeveloperAppKey API. This API replaces the existing attributes with those specified in the request. Include or exclude any existing attributes that you want to retain or delete, respectively. \*\*Note:\*\* We recommend that you avoid making concurrent update requests for the same resource. Near-simultaneous writes to the same entity can result in conflicts and unexpected behavior. Ensure operations are sequential when modifying a single resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1DeveloperApp`; Response: `GoogleCloudApigeeV1DeveloperApp`

### `apigee.organizations.developers.attributes`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/attributes`
- Updates developer attributes. This API replaces the existing attributes with those specified in the request. Add new attributes, and include or exclude any existing attributes that you want to retain or remove, respectively. The custom attribute limit is 18. \*\*Note\*\*: OAuth access tokens and Key Management Service (KMS) entities (apps, developers, and API products) are cached for 180 seconds (default). Any custom attributes associated with these entities are cached for at least 180 seconds after the entity is accessed at runtime. Therefore, an `ExpiresIn` element on the OAuthV2 policy won't be able to expire an access token in less than 180 seconds.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1Attributes`; Response: `GoogleCloudApigeeV1Attributes`

### `apigee.organizations.developers.attributes.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes a developer attribute.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Attribute`

### `apigee.organizations.developers.attributes.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Returns the value of the specified developer attribute.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Attribute`

### `apigee.organizations.developers.attributes.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/attributes`
- Returns a list of all developer attributes.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Attributes`

### `apigee.organizations.developers.attributes.updateDeveloperAttribute`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}`
- Updates a developer attribute. \*\*Note\*\*: OAuth access tokens and Key Management Service (KMS) entities (apps, developers, and API products) are cached for 180 seconds (default). Any custom attributes associated with these entities are cached for at least 180 seconds after the entity is accessed at runtime. Therefore, an `ExpiresIn` element on the OAuthV2 policy won't be able to expire an access token in less than 180 seconds.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1Attribute`; Response: `GoogleCloudApigeeV1Attribute`

### `apigee.organizations.developers.balance.adjust`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}:adjust`
- Adjust the prepaid balance for the developer. This API will be used in scenarios where the developer has been under-charged or over-charged.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1AdjustDeveloperBalanceRequest`; Response: `GoogleCloudApigeeV1DeveloperBalance`

### `apigee.organizations.developers.balance.credit`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}:credit`
- Credits the account balance for the developer.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1CreditDeveloperBalanceRequest`; Response: `GoogleCloudApigeeV1DeveloperBalance`

### `apigee.organizations.developers.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/developers`
- Creates a developer. Once created, the developer can register an app and obtain an API key. At creation time, a developer is set as `active`. To change the developer status, use the SetDeveloperStatus API.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1Developer`; Response: `GoogleCloudApigeeV1Developer`

### `apigee.organizations.developers.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes a developer. All apps and API keys associated with the developer are also removed. \*\*Warning\*\*: This API will permanently delete the developer and related artifacts. To avoid permanently deleting developers and their artifacts, set the developer status to `inactive` using the SetDeveloperStatus API. \*\*Note\*\*: The delete operation is asynchronous. The developer is deleted immediately, but its associated resources, such as apps and API keys, may take anywhere from a few seconds to a few minutes to be deleted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Developer`

### `apigee.organizations.developers.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Returns the developer details, including the developer's name, email address, apps, and other information. \*\*Note\*\*: The response includes only the first 100 developer apps.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1Developer`

### `apigee.organizations.developers.getBalance`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets the account balance for the developer.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1DeveloperBalance`

### `apigee.organizations.developers.getMonetizationConfig`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets the monetization configuration for the developer.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1DeveloperMonetizationConfig`

### `apigee.organizations.developers.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/developers`
- Lists all developers in an organization by email address. By default, the response does not include company developers. Set the `includeCompany` query parameter to `true` to include company developers. \*\*Note\*\*: A maximum of 1000 developers are returned in the response. You paginate the list of developers returned using the `startKey` and `count` query parameters.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListOfDevelopersResponse`

### `apigee.organizations.developers.setDeveloperStatus`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}`
- Sets the status of a developer. A developer is `active` by default. If you set a developer's status to `inactive`, the API keys assigned to the developer apps are no longer valid even though the API keys are set to `approved`. Inactive developers can still sign in to the developer portal and create apps; however, any new API keys generated during app creation won't work. To set the status of a developer, set the `action` query parameter to `active` or `inactive`, and the `Content-Type` header to `application/octet-stream`. If successful, the API call returns the following HTTP status code: `204 No Content`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleProtobufEmpty`

### `apigee.organizations.developers.subscriptions.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/subscriptions`
- Creates a subscription to an API product.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1DeveloperSubscription`; Response: `GoogleCloudApigeeV1DeveloperSubscription`

### `apigee.organizations.developers.subscriptions.expire`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+name}:expire`
- Expires an API product subscription immediately.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1ExpireDeveloperSubscriptionRequest`; Response: `GoogleCloudApigeeV1DeveloperSubscription`

### `apigee.organizations.developers.subscriptions.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Gets details for an API product subscription.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1DeveloperSubscription`

### `apigee.organizations.developers.subscriptions.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/subscriptions`
- Lists all API product subscriptions for a developer.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListDeveloperSubscriptionsResponse`

### `apigee.organizations.developers.update`

- Versions: v1
- `PUT https://apigee.googleapis.com/v1/{+name}`
- Updates a developer. This API replaces the existing developer details with those specified in the request. Include or exclude any existing details that you want to retain or delete, respectively. The custom attribute limit is 18. \*\*Note\*\*: OAuth access tokens and Key Management Service (KMS) entities (apps, developers, and API products) are cached for 180 seconds (current default). Any custom attributes associated with these entities are cached for at least 180 seconds after the entity is accessed at runtime. Therefore, an `ExpiresIn` element on the OAuthV2 policy won't be able to expire an access token in less than 180 seconds. \*\*Note:\*\* We recommend that you avoid making concurrent update requests for the same resource. Near-simultaneous writes to the same entity can result in conflicts and unexpected behavior. Ensure operations are sequential when modifying a single resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1Developer`; Response: `GoogleCloudApigeeV1Developer`

### `apigee.organizations.developers.updateMonetizationConfig`

- Versions: v1
- `PUT https://apigee.googleapis.com/v1/{+name}`
- Updates the monetization configuration for the developer.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1DeveloperMonetizationConfig`; Response: `GoogleCloudApigeeV1DeveloperMonetizationConfig`

### `apigee.organizations.dnsZones.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/dnsZones`
- Creates a new DNS zone.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1DnsZone`; Response: `GoogleLongrunningOperation`

### `apigee.organizations.dnsZones.delete`

- Versions: v1
- `DELETE https://apigee.googleapis.com/v1/{+name}`
- Deletes a previously created DNS zone.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleLongrunningOperation`

### `apigee.organizations.dnsZones.get`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+name}`
- Fetches the representation of an existing DNS zone.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1DnsZone`

### `apigee.organizations.dnsZones.list`

- Versions: v1
- `GET https://apigee.googleapis.com/v1/{+parent}/dnsZones`
- Enumerates DNS zones that have been created but not yet deleted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudApigeeV1ListDnsZonesResponse`

### `apigee.organizations.endpointAttachments.create`

- Versions: v1
- `POST https://apigee.googleapis.com/v1/{+parent}/endpointAttachments`
- Creates an endpoint attachment. \*\*Note:\*\* Not supported for Apigee hybrid.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GoogleCloudApigeeV1EndpointAttachment`; Response: `GoogleLongrunningOperation`

### Example request

Generated from the Discovery entry of `apigee.hybrid.issuers.list` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/hybrid/issuers HTTP/1.1
Host: apigee.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `apigee.hybrid.issuers.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Must be of the form `hybrid/issuers`. |

### `apigee.organizations.analytics.datastores.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent organization name. Must be of the form `organizations/{org}`. |

### `apigee.organizations.analytics.datastores.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the Datastore to be deleted. Must be. Format for this method (from its `flatPath`): `organizations/{organizationsId}/analytics/datastores/{datastoresId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `apigee.organizations.analytics.datastores.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name of the Datastore to be get. Must be. Format for this method (from its `flatPath`): `organizations/{organizationsId}/analytics/datastores/{datastoresId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `apigee.organizations.analytics.datastores.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent organization name. Must be of the form `organizations/{org}`. |
| `targetType` | query | string | no | Optional. TargetType is used to fetch all Datastores that match the type |

### `apigee.organizations.analytics.datastores.test` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent organization name Must be of the form `organizations/{org}` |

### `apigee.organizations.analytics.datastores.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of datastore to be updated. Must be. Format for this method (from its `flatPath`): `organizations/{organizationsId}/analytics/datastores/{datastoresId}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.) |

### `apigee.organizations.apimServiceExtensions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the organization in which the service extension will be created. Use the following structure in your request: `organizations/{org}` |
| `apimServiceExtensionId` | query | string | no | Optional. ID used to uniquely identify of the service extension. It must conform with RFC-1034, is restricted to lower-cased letters, numbers and hyphens, and can have a maximum length of 63 characters. Additionally, the first character must be a letter and the last a letter or a number. |

### `apigee.organizations.apimServiceExtensions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the service extension. Use the following structure in your request: `organizations/{org}/apimServiceExtensions/{extension_id}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/apimServiceExtensions/{apimServiceExtensionsId}`. |

### `apigee.organizations.apimServiceExtensions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the service extension. Use the following structure in your request: `organizations/{org}/apimServiceExtensions/{extension_id}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/apimServiceExtensions/{apimServiceExtensionsId}`. |

### `apigee.organizations.apimServiceExtensions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the organization for which to list the service extension. Use the following structure in your request: `organizations/{org}/apimServiceExtensions` |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of items to return. If unspecified, at most 25 service extension will be returned. |
| `pageToken` | query | string | no | Optional. Page token, returned from a previous `ListApimServiceExtensions` call, that you can use to retrieve the next page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApigeeV1ListApimServiceExtensionsResponse`); pass its value as `pageToken`. |

### `apigee.organizations.apimServiceExtensions.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. unique name of the APIM service extension. The name must conform with RFC-1034, is restricted to lower-cased letters, numbers and hyphens, and can have a maximum length of 63 characters. Additionally, the first character must be a letter and the last a letter or a number. Format for this method (from its `flatPath`): `organizations/{organizationsId}/apimServiceExtensions/{apimServiceExtensionsId}`. |
| `allowMissing` | query | boolean | no | Optional. If set to true, and the service extension is not found, a new service extension will be created. In this situation, `update_mask` is ignored. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. The list of fields to update. |

### `apigee.organizations.apiproducts.attributes` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the API product. Use the following structure in your request: `organizations/{org}/apiproducts/{apiproduct}` If the API Product resource has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/apiproducts/{apiproductsId}`. |

### `apigee.organizations.apiproducts.attributes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the API product attribute. Use the following structure in your request: `organizations/{org}/apiproducts/{apiproduct}/attributes/{attribute}` If the API Product resource has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/apiproducts/{apiproductsId}/attributes/{attributesId}`. |

### `apigee.organizations.apiproducts.attributes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the API product attribute. Use the following structure in your request: `organizations/{org}/apiproducts/{apiproduct}/attributes/{attribute}` If the API Product resource has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/apiproducts/{apiproductsId}/attributes/{attributesId}`. |

### `apigee.organizations.apiproducts.attributes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the API product. Use the following structure in your request: `organizations/{org}/apiproducts/{apiproduct}` If the API Product resource has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/apiproducts/{apiproductsId}`. |

### `apigee.organizations.apiproducts.attributes.updateApiProductAttribute` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the API product. Use the following structure in your request: `organizations/{org}/apiproducts/{apiproduct}` If the API Product resource has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/apiproducts/{apiproductsId}/attributes/{attributesId}`. |

### `apigee.organizations.apiproducts.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the organization in which the API product will be created. Use the following structure in your request: `organizations/{org}` If the resource has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). |

### `apigee.organizations.apiproducts.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the API product. Use the following structure in your request: `organizations/{org}/apiproducts/{apiproduct}` If the resource has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/apiproducts/{apiproductsId}`. |

### `apigee.organizations.apiproducts.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the API product. Use the following structure in your request: `organizations/{org}/apiproducts/{apiproduct}` If the resource has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/apiproducts/{apiproductsId}`. |

### `apigee.organizations.apiproducts.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the organization. Use the following structure in your request: `organizations/{org}` If the resource has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). |
| `attributename` | query | string | no | Name of the attribute used to filter the search. |
| `attributevalue` | query | string | no | Value of the attribute used to filter the search. |
| `count` | query | string (int64) | no | Enter the number of API products you want returned in the API call. The limit is 1000. |
| `expand` | query | boolean | no | Flag that specifies whether to expand the results. Set to `true` to get expanded details about each API. |
| `space` | query | string | no | Optional. The Space to list API products for. When none provided, all the spaces the user has list access, will be used implicitly, and the same following rules will apply. Can be used in conjunction with start_key, expand and count for paginated response. Composite queries with attributename and attributevalue are not supported yet. |
| `startKey` | query | string | no | Gets a list of API products starting with a specific API product in the list. For example, if you're returning 50 API products at a time (using the `count` query parameter), you can view products 50-99 by entering the name of the 50th API product in the first API (without using `startKey`). Product name is case sensitive. |

### `apigee.organizations.apiproducts.move` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. API product to move in the following format: `organizations/{org}/apiproducts/{apiproduct}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/apiproducts/{apiproductsId}`. |

### `apigee.organizations.apiproducts.rateplans.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the API product that is associated with the rate plan. Use the following structure in your request: `organizations/{org}/apiproducts/{apiproduct}` If the API Product resource has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). |

### `apigee.organizations.apiproducts.rateplans.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. ID of the rate plan. Use the following structure in your request: `organizations/{org}/apiproducts/{apiproduct}/rateplans/{rateplan}` If the API Product resource has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/apiproducts/{apiproductsId}/rateplans/{rateplansId}`. |

### `apigee.organizations.apiproducts.rateplans.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the rate plan. Use the following structure in your request: `organizations/{org}/apiproducts/{apiproduct}/rateplans/{rateplan}` If the API Product resource has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/apiproducts/{apiproductsId}/rateplans/{rateplansId}`. |

### `apigee.organizations.apiproducts.rateplans.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the API product. Use the following structure in your request: `organizations/{org}/apiproducts/{apiproduct}` Use `organizations/{org}/apiproducts/-` to return rate plans for all API products within the organization. If the API Product resource has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). |
| `count` | query | integer (int32) | no | Number of rate plans to return in the API call. Use with the `startKey` parameter to provide more targeted filtering. The maximum limit is 1000. Defaults to 100. |
| `expand` | query | boolean | no | Flag that specifies whether to expand the results. Set to `true` to get expanded details about each API. Defaults to `false`. |
| `orderBy` | query | string | no | Name of the attribute used for sorting. Valid values include: \* `name`: Name of the rate plan. \* `state`: State of the rate plan (`DRAFT`, `PUBLISHED`). \* `startTime`: Time when the rate plan becomes active. \* `endTime`: Time when the rate plan expires. \*\*Note\*\*: Not supported by Apigee at this time. |
| `startKey` | query | string | no | Name of the rate plan from which to start displaying the list of rate plans. If omitted, the list starts from the first item. For example, to view the rate plans from 51-150, set the value of `startKey` to the name of the 51st rate plan and set the value of `count` to 100. |
| `state` | query | string enum | no | State of the rate plans (`DRAFT`, `PUBLISHED`) that you want to display. Values: `STATE_UNSPECIFIED`, `DRAFT`, `PUBLISHED`. |

### `apigee.organizations.apiproducts.rateplans.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the rate plan. Use the following structure in your request: `organizations/{org}/apiproducts/{apiproduct}/rateplans/{rateplan}` If the API Product resource has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/apiproducts/{apiproductsId}/rateplans/{rateplansId}`. |

### `apigee.organizations.apiproducts.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the API product. Use the following structure in your request: `organizations/{org}/apiproducts/{apiproduct}` If the resource has the `space` attribute set, IAM permissions are checked against the Space resource path.To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/apiproducts/{apiproductsId}`. |

### `apigee.organizations.apis.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the organization in the following format: `organizations/{org}` If the API Proxy resource has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). |
| `action` | query | string | no | Action to perform when importing an API proxy configuration bundle. Set this parameter to one of the following values: \* `import` to import the API proxy configuration bundle. \* `validate` to validate the API proxy configuration bundle without importing it. |
| `name` | query | string | no | Name of the API proxy. Restrict the characters used to: A-Za-z0-9.\_- |
| `space` | query | string | no | Optional. The ID of the space associated with this proxy. Any IAM policies applied to the space will affect access to this proxy. Note that this field is only respected when creating a new proxy. It has no effect when creating a new revision for an existing proxy. |
| `validate` | query | boolean | no | Ignored. All uploads are validated regardless of the value of this field. Maintained for compatibility with Apigee Edge API. |

### `apigee.organizations.apis.debugsessions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the API Proxy for which to list debug sessions. Must be of the form: `organizations/{organization}/apis/{api}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/apis/{apisId}`. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of debug sessions to return. The page size defaults to 25. |
| `pageToken` | query | string | no | Optional. Page token, returned from a previous ListApiDebugSessions call, that you can use to retrieve the next page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApigeeV1ListApiDebugSessionsResponse`); pass its value as `pageToken`. |

### `apigee.organizations.apis.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the API proxy in the following format: `organizations/{org}/apis/{api}` If the API Proxy resource has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/apis/{apisId}`. |

### `apigee.organizations.apis.deployments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the API proxy for which to return deployment information in the following format: `organizations/{org}/apis/{api}` If the API proxy resource has the `space` attribute set, IAM permissions are checked differently . To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/apis/{apisId}`. |

### `apigee.organizations.apis.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the API proxy in the following format: `organizations/{org}/apis/{api}` If the API Proxy resource has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/apis/{apisId}`. |

### `apigee.organizations.apis.keyvaluemaps.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the environment in which to create the key value map. Use the following structure in your request: `organizations/{org}/apis/{api}` If the API Proxy resource has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/apis/{apisId}`. |

### `apigee.organizations.apis.keyvaluemaps.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the key value map. Use the following structure in your request: `organizations/{org}/apis/{api}/keyvaluemaps/{keyvaluemap}` If the API Proxy resource has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/apis/{apisId}/keyvaluemaps/{keyvaluemapsId}`. |

### `apigee.organizations.apis.keyvaluemaps.entries.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Scope as indicated by the URI in which to create the key value map entry. Use \*\*one\*\* of the following structures in your request: \* `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}`. \* `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}` \* `organizations/{organization}/keyvaluemaps/{keyvaluemap}`. If the KeyValueMap is under an API Proxy resource that has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/apis/{apisId}/keyvaluemaps/{keyvaluemapsId}`. In the text, `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}` (route of `apigee.organizations.environments.keyvaluemaps.entries.create`), `organizations/{organization}/keyvaluemaps/{keyvaluemap}` (route of `apigee.organizations.keyvaluemaps.entries.create`) name other routes, not this method (see Notes). |

### `apigee.organizations.apis.keyvaluemaps.entries.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Scope as indicated by the URI in which to delete the key value map entry. Use \*\*one\*\* of the following structures in your request: \* `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}/entries/{entry}`. \* `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}/entries/{entry}` \* `organizations/{organization}/keyvaluemaps/{keyvaluemap}/entries/{entry}`. If the KeyValueMap is under an API Proxy resource that has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/apis/{apisId}/keyvaluemaps/{keyvaluemapsId}/entries/{entriesId}`. In the text, `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}/entries/{entry}` (route of `apigee.organizations.environments.keyvaluemaps.entries.delete`), `organizations/{organization}/keyvaluemaps/{keyvaluemap}/entries/{entry}` (route of `apigee.organizations.keyvaluemaps.entries.delete`) name other routes, not this method (see Notes). |

### `apigee.organizations.apis.keyvaluemaps.entries.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Scope as indicated by the URI in which to fetch the key value map entry/value. Use \*\*one\*\* of the following structures in your request: \* `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}/entries/{entry}`. \* `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}/entries/{entry}` \* `organizations/{organization}/keyvaluemaps/{keyvaluemap}/entries/{entry}`. If the KeyValueMap is under an API Proxy resource that has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/apis/{apisId}/keyvaluemaps/{keyvaluemapsId}/entries/{entriesId}`. In the text, `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}/entries/{entry}` (route of `apigee.organizations.environments.keyvaluemaps.entries.get`), `organizations/{organization}/keyvaluemaps/{keyvaluemap}/entries/{entry}` (route of `apigee.organizations.keyvaluemaps.entries.get`) name other routes, not this method (see Notes). |

### `apigee.organizations.apis.keyvaluemaps.entries.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Scope as indicated by the URI in which to list key value maps. Use \*\*one\*\* of the following structures in your request: \* `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}`. \* `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}` \* `organizations/{organization}/keyvaluemaps/{keyvaluemap}`. If the KeyValueMap is under an API Proxy resource that has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/apis/{apisId}/keyvaluemaps/{keyvaluemapsId}`. In the text, `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}` (route of `apigee.organizations.environments.keyvaluemaps.entries.list`), `organizations/{organization}/keyvaluemaps/{keyvaluemap}` (route of `apigee.organizations.keyvaluemaps.entries.list`) name other routes, not this method (see Notes). |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of key value entries to return. If unspecified, at most 100 entries will be returned. |
| `pageToken` | query | string | no | Optional. Page token. If provides, must be a valid key value entry returned from a previous call that can be used to retrieve the next page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApigeeV1ListKeyValueEntriesResponse`); pass its value as `pageToken`. |

### `apigee.organizations.apis.keyvaluemaps.entries.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Scope as indicated by the URI in which to create the key value map entry. Use \*\*one\*\* of the following structures in your request: \* `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}`. \* `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}` \* `organizations/{organization}/keyvaluemaps/{keyvaluemap}`. If the KeyValueMap is under an API Proxy resource that has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/apis/{apisId}/keyvaluemaps/{keyvaluemapsId}/entries/{entriesId}`. In the text, `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}` (route of `apigee.organizations.environments.keyvaluemaps.update`) names another route, not this method (see Notes). |

### `apigee.organizations.apis.keyvaluemaps.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Scope as indicated by the URI in which to fetch the key value map. Use \*\*one\*\* of the following structures in your request: \* `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}`. \* `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}` \* `organizations/{organization}/keyvaluemaps/{keyvaluemap}`. If the KeyValueMap is under an API Proxy resource that has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/apis/{apisId}/keyvaluemaps/{keyvaluemapsId}`. In the text, `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}` (route of `apigee.organizations.environments.keyvaluemaps.get`), `organizations/{organization}/keyvaluemaps/{keyvaluemap}` (route of `apigee.organizations.keyvaluemaps.get`) name other routes, not this method (see Notes). |

### `apigee.organizations.apis.keyvaluemaps.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Scope as indicated by the URI in which to fetch the key value map. Use \*\*one\*\* of the following structures in your request: \* `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}`. \* `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}` \* `organizations/{organization}/keyvaluemaps/{keyvaluemap}`. If the KeyValueMap is under an API Proxy resource that has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/apis/{apisId}/keyvaluemaps/{keyvaluemapsId}`. In the text, `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}` (route of `apigee.organizations.environments.keyvaluemaps.update`), `organizations/{organization}/keyvaluemaps/{keyvaluemap}` (route of `apigee.organizations.keyvaluemaps.update`) name other routes, not this method (see Notes). |

### `apigee.organizations.apis.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the organization in the following format: `organizations/{org}` If the resource has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). |
| `includeMetaData` | query | boolean | no | Flag that specifies whether to include API proxy metadata in the response. |
| `includeRevisions` | query | boolean | no | Flag that specifies whether to include a list of revisions in the response. |
| `space` | query | string | no | Optional. The space ID to filter the list of proxies (optional). If unspecified, all proxies in the organization will be listed. |

### `apigee.organizations.apis.move` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. API proxy to move in the following format: `organizations/{org}/apis/{api}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/apis/{apisId}`. |

### `apigee.organizations.apis.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. API proxy to update in the following format: `organizations/{org}/apis/{api}` If the resource has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/apis/{apisId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The list of fields to update. |

### `apigee.organizations.apis.revisions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. API proxy revision in the following format: `organizations/{org}/apis/{api}/revisions/{rev}` If the API Proxy resource has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/apis/{apisId}/revisions/{revisionsId}`. |

### `apigee.organizations.apis.revisions.deployments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the API proxy revision for which to return deployment information in the following format: `organizations/{org}/apis/{api}/revisions/{rev}`. If the API proxy resource has the `space` attribute set, IAM permissions are checked differently . To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/apis/{apisId}/revisions/{revisionsId}`. |

### `apigee.organizations.apis.revisions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. API proxy revision in the following format: `organizations/{org}/apis/{api}/revisions/{rev}` If the API Proxy resource has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/apis/{apisId}/revisions/{revisionsId}`. |
| `format` | query | string | no | Format used when downloading the API proxy configuration revision. Set to `bundle` to download the API proxy configuration revision as a zip file. |

### `apigee.organizations.apis.revisions.updateApiProxyRevision` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. API proxy revision to update in the following format: `organizations/{org}/apis/{api}/revisions/{rev}` If the API Proxy resource has the `space` attribute set, IAM permissions are checked against the Space resource path. To learn more, read the Apigee Spaces Overview (https://cloud.google.com/apigee/docs/api-platform/system-administration/spaces/apigee-spaces-overview). Format for this method (from its `flatPath`): `organizations/{organizationsId}/apis/{apisId}/revisions/{revisionsId}`. |
| `validate` | query | boolean | no | Ignored. All uploads are validated regardless of the value of this field. Maintained for compatibility with Apigee Edge API. |

### `apigee.organizations.appgroups.apps.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the AppGroup. Use the following structure in your request: `organizations/{org}/appgroups/{app_group_name}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/appgroups/{appgroupsId}`. |

### `apigee.organizations.appgroups.apps.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the AppGroup app. Use the following structure in your request: `organizations/{org}/appgroups/{app_group_name}/apps/{app}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/appgroups/{appgroupsId}/apps/{appsId}`. |

### `apigee.organizations.appgroups.apps.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the AppGroup app. Use the following structure in your request: `organizations/{org}/appgroups/{app_group_name}/apps/{app}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/appgroups/{appgroupsId}/apps/{appsId}`. |

### `apigee.organizations.appgroups.apps.keys.apiproducts.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Parent of the AppGroup app key. Use the following structure in your request: `organizations/{org}/appgroups/{app_group_name}/apps/{app}/keys/{key}/apiproducts/{apiproduct}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/appgroups/{appgroupsId}/apps/{appsId}/keys/{keysId}/apiproducts/{apiproductsId}`. |

### `apigee.organizations.appgroups.apps.keys.apiproducts.updateAppGroupAppKeyApiProduct` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the API product in the developer app key in the following format: `organizations/{org}/appgroups/{app_group_name}/apps/{app}/keys/{key}/apiproducts/{apiproduct}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/appgroups/{appgroupsId}/apps/{appsId}/keys/{keysId}/apiproducts/{apiproductsId}`. |
| `action` | query | string | no | Approve or revoke the consumer key by setting this value to `approve` or `revoke` respectively. The `Content-Type` header, if set, must be set to `application/octet-stream`, with empty body. |

### `apigee.organizations.appgroups.apps.keys.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent of the AppGroup app key. Use the following structure in your request: `organizations/{org}/appgroups/{app_group_name}/apps/{app}/keys` Format for this method (from its `flatPath`): `organizations/{organizationsId}/appgroups/{appgroupsId}/apps/{appsId}`. |

### `apigee.organizations.appgroups.apps.keys.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the AppGroup app key. Use the following structure in your request: `organizations/{org}/appgroups/{app_group_name}/apps/{app}/keys/{key}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/appgroups/{appgroupsId}/apps/{appsId}/keys/{keysId}`. |

### `apigee.organizations.appgroups.apps.keys.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the AppGroup app key. Use the following structure in your request: `organizations/{org}/appgroups/{app_group_name}/apps/{app}/keys/{key}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/appgroups/{appgroupsId}/apps/{appsId}/keys/{keysId}`. |

### `apigee.organizations.appgroups.apps.keys.updateAppGroupAppKey` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the AppGroup app key. Use the following structure in your request: `organizations/{org}/appgroups/{app_group_name}/apps/{app}/keys/{key}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/appgroups/{appgroupsId}/apps/{appsId}/keys/{keysId}`. |

### `apigee.organizations.appgroups.apps.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the AppGroup. Use the following structure in your request: `organizations/{org}/appgroups/{app_group_name}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/appgroups/{appgroupsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number entries to return. If unspecified, at most 1000 entries will be returned. |
| `pageToken` | query | string | no | Optional. Page token. If provides, must be a valid AppGroup app returned from a previous call that can be used to retrieve the next page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApigeeV1ListAppGroupAppsResponse`); pass its value as `pageToken`. |

### `apigee.organizations.appgroups.apps.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the AppGroup app. Use the following structure in your request: `organizations/{org}/appgroups/{app_group_name}/apps/{app}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/appgroups/{appgroupsId}/apps/{appsId}`. |
| `action` | query | string | no | Approve or revoke the consumer key by setting this value to `approve` or `revoke`. The `Content-Type` header must be set to `application/octet-stream`, with empty body. |

### `apigee.organizations.appgroups.balance.adjust` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Account balance for the AppGroup. Use the following structure in your request: `organizations/{org}/appgroups/{app_group}/balance` Format for this method (from its `flatPath`): `organizations/{organizationsId}/appgroups/{appgroupsId}/balance`. |

### `apigee.organizations.appgroups.balance.credit` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Account balance for the AppGroup. Use the following structure in your request: `organizations/{org}/appgroups/{app_group}/balance` Format for this method (from its `flatPath`): `organizations/{organizationsId}/appgroups/{appgroupsId}/balance`. |

### `apigee.organizations.appgroups.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the Apigee organization in which the AppGroup is created. Use the following structure in your request: `organizations/{org}`. |

### `apigee.organizations.appgroups.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the AppGroup. Use the following structure in your request: `organizations/{org}/appgroups/{app_group_name}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/appgroups/{appgroupsId}`. |

### `apigee.organizations.appgroups.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the AppGroup. Use the following structure in your request: `organizations/{org}/appgroups/{app_group_name}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/appgroups/{appgroupsId}`. |

### `apigee.organizations.appgroups.getBalance` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Account balance for the AppGroup. Use the following structure in your request: `organizations/{org}/appgroups/{app_group}/balance` Format for this method (from its `flatPath`): `organizations/{organizationsId}/appgroups/{appgroupsId}/balance`. |

### `apigee.organizations.appgroups.getMonetizationConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Monetization configuration for the AppGroup. Use the following structure in your request: `organizations/{org}/appgroups/{app_group}/monetizationConfig` Format for this method (from its `flatPath`): `organizations/{organizationsId}/appgroups/{appgroupsId}/monetizationConfig`. |

### `apigee.organizations.appgroups.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the Apigee organization. Use the following structure in your request: `organizations/{org}`. |
| `filter` | query | string | no | The filter expression to be used to get the list of AppGroups, where filtering can be done on status, channelId or channelUri of the app group. Examples: filter=status=active", filter=channelId=, filter=channelUri= |
| `pageSize` | query | integer (int32) | no | Count of AppGroups a single page can have in the response. If unspecified, at most 1000 AppGroups will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | The starting index record for listing the AppGroups. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApigeeV1ListAppGroupsResponse`); pass its value as `pageToken`. |

### `apigee.organizations.appgroups.subscriptions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the appgroup that is purchasing a subscription to the API product. Use the following structure in your request: `organizations/{org}/appgroups/{appgroup}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/appgroups/{appgroupsId}`. |

### `apigee.organizations.appgroups.subscriptions.expire` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the API product subscription. Use the following structure in your request: `organizations/{org}/appgroups/{appgroup}/subscriptions/{subscription}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/appgroups/{appgroupsId}/subscriptions/{subscriptionsId}`. |

### `apigee.organizations.appgroups.subscriptions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the AppGroupSubscription to retrieve. Format: `organizations/{org}/appgroups/{appgroup}/subscriptions/{subscription}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/appgroups/{appgroupsId}/subscriptions/{subscriptionsId}`. |

### `apigee.organizations.appgroups.subscriptions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the appgroup. Use the following structure in your request: `organizations/{org}/appgroups/{appgroup}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/appgroups/{appgroupsId}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of subscriptions to return. The service may return fewer than this value. If unspecified, at most 100 subscriptions will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListAppGroupSubscriptions` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListAppGroupSubscriptions` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApigeeV1ListAppGroupSubscriptionsResponse`); pass its value as `pageToken`. |

### `apigee.organizations.appgroups.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the AppGroup. Use the following structure in your request: `organizations/{org}/appgroups/{app_group_name}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/appgroups/{appgroupsId}`. |
| `action` | query | string | no | Activate or de-activate the AppGroup by setting the action as `active` or `inactive`. The `Content-Type` header must be set to `application/octet-stream`, with empty body. |

### `apigee.organizations.appgroups.updateMonetizationConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Monetization configuration for the AppGroup. Use the following structure in your request: `organizations/{org}/appgroups/{app_group}/monetizationConfig` Format for this method (from its `flatPath`): `organizations/{organizationsId}/appgroups/{appgroupsId}/monetizationConfig`. |

### `apigee.organizations.apps.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. App ID in the following format: `organizations/{org}/apps/{app}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/apps/{appsId}`. |

### `apigee.organizations.apps.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource path of the parent in the following format: `organizations/{org}` Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `apiProduct` | query | string | no | API product. |
| `apptype` | query | string | no | Optional. 'apptype' is no longer available. Use a 'filter' instead. |
| `expand` | query | boolean | no | Optional. Flag that specifies whether to return an expanded list of apps for the organization. Defaults to `false`. \*\*Note\*\*: If set to `true`, the `apigee.apps.get` permission is required. |
| `filter` | query | string | no | Optional. The filter expression to be used to get the list of apps, where filtering can be done on developerEmail, apiProduct, consumerKey, status, appId, appName, appType and appGroup. Examples: "developerEmail=foo@bar.com", "appType=AppGroup", or "appType=Developer" "filter" is supported from ver 1.10.0 and above. \*\*Note\*\*: If set, the response contains expanded apps and the `apigee.apps.get` permission is required. |
| `ids` | query | string | no | Optional. Comma-separated list of app IDs on which to filter. |
| `includeCred` | query | boolean | no | Optional. Flag that specifies whether to include credentials in the response. \*\*Note\*\*: If set to `true`, the `apigee.apps.get` permission is required. |
| `keyStatus` | query | string | no | Optional. Key status of the app. Valid values include `approved` or `revoked`. Defaults to `approved`. |
| `pageSize` | query | integer (int32) | no | Optional. Count of apps a single page can have in the response. If unspecified, at most 1000 apps will be returned. The maximum value is 1000; values above 1000 will be coerced to 1000. "page_size" is supported from ver 1.10.0 and above. \*\*Note\*\*: If set, the response contains expanded apps and the `apigee.apps.get` permission is required. |
| `pageToken` | query | string | no | Optional. The starting index record for listing the developers. "page_token" is supported from ver 1.10.0 and above. \*\*Note\*\*: If set, the response contains expanded apps and the `apigee.apps.get` permission is required. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApigeeV1ListAppsResponse`); pass its value as `pageToken`. |
| `rows` | query | string (int64) | no | Optional. Maximum number of app IDs to return. Defaults to 1000, which is also the upper limit. To get more than 1000, use pagination with 'pageSize' and 'pageToken' parameters. |
| `startKey` | query | string | no | Returns the list of apps starting from the specified app ID. |
| `status` | query | string | no | Optional. Filter by the status of the app. Valid values are `approved` or `revoked`. Defaults to `approved`. |

### `apigee.organizations.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | query | string | yes | Required. Name of the Google Cloud project in which to associate the Apigee organization. Pass the information as a query parameter using the following structure in your request: `projects/` |

### `apigee.organizations.datacollectors.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the organization in which to create the data collector in the following format: `organizations/{org}`. |
| `dataCollectorId` | query | string | no | ID of the data collector. Overrides any ID in the data collector resource. Must be a string beginning with `dc_` that contains only letters, numbers, and underscores. |

### `apigee.organizations.datacollectors.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the data collector in the following format: `organizations/{org}/datacollectors/{data_collector_id}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/datacollectors/{datacollectorsId}`. |

### `apigee.organizations.datacollectors.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the data collector in the following format: `organizations/{org}/datacollectors/{data_collector_id}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/datacollectors/{datacollectorsId}`. |

### `apigee.organizations.datacollectors.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the organization for which to list data collectors in the following format: `organizations/{org}`. |
| `pageSize` | query | integer (int32) | no | Maximum number of data collectors to return. The page size defaults to 25. |
| `pageToken` | query | string | no | Page token, returned from a previous ListDataCollectors call, that you can use to retrieve the next page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApigeeV1ListDataCollectorsResponse`); pass its value as `pageToken`. |

### `apigee.organizations.datacollectors.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the data collector in the following format: `organizations/{org}/datacollectors/{data_collector_id}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/datacollectors/{datacollectorsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | List of fields to be updated. |

### `apigee.organizations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the organization. Use the following structure in your request: `organizations/{org}` Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `retention` | query | string enum | no | Optional. This setting is applicable only for organizations that are soft-deleted (i.e., BillingType is not EVALUATION). It controls how long Organization data will be retained after the initial delete operation completes. During this period, the Organization may be restored to its last known state. After this period, the Organization will no longer be able to be restored. \*\*Note: During the data retention period specified using this field, the Apigee organization cannot be recreated in the same Google Cloud project.\*\* Values: `DELETION_RETENTION_UNSPECIFIED`, `MINIMUM`, `NO_RETENTION`. |

### `apigee.organizations.deployments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the organization for which to return deployment information in the following format: `organizations/{org}` Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `sharedFlows` | query | boolean | no | Optional. Flag that specifies whether to return shared flow or API proxy deployments. Set to `true` to return shared flow deployments; set to `false` to return API proxy deployments. Defaults to `false`. |

### `apigee.organizations.developers.apps.attributes` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the developer app. Use the following structure in your request: `organizations/{org}/developers/{developer_email}/apps/{app}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}/apps/{appsId}`. |

### `apigee.organizations.developers.apps.attributes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the developer app attribute. Use the following structure in your request: `organizations/{org}/developers/{developer_email}/apps/{app}/attributes/{attribute}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}/apps/{appsId}/attributes/{attributesId}`. |

### `apigee.organizations.developers.apps.attributes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the developer app attribute. Use the following structure in your request: `organizations/{org}/developers/{developer_email}/apps/{app}/attributes/{attribute}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}/apps/{appsId}/attributes/{attributesId}`. |

### `apigee.organizations.developers.apps.attributes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the developer app. Use the following structure in your request: `organizations/{org}/developers/{developer_email}/apps/{app}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}/apps/{appsId}`. |

### `apigee.organizations.developers.apps.attributes.updateDeveloperAppAttribute` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the developer app attribute. Use the following structure in your request: `organizations/{org}/developers/{developer_email}/apps/{app}/attributes/{attribute}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}/apps/{appsId}/attributes/{attributesId}`. |

### `apigee.organizations.developers.apps.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the developer. Use the following structure in your request: `organizations/{org}/developers/{developer_email}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}`. |

### `apigee.organizations.developers.apps.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the developer app. Use the following structure in your request: `organizations/{org}/developers/{developer_email}/apps/{app}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}/apps/{appsId}`. |

### `apigee.organizations.developers.apps.generateKeyPairOrUpdateDeveloperAppStatus` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the developer app. Use the following structure in your request: `organizations/{org}/developers/{developer_email}/apps/{app}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}/apps/{appsId}`. |
| `action` | query | string | no | Action. Valid values are `approve` or `revoke`. |

### `apigee.organizations.developers.apps.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the developer app. Use the following structure in your request: `organizations/{org}/developers/{developer_email}/apps/{app}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}/apps/{appsId}`. |
| `entity` | query | string | no | \*\*Note\*\*: Must be used in conjunction with the `query` parameter. Set to `apiresources` to return the number of API resources that have been approved for access by a developer app in the specified Apigee organization. |
| `query` | query | string | no | \*\*Note\*\*: Must be used in conjunction with the `entity` parameter. Set to `count` to return the number of API resources that have been approved for access by a developer app in the specified Apigee organization. |

### `apigee.organizations.developers.apps.keys.apiproducts.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Name of the API product in the developer app key in the following format: `organizations/{org}/developers/{developer_email}/apps/{app}/keys/{key}/apiproducts/{apiproduct}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}/apps/{appsId}/keys/{keysId}/apiproducts/{apiproductsId}`. |

### `apigee.organizations.developers.apps.keys.apiproducts.updateDeveloperAppKeyApiProduct` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Name of the API product in the developer app key in the following format: `organizations/{org}/developers/{developer_email}/apps/{app}/keys/{key}/apiproducts/{apiproduct}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}/apps/{appsId}/keys/{keysId}/apiproducts/{apiproductsId}`. |
| `action` | query | string | no | Approve or revoke the consumer key by setting this value to `approve` or `revoke`, respectively. |

### `apigee.organizations.developers.apps.keys.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Parent of the developer app key. Use the following structure in your request: 'organizations/{org}/developers/{developerEmail}/apps/{appName}' Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}/apps/{appsId}`. |

### `apigee.organizations.developers.apps.keys.create.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Parent of the developer app key. Use the following structure in your request: 'organizations/{org}/developers/{developerEmail}/apps/{appName}' |

### `apigee.organizations.developers.apps.keys.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Name of the developer app key. Use the following structure in your request: `organizations/{org}/developers/{developer_email}/apps/{app}/keys/{key}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}/apps/{appsId}/keys/{keysId}`. |

### `apigee.organizations.developers.apps.keys.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Name of the developer app key. Use the following structure in your request: `organizations/{org}/developers/{developer_email}/apps/{app}/keys/{key}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}/apps/{appsId}/keys/{keysId}`. |

### `apigee.organizations.developers.apps.keys.replaceDeveloperAppKey` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Name of the developer app key. Use the following structure in your request: `organizations/{org}/developers/{developer_email}/apps/{app}/keys/{key}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}/apps/{appsId}/keys/{keysId}`. |

### `apigee.organizations.developers.apps.keys.updateDeveloperAppKey` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Name of the developer app key. Use the following structure in your request: `organizations/{org}/developers/{developer_email}/apps/{app}/keys/{key}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}/apps/{appsId}/keys/{keysId}`. |
| `action` | query | string | no | Approve or revoke the consumer key by setting this value to `approve` or `revoke`, respectively. The `Content-Type` header must be set to `application/octet-stream`. |

### `apigee.organizations.developers.apps.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the developer. Use the following structure in your request: `organizations/{org}/developers/{developer_email}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}`. |
| `count` | query | string (int64) | no | Number of developer apps to return in the API call. Use with the `startKey` parameter to provide more targeted filtering. The limit is 1000. |
| `expand` | query | boolean | no | Optional. Specifies whether to expand the results. Set to `true` to expand the results. This query parameter is not valid if you use the `count` or `startKey` query parameters. \*\*Note\*\*: If set to `true`, the `apigee.developerapps.get` permission is required. |
| `shallowExpand` | query | boolean | no | Optional. Specifies whether to expand the results in shallow mode. Set to `true` to expand the results in shallow mode. \*\*Note\*\*: If set to `true`, the `apigee.developerapps.get` permission is required. |
| `startKey` | query | string | no | \*\*Note\*\*: Must be used in conjunction with the `count` parameter. Name of the developer app from which to start displaying the list of developer apps. For example, if you're returning 50 developer apps at a time (using the `count` query parameter), you can view developer apps 50-99 by entering the name of the 50th developer app. The developer app name is case sensitive. |

### `apigee.organizations.developers.apps.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the developer app. Use the following structure in your request: `organizations/{org}/developers/{developer_email}/apps/{app}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}/apps/{appsId}`. |

### `apigee.organizations.developers.attributes` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Email address of the developer for which attributes are being updated. Use the following structure in your request: `organizations/{org}/developers/{developer_email}` |

### `apigee.organizations.developers.attributes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the developer attribute. Use the following structure in your request: `organizations/{org}/developers/{developer_email}/attributes/{attribute}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}/attributes/{attributesId}`. |

### `apigee.organizations.developers.attributes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the developer attribute. Use the following structure in your request: `organizations/{org}/developers/{developer_email}/attributes/{attribute}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}/attributes/{attributesId}`. |

### `apigee.organizations.developers.attributes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Email address of the developer for which attributes are being listed. Use the following structure in your request: `organizations/{org}/developers/{developer_email}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}`. |

### `apigee.organizations.developers.attributes.updateDeveloperAttribute` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the developer attribute. Use the following structure in your request: `organizations/{org}/developers/{developer_email}/attributes/{attribute}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}/attributes/{attributesId}`. |

### `apigee.organizations.developers.balance.adjust` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Account balance for the developer. Use the following structure in your request: `organizations/{org}/developers/{developer}/balance` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}/balance`. |

### `apigee.organizations.developers.balance.credit` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Account balance for the developer. Use the following structure in your request: `organizations/{org}/developers/{developer}/balance` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}/balance`. |

### `apigee.organizations.developers.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the Apigee organization in which the developer is created. Use the following structure in your request: `organizations/{org}`. |

### `apigee.organizations.developers.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Email address of the developer. Use the following structure in your request: `organizations/{org}/developers/{developer_email}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}`. |

### `apigee.organizations.developers.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Email address of the developer. Use the following structure in your request: `organizations/{org}/developers/{developer_email}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}`. |
| `action` | query | string | no | Status of the developer. Valid values are `active` or `inactive`. |

### `apigee.organizations.developers.getBalance` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Account balance for the developer. Use the following structure in your request: `organizations/{org}/developers/{developer}/balance` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}/balance`. |

### `apigee.organizations.developers.getMonetizationConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Monetization configuration for the developer. Use the following structure in your request: `organizations/{org}/developers/{developer}/monetizationConfig` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}/monetizationConfig`. |

### `apigee.organizations.developers.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the Apigee organization. Use the following structure in your request: `organizations/{org}`. |
| `app` | query | string | no | Optional. List only Developers that are associated with the app. Note that start_key, count are not applicable for this filter criteria. |
| `count` | query | string (int64) | no | Optional. Number of developers to return in the API call. Use with the `startKey` parameter to provide more targeted filtering. The limit is 1000. |
| `expand` | query | boolean | no | Specifies whether to expand the results. Set to `true` to expand the results. This query parameter is not valid if you use the `count` or `startKey` query parameters. |
| `ids` | query | string | no | Optional. List of IDs to include, separated by commas. |
| `includeCompany` | query | boolean | no | Flag that specifies whether to include company details in the response. |
| `startKey` | query | string | no | \*\*Note\*\*: Must be used in conjunction with the `count` parameter. Email address of the developer from which to start displaying the list of developers. For example, if the an unfiltered list returns: westley@example.com fezzik@example.com buttercup@example.com and your `startKey` is `fezzik@example.com`, the list returned will be fezzik@example.com buttercup@example.com |

### `apigee.organizations.developers.setDeveloperStatus` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the developer. Use the following structure in your request: `organizations/{org}/developers/{developer_id}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}`. |
| `action` | query | string | no | Status of the developer. Valid values are `active` and `inactive`. |

### `apigee.organizations.developers.subscriptions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Email address of the developer that is purchasing a subscription to the API product. Use the following structure in your request: `organizations/{org}/developers/{developer_email}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}`. |

### `apigee.organizations.developers.subscriptions.expire` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the API product subscription. Use the following structure in your request: `organizations/{org}/developers/{developer_email}/subscriptions/{subscription}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}/subscriptions/{subscriptionsId}`. |

### `apigee.organizations.developers.subscriptions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the API product subscription. Use the following structure in your request: `organizations/{org}/developers/{developer_email}/subscriptions/{subscription}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}/subscriptions/{subscriptionsId}`. |

### `apigee.organizations.developers.subscriptions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Email address of the developer. Use the following structure in your request: `organizations/{org}/developers/{developer_email}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}`. |
| `count` | query | integer (int32) | no | Number of API product subscriptions to return in the API call. Use with `startKey` to provide more targeted filtering. Defaults to 100. The maximum limit is 1000. |
| `startKey` | query | string | no | Name of the API product subscription from which to start displaying the list of subscriptions. If omitted, the list starts from the first item. For example, to view the API product subscriptions from 51-150, set the value of `startKey` to the name of the 51st subscription and set the value of `count` to 100. |

### `apigee.organizations.developers.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Email address of the developer. Use the following structure in your request: `organizations/{org}/developers/{developer_email}` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}`. |

### `apigee.organizations.developers.updateMonetizationConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Monetization configuration for the developer. Use the following structure in your request: `organizations/{org}/developers/{developer}/monetizationConfig` Format for this method (from its `flatPath`): `organizations/{organizationsId}/developers/{developersId}/monetizationConfig`. |

### `apigee.organizations.dnsZones.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Organization where the DNS zone will be created. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `dnsZoneId` | query | string | yes | Required. User assigned ID for this resource. Must be unique within the organization. The name must be 1-63 characters long, must begin with a letter, end with a letter or digit, and only contain lowercase letters, digits or dashes. |

### `apigee.organizations.dnsZones.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the DNS zone to delete. Use the following structure in your request: `organizations/{org}/dnsZones/{dns_zone}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/dnsZones/{dnsZonesId}`. |

### `apigee.organizations.dnsZones.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the DNS zone to fetch. Use the following structure in your request: `organizations/{org}/dnsZones/{dns_zone}`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/dnsZones/{dnsZonesId}`. |

### `apigee.organizations.dnsZones.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the organization for which to list the DNS zones. Use the following structure in your request: `organizations/{org}` |
| `pageSize` | query | integer (int32) | no | Optional. Maximum number of DNS zones to return. If unspecified, at most 25 DNS zones will be returned. |
| `pageToken` | query | string | no | Optional. Page token, returned from a previous `ListDnsZones` call, that you can use to retrieve the next page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudApigeeV1ListDnsZonesResponse`); pass its value as `pageToken`. |

### `apigee.organizations.endpointAttachments.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Organization the endpoint attachment will be created in. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `endpointAttachmentId` | query | string | no | ID to use for the endpoint attachment. ID must start with a lowercase letter followed by up to 31 lowercase letters, numbers, or hyphens, and cannot end with a hyphen. The minimum length is 2. |

## Notes

- Generated from the Discovery document(s) v1 of `apigee` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/apigee.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261201) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/apigee.v1.json). Resources on this page: hybrid, organizations.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/apigee/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `parent` in `apigee.organizations.apimServiceExtensions.list` gives the resource name format `organizations/{org}/apimServiceExtensions`, but the path pattern of `parent` is `^organizations/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `apigee.organizations.apiproducts.attributes.updateApiProductAttribute` gives the resource name format `organizations/{org}/apiproducts/{apiproduct}`, but the path pattern of `name` is `^organizations/[^/]+/apiproducts/[^/]+/attributes/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `apigee.organizations.apis.keyvaluemaps.entries.update` gives the resource name formats `organizations/{organization}/apis/{api}/keyvaluemaps/{keyvaluemap}`, `organizations/{organization}/environments/{environment}/keyvaluemaps/{keyvaluemap}` and `organizations/{organization}/keyvaluemaps/{keyvaluemap}`, but the path pattern of `name` is `^organizations/[^/]+/apis/[^/]+/keyvaluemaps/[^/]+/entries/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `apigee.organizations.appgroups.apps.keys.create` gives the resource name format `organizations/{org}/appgroups/{app_group_name}/apps/{app}/keys`, but the path pattern of `parent` is `^organizations/[^/]+/appgroups/[^/]+/apps/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `apigee.organizations.apimServiceExtensions.list` gives the resource name format `organizations/{org}/apimServiceExtensions`, but the path pattern of `parent` is `^organizations/[^/]+$`; a value must match the pattern to reach the route.
- Regional endpoints: the Discovery document (`apigee` v1, revision 20261201) also lists 5 endpoints of the form `https://apigee.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `ch`, `eu`, `in`, `sa`, `us`. The method URLs above use the global host `https://apigee.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://apigee.us.rep.googleapis.com/`) and keep the path.
- Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; the table omits that format and shows the format from the method's `flatPath`, which is the route that the method's URL takes. The original descriptions are in the Discovery documents under Source.
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Caution (the Discovery text above is verbatim): a quota on an API product (`quota`, `quotaInterval` and `quotaTimeUnit` of `GoogleCloudApigeeV1ApiProduct`, and the `quota` of the operation configs) only stores the limit; it is not enforced by itself. The API product documentation (https://docs.cloud.google.com/apigee/docs/api-platform/publish/what-api-product, retrieved 2026-11-30) says "Setting quota limits on an API product does not automatically enforce quotas. It's simply a default limit that can be referenced in quota policies.", and https://docs.cloud.google.com/apigee/docs/api-platform/monetization/enforce-monetization-limits (retrieved 2026-11-30) says "You must also add Quota policies to the API proxies that are referenced by the API product to ensure the quota value defined at the API product-level is enforced." Add a Quota policy with the `<UseQuotaConfigInAPIProduct>` element to those API proxies; see [what-api-product.md](../../apigee-publish-products-portal/what-api-product.md) and [quota-policy.md](../../apigee-policies-quota-spike-arrest/quota-policy.md).
- Caution (the Discovery text above is verbatim): the `parent` description of `apigee.organizations.create` ends with "the following structure in your request: `projects/`", with the text after `projects/` dropped; the parameter has no path pattern in the Discovery document, and there is no Apigee API (`apigee.googleapis.com`) proto in googleapis (no `google/cloud/apigee` at commit `97f6460`, checked 2026-11-30), so the dropped text is not known.
- Corrected from the Discovery document: the `name` description of `apigee.organizations.apiproducts.move` has a backtick (U+0060) before `organizations/{org}/apiproducts/{apiproduct}` and ends without closing the code span; this page closes it after `{apiproduct}` (the Discovery path pattern of the parameter is `^organizations/[^/]+/apiproducts/[^/]+$`); there is no Apigee API (`apigee.googleapis.com`) proto in googleapis (no `google/cloud/apigee` at commit `97f6460`, checked 2026-11-30).
- Source: https://apigee.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
