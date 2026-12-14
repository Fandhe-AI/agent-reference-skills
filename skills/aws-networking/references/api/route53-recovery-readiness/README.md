# AWS Route53 Recovery Readiness API (route53-recovery-readiness)

| Name | Description | Path |
|---|---|---|
| `CreateCell` | Creates a cell in an account. | [operations-1.md](operations-1.md#createcell) |
| `CreateCrossAccountAuthorization` | Creates a cross-account readiness authorization. | [operations-1.md](operations-1.md#createcrossaccountauthorization) |
| `CreateReadinessCheck` | Creates a readiness check in an account. | [operations-1.md](operations-1.md#createreadinesscheck) |
| `CreateRecoveryGroup` | Creates a recovery group in an account. | [operations-1.md](operations-1.md#createrecoverygroup) |
| `CreateResourceSet` | Creates a resource set. | [operations-1.md](operations-1.md#createresourceset) |
| `DeleteCell` | Delete a cell. | [operations-1.md](operations-1.md#deletecell) |
| `DeleteCrossAccountAuthorization` | Deletes cross account readiness authorization. | [operations-1.md](operations-1.md#deletecrossaccountauthorization) |
| `DeleteReadinessCheck` | Deletes a readiness check. | [operations-1.md](operations-1.md#deletereadinesscheck) |
| `DeleteRecoveryGroup` | Deletes a recovery group. | [operations-1.md](operations-1.md#deleterecoverygroup) |
| `DeleteResourceSet` | Deletes a resource set. | [operations-1.md](operations-1.md#deleteresourceset) |
| `GetArchitectureRecommendations` | Gets recommendations about architecture designs for improving resiliency for an application, based on a recovery group. | [operations-1.md](operations-1.md#getarchitecturerecommendations) |
| `GetCell` | Gets information about a cell including cell name, cell Amazon Resource Name (ARN), ARNs of nested cells for this cell, ... | [operations-1.md](operations-1.md#getcell) |
| `GetCellReadinessSummary` | Gets readiness for a cell. | [operations-1.md](operations-1.md#getcellreadinesssummary) |
| `GetReadinessCheck` | Gets details about a readiness check. | [operations-1.md](operations-1.md#getreadinesscheck) |
| `GetReadinessCheckResourceStatus` | Gets individual readiness status for a readiness check. | [operations-1.md](operations-1.md#getreadinesscheckresourcestatus) |
| `GetReadinessCheckStatus` | Gets the readiness status for an individual readiness check. | [operations-1.md](operations-1.md#getreadinesscheckstatus) |
| `GetRecoveryGroup` | Gets details about a recovery group, including a list of the cells that are included in it. | [operations-1.md](operations-1.md#getrecoverygroup) |
| `GetRecoveryGroupReadinessSummary` | Displays a summary of information about a recovery group's readiness status. | [operations-1.md](operations-1.md#getrecoverygroupreadinesssummary) |
| `GetResourceSet` | Displays the details about a resource set, including a list of the resources in the set. | [operations-1.md](operations-1.md#getresourceset) |
| `ListCells` | Lists the cells for an account. | [operations-1.md](operations-1.md#listcells) |
| `ListCrossAccountAuthorizations` | Lists the cross-account readiness authorizations that are in place for an account. | [operations-1.md](operations-1.md#listcrossaccountauthorizations) |
| `ListReadinessChecks` | Lists the readiness checks for an account. | [operations-1.md](operations-1.md#listreadinesschecks) |
| `ListRecoveryGroups` | Lists the recovery groups in an account. | [operations-1.md](operations-1.md#listrecoverygroups) |
| `ListResourceSets` | Lists the resource sets in an account. | [operations-1.md](operations-1.md#listresourcesets) |
| `ListRules` | Lists all readiness rules, or lists the readiness rules for a specific resource type. | [operations-1.md](operations-1.md#listrules) |
| `ListTagsForResources` | Lists the tags for a resource. | [operations-1.md](operations-1.md#listtagsforresources) |
| `TagResource` | Adds a tag to a resource. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes a tag from a resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateCell` | Updates a cell to replace the list of nested cells with a new list of nested cells. | [operations-1.md](operations-1.md#updatecell) |
| `UpdateReadinessCheck` | Updates a readiness check. | [operations-1.md](operations-1.md#updatereadinesscheck) |
| `UpdateRecoveryGroup` | Updates a recovery group. | [operations-1.md](operations-1.md#updaterecoverygroup) |
| `UpdateResourceSet` | Updates a resource set. | [operations-1.md](operations-1.md#updateresourceset) |
| Data types | Structures, unions, enums and errors referenced by the operations of `route53-recovery-readiness`. | [shapes-1.md](shapes-1.md) |
