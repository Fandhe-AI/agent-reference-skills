---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/invoicing/service/2024-12-01/invoicing-2024-12-01.json
---

# AWS Invoicing data types (invoicing)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `invoicing`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/invoicing/service/2024-12-01/invoicing-2024-12-01.json#L254-L264 (shape `BuyerDomain`, lines 254-264 of the model file, verbatim):

```json
    "com.amazonaws.invoicing#BuyerDomain": {
      "type": "enum",
      "members": {
        "NetworkID": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "NetworkID"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..1024; pattern `^[\s\S]*$` |  |
| `resourceName` | string | no | length 1..256; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | You don't have sufficient access to perform this action. |

### AmountBreakdown

- Kind: structure
- Details about how the total amount was calculated and categorized.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubTotalAmount` | string | no | length 0..1024; pattern `^[\s\S]*$` | The total of a set of the breakdown. |
| `Discounts` | [DiscountsBreakdown](shapes-1.md#discountsbreakdown) | no |  | The discounted amount. |
| `Taxes` | [TaxesBreakdown](shapes-1.md#taxesbreakdown) | no |  | The tax amount. |
| `Fees` | [FeesBreakdown](shapes-1.md#feesbreakdown) | no |  | The fee amount. |

### BillType

- Kind: enum

| Value | Description |
|---|---|
| `ANNIVERSARY` |  |
| `PURCHASE` |  |
| `REFUND` |  |

### BillingEntity

- Kind: enum

| Value | Description |
|---|---|
| `AWS` |  |
| `AWS_MARKETPLACE` |  |

### BillingPeriod

- Kind: structure
- The billing period for which you want to retrieve invoice-related documents.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Month` | integer | yes | range 1..12 | The billing period month. |
| `Year` | integer | yes | range 2005..2050 | The billing period year. |

### BuyerDomain

- Kind: enum

| Value | Description |
|---|---|
| `NetworkID` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request could not be completed due to a conflict with the current state of the resource. This exception occurs when a concurrent modification is detected during an update operation, or when attempting to create a resource that already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..1024; pattern `^[\s\S]*$` |  |
| `resourceId` | string | no | length 0..1024; pattern `^[\s\S]*$` | The identifier of the resource that caused the conflict. |
| `resourceType` | string | no | length 0..1024; pattern `^[\s\S]*$` | The type of resource that caused the conflict. |

### ConnectionTestingMethod

- Kind: enum

| Value | Description |
|---|---|
| `PROD_ENV_DOLLAR_TEST` |  |
| `TEST_ENV_REPLAY_TEST` |  |

### Contact

- Kind: structure
- Represents contact information for a person or role associated with the procurement portal preference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..1024; pattern `^[\s\S]*$` | The name of the contact person or role. |
| `Email` | string | no | length 1..1024; pattern `^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$`; sensitive | The email address of the contact person or role. |

### CurrencyExchangeDetails

- Kind: structure
- The details of currency exchange.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceCurrencyCode` | string | no | length 0..1024; pattern `^[\s\S]*$` | The exchange source currency. |
| `TargetCurrencyCode` | string | no | length 0..1024; pattern `^[\s\S]*$` | The exchange target currency. |
| `Rate` | string | no | length 0..1024; pattern `^[\s\S]*$` | The currency exchange rate. |

### DateInterval

- Kind: structure
- The time period that you want invoice-related documents for.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartDate` | timestamp | yes |  | The beginning of the time period that you want invoice-related documents for. The start date is inclusive. For example, if `start` is `2019-01-01`, AWS retrieves invoices starting at `2019-01-01` up to the end date. |
| `EndDate` | timestamp | yes |  | The end of the time period that you want invoice-related documents for. The end date is exclusive. For example, if `end` is `2019-01-10`, Amazon Web Services retrieves invoice-related documents from the start date up to, but not including, `2018-01-10`. |

### DiscountsBreakdown

- Kind: structure
- The discounts details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Breakdown` | list<[DiscountsBreakdownAmount](shapes-1.md#discountsbreakdownamount)> | no |  | The list of discounts information. |
| `TotalAmount` | string | no | length 0..1024; pattern `^[\s\S]*$` | The discount's total amount. |

### DiscountsBreakdownAmount

- Kind: structure
- The discounted amount.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..1024; pattern `^[\s\S]*$` | The list of discounts information. |
| `Amount` | string | no | length 0..1024; pattern `^[\s\S]*$` | The discounted amount. |
| `Rate` | string | no | length 0..1024; pattern `^[\s\S]*$` | The details for the discount rate.. |

### DocumentFormat

- Kind: enum
- The standard format of an e-invoice document.

| Value | Description |
|---|---|
| `UBL_2_1` | OASIS Universal Business Language (UBL) 2.1. |
| `CXML_1_2` | Commerce eXtensible Markup Language (cXML) 1.2. |

### EinvoiceDeliveryAttachmentType

- Kind: enum

| Value | Description |
|---|---|
| `INVOICE_PDF` |  |
| `RFP_PDF` |  |

### EinvoiceDeliveryDocumentType

- Kind: enum

| Value | Description |
|---|---|
| `AWS_CLOUD_INVOICE` |  |
| `AWS_CLOUD_CREDIT_MEMO` |  |
| `AWS_MARKETPLACE_INVOICE` |  |
| `AWS_MARKETPLACE_CREDIT_MEMO` |  |
| `AWS_REQUEST_FOR_PAYMENT` |  |

### EinvoiceDeliveryPreference

- Kind: structure
- Specifies the preferences for e-invoice delivery, including document types, attachment types, and customization settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EinvoiceDeliveryDocumentTypes` | list<[EinvoiceDeliveryDocumentType](shapes-1.md#einvoicedeliverydocumenttype)> | yes | length 0..10 | The types of e-invoice documents to be delivered. A `CUSTOM` preference doesn't support `AWS_REQUEST_FOR_PAYMENT`. |
| `EinvoiceDeliveryAttachmentTypes` | list<[EinvoiceDeliveryAttachmentType](shapes-1.md#einvoicedeliveryattachmenttype)> | no |  | The types of attachments to include with the e-invoice delivery. Not supported for a `CUSTOM` preference. |
| `Protocol` | [Protocol](shapes-1.md#protocol) | yes |  | The communication protocol to use for e-invoice delivery. The value depends on the portal:<br>- For Zip, use Universal Business Language (`UBL`).<br>- For `CUSTOM`, this is a placeholder. Set it to `CXML`.<br>- For all other procurement portals, use commerce eXtensible Markup Language (cXML). |
| `PurchaseOrderDataSources` | list<[PurchaseOrderDataSource](shapes-1.md#purchaseorderdatasource)> | yes |  | The sources of purchase order data to use for e-invoice generation and delivery. A `CUSTOM` preference doesn't support an entry for `AWS_REQUEST_FOR_PAYMENT`. |
| `ConnectionTestingMethod` | [ConnectionTestingMethod](shapes-1.md#connectiontestingmethod) | yes |  | The method to use for testing the connection to the procurement portal. For a `CUSTOM` preference, this is a placeholder. Set it to `PROD_ENV_DOLLAR_TEST`; `TEST_ENV_REPLAY_TEST` isn't supported. Amazon Web Services sends one test event with the e-invoice ID `TEST-EINVOICE` instead. |
| `EinvoiceDeliveryActivationDate` | timestamp | yes |  | The date when e-invoice delivery should be activated for this preference. |

### EinvoiceDeliveryStatus

- Kind: enum

| Value | Description |
|---|---|
| `DELIVERED` |  |
| `NOT_DELIVERED` |  |

### Entity

- Kind: structure
- The organization name providing Amazon Web Services services.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvoicingEntity` | string | no | length 0..1024; pattern `^[\s\S]*$` | The name of the entity that issues the Amazon Web Services invoice. |
| `BillingEntity` | [BillingEntity](shapes-1.md#billingentity) | no |  | Helps you identify whether your invoices are for Amazon Web Services Marketplace or for purchases of other Amazon Web Services services. |

### FeatureConfigurations

- Kind: structure
- Contains the default feature configuration settings for a procurement portal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvoiceConfiguration` | [InvoiceConfiguration](shapes-1.md#invoiceconfiguration) | no |  | The invoice configuration settings for the procurement portal. |

### FeesBreakdown

- Kind: structure
- The details of fees.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Breakdown` | list<[FeesBreakdownAmount](shapes-1.md#feesbreakdownamount)> | no |  | The list of fees information. |
| `TotalAmount` | string | no | length 0..1024; pattern `^[\s\S]*$` | The total amount of fees. |

### FeesBreakdownAmount

- Kind: structure
- The fee amount.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..1024; pattern `^[\s\S]*$` | The list of fees information. |
| `Amount` | string | no | length 0..1024; pattern `^[\s\S]*$` | The fee amount. |
| `Rate` | string | no | length 0..1024; pattern `^[\s\S]*$` | Details about the rate amount. |

### Filters

- Kind: structure
- An optional input to the list API. If multiple filters are specified, the returned list will be a configuration that match all of the provided filters. Supported filter types are `InvoiceReceivers`, `Names`, and `Accounts`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Names` | list<string> | no |  | An optional input to the list API. You can specify a list of invoice unit names inside filters to return invoice units that match only the specified invoice unit names. If multiple names are provided, the result is an `OR` condition (match any) of the specified invoice unit names. |
| `InvoiceReceivers` | list<string> | no | length 1..1000 | You can specify a list of Amazon Web Services account IDs inside filters to return invoice units that match only the specified accounts. If multiple accounts are provided, the result is an `OR` condition (match any) of the specified accounts. This filter only matches the specified accounts on the invoice receivers of the invoice units. |
| `Accounts` | list<string> | no | length 1..1000 | You can specify a list of Amazon Web Services account IDs inside filters to return invoice units that match only the specified accounts. If multiple accounts are provided, the result is an `OR` condition (match any) of the specified accounts. The specified account IDs are matched with either the receiver or the linked accounts in the rules. |
| `BillSourceAccounts` | list<string> | no | length 1..1000 | A list of Amazon Web Services account IDs used to filter invoice units. These are payer accounts from other Organizations that have delegated their billing responsibility to the receiver account through the billing transfer feature. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The processing request failed because of an unknown error, exception, or failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `retryAfterSeconds` | integer | no |  | The processing request failed because of an unknown error, exception, or failure. |
| `message` | string | no | length 0..1024; pattern `^[\s\S]*$` |  |

### InvoiceConfiguration

- Kind: structure
- Specifies the supported document types and attachment types for invoice delivery to a procurement portal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentTypes` | list<[EinvoiceDeliveryDocumentType](shapes-1.md#einvoicedeliverydocumenttype)> | no | length 0..10 | The e-invoice document types supported by the procurement portal. |
| `AttachmentTypes` | list<[EinvoiceDeliveryAttachmentType](shapes-1.md#einvoicedeliveryattachmenttype)> | no |  | The attachment types supported by the procurement portal for e-invoice delivery. |

### InvoiceCurrencyAmount

- Kind: structure
- The amount charged after taxes, in the preferred currency.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalAmount` | string | no | length 0..1024; pattern `^[\s\S]*$` | The invoice currency amount. |
| `TotalAmountBeforeTax` | string | no | length 0..1024; pattern `^[\s\S]*$` | Details about the invoice total amount before tax. |
| `CurrencyCode` | string | no | length 3..3 | The currency dominion of the invoice document. |
| `AmountBreakdown` | [AmountBreakdown](shapes-1.md#amountbreakdown) | no |  | Details about the invoice currency amount. |
| `CurrencyExchangeDetails` | [CurrencyExchangeDetails](shapes-1.md#currencyexchangedetails) | no |  | The details of currency exchange. |

### InvoiceFrequency

- Kind: enum

| Value | Description |
|---|---|
| `ONE_TIME` |  |
| `RECURRING` |  |

### InvoicePDF

- Kind: structure
- Invoice document data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvoiceId` | string | no | length 0..1024; pattern `^.*$` | Your unique invoice ID. |
| `DocumentUrl` | string | no | length 0..1024; pattern `^.*$` | The pre-signed URL to download the invoice document. |
| `DocumentUrlExpirationDate` | timestamp | no |  | The pre-signed URL expiration date of the invoice document. |
| `SupplementalDocuments` | list<[SupplementalDocument](shapes-1.md#supplementaldocument)> | no |  | List of supplemental documents associated with the invoice. |

### InvoiceProfile

- Kind: structure
- Contains high-level information about the invoice receiver.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | pattern `^\d{12}$` | The account ID the invoice profile is generated for. |
| `ReceiverName` | string | no | length 0..1024; pattern `^\S+$` | The name of the person receiving the invoice profile. |
| `ReceiverAddress` | [ReceiverAddress](shapes-1.md#receiveraddress) | no | sensitive | The address of the receiver that will be printed on the invoice. |
| `ReceiverEmail` | string | no | length 0..1024; pattern `^\S+$`; sensitive | The email address for the invoice profile receiver. |
| `Issuer` | string | no | length 0..1024; pattern `^\S+$` | This specifies the issuing entity of the invoice. |
| `TaxRegistrationNumber` | string | no | length 0..1024; pattern `^\S+$`; sensitive | Your Tax Registration Number (TRN) information. |

### InvoiceSummariesFilter

- Kind: structure
- Filters for your invoice summaries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimeInterval` | [DateInterval](shapes-1.md#dateinterval) | no |  | The date range for invoice summary retrieval. |
| `BillingPeriod` | [BillingPeriod](shapes-1.md#billingperiod) | no |  | The billing period associated with the invoice documents. |
| `InvoicingEntity` | string | no | length 0..1024; pattern `^[\s\S]*$` | The name of the entity that issues the Amazon Web Services invoice. |
| `ReceiverRole` | [ReceiverRole](shapes-1.md#receiverrole) | no |  | The role of the invoice receiver to filter by.<br>Note:<br>When `ReceiverRole` is specified:<br>- Data is available starting `2025-06-01`. Queries for periods before `2025-06-01` return a validation error.<br>- `TimeInterval` supports a time interval of up to 5 years. Without `ReceiverRole`, `TimeInterval` is limited to one month. |

### InvoiceSummariesSelector

- Kind: structure
- Specifies the invoice summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | [ListInvoiceSummariesResourceType](shapes-1.md#listinvoicesummariesresourcetype) | yes |  | The query identifier type (`INVOICE_ID` or `ACCOUNT_ID`). |
| `Value` | string | yes | length 0..1024; pattern `^.*$` | The value of the query identifier. |

### InvoiceSummary

- Kind: structure
- The invoice that the API retrieved.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | pattern `^\d{12}$` | The Amazon Web Services account ID. |
| `InvoiceId` | string | no | length 0..1024; pattern `^[\s\S]*$` | The invoice ID. |
| `IssuedDate` | timestamp | no |  | The issued date of the invoice. |
| `DueDate` | timestamp | no |  | The invoice due date. |
| `BillSourceAccounts` | list<string> | no |  | The list of Amazon Web Services account IDs that are the bill source of the invoice. Currently, only a single bill source account is returned. |
| `BillSourceAccountsTotalCount` | integer | no |  | The total number of accounts that are the bill source of the invoice. |
| `ReceiverRole` | [ReceiverRole](shapes-1.md#receiverrole) | no |  | The role of the invoice receiver. |
| `Entity` | [Entity](shapes-1.md#entity) | no |  | The organization name providing Amazon Web Services services. |
| `BillingPeriod` | [BillingPeriod](shapes-1.md#billingperiod) | no |  | The billing period of the invoice-related document. |
| `InvoiceFrequency` | [InvoiceFrequency](shapes-1.md#invoicefrequency) | no |  | The frequency of the invoice. |
| `BillType` | [BillType](shapes-1.md#billtype) | no |  | The type of the bill. |
| `InvoiceType` | [InvoiceType](shapes-1.md#invoicetype) | no |  | The type of invoice. |
| `CommercialInvoiceId` | string | no | length 0..1024; pattern `^[\s\S]*$` | The commercial invoice ID. This is only applicable for tax invoices and identifies the associated commercial invoice. |
| `OriginalInvoiceId` | string | no | length 0..1024; pattern `^[\s\S]*$` | The initial or original invoice ID. |
| `PurchaseOrderNumber` | string | no | length 0..1024; pattern `^[\s\S]*$` | The purchase order number associated to the invoice. |
| `EinvoiceDeliveryStatus` | [EinvoiceDeliveryStatus](shapes-1.md#einvoicedeliverystatus) | no |  | The e-invoice delivery status. |
| `TaxAuthorityStatus` | [TaxAuthorityStatus](shapes-1.md#taxauthoritystatus) | no |  | The current status of an invoice as reported to the tax authority. This captures scenarios where an invoice may be cancelled after issuance. |
| `BaseCurrencyAmount` | [InvoiceCurrencyAmount](shapes-1.md#invoicecurrencyamount) | no |  | The summary with the product and service currency. |
| `TaxCurrencyAmount` | [InvoiceCurrencyAmount](shapes-1.md#invoicecurrencyamount) | no |  | The summary with the tax currency. |
| `PaymentCurrencyAmount` | [InvoiceCurrencyAmount](shapes-1.md#invoicecurrencyamount) | no |  | The summary with the customer configured currency. |

### InvoiceType

- Kind: enum

| Value | Description |
|---|---|
| `INVOICE` |  |
| `CREDIT_MEMO` |  |
| `PAYMENT_RECEIPT` |  |
| `SETTLEMENT_STATEMENT` |  |
| `SETTLEMENT_STATEMENT_CREDIT` |  |

### InvoiceUnit

- Kind: structure
- An invoice unit is a set of mutually exclusive accounts that correspond to your business entity. Invoice units allow you separate Amazon Web Services account costs and configures your invoice for each business entity going forward.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvoiceUnitArn` | string | no | length 1..256; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | ARN to identify an invoice unit. This information can't be modified or deleted. |
| `InvoiceReceiver` | string | no | pattern `^\d{12}$` | The account that receives invoices related to the invoice unit. |
| `Name` | string | no | length 1..50; pattern `^(?! )[\p{L}\p{N}\p{Z}-_]*(?<! )$` | A unique name that is distinctive within your Amazon Web Services. |
| `Description` | string | no | length 0..500; pattern `^[\S\s]*$` | The assigned description for an invoice unit. This information can't be modified or deleted. |
| `TaxInheritanceDisabled` | boolean | no |  | Whether the invoice unit based tax inheritance is/ should be enabled or disabled. |
| `Rule` | [InvoiceUnitRule](shapes-1.md#invoiceunitrule) | no |  | An `InvoiceUnitRule` object used the categorize invoice units. |
| `LastModified` | timestamp | no |  | The last time the invoice unit was updated. This is important to determine the version of invoice unit configuration used to create the invoices. Any invoice created after this modified time will use this invoice unit configuration. |

### InvoiceUnitRule

- Kind: structure
- This is used to categorize the invoice unit. Values are Amazon Web Services account IDs. Currently, the only supported rule is `LINKED_ACCOUNT`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LinkedAccounts` | list<string> | no | length 0..1000 | The list of `LINKED_ACCOUNT` IDs where charges are included within the invoice unit. |
| `BillSourceAccounts` | list<string> | no | length 0..1000 | A list of Amazon Web Services account IDs that have delegated their billing responsibility to the receiver account through transfer billing. Unlike linked accounts, these bill source accounts can be payer accounts from other organizations that have authorized billing transfer to this account. |

### ListInvoiceSummariesResourceType

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT_ID` |  |
| `INVOICE_ID` |  |

### MarketplacePunchOutPreference

- Kind: structure
- Represents the Amazon Web Services Marketplace PunchOut configuration for a procurement portal preference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApprovalRequestRedirectUrl` | string | no | length 0..1024; pattern `^\S+$` | The URL that buyers are redirected to for approval requests in the procurement portal. This is only supported for Coupa. When provided together with the procurement portal instance endpoint, its host must match the host of that endpoint. |

### ProcurementPortal

- Kind: structure
- Contains metadata for a procurement portal, including the portal identifier, name, and default feature configurations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PortalIdentifier` | string | yes | length 1.. | The unique identifier of the procurement portal. |
| `PortalName` | [ProcurementPortalName](shapes-1.md#procurementportalname) | yes |  | The name of the procurement portal. |
| `PortalDisplayName` | string | no | length 0..1024; pattern `^[\s\S]*$` | The display name of the procurement portal. |
| `DefaultFeatureConfigurations` | [FeatureConfigurations](shapes-1.md#featureconfigurations) | no |  | The default feature configurations for the procurement portal. |

### ProcurementPortalEnv

- Kind: enum
- The environment of a procurement portal supplier. `PROD` indicates the production environment. `TEST` indicates the sandbox or test environment.

| Value | Description |
|---|---|
| `PROD` | The production environment. |
| `TEST` | The sandbox or test environment. |

### ProcurementPortalName

- Kind: enum

| Value | Description |
|---|---|
| `SAP_BUSINESS_NETWORK` |  |
| `COUPA` |  |
| `JAGGAER` |  |
| `ZIP` |  |
| `CUSTOM` |  |

### ProcurementPortalPreference

- Kind: structure
- Represents the full configuration of a procurement portal preference, including settings for e-invoice delivery and purchase order retrieval.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AwsAccountId` | string | yes | pattern `^\d{12}$` | The Amazon Web Services account ID associated with this procurement portal preference. |
| `ProcurementPortalPreferenceArn` | string | yes | length 1..256; pattern `^arn:aws:invoicing::[0-9]{12}:procurement-portal-preference/[-a-zA-Z0-9]+$` | The Amazon Resource Name (ARN) of the procurement portal preference. |
| `ProcurementPortalName` | [ProcurementPortalName](shapes-1.md#procurementportalname) | yes |  | The name of the procurement portal. |
| `BuyerDomain` | [BuyerDomain](shapes-1.md#buyerdomain) | yes |  | The domain identifier for the buyer in the procurement portal. |
| `BuyerIdentifier` | string | yes | length 0..1024; pattern `^\S+$` | The unique identifier for the buyer in the procurement portal. |
| `EinvoiceDeliveryEmail` | string | no | length 1..1024; pattern `^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$`; sensitive | The production email address that receives customer invoices for Zip. |
| `SupplierDomain` | [SupplierDomain](shapes-1.md#supplierdomain) | yes |  | The domain identifier for the supplier in the procurement portal. |
| `SupplierIdentifier` | string | yes | length 0..1024; pattern `^\S+$` | The supplier identifier in the procurement portal. |
| `Selector` | [ProcurementPortalPreferenceSelector](shapes-1.md#procurementportalpreferenceselector) | no |  |  |
| `ProcurementPortalSharedSecret` | string | no | length 0..1024; pattern `^\S+$` | The shared secret or authentication credential used for secure communication with the procurement portal. |
| `ProcurementPortalInstanceEndpoint` | string | no | length 0..1024; pattern `^\S+$` | The endpoint URL where e-invoices are delivered to the procurement portal. |
| `PurchaseOrderRetrievalEndpoint` | string | no | length 0..1024; pattern `^\S+$` | The endpoint URL used for retrieving purchase orders from the procurement portal. |
| `TestEnvPreference` | [TestEnvPreference](shapes-1.md#testenvpreference) | no |  | Configuration on settings for the test environment of the procurement portal. |
| `EinvoiceDeliveryEnabled` | boolean | yes |  | Indicates whether e-invoice delivery is enabled for this procurement portal preference. |
| `EinvoiceDeliveryPreference` | [EinvoiceDeliveryPreference](shapes-1.md#einvoicedeliverypreference) | no |  | The e-invoice delivery configuration including document types, attachment types, and customization settings. |
| `PurchaseOrderRetrievalEnabled` | boolean | yes |  | Indicates whether purchase order retrieval is enabled for this procurement portal preference. |
| `MarketplacePunchOutEnabled` | boolean | no |  | Indicates whether Amazon Web Services Marketplace PunchOut is enabled for this procurement portal preference. Defaults to `false`. |
| `MarketplacePunchOutPreference` | [MarketplacePunchOutPreference](shapes-1.md#marketplacepunchoutpreference) | no |  | The Amazon Web Services Marketplace PunchOut configuration for this procurement portal preference. This is present when `MarketplacePunchOutEnabled` is `true`. |
| `Contacts` | list<[Contact](shapes-1.md#contact)> | no | length 0..1 | List of contact information for portal administrators and technical contacts. This list is empty for a `CUSTOM` preference. |
| `EinvoiceDeliveryPreferenceStatus` | [ProcurementPortalPreferenceStatus](shapes-1.md#procurementportalpreferencestatus) | no |  | The current status of the e-invoice delivery preference. |
| `EinvoiceDeliveryPreferenceStatusReason` | string | no | length 0..1024; pattern `^[\s\S]*$` | The reason for the current e-invoice delivery preference status. |
| `PurchaseOrderRetrievalPreferenceStatus` | [ProcurementPortalPreferenceStatus](shapes-1.md#procurementportalpreferencestatus) | no |  | The current status of the purchase order retrieval preference. |
| `PurchaseOrderRetrievalPreferenceStatusReason` | string | no | length 0..1024; pattern `^[\s\S]*$` | The reason for the current purchase order retrieval preference status. |
| `Version` | long | yes |  | The version number of the procurement portal preference configuration. |
| `CreateDate` | timestamp | yes |  | The date and time when the procurement portal preference was created. |
| `LastUpdateDate` | timestamp | yes |  | The date and time when the procurement portal preference was last updated. |

### ProcurementPortalPreferenceSelector

- Kind: structure
- Specifies criteria for selecting which invoices should be processed using a particular procurement portal preference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvoiceUnitArns` | list<string> | no | length 0..500 | The Amazon Resource Name (ARN) of invoice unit identifiers to which this preference applies. |
| `SellerOfRecords` | list<string> | no | length 0..100 | The list of seller of record IDs to which this preference applies. |

### ProcurementPortalPreferenceStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_VERIFICATION` |  |
| `VALIDATED` |  |
| `TEST_INITIALIZED` |  |
| `TEST_INITIALIZATION_FAILED` |  |
| `TEST_FAILED` |  |
| `ACTIVE` |  |
| `SUSPENDED` |  |

### ProcurementPortalPreferenceSummary

- Kind: structure
- Provides a summary of a procurement portal preference, including key identifiers and status information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AwsAccountId` | string | yes | pattern `^\d{12}$` | The Amazon Web Services account ID associated with this procurement portal preference summary. |
| `ProcurementPortalPreferenceArn` | string | yes | length 1..256; pattern `^arn:aws:invoicing::[0-9]{12}:procurement-portal-preference/[-a-zA-Z0-9]+$` | The Amazon Resource Name (ARN) of the procurement portal preference. |
| `ProcurementPortalName` | [ProcurementPortalName](shapes-1.md#procurementportalname) | yes |  | The name of the procurement portal. |
| `BuyerDomain` | [BuyerDomain](shapes-1.md#buyerdomain) | yes |  | The domain identifier for the buyer in the procurement portal. |
| `BuyerIdentifier` | string | yes | length 0..1024; pattern `^\S+$` | The unique identifier for the buyer in the procurement portal. |
| `SupplierDomain` | [SupplierDomain](shapes-1.md#supplierdomain) | yes |  | The domain identifier for the supplier in the procurement portal. |
| `SupplierIdentifier` | string | yes | length 0..1024; pattern `^\S+$` | The supplier identifier in the procurement portal. |
| `Selector` | [ProcurementPortalPreferenceSelector](shapes-1.md#procurementportalpreferenceselector) | no |  |  |
| `EinvoiceDeliveryEnabled` | boolean | yes |  | Indicates whether e-invoice delivery is enabled for this procurement portal preference. |
| `PurchaseOrderRetrievalEnabled` | boolean | yes |  | Indicates whether purchase order retrieval is enabled for this procurement portal preference. |
| `MarketplacePunchOutEnabled` | boolean | no |  | Indicates whether Amazon Web Services Marketplace PunchOut is enabled for this procurement portal preference. Defaults to `false`. |
| `EinvoiceDeliveryPreferenceStatus` | [ProcurementPortalPreferenceStatus](shapes-1.md#procurementportalpreferencestatus) | no |  | The current status of the e-invoice delivery preference in this summary. |
| `EinvoiceDeliveryPreferenceStatusReason` | string | no | length 0..1024; pattern `^[\s\S]*$` | The reason for the current e-invoice delivery preference status in this summary. |
| `PurchaseOrderRetrievalPreferenceStatus` | [ProcurementPortalPreferenceStatus](shapes-1.md#procurementportalpreferencestatus) | no |  | The current status of the purchase order retrieval preference in this summary. |
| `PurchaseOrderRetrievalPreferenceStatusReason` | string | no | length 0..1024; pattern `^[\s\S]*$` | The reason for the current purchase order retrieval preference status in this summary. |
| `Version` | long | yes |  | The version number of the procurement portal preference configuration in this summary. |
| `CreateDate` | timestamp | yes |  | The date and time when the procurement portal preference was created. |
| `LastUpdateDate` | timestamp | yes |  | The date and time when the procurement portal preference was last updated. |

### ProcurementPortalSupplier

- Kind: structure
- Contains metadata for a supplier configured within a procurement portal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SupplierIdentifier` | string | yes | length 1.. | The allowlisted supplier identifier in the procurement portal. Use this exact value as the `SupplierIdentifier` when you create the procurement portal preference. |
| `SellerOfRecord` | string | no | length 0..1024; pattern `^\S+$` | The Amazon Web Services seller of record associated with the supplier—the Amazon Web Services legal entity that issues invoices for the account (for example, `AWS_INC` or `AWS_EUROPE`). |
| `CountryCode` | string | no | length 2..2; pattern `^[A-Z]{2}$` | The two-letter ISO 3166-1 alpha-2 country code associated with the supplier. |
| `Environment` | [ProcurementPortalEnv](shapes-1.md#procurementportalenv) | no |  | The environment identifier for the supplier in the procurement portal. PROD for production env, or TEST for sandbox/test env. |

### Protocol

- Kind: enum

| Value | Description |
|---|---|
| `CXML` | The cXML protocol. Use this protocol for every procurement portal other than Zip. |
| `UBL` | The Universal Business Language (UBL) protocol. Use this protocol only for Zip. |

### PurchaseOrderDataSource

- Kind: structure
- Specifies the source configuration for retrieving purchase order data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EinvoiceDeliveryDocumentType` | [EinvoiceDeliveryDocumentType](shapes-1.md#einvoicedeliverydocumenttype) | no |  | The type of e-invoice document that requires purchase order data. |
| `PurchaseOrderDataSourceType` | [PurchaseOrderDataSourceType](shapes-1.md#purchaseorderdatasourcetype) | no |  | The type of source for purchase order data. |

### PurchaseOrderDataSourceType

- Kind: enum

| Value | Description |
|---|---|
| `ASSOCIATED_PURCHASE_ORDER_REQUIRED` |  |
| `PURCHASE_ORDER_NOT_REQUIRED` |  |

### ReceiverAddress

- Kind: structure
- The details of the address associated with the receiver.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AddressLine1` | string | no | length 0..1024; pattern `^[\s\S]*$` | The first line of the address. |
| `AddressLine2` | string | no | length 0..1024; pattern `^[\s\S]*$` | The second line of the address, if applicable. |
| `AddressLine3` | string | no | length 0..1024; pattern `^[\s\S]*$` | The third line of the address, if applicable. |
| `DistrictOrCounty` | string | no | length 0..1024; pattern `^[\s\S]*$` | The district or country the address is located in. |
| `City` | string | no | length 0..1024; pattern `^[\s\S]*$` | The city that the address is in. |
| `StateOrRegion` | string | no | length 0..1024; pattern `^[\s\S]*$` | The state, region, or province the address is located. |
| `CountryCode` | string | no | length 0..1024; pattern `^[\s\S]*$` | The country code for the country the address is in. |
| `CompanyName` | string | no | length 0..1024; pattern `^[\s\S]*$` | A unique company name. |
| `PostalCode` | string | no | length 0..1024; pattern `^[\s\S]*$` | The postal code associated with the address. |

### ReceiverRole

- Kind: enum

| Value | Description |
|---|---|
| `SELLER` |  |
| `RESELLER` |  |
| `BUYER` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..1024; pattern `^[\s\S]*$` |  |
| `resourceName` | string | no | length 1..256; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The resource could not be found. |

### ResourceTag

- Kind: structure
- The tag structure that contains a tag key and value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | The object key of your of your resource tag. |
| `Value` | string | yes | length 0..256 | The specific value of the resource tag. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request was rejected because it attempted to create resources beyond the current Amazon Web Services account limits. The error message describes the limit exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..1024; pattern `^[\s\S]*$` |  |

### SupplementalDocument

- Kind: structure
- Supplemental document associated with the invoice.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentType` | [SupplementalDocumentType](shapes-1.md#supplementaldocumenttype) | no |  | The type of supplemental document. |
| `DocumentId` | string | no | length 0..1024; pattern `^.*$` | The ID of the supplemental document. |
| `DocumentUrl` | string | no | length 0..1024; pattern `^.*$` | The pre-signed URL to download invoice supplemental document. |
| `DocumentUrlExpirationDate` | timestamp | no |  | The pre-signed URL expiration date of invoice supplemental document. |

### SupplementalDocumentType

- Kind: enum

| Value | Description |
|---|---|
| `GOVERNMENT_INVOICE` |  |
| `TAX_E_INVOICE` |  |
| `PAYMENT_RECEIPT` |  |
| `SUPPLEMENT` |  |

### SupplierDomain

- Kind: enum

| Value | Description |
|---|---|
| `NetworkID` |  |

### TaxAuthorityStatus

- Kind: enum

| Value | Description |
|---|---|
| `ISSUED` |  |
| `CANCELLED` |  |

### TaxesBreakdown

- Kind: structure
- The details of the taxes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Breakdown` | list<[TaxesBreakdownAmount](shapes-1.md#taxesbreakdownamount)> | no |  | A list of tax information. |
| `TotalAmount` | string | no | length 0..1024; pattern `^[\s\S]*$` | The total amount for your taxes. |

### TaxesBreakdownAmount

- Kind: structure
- The tax amount.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..1024; pattern `^[\s\S]*$` | The details of the taxes. |
| `Amount` | string | no | length 0..1024; pattern `^[\s\S]*$` | The tax amount. |
| `Rate` | string | no | length 0..1024; pattern `^[\s\S]*$` | The details of the tax rate. |

### TestEnvPreference

- Kind: structure
- Contains configuration settings for testing the procurement portal integration in a non-production environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BuyerDomain` | [BuyerDomain](shapes-1.md#buyerdomain) | yes |  | The domain identifier for the buyer in the test environment of the procurement portal. |
| `BuyerIdentifier` | string | yes | length 0..1024; pattern `^\S+$` | The unique identifier for the buyer in the test environment of the procurement portal. |
| `SupplierDomain` | [SupplierDomain](shapes-1.md#supplierdomain) | yes |  | The domain identifier for the supplier in the test environment of the procurement portal. |
| `SupplierIdentifier` | string | yes | length 0..1024; pattern `^\S+$` | Specifies the supplier identifier in the test environment of the procurement portal. |
| `ProcurementPortalSharedSecret` | string | no | length 0..1024; pattern `^\S+$` | The shared secret or authentication credential used for secure communication with the test environment. |
| `ProcurementPortalInstanceEndpoint` | string | no | length 0..1024; pattern `^\S+$` | The endpoint URL where e-invoices are delivered in the test environment. |
| `PurchaseOrderRetrievalEndpoint` | string | no | length 0..1024; pattern `^\S+$` | The endpoint URL used for retrieving purchase orders in the test environment. |
| `EinvoiceDeliveryEmail` | string | no | length 1..1024; pattern `^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$`; sensitive | The test environment email address that receives customer invoices for Zip. |

### TestEnvPreferenceInput

- Kind: structure
- Input parameters for configuring test environment preferences for a procurement portal.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BuyerDomain` | [BuyerDomain](shapes-1.md#buyerdomain) | yes |  | The domain identifier to use for the buyer in the test environment. |
| `BuyerIdentifier` | string | yes | length 0..1024; pattern `^\S+$` | The unique identifier to use for the buyer in the test environment. |
| `SupplierDomain` | [SupplierDomain](shapes-1.md#supplierdomain) | yes |  | The domain identifier to use for the supplier in the test environment. |
| `SupplierIdentifier` | string | yes | length 0..1024; pattern `^\S+$` | Specifies the supplier identifier in the test environment. The value depends on the portal:<br>- For Coupa, specify a free-form value.<br>- For all other portals, use the exact `SupplierIdentifier` that `ListProcurementPortalSuppliers` returns for the test environment. |
| `ProcurementPortalSharedSecret` | string | no | length 0..1024; pattern `^\S+$` | The shared secret or authentication credential to use for secure communication in the test environment. |
| `ProcurementPortalInstanceEndpoint` | string | no | length 0..1024; pattern `^\S+$` | The endpoint URL where e-invoices will be delivered in the test environment. |
| `EinvoiceDeliveryEmail` | string | no | length 1..1024; pattern `^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$`; sensitive | The test environment email address that receives customer invoices for Zip. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..1024; pattern `^[\s\S]*$` |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by an Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..1024; pattern `^[\s\S]*$` |  |
| `resourceName` | string | no | length 1..256; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | You don't have sufficient access to perform this action. |
| `reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | no |  | You don't have sufficient access to perform this action. |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | The input fails to satisfy the constraints specified by an Amazon Web Services service. |

### ValidationExceptionField

- Kind: structure
- The input fails to satisfy the constraints specified by an Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 0..1024; pattern `^[\s\S]*$` | The input fails to satisfy the constraints specified by an Amazon Web Services service. |
| `message` | string | yes | length 0..1024; pattern `^[\s\S]*$` | The input fails to satisfy the constraints specified by an Amazon Web Services service. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `nonMemberPresent` |  |
| `maxAccountsExceeded` |  |
| `maxInvoiceUnitsExceeded` |  |
| `duplicateInvoiceUnit` |  |
| `mutualExclusionError` |  |
| `accountMembershipError` |  |
| `taxSettingsError` |  |
| `expiredNextToken` |  |
| `invalidNextToken` |  |
| `invalidInput` |  |
| `fieldValidationFailed` |  |
| `cannotParse` |  |
| `unknownOperation` |  |
| `other` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/invoicing/service/2024-12-01/invoicing-2024-12-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
