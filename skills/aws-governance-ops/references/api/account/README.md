# AWS Account API (account)

| Name | Description | Path |
|---|---|---|
| `AcceptPrimaryEmailUpdate` | Accepts the request that originated from StartPrimaryEmailUpdate to update the primary email address (also known as the ... | [operations-1.md](operations-1.md#acceptprimaryemailupdate) |
| `DeleteAlternateContact` | Deletes the specified alternate contact from an Amazon Web Services account. | [operations-1.md](operations-1.md#deletealternatecontact) |
| `DeleteMpaConfiguration` | Removes multi-party approval from the calling management account. | [operations-1.md](operations-1.md#deletempaconfiguration) |
| `DisableRegion` | Disables (opts-out) a particular Region for an account. | [operations-1.md](operations-1.md#disableregion) |
| `EnableRegion` | Enables (opts-in) a particular Region for an account. | [operations-1.md](operations-1.md#enableregion) |
| `GetAccountInformation` | Retrieves information about the specified account including its account name, account ID, account creation date and ... | [operations-1.md](operations-1.md#getaccountinformation) |
| `GetAlternateContact` | Retrieves the specified alternate contact attached to an Amazon Web Services account. | [operations-1.md](operations-1.md#getalternatecontact) |
| `GetContactInformation` | Retrieves the primary contact information of an Amazon Web Services account. | [operations-1.md](operations-1.md#getcontactinformation) |
| `GetGovCloudAccountInformation` | Retrieves information about the GovCloud account linked to the specified standard account (if it exists) including the ... | [operations-1.md](operations-1.md#getgovcloudaccountinformation) |
| `GetMpaConfiguration` | Returns the multi-party approval configuration of the calling account, which must be the management account of an ... | [operations-1.md](operations-1.md#getmpaconfiguration) |
| `GetPrimaryEmail` | Retrieves the primary email address for the specified account. | [operations-1.md](operations-1.md#getprimaryemail) |
| `GetPrimaryEmailUpdateStatus` | Retrieves the status of the most recent primary email update for the specified account. | [operations-1.md](operations-1.md#getprimaryemailupdatestatus) |
| `GetRegionOptStatus` | Retrieves the opt-in status of a particular Region. | [operations-1.md](operations-1.md#getregionoptstatus) |
| `ListRegions` | Lists all the Regions for a given account and their respective opt-in statuses. | [operations-1.md](operations-1.md#listregions) |
| `PutAccountName` | Updates the account name of the specified account. | [operations-1.md](operations-1.md#putaccountname) |
| `PutAlternateContact` | Modifies the specified alternate contact attached to an Amazon Web Services account. | [operations-1.md](operations-1.md#putalternatecontact) |
| `PutContactInformation` | Updates the primary contact information of an Amazon Web Services account. | [operations-1.md](operations-1.md#putcontactinformation) |
| `PutMpaConfiguration` | Enables multi-party approval for the calling management account, or changes its approval team. | [operations-1.md](operations-1.md#putmpaconfiguration) |
| `SendPhoneNumberVerification` | Sends a one-time passcode (OTP) by SMS to the primary contact phone number that is currently associated with the ... | [operations-1.md](operations-1.md#sendphonenumberverification) |
| `StartPrimaryEmailUpdate` | Starts the process to update the primary email address for the specified account. | [operations-1.md](operations-1.md#startprimaryemailupdate) |
| `VerifyPhoneNumber` | Completes verification of the primary contact phone number for the specified Amazon Web Services account by submitting ... | [operations-1.md](operations-1.md#verifyphonenumber) |
| Data types | Structures, unions, enums and errors referenced by the operations of `account`. | [shapes-1.md](shapes-1.md) |
