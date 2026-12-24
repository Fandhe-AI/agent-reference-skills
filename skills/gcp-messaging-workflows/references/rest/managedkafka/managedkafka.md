---
source: https://managedkafka.googleapis.com/$discovery/rest?version=v1
---

# Managed Service for Apache Kafka API REST API (managedkafka)

## Signature / Usage

Base URL: `https://managedkafka.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `managedkafka.projects.locations.clusters.acls.addAclEntry`

- Versions: v1
- `POST https://managedkafka.googleapis.com/v1/{+acl}:addAclEntry`
- Incremental update: Adds an acl entry to an acl. Creates the acl if it does not exist yet.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AclEntry`; Response: `AddAclEntryResponse`

### `managedkafka.projects.locations.clusters.acls.create`

- Versions: v1
- `POST https://managedkafka.googleapis.com/v1/{+parent}/acls`
- Creates a new acl in the given project, location, and cluster.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Acl`; Response: `Acl`

### `managedkafka.projects.locations.clusters.acls.delete`

- Versions: v1
- `DELETE https://managedkafka.googleapis.com/v1/{+name}`
- Deletes an acl.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `managedkafka.projects.locations.clusters.acls.get`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+name}`
- Returns the properties of a single acl.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Acl`

### `managedkafka.projects.locations.clusters.acls.list`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+parent}/acls`
- Lists the acls in a given cluster.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListAclsResponse`

### `managedkafka.projects.locations.clusters.acls.patch`

- Versions: v1
- `PATCH https://managedkafka.googleapis.com/v1/{+name}`
- Updates the properties of a single acl.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Acl`; Response: `Acl`

### `managedkafka.projects.locations.clusters.acls.removeAclEntry`

- Versions: v1
- `POST https://managedkafka.googleapis.com/v1/{+acl}:removeAclEntry`
- Incremental update: Removes an acl entry from an acl. Deletes the acl if its acl entries become empty (i.e. if the removed entry was the last one in the acl).
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AclEntry`; Response: `RemoveAclEntryResponse`

### `managedkafka.projects.locations.clusters.consumerGroups.delete`

- Versions: v1
- `DELETE https://managedkafka.googleapis.com/v1/{+name}`
- Deletes a single consumer group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `managedkafka.projects.locations.clusters.consumerGroups.get`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+name}`
- Returns the properties of a single consumer group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ConsumerGroup`

### `managedkafka.projects.locations.clusters.consumerGroups.list`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+parent}/consumerGroups`
- Lists the consumer groups in a given cluster.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListConsumerGroupsResponse`

### `managedkafka.projects.locations.clusters.consumerGroups.patch`

- Versions: v1
- `PATCH https://managedkafka.googleapis.com/v1/{+name}`
- Updates the properties of a single consumer group.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ConsumerGroup`; Response: `ConsumerGroup`

### `managedkafka.projects.locations.clusters.create`

- Versions: v1
- `POST https://managedkafka.googleapis.com/v1/{+parent}/clusters`
- Creates a new cluster in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Cluster`; Response: `Operation`

### `managedkafka.projects.locations.clusters.delete`

- Versions: v1
- `DELETE https://managedkafka.googleapis.com/v1/{+name}`
- Deletes a single cluster.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `managedkafka.projects.locations.clusters.get`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+name}`
- Returns the properties of a single cluster.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Cluster`

### `managedkafka.projects.locations.clusters.list`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+parent}/clusters`
- Lists the clusters in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListClustersResponse`

### `managedkafka.projects.locations.clusters.patch`

- Versions: v1
- `PATCH https://managedkafka.googleapis.com/v1/{+name}`
- Updates the properties of a single cluster.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Cluster`; Response: `Operation`

### `managedkafka.projects.locations.clusters.topics.create`

- Versions: v1
- `POST https://managedkafka.googleapis.com/v1/{+parent}/topics`
- Creates a new topic in the parent `projects/{projectsId}/locations/{locationsId}/clusters/{clustersId}`. (Corrected from the Discovery document; the original description is quoted in Notes.)
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Topic`; Response: `Topic`

### `managedkafka.projects.locations.clusters.topics.delete`

- Versions: v1
- `DELETE https://managedkafka.googleapis.com/v1/{+name}`
- Deletes a single topic.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `managedkafka.projects.locations.clusters.topics.get`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+name}`
- Returns the properties of a single topic.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Topic`

### `managedkafka.projects.locations.clusters.topics.list`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+parent}/topics`
- Lists the topics in a given cluster.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListTopicsResponse`

### `managedkafka.projects.locations.clusters.topics.patch`

- Versions: v1
- `PATCH https://managedkafka.googleapis.com/v1/{+name}`
- Updates the properties of a single topic.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Topic`; Response: `Topic`

### `managedkafka.projects.locations.connectClusters.connectors.create`

- Versions: v1
- `POST https://managedkafka.googleapis.com/v1/{+parent}/connectors`
- Creates a new connector in a given Connect cluster.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Connector`; Response: `Connector`

### `managedkafka.projects.locations.connectClusters.connectors.delete`

- Versions: v1
- `DELETE https://managedkafka.googleapis.com/v1/{+name}`
- Deletes a connector.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `managedkafka.projects.locations.connectClusters.connectors.get`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+name}`
- Returns the properties of a single connector.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Connector`

### `managedkafka.projects.locations.connectClusters.connectors.list`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+parent}/connectors`
- Lists the connectors in a given Connect cluster.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListConnectorsResponse`

### `managedkafka.projects.locations.connectClusters.connectors.patch`

- Versions: v1
- `PATCH https://managedkafka.googleapis.com/v1/{+name}`
- Updates the properties of a connector.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `Connector`; Response: `Connector`

### `managedkafka.projects.locations.connectClusters.connectors.pause`

- Versions: v1
- `POST https://managedkafka.googleapis.com/v1/{+name}:pause`
- Pauses the connector and its tasks.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `PauseConnectorRequest`; Response: `PauseConnectorResponse`

### `managedkafka.projects.locations.connectClusters.connectors.restart`

- Versions: v1
- `POST https://managedkafka.googleapis.com/v1/{+name}:restart`
- Restarts the connector.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `RestartConnectorRequest`; Response: `RestartConnectorResponse`

### `managedkafka.projects.locations.connectClusters.connectors.resume`

- Versions: v1
- `POST https://managedkafka.googleapis.com/v1/{+name}:resume`
- Resumes the connector and its tasks.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ResumeConnectorRequest`; Response: `ResumeConnectorResponse`

### `managedkafka.projects.locations.connectClusters.connectors.stop`

- Versions: v1
- `POST https://managedkafka.googleapis.com/v1/{+name}:stop`
- Stops the connector.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `StopConnectorRequest`; Response: `StopConnectorResponse`

### `managedkafka.projects.locations.connectClusters.create`

- Versions: v1
- `POST https://managedkafka.googleapis.com/v1/{+parent}/connectClusters`
- Creates a new Kafka Connect cluster in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ConnectCluster`; Response: `Operation`

### `managedkafka.projects.locations.connectClusters.delete`

- Versions: v1
- `DELETE https://managedkafka.googleapis.com/v1/{+name}`
- Deletes a single Connect cluster.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `managedkafka.projects.locations.connectClusters.get`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+name}`
- Returns the properties of a single Kafka Connect cluster.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ConnectCluster`

### `managedkafka.projects.locations.connectClusters.list`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+parent}/connectClusters`
- Lists the Kafka Connect clusters in a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListConnectClustersResponse`

### `managedkafka.projects.locations.connectClusters.patch`

- Versions: v1
- `PATCH https://managedkafka.googleapis.com/v1/{+name}`
- Updates the properties of a single Kafka Connect cluster.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ConnectCluster`; Response: `Operation`

### `managedkafka.projects.locations.get`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Location`

### `managedkafka.projects.locations.list`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListLocationsResponse`

### `managedkafka.projects.locations.operations.cancel`

- Versions: v1
- `POST https://managedkafka.googleapis.com/v1/{+name}:cancel`
- Starts asynchronous cancellation on a long-running operation. The server makes a best effort to cancel the operation, but success is not guaranteed. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`. Clients can use Operations.GetOperation or other methods to check whether the cancellation succeeded or whether the operation completed despite cancellation. On successful cancellation, the operation is not deleted; instead, it becomes an operation with an Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CancelOperationRequest`; Response: `Empty`

### `managedkafka.projects.locations.operations.delete`

- Versions: v1
- `DELETE https://managedkafka.googleapis.com/v1/{+name}`
- Deletes a long-running operation. This method indicates that the client is no longer interested in the operation result. It does not cancel the operation. If the server doesn't support this method, it returns `google.rpc.Code.UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `managedkafka.projects.locations.operations.get`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `managedkafka.projects.locations.operations.list`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+name}/operations`
- Lists operations that match the specified filter in the request. If the server doesn't support this method, it returns `UNIMPLEMENTED`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListOperationsResponse`

### `managedkafka.projects.locations.schemaRegistries.compatibility.checkCompatibility`

- Versions: v1
- `POST https://managedkafka.googleapis.com/v1/{+name}`
- Check compatibility of a schema with all versions or a specific version of a subject.
- Route of this method (from its `flatPath`; another method shares the URL template above): `POST https://managedkafka.googleapis.com/v1/projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/compatibility/{compatibilityId}`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CheckCompatibilityRequest`; Response: `CheckCompatibilityResponse`

### `managedkafka.projects.locations.schemaRegistries.config.delete`

- Versions: v1
- `DELETE https://managedkafka.googleapis.com/v1/{+name}`
- Delete schema config for a subject.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `SchemaConfig`

### `managedkafka.projects.locations.schemaRegistries.config.get`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+name}`
- Get schema config at global level or for a subject.
- Route of this method (from its `flatPath`; another method shares the URL template above): `GET https://managedkafka.googleapis.com/v1/projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/config/{configId}`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `SchemaConfig`

### `managedkafka.projects.locations.schemaRegistries.config.update`

- Versions: v1
- `PUT https://managedkafka.googleapis.com/v1/{+name}`
- Update config at global level or for a subject. Creates a SchemaSubject-level SchemaConfig if it does not exist.
- Route of this method (from its `flatPath`; another method shares the URL template above): `PUT https://managedkafka.googleapis.com/v1/projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/config/{configId}`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `UpdateSchemaConfigRequest`; Response: `SchemaConfig`

### `managedkafka.projects.locations.schemaRegistries.contexts.compatibility.checkCompatibility`

- Versions: v1
- `POST https://managedkafka.googleapis.com/v1/{+name}`
- Check compatibility of a schema with all versions or a specific version of a subject.
- Route of this method (from its `flatPath`; another method shares the URL template above): `POST https://managedkafka.googleapis.com/v1/projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/contexts/{contextsId}/compatibility/{compatibilityId}`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CheckCompatibilityRequest`; Response: `CheckCompatibilityResponse`

### `managedkafka.projects.locations.schemaRegistries.contexts.config.delete`

- Versions: v1
- `DELETE https://managedkafka.googleapis.com/v1/{+name}`
- Delete schema config for a subject.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `SchemaConfig`

### `managedkafka.projects.locations.schemaRegistries.contexts.config.get`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+name}`
- Get schema config at global level or for a subject.
- Route of this method (from its `flatPath`; another method shares the URL template above): `GET https://managedkafka.googleapis.com/v1/projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/contexts/{contextsId}/config/{configId}`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `SchemaConfig`

### `managedkafka.projects.locations.schemaRegistries.contexts.config.update`

- Versions: v1
- `PUT https://managedkafka.googleapis.com/v1/{+name}`
- Update config at global level or for a subject. Creates a SchemaSubject-level SchemaConfig if it does not exist.
- Route of this method (from its `flatPath`; another method shares the URL template above): `PUT https://managedkafka.googleapis.com/v1/projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/contexts/{contextsId}/config/{configId}`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `UpdateSchemaConfigRequest`; Response: `SchemaConfig`

### `managedkafka.projects.locations.schemaRegistries.contexts.get`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+name}`
- Get the context.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Context`

### `managedkafka.projects.locations.schemaRegistries.contexts.list`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+parent}/contexts`
- List contexts for a schema registry.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `HttpBody`

### `managedkafka.projects.locations.schemaRegistries.contexts.mode.delete`

- Versions: v1
- `DELETE https://managedkafka.googleapis.com/v1/{+name}`
- Delete schema mode for a subject.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `SchemaMode`

### `managedkafka.projects.locations.schemaRegistries.contexts.mode.get`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+name}`
- Get mode at global level or for a subject.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `SchemaMode`

### `managedkafka.projects.locations.schemaRegistries.contexts.mode.update`

- Versions: v1
- `PUT https://managedkafka.googleapis.com/v1/{+name}`
- Update mode at global level or for a subject.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `UpdateSchemaModeRequest`; Response: `SchemaMode`

### `managedkafka.projects.locations.schemaRegistries.contexts.schemas.get`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+name}`
- Get the schema for the given schema id.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Schema`

### `managedkafka.projects.locations.schemaRegistries.contexts.schemas.getSchema`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+name}/schema`
- Get the schema string for the given schema id. The response will be the schema string.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `HttpBody`

### `managedkafka.projects.locations.schemaRegistries.contexts.schemas.subjects.list`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+parent}/subjects`
- List subjects which reference a particular schema id. The response will be an array of subject names.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `HttpBody`

### `managedkafka.projects.locations.schemaRegistries.contexts.schemas.types.list`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+parent}/schemas/types`
- List the supported schema types. The response will be an array of schema types.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `HttpBody`

### `managedkafka.projects.locations.schemaRegistries.contexts.schemas.versions.list`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+parent}/versions`
- List the schema versions for the given schema id. The response will be an array of subject-version pairs as: \[{"subject":"subject1", "version":1}, {"subject":"subject2", "version":2}\].
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `HttpBody`

### `managedkafka.projects.locations.schemaRegistries.contexts.subjects.delete`

- Versions: v1
- `DELETE https://managedkafka.googleapis.com/v1/{+name}`
- Delete a subject. The response will be an array of versions of the deleted subject.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `HttpBody`

### `managedkafka.projects.locations.schemaRegistries.contexts.subjects.list`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+parent}/subjects`
- List subjects in the schema registry. The response will be an array of subject names.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `HttpBody`

### `managedkafka.projects.locations.schemaRegistries.contexts.subjects.lookupVersion`

- Versions: v1
- `POST https://managedkafka.googleapis.com/v1/{+parent}`
- Lookup a schema under the specified subject.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `LookupVersionRequest`; Response: `SchemaVersion`

### `managedkafka.projects.locations.schemaRegistries.contexts.subjects.versions.create`

- Versions: v1
- `POST https://managedkafka.googleapis.com/v1/{+parent}/versions`
- Register a new version under a given subject with the given schema.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CreateVersionRequest`; Response: `CreateVersionResponse`

### `managedkafka.projects.locations.schemaRegistries.contexts.subjects.versions.delete`

- Versions: v1
- `DELETE https://managedkafka.googleapis.com/v1/{+name}`
- Delete a version of a subject. The response will be the deleted version id.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `HttpBody`

### `managedkafka.projects.locations.schemaRegistries.contexts.subjects.versions.get`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+name}`
- Get a versioned schema (schema with subject/version) of a subject.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `SchemaVersion`

### `managedkafka.projects.locations.schemaRegistries.contexts.subjects.versions.getSchema`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+name}/schema`
- Get the schema string only for a version of a subject. The response will be the schema string.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `HttpBody`

### `managedkafka.projects.locations.schemaRegistries.contexts.subjects.versions.list`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+parent}/versions`
- Get all versions of a subject. The response will be an array of versions of the subject.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `HttpBody`

### `managedkafka.projects.locations.schemaRegistries.contexts.subjects.versions.referencedby.list`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+parent}/referencedby`
- Get a list of IDs of schemas that reference the schema with the given subject and version.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `HttpBody`

### `managedkafka.projects.locations.schemaRegistries.create`

- Versions: v1
- `POST https://managedkafka.googleapis.com/v1/{+parent}/schemaRegistries`
- Create a schema registry instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CreateSchemaRegistryRequest`; Response: `SchemaRegistry`

### `managedkafka.projects.locations.schemaRegistries.delete`

- Versions: v1
- `DELETE https://managedkafka.googleapis.com/v1/{+name}`
- Delete a schema registry instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `managedkafka.projects.locations.schemaRegistries.get`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+name}`
- Get the schema registry instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `SchemaRegistry`

### `managedkafka.projects.locations.schemaRegistries.list`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+parent}/schemaRegistries`
- List schema registries.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListSchemaRegistriesResponse`

### `managedkafka.projects.locations.schemaRegistries.mode.delete`

- Versions: v1
- `DELETE https://managedkafka.googleapis.com/v1/{+name}`
- Delete schema mode for a subject.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `SchemaMode`

### `managedkafka.projects.locations.schemaRegistries.mode.get`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+name}`
- Get mode at global level or for a subject.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `SchemaMode`

### `managedkafka.projects.locations.schemaRegistries.mode.update`

- Versions: v1
- `PUT https://managedkafka.googleapis.com/v1/{+name}`
- Update mode at global level or for a subject.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `UpdateSchemaModeRequest`; Response: `SchemaMode`

### `managedkafka.projects.locations.schemaRegistries.schemas.get`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+name}`
- Get the schema for the given schema id.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Schema`

### `managedkafka.projects.locations.schemaRegistries.schemas.getSchema`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+name}/schema`
- Get the schema string for the given schema id. The response will be the schema string.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `HttpBody`

### `managedkafka.projects.locations.schemaRegistries.schemas.subjects.list`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+parent}/subjects`
- List subjects which reference a particular schema id. The response will be an array of subject names.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `HttpBody`

### `managedkafka.projects.locations.schemaRegistries.schemas.types.list`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+parent}/schemas/types`
- List the supported schema types. The response will be an array of schema types.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `HttpBody`

### `managedkafka.projects.locations.schemaRegistries.schemas.versions.list`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+parent}/versions`
- List the schema versions for the given schema id. The response will be an array of subject-version pairs as: \[{"subject":"subject1", "version":1}, {"subject":"subject2", "version":2}\].
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `HttpBody`

### `managedkafka.projects.locations.schemaRegistries.subjects.delete`

- Versions: v1
- `DELETE https://managedkafka.googleapis.com/v1/{+name}`
- Delete a subject. The response will be an array of versions of the deleted subject.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `HttpBody`

### `managedkafka.projects.locations.schemaRegistries.subjects.list`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+parent}/subjects`
- List subjects in the schema registry. The response will be an array of subject names.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `HttpBody`

### `managedkafka.projects.locations.schemaRegistries.subjects.lookupVersion`

- Versions: v1
- `POST https://managedkafka.googleapis.com/v1/{+parent}`
- Lookup a schema under the specified subject.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `LookupVersionRequest`; Response: `SchemaVersion`

### `managedkafka.projects.locations.schemaRegistries.subjects.versions.create`

- Versions: v1
- `POST https://managedkafka.googleapis.com/v1/{+parent}/versions`
- Register a new version under a given subject with the given schema.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CreateVersionRequest`; Response: `CreateVersionResponse`

### `managedkafka.projects.locations.schemaRegistries.subjects.versions.delete`

- Versions: v1
- `DELETE https://managedkafka.googleapis.com/v1/{+name}`
- Delete a version of a subject. The response will be the deleted version id.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `HttpBody`

### `managedkafka.projects.locations.schemaRegistries.subjects.versions.get`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+name}`
- Get a versioned schema (schema with subject/version) of a subject.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `SchemaVersion`

### `managedkafka.projects.locations.schemaRegistries.subjects.versions.getSchema`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+name}/schema`
- Get the schema string only for a version of a subject. The response will be the schema string.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `HttpBody`

### `managedkafka.projects.locations.schemaRegistries.subjects.versions.list`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+parent}/versions`
- Get all versions of a subject. The response will be an array of versions of the subject.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `HttpBody`

### `managedkafka.projects.locations.schemaRegistries.subjects.versions.referencedby.list`

- Versions: v1
- `GET https://managedkafka.googleapis.com/v1/{+parent}/referencedby`
- Get a list of IDs of schemas that reference the schema with the given subject and version.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `HttpBody`

### Example request

Generated from the Discovery entry of `managedkafka.projects.locations.clusters.acls.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/clusters/CLUSTER/acls/ACL HTTP/1.1
Host: managedkafka.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `managedkafka.projects.locations.clusters.acls.addAclEntry` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `acl` | path | string | yes | Required. The name of the acl to add the acl entry to. Structured like: `projects/{project}/locations/{location}/clusters/{cluster}/acls/{acl_id}`. The structure of `acl_id` defines the Resource Pattern (resource_type, resource_name, pattern_type) of the acl. See `Acl.name` for details. |

### `managedkafka.projects.locations.clusters.acls.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent cluster in which to create the acl. Structured like `projects/{project}/locations/{location}/clusters/{cluster}`. |
| `aclId` | query | string | yes | Required. The ID to use for the acl, which will become the final component of the acl's name. The structure of `acl_id` defines the Resource Pattern (resource_type, resource_name, pattern_type) of the acl. `acl_id` is structured like one of the following: For acls on the cluster: `cluster` For acls on a single resource within the cluster: `topic/{resource_name}` `consumerGroup/{resource_name}` `transactionalId/{resource_name}` For acls on all resources that match a prefix: `topicPrefixed/{resource_name}` `consumerGroupPrefixed/{resource_name}` `transactionalIdPrefixed/{resource_name}` For acls on all resources of a given type (i.e. the wildcard literal "\*"): `allTopics` (represents `topic/*`) `allConsumerGroups` (represents `consumerGroup/*`) `allTransactionalIds` (represents `transactionalId/*`) |

### `managedkafka.projects.locations.clusters.acls.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the acl to delete. Structured like: `projects/{project}/locations/{location}/clusters/{cluster}/acls/{acl_id}`. The structure of `acl_id` defines the Resource Pattern (resource_type, resource_name, pattern_type) of the acl. See `Acl.name` for details. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/clusters/{clustersId}/acls/{aclsId}`. |

### `managedkafka.projects.locations.clusters.acls.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the acl to return. Structured like: `projects/{project}/locations/{location}/clusters/{cluster}/acls/{acl_id}`. The structure of `acl_id` defines the Resource Pattern (resource_type, resource_name, pattern_type) of the acl. See `Acl.name` for details. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/clusters/{clustersId}/acls/{aclsId}`. |

### `managedkafka.projects.locations.clusters.acls.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent cluster whose acls are to be listed. Structured like `projects/{project}/locations/{location}/clusters/{cluster}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of acls to return. The service may return fewer than this value. If unset or zero, all acls for the parent is returned. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListAcls` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListAcls` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListAclsResponse`); pass its value as `pageToken`. |

### `managedkafka.projects.locations.clusters.acls.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The name for the acl. Represents a single Resource Pattern. Structured like: projects/{project}/locations/{location}/clusters/{cluster}/acls/{acl_id} The structure of `acl_id` defines the Resource Pattern (resource_type, resource_name, pattern_type) of the acl. `acl_id` is structured like one of the following: For acls on the cluster: `cluster` For acls on a single resource within the cluster: `topic/{resource_name}` `consumerGroup/{resource_name}` `transactionalId/{resource_name}` For acls on all resources that match a prefix: `topicPrefixed/{resource_name}` `consumerGroupPrefixed/{resource_name}` `transactionalIdPrefixed/{resource_name}` For acls on all resources of a given type (i.e. the wildcard literal "\*"): `allTopics` (represents `topic/*`) `allConsumerGroups` (represents `consumerGroup/*`) `allTransactionalIds` (represents `transactionalId/*`) Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/clusters/{clustersId}/acls/{aclsId}`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Field mask is used to specify the fields to be overwritten in the Acl resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. |

### `managedkafka.projects.locations.clusters.acls.removeAclEntry` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `acl` | path | string | yes | Required. The name of the acl to remove the acl entry from. Structured like: `projects/{project}/locations/{location}/clusters/{cluster}/acls/{acl_id}`. The structure of `acl_id` defines the Resource Pattern (resource_type, resource_name, pattern_type) of the acl. See `Acl.name` for details. |

### `managedkafka.projects.locations.clusters.consumerGroups.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the consumer group to delete. `projects/{project}/locations/{location}/clusters/{cluster}/consumerGroups/{consumerGroup}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/clusters/{clustersId}/consumerGroups/{consumerGroupsId}`. |

### `managedkafka.projects.locations.clusters.consumerGroups.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the consumer group whose configuration to return. `projects/{project}/locations/{location}/clusters/{cluster}/consumerGroups/{consumerGroup}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/clusters/{clustersId}/consumerGroups/{consumerGroupsId}`. |

### `managedkafka.projects.locations.clusters.consumerGroups.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent cluster whose consumer groups are to be listed. Structured like `projects/{project}/locations/{location}/clusters/{cluster}`. |
| `filter` | query | string | no | Optional. Filter expression for the result. Only supports filtering by topic name as a key in the `topics` map. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of consumer groups to return. The service may return fewer than this value. If unset or zero, all consumer groups for the parent is returned. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListConsumerGroups` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListConsumerGroups` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListConsumerGroupsResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | Optional. Specifies the view (BASIC or FULL) of the ConsumerGroup resource to be returned in the response. Defaults to FULL view. Values: `CONSUMER_GROUP_VIEW_UNSPECIFIED`, `CONSUMER_GROUP_VIEW_BASIC`, `CONSUMER_GROUP_VIEW_FULL`. |

### `managedkafka.projects.locations.clusters.consumerGroups.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The name of the consumer group. The `consumer_group` segment is used when connecting directly to the cluster. Structured like: projects/{project}/locations/{location}/clusters/{cluster}/consumerGroups/{consumer_group} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/clusters/{clustersId}/consumerGroups/{consumerGroupsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the ConsumerGroup resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. The mask is required and a value of \* will update all fields. |

### `managedkafka.projects.locations.clusters.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent region in which to create the cluster. Structured like `projects/{project}/locations/{location}`. |
| `clusterId` | query | string | yes | Required. The ID to use for the cluster, which will become the final component of the cluster's name. The ID must be 1-63 characters long, and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` to comply with RFC 1035. This value is structured like: `my-cluster-id`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID to avoid duplication of requests. If a request times out or fails, retrying with the same ID allows the server to recognize the previous attempt. For at least 60 minutes, the server ignores duplicate requests bearing the same ID. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID within 60 minutes of the last request, the server checks if an original operation with the same request ID was received. If so, the server ignores the second request. The request ID must be a valid UUID. A zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `managedkafka.projects.locations.clusters.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the cluster to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/clusters/{clustersId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID to avoid duplication of requests. If a request times out or fails, retrying with the same ID allows the server to recognize the previous attempt. For at least 60 minutes, the server ignores duplicate requests bearing the same ID. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID within 60 minutes of the last request, the server checks if an original operation with the same request ID was received. If so, the server ignores the second request. The request ID must be a valid UUID. A zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `managedkafka.projects.locations.clusters.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the cluster whose configuration to return. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/clusters/{clustersId}`. |
| `view` | query | string enum | no | Optional. Specifies the view of the Cluster resource to be returned. Defaults to CLUSTER_VIEW_BASIC. See the ClusterView enum for possible values. Values: `CLUSTER_VIEW_UNSPECIFIED`, `CLUSTER_VIEW_BASIC`, `CLUSTER_VIEW_FULL`. |

### `managedkafka.projects.locations.clusters.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent location whose clusters are to be listed. Structured like `projects/{project}/locations/{location}`. |
| `filter` | query | string | no | Optional. Filter expression for the result. |
| `orderBy` | query | string | no | Optional. Order by fields for the result. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of clusters to return. The service may return fewer than this value. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListClusters` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListClusters` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListClustersResponse`); pass its value as `pageToken`. |

### `managedkafka.projects.locations.clusters.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The name of the cluster. Structured like: projects/{project_number}/locations/{location}/clusters/{cluster_id} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/clusters/{clustersId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID to avoid duplication of requests. If a request times out or fails, retrying with the same ID allows the server to recognize the previous attempt. For at least 60 minutes, the server ignores duplicate requests bearing the same ID. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID within 60 minutes of the last request, the server checks if an original operation with the same request ID was received. If so, the server ignores the second request. The request ID must be a valid UUID. A zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the cluster resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. The mask is required and a value of \* will update all fields. |

### `managedkafka.projects.locations.clusters.topics.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent cluster in which to create the topic. Structured like `projects/{project}/locations/{location}/clusters/{cluster}`. |
| `topicId` | query | string | yes | Required. The ID to use for the topic, which will become the final component of the topic's name. This value is structured like: `my-topic-name`. |

### `managedkafka.projects.locations.clusters.topics.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the topic to delete. `projects/{project}/locations/{location}/clusters/{cluster}/topics/{topic}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/clusters/{clustersId}/topics/{topicsId}`. |

### `managedkafka.projects.locations.clusters.topics.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the topic whose configuration to return. Structured like: projects/{project}/locations/{location}/clusters/{cluster}/topics/{topic}. |

### `managedkafka.projects.locations.clusters.topics.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent cluster whose topics are to be listed. Structured like `projects/{project}/locations/{location}/clusters/{cluster}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of topics to return. The service may return fewer than this value. If unset or zero, all topics for the parent is returned. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListTopics` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListTopics` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListTopicsResponse`); pass its value as `pageToken`. |

### `managedkafka.projects.locations.clusters.topics.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The name of the topic. The `topic` segment is used when connecting directly to the cluster. Structured like: projects/{project}/locations/{location}/clusters/{cluster}/topics/{topic} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/clusters/{clustersId}/topics/{topicsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the Topic resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. The mask is required and a value of \* will update all fields. |

### `managedkafka.projects.locations.connectClusters.connectors.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent Connect cluster in which to create the connector. Structured like `projects/{project}/locations/{location}/connectClusters/{connect_cluster_id}`. |
| `connectorId` | query | string | yes | Required. The ID to use for the connector, which will become the final component of the connector's name. The ID must be 1-63 characters long, and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` to comply with RFC 1035. This value is structured like: `my-connector-id`. |

### `managedkafka.projects.locations.connectClusters.connectors.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the connector to delete. Structured like: projects/{project}/locations/{location}/connectClusters/{connectCluster}/connectors/{connector} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/connectClusters/{connectClustersId}/connectors/{connectorsId}`. |

### `managedkafka.projects.locations.connectClusters.connectors.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the connector whose configuration to return. Structured like: projects/{project}/locations/{location}/connectClusters/{connectCluster}/connectors/{connector} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/connectClusters/{connectClustersId}/connectors/{connectorsId}`. |

### `managedkafka.projects.locations.connectClusters.connectors.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent Connect cluster whose connectors are to be listed. Structured like `projects/{project}/locations/{location}/connectClusters/{connect_cluster_id}`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of connectors to return. The service may return fewer than this value. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListConnectors` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListConnectors` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListConnectorsResponse`); pass its value as `pageToken`. |

### `managedkafka.projects.locations.connectClusters.connectors.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The name of the connector. Structured like: projects/{project}/locations/{location}/connectClusters/{connect_cluster}/connectors/{connector} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/connectClusters/{connectClustersId}/connectors/{connectorsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the cluster resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. The mask is required and a value of \* will update all fields. |

### `managedkafka.projects.locations.connectClusters.connectors.pause` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the connector to pause. Structured like: projects/{project}/locations/{location}/connectClusters/{connectCluster}/connectors/{connector} |

### `managedkafka.projects.locations.connectClusters.connectors.restart` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the connector to restart. Structured like: projects/{project}/locations/{location}/connectClusters/{connectCluster}/connectors/{connector} |

### `managedkafka.projects.locations.connectClusters.connectors.resume` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the connector to pause. Structured like: projects/{project}/locations/{location}/connectClusters/{connectCluster}/connectors/{connector} |

### `managedkafka.projects.locations.connectClusters.connectors.stop` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the connector to stop. Structured like: projects/{project}/locations/{location}/connectClusters/{connectCluster}/connectors/{connector} |

### `managedkafka.projects.locations.connectClusters.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent project/location in which to create the Kafka Connect cluster. Structured like `projects/{project}/locations/{location}/`. |
| `connectClusterId` | query | string | yes | Required. The ID to use for the Connect cluster, which will become the final component of the cluster's name. The ID must be 1-63 characters long, and match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?` to comply with RFC 1035. This value is structured like: `my-cluster-id`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID to avoid duplication of requests. If a request times out or fails, retrying with the same ID allows the server to recognize the previous attempt. For at least 60 minutes, the server ignores duplicate requests bearing the same ID. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID within 60 minutes of the last request, the server checks if an original operation with the same request ID was received. If so, the server ignores the second request. The request ID must be a valid UUID. A zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `managedkafka.projects.locations.connectClusters.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Kafka Connect cluster to delete. Structured like `projects/{project}/locations/{location}/connectClusters/{connect_cluster_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/connectClusters/{connectClustersId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID to avoid duplication of requests. If a request times out or fails, retrying with the same ID allows the server to recognize the previous attempt. For at least 60 minutes, the server ignores duplicate requests bearing the same ID. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID within 60 minutes of the last request, the server checks if an original operation with the same request ID was received. If so, the server ignores the second request. The request ID must be a valid UUID. A zero UUID is not supported (00000000-0000-0000-0000-000000000000). |

### `managedkafka.projects.locations.connectClusters.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the Kafka Connect cluster whose configuration to return. Structured like `projects/{project}/locations/{location}/connectClusters/{connect_cluster_id}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/connectClusters/{connectClustersId}`. |

### `managedkafka.projects.locations.connectClusters.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent project/location whose Connect clusters are to be listed. Structured like `projects/{project}/locations/{location}`. |
| `filter` | query | string | no | Optional. Filter expression for the result. |
| `orderBy` | query | string | no | Optional. Order by fields for the result. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of Connect clusters to return. The service may return fewer than this value. If unspecified, server will pick an appropriate default. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListConnectClusters` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListConnectClusters` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListConnectClustersResponse`); pass its value as `pageToken`. |

### `managedkafka.projects.locations.connectClusters.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. The name of the Kafka Connect cluster. Structured like: projects/{project_number}/locations/{location}/connectClusters/{connect_cluster_id} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/connectClusters/{connectClustersId}`. |
| `requestId` | query | string | no | Optional. An optional request ID to identify requests. Specify a unique request ID to avoid duplication of requests. If a request times out or fails, retrying with the same ID allows the server to recognize the previous attempt. For at least 60 minutes, the server ignores duplicate requests bearing the same ID. For example, consider a situation where you make an initial request and the request times out. If you make the request again with the same request ID within 60 minutes of the last request, the server checks if an original operation with the same request ID was received. If so, the server ignores the second request. The request ID must be a valid UUID. A zero UUID is not supported (00000000-0000-0000-0000-000000000000). |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Field mask is used to specify the fields to be overwritten in the cluster resource by the update. The fields specified in the update_mask are relative to the resource, not the full request. A field will be overwritten if it is in the mask. The mask is required and a value of \* will update all fields. |

### `managedkafka.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `managedkafka.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `managedkafka.projects.locations.operations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be cancelled. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `managedkafka.projects.locations.operations.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource to be deleted. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `managedkafka.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `managedkafka.projects.locations.operations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation's parent resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |
| `filter` | query | string | no | The standard list filter. |
| `pageSize` | query | integer (int32) | no | The standard list page size. |
| `pageToken` | query | string | no | The standard list page token. In the REST JSON response the field is `nextPageToken` (`ListOperationsResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | When set to `true`, operations that are reachable are returned as normal, and those that are unreachable are returned in the ListOperationsResponse.unreachable field. This can only be `true` when reading across collections. For example, when `name` is set to `"projects/example/locations/-"`. This field is not supported by default and will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise in service or product specific documentation. (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.) The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes. |

### `managedkafka.projects.locations.schemaRegistries.compatibility.checkCompatibility` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the resource to check compatibility for. The format is either of following: \* projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/compatibility/subjects/\*/versions: Check compatibility with one or more versions of the specified subject. \* projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/compatibility/subjects/{subject}/versions/{version}: Check compatibility with a specific version of the subject. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/compatibility/{compatibilityId}`. (The description above is the Discovery text; the `flatPath` format is the route of this method; see Notes.) |

### `managedkafka.projects.locations.schemaRegistries.config.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of subject to delete the config for. The format is \* projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/config/{subject} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/config/{configId}`. |

### `managedkafka.projects.locations.schemaRegistries.config.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name to get the config for. It can be either of following: \* projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/config: Get config at global level. \* projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/config/{subject}: Get config for a specific subject. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/config/{configId}`. |
| `defaultToGlobal` | query | boolean | no | Optional. If true, the config will fall back to the config at the global level if no subject level config is found. |

### `managedkafka.projects.locations.schemaRegistries.config.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name to update the config for. It can be either of following: \* projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/config: Update config at global level. \* projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/config/{subject}: Update config for a specific subject. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/config/{configId}`. |

### `managedkafka.projects.locations.schemaRegistries.contexts.compatibility.checkCompatibility` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the resource to check compatibility for. The format is either of following: \* projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/compatibility/subjects/\*/versions: Check compatibility with one or more versions of the specified subject. \* projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/compatibility/subjects/{subject}/versions/{version}: Check compatibility with a specific version of the subject. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/contexts/{contextsId}/compatibility/{compatibilityId}`. (The description above is the Discovery text; the `flatPath` format is the route of this method; see Notes.) |

### `managedkafka.projects.locations.schemaRegistries.contexts.config.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of subject to delete the config for. The format is \* projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/config/{subject} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/contexts/{contextsId}/config/{configId}`. (The description above is the Discovery text; the `flatPath` format is the route of this method; see Notes.) |

### `managedkafka.projects.locations.schemaRegistries.contexts.config.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name to get the config for. It can be either of following: \* projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/config: Get config at global level. \* projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/config/{subject}: Get config for a specific subject. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/contexts/{contextsId}/config/{configId}`. (The description above is the Discovery text; the `flatPath` format is the route of this method; see Notes.) |
| `defaultToGlobal` | query | boolean | no | Optional. If true, the config will fall back to the config at the global level if no subject level config is found. |

### `managedkafka.projects.locations.schemaRegistries.contexts.config.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name to update the config for. It can be either of following: \* projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/config: Update config at global level. \* projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/config/{subject}: Update config for a specific subject. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/contexts/{contextsId}/config/{configId}`. (The description above is the Discovery text; the `flatPath` format is the route of this method; see Notes.) |

### `managedkafka.projects.locations.schemaRegistries.contexts.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the context to return. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/contexts/{contextsId}`. |

### `managedkafka.projects.locations.schemaRegistries.contexts.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent of the contexts. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}` |

### `managedkafka.projects.locations.schemaRegistries.contexts.mode.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of subject to delete the mode for. The format is \* projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/mode/{subject} \* projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/mode/{subject} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/contexts/{contextsId}/mode/{modeId}`. |

### `managedkafka.projects.locations.schemaRegistries.contexts.mode.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the mode. The format is \* projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/mode/{subject}: mode for a schema registry, or \* projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/mode/{subject}: mode for a specific subject in a specific context Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/contexts/{contextsId}/mode/{modeId}`. |

### `managedkafka.projects.locations.schemaRegistries.contexts.mode.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the mode. The format is \* projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/mode/{subject}: mode for a schema registry, or \* projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/mode/{subject}: mode for a specific subject in a specific context Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/contexts/{contextsId}/mode/{modeId}`. |

### `managedkafka.projects.locations.schemaRegistries.contexts.schemas.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the schema to return. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/schemas/ids/{schema}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/contexts/{contextsId}/schemas/{schemasId}`. (The description above is the Discovery text; the `flatPath` format is the route of this method; see Notes.) |
| `subject` | query | string | no | Optional. Used to limit the search for the schema ID to a specific subject, otherwise the schema ID will be searched for in all subjects in the given specified context. |

### `managedkafka.projects.locations.schemaRegistries.contexts.schemas.getSchema` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the schema to return. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/schemas/ids/{schema}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/contexts/{contextsId}/schemas/{schemasId}`. (The description above is the Discovery text; the `flatPath` format is the route of this method; see Notes.) |
| `subject` | query | string | no | Optional. Used to limit the search for the schema ID to a specific subject, otherwise the schema ID will be searched for in all subjects in the given specified context. |

### `managedkafka.projects.locations.schemaRegistries.contexts.schemas.subjects.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The schema resource whose associated subjects are to be listed. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/schemas/ids/{schema}` or `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/schemas/ids/{schema}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/contexts/{contextsId}/schemas/{schemasId}`. In the text, `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/schemas/ids/{schema}` names another route, not this method (see Notes). |
| `deleted` | query | boolean | no | Optional. If true, the response will include soft-deleted subjects. The default is false. |
| `subject` | query | string | no | Optional. The subject to filter the subjects by. |

### `managedkafka.projects.locations.schemaRegistries.contexts.schemas.types.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/contexts/{contextsId}`. The Discovery description reads "The parent schema registry whose schema types are to be listed. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}`"; in it, `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}` (route of `managedkafka.projects.locations.schemaRegistries.schemas.types.list`) names another route, not this method (see Notes). |

### `managedkafka.projects.locations.schemaRegistries.contexts.schemas.versions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The schema whose schema versions are to be listed. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/schemas/ids/{schema}` or `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/schemas/ids/{schema}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/contexts/{contextsId}/schemas/{schemasId}`. In the text, `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/schemas/ids/{schema}` names another route, not this method (see Notes). |
| `deleted` | query | boolean | no | Optional. If true, the response will include soft-deleted versions of the schema, even if the subject is soft-deleted. The default is false. |
| `subject` | query | string | no | Optional. The subject to filter the subjects by. |

### `managedkafka.projects.locations.schemaRegistries.contexts.subjects.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the subject to delete. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/subjects/{subject}` or `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/subjects/{subject}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/contexts/{contextsId}/subjects/{subjectsId}`. In the text, `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/subjects/{subject}` (route of `managedkafka.projects.locations.schemaRegistries.subjects.delete`) names another route, not this method (see Notes). |
| `permanent` | query | boolean | no | Optional. If true, the subject and all associated metadata including the schema ID will be deleted permanently. Otherwise, only the subject is soft-deleted. The default is false. Soft-deleted subjects can still be searched in ListSubjects API call with deleted=true query parameter. A soft-delete of a subject must be performed before a hard-delete. |

### `managedkafka.projects.locations.schemaRegistries.contexts.subjects.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent schema registry/context whose subjects are to be listed. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}` or `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/contexts/{contextsId}`. In the text, `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}` (route of `managedkafka.projects.locations.schemaRegistries.subjects.list`) names another route, not this method (see Notes). |
| `deleted` | query | boolean | no | Optional. If true, the response will include soft-deleted subjects. The default is false. |
| `subjectPrefix` | query | string | no | Optional. The context to filter the subjects by, in the format of `:.{context}:`. If unset, all subjects in the registry are returned. Set to empty string or add as '?subjectPrefix=' at the end of this request to list subjects in the default context. |

### `managedkafka.projects.locations.schemaRegistries.contexts.subjects.lookupVersion` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The subject to lookup the schema in. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/subjects/{subject}` or `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/subjects/{subject}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/contexts/{contextsId}/subjects/{subjectsId}`. In the text, `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/subjects/{subject}` (route of `managedkafka.projects.locations.schemaRegistries.subjects.lookupVersion`) names another route, not this method (see Notes). |

### `managedkafka.projects.locations.schemaRegistries.contexts.subjects.versions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The subject to create the version for. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/subjects/{subject}` or `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/subjects/{subject}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/contexts/{contextsId}/subjects/{subjectsId}`. In the text, `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/subjects/{subject}` (route of `managedkafka.projects.locations.schemaRegistries.subjects.versions.create`) names another route, not this method (see Notes). |

### `managedkafka.projects.locations.schemaRegistries.contexts.subjects.versions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the subject version to delete. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/subjects/{subject}/versions/{version}` or `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/subjects/{subject}/versions/{version}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/contexts/{contextsId}/subjects/{subjectsId}/versions/{versionsId}`. In the text, `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/subjects/{subject}/versions/{version}` (route of `managedkafka.projects.locations.schemaRegistries.subjects.versions.delete`) names another route, not this method (see Notes). |
| `permanent` | query | boolean | no | Optional. If true, both the version and the referenced schema ID will be permanently deleted. The default is false. If false, the version will be deleted but the schema ID will be retained. Soft-deleted versions can still be searched in ListVersions API call with deleted=true query parameter. A soft-delete of a version must be performed before a hard-delete. |

### `managedkafka.projects.locations.schemaRegistries.contexts.subjects.versions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the subject to return versions. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/subjects/{subject}/versions/{version}` or `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/subjects/{subject}/versions/{version}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/contexts/{contextsId}/subjects/{subjectsId}/versions/{versionsId}`. In the text, `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/subjects/{subject}/versions/{version}` (route of `managedkafka.projects.locations.schemaRegistries.subjects.versions.get`) names another route, not this method (see Notes). |
| `deleted` | query | boolean | no | Optional. If true, no matter if the subject/version is soft-deleted or not, it returns the version details. If false, it returns NOT_FOUND error if the subject/version is soft-deleted. The default is false. |

### `managedkafka.projects.locations.schemaRegistries.contexts.subjects.versions.getSchema` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the subject to return versions. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/subjects/{subject}/versions/{version}` or `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/subjects/{subject}/versions/{version}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/contexts/{contextsId}/subjects/{subjectsId}/versions/{versionsId}`. In the text, `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/subjects/{subject}/versions/{version}` (route of `managedkafka.projects.locations.schemaRegistries.subjects.versions.getSchema`) names another route, not this method (see Notes). |
| `deleted` | query | boolean | no | Optional. If true, no matter if the subject/version is soft-deleted or not, it returns the version details. If false, it returns NOT_FOUND error if the subject/version is soft-deleted. The default is false. |

### `managedkafka.projects.locations.schemaRegistries.contexts.subjects.versions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The subject whose versions are to be listed. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/subjects/{subject}` or `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/subjects/{subject}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/contexts/{contextsId}/subjects/{subjectsId}`. In the text, `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/subjects/{subject}` (route of `managedkafka.projects.locations.schemaRegistries.subjects.versions.list`) names another route, not this method (see Notes). |
| `deleted` | query | boolean | no | Optional. If true, the response will include soft-deleted versions of an active or soft-deleted subject. The default is false. |

### `managedkafka.projects.locations.schemaRegistries.contexts.subjects.versions.referencedby.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The version to list referenced by. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/subjects/{subject}/versions/{version}` or `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/subjects/{subject}/versions/{version}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/contexts/{contextsId}/subjects/{subjectsId}/versions/{versionsId}`. In the text, `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/subjects/{subject}/versions/{version}` (route of `managedkafka.projects.locations.schemaRegistries.subjects.versions.referencedby.list`) names another route, not this method (see Notes). |

### `managedkafka.projects.locations.schemaRegistries.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent whose schema registry instance is to be created. Structured like: `projects/{project}/locations/{location}` |

### `managedkafka.projects.locations.schemaRegistries.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the schema registry instance to delete. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}`. |

### `managedkafka.projects.locations.schemaRegistries.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the schema registry instance to return. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}`. |

### `managedkafka.projects.locations.schemaRegistries.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent whose schema registry instances are to be listed. Structured like: `projects/{project}/locations/{location}` |
| `view` | query | string enum | no | Optional. Specifies the view to return for the schema registry instances. If not specified, the default view is SCHEMA_REGISTRY_VIEW_BASIC. Values: `SCHEMA_REGISTRY_VIEW_UNSPECIFIED`, `SCHEMA_REGISTRY_VIEW_BASIC`, `SCHEMA_REGISTRY_VIEW_FULL`. `SCHEMA_REGISTRY_VIEW_UNSPECIFIED` defaults to `SCHEMA_REGISTRY_VIEW_BASIC`. |

### `managedkafka.projects.locations.schemaRegistries.mode.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of subject to delete the mode for. The format is \* projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/mode/{subject} \* projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/mode/{subject} Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/mode/{modeId}`. |

### `managedkafka.projects.locations.schemaRegistries.mode.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the mode. The format is \* projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/mode/{subject}: mode for a schema registry, or \* projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/mode/{subject}: mode for a specific subject in a specific context Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/mode/{modeId}`. |

### `managedkafka.projects.locations.schemaRegistries.mode.update` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the mode. The format is \* projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/mode/{subject}: mode for a schema registry, or \* projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/mode/{subject}: mode for a specific subject in a specific context Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/mode/{modeId}`. |

### `managedkafka.projects.locations.schemaRegistries.schemas.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the schema to return. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/schemas/ids/{schema}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/schemas/{schemasId}`. |
| `subject` | query | string | no | Optional. Used to limit the search for the schema ID to a specific subject, otherwise the schema ID will be searched for in all subjects in the given specified context. |

### `managedkafka.projects.locations.schemaRegistries.schemas.getSchema` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the schema to return. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/schemas/ids/{schema}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/schemas/{schemasId}`. |
| `subject` | query | string | no | Optional. Used to limit the search for the schema ID to a specific subject, otherwise the schema ID will be searched for in all subjects in the given specified context. |

### `managedkafka.projects.locations.schemaRegistries.schemas.subjects.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The schema resource whose associated subjects are to be listed. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/schemas/ids/{schema}` or `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/schemas/ids/{schema}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/schemas/{schemasId}`. In the text, `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/schemas/ids/{schema}` names another route, not this method (see Notes). |
| `deleted` | query | boolean | no | Optional. If true, the response will include soft-deleted subjects. The default is false. |
| `subject` | query | string | no | Optional. The subject to filter the subjects by. |

### `managedkafka.projects.locations.schemaRegistries.schemas.types.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent schema registry whose schema types are to be listed. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}`. |

### `managedkafka.projects.locations.schemaRegistries.schemas.versions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The schema whose schema versions are to be listed. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/schemas/ids/{schema}` or `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/schemas/ids/{schema}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/schemas/{schemasId}`. In the text, `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/schemas/ids/{schema}` names another route, not this method (see Notes). |
| `deleted` | query | boolean | no | Optional. If true, the response will include soft-deleted versions of the schema, even if the subject is soft-deleted. The default is false. |
| `subject` | query | string | no | Optional. The subject to filter the subjects by. |

### `managedkafka.projects.locations.schemaRegistries.subjects.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the subject to delete. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/subjects/{subject}` or `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/subjects/{subject}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/subjects/{subjectsId}`. In the text, `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/subjects/{subject}` (route of `managedkafka.projects.locations.schemaRegistries.contexts.subjects.delete`) names another route, not this method (see Notes). |
| `permanent` | query | boolean | no | Optional. If true, the subject and all associated metadata including the schema ID will be deleted permanently. Otherwise, only the subject is soft-deleted. The default is false. Soft-deleted subjects can still be searched in ListSubjects API call with deleted=true query parameter. A soft-delete of a subject must be performed before a hard-delete. |

### `managedkafka.projects.locations.schemaRegistries.subjects.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent schema registry/context whose subjects are to be listed. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}` or `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}`. In the text, `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}` (route of `managedkafka.projects.locations.schemaRegistries.contexts.subjects.list`) names another route, not this method (see Notes). |
| `deleted` | query | boolean | no | Optional. If true, the response will include soft-deleted subjects. The default is false. |
| `subjectPrefix` | query | string | no | Optional. The context to filter the subjects by, in the format of `:.{context}:`. If unset, all subjects in the registry are returned. Set to empty string or add as '?subjectPrefix=' at the end of this request to list subjects in the default context. |

### `managedkafka.projects.locations.schemaRegistries.subjects.lookupVersion` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The subject to lookup the schema in. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/subjects/{subject}` or `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/subjects/{subject}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/subjects/{subjectsId}`. In the text, `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/subjects/{subject}` (route of `managedkafka.projects.locations.schemaRegistries.contexts.subjects.lookupVersion`) names another route, not this method (see Notes). |

### `managedkafka.projects.locations.schemaRegistries.subjects.versions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The subject to create the version for. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/subjects/{subject}` or `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/subjects/{subject}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/subjects/{subjectsId}`. In the text, `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/subjects/{subject}` (route of `managedkafka.projects.locations.schemaRegistries.contexts.subjects.versions.create`) names another route, not this method (see Notes). |

### `managedkafka.projects.locations.schemaRegistries.subjects.versions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the subject version to delete. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/subjects/{subject}/versions/{version}` or `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/subjects/{subject}/versions/{version}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/subjects/{subjectsId}/versions/{versionsId}`. In the text, `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/subjects/{subject}/versions/{version}` (route of `managedkafka.projects.locations.schemaRegistries.contexts.subjects.versions.delete`) names another route, not this method (see Notes). |
| `permanent` | query | boolean | no | Optional. If true, both the version and the referenced schema ID will be permanently deleted. The default is false. If false, the version will be deleted but the schema ID will be retained. Soft-deleted versions can still be searched in ListVersions API call with deleted=true query parameter. A soft-delete of a version must be performed before a hard-delete. |

### `managedkafka.projects.locations.schemaRegistries.subjects.versions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the subject to return versions. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/subjects/{subject}/versions/{version}` or `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/subjects/{subject}/versions/{version}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/subjects/{subjectsId}/versions/{versionsId}`. In the text, `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/subjects/{subject}/versions/{version}` (route of `managedkafka.projects.locations.schemaRegistries.contexts.subjects.versions.get`) names another route, not this method (see Notes). |
| `deleted` | query | boolean | no | Optional. If true, no matter if the subject/version is soft-deleted or not, it returns the version details. If false, it returns NOT_FOUND error if the subject/version is soft-deleted. The default is false. |

### `managedkafka.projects.locations.schemaRegistries.subjects.versions.getSchema` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the subject to return versions. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/subjects/{subject}/versions/{version}` or `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/subjects/{subject}/versions/{version}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/subjects/{subjectsId}/versions/{versionsId}`. In the text, `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/subjects/{subject}/versions/{version}` (route of `managedkafka.projects.locations.schemaRegistries.contexts.subjects.versions.getSchema`) names another route, not this method (see Notes). |
| `deleted` | query | boolean | no | Optional. If true, no matter if the subject/version is soft-deleted or not, it returns the version details. If false, it returns NOT_FOUND error if the subject/version is soft-deleted. The default is false. |

### `managedkafka.projects.locations.schemaRegistries.subjects.versions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The subject whose versions are to be listed. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/subjects/{subject}` or `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/subjects/{subject}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/subjects/{subjectsId}`. In the text, `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/subjects/{subject}` (route of `managedkafka.projects.locations.schemaRegistries.contexts.subjects.versions.list`) names another route, not this method (see Notes). |
| `deleted` | query | boolean | no | Optional. If true, the response will include soft-deleted versions of an active or soft-deleted subject. The default is false. |

### `managedkafka.projects.locations.schemaRegistries.subjects.versions.referencedby.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The version to list referenced by. Structured like: `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/subjects/{subject}/versions/{version}` or `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/subjects/{subject}/versions/{version}` Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/schemaRegistries/{schemaRegistriesId}/subjects/{subjectsId}/versions/{versionsId}`. In the text, `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/contexts/{context}/subjects/{subject}/versions/{version}` (route of `managedkafka.projects.locations.schemaRegistries.contexts.subjects.versions.referencedby.list`) names another route, not this method (see Notes). |

## Notes

- Generated from the Discovery document(s) v1 of `managedkafka` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/managedkafka.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261105) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/managedkafka.v1.json). Resources on this page: projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/managedkafka/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `managedkafka.projects.locations.clusters.topics.create` is "Creates a new topic in a given project and location.", but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+/clusters/[^/]+$`, so a call covers only that parent; the summary of this method on this page names that parent.
- Corrected from the Discovery document: the description of `name` in `managedkafka.projects.locations.schemaRegistries.contexts.config.delete` gives the resource name format `projects/{project}/locations/{location}/schemaRegistries/{schema_registry}/config/{subject}`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/schemaRegistries/[^/]+/contexts/[^/]+/config/.*$`; a value must match the pattern to reach the route.
- Regional endpoints: the Discovery document (`managedkafka` v1, revision 20261105) also lists 42 endpoints of the form `https://managedkafka.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `australia-southeast1`, `australia-southeast2`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `southamerica-east1`, `southamerica-west1`, `us-central1`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`. The method URLs above use the global host `https://managedkafka.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://managedkafka.africa-south1.rep.googleapis.com/`) and keep the path.
- Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method's `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise".
- Path variables whose description gives a resource-name format with a different shape from the route taken by the method (for example without `contexts/{context}`) are quoted from the Discovery description as is; the format of the route that the method's URL takes is the `flatPath` one in the same cell. The Discovery documents are under Source.
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Added to the Discovery description: the `pageToken` rows of 8 methods (`managedkafka.projects.locations.clusters.acls.list` … `managedkafka.projects.locations.operations.list`) end with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Source: https://managedkafka.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
