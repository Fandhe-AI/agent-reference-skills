# AWS Billing API (billing)

| Name | Description | Path |
|---|---|---|
| `AssociateContract` | Private Pricing contracts let eligible payer accounts manage private pricing agreements with Amazon Web Services. | [operations-1.md](operations-1.md#associatecontract) |
| `AssociateSourceViews` | Associates one or more source billing views with an existing billing view. | [operations-1.md](operations-1.md#associatesourceviews) |
| `CancelContractualInvestmentAttestation` | Cancels a contractual investment attestation. | [operations-1.md](operations-1.md#cancelcontractualinvestmentattestation) |
| `CreateBillingView` | Creates a billing view with the specified billing view attributes. | [operations-1.md](operations-1.md#createbillingview) |
| `CreateContractualInvestmentAttestation` | Creates an attestation that claims an investment award for a completed milestone or outcome within a private pricing ... | [operations-1.md](operations-1.md#createcontractualinvestmentattestation) |
| `DeleteBillingView` | Deletes the specified billing view. | [operations-1.md](operations-1.md#deletebillingview) |
| `DisassociateContract` | Removes the association between a private pricing contract and your Amazon Web Services account. | [operations-1.md](operations-1.md#disassociatecontract) |
| `DisassociateSourceViews` | Removes the association between one or more source billing views and an existing billing view. | [operations-1.md](operations-1.md#disassociatesourceviews) |
| `GetBillingPreferences` | Retrieves billing preferences for the specified feature. | [operations-1.md](operations-1.md#getbillingpreferences) |
| `GetBillingView` | Returns the metadata associated to the specified billing view ARN. | [operations-1.md](operations-1.md#getbillingview) |
| `GetContractInformation` | Returns information about a specific private pricing contract, including its term (duration), eligible payer accounts, ... | [operations-1.md](operations-1.md#getcontractinformation) |
| `GetCreditAllocationHistory` | Returns the per-billing-month allocation history for credits applied to an Amazon Web Services account's bills. | [operations-1.md](operations-1.md#getcreditallocationhistory) |
| `GetCredits` | Returns the list of Amazon Web Services account credits for the specified account. | [operations-1.md](operations-1.md#getcredits) |
| `GetEnterpriseSupportChargeSummary` | Returns a summary of Enterprise Support data aggregated across all accounts in the Enterprise Support profile. | [operations-1.md](operations-1.md#getenterprisesupportchargesummary) |
| `GetEnterpriseSupportContractDetails` | Returns Enterprise Support contract details. | [operations-1.md](operations-1.md#getenterprisesupportcontractdetails) |
| `GetResourcePolicy` | Returns the resource-based policy document attached to the resource in `JSON` format. | [operations-1.md](operations-1.md#getresourcepolicy) |
| `ListBillingViewSegments` | Lists the segments of a billing view over a given time period. | [operations-1.md](operations-1.md#listbillingviewsegments) |
| `ListBillingViews` | Lists the billing views available for a given time period. | [operations-1.md](operations-1.md#listbillingviews) |
| `ListBusinessSupportAccountCharges` | Returns Business Support charges broken down at the linked account level for a given billing month. | [operations-1.md](operations-1.md#listbusinesssupportaccountcharges) |
| `ListBusinessSupportSubscriptionHistory` | Returns the history of Business Support subscription contracts across accounts. | [operations-1.md](operations-1.md#listbusinesssupportsubscriptionhistory) |
| `ListContracts` | Lists the private pricing contracts that your Amazon Web Services account is an eligible payer account of. | [operations-1.md](operations-1.md#listcontracts) |
| `ListContractualInvestmentAttestations` | Lists the investment attestations submitted under a specific private pricing contract. | [operations-1.md](operations-1.md#listcontractualinvestmentattestations) |
| `ListContractualInvestmentSummaries` | Lists the investment summaries within a specific private pricing contract. | [operations-1.md](operations-1.md#listcontractualinvestmentsummaries) |
| `ListContractualInvestments` | Lists the investments within a specific investment summary. | [operations-1.md](operations-1.md#listcontractualinvestments) |
| `ListEnterpriseSupportLinkedAccountCharges` | Returns Support-eligible spend broken down at linked account level. | [operations-1.md](operations-1.md#listenterprisesupportlinkedaccountcharges) |
| `ListSourceViewsForBillingView` | Lists the source views (managed Amazon Web Services billing views) associated with the billing view. | [operations-1.md](operations-1.md#listsourceviewsforbillingview) |
| `ListTagsForResource` | Lists tags associated with the billing view resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `RedeemCredits` | Redeems an Amazon Web Services promotional credit code on behalf of the calling account. | [operations-1.md](operations-1.md#redeemcredits) |
| `SplitCredit` | Splits the available balance of a credit into 2 to 99 new credits in the same account, and cancels the original credit. | [operations-1.md](operations-1.md#splitcredit) |
| `TagResource` | An API operation for adding one or more tags (key-value pairs) to a resource. | [operations-1.md](operations-1.md#tagresource) |
| `TransferCredit` | Moves a credit to another account in the same consolidated billing family. | [operations-1.md](operations-1.md#transfercredit) |
| `UntagResource` | Removes one or more tags from a resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateBillingPreferences` | Updates billing preferences for the specified feature. | [operations-1.md](operations-1.md#updatebillingpreferences) |
| `UpdateBillingView` | An API to update the attributes of the billing view. | [operations-1.md](operations-1.md#updatebillingview) |
| Data types | Structures, unions, enums and errors referenced by the operations of `billing`. | [shapes-1.md](shapes-1.md) |
