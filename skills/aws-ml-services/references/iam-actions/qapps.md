---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_qapps.html
---

# Amazon Q Business Q Apps IAM actions, resources and condition keys (`qapps`)

## Signature / Usage

Use `qapps:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `qapps` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/deploy-q-apps-iam-permissions.html (lines 32-138 of its Markdown twin https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/deploy-q-apps-iam-permissions.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 6 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "QAppsResourceAgnosticPermissions",
            "Effect": "Allow",
            "Action": [
                "qapps:CreateQApp",
                "qapps:PredictQApp",
                "qapps:PredictProblemStatementFromConversation",
                "qapps:PredictQAppFromProblemStatement",
                "qapps:ListQApps",
                "qapps:ListLibraryItems",
                "qapps:CreateSubscriptionToken"
            ],
            "Resource": "arn:aws:qbusiness:us-east-1:111122223333:application/application-id"
        },
        {
            "Sid": "QAppsAppUniversalPermissions",
            "Effect": "Allow",
            "Action": [
                "qapps:DisassociateQAppFromUser"
            ],
            "Resource": "arn:aws:qapps:us-east-1:111122223333:application/application-id/qapp/*"
        },
        {
            "Sid": "QAppsAppOwnerPermissions",
            "Effect": "Allow",
            "Action": [
                "qapps:GetQApp",
                "qapps:CopyQApp",
                "qapps:UpdateQApp",
                "qapps:DeleteQApp",
                "qapps:ImportDocument",
                "qapps:CreateLibraryItem",
                "qapps:UpdateLibraryItem",
                "qapps:StartQAppSession",
                "qapps:DescribeQAppPermissions",
                "qapps:UpdateQAppPermissions"
            ],
            "Resource": "arn:aws:qapps:us-east-1:111122223333:application/application-id/qapp/*",
            "Condition": {
                "StringEqualsIgnoreCase": {
                    "qapps:UserIsAppOwner": "true"
                }
            }
        },
        {
            "Sid": "QAppsPublishedAppPermissions",
            "Effect": "Allow",
            "Action": [
                "qapps:GetQApp",
                "qapps:CopyQApp",
                "qapps:AssociateQAppWithUser",
                "qapps:GetLibraryItem",
                "qapps:CreateLibraryItemReview",
                "qapps:AssociateLibraryItemReview",
                "qapps:DisassociateLibraryItemReview",
                "qapps:StartQAppSession",
                "qapps:DescribeQAppPermissions"
            ],
            "Resource": "arn:aws:qapps:us-east-1:111122223333:application/application-id/qapp/*",
            "Condition": {
                "StringEqualsIgnoreCase": {
                    "qapps:AppIsPublished": "true"
                }
            }
        },
        {
            "Sid": "QAppsAppSessionModeratorPermissions",
            "Effect": "Allow",
            "Action": [
                "qapps:ImportDocument",
                "qapps:GetQAppSession",
                "qapps:GetQAppSessionMetadata",
                "qapps:UpdateQAppSession",
                "qapps:UpdateQAppSessionMetadata",
                "qapps:StopQAppSession",
                "qapps:ListQAppSessionData",
                "qapps:ExportQAppSessionData"
            ],
            "Resource": "arn:aws:qapps:us-east-1:111122223333:application/application-id/qapp/*/session/*",
            "Condition": {
                "StringEqualsIgnoreCase": {
                    "qapps:UserIsSessionModerator": "true"
                }
            }
        },
        {
            "Sid": "QAppsSharedAppSessionPermissions",
            "Effect": "Allow",
            "Action": [
                "qapps:ImportDocument",
                "qapps:GetQAppSession",
                "qapps:GetQAppSessionMetadata",
                "qapps:UpdateQAppSession",
                "qapps:ListQAppSessionData"
            ],
            "Resource": "arn:aws:qapps:us-east-1:111122223333:application/application-id/qapp/*/session/*",
            "Condition": {
                "StringEqualsIgnoreCase": {
                    "qapps:SessionIsShared": "true"
                }
            }
        }
    ]
}
```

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

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_qapps.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/deploy-q-apps-iam-permissions.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/deploy-q-apps-iam-permissions.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 32-138 the Markdown twin wraps 6 placeholder values of the policy example in double curly braces (for example `{{application-id}}`); only the braces were removed, leaving the values unchanged.
- Caution about the policy example above (https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/deploy-q-apps-iam-permissions.html): its last two statements apply the condition keys `qapps:UserIsSessionModerator` and `qapps:SessionIsShared` also to `qapps:GetQAppSessionMetadata`, `qapps:UpdateQAppSessionMetadata`, `qapps:ListQAppSessionData` and `qapps:ExportQAppSessionData`, but the actions table does not list these keys for those actions.
- Caution about the policy example above (https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/deploy-q-apps-iam-permissions.html): its last two statements apply the condition keys `qapps:UserIsSessionModerator` and `qapps:SessionIsShared` also to `qapps:GetQAppSessionMetadata`, `qapps:UpdateQAppSessionMetadata`, `qapps:ListQAppSessionData` and `qapps:ExportQAppSessionData`, but the Service Authorization Reference does not list these keys as condition keys of those actions. Whether the keys are evaluated for those actions has not been verified. The statements only allow, so if a key is not in the request, the statement does not allow the action.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 34 entries for this prefix (the rows of "API operations and the actions they authorize"). For 1 further operation of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)
