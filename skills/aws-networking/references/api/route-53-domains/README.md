# Amazon Route 53 Domains API (route-53-domains)

| Name | Description | Path |
|---|---|---|
| `AcceptDomainTransferFromAnotherAwsAccount` | Accepts the transfer of a domain from another Amazon Web Services account to the currentAmazon Web Services account. | [operations-1.md](operations-1.md#acceptdomaintransferfromanotherawsaccount) |
| `AssociateDelegationSignerToDomain` | Creates a delegation signer (DS) record in the registry zone for this domain name. | [operations-1.md](operations-1.md#associatedelegationsignertodomain) |
| `CancelDomainTransferToAnotherAwsAccount` | Cancels the transfer of a domain from the current Amazon Web Services account to another Amazon Web Services account. | [operations-1.md](operations-1.md#canceldomaintransfertoanotherawsaccount) |
| `CheckDomainAvailability` | This operation checks the availability of one domain name. | [operations-1.md](operations-1.md#checkdomainavailability) |
| `CheckDomainTransferability` | Checks whether a domain name can be transferred to Amazon Route 53. | [operations-1.md](operations-1.md#checkdomaintransferability) |
| `DeleteDomain` | This operation deletes the specified domain. | [operations-1.md](operations-1.md#deletedomain) |
| `DeleteTagsForDomain` | This operation deletes the specified tags for a domain. | [operations-1.md](operations-1.md#deletetagsfordomain) |
| `DisableDomainAutoRenew` | This operation disables automatic renewal of domain registration for the specified domain. | [operations-1.md](operations-1.md#disabledomainautorenew) |
| `DisableDomainTransferLock` | This operation removes the transfer lock on the domain (specifically the `clientTransferProhibited` status) to allow ... | [operations-1.md](operations-1.md#disabledomaintransferlock) |
| `DisassociateDelegationSignerFromDomain` | Deletes a delegation signer (DS) record in the registry zone for this domain name. | [operations-1.md](operations-1.md#disassociatedelegationsignerfromdomain) |
| `EnableDomainAutoRenew` | This operation configures Amazon Route 53 to automatically renew the specified domain before the domain registration ... | [operations-1.md](operations-1.md#enabledomainautorenew) |
| `EnableDomainTransferLock` | This operation sets the transfer lock on the domain (specifically the `clientTransferProhibited` status) to prevent ... | [operations-1.md](operations-1.md#enabledomaintransferlock) |
| `GetContactReachabilityStatus` | For operations that require confirmation that the email address for the registrant contact is valid, such as ... | [operations-1.md](operations-1.md#getcontactreachabilitystatus) |
| `GetDomainDetail` | This operation returns detailed information about a specified domain that is associated with the current Amazon Web ... | [operations-1.md](operations-1.md#getdomaindetail) |
| `GetDomainPrices` | For most domains, the prices match the standard prices for the TLD that the ListPrices operation returns. | [operations-1.md](operations-1.md#getdomainprices) |
| `GetDomainSuggestions` | The GetDomainSuggestions operation returns a list of suggested domain names. | [operations-1.md](operations-1.md#getdomainsuggestions) |
| `GetOperationDetail` | This operation returns the current status of an operation that is not completed. | [operations-1.md](operations-1.md#getoperationdetail) |
| `ListDomains` | This operation returns all the domain names registered with Amazon Route 53 for the current Amazon Web Services account ... | [operations-1.md](operations-1.md#listdomains) |
| `ListOperations` | Returns information about all of the operations that return an operation ID and that have ever been performed on ... | [operations-1.md](operations-1.md#listoperations) |
| `ListPrices` | Lists the following prices for either all the TLDs supported by Route 53, or the specified TLD: | [operations-1.md](operations-1.md#listprices) |
| `ListTagsForDomain` | This operation returns all of the tags that are associated with the specified domain. | [operations-1.md](operations-1.md#listtagsfordomain) |
| `PushDomain` | Moves a domain from Amazon Web Services to another registrar. | [operations-1.md](operations-1.md#pushdomain) |
| `RegisterDomain` | This operation registers a domain. | [operations-1.md](operations-1.md#registerdomain) |
| `RejectDomainTransferFromAnotherAwsAccount` | Rejects the transfer of a domain from another Amazon Web Services account to the current Amazon Web Services account. | [operations-1.md](operations-1.md#rejectdomaintransferfromanotherawsaccount) |
| `RenewDomain` | This operation renews a domain for the specified number of years. | [operations-1.md](operations-1.md#renewdomain) |
| `ResendContactReachabilityEmail` | For operations that require confirmation that the email address for the registrant contact is valid, such as ... | [operations-1.md](operations-1.md#resendcontactreachabilityemail) |
| `ResendOperationAuthorization` | Resend the form of authorization email for this operation. | [operations-1.md](operations-1.md#resendoperationauthorization) |
| `RestoreDomain` | Restores a domain that has expired, or was deleted, before it becomes available for others to register. | [operations-1.md](operations-1.md#restoredomain) |
| `RetrieveDomainAuthCode` | This operation returns the authorization code for the domain. | [operations-1.md](operations-1.md#retrievedomainauthcode) |
| `TransferDomain` | Transfers a domain from another registrar to Amazon Route 53. | [operations-1.md](operations-1.md#transferdomain) |
| `TransferDomainToAnotherAwsAccount` | Transfers a domain from the current Amazon Web Services account to another Amazon Web Services account. | [operations-1.md](operations-1.md#transferdomaintoanotherawsaccount) |
| `UpdateDomainContact` | This operation updates the contact information for a particular domain. | [operations-1.md](operations-1.md#updatedomaincontact) |
| `UpdateDomainContactPrivacy` | This operation updates the specified domain contact's privacy setting. | [operations-1.md](operations-1.md#updatedomaincontactprivacy) |
| `UpdateDomainNameservers` | This operation replaces the current set of name servers for the domain with the specified set of name servers. | [operations-1.md](operations-1.md#updatedomainnameservers) |
| `UpdateTagsForDomain` | This operation adds or updates tags for a specified domain. | [operations-1.md](operations-1.md#updatetagsfordomain) |
| `ViewBilling` | Returns all the domain-related billing records for the current Amazon Web Services account for a specified period | [operations-1.md](operations-1.md#viewbilling) |
| Data types | Structures, unions, enums and errors referenced by the operations of `route-53-domains`. | [shapes-1.md](shapes-1.md) |
