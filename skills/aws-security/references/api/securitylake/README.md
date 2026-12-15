# Amazon Security Lake API (securitylake)

| Name | Description | Path |
|---|---|---|
| `CreateAwsLogSource` | Adds a natively supported Amazon Web Services service as an Amazon Security Lake source. | [operations-1.md](operations-1.md#createawslogsource) |
| `CreateCustomLogSource` | Adds a third-party custom source in Amazon Security Lake, from the Amazon Web Services Region where you want to create ... | [operations-1.md](operations-1.md#createcustomlogsource) |
| `CreateDataLake` | Initializes an Amazon Security Lake instance with the provided (or default) configuration. | [operations-1.md](operations-1.md#createdatalake) |
| `CreateDataLakeExceptionSubscription` | Creates the specified notification subscription in Amazon Security Lake for the organization you specify. | [operations-1.md](operations-1.md#createdatalakeexceptionsubscription) |
| `CreateDataLakeOrganizationConfiguration` | Automatically enables Amazon Security Lake for new member accounts in your organization. | [operations-1.md](operations-1.md#createdatalakeorganizationconfiguration) |
| `CreateSubscriber` | Creates a subscriber for accounts that are already enabled in Amazon Security Lake. | [operations-1.md](operations-1.md#createsubscriber) |
| `CreateSubscriberNotification` | Notifies the subscriber when new data is written to the data lake for the sources that the subscriber consumes in ... | [operations-1.md](operations-1.md#createsubscribernotification) |
| `DeleteAwsLogSource` | Removes a natively supported Amazon Web Services service as an Amazon Security Lake source. | [operations-1.md](operations-1.md#deleteawslogsource) |
| `DeleteCustomLogSource` | Removes a custom log source from Amazon Security Lake, to stop sending data from the custom source to Security Lake. | [operations-1.md](operations-1.md#deletecustomlogsource) |
| `DeleteDataLake` | When you disable Amazon Security Lake from your account, Security Lake is disabled in all Amazon Web Services Regions ... | [operations-1.md](operations-1.md#deletedatalake) |
| `DeleteDataLakeExceptionSubscription` | Deletes the specified notification subscription in Amazon Security Lake for the organization you specify. | [operations-1.md](operations-1.md#deletedatalakeexceptionsubscription) |
| `DeleteDataLakeOrganizationConfiguration` | Turns off automatic enablement of Amazon Security Lake for member accounts that are added to an organization in ... | [operations-1.md](operations-1.md#deletedatalakeorganizationconfiguration) |
| `DeleteSubscriber` | Deletes the subscription permission and all notification settings for accounts that are already enabled in Amazon ... | [operations-1.md](operations-1.md#deletesubscriber) |
| `DeleteSubscriberNotification` | Deletes the specified subscription notification in Amazon Security Lake for the organization you specify. | [operations-1.md](operations-1.md#deletesubscribernotification) |
| `DeregisterDataLakeDelegatedAdministrator` | Deletes the Amazon Security Lake delegated administrator account for the organization. | [operations-1.md](operations-1.md#deregisterdatalakedelegatedadministrator) |
| `GetDataLakeExceptionSubscription` | Retrieves the protocol and endpoint that were provided when subscribing to Amazon SNS topics for exception ... | [operations-1.md](operations-1.md#getdatalakeexceptionsubscription) |
| `GetDataLakeOrganizationConfiguration` | Retrieves the configuration that will be automatically set up for accounts added to the organization after the ... | [operations-1.md](operations-1.md#getdatalakeorganizationconfiguration) |
| `GetDataLakeSources` | Retrieves a snapshot of the current Region, including whether Amazon Security Lake is enabled for those accounts and ... | [operations-1.md](operations-1.md#getdatalakesources) |
| `GetSubscriber` | Retrieves the subscription information for the specified subscription ID. | [operations-1.md](operations-1.md#getsubscriber) |
| `ListDataLakeExceptions` | Lists the Amazon Security Lake exceptions that you can use to find the source of problems and fix them. | [operations-1.md](operations-1.md#listdatalakeexceptions) |
| `ListDataLakes` | Retrieves the Amazon Security Lake configuration object for the specified Amazon Web Services Regions. | [operations-1.md](operations-1.md#listdatalakes) |
| `ListLogSources` | Retrieves the log sources. | [operations-1.md](operations-1.md#listlogsources) |
| `ListSubscribers` | Lists all subscribers for the specific Amazon Security Lake account ID. | [operations-1.md](operations-1.md#listsubscribers) |
| `ListTagsForResource` | Retrieves the tags (keys and values) that are associated with an Amazon Security Lake resource: a subscriber, or the ... | [operations-1.md](operations-1.md#listtagsforresource) |
| `RegisterDataLakeDelegatedAdministrator` | Designates the Amazon Security Lake delegated administrator account for the organization. | [operations-1.md](operations-1.md#registerdatalakedelegatedadministrator) |
| `TagResource` | Adds or updates one or more tags that are associated with an Amazon Security Lake resource: a subscriber, or the data ... | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes one or more tags (keys and values) from an Amazon Security Lake resource: a subscriber, or the data lake ... | [operations-1.md](operations-1.md#untagresource) |
| `UpdateDataLake` | You can use `UpdateDataLake` to specify where to store your security data, how it should be encrypted at rest and for ... | [operations-1.md](operations-1.md#updatedatalake) |
| `UpdateDataLakeExceptionSubscription` | Updates the specified notification subscription in Amazon Security Lake for the organization you specify. | [operations-1.md](operations-1.md#updatedatalakeexceptionsubscription) |
| `UpdateSubscriber` | Updates an existing subscription for the given Amazon Security Lake account ID. | [operations-1.md](operations-1.md#updatesubscriber) |
| `UpdateSubscriberNotification` | Updates an existing notification method for the subscription (SQS or HTTPs endpoint) or switches the notification ... | [operations-1.md](operations-1.md#updatesubscribernotification) |
| Data types | Structures, unions, enums and errors referenced by the operations of `securitylake`. | [shapes-1.md](shapes-1.md) |
