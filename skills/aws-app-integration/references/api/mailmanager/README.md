# MailManager API (mailmanager)

| Name | Description | Path |
|---|---|---|
| `CreateAddonInstance` | Creates an Add On instance for the subscription indicated in the request. | [operations-1.md](operations-1.md#createaddoninstance) |
| `CreateAddonSubscription` | Creates a subscription for an Add On representing the acceptance of its terms of use and additional pricing. | [operations-1.md](operations-1.md#createaddonsubscription) |
| `CreateAddressList` | Creates a new address list. | [operations-1.md](operations-1.md#createaddresslist) |
| `CreateAddressListImportJob` | Creates an import job for an address list. | [operations-1.md](operations-1.md#createaddresslistimportjob) |
| `CreateArchive` | Creates a new email archive resource for storing and retaining emails. | [operations-1.md](operations-1.md#createarchive) |
| `CreateIngressPoint` | Provision a new ingress endpoint resource. | [operations-1.md](operations-1.md#createingresspoint) |
| `CreateRelay` | Creates a relay resource which can be used in rules to relay incoming emails to defined relay destinations. | [operations-1.md](operations-1.md#createrelay) |
| `CreateRuleSet` | Provision a new rule set. | [operations-1.md](operations-1.md#createruleset) |
| `CreateTrafficPolicy` | Provision a new traffic policy resource. | [operations-1.md](operations-1.md#createtrafficpolicy) |
| `DeleteAddonInstance` | Deletes an Add On instance. | [operations-1.md](operations-1.md#deleteaddoninstance) |
| `DeleteAddonSubscription` | Deletes an Add On subscription. | [operations-1.md](operations-1.md#deleteaddonsubscription) |
| `DeleteAddressList` | Deletes an address list. | [operations-1.md](operations-1.md#deleteaddresslist) |
| `DeleteArchive` | Initiates deletion of an email archive. | [operations-1.md](operations-1.md#deletearchive) |
| `DeleteIngressPoint` | Delete an ingress endpoint resource. | [operations-1.md](operations-1.md#deleteingresspoint) |
| `DeleteRelay` | Deletes an existing relay resource. | [operations-1.md](operations-1.md#deleterelay) |
| `DeleteRuleSet` | Delete a rule set. | [operations-1.md](operations-1.md#deleteruleset) |
| `DeleteTrafficPolicy` | Delete a traffic policy resource. | [operations-1.md](operations-1.md#deletetrafficpolicy) |
| `DeregisterMemberFromAddressList` | Removes a member from an address list. | [operations-1.md](operations-1.md#deregistermemberfromaddresslist) |
| `GetAddonInstance` | Gets detailed information about an Add On instance. | [operations-1.md](operations-1.md#getaddoninstance) |
| `GetAddonSubscription` | Gets detailed information about an Add On subscription. | [operations-1.md](operations-1.md#getaddonsubscription) |
| `GetAddressList` | Fetch attributes of an address list. | [operations-1.md](operations-1.md#getaddresslist) |
| `GetAddressListImportJob` | Fetch attributes of an import job. | [operations-1.md](operations-1.md#getaddresslistimportjob) |
| `GetArchive` | Retrieves the full details and current state of a specified email archive. | [operations-1.md](operations-1.md#getarchive) |
| `GetArchiveExport` | Retrieves the details and current status of a specific email archive export job. | [operations-1.md](operations-1.md#getarchiveexport) |
| `GetArchiveMessage` | Returns a pre-signed URL that provides temporary download access to the specific email message stored in the archive. | [operations-1.md](operations-1.md#getarchivemessage) |
| `GetArchiveMessageContent` | Returns the textual content of a specific email message stored in the archive. | [operations-1.md](operations-1.md#getarchivemessagecontent) |
| `GetArchiveSearch` | Retrieves the details and current status of a specific email archive search job. | [operations-1.md](operations-1.md#getarchivesearch) |
| `GetArchiveSearchResults` | Returns the results of a completed email archive search job. | [operations-1.md](operations-1.md#getarchivesearchresults) |
| `GetIngressPoint` | Fetch ingress endpoint resource attributes. | [operations-1.md](operations-1.md#getingresspoint) |
| `GetMemberOfAddressList` | Fetch attributes of a member in an address list. | [operations-1.md](operations-1.md#getmemberofaddresslist) |
| `GetRelay` | Fetch the relay resource and it's attributes. | [operations-1.md](operations-1.md#getrelay) |
| `GetRuleSet` | Fetch attributes of a rule set. | [operations-1.md](operations-1.md#getruleset) |
| `GetTrafficPolicy` | Fetch attributes of a traffic policy resource. | [operations-1.md](operations-1.md#gettrafficpolicy) |
| `ListAddonInstances` | Lists all Add On instances in your account. | [operations-1.md](operations-1.md#listaddoninstances) |
| `ListAddonSubscriptions` | Lists all Add On subscriptions in your account. | [operations-1.md](operations-1.md#listaddonsubscriptions) |
| `ListAddressListImportJobs` | Lists jobs for an address list. | [operations-1.md](operations-1.md#listaddresslistimportjobs) |
| `ListAddressLists` | Lists address lists for this account. | [operations-1.md](operations-1.md#listaddresslists) |
| `ListArchiveExports` | Returns a list of email archive export jobs. | [operations-1.md](operations-1.md#listarchiveexports) |
| `ListArchiveSearches` | Returns a list of email archive search jobs. | [operations-1.md](operations-1.md#listarchivesearches) |
| `ListArchives` | Returns a list of all email archives in your account. | [operations-1.md](operations-1.md#listarchives) |
| `ListIngressPoints` | List all ingress endpoint resources. | [operations-1.md](operations-1.md#listingresspoints) |
| `ListMembersOfAddressList` | Lists members of an address list. | [operations-1.md](operations-1.md#listmembersofaddresslist) |
| `ListRelays` | Lists all the existing relay resources. | [operations-1.md](operations-1.md#listrelays) |
| `ListRuleSets` | List rule sets for this account. | [operations-1.md](operations-1.md#listrulesets) |
| `ListTagsForResource` | Retrieves the list of tags (keys and values) assigned to the resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `ListTrafficPolicies` | List traffic policy resources. | [operations-1.md](operations-1.md#listtrafficpolicies) |
| `RegisterMemberToAddressList` | Adds a member to an address list. | [operations-2.md](operations-2.md#registermembertoaddresslist) |
| `StartAddressListImportJob` | Starts an import job for an address list. | [operations-2.md](operations-2.md#startaddresslistimportjob) |
| `StartArchiveExport` | Initiates an export of emails from the specified archive. | [operations-2.md](operations-2.md#startarchiveexport) |
| `StartArchiveSearch` | Initiates a search across emails in the specified archive. | [operations-2.md](operations-2.md#startarchivesearch) |
| `StopAddressListImportJob` | Stops an ongoing import job for an address list. | [operations-2.md](operations-2.md#stopaddresslistimportjob) |
| `StopArchiveExport` | Stops an in-progress export of emails from an archive. | [operations-2.md](operations-2.md#stoparchiveexport) |
| `StopArchiveSearch` | Stops an in-progress archive search job. | [operations-2.md](operations-2.md#stoparchivesearch) |
| `TagResource` | Adds one or more tags (keys and values) to a specified resource. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Remove one or more tags (keys and values) from a specified resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateArchive` | Updates the attributes of an existing email archive. | [operations-2.md](operations-2.md#updatearchive) |
| `UpdateIngressPoint` | Update attributes of a provisioned ingress endpoint resource. | [operations-2.md](operations-2.md#updateingresspoint) |
| `UpdateRelay` | Updates the attributes of an existing relay resource. | [operations-2.md](operations-2.md#updaterelay) |
| `UpdateRuleSet` | Update attributes of an already provisioned rule set. | [operations-2.md](operations-2.md#updateruleset) |
| `UpdateTrafficPolicy` | Update attributes of an already provisioned traffic policy resource. | [operations-2.md](operations-2.md#updatetrafficpolicy) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `mailmanager`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `mailmanager`. | [shapes-2.md](shapes-2.md) |
