---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_qapps.html
---

# Amazon Q Business Q Apps IAM actions, resources and condition keys (`qapps`)

## Signature / Usage

Use `qapps:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `qapps` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `qapps:AssociateLibraryItemReview` | Grants permission to associate a library item review in the Q Business application environment | Write | qapp\* | `aws:ResourceTag/${TagKey}`, `qapps:AppIsPublished`, `qapps:UserIsAppOwner` |
| `qapps:AssociateQAppWithUser` | Grants permission to associate Q App with a user in the Q Business application environment | Write | application, qapp | `qapps:AppIsPublished`, `qapps:UserIsAppOwner`, `aws:ResourceTag/${TagKey}` |
| `qapps:BatchCreateCategory` | Grants permission to create the categories of a library in the Q Business application environment | Write | application\* | not listed |
| `qapps:BatchDeleteCategory` | Grants permission to delete the categories of a library in the Q Business application environment | Write | application\* | not listed |
| `qapps:BatchUpdateCategory` | Grants permission to update the categories of a library in the Q Business application environment | Write | application\* | not listed |
| `qapps:CreateLibraryItem` | Grants permission to create a library item in the Q Business application environment | Write | application, qapp | `qapps:AppIsPublished`, `qapps:UserIsAppOwner`, `aws:ResourceTag/${TagKey}` |
| `qapps:CreateQApp` | Grants permission to create Q App in the Q Business application environment | Write | application\* | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `qapps:DeleteLibraryItem` | Grants permission to delete a library item in the Q Business application environment | Write | application, qapp | `qapps:AppIsPublished`, `qapps:UserIsAppOwner`, `aws:ResourceTag/${TagKey}` |
| `qapps:DeleteQApp` | Grants permission to delete Q App in the Q Business application environment | Write | application, qapp | `qapps:AppIsPublished`, `qapps:UserIsAppOwner`, `aws:ResourceTag/${TagKey}` |
| `qapps:DescribeQAppPermissions` | Grants permission to get Q App sharing permissions in the Q Business application environment | Read | application, qapp | `qapps:AppIsPublished`, `qapps:UserIsAppOwner`, `aws:ResourceTag/${TagKey}` |
| `qapps:DisassociateLibraryItemReview` | Grants permission to disassociate a library item review in the Q Business application environment | Write | qapp\* | `aws:ResourceTag/${TagKey}`, `qapps:AppIsPublished`, `qapps:UserIsAppOwner` |
| `qapps:DisassociateQAppFromUser` | Grants permission to disassociate Q App with a user in the Q Business application environment | Write | application, qapp | `qapps:AppIsPublished`, `qapps:UserIsAppOwner`, `aws:ResourceTag/${TagKey}` |
| `qapps:ExportQAppSessionData` | Grants permission to export Q App session data in the Q Business application environment | Write | qapp-session\* | `aws:ResourceTag/${TagKey}` |
| `qapps:GetLibraryItem` | Grants permission to get a library item in the Q Business application environment | Read | application, qapp | `qapps:AppIsPublished`, `qapps:UserIsAppOwner`, `aws:ResourceTag/${TagKey}` |
| `qapps:GetQApp` | Grants permission to get Q App in the Q Business application environment | Read | application, qapp | `qapps:AppIsPublished`, `qapps:UserIsAppOwner`, `aws:ResourceTag/${TagKey}` |
| `qapps:GetQAppSession` | Grants permission to get Q App session in the Q Business application environment | Read | qapp-session\* | `aws:ResourceTag/${TagKey}`, `qapps:AppIsPublished`, `qapps:SessionIsShared`, `qapps:UserIsAppOwner`, `qapps:UserIsSessionModerator` |
| `qapps:GetQAppSessionMetadata` | Grants permission to get Q App session metadata in the Q Business application environment | Read | qapp-session\* | `aws:ResourceTag/${TagKey}` |
| `qapps:ImportDocument` | Grants permission to import a document to Q App or Q App Session in the Q Business application environment | Write | qapp, qapp-session | `aws:ResourceTag/${TagKey}`, `qapps:AppIsPublished`, `qapps:SessionIsShared`, `qapps:UserIsAppOwner`, `qapps:UserIsSessionModerator` |
| `qapps:ListCategories` | Grants permission to list categories in the Q Business application environment | List | application\* | not listed |
| `qapps:ListLibraryItems` | Grants permission to list library items in the Q Business application environment | List | application\* | not listed |
| `qapps:ListQAppSessionData` | Grants permission to get Q App session data in the Q Business application environment | Read | qapp-session\* | `aws:ResourceTag/${TagKey}` |
| `qapps:ListQApps` | Grants permission to list Q Apps in the Q Business application environment | List | application\* | not listed |
| `qapps:ListTagsForResource` | Grants permission to list tags for a resource | Read | qapp, qapp-session | `aws:ResourceTag/${TagKey}` |
| `qapps:PredictQApp` | Grants permission to predict Q App from conversation log or problem statement in the Q Business application environment | Write | application\* | not listed |
| `qapps:StartQAppSession` | Grants permission to start Q App session in the Q Business application environment | Write | application, qapp | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `qapps:AppIsPublished`, `qapps:UserIsAppOwner`, `aws:ResourceTag/${TagKey}` |
| `qapps:StopQAppSession` | Grants permission to stop Q App session in the Q Business application environment | Write | application, qapp-session | `qapps:AppIsPublished`, `qapps:SessionIsShared`, `qapps:UserIsAppOwner`, `qapps:UserIsSessionModerator`, `aws:ResourceTag/${TagKey}` |
| `qapps:TagResource` | Grants permission to tag a resource with given key value pairs | Tagging, Write | qapp, qapp-session | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `qapps:UntagResource` | Grants permission to remove the tag with the given key from a resource | Tagging, Write | qapp, qapp-session | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `qapps:UpdateLibraryItem` | Grants permission to update a library item in the Q Business application environment | Write | application, qapp | `qapps:AppIsPublished`, `qapps:UserIsAppOwner`, `aws:ResourceTag/${TagKey}` |
| `qapps:UpdateLibraryItemMetadata` | Grants permission to update the metadata of a library item in the Q Business application environment | Write | qapp\* | `aws:ResourceTag/${TagKey}`, `qapps:AppIsPublished` |
| `qapps:UpdateQApp` | Grants permission to update Q App in the Q Business application environment | Write | application, qapp | `qapps:AppIsPublished`, `qapps:UserIsAppOwner`, `aws:ResourceTag/${TagKey}` |
| `qapps:UpdateQAppPermissions` | Grants permission to update Q App sharing permissions in the Q Business application environment | Write | application, qapp | `qapps:AppIsPublished`, `qapps:UserIsAppOwner`, `aws:ResourceTag/${TagKey}` |
| `qapps:UpdateQAppSession` | Grants permission to update Q App session in the Q Business application environment | Write | qapp-session\* | `aws:ResourceTag/${TagKey}`, `qapps:AppIsPublished`, `qapps:SessionIsShared`, `qapps:UserIsAppOwner`, `qapps:UserIsSessionModerator` |
| `qapps:UpdateQAppSessionMetadata` | Grants permission to update Q App session metadata in the Q Business application environment | Write | qapp-session\* | `aws:ResourceTag/${TagKey}` |
| `qapps:CopyQApp` | Grants permission to copy Q App in the Q Business application environment | Write | application, qapp | `qapps:AppIsPublished`, `qapps:UserIsAppOwner`, `aws:ResourceTag/${TagKey}` |
| `qapps:CreateLibraryItemReview` | Grants permission to create a library item review in the Q Business application environment | Write | application, qapp | `qapps:AppIsPublished`, `qapps:UserIsAppOwner`, `aws:ResourceTag/${TagKey}` |
| `qapps:CreateSubscriptionToken` | Grants permission to subscribe to a Q App event bus topic in the Q Business application environment | Write | application\* | not listed |
| `qapps:PredictProblemStatementFromConversation` | Grants permission to predict problem statement from conversation log in the Q Business application environment | Write | application\* | not listed |
| `qapps:PredictQAppFromProblemStatement` | Grants permission to predict Q App metadata from problem statement in the Q Business application environment | Write | application\* | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `application` | `arn:${Partition}:qbusiness:${Region}:${Account}:application/${ApplicationId}` | not listed |
| `qapp` | `arn:${Partition}:qapps:${Region}:${Account}:application/${ApplicationId}/qapp/${AppId}` | `aws:ResourceTag/${TagKey}` |
| `qapp-session` | `arn:${Partition}:qapps:${Region}:${Account}:application/${ApplicationId}/qapp/${AppId}/session/${SessionId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `qapps:AppIsPublished` | Filters access by whether Q App is published | String |
| `qapps:SessionIsShared` | Filters access by whether Q App Session is shared | String |
| `qapps:UserIsAppOwner` | Filters access by whether requester is Q App owner | String |
| `qapps:UserIsSessionModerator` | Filters access by whether requester is Q App Session moderator | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateLibraryItemReview` | not listed | `qapps:AssociateLibraryItemReview` |
| `AssociateQAppWithUser` | not listed | `qapps:AssociateQAppWithUser` |
| `BatchCreateCategory` | not listed | `qapps:BatchCreateCategory` |
| `BatchDeleteCategory` | not listed | `qapps:BatchDeleteCategory` |
| `BatchUpdateCategory` | not listed | `qapps:BatchUpdateCategory` |
| `CreateLibraryItem` | not listed | `qapps:CreateLibraryItem` |
| `CreatePresignedUrl` | not listed | `qapps:ImportDocument` |
| `CreateQApp` | not listed | `qapps:CreateQApp` |
| `DeleteLibraryItem` | not listed | `qapps:DeleteLibraryItem` |
| `DeleteQApp` | not listed | `qapps:DeleteQApp` |
| `DescribeQAppPermissions` | not listed | `qapps:DescribeQAppPermissions` |
| `DisassociateLibraryItemReview` | not listed | `qapps:DisassociateLibraryItemReview` |
| `DisassociateQAppFromUser` | not listed | `qapps:DisassociateQAppFromUser` |
| `ExportQAppSessionData` | not listed | `qapps:ExportQAppSessionData` |
| `GetLibraryItem` | not listed | `qapps:GetLibraryItem` |
| `GetQApp` | not listed | `qapps:GetQApp` |
| `GetQAppSession` | not listed | `qapps:GetQAppSession` |
| `GetQAppSessionMetadata` | not listed | `qapps:GetQAppSessionMetadata` |
| `ImportDocument` | not listed | `qapps:ImportDocument` |
| `ListCategories` | not listed | `qapps:ListCategories` |
| `ListLibraryItems` | not listed | `qapps:ListLibraryItems` |
| `ListQAppSessionData` | not listed | `qapps:ListQAppSessionData` |
| `ListQApps` | not listed | `qapps:ListQApps` |
| `ListTagsForResource` | not listed | `qapps:ListTagsForResource` |
| `StartQAppSession` | not listed | `qapps:StartQAppSession` |
| `StopQAppSession` | not listed | `qapps:StopQAppSession` |
| `TagResource` | not listed | `qapps:TagResource` |
| `UntagResource` | not listed | `qapps:UntagResource` |
| `UpdateLibraryItem` | not listed | `qapps:UpdateLibraryItem` |
| `UpdateLibraryItemMetadata` | not listed | `qapps:UpdateLibraryItemMetadata` |
| `UpdateQApp` | not listed | `qapps:UpdateQApp` |
| `UpdateQAppPermissions` | not listed | `qapps:UpdateQAppPermissions` |
| `UpdateQAppSession` | not listed | `qapps:UpdateQAppSession` |
| `UpdateQAppSessionMetadata` | not listed | `qapps:UpdateQAppSessionMetadata` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_qapps.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (2 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `qapps:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 34 entries for this prefix (the rows of "API operations and the actions they authorize"). For 1 further operation of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)
