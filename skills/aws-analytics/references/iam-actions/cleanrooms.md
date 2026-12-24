---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cleanrooms.html
---

# AWS Clean Rooms IAM actions, resources and condition keys (`cleanrooms`)

## Signature / Usage

Use `cleanrooms:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `cleanrooms` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/clean-rooms/latest/userguide/ml-roles.html (lines 451-476 of its Markdown twin https://docs.aws.amazon.com/clean-rooms/latest/userguide/ml-roles.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 3 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
   {
       "Version":"2012-10-17",
       "Statement": [
           {
               "Sid": "AllowCleanRoomsStartQuery",
               "Effect": "Allow",
               "Action": [
                   "cleanrooms:GetCollaborationAnalysisTemplate",
                   "cleanrooms:GetSchema",
                   "cleanrooms:StartProtectedQuery"
               ],
               "Resource": "*"
           },
           {
               "Sid": "AllowCleanRoomsGetAndUpdateQuery",
               "Effect": "Allow",
               "Action": [
                   "cleanrooms:GetProtectedQuery",
                   "cleanrooms:UpdateProtectedQuery"
               ],
               "Resource": [
                   "arn:aws:cleanrooms:us-east-1:111122223333:membership/queryRunnerMembershipId"
               ]
           }
       ]
   }
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `cleanrooms:BatchGetCollaborationAnalysisTemplate` | Grants permission to view details of analysisTemplates associated to the collaboration | Read | analysistemplate\*, collaboration\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:BatchGetSchema` | Grants permission to view details for schemas | Read | collaboration\*, configuredtableassociation, idmappingtable, intermediatetable | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:BatchGetSchemaAnalysisRule` | Grants permission to view analysis rules associated with schemas | Read | collaboration\*, configuredtableassociation, idmappingtable, intermediatetable | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:CreateAnalysisTemplate` | Grants permission to create a new analysis template | Write | analysistemplate\*, membership\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms:CreateCollaboration` | Grants permission to create a new collaboration, a shared data collaboration environment | Write | collaboration\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms:CreateCollaborationChangeRequest` | Grants permission to create a change request in a collaboration | Write | collaboration\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms:CreateConfiguredAudienceModelAssociation` | Grants permission to link a Cleanrooms ML configured audience model with a collaboration by creating a new association | Write | configuredaudiencemodelassociation\*, membership\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms:CreateConfiguredTable` | Grants permission to create a new configured table | Write | configuredtable\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms:CreateConfiguredTableAnalysisRule` | Grants permission to create a analysis rule for a configured table | Write | configuredtable\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:CreateConfiguredTableAssociation` | Grants permission to link a configured table with a collaboration by creating a new association | Write | configuredtable\*, configuredtableassociation\*, membership\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms:CreateConfiguredTableAssociationAnalysisRule` | Grants permission to create an analysis rule for a configured table association | Write | configuredtableassociation\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms:CreateIdMappingTable` | Grants permission to link an id mapping workflow with a collaboration by creating a new id mapping table | Write | idmappingtable\*, membership\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms:CreateIdNamespaceAssociation` | Grants permission to link an AWS Entity Resolution Id Namespace with a collaboration by creating a new association | Write | idnamespaceassociation\*, membership\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms:CreateIntermediateTable` | Grants permission to create a new intermediate table in a membership | Write | analysistemplate, intermediatetable\*, membership\* | `aws:ResourceTag/${TagKey}`, `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms:CreateIntermediateTableAnalysisRule` | Grants permission to create an analysis rule for an intermediate table | Write | intermediatetable\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:CreateMembership` | Grants permission to join collaborations by creating a membership | Write | collaboration\*, membership\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms:CreatePrivacyBudgetTemplate` | Grants permission to create a new privacy budget template | Write | membership\*, privacybudgettemplate\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms:DeleteAnalysisTemplate` | Grants permission to delete an existing analysis template | Write | analysistemplate\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:DeleteCollaboration` | Grants permission to delete an existing collaboration | Write | collaboration\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:DeleteConfiguredAudienceModelAssociation` | Grants permission to delete an existing configured audience model association | Write | configuredaudiencemodelassociation\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:DeleteConfiguredTable` | Grants permission to delete a configured table | Write | configuredtable\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:DeleteConfiguredTableAnalysisRule` | Grants permission to delete an existing analysis rule | Write | configuredtable\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:DeleteConfiguredTableAssociation` | Grants permission to remove a configured table association from a collaboration | Write | configuredtableassociation\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:DeleteConfiguredTableAssociationAnalysisRule` | Grants permission to delete an existing configured table association analysis rule | Write | configuredtableassociation\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:DeleteIdMappingTable` | Grants permission to remove an id mapping table from a collaboration | Write | idmappingtable\*, membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:DeleteIdNamespaceAssociation` | Grants permission to remove an Id Namespace Association from a collaboration | Write | idnamespaceassociation\*, membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:DeleteIntermediateTable` | Grants permission to remove an intermediate table from a collaboration | Write | intermediatetable\*, membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:DeleteIntermediateTableAnalysisRule` | Grants permission to delete an existing analysis rule for an intermediate table | Write | intermediatetable\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:DeleteMember` | Grants permission to delete members from a collaboration | Write | collaboration\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:DeleteMembership` | Grants permission to leave collaborations by deleting a membership | Write | membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:DeletePrivacyBudgetTemplate` | Grants permission to delete an existing privacy budget template | Write | privacybudgettemplate\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:DisallowIntermediateTable` | Grants permission to invalidate an intermediate table | Write | membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:GetAnalysisLogExport` | Grants permission to get an analysis log export | Read | membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:GetAnalysisTemplate` | Grants permission to view details for an analysis template | Read | analysistemplate\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:GetCollaboration` | Grants permission to view details for a collaboration | Read | collaboration\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:GetCollaborationAnalysisTemplate` | Grants permission to view details for an analysis template within a collaboration | Read | analysistemplate\*, collaboration\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:GetCollaborationChangeRequest` | Grants permission to get a change request in a collaboration | Read | collaboration\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:GetCollaborationConfiguredAudienceModelAssociation` | Grants permission to view details for a configured audience model association within a collaboration | Read | collaboration\*, configuredaudiencemodelassociation\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:GetCollaborationIdNamespaceAssociation` | Grants permission to get id namespace association within a collaboration | Read | collaboration\*, idnamespaceassociation\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:GetCollaborationPrivacyBudgetTemplate` | Grants permission to view details for a privacy budget template within a collaboration | Read | collaboration\*, privacybudgettemplate\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:GetConfiguredAudienceModelAssociation` | Grants permission to view details for a configured audience model association | Read | configuredaudiencemodelassociation\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:GetConfiguredTable` | Grants permission to view details for a configured table | Read | configuredtable\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:GetConfiguredTableAnalysisRule` | Grants permission to view analysis rules for a configured table | Read | configuredtable\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:GetConfiguredTableAssociation` | Grants permission to view details for a configured table association | Read | configuredtableassociation\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:GetConfiguredTableAssociationAnalysisRule` | Grants permission to view analysis rules for a configured table association | Read | configuredtableassociation\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:GetIdMappingTable` | Grants permission to view details of an id mapping table | Read | idmappingtable\*, membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:GetIdNamespaceAssociation` | Grants permission to view details of an id namespace association | Read | idnamespaceassociation\*, membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:GetIntermediateTable` | Grants permission to view details of an intermediate table | Read | intermediatetable\*, membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:GetIntermediateTableAnalysisRule` | Grants permission to view analysis rules for an intermediate table | Read | intermediatetable\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:GetMembership` | Grants permission to view details about a membership | Read | membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:GetPrivacyBudgetTemplate` | Grants permission to view details for a privacy budget template | Read | privacybudgettemplate\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:GetProtectedJob` | Grants permission to view a protected job | Read | membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:GetProtectedQuery` | Grants permission to view a protected query | Read | membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:GetSchema` | Grants permission to view details for a schema | Read | collaboration\*, configuredtableassociation\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:GetSchemaAnalysisRule` | Grants permission to view analysis rules associated with a schema | Read | collaboration\*, configuredtableassociation\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:ListAnalysisLogExports` | Grants permission to list analysis log exports | List | membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:ListAnalysisTemplates` | Grants permission to list available analysis templates | List | analysistemplate\*, membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:ListCollaborationAnalysisTemplates` | Grants permission to list available analysis templates within a collaboration | List | collaboration\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:ListCollaborationChangeRequests` | Grants permission to list change requests in a collaboration | List | collaboration\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:ListCollaborationConfiguredAudienceModelAssociations` | Grants permission to list available configured audience model association within a collaboration | List | collaboration\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:ListCollaborationIdNamespaceAssociations` | Grants permission to list id namespace within a collaboration | List | collaboration\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:ListCollaborationPrivacyBudgetTemplates` | Grants permission to list available privacy budget templates within a collaboration | List | collaboration\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:ListCollaborationPrivacyBudgets` | Grants permission to list privacy budgets within a collaboration | List | collaboration\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:ListCollaborations` | Grants permission to list available collaborations | List | not listed | not listed |
| `cleanrooms:ListConfiguredAudienceModelAssociations` | Grants permission to list available configured audience model associations for a membership | List | configuredaudiencemodelassociation\*, membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:ListConfiguredTableAssociations` | Grants permission to list available configured table associations for a membership | List | configuredtableassociation\*, membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:ListConfiguredTables` | Grants permission to list available configured tables | List | not listed | not listed |
| `cleanrooms:ListIdMappingTables` | Grants permission to list available id mapping tables for a membership | List | idmappingtable\*, membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:ListIdNamespaceAssociations` | Grants permission to list entity resolution data associations for a membership | List | idnamespaceassociation\*, membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:ListIntermediateTableVersions` | Grants permission to list versions of an intermediate table | List | intermediatetable\*, membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:ListIntermediateTables` | Grants permission to list intermediate tables for a membership | List | intermediatetable\*, membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:ListMembers` | Grants permission to list the members of a collaboration | List | collaboration\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:ListMemberships` | Grants permission to list available memberships | List | not listed | not listed |
| `cleanrooms:ListPrivacyBudgetTemplates` | Grants permission to list available privacy budget templates | List | membership\*, privacybudgettemplate\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:ListPrivacyBudgets` | Grants permission to list available privacy budgets | List | membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:ListProtectedJobs` | Grants permission to list protected jobs | List | membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:ListProtectedQueries` | Grants permission to list protected queries | List | membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:ListSchemas` | Grants permission to view available schemas for a collaboration | List | collaboration\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:ListTagsForResource` | Grants permission to list tags for a resource | List | analysistemplate, collaboration, configuredaudiencemodelassociation, configuredtable, configuredtableassociation, intermediatetable, membership, privacybudgettemplate | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:PopulateIdMappingTable` | Grants permission to start an Id Mapping Job in AWS Entity Resolution to generate id mapping results in cleanrooms collaboration. | Write | idmappingtable\*, membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:PopulateIntermediateTable` | Grants permission to populate an intermediate table by executing its stored analysis | Write | configuredtableassociation, idmappingtable, intermediatetable\*, membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:PreviewPrivacyImpact` | Grants permission to preview privacy budget template settings | Read | membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:StartAnalysisLogExport` | Grants permission to start an analysis log export | Write | membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:StartProtectedJob` | Grants permission to start protected jobs | Write | analysistemplate, configuredtableassociation, intermediatetable, membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:StartProtectedQuery` | Grants permission to start protected queries | Write | analysistemplate, configuredtableassociation, idmappingtable, intermediatetable, membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:TagResource` | Grants permission to tag a resource | Tagging, Write | analysistemplate, collaboration, configuredaudiencemodelassociation, configuredtable, configuredtableassociation, idmappingtable, idnamespaceassociation, intermediatetable, membership, privacybudgettemplate | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms:UntagResource` | Grants permission to untag a resource | Tagging, Write | analysistemplate, collaboration, configuredaudiencemodelassociation, configuredtable, configuredtableassociation, idmappingtable, idnamespaceassociation, intermediatetable, membership, privacybudgettemplate | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cleanrooms:UpdateAnalysisTemplate` | Grants permission to update details of the analysis template | Write | analysistemplate\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:UpdateCollaboration` | Grants permission to update details of the collaboration | Write | collaboration\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:UpdateCollaborationChangeRequest` | Grants permission to update a change request in a collaboration | Write | collaboration\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:UpdateConfiguredAudienceModelAssociation` | Grants permission to update a configured audience model association | Write | configuredaudiencemodelassociation\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:UpdateConfiguredTable` | Grants permission to update an existing configured table | Write | configuredtable\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:UpdateConfiguredTableAnalysisRule` | Grants permission to update analysis rules for a configured table | Write | configuredtable\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:UpdateConfiguredTableAssociation` | Grants permission to update a configured table association | Write | configuredtableassociation\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:UpdateConfiguredTableAssociationAnalysisRule` | Grants permission to update analysis rules for a configured table association | Write | configuredtableassociation\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:UpdateIdMappingTable` | Grants permission to update an id mapping table | Write | idmappingtable\*, membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:UpdateIdNamespaceAssociation` | Grants permission to update a entity resolution input association | Write | idnamespaceassociation\*, membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:UpdateIntermediateTable` | Grants permission to update an intermediate table | Write | intermediatetable\*, membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:UpdateIntermediateTableAnalysisRule` | Grants permission to update an analysis rule for an intermediate table | Write | intermediatetable\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:UpdateMembership` | Grants permission to update details of a membership | Write | membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:UpdatePrivacyBudgetTemplate` | Grants permission to update details of the privacy budget template | Write | privacybudgettemplate\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:UpdateProtectedJob` | Grants permission to update protected jobs | Write | membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:UpdateProtectedQuery` | Grants permission to update protected queries | Write | membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:PassCollaboration` | Grants permission to access a collaboration in the context of Clean Rooms ML custom models | Read | collaboration\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:PassMembership` | Grants permission to access a membership in the context of Clean Rooms ML custom models | Read | membership\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:UpdateConfiguredTableAllowedColumns` | Grants permission to update the allowed columns of an existing configured table | Write | configuredtable\* | `aws:ResourceTag/${TagKey}` |
| `cleanrooms:UpdateConfiguredTableReference` | Grants permission to update the table reference of an existing configured table | Write | configuredtable\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `analysistemplate` | `arn:${Partition}:cleanrooms:${Region}:${Account}:membership/${MembershipId}/analysistemplate/${AnalysisTemplateId}` | `aws:ResourceTag/${TagKey}` |
| `collaboration` | `arn:${Partition}:cleanrooms:${Region}:${Account}:collaboration/${CollaborationId}` | `aws:ResourceTag/${TagKey}` |
| `configuredaudiencemodelassociation` | `arn:${Partition}:cleanrooms:${Region}:${Account}:membership/${MembershipId}/configuredaudiencemodelassociation/${ConfiguredAudienceModelAssociationId}` | `aws:ResourceTag/${TagKey}` |
| `configuredtable` | `arn:${Partition}:cleanrooms:${Region}:${Account}:configuredtable/${ConfiguredTableId}` | `aws:ResourceTag/${TagKey}` |
| `configuredtableassociation` | `arn:${Partition}:cleanrooms:${Region}:${Account}:membership/${MembershipId}/configuredtableassociation/${ConfiguredTableAssociationId}` | `aws:ResourceTag/${TagKey}` |
| `idmappingtable` | `arn:${Partition}:cleanrooms:${Region}:${Account}:membership/${MembershipId}/idmappingtable/${IdMappingTableId}` | `aws:ResourceTag/${TagKey}` |
| `idnamespaceassociation` | `arn:${Partition}:cleanrooms:${Region}:${Account}:membership/${MembershipId}/idnamespaceassociation/${IdNamespaceAssociationId}` | `aws:ResourceTag/${TagKey}` |
| `intermediatetable` | `arn:${Partition}:cleanrooms:${Region}:${Account}:membership/${MembershipId}/intermediatetable/${IntermediateTableId}` | `aws:ResourceTag/${TagKey}` |
| `membership` | `arn:${Partition}:cleanrooms:${Region}:${Account}:membership/${MembershipId}` | `aws:ResourceTag/${TagKey}` |
| `privacybudgettemplate` | `arn:${Partition}:cleanrooms:${Region}:${Account}:membership/${MembershipId}/privacybudgettemplate/${PrivacyBudgetTemplateId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `BatchGetCollaborationAnalysisTemplate` | not listed | `cleanrooms:BatchGetCollaborationAnalysisTemplate` |
| `BatchGetSchema` | not listed | `cleanrooms:BatchGetSchema` |
| `BatchGetSchemaAnalysisRule` | not listed | `cleanrooms:BatchGetSchemaAnalysisRule` |
| `CreateAnalysisTemplate` | not listed | `cleanrooms:CreateAnalysisTemplate`, `cleanrooms:TagResource`, `iam:PassRole` |
| `CreateCollaboration` | not listed | `cleanrooms:CreateCollaboration`, `cleanrooms:TagResource` |
| `CreateCollaborationChangeRequest` | not listed | `cleanrooms:CreateCollaborationChangeRequest` |
| `CreateConfiguredAudienceModelAssociation` | not listed | `cleanrooms:CreateConfiguredAudienceModelAssociation`, `cleanrooms:TagResource` |
| `CreateConfiguredTable` | not listed | `cleanrooms:CreateConfiguredTable`, `cleanrooms:TagResource` |
| `CreateConfiguredTableAnalysisRule` | not listed | `cleanrooms:CreateConfiguredTableAnalysisRule` |
| `CreateConfiguredTableAssociation` | not listed | `cleanrooms:CreateConfiguredTableAssociation`, `cleanrooms:TagResource`, `iam:PassRole` |
| `CreateConfiguredTableAssociationAnalysisRule` | not listed | `cleanrooms:CreateConfiguredTableAssociationAnalysisRule` |
| `CreateIdMappingTable` | not listed | `cleanrooms:CreateIdMappingTable`, `cleanrooms:TagResource` |
| `CreateIdNamespaceAssociation` | not listed | `cleanrooms:CreateIdNamespaceAssociation`, `cleanrooms:TagResource` |
| `CreateIntermediateTable` | not listed | `cleanrooms:CreateIntermediateTable`, `cleanrooms:TagResource` |
| `CreateIntermediateTableAnalysisRule` | not listed | `cleanrooms:CreateIntermediateTableAnalysisRule` |
| `CreateMembership` | not listed | `cleanrooms:CreateMembership`, `cleanrooms:TagResource`, `iam:PassRole` |
| `CreatePrivacyBudgetTemplate` | not listed | `cleanrooms:CreatePrivacyBudgetTemplate`, `cleanrooms:TagResource` |
| `DeleteAnalysisTemplate` | not listed | `cleanrooms:DeleteAnalysisTemplate` |
| `DeleteCollaboration` | not listed | `cleanrooms:DeleteCollaboration` |
| `DeleteConfiguredAudienceModelAssociation` | not listed | `cleanrooms:DeleteConfiguredAudienceModelAssociation` |
| `DeleteConfiguredTable` | not listed | `cleanrooms:DeleteConfiguredTable` |
| `DeleteConfiguredTableAnalysisRule` | not listed | `cleanrooms:DeleteConfiguredTableAnalysisRule` |
| `DeleteConfiguredTableAssociation` | not listed | `cleanrooms:DeleteConfiguredTableAssociation` |
| `DeleteConfiguredTableAssociationAnalysisRule` | not listed | `cleanrooms:DeleteConfiguredTableAssociationAnalysisRule` |
| `DeleteIdMappingTable` | not listed | `cleanrooms:DeleteIdMappingTable` |
| `DeleteIdNamespaceAssociation` | not listed | `cleanrooms:DeleteIdNamespaceAssociation` |
| `DeleteIntermediateTable` | not listed | `cleanrooms:DeleteIntermediateTable` |
| `DeleteIntermediateTableAnalysisRule` | not listed | `cleanrooms:DeleteIntermediateTableAnalysisRule` |
| `DeleteMember` | not listed | `cleanrooms:DeleteMember` |
| `DeleteMembership` | not listed | `cleanrooms:DeleteMembership` |
| `DeletePrivacyBudgetTemplate` | not listed | `cleanrooms:DeletePrivacyBudgetTemplate` |
| `DisallowIntermediateTable` | not listed | `cleanrooms:DisallowIntermediateTable` |
| `GetAnalysisLogExport` | not listed | `cleanrooms:GetAnalysisLogExport` |
| `GetAnalysisTemplate` | not listed | `cleanrooms:GetAnalysisTemplate` |
| `GetCollaboration` | not listed | `cleanrooms:GetCollaboration` |
| `GetCollaborationAnalysisTemplate` | not listed | `cleanrooms:GetCollaborationAnalysisTemplate` |
| `GetCollaborationChangeRequest` | not listed | `cleanrooms:GetCollaborationChangeRequest` |
| `GetCollaborationConfiguredAudienceModelAssociation` | not listed | `cleanrooms:GetCollaborationConfiguredAudienceModelAssociation` |
| `GetCollaborationIdNamespaceAssociation` | not listed | `cleanrooms:GetCollaborationIdNamespaceAssociation` |
| `GetCollaborationPrivacyBudgetTemplate` | not listed | `cleanrooms:GetCollaborationPrivacyBudgetTemplate` |
| `GetConfiguredAudienceModelAssociation` | not listed | `cleanrooms:GetConfiguredAudienceModelAssociation` |
| `GetConfiguredTable` | not listed | `cleanrooms:GetConfiguredTable` |
| `GetConfiguredTableAnalysisRule` | not listed | `cleanrooms:GetConfiguredTableAnalysisRule` |
| `GetConfiguredTableAssociation` | not listed | `cleanrooms:GetConfiguredTableAssociation` |
| `GetConfiguredTableAssociationAnalysisRule` | not listed | `cleanrooms:GetConfiguredTableAssociationAnalysisRule` |
| `GetIdMappingTable` | not listed | `cleanrooms:GetIdMappingTable` |
| `GetIdNamespaceAssociation` | not listed | `cleanrooms:GetIdNamespaceAssociation` |
| `GetIntermediateTable` | not listed | `cleanrooms:GetIntermediateTable` |
| `GetIntermediateTableAnalysisRule` | not listed | `cleanrooms:GetIntermediateTableAnalysisRule` |
| `GetMembership` | not listed | `cleanrooms:GetMembership` |
| `GetPrivacyBudgetTemplate` | not listed | `cleanrooms:GetPrivacyBudgetTemplate` |
| `GetProtectedJob` | not listed | `cleanrooms:GetProtectedJob` |
| `GetProtectedQuery` | not listed | `cleanrooms:GetProtectedQuery` |
| `GetSchema` | not listed | `cleanrooms:GetSchema` |
| `GetSchemaAnalysisRule` | not listed | `cleanrooms:GetSchemaAnalysisRule` |
| `ListAnalysisLogExports` | not listed | `cleanrooms:ListAnalysisLogExports` |
| `ListAnalysisTemplates` | not listed | `cleanrooms:ListAnalysisTemplates` |
| `ListCollaborationAnalysisTemplates` | not listed | `cleanrooms:ListCollaborationAnalysisTemplates` |
| `ListCollaborationChangeRequests` | not listed | `cleanrooms:ListCollaborationChangeRequests` |
| `ListCollaborationConfiguredAudienceModelAssociations` | not listed | `cleanrooms:ListCollaborationConfiguredAudienceModelAssociations` |
| `ListCollaborationIdNamespaceAssociations` | not listed | `cleanrooms:ListCollaborationIdNamespaceAssociations` |
| `ListCollaborationPrivacyBudgetTemplates` | not listed | `cleanrooms:ListCollaborationPrivacyBudgetTemplates` |
| `ListCollaborationPrivacyBudgets` | not listed | `cleanrooms:ListCollaborationPrivacyBudgets` |
| `ListCollaborations` | not listed | `cleanrooms:ListCollaborations` |
| `ListConfiguredAudienceModelAssociations` | not listed | `cleanrooms:ListConfiguredAudienceModelAssociations` |
| `ListConfiguredTableAssociations` | not listed | `cleanrooms:ListConfiguredTableAssociations` |
| `ListConfiguredTables` | not listed | `cleanrooms:ListConfiguredTables` |
| `ListIdMappingTables` | not listed | `cleanrooms:ListIdMappingTables` |
| `ListIdNamespaceAssociations` | not listed | `cleanrooms:ListIdNamespaceAssociations` |
| `ListIntermediateTableVersions` | not listed | `cleanrooms:ListIntermediateTableVersions` |
| `ListIntermediateTables` | not listed | `cleanrooms:ListIntermediateTables` |
| `ListMembers` | not listed | `cleanrooms:ListMembers` |
| `ListMemberships` | not listed | `cleanrooms:ListMemberships` |
| `ListPrivacyBudgetTemplates` | not listed | `cleanrooms:ListPrivacyBudgetTemplates` |
| `ListPrivacyBudgets` | not listed | `cleanrooms:ListPrivacyBudgets` |
| `ListProtectedJobs` | not listed | `cleanrooms:ListProtectedJobs` |
| `ListProtectedQueries` | not listed | `cleanrooms:ListProtectedQueries` |
| `ListSchemas` | not listed | `cleanrooms:ListSchemas` |
| `ListTagsForResource` | not listed | `cleanrooms:ListTagsForResource` |
| `PopulateIdMappingTable` | not listed | `cleanrooms:PopulateIdMappingTable` |
| `PopulateIntermediateTable` | not listed | `cleanrooms:PopulateIntermediateTable` |
| `PreviewPrivacyImpact` | not listed | `cleanrooms:PreviewPrivacyImpact` |
| `StartAnalysisLogExport` | not listed | `cleanrooms:StartAnalysisLogExport` |
| `StartProtectedJob` | not listed | `cleanrooms:StartProtectedJob` |
| `StartProtectedQuery` | not listed | `cleanrooms:StartProtectedQuery` |
| `TagResource` | not listed | `cleanrooms:TagResource` |
| `UntagResource` | not listed | `cleanrooms:UntagResource` |
| `UpdateAnalysisTemplate` | not listed | `cleanrooms:UpdateAnalysisTemplate` |
| `UpdateCollaboration` | not listed | `cleanrooms:UpdateCollaboration` |
| `UpdateCollaborationChangeRequest` | not listed | `cleanrooms:UpdateCollaborationChangeRequest` |
| `UpdateConfiguredAudienceModelAssociation` | not listed | `cleanrooms:UpdateConfiguredAudienceModelAssociation` |
| `UpdateConfiguredTable` | not listed | `cleanrooms:UpdateConfiguredTable`, `cleanrooms:UpdateConfiguredTableAllowedColumns`, `cleanrooms:UpdateConfiguredTableReference` |
| `UpdateConfiguredTableAnalysisRule` | not listed | `cleanrooms:UpdateConfiguredTableAnalysisRule` |
| `UpdateConfiguredTableAssociation` | not listed | `cleanrooms:UpdateConfiguredTableAssociation`, `iam:PassRole` |
| `UpdateConfiguredTableAssociationAnalysisRule` | not listed | `cleanrooms:UpdateConfiguredTableAssociationAnalysisRule` |
| `UpdateIdMappingTable` | not listed | `cleanrooms:UpdateIdMappingTable` |
| `UpdateIdNamespaceAssociation` | not listed | `cleanrooms:UpdateIdNamespaceAssociation` |
| `UpdateIntermediateTable` | not listed | `cleanrooms:UpdateIntermediateTable` |
| `UpdateIntermediateTableAnalysisRule` | not listed | `cleanrooms:UpdateIntermediateTableAnalysisRule` |
| `UpdateMembership` | not listed | `cleanrooms:UpdateMembership`, `iam:PassRole` |
| `UpdatePrivacyBudgetTemplate` | not listed | `cleanrooms:UpdatePrivacyBudgetTemplate` |
| `UpdateProtectedJob` | not listed | `cleanrooms:UpdateProtectedJob` |
| `UpdateProtectedQuery` | not listed | `cleanrooms:UpdateProtectedQuery` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cleanrooms.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/clean-rooms/latest/userguide/ml-roles.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/clean-rooms/latest/userguide/ml-roles.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 451-476 the Markdown twin wraps 3 placeholder values of the policy example in double curly braces (for example `{{us-east-1}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
