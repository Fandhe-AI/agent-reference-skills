---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_datazone.html
---

# Amazon DataZone IAM actions, resources and condition keys (`datazone`)

## Signature / Usage

Use `datazone:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `datazone` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/datazone/latest/userguide/data-portal-permissions.html (lines 42-55 of its Markdown twin https://docs.aws.amazon.com/datazone/latest/userguide/data-portal-permissions.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
   {
       "Version":"2012-10-17",
       "Statement": [
           {
               "Effect": "Allow",
               "Action": [
                   "datazone:GetIamPortalLoginUrl"
               ],
               "Resource": [
                   "*"
               ]
           }
       ]
   }
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `datazone:AcceptPredictions` | Grants permission to accept prediction | Write | not listed | not listed |
| `datazone:AcceptSubscriptionRequest` | Grants permission to approve a subscription request for a Data Asset | Write | not listed | not listed |
| `datazone:AddEntityOwner` | Grants permission to add an owner to an entity like domain unit | Write | not listed | not listed |
| `datazone:AddPolicyGrant` | Grants permission to add a policy grant | Permissions management, Write | not listed | not listed |
| `datazone:AssociateEnvironmentRole` | Grants permission to associate a role in a default service blueprint environment | Write | not listed | not listed |
| `datazone:AssociateGovernedTerms` | Grants permission to associate governed terms to an asset | Write | not listed | not listed |
| `datazone:BatchGetAttributesMetadata` | Grants permission to retrieve attributes metadata | Read | not listed | not listed |
| `datazone:BatchGetCell` | Grants permission to batch get cells | Read | not listed | not listed |
| `datazone:BatchGetCellRun` | Grants permission to batch get cell runs | Read | not listed | not listed |
| `datazone:BatchPutAttributesMetadata` | Grants permission to create and update attributes metadata | Write | not listed | not listed |
| `datazone:CancelMessage` | Grants permission to cancel an in-progress agent response | Write | not listed | not listed |
| `datazone:CancelMetadataGenerationRun` | Grants permission to cancel metadata generation run | Write | not listed | not listed |
| `datazone:CancelSubscription` | Grants permission to revoke or unsubscribe an approved subscription to Data Asset | Write | not listed | not listed |
| `datazone:CreateAccountPool` | Grants permission to create an account pool | Write | not listed | not listed |
| `datazone:CreateAsset` | Grants permission to create asset | Write | not listed | not listed |
| `datazone:CreateAssetFilter` | Grants permission to create asset filter | Write | not listed | not listed |
| `datazone:CreateAssetRevision` | Grants permission to create new revision of an asset | Write | not listed | not listed |
| `datazone:CreateAssetType` | Grants permission to create an asset type | Write | not listed | not listed |
| `datazone:CreateCell` | Grants permission to create cells | Write | not listed | not listed |
| `datazone:CreateCellRun` | Grants permission to create cell runs | Write | not listed | not listed |
| `datazone:CreateConnection` | Grants permission to create connections | Write | not listed | not listed |
| `datazone:CreateDataApp` | Grants permission to create data apps | Write | not listed | not listed |
| `datazone:CreateDataProduct` | Grants permission to create data product | Write | not listed | not listed |
| `datazone:CreateDataProductRevision` | Grants permission to create data product revision | Write | not listed | not listed |
| `datazone:CreateDataSource` | Grants permission to create a new DataSource | Write | not listed | not listed |
| `datazone:CreateDesignation` | Grants permission to create a designation | Write | not listed | not listed |
| `datazone:CreateDomain` | Grants permission to provision a domain which is a top level entity that contains other Amazon DataZone resources | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `datazone:CreateDomainUnit` | Grants permission to create a domain unit | Write | not listed | not listed |
| `datazone:CreateEnvironment` | Grants permission to create a collection of configurated resources used to publish and subscribe to data | Write | not listed | not listed |
| `datazone:CreateEnvironmentAction` | Grants permission to create an environment action in a default service blueprint environment | Write | not listed | not listed |
| `datazone:CreateEnvironmentBlueprint` | Grants permission to create a custom Environment Blueprint that allow user to add Environments to their Project | Write | not listed | not listed |
| `datazone:CreateEnvironmentProfile` | Grants permission to create a template from a Blueprint that can be used to create a Environment | Write | not listed | not listed |
| `datazone:CreateFormType` | Grants permission to create a form type or a new revision of it | Write | not listed | not listed |
| `datazone:CreateGlossary` | Grants permission to create a business glossary | Write | not listed | not listed |
| `datazone:CreateGlossaryTerm` | Grants permission to create a glossary term | Write | not listed | not listed |
| `datazone:CreateGroupProfile` | Grants permission to create a DataZone group profile for an IAM Identity Center group | Write | not listed | not listed |
| `datazone:CreateListingChangeSet` | Grants permission to create listing change set | Write | not listed | not listed |
| `datazone:CreateNotebook` | Grants permission to create notebooks | Write | not listed | not listed |
| `datazone:CreateNotificationPreference` | Grants permission to create a notification preference | Write | not listed | not listed |
| `datazone:CreateProject` | Grants permission to create a Project to enable your team to publish and subscribe to data | Write | not listed | not listed |
| `datazone:CreateProjectMembership` | Grants permission to add a user to a Project | Write | not listed | not listed |
| `datazone:CreateProjectProfile` | Grants permission to create a project profile | Write | not listed | not listed |
| `datazone:CreateRule` | Grants permission to create rule | Write | not listed | not listed |
| `datazone:CreateSubscriptionGrant` | Grants permission to create a grant for an approved subscription on a subscription target | Write | not listed | not listed |
| `datazone:CreateSubscriptionRequest` | Grants permission to create a subscription request for a Data Asset | Write | not listed | not listed |
| `datazone:CreateSubscriptionTarget` | Grants permission to create a subscription target for a Environment in the project | Write | not listed | not listed |
| `datazone:CreateUIConfiguration` | Grants permission to create a UI configuration | Write | not listed | not listed |
| `datazone:CreateUserProfile` | Grants permission to create a user profile for an existing user in the customers IAM Identity Center | Write | not listed | not listed |
| `datazone:DeleteAccountPool` | Grants permission to delete an account pool | Write | not listed | not listed |
| `datazone:DeleteAgentApprovalPolicy` | Grants permission to delete an agent approval policy | Write | not listed | not listed |
| `datazone:DeleteAsset` | Grants permission to delete an asset | Write | not listed | not listed |
| `datazone:DeleteAssetFilter` | Grants permission to delete asset filter | Write | not listed | not listed |
| `datazone:DeleteAssetType` | Grants permission to delete an asset type | Write | not listed | not listed |
| `datazone:DeleteCell` | Grants permission to delete cells | Write | not listed | not listed |
| `datazone:DeleteCellRun` | Grants permission to delete cell runs | Write | not listed | not listed |
| `datazone:DeleteConnection` | Grants permission to delete connections | Write | not listed | not listed |
| `datazone:DeleteConversation` | Grants permission to delete conversations | Write | not listed | not listed |
| `datazone:DeleteDataApp` | Grants permission to delete data apps | Write | not listed | not listed |
| `datazone:DeleteDataExportConfiguration` | Grants permission to delete DataZone catalog data export configuration | Write | not listed | not listed |
| `datazone:DeleteDataProduct` | Grants permission to delete data product | Write | not listed | not listed |
| `datazone:DeleteDataSource` | Grants permission to update existing DataSource | Write | not listed | not listed |
| `datazone:DeleteDesignation` | Grants permission to delete a designation | Write | not listed | not listed |
| `datazone:DeleteDomain` | Grants permission to delete a provisioned domain | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `datazone:DeleteDomainUnit` | Grants permission to delete an existing domain unit | Write | not listed | not listed |
| `datazone:DeleteEnvironment` | Grants permission to Delete Environment | Write | not listed | not listed |
| `datazone:DeleteEnvironmentAction` | Grants permission to delete an environment action in a default service blueprint environment | Write | not listed | not listed |
| `datazone:DeleteEnvironmentBlueprint` | Grants permission to delete Environment Blueprint | Write | not listed | not listed |
| `datazone:DeleteEnvironmentBlueprintConfiguration` | Grants permission to delete environment blueprint configuration | Write | not listed | not listed |
| `datazone:DeleteEnvironmentProfile` | Grants permission to delete Environment Profile | Write | not listed | not listed |
| `datazone:DeleteFormType` | Grants permission to delete a form type | Write | not listed | not listed |
| `datazone:DeleteGlossary` | Grants permission to delete a business glossary | Write | not listed | not listed |
| `datazone:DeleteGlossaryTerm` | Grants permission to delete a glossary term | Write | not listed | not listed |
| `datazone:DeleteLineageEvent` | Grants permission to delete lineage events | Write | not listed | not listed |
| `datazone:DeleteListing` | Grants permission to delete listing | Write | not listed | not listed |
| `datazone:DeleteNotebook` | Grants permission to delete notebooks | Write | not listed | not listed |
| `datazone:DeleteNotificationPreference` | Grants permission to delete a notification preference | Write | not listed | not listed |
| `datazone:DeleteProject` | Grants permission to delete a Project that enables your team to publish and subscribe to data | Write | not listed | not listed |
| `datazone:DeleteProjectMembership` | Grants permission to remove a user from a project | Write | not listed | not listed |
| `datazone:DeleteProjectProfile` | Grants permission to delete a project profile | Write | not listed | not listed |
| `datazone:DeleteRule` | Grants permission to delete rule | Write | not listed | not listed |
| `datazone:DeleteSubscriptionGrant` | Grants permission to delete a subscription grant from a subscription target | Write | not listed | not listed |
| `datazone:DeleteSubscriptionRequest` | Grants permission to delete a pending subscription request for a Data Asset | Write | not listed | not listed |
| `datazone:DeleteSubscriptionTarget` | Grants permission to delete a subscription target from a Environment in the project | Write | not listed | not listed |
| `datazone:DeleteTimeSeriesDataPoints` | Grants permission to delete existing TimeSeriesDataPoints | Write | not listed | not listed |
| `datazone:DeleteUIConfiguration` | Grants permission to delete a UI configuration | Write | not listed | not listed |
| `datazone:DeregisterAgentArtifact` | Grants permission to deregister agent artifacts | Write | not listed | not listed |
| `datazone:DisassociateEnvironmentRole` | Grants permission to disassociate a role in a default service blueprint environment | Write | not listed | not listed |
| `datazone:DisassociateGovernedTerms` | Grants permission to disassociate governed terms to an asset | Write | not listed | not listed |
| `datazone:GenerateCode` | Grants permission to generate code | Write | not listed | not listed |
| `datazone:GetAccountPool` | Grants permission to get account pool details | Read | not listed | not listed |
| `datazone:GetAgentApprovalPolicy` | Grants permission to get an agent approval policy | Read | not listed | not listed |
| `datazone:GetAsset` | Grants permission to retrieve an asset | Read | not listed | not listed |
| `datazone:GetAssetFilter` | Grants permission to get asset filter | Read | not listed | not listed |
| `datazone:GetAssetType` | Grants permission to get an asset type | Read | not listed | not listed |
| `datazone:GetCell` | Grants permission to get cells | Read | not listed | not listed |
| `datazone:GetCellRun` | Grants permission to get cell runs | Read | not listed | not listed |
| `datazone:GetCellRunResult` | Grants permission to get cell run result | Read | not listed | not listed |
| `datazone:GetCompute` | Grants permission to get compute | Read | not listed | not listed |
| `datazone:GetConnection` | Grants permission to get connections | Read | not listed | not listed |
| `datazone:GetConversation` | Grants permission to get conversations | Read | not listed | not listed |
| `datazone:GetCurrentEffectivePolicy` | Grants permission to Get Current Effective Policy | Read | not listed | not listed |
| `datazone:GetDataApp` | Grants permission to get data apps | Read | not listed | not listed |
| `datazone:GetDataExportConfiguration` | Grants permission to retrieve DataZone catalog data export configuration | Read | not listed | not listed |
| `datazone:GetDataProduct` | Grants permission to get data product | Read | not listed | not listed |
| `datazone:GetDataSource` | Grants permission to Get a existing DataSource in Amazon DataZone using its identifier | Read | not listed | not listed |
| `datazone:GetDataSourceRun` | Grants permission to get DataSource run job in Amazon DataZone using it's identifier | Read | not listed | not listed |
| `datazone:GetDesignation` | Grants permission to retrieve information about a designation | Read | not listed | not listed |
| `datazone:GetDomain` | Grants permission to retrieve information about a domain | Read | domain\* | `aws:ResourceTag/${TagKey}` |
| `datazone:GetDomainUnit` | Grants permission to get an existing domain unit | Read | not listed | not listed |
| `datazone:GetEffectiveUICustomization` | Grants permission to get the effective UI customization | Read | not listed | not listed |
| `datazone:GetEnvironment` | Grants permission to get Environment details | Read | not listed | not listed |
| `datazone:GetEnvironmentAction` | Grants permission to get an environment action in a default service blueprint environment | Read | not listed | not listed |
| `datazone:GetEnvironmentBlueprint` | Grants permission to get Environment Blueprint details | Read | not listed | not listed |
| `datazone:GetEnvironmentBlueprintConfiguration` | Grants permission to get environment blueprint configuration | Read | not listed | not listed |
| `datazone:GetEnvironmentCredentials` | Grants permission to get short term credentials that assume the Environment user role | Read | not listed | not listed |
| `datazone:GetEnvironmentProfile` | Grants permission to get Environment Profile details | Read | not listed | not listed |
| `datazone:GetFormType` | Grants permission to get a form type | Read | not listed | not listed |
| `datazone:GetGlossary` | Grants permission to get a business glossary | Read | not listed | not listed |
| `datazone:GetGlossaryTerm` | Grants permission to get a glossary term | Read | not listed | not listed |
| `datazone:GetGroupProfile` | Grants permission to retrieve an existing DataZone group profile | Read | not listed | not listed |
| `datazone:GetIamPortalLoginUrl` | Grants permission to an IAM principal to log into the DataZone Portal | Permissions management, Write | not listed | not listed |
| `datazone:GetJobRun` | Grants permission to get job runs | Read | not listed | not listed |
| `datazone:GetLineageEvent` | Grants permission to get lineage events | Read | not listed | not listed |
| `datazone:GetLineageNode` | Grants permission to get the lineage node | Read | not listed | not listed |
| `datazone:GetListing` | Grants permission to get listing | Read | not listed | not listed |
| `datazone:GetMetadataGenerationRun` | Grants permission to get metadata generation run | Read | not listed | not listed |
| `datazone:GetNotebook` | Grants permission to get notebooks | Read | not listed | not listed |
| `datazone:GetNotebookCompute` | Grants permission to get notebook compute | Read | not listed | not listed |
| `datazone:GetNotebookExport` | Grants permission to get notebook exports | Read | not listed | not listed |
| `datazone:GetNotebookRun` | Grants permission to get a notebook run | Read | not listed | not listed |
| `datazone:GetNotificationPreference` | Grants permission to get a notification preference | Read | not listed | not listed |
| `datazone:GetProject` | Grants permission to get Project details | Read | not listed | not listed |
| `datazone:GetProjectProfile` | Grants permission to get project profile details | Read | not listed | not listed |
| `datazone:GetRule` | Grants permission to get rule | Read | not listed | not listed |
| `datazone:GetSubscription` | Grants permission to retrieve a subscription | Read | not listed | not listed |
| `datazone:GetSubscriptionGrant` | Grants permission to retireve a subscription grant | Read | not listed | not listed |
| `datazone:GetSubscriptionRequestDetails` | Grants permission to reject a subscription request for a Data Asset | Read | not listed | not listed |
| `datazone:GetSubscriptionTarget` | Grants permission to retireve details of subscription target | Read | not listed | not listed |
| `datazone:GetSystemTableExportConfiguration` | Grants permission to get a system table export configuration | Read | not listed | not listed |
| `datazone:GetTimeSeriesDataPoint` | Grants permission to get an existing TimeSeriesDataPoints in Amazon DataZone using its identifier | Read | not listed | not listed |
| `datazone:GetUIConfiguration` | Grants permission to get a UI configuration | Read | not listed | not listed |
| `datazone:GetUpdateEligibility` | Grants permission to get update eligibility status for project constructs | Read | not listed | not listed |
| `datazone:GetUserProfile` | Grants permission to retrieve a user profile for an existing user in the DataZone Domain | Read | not listed | not listed |
| `datazone:InvokeAgent` | Grants permission to invoke agent | Write | not listed | not listed |
| `datazone:ListAccountEnvironments` | Grants permission to list Environments across all domains in an AWS Account | List | not listed | not listed |
| `datazone:ListAccountPools` | Grants permission to list account pools | List | not listed | not listed |
| `datazone:ListAccountsInAccountPool` | Grants permission to list accounts in an account pool | List | not listed | not listed |
| `datazone:ListAgentArtifacts` | Grants permission to list agent artifacts | List | not listed | not listed |
| `datazone:ListAgentSessionRecords` | Grants permission to list agent session records | List | not listed | not listed |
| `datazone:ListAssetFilters` | Grants permission to list asset filters | List | not listed | not listed |
| `datazone:ListAssetRevisions` | Grants permission to list revisions of an asset | List | not listed | not listed |
| `datazone:ListCellRuns` | Grants permission to list cell runs | List | not listed | not listed |
| `datazone:ListConnections` | Grants permission to list connections | List | not listed | not listed |
| `datazone:ListConversations` | Grants permission to list conversations | List | not listed | not listed |
| `datazone:ListDataApps` | Grants permission to list data apps | List | not listed | not listed |
| `datazone:ListDataProductRevisions` | Grants permission to list data product revisions | List | not listed | not listed |
| `datazone:ListDataSourceRunActivities` | Grants permission to list DataSource runs job's activities on Asset | List | not listed | not listed |
| `datazone:ListDataSourceRuns` | Grants permission to list DataSource runs job | List | not listed | not listed |
| `datazone:ListDataSources` | Grants permission to list existing DataSources | List | not listed | not listed |
| `datazone:ListDeployableEnvironmentBlueprints` | Grants permission to list deployable environment blueprints | List | not listed | not listed |
| `datazone:ListDesignations` | Grants permission to list designations | List | not listed | not listed |
| `datazone:ListDomainUnitsForParent` | Grants permission to list child domain units for a given parent domain unit | List | not listed | not listed |
| `datazone:ListDomains` | Grants permission to retrieve all domains | List | not listed | not listed |
| `datazone:ListEntityOwners` | Grants permission to list owners of an entity like domain unit | List | not listed | not listed |
| `datazone:ListEnvironmentActions` | Grants permission to list environment actions in a default service blueprint environment | List | not listed | not listed |
| `datazone:ListEnvironmentBlueprintConfigurations` | Grants permission to list environment blueprint configurations | List | not listed | not listed |
| `datazone:ListEnvironmentBlueprints` | Grants permission to list Domain for Environment Blueprints | List | not listed | not listed |
| `datazone:ListEnvironmentProfiles` | Grants permission to list Domain for Environment Profiles | List | not listed | not listed |
| `datazone:ListEnvironments` | Grants permission to show Environments in the Domain | List | not listed | not listed |
| `datazone:ListGroupsForUser` | Grants permission to list all the DataZone group profiles that the DataZone user profile is a member of | List | not listed | not listed |
| `datazone:ListJobRuns` | Grants permission to list job runs | List | not listed | not listed |
| `datazone:ListLineageEvents` | Grants permission to list lineage events | List | not listed | not listed |
| `datazone:ListLineageNodeHistory` | Grants permission to list historical versions of lineage node | List | not listed | not listed |
| `datazone:ListMetadataGenerationRuns` | Grants permission to list metadata generation runs | List | not listed | not listed |
| `datazone:ListNotebookRuns` | Grants permission to list notebook runs | List | not listed | not listed |
| `datazone:ListNotebooks` | Grants permission to list notebooks | List | not listed | not listed |
| `datazone:ListNotifications` | Grants permission to list notifications and events for a datazone user | List | not listed | not listed |
| `datazone:ListPolicyGrants` | Grants permission to list policy grants | List | not listed | not listed |
| `datazone:ListProjectMemberships` | Grants permission to list Project Members | List | not listed | not listed |
| `datazone:ListProjectProfiles` | Grants permission to list project profiles | List | not listed | not listed |
| `datazone:ListProjects` | Grants permission to list Projects | List | not listed | not listed |
| `datazone:ListRules` | Grants permission to list rules | List | not listed | not listed |
| `datazone:ListSharedDataApps` | Grants permission to list shared data apps | List | not listed | not listed |
| `datazone:ListSubscriptionGrants` | Grants permission to List subscription grants for a subscribed principal | List | not listed | not listed |
| `datazone:ListSubscriptionRequests` | Grants permission to list subscription requests | List | not listed | not listed |
| `datazone:ListSubscriptionTargets` | Grants permission to list subscription targets | List | not listed | not listed |
| `datazone:ListSubscriptions` | Grants permission to list subscriptions | List | not listed | not listed |
| `datazone:ListTagsForResource` | Grants permission to retrieve all tags associated with a resource | Read | domain | `aws:ResourceTag/${TagKey}` |
| `datazone:ListTimeSeriesDataPoints` | Grants permission to list existing TimeSeriesDataPoints | List | not listed | not listed |
| `datazone:ListUIConfigurations` | Grants permission to list UI configurations | List | not listed | not listed |
| `datazone:PostLineageEvent` | Grants permission to post lineage events | Write | not listed | not listed |
| `datazone:PostTimeSeriesDataPoints` | Grants permission to post a new TimeSeriesDataPoints | Write | not listed | not listed |
| `datazone:PutAgentApprovalPolicy` | Grants permission to create or update an agent approval policy | Write | not listed | not listed |
| `datazone:PutCellRunResult` | Grants permission to put cell run results | Write | not listed | not listed |
| `datazone:PutDataExportConfiguration` | Grants permission to create and update DataZone catalog data export configuration | Write | not listed | not listed |
| `datazone:PutEnvironmentBlueprintConfiguration` | Grants permission to put environment blueprint configuration | Write | not listed | not listed |
| `datazone:PutSystemTableExportConfiguration` | Grants permission to put a system table export configuration | Write | not listed | not listed |
| `datazone:QueryGraph` | Grants permission to query graph | List | not listed | not listed |
| `datazone:RegisterAgentArtifact` | Grants permission to register agent artifacts | Write | not listed | not listed |
| `datazone:RejectPredictions` | Grants permission to reject prediction | Write | not listed | not listed |
| `datazone:RejectSubscriptionRequest` | Grants permission to reject a subscription request for a Data Asset | Write | not listed | not listed |
| `datazone:RemoveEntityOwner` | Grants permission to remove an existing owner of an entity like domain unit | Write | not listed | not listed |
| `datazone:RemovePolicyGrant` | Grants permission to remove a policy grant | Permissions management, Write | not listed | not listed |
| `datazone:RevokeSubscription` | Grants permission to revoke a subscription | Permissions management, Write | not listed | not listed |
| `datazone:Search` | Grants permission to search datazone entities | List | not listed | not listed |
| `datazone:SearchGroupProfiles` | Grants permission to search DataZone group profiles and IAM Identity Center groups | List | not listed | not listed |
| `datazone:SearchListings` | Grants permission to search listings | List | not listed | not listed |
| `datazone:SearchTypes` | Grants permission to search types such asset types and form types in a domain | List | not listed | not listed |
| `datazone:SearchUserProfiles` | Grants permission to search DataZone user profiles, IAM Identity Center users, and DataZone IAM principal profiles | List | not listed | not listed |
| `datazone:SendMessage` | Grants permission to send messages | Write | not listed | not listed |
| `datazone:StartCompute` | Grants permission to start compute | Write | not listed | not listed |
| `datazone:StartConversation` | Grants permission to start conversations | Write | not listed | not listed |
| `datazone:StartDataSourceRun` | Grants permission to start a DataSource run job | Write | not listed | not listed |
| `datazone:StartMetadataGenerationRun` | Grants permission to start metadata generation run | Write | not listed | not listed |
| `datazone:StartNotebookCompute` | Grants permission to start notebook compute | Write | not listed | not listed |
| `datazone:StartNotebookExport` | Grants permission to export notebooks | Write | not listed | not listed |
| `datazone:StartNotebookImport` | Grants permission to import notebooks | Write | not listed | not listed |
| `datazone:StartNotebookRun` | Grants permission to start a notebook run | Write | not listed | not listed |
| `datazone:StartNotebookSync` | Grants permission to start notebook sync | Write | not listed | not listed |
| `datazone:StopAgent` | Grants permission to stop agent | Write | not listed | not listed |
| `datazone:StopCompute` | Grants permission to stop compute | Write | not listed | not listed |
| `datazone:StopMetadataGenerationRun` | Grants permission to stop metadata generation run | Write | not listed | not listed |
| `datazone:StopNotebookCompute` | Grants permission to stop notebook compute | Write | not listed | not listed |
| `datazone:StopNotebookRun` | Grants permission to stop a notebook run | Write | not listed | not listed |
| `datazone:TagResource` | Grants permission to add or update tags to a resource | Tagging, Write | domain\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `datazone:UntagResource` | Grants permission to remove tags associated with a resource | Tagging, Write | domain\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `datazone:UpdateAccountPool` | Grants permission to update an account pool | Write | not listed | not listed |
| `datazone:UpdateAssetFilter` | Grants permission to update asset filter | Write | not listed | not listed |
| `datazone:UpdateAssetOwner` | Grants permission to update the owning project of the asset | Write | not listed | not listed |
| `datazone:UpdateCell` | Grants permission to update cells | Write | not listed | not listed |
| `datazone:UpdateCellRun` | Grants permission to update cell runs | Write | not listed | not listed |
| `datazone:UpdateConnection` | Grants permission to update connections | Write | not listed | not listed |
| `datazone:UpdateConversation` | Grants permission to update conversations | Write | not listed | not listed |
| `datazone:UpdateDataApp` | Grants permission to update data apps | Write | not listed | not listed |
| `datazone:UpdateDataSource` | Grants permission to update existing DataSource | Write | not listed | not listed |
| `datazone:UpdateDesignation` | Grants permission to update a designation | Write | not listed | not listed |
| `datazone:UpdateDomain` | Grants permission to update information for a domain | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `datazone:UpdateDomainUnit` | Grants permission to update an existing domain unit | Write | not listed | not listed |
| `datazone:UpdateEnvironment` | Grants permission to update Environment settings | Write | not listed | not listed |
| `datazone:UpdateEnvironmentAction` | Grants permission to update an environment action in a default service blueprint environment | Write | not listed | not listed |
| `datazone:UpdateEnvironmentBlueprint` | Grants permission to update Environment Blueprint settings | Write | not listed | not listed |
| `datazone:UpdateEnvironmentProfile` | Grants permission to update EnvironmentProfile configuration | Write | not listed | not listed |
| `datazone:UpdateGlossary` | Grants permission to update a business glossary | Write | not listed | not listed |
| `datazone:UpdateGlossaryTerm` | Grants permission to update a glossary term | Write | not listed | not listed |
| `datazone:UpdateGroupProfile` | Grants permission to update a DataZone group profile | Write | not listed | not listed |
| `datazone:UpdateNotebook` | Grants permission to update notebooks | Write | not listed | not listed |
| `datazone:UpdateNotificationPreference` | Grants permission to update a notification preference | Write | not listed | not listed |
| `datazone:UpdateProject` | Grants permission to update a Project that enables your team to publish and subscribe to data | Write | not listed | not listed |
| `datazone:UpdateProjectProfile` | Grants permission to update a project profile | Write | not listed | not listed |
| `datazone:UpdateRule` | Grants permission to update rule | Write | not listed | not listed |
| `datazone:UpdateSubscriptionGrantStatus` | Grants permission to update a subscription grant status for custom grants | Write | not listed | not listed |
| `datazone:UpdateSubscriptionRequest` | Grants permission to update business reason for subscription request for a Data Asset | Write | not listed | not listed |
| `datazone:UpdateSubscriptionTarget` | Grants permission to update a subscription target | Write | not listed | not listed |
| `datazone:UpdateUIConfiguration` | Grants permission to update a UI configuration | Write | not listed | not listed |
| `datazone:UpdateUserProfile` | Grants permission to update a DataZone user profile | Write | not listed | not listed |
| `datazone:ValidatePolicy` | Valite the Cedar Policy's correctness | Read | not listed | not listed |
| `datazone:BatchDeleteLinkedTypes` | Grants permission to remove linked type items from an Amazon DataZone Domain | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `datazone:BatchPutLinkedTypes` | Grants permission to put linked type items to an Amazon DataZone Domain | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `datazone:BatchUpdateNotifications` | Grants permission to update mutable fields of the calling user's own notifications | Write | not listed | not listed |
| `datazone:DeleteDomainSharingPolicy` | Grants permission to delete a resource policy for a DataZone Domain | Permissions management, Write | not listed | not listed |
| `datazone:GetDomainExecutionRoleCredentials` | Grants permission to use features that require access to domain execution role credentials | Read | not listed | not listed |
| `datazone:GetDomainSharingPolicy` | Grants permission to retrieve a resource policy for a DataZone Domain | Read | not listed | not listed |
| `datazone:GetEnvironmentActionLink` | Grants permission to get environment action link | Read | not listed | not listed |
| `datazone:GetSubscriptionEligibility` | Grants permission to get subscription eligibilty | Read | not listed | not listed |
| `datazone:ListEnvironmentBlueprintConfigurationSummaries` | Grants permission to list environment blueprint configuration summaries | List | not listed | not listed |
| `datazone:ListLinkedTypes` | Grants permission to list linked type items linked to an Amazon DataZone Domain | List | domain\* | `aws:ResourceTag/${TagKey}` |
| `datazone:ListWarehouseMetadata` | Grants permission to list available Manager Secrets | List | not listed | not listed |
| `datazone:ProvisionDomain` | Grants permission to provision domain with default project setup | Write | not listed | not listed |
| `datazone:PutDomainSharingPolicy` | Grants permission to add a resource policy for a DataZone Domain | Permissions management, Write | not listed | not listed |
| `datazone:RefreshToken` | Grants permission to refresh token | Write | not listed | not listed |
| `datazone:SearchRules` | Grants permission to search rules | List | not listed | not listed |
| `datazone:SsoLogin` | Grants permission to login using SSO | Write | not listed | not listed |
| `datazone:SsoLogout` | Grants permission to logout as SSO user | Write | not listed | not listed |
| `datazone:StartAccountBootstrapAction` | Grants permission to start account bootstrap action for a domain | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `datazone:UpdateDataSourceRunActivities` | Grants permission to update data source run activities | Write | not listed | not listed |
| `datazone:UpdateEnvironmentConfiguration` | Grants permission to update environment configuration | Write | not listed | not listed |
| `datazone:UpdateEnvironmentDeploymentStatus` | Grants permission to update status of the Environment deployment | Write | not listed | not listed |
| `datazone:ValidatePassRole` | Grants permission to validate pass role | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `domain` | `arn:${Partition}:datazone:${Region}:${Account}:domain/${DomainId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `datazone:domainId` | Filters access by the domain ID passed in the request | String |
| `datazone:projectId` | Filters access by the project ID passed in the request | String |
| `datazone:userId` | Filters access by the user ID passed in the request | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AcceptPredictions` | not listed | `datazone:AcceptPredictions` |
| `AcceptSubscriptionRequest` | not listed | `datazone:AcceptSubscriptionRequest` |
| `AddEntityOwner` | not listed | `datazone:AddEntityOwner` |
| `AddPolicyGrant` | not listed | `datazone:AddPolicyGrant` |
| `AssociateEnvironmentRole` | not listed | `datazone:AssociateEnvironmentRole`, `iam:PassRole` |
| `AssociateGovernedTerms` | not listed | `datazone:AssociateGovernedTerms` |
| `BatchGetAttributesMetadata` | not listed | `datazone:BatchGetAttributesMetadata` |
| `BatchPutAttributesMetadata` | not listed | `datazone:BatchPutAttributesMetadata` |
| `CancelMetadataGenerationRun` | not listed | `datazone:CancelMetadataGenerationRun` |
| `CancelSubscription` | not listed | `datazone:CancelSubscription` |
| `CreateAccountPool` | not listed | `datazone:CreateAccountPool`, `iam:PassRole` |
| `CreateAsset` | not listed | `datazone:CreateAsset` |
| `CreateAssetFilter` | not listed | `datazone:CreateAssetFilter` |
| `CreateAssetRevision` | not listed | `datazone:CreateAssetRevision` |
| `CreateAssetType` | not listed | `datazone:CreateAssetType` |
| `CreateConnection` | not listed | `datazone:CreateConnection`, `iam:PassRole` |
| `CreateDataProduct` | not listed | `datazone:CreateDataProduct` |
| `CreateDataProductRevision` | not listed | `datazone:CreateDataProductRevision` |
| `CreateDataSource` | not listed | `datazone:CreateDataSource`, `iam:PassRole` |
| `CreateDesignation` | not listed | `datazone:CreateDesignation` |
| `CreateDomain` | not listed | `datazone:CreateDomain`, `datazone:TagResource`, `iam:PassRole` |
| `CreateDomainUnit` | not listed | `datazone:CreateDomainUnit` |
| `CreateEnvironment` | not listed | `datazone:CreateEnvironment` |
| `CreateEnvironmentAction` | not listed | `datazone:CreateEnvironmentAction` |
| `CreateEnvironmentBlueprint` | not listed | `datazone:CreateEnvironmentBlueprint` |
| `CreateEnvironmentProfile` | not listed | `datazone:CreateEnvironmentProfile` |
| `CreateFormType` | not listed | `datazone:CreateFormType` |
| `CreateGlossary` | not listed | `datazone:CreateGlossary` |
| `CreateGlossaryTerm` | not listed | `datazone:CreateGlossaryTerm` |
| `CreateGroupProfile` | not listed | `datazone:CreateGroupProfile` |
| `CreateListingChangeSet` | not listed | `datazone:CreateListingChangeSet` |
| `CreateNotebook` | not listed | `datazone:CreateNotebook` |
| `CreateProject` | not listed | `datazone:CreateProject`, `iam:PassRole` |
| `CreateProjectMembership` | not listed | `datazone:CreateProjectMembership` |
| `CreateProjectProfile` | not listed | `datazone:CreateProjectProfile` |
| `CreateRule` | not listed | `datazone:CreateRule` |
| `CreateSubscriptionGrant` | not listed | `datazone:CreateSubscriptionGrant` |
| `CreateSubscriptionRequest` | not listed | `datazone:CreateSubscriptionRequest` |
| `CreateSubscriptionTarget` | not listed | `datazone:CreateSubscriptionTarget`, `iam:PassRole` |
| `CreateUserProfile` | not listed | `datazone:CreateUserProfile` |
| `DeleteAccountPool` | not listed | `datazone:DeleteAccountPool` |
| `DeleteAsset` | not listed | `datazone:DeleteAsset` |
| `DeleteAssetFilter` | not listed | `datazone:DeleteAssetFilter` |
| `DeleteAssetType` | not listed | `datazone:DeleteAssetType` |
| `DeleteConnection` | not listed | `datazone:DeleteConnection` |
| `DeleteDataExportConfiguration` | not listed | `datazone:DeleteDataExportConfiguration` |
| `DeleteDataProduct` | not listed | `datazone:DeleteDataProduct` |
| `DeleteDataSource` | not listed | `datazone:DeleteDataSource` |
| `DeleteDesignation` | not listed | `datazone:DeleteDesignation` |
| `DeleteDomain` | not listed | `datazone:DeleteDomain` |
| `DeleteDomainUnit` | not listed | `datazone:DeleteDomainUnit` |
| `DeleteEnvironment` | not listed | `datazone:DeleteEnvironment` |
| `DeleteEnvironmentAction` | not listed | `datazone:DeleteEnvironmentAction` |
| `DeleteEnvironmentBlueprint` | not listed | `datazone:DeleteEnvironmentBlueprint` |
| `DeleteEnvironmentBlueprintConfiguration` | not listed | `datazone:DeleteEnvironmentBlueprintConfiguration` |
| `DeleteEnvironmentProfile` | not listed | `datazone:DeleteEnvironmentProfile` |
| `DeleteFormType` | not listed | `datazone:DeleteFormType` |
| `DeleteGlossary` | not listed | `datazone:DeleteGlossary` |
| `DeleteGlossaryTerm` | not listed | `datazone:DeleteGlossaryTerm` |
| `DeleteLineageEvent` | not listed | `datazone:DeleteLineageEvent` |
| `DeleteListing` | not listed | `datazone:DeleteListing` |
| `DeleteNotebook` | not listed | `datazone:DeleteNotebook` |
| `DeleteProject` | not listed | `datazone:DeleteProject` |
| `DeleteProjectMembership` | not listed | `datazone:DeleteProjectMembership` |
| `DeleteProjectProfile` | not listed | `datazone:DeleteProjectProfile` |
| `DeleteRule` | not listed | `datazone:DeleteRule` |
| `DeleteSubscriptionGrant` | not listed | `datazone:DeleteSubscriptionGrant` |
| `DeleteSubscriptionRequest` | not listed | `datazone:DeleteSubscriptionRequest` |
| `DeleteSubscriptionTarget` | not listed | `datazone:DeleteSubscriptionTarget` |
| `DeleteTimeSeriesDataPoints` | not listed | `datazone:DeleteTimeSeriesDataPoints` |
| `DisassociateEnvironmentRole` | not listed | `datazone:DisassociateEnvironmentRole` |
| `DisassociateGovernedTerms` | not listed | `datazone:DisassociateGovernedTerms` |
| `GetAccountPool` | not listed | `datazone:GetAccountPool` |
| `GetAsset` | not listed | `datazone:GetAsset` |
| `GetAssetFilter` | not listed | `datazone:GetAssetFilter` |
| `GetAssetType` | not listed | `datazone:GetAssetType` |
| `GetConnection` | not listed | `datazone:GetConnection` |
| `GetDataExportConfiguration` | not listed | `datazone:GetDataExportConfiguration` |
| `GetDataProduct` | not listed | `datazone:GetDataProduct` |
| `GetDataSource` | not listed | `datazone:GetDataSource` |
| `GetDataSourceRun` | not listed | `datazone:GetDataSourceRun` |
| `GetDesignation` | not listed | `datazone:GetDesignation` |
| `GetDomain` | not listed | `datazone:GetDomain` |
| `GetDomainUnit` | not listed | `datazone:GetDomainUnit` |
| `GetEnvironment` | not listed | `datazone:GetEnvironment` |
| `GetEnvironmentAction` | not listed | `datazone:GetEnvironmentAction` |
| `GetEnvironmentBlueprint` | not listed | `datazone:GetEnvironmentBlueprint` |
| `GetEnvironmentBlueprintConfiguration` | not listed | `datazone:GetEnvironmentBlueprintConfiguration` |
| `GetEnvironmentCredentials` | not listed | `datazone:GetEnvironmentCredentials` |
| `GetEnvironmentProfile` | not listed | `datazone:GetEnvironmentProfile` |
| `GetFormType` | not listed | `datazone:GetFormType` |
| `GetGlossary` | not listed | `datazone:GetGlossary` |
| `GetGlossaryTerm` | not listed | `datazone:GetGlossaryTerm` |
| `GetGroupProfile` | not listed | `datazone:GetGroupProfile` |
| `GetIamPortalLoginUrl` | not listed | `datazone:GetIamPortalLoginUrl` |
| `GetJobRun` | not listed | `datazone:GetJobRun` |
| `GetLineageEvent` | not listed | `datazone:GetLineageEvent` |
| `GetLineageNode` | not listed | `datazone:GetLineageNode` |
| `GetListing` | not listed | `datazone:GetListing` |
| `GetMetadataGenerationRun` | not listed | `datazone:GetMetadataGenerationRun` |
| `GetNotebook` | not listed | `datazone:GetNotebook` |
| `GetNotebookExport` | not listed | `datazone:GetNotebookExport` |
| `GetNotebookRun` | not listed | `datazone:GetNotebookRun` |
| `GetProject` | not listed | `datazone:GetProject` |
| `GetProjectProfile` | not listed | `datazone:GetProjectProfile` |
| `GetRule` | not listed | `datazone:GetRule` |
| `GetSubscription` | not listed | `datazone:GetSubscription` |
| `GetSubscriptionGrant` | not listed | `datazone:GetSubscriptionGrant` |
| `GetSubscriptionRequestDetails` | not listed | `datazone:GetSubscriptionRequestDetails` |
| `GetSubscriptionTarget` | not listed | `datazone:GetSubscriptionTarget` |
| `GetTimeSeriesDataPoint` | not listed | `datazone:GetTimeSeriesDataPoint` |
| `GetUserProfile` | not listed | `datazone:GetUserProfile` |
| `ListAccountPools` | not listed | `datazone:ListAccountPools` |
| `ListAccountsInAccountPool` | not listed | `datazone:ListAccountsInAccountPool` |
| `ListAssetFilters` | not listed | `datazone:ListAssetFilters` |
| `ListAssetRevisions` | not listed | `datazone:ListAssetRevisions` |
| `ListConnections` | not listed | `datazone:ListConnections` |
| `ListDataProductRevisions` | not listed | `datazone:ListDataProductRevisions` |
| `ListDataSourceRunActivities` | not listed | `datazone:ListDataSourceRunActivities` |
| `ListDataSourceRuns` | not listed | `datazone:ListDataSourceRuns` |
| `ListDataSources` | not listed | `datazone:ListDataSources` |
| `ListDesignations` | not listed | `datazone:ListDesignations` |
| `ListDomainUnitsForParent` | not listed | `datazone:ListDomainUnitsForParent` |
| `ListDomains` | not listed | `datazone:ListDomains` |
| `ListEntityOwners` | not listed | `datazone:ListEntityOwners` |
| `ListEnvironmentActions` | not listed | `datazone:ListEnvironmentActions` |
| `ListEnvironmentBlueprintConfigurations` | not listed | `datazone:ListEnvironmentBlueprintConfigurations` |
| `ListEnvironmentBlueprints` | not listed | `datazone:ListEnvironmentBlueprints` |
| `ListEnvironmentProfiles` | not listed | `datazone:ListEnvironmentProfiles` |
| `ListEnvironments` | not listed | `datazone:ListEnvironments` |
| `ListJobRuns` | not listed | `datazone:ListJobRuns` |
| `ListLineageEvents` | not listed | `datazone:ListLineageEvents` |
| `ListLineageNodeHistory` | not listed | `datazone:ListLineageNodeHistory` |
| `ListMetadataGenerationRuns` | not listed | `datazone:ListMetadataGenerationRuns` |
| `ListNotebookRuns` | not listed | `datazone:ListNotebookRuns` |
| `ListNotebooks` | not listed | `datazone:ListNotebooks` |
| `ListNotifications` | not listed | `datazone:ListNotifications` |
| `ListPolicyGrants` | not listed | `datazone:ListPolicyGrants` |
| `ListProjectMemberships` | not listed | `datazone:ListProjectMemberships` |
| `ListProjectProfiles` | not listed | `datazone:ListProjectProfiles` |
| `ListProjects` | not listed | `datazone:ListProjects` |
| `ListRules` | not listed | `datazone:ListRules` |
| `ListSubscriptionGrants` | not listed | `datazone:ListSubscriptionGrants` |
| `ListSubscriptionRequests` | not listed | `datazone:ListSubscriptionRequests` |
| `ListSubscriptionTargets` | not listed | `datazone:ListSubscriptionTargets` |
| `ListSubscriptions` | not listed | `datazone:ListSubscriptions` |
| `ListTagsForResource` | not listed | `datazone:ListTagsForResource` |
| `ListTimeSeriesDataPoints` | not listed | `datazone:ListTimeSeriesDataPoints` |
| `PostLineageEvent` | not listed | `datazone:PostLineageEvent` |
| `PostTimeSeriesDataPoints` | not listed | `datazone:PostTimeSeriesDataPoints` |
| `PutDataExportConfiguration` | not listed | `datazone:PutDataExportConfiguration` |
| `PutEnvironmentBlueprintConfiguration` | not listed | `datazone:PutEnvironmentBlueprintConfiguration`, `iam:PassRole` |
| `QueryGraph` | not listed | `datazone:QueryGraph` |
| `RejectPredictions` | not listed | `datazone:RejectPredictions` |
| `RejectSubscriptionRequest` | not listed | `datazone:RejectSubscriptionRequest` |
| `RemoveEntityOwner` | not listed | `datazone:RemoveEntityOwner` |
| `RemovePolicyGrant` | not listed | `datazone:RemovePolicyGrant` |
| `RevokeSubscription` | not listed | `datazone:RevokeSubscription` |
| `Search` | not listed | `datazone:Search` |
| `SearchGroupProfiles` | not listed | `datazone:SearchGroupProfiles` |
| `SearchListings` | not listed | `datazone:SearchListings` |
| `SearchTypes` | not listed | `datazone:SearchTypes` |
| `SearchUserProfiles` | not listed | `datazone:SearchUserProfiles` |
| `StartDataSourceRun` | not listed | `datazone:StartDataSourceRun` |
| `StartMetadataGenerationRun` | not listed | `datazone:StartMetadataGenerationRun` |
| `StartNotebookExport` | not listed | `datazone:StartNotebookExport` |
| `StartNotebookImport` | not listed | `datazone:StartNotebookImport` |
| `StartNotebookRun` | not listed | `datazone:StartNotebookRun` |
| `StartNotebookSync` | not listed | `datazone:StartNotebookSync` |
| `StopNotebookRun` | not listed | `datazone:StopNotebookRun` |
| `TagResource` | not listed | `datazone:TagResource` |
| `UntagResource` | not listed | `datazone:UntagResource` |
| `UpdateAccountPool` | not listed | `datazone:UpdateAccountPool`, `iam:PassRole` |
| `UpdateAssetFilter` | not listed | `datazone:UpdateAssetFilter` |
| `UpdateAssetOwner` | not listed | `datazone:UpdateAssetOwner` |
| `UpdateConnection` | not listed | `datazone:UpdateConnection`, `iam:PassRole` |
| `UpdateDataSource` | not listed | `datazone:UpdateDataSource`, `iam:PassRole` |
| `UpdateDesignation` | not listed | `datazone:UpdateDesignation` |
| `UpdateDomain` | not listed | `datazone:UpdateDomain`, `iam:PassRole` |
| `UpdateDomainUnit` | not listed | `datazone:UpdateDomainUnit` |
| `UpdateEnvironment` | not listed | `datazone:UpdateEnvironment` |
| `UpdateEnvironmentAction` | not listed | `datazone:UpdateEnvironmentAction` |
| `UpdateEnvironmentBlueprint` | not listed | `datazone:UpdateEnvironmentBlueprint` |
| `UpdateEnvironmentProfile` | not listed | `datazone:UpdateEnvironmentProfile` |
| `UpdateGlossary` | not listed | `datazone:UpdateGlossary` |
| `UpdateGlossaryTerm` | not listed | `datazone:UpdateGlossaryTerm` |
| `UpdateGroupProfile` | not listed | `datazone:UpdateGroupProfile` |
| `UpdateNotebook` | not listed | `datazone:UpdateNotebook` |
| `UpdateProject` | not listed | `datazone:UpdateProject` |
| `UpdateProjectProfile` | not listed | `datazone:UpdateProjectProfile` |
| `UpdateRule` | not listed | `datazone:UpdateRule` |
| `UpdateSubscriptionGrantStatus` | not listed | `datazone:UpdateSubscriptionGrantStatus` |
| `UpdateSubscriptionRequest` | not listed | `datazone:UpdateSubscriptionRequest` |
| `UpdateSubscriptionTarget` | not listed | `datazone:UpdateSubscriptionTarget`, `iam:PassRole` |
| `UpdateUserProfile` | not listed | `datazone:UpdateUserProfile` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_datazone.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/datazone/latest/userguide/data-portal-permissions.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/datazone/latest/userguide/data-portal-permissions.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
