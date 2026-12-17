# AWS Clean Rooms Service API (cleanrooms)

| Name | Description | Path |
|---|---|---|
| `BatchGetCollaborationAnalysisTemplate` | Retrieves multiple analysis templates within a collaboration by their Amazon Resource Names (ARNs). | [operations-1.md](operations-1.md#batchgetcollaborationanalysistemplate) |
| `BatchGetSchema` | Retrieves multiple schemas by their identifiers. | [operations-1.md](operations-1.md#batchgetschema) |
| `BatchGetSchemaAnalysisRule` | Retrieves multiple analysis rule schemas. | [operations-1.md](operations-1.md#batchgetschemaanalysisrule) |
| `CreateAnalysisTemplate` | Creates a new analysis template. | [operations-1.md](operations-1.md#createanalysistemplate) |
| `CreateCollaboration` | Creates a new collaboration. | [operations-1.md](operations-1.md#createcollaboration) |
| `CreateCollaborationChangeRequest` | Creates a new change request to modify an existing collaboration. | [operations-1.md](operations-1.md#createcollaborationchangerequest) |
| `CreateConfiguredAudienceModelAssociation` | Provides the details necessary to create a configured audience model association. | [operations-1.md](operations-1.md#createconfiguredaudiencemodelassociation) |
| `CreateConfiguredTable` | Creates a new configured table resource. | [operations-1.md](operations-1.md#createconfiguredtable) |
| `CreateConfiguredTableAnalysisRule` | Creates a new analysis rule for a configured table. | [operations-1.md](operations-1.md#createconfiguredtableanalysisrule) |
| `CreateConfiguredTableAssociation` | Creates a configured table association. | [operations-1.md](operations-1.md#createconfiguredtableassociation) |
| `CreateConfiguredTableAssociationAnalysisRule` | Creates a new analysis rule for an associated configured table. | [operations-1.md](operations-1.md#createconfiguredtableassociationanalysisrule) |
| `CreateIdMappingTable` | Creates an ID mapping table. | [operations-1.md](operations-1.md#createidmappingtable) |
| `CreateIdNamespaceAssociation` | Creates an ID namespace association. | [operations-1.md](operations-1.md#createidnamespaceassociation) |
| `CreateIntermediateTable` | Creates an intermediate table in a membership. | [operations-1.md](operations-1.md#createintermediatetable) |
| `CreateIntermediateTableAnalysisRule` | Creates an analysis rule for an intermediate table. | [operations-1.md](operations-1.md#createintermediatetableanalysisrule) |
| `CreateMembership` | Creates a membership for a specific collaboration identifier and joins the collaboration. | [operations-1.md](operations-1.md#createmembership) |
| `CreatePrivacyBudgetTemplate` | Creates a privacy budget template for a specified collaboration. | [operations-1.md](operations-1.md#createprivacybudgettemplate) |
| `DeleteAnalysisTemplate` | Deletes an analysis template. | [operations-1.md](operations-1.md#deleteanalysistemplate) |
| `DeleteCollaboration` | Deletes a collaboration. | [operations-1.md](operations-1.md#deletecollaboration) |
| `DeleteConfiguredAudienceModelAssociation` | Provides the information necessary to delete a configured audience model association. | [operations-1.md](operations-1.md#deleteconfiguredaudiencemodelassociation) |
| `DeleteConfiguredTable` | Deletes a configured table. | [operations-1.md](operations-1.md#deleteconfiguredtable) |
| `DeleteConfiguredTableAnalysisRule` | Deletes a configured table analysis rule. | [operations-1.md](operations-1.md#deleteconfiguredtableanalysisrule) |
| `DeleteConfiguredTableAssociation` | Deletes a configured table association. | [operations-1.md](operations-1.md#deleteconfiguredtableassociation) |
| `DeleteConfiguredTableAssociationAnalysisRule` | Deletes an analysis rule for a configured table association. | [operations-1.md](operations-1.md#deleteconfiguredtableassociationanalysisrule) |
| `DeleteIdMappingTable` | Deletes an ID mapping table. | [operations-1.md](operations-1.md#deleteidmappingtable) |
| `DeleteIdNamespaceAssociation` | Deletes an ID namespace association. | [operations-1.md](operations-1.md#deleteidnamespaceassociation) |
| `DeleteIntermediateTable` | Deletes an intermediate table. | [operations-1.md](operations-1.md#deleteintermediatetable) |
| `DeleteIntermediateTableAnalysisRule` | Deletes an analysis rule from an intermediate table. | [operations-1.md](operations-1.md#deleteintermediatetableanalysisrule) |
| `DeleteMember` | Removes the specified member from a collaboration. | [operations-1.md](operations-1.md#deletemember) |
| `DeleteMembership` | Deletes a specified membership. | [operations-1.md](operations-1.md#deletemembership) |
| `DeletePrivacyBudgetTemplate` | Deletes a privacy budget template for a specified collaboration. | [operations-1.md](operations-1.md#deleteprivacybudgettemplate) |
| `DisallowIntermediateTable` | Marks an intermediate table as invalid when it references the caller's base table. | [operations-1.md](operations-1.md#disallowintermediatetable) |
| `GetAnalysisLogExport` | Returns information about an analysis log export, including its current status and, if the export failed, the reason ... | [operations-1.md](operations-1.md#getanalysislogexport) |
| `GetAnalysisTemplate` | Retrieves an analysis template. | [operations-1.md](operations-1.md#getanalysistemplate) |
| `GetCollaboration` | Returns metadata about a collaboration. | [operations-1.md](operations-1.md#getcollaboration) |
| `GetCollaborationAnalysisTemplate` | Retrieves an analysis template within a collaboration. | [operations-1.md](operations-1.md#getcollaborationanalysistemplate) |
| `GetCollaborationChangeRequest` | Retrieves detailed information about a specific collaboration change request. | [operations-1.md](operations-1.md#getcollaborationchangerequest) |
| `GetCollaborationConfiguredAudienceModelAssociation` | Retrieves a configured audience model association within a collaboration. | [operations-1.md](operations-1.md#getcollaborationconfiguredaudiencemodelassociation) |
| `GetCollaborationIdNamespaceAssociation` | Retrieves an ID namespace association from a specific collaboration. | [operations-1.md](operations-1.md#getcollaborationidnamespaceassociation) |
| `GetCollaborationPrivacyBudgetTemplate` | Returns details about a specified privacy budget template. | [operations-1.md](operations-1.md#getcollaborationprivacybudgettemplate) |
| `GetConfiguredAudienceModelAssociation` | Returns information about a configured audience model association. | [operations-1.md](operations-1.md#getconfiguredaudiencemodelassociation) |
| `GetConfiguredTable` | Retrieves a configured table. | [operations-1.md](operations-1.md#getconfiguredtable) |
| `GetConfiguredTableAnalysisRule` | Retrieves a configured table analysis rule. | [operations-1.md](operations-1.md#getconfiguredtableanalysisrule) |
| `GetConfiguredTableAssociation` | Retrieves a configured table association. | [operations-1.md](operations-1.md#getconfiguredtableassociation) |
| `GetConfiguredTableAssociationAnalysisRule` | Retrieves the analysis rule for a configured table association. | [operations-1.md](operations-1.md#getconfiguredtableassociationanalysisrule) |
| `GetIdMappingTable` | Retrieves an ID mapping table. | [operations-1.md](operations-1.md#getidmappingtable) |
| `GetIdNamespaceAssociation` | Retrieves an ID namespace association. | [operations-1.md](operations-1.md#getidnamespaceassociation) |
| `GetIntermediateTable` | Retrieves an intermediate table. | [operations-1.md](operations-1.md#getintermediatetable) |
| `GetIntermediateTableAnalysisRule` | Retrieves the analysis rule for an intermediate table. | [operations-1.md](operations-1.md#getintermediatetableanalysisrule) |
| `GetMembership` | Retrieves a specified membership for an identifier. | [operations-1.md](operations-1.md#getmembership) |
| `GetPrivacyBudgetTemplate` | Returns details for a specified privacy budget template. | [operations-1.md](operations-1.md#getprivacybudgettemplate) |
| `GetProtectedJob` | Returns job processing metadata. | [operations-1.md](operations-1.md#getprotectedjob) |
| `GetProtectedQuery` | Returns query processing metadata. | [operations-1.md](operations-1.md#getprotectedquery) |
| `GetSchema` | Retrieves the schema for a relation within a collaboration. | [operations-1.md](operations-1.md#getschema) |
| `GetSchemaAnalysisRule` | Retrieves a schema analysis rule. | [operations-1.md](operations-1.md#getschemaanalysisrule) |
| `ListAnalysisLogExports` | Lists analysis log exports, sorted by the most recent export. | [operations-1.md](operations-1.md#listanalysislogexports) |
| `ListAnalysisTemplates` | Lists analysis templates that the caller owns. | [operations-1.md](operations-1.md#listanalysistemplates) |
| `ListCollaborationAnalysisTemplates` | Lists analysis templates within a collaboration. | [operations-1.md](operations-1.md#listcollaborationanalysistemplates) |
| `ListCollaborationChangeRequests` | Lists all change requests for a collaboration with pagination support. | [operations-1.md](operations-1.md#listcollaborationchangerequests) |
| `ListCollaborationConfiguredAudienceModelAssociations` | Lists configured audience model associations within a collaboration. | [operations-2.md](operations-2.md#listcollaborationconfiguredaudiencemodelassociations) |
| `ListCollaborationIdNamespaceAssociations` | Returns a list of the ID namespace associations in a collaboration. | [operations-2.md](operations-2.md#listcollaborationidnamespaceassociations) |
| `ListCollaborationPrivacyBudgetTemplates` | Returns an array that summarizes each privacy budget template in a specified collaboration. | [operations-2.md](operations-2.md#listcollaborationprivacybudgettemplates) |
| `ListCollaborationPrivacyBudgets` | Returns an array that summarizes each privacy budget in a specified collaboration. | [operations-2.md](operations-2.md#listcollaborationprivacybudgets) |
| `ListCollaborations` | Lists collaborations the caller owns, is active in, or has been invited to. | [operations-2.md](operations-2.md#listcollaborations) |
| `ListConfiguredAudienceModelAssociations` | Lists information about requested configured audience model associations. | [operations-2.md](operations-2.md#listconfiguredaudiencemodelassociations) |
| `ListConfiguredTableAssociations` | Lists configured table associations for a membership. | [operations-2.md](operations-2.md#listconfiguredtableassociations) |
| `ListConfiguredTables` | Lists configured tables. | [operations-2.md](operations-2.md#listconfiguredtables) |
| `ListIdMappingTables` | Returns a list of ID mapping tables. | [operations-2.md](operations-2.md#listidmappingtables) |
| `ListIdNamespaceAssociations` | Returns a list of ID namespace associations. | [operations-2.md](operations-2.md#listidnamespaceassociations) |
| `ListIntermediateTableVersions` | Lists the version history of an intermediate table. | [operations-2.md](operations-2.md#listintermediatetableversions) |
| `ListIntermediateTables` | Lists intermediate tables owned by the caller in a membership. | [operations-2.md](operations-2.md#listintermediatetables) |
| `ListMembers` | Lists all members within a collaboration. | [operations-2.md](operations-2.md#listmembers) |
| `ListMemberships` | Lists all memberships resources within the caller's account. | [operations-2.md](operations-2.md#listmemberships) |
| `ListPrivacyBudgetTemplates` | Returns detailed information about the privacy budget templates in a specified membership. | [operations-2.md](operations-2.md#listprivacybudgettemplates) |
| `ListPrivacyBudgets` | Returns detailed information about the privacy budgets in a specified membership. | [operations-2.md](operations-2.md#listprivacybudgets) |
| `ListProtectedJobs` | Lists protected jobs, sorted by most recent job. | [operations-2.md](operations-2.md#listprotectedjobs) |
| `ListProtectedQueries` | Lists protected queries, sorted by the most recent query. | [operations-2.md](operations-2.md#listprotectedqueries) |
| `ListSchemas` | Lists the schemas for relations within a collaboration. | [operations-2.md](operations-2.md#listschemas) |
| `ListTagsForResource` | Lists all of the tags that have been added to a resource. | [operations-2.md](operations-2.md#listtagsforresource) |
| `PopulateIdMappingTable` | Defines the information that's necessary to populate an ID mapping table. | [operations-2.md](operations-2.md#populateidmappingtable) |
| `PopulateIntermediateTable` | Runs the stored query of an intermediate table and makes the results available for querying. | [operations-2.md](operations-2.md#populateintermediatetable) |
| `PreviewPrivacyImpact` | An estimate of the number of aggregation functions that the member who can query can run given epsilon and noise ... | [operations-2.md](operations-2.md#previewprivacyimpact) |
| `StartAnalysisLogExport` | Starts an export of the Apache Spark logs for a protected query to an Amazon S3 bucket that you own. | [operations-2.md](operations-2.md#startanalysislogexport) |
| `StartProtectedJob` | Creates a protected job that is started by Clean Rooms. | [operations-2.md](operations-2.md#startprotectedjob) |
| `StartProtectedQuery` | Creates a protected query that is started by Clean Rooms. | [operations-2.md](operations-2.md#startprotectedquery) |
| `TagResource` | Tags a resource. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Removes a tag or list of tags from a resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateAnalysisTemplate` | Updates the analysis template metadata. | [operations-2.md](operations-2.md#updateanalysistemplate) |
| `UpdateCollaboration` | Updates collaboration metadata and can only be called by the collaboration owner. | [operations-2.md](operations-2.md#updatecollaboration) |
| `UpdateCollaborationChangeRequest` | Updates an existing collaboration change request. | [operations-2.md](operations-2.md#updatecollaborationchangerequest) |
| `UpdateConfiguredAudienceModelAssociation` | Provides the details necessary to update a configured audience model association. | [operations-2.md](operations-2.md#updateconfiguredaudiencemodelassociation) |
| `UpdateConfiguredTable` | Updates a configured table. | [operations-2.md](operations-2.md#updateconfiguredtable) |
| `UpdateConfiguredTableAnalysisRule` | Updates a configured table analysis rule. | [operations-2.md](operations-2.md#updateconfiguredtableanalysisrule) |
| `UpdateConfiguredTableAssociation` | Updates a configured table association. | [operations-2.md](operations-2.md#updateconfiguredtableassociation) |
| `UpdateConfiguredTableAssociationAnalysisRule` | Updates the analysis rule for a configured table association. | [operations-2.md](operations-2.md#updateconfiguredtableassociationanalysisrule) |
| `UpdateIdMappingTable` | Provides the details that are necessary to update an ID mapping table. | [operations-2.md](operations-2.md#updateidmappingtable) |
| `UpdateIdNamespaceAssociation` | Provides the details that are necessary to update an ID namespace association. | [operations-2.md](operations-2.md#updateidnamespaceassociation) |
| `UpdateIntermediateTable` | Updates an intermediate table. | [operations-2.md](operations-2.md#updateintermediatetable) |
| `UpdateIntermediateTableAnalysisRule` | Updates the analysis rule policy for an intermediate table. | [operations-2.md](operations-2.md#updateintermediatetableanalysisrule) |
| `UpdateMembership` | Updates a membership. | [operations-2.md](operations-2.md#updatemembership) |
| `UpdatePrivacyBudgetTemplate` | Updates the privacy budget template for the specified collaboration. | [operations-2.md](operations-2.md#updateprivacybudgettemplate) |
| `UpdateProtectedJob` | Updates the processing of a currently running job. | [operations-2.md](operations-2.md#updateprotectedjob) |
| `UpdateProtectedQuery` | Updates the processing of a currently running query. | [operations-2.md](operations-2.md#updateprotectedquery) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `cleanrooms`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `cleanrooms`. | [shapes-2.md](shapes-2.md) |
| Data types (shapes-3) | Structures, unions, enums and errors referenced by the operations of `cleanrooms`. | [shapes-3.md](shapes-3.md) |
