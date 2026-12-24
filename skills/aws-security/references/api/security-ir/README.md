# Security Incident Response API (security-ir)

| Name | Description | Path |
|---|---|---|
| `BatchGetMemberAccountDetails` | Provides information on whether the supplied account IDs are associated with a membership. | [operations-1.md](operations-1.md#batchgetmemberaccountdetails) |
| `CancelMembership` | Cancels an existing membership. | [operations-1.md](operations-1.md#cancelmembership) |
| `CloseCase` | Closes an existing case. | [operations-1.md](operations-1.md#closecase) |
| `CreateCase` | Creates a new case. | [operations-1.md](operations-1.md#createcase) |
| `CreateCaseComment` | Adds a comment to an existing case. | [operations-1.md](operations-1.md#createcasecomment) |
| `CreateMembership` | Creates a new membership. | [operations-1.md](operations-1.md#createmembership) |
| `GetCase` | Returns the attributes of a case. | [operations-1.md](operations-1.md#getcase) |
| `GetCaseAttachmentDownloadUrl` | Returns a Pre-Signed URL for downloading attachments from a case. | [operations-1.md](operations-1.md#getcaseattachmentdownloadurl) |
| `GetCaseAttachmentUploadUrl` | Uploads an attachment to a case. | [operations-1.md](operations-1.md#getcaseattachmentuploadurl) |
| `GetFindingMetrics` | Returns finding-lifecycle metrics for a membership over a specified date range. | [operations-1.md](operations-1.md#getfindingmetrics) |
| `GetMembership` | Returns the attributes of a membership. | [operations-1.md](operations-1.md#getmembership) |
| `ListCaseEdits` | Views the case history for edits made to a designated case. | [operations-1.md](operations-1.md#listcaseedits) |
| `ListCases` | Lists all cases the requester has access to. | [operations-1.md](operations-1.md#listcases) |
| `ListComments` | Returns comments for a designated case. | [operations-1.md](operations-1.md#listcomments) |
| `ListInvestigations` | Lists all investigations associated with cases that the requester has access to. | [operations-1.md](operations-1.md#listinvestigations) |
| `ListMemberships` | Returns the memberships that the calling principal can access. | [operations-1.md](operations-1.md#listmemberships) |
| `ListTagsForResource` | Returns currently configured tags on a resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `SendFeedback` | Submits feedback about an investigation action or result. | [operations-1.md](operations-1.md#sendfeedback) |
| `TagResource` | Adds a tag(s) to a designated resource. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes a tag(s) from a designate resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateCase` | Updates an existing case. | [operations-1.md](operations-1.md#updatecase) |
| `UpdateCaseComment` | Updates an existing case comment. | [operations-1.md](operations-1.md#updatecasecomment) |
| `UpdateCaseStatus` | Updates the state transitions for a designated cases. | [operations-1.md](operations-1.md#updatecasestatus) |
| `UpdateMembership` | Updates membership configuration. | [operations-1.md](operations-1.md#updatemembership) |
| `UpdateResolverType` | Updates the resolver type for a case. | [operations-1.md](operations-1.md#updateresolvertype) |
| Data types | Structures, unions, enums and errors referenced by the operations of `security-ir`. | [shapes-1.md](shapes-1.md) |
