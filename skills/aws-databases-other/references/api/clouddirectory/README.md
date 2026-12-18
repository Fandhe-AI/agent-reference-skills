# Amazon CloudDirectory API (clouddirectory)

| Name | Description | Path |
|---|---|---|
| `AddFacetToObject` | Adds a new Facet to an object. | [operations-1.md](operations-1.md#addfacettoobject) |
| `ApplySchema` | Copies the input published schema, at the specified version, into the Directory with the same name and version as that ... | [operations-1.md](operations-1.md#applyschema) |
| `AttachObject` | Attaches an existing object to another object. | [operations-1.md](operations-1.md#attachobject) |
| `AttachPolicy` | Attaches a policy object to a regular object. | [operations-1.md](operations-1.md#attachpolicy) |
| `AttachToIndex` | Attaches the specified object to the specified index. | [operations-1.md](operations-1.md#attachtoindex) |
| `AttachTypedLink` | Attaches a typed link to a specified source and target object. | [operations-1.md](operations-1.md#attachtypedlink) |
| `BatchRead` | Performs all the read operations in a batch. | [operations-1.md](operations-1.md#batchread) |
| `BatchWrite` | Performs all the write operations in a batch. | [operations-1.md](operations-1.md#batchwrite) |
| `CreateDirectory` | Creates a Directory by copying the published schema into the directory. | [operations-1.md](operations-1.md#createdirectory) |
| `CreateFacet` | Creates a new Facet in a schema. | [operations-1.md](operations-1.md#createfacet) |
| `CreateIndex` | Creates an index object. | [operations-1.md](operations-1.md#createindex) |
| `CreateObject` | Creates an object in a Directory. | [operations-1.md](operations-1.md#createobject) |
| `CreateSchema` | Creates a new schema in a development state. | [operations-1.md](operations-1.md#createschema) |
| `CreateTypedLinkFacet` | Creates a TypedLinkFacet. | [operations-1.md](operations-1.md#createtypedlinkfacet) |
| `DeleteDirectory` | Deletes a directory. | [operations-1.md](operations-1.md#deletedirectory) |
| `DeleteFacet` | Deletes a given Facet. | [operations-1.md](operations-1.md#deletefacet) |
| `DeleteObject` | Deletes an object and its associated attributes. | [operations-1.md](operations-1.md#deleteobject) |
| `DeleteSchema` | Deletes a given schema. | [operations-1.md](operations-1.md#deleteschema) |
| `DeleteTypedLinkFacet` | Deletes a TypedLinkFacet. | [operations-1.md](operations-1.md#deletetypedlinkfacet) |
| `DetachFromIndex` | Detaches the specified object from the specified index. | [operations-1.md](operations-1.md#detachfromindex) |
| `DetachObject` | Detaches a given object from the parent object. | [operations-1.md](operations-1.md#detachobject) |
| `DetachPolicy` | Detaches a policy from an object. | [operations-1.md](operations-1.md#detachpolicy) |
| `DetachTypedLink` | Detaches a typed link from a specified source and target object. | [operations-1.md](operations-1.md#detachtypedlink) |
| `DisableDirectory` | Disables the specified directory. | [operations-1.md](operations-1.md#disabledirectory) |
| `EnableDirectory` | Enables the specified directory. | [operations-1.md](operations-1.md#enabledirectory) |
| `GetAppliedSchemaVersion` | Returns current applied schema version ARN, including the minor version in use. | [operations-1.md](operations-1.md#getappliedschemaversion) |
| `GetDirectory` | Retrieves metadata about a directory. | [operations-1.md](operations-1.md#getdirectory) |
| `GetFacet` | Gets details of the Facet, such as facet name, attributes, Rules, or `ObjectType`. | [operations-1.md](operations-1.md#getfacet) |
| `GetLinkAttributes` | Retrieves attributes that are associated with a typed link. | [operations-1.md](operations-1.md#getlinkattributes) |
| `GetObjectAttributes` | Retrieves attributes within a facet that are associated with an object. | [operations-1.md](operations-1.md#getobjectattributes) |
| `GetObjectInformation` | Retrieves metadata about an object. | [operations-1.md](operations-1.md#getobjectinformation) |
| `GetSchemaAsJson` | Retrieves a JSON representation of the schema. | [operations-1.md](operations-1.md#getschemaasjson) |
| `GetTypedLinkFacetInformation` | Returns the identity attribute order for a specific TypedLinkFacet. | [operations-1.md](operations-1.md#gettypedlinkfacetinformation) |
| `ListAppliedSchemaArns` | Lists schema major versions applied to a directory. | [operations-1.md](operations-1.md#listappliedschemaarns) |
| `ListAttachedIndices` | Lists indices attached to the specified object. | [operations-1.md](operations-1.md#listattachedindices) |
| `ListDevelopmentSchemaArns` | Retrieves each Amazon Resource Name (ARN) of schemas in the development state. | [operations-2.md](operations-2.md#listdevelopmentschemaarns) |
| `ListDirectories` | Lists directories created within an account. | [operations-2.md](operations-2.md#listdirectories) |
| `ListFacetAttributes` | Retrieves attributes attached to the facet. | [operations-2.md](operations-2.md#listfacetattributes) |
| `ListFacetNames` | Retrieves the names of facets that exist in a schema. | [operations-2.md](operations-2.md#listfacetnames) |
| `ListIncomingTypedLinks` | Returns a paginated list of all the incoming TypedLinkSpecifier information for an object. | [operations-2.md](operations-2.md#listincomingtypedlinks) |
| `ListIndex` | Lists objects attached to the specified index. | [operations-2.md](operations-2.md#listindex) |
| `ListManagedSchemaArns` | Lists the major version families of each managed schema. | [operations-2.md](operations-2.md#listmanagedschemaarns) |
| `ListObjectAttributes` | Lists all attributes that are associated with an object. | [operations-2.md](operations-2.md#listobjectattributes) |
| `ListObjectChildren` | Returns a paginated list of child objects that are associated with a given object. | [operations-2.md](operations-2.md#listobjectchildren) |
| `ListObjectParentPaths` | Retrieves all available parent paths for any object type such as node, leaf node, policy node, and index node objects. | [operations-2.md](operations-2.md#listobjectparentpaths) |
| `ListObjectParents` | Lists parent objects that are associated with a given object in pagination fashion. | [operations-2.md](operations-2.md#listobjectparents) |
| `ListObjectPolicies` | Returns policies attached to an object in pagination fashion. | [operations-2.md](operations-2.md#listobjectpolicies) |
| `ListOutgoingTypedLinks` | Returns a paginated list of all the outgoing TypedLinkSpecifier information for an object. | [operations-2.md](operations-2.md#listoutgoingtypedlinks) |
| `ListPolicyAttachments` | Returns all of the `ObjectIdentifiers` to which a given policy is attached. | [operations-2.md](operations-2.md#listpolicyattachments) |
| `ListPublishedSchemaArns` | Lists the major version families of each published schema. | [operations-2.md](operations-2.md#listpublishedschemaarns) |
| `ListTagsForResource` | Returns tags for a resource. | [operations-2.md](operations-2.md#listtagsforresource) |
| `ListTypedLinkFacetAttributes` | Returns a paginated list of all attribute definitions for a particular TypedLinkFacet. | [operations-2.md](operations-2.md#listtypedlinkfacetattributes) |
| `ListTypedLinkFacetNames` | Returns a paginated list of `TypedLink` facet names for a particular schema. | [operations-2.md](operations-2.md#listtypedlinkfacetnames) |
| `LookupPolicy` | Lists all policies from the root of the Directory to the object specified. | [operations-2.md](operations-2.md#lookuppolicy) |
| `PublishSchema` | Publishes a development schema with a major version and a recommended minor version. | [operations-2.md](operations-2.md#publishschema) |
| `PutSchemaFromJson` | Allows a schema to be updated using JSON upload. | [operations-2.md](operations-2.md#putschemafromjson) |
| `RemoveFacetFromObject` | Removes the specified facet from the specified object. | [operations-2.md](operations-2.md#removefacetfromobject) |
| `TagResource` | An API operation for adding tags to a resource. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | An API operation for removing tags from a resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateFacet` | Does the following: | [operations-2.md](operations-2.md#updatefacet) |
| `UpdateLinkAttributes` | Updates a given typed link’s attributes. | [operations-2.md](operations-2.md#updatelinkattributes) |
| `UpdateObjectAttributes` | Updates a given object's attributes. | [operations-2.md](operations-2.md#updateobjectattributes) |
| `UpdateSchema` | Updates the schema name with a new name. | [operations-2.md](operations-2.md#updateschema) |
| `UpdateTypedLinkFacet` | Updates a TypedLinkFacet. | [operations-2.md](operations-2.md#updatetypedlinkfacet) |
| `UpgradeAppliedSchema` | Upgrades a single directory in-place using the `PublishedSchemaArn` with schema updates found in `MinorVersion`. | [operations-2.md](operations-2.md#upgradeappliedschema) |
| `UpgradePublishedSchema` | Upgrades a published schema under a new minor version revision using the current contents of `DevelopmentSchemaArn`. | [operations-2.md](operations-2.md#upgradepublishedschema) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `clouddirectory`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `clouddirectory`. | [shapes-2.md](shapes-2.md) |

## Notes

- Availability: the model description of the service `AmazonCloudDirectory_20170111` says "Amazon Cloud Directory is no longer open to new customers and will reach end of support on July 24, 2027. For alternatives to Amazon Cloud Directory, explore [Amazon DynamoDB](https://aws.amazon.com/dynamodb/) and [Amazon Neptune](https://aws.amazon.com/neptune/). If you need help choosing the right alternative for your use case, or for any other questions, contact [AWS Support](https://aws.amazon.com/support/)." (Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/clouddirectory/service/2017-01-11/clouddirectory-2017-01-11.json).
