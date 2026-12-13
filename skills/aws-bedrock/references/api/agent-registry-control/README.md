# Agent Registry Control API (agent-registry-control)

| Name | Description | Path |
|---|---|---|
| `AssociatePublisher` | Associate a registry record with a publisher and assign the record a public identifier under the publisher's domain. | [operations-1.md](operations-1.md#associatepublisher) |
| `CreatePublisher` | Create a publisher for a domain you control. | [operations-1.md](operations-1.md#createpublisher) |
| `CreateRegistry` | Creates a new registry, a catalog that organizes registry records and defines their discovery authorization and record ... | [operations-1.md](operations-1.md#createregistry) |
| `CreateRegistryRecord` | Creates a registry record within a registry. | [operations-1.md](operations-1.md#createregistryrecord) |
| `DeletePublisher` | Delete a publisher. | [operations-1.md](operations-1.md#deletepublisher) |
| `DeleteRegistry` | Deletes a registry. | [operations-1.md](operations-1.md#deleteregistry) |
| `DeleteRegistryRecord` | Deletes a registry record | [operations-1.md](operations-1.md#deleteregistryrecord) |
| `DisassociatePublisher` | Remove a registry record's publisher association and release its public identifier. | [operations-1.md](operations-1.md#disassociatepublisher) |
| `GetPublisher` | Get a publisher, including its verification status and the DNS challenge for its domain. | [operations-1.md](operations-1.md#getpublisher) |
| `GetRegistry` | Gets a registry by identifier (ARN or ID) | [operations-1.md](operations-1.md#getregistry) |
| `GetRegistryRecord` | Retrieves the details of a registry record. | [operations-1.md](operations-1.md#getregistryrecord) |
| `ListPublisherAssociations` | List the registry record associations your account created. | [operations-1.md](operations-1.md#listpublisherassociations) |
| `ListPublishers` | List the publishers your account owns, followed by the ACTIVE publishers shared with your account. | [operations-1.md](operations-1.md#listpublishers) |
| `ListRegistries` | Lists the registries in the caller's account and Region, with optional filtering by status and discovery authorizer type | [operations-1.md](operations-1.md#listregistries) |
| `ListRegistryRecords` | Lists the registry records within a registry, with optional filtering by name, status, and record type | [operations-1.md](operations-1.md#listregistryrecords) |
| `ListTagsForResource` | Lists the tags associated with the specified Amazon Web Services Agent Registry resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `SubmitRegistryRecordForApproval` | Submits a DRAFT registry record for approval, moving it into the registry's approval workflow. | [operations-1.md](operations-1.md#submitregistryrecordforapproval) |
| `TagResource` | Adds or overwrites one or more tags for the specified Amazon Web Services Agent Registry resource. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes one or more tags from the specified Amazon Web Services Agent Registry resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdatePublisherAssociationApprovalStatus` | Record the curator's decision (APPROVED or REJECTED) on a registry record's publisher association. | [operations-1.md](operations-1.md#updatepublisherassociationapprovalstatus) |
| `UpdateRegistry` | Updates an existing registry. | [operations-1.md](operations-1.md#updateregistry) |
| `UpdateRegistryRecord` | Updates a registry record. | [operations-1.md](operations-1.md#updateregistryrecord) |
| `UpdateRegistryRecordStatus` | Updates the status of a registry record as part of the registry's curation workflow, for example to approve or reject a ... | [operations-1.md](operations-1.md#updateregistryrecordstatus) |
| `ValidatePublisher` | Restart domain verification for a publisher in FAILED or SUSPENDED. | [operations-1.md](operations-1.md#validatepublisher) |
| Data types | Structures, unions, enums and errors referenced by the operations of `agent-registry-control`. | [shapes-1.md](shapes-1.md) |
