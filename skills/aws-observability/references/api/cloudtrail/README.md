# AWS CloudTrail API (cloudtrail)

| Name | Description | Path |
|---|---|---|
| `AddTags` | Adds one or more tags to a trail, event data store, dashboard, or channel, up to a limit of 50. | [operations-1.md](operations-1.md#addtags) |
| `CancelQuery` | Cancels a query if the query is not in a terminated state, such as `CANCELLED`, `FAILED`, `TIMED_OUT`, or `FINISHED`. | [operations-1.md](operations-1.md#cancelquery) |
| `CreateChannel` | Creates a channel for CloudTrail to ingest events from a partner or external source. | [operations-1.md](operations-1.md#createchannel) |
| `CreateDashboard` | Creates a custom dashboard or the Highlights dashboard. | [operations-1.md](operations-1.md#createdashboard) |
| `CreateEventDataStore` | Creates a new event data store. | [operations-1.md](operations-1.md#createeventdatastore) |
| `CreateTrail` | Creates a trail that specifies the settings for delivery of log data to an Amazon S3 bucket. | [operations-1.md](operations-1.md#createtrail) |
| `DeleteChannel` | Deletes a channel. | [operations-1.md](operations-1.md#deletechannel) |
| `DeleteDashboard` | Deletes the specified dashboard. | [operations-1.md](operations-1.md#deletedashboard) |
| `DeleteEventDataStore` | Disables the event data store specified by `EventDataStore`, which accepts an event data store ARN. | [operations-1.md](operations-1.md#deleteeventdatastore) |
| `DeleteResourcePolicy` | Deletes the resource-based policy attached to the CloudTrail event data store, dashboard, or channel. | [operations-1.md](operations-1.md#deleteresourcepolicy) |
| `DeleteTrail` | Deletes a trail. | [operations-1.md](operations-1.md#deletetrail) |
| `DeregisterOrganizationDelegatedAdmin` | Removes CloudTrail delegated administrator permissions from a member account in an organization. | [operations-1.md](operations-1.md#deregisterorganizationdelegatedadmin) |
| `DescribeQuery` | Returns metadata about a query, including query run time in milliseconds, number of events scanned and matched, and ... | [operations-1.md](operations-1.md#describequery) |
| `DescribeTrails` | Retrieves settings for one or more trails associated with the current Region for your account. | [operations-1.md](operations-1.md#describetrails) |
| `DisableFederation` | Disables Lake query federation on the specified event data store. | [operations-1.md](operations-1.md#disablefederation) |
| `EnableFederation` | Enables Lake query federation on the specified event data store. | [operations-1.md](operations-1.md#enablefederation) |
| `GenerateQuery` | Generates a query from a natural language prompt. | [operations-1.md](operations-1.md#generatequery) |
| `GetChannel` | Returns information about a specific channel. | [operations-1.md](operations-1.md#getchannel) |
| `GetDashboard` | Returns the specified dashboard. | [operations-1.md](operations-1.md#getdashboard) |
| `GetEventConfiguration` | Retrieves the current event configuration settings for the specified event data store or trail. | [operations-1.md](operations-1.md#geteventconfiguration) |
| `GetEventDataStore` | Returns information about an event data store specified as either an ARN or the ID portion of the ARN. | [operations-1.md](operations-1.md#geteventdatastore) |
| `GetEventSelectors` | Describes the settings for the event selectors that you configured for your trail. | [operations-1.md](operations-1.md#geteventselectors) |
| `GetImport` | Returns information about a specific import. | [operations-1.md](operations-1.md#getimport) |
| `GetInsightSelectors` | Describes the settings for the Insights event selectors that you configured for your trail or event data store. | [operations-1.md](operations-1.md#getinsightselectors) |
| `GetQueryResults` | Gets event data results of a query. | [operations-1.md](operations-1.md#getqueryresults) |
| `GetResourcePolicy` | Retrieves the JSON text of the resource-based policy document attached to the CloudTrail event data store, dashboard, ... | [operations-1.md](operations-1.md#getresourcepolicy) |
| `GetTrail` | Returns settings information for a specified trail. | [operations-1.md](operations-1.md#gettrail) |
| `GetTrailStatus` | Returns a JSON-formatted list of information about the specified trail. | [operations-1.md](operations-1.md#gettrailstatus) |
| `ListChannels` | Lists the channels in the current account, and their source names. | [operations-1.md](operations-1.md#listchannels) |
| `ListDashboards` | Returns information about all dashboards in the account, in the current Region. | [operations-1.md](operations-1.md#listdashboards) |
| `ListEventDataStores` | Returns information about all event data stores in the account, in the current Region. | [operations-1.md](operations-1.md#listeventdatastores) |
| `ListImportFailures` | Returns a list of failures for the specified import. | [operations-1.md](operations-1.md#listimportfailures) |
| `ListImports` | Returns information on all imports, or a select set of imports by `ImportStatus` or `Destination`. | [operations-1.md](operations-1.md#listimports) |
| `ListInsightsData` | Returns Insights events generated on a trail that logs data events. | [operations-1.md](operations-1.md#listinsightsdata) |
| `ListInsightsMetricData` | Returns Insights metrics data for trails that have enabled Insights. | [operations-1.md](operations-1.md#listinsightsmetricdata) |
| `ListPublicKeys` | Returns all public keys whose private keys were used to sign the digest files within the specified time range. | [operations-1.md](operations-1.md#listpublickeys) |
| `ListQueries` | Returns a list of queries and query statuses for the past seven days. | [operations-1.md](operations-1.md#listqueries) |
| `ListTags` | Lists the tags for the specified trails, event data stores, dashboards, or channels in the current Region. | [operations-1.md](operations-1.md#listtags) |
| `ListTrails` | Lists trails that are in the current account. | [operations-1.md](operations-1.md#listtrails) |
| `LookupEvents` | Looks up management events or CloudTrail Insights events that are captured by CloudTrail. | [operations-1.md](operations-1.md#lookupevents) |
| `PutEventConfiguration` | Updates the event configuration settings for the specified event data store or trail. | [operations-1.md](operations-1.md#puteventconfiguration) |
| `PutEventSelectors` | Configures event selectors (also referred to as basic event selectors) or advanced event selectors for your trail. | [operations-1.md](operations-1.md#puteventselectors) |
| `PutInsightSelectors` | Lets you enable Insights event logging on specific event categories by specifying the Insights selectors that you want ... | [operations-1.md](operations-1.md#putinsightselectors) |
| `PutResourcePolicy` | Attaches a resource-based permission policy to a CloudTrail event data store, dashboard, or channel. | [operations-1.md](operations-1.md#putresourcepolicy) |
| `RegisterOrganizationDelegatedAdmin` | Registers an organization’s member account as the CloudTrail delegated administrator. | [operations-1.md](operations-1.md#registerorganizationdelegatedadmin) |
| `RemoveTags` | Removes the specified tags from a trail, event data store, dashboard, or channel. | [operations-1.md](operations-1.md#removetags) |
| `RestoreEventDataStore` | Restores a deleted event data store specified by `EventDataStore`, which accepts an event data store ARN. | [operations-1.md](operations-1.md#restoreeventdatastore) |
| `SearchSampleQueries` | Searches sample queries and returns a list of sample queries that are sorted by relevance. | [operations-1.md](operations-1.md#searchsamplequeries) |
| `StartDashboardRefresh` | Starts a refresh of the specified dashboard. | [operations-1.md](operations-1.md#startdashboardrefresh) |
| `StartEventDataStoreIngestion` | Starts the ingestion of live events on an event data store specified as either an ARN or the ID portion of the ARN. | [operations-1.md](operations-1.md#starteventdatastoreingestion) |
| `StartImport` | Starts an import of logged trail events from a source S3 bucket to a destination event data store. | [operations-1.md](operations-1.md#startimport) |
| `StartLogging` | Starts the recording of Amazon Web Services API calls and log file delivery for a trail. | [operations-1.md](operations-1.md#startlogging) |
| `StartQuery` | Starts a CloudTrail Lake query. | [operations-2.md](operations-2.md#startquery) |
| `StopEventDataStoreIngestion` | Stops the ingestion of live events on an event data store specified as either an ARN or the ID portion of the ARN. | [operations-2.md](operations-2.md#stopeventdatastoreingestion) |
| `StopImport` | Stops a specified import. | [operations-2.md](operations-2.md#stopimport) |
| `StopLogging` | Suspends the recording of Amazon Web Services API calls and log file delivery for the specified trail. | [operations-2.md](operations-2.md#stoplogging) |
| `UpdateChannel` | Updates a channel specified by a required channel ARN or UUID. | [operations-2.md](operations-2.md#updatechannel) |
| `UpdateDashboard` | Updates the specified dashboard. | [operations-2.md](operations-2.md#updatedashboard) |
| `UpdateEventDataStore` | Updates an event data store. | [operations-2.md](operations-2.md#updateeventdatastore) |
| `UpdateTrail` | Updates trail settings that control what events you are logging, and how to handle log files. | [operations-2.md](operations-2.md#updatetrail) |
| Data types | Structures, unions, enums and errors referenced by the operations of `cloudtrail`. | [shapes-1.md](shapes-1.md) |
