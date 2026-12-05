# identity-center-scim

| Name | Description | Path |
| --- | --- | --- |
| Limitations from SCIM specification | The IAM Identity Center SCIM implementation supports only a subset of the SCIM specifications. | [limitations.md](./limitations.md) |
| CreateGroup | Groups can be created through a POST request to the /Groups endpoint with the body containing the information of the group. | [creategroup.md](./creategroup.md) |
| CreateUser | You can create new users from a POST request using the IAM Identity Center SCIM implementation /Users endpoint. | [createuser.md](./createuser.md) |
| DeleteGroup | The DELETE request is also available for the /Groups endpoint to delete existing groups using the value of the id. | [deletegroup.md](./deletegroup.md) |
| DeleteUser | A user can be deleted by making a DELETE request to the /Users endpoint with an existing user ID. | [deleteuser.md](./deleteuser.md) |
| GetGroup | Information about an existing group can be retrieved by making a request to the /Groups endpoint with the group ID. | [getgroup.md](./getgroup.md) |
| GetSchema | Information about supported SCIM schemas can be retrieved by making a request to the /Schemas endpoint. | [getschema.md](./getschema.md) |
| GetUser | Existing users can be retrieved by making a GET request to the IAM Identity Center SCIM implementation /Users endpoint with a user ID. | [getuser.md](./getuser.md) |
| ListGroups | You can use the /Groups endpoint to filter queries on a list of existing groups by making a GET request with additional filter information. | [listgroups.md](./listgroups.md) |
| ListResourceTypes | Information about supported resource types can be retrieved by making a request to the /ResourceTypes endpoint. | [listresourcetypes.md](./listresourcetypes.md) |
| ListSchemas | Information about supported SCIM schemas can be retrieved by making a request to the /Schemas endpoint. | [listschemas.md](./listschemas.md) |
| ListUsers | This endpoint provides the ability to perform filter queries on an existing list of users through a GET request to /Users by inserting additional filters. | [listusers.md](./listusers.md) |
| PatchGroup | Existing groups can be updated by calling upon the PATCH operation to replace specific attribute values. | [patchgroup.md](./patchgroup.md) |
| PatchUser | The /Users endpoint allows a PATCH request to be made for partial changes to an existing user. | [patchuser.md](./patchuser.md) |
| PutUser | An existing user can be overwritten by making a PUT request to the /Users endpoint with the user ID. | [putuser.md](./putuser.md) |
| ServiceProviderConfig | You can use the /ServiceProviderConfig endpoint for GET requests to view additional information about the IAM Identity Center SCIM implementation. | [serviceproviderconfig.md](./serviceproviderconfig.md) |
