---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/invoicing/service/2024-12-01/invoicing-2024-12-01.json
---

# AWS Invoicing operations (invoicing)

## Signature / Usage

Operations of `invoicing` (sdkId `Invoicing`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `BatchGetInvoiceProfile`

- This gets the invoice profile associated with a set of accounts. The accounts must be linked accounts under the requester management account organization.
- HTTP: `POST /` with `X-Amz-Target: Invoicing.BatchGetInvoiceProfile`
- CLI: `aws invoicing batch-get-invoice-profile`
- boto3: `batch_get_invoice_profile` (client `invoicing`)
- IAM actions: `invoicing:BatchGetInvoiceProfile`
- Read-only

Request (`BatchGetInvoiceProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountIds` | list<string> | yes | length 1..1000 | Retrieves the corresponding invoice profile data for these account IDs. |

Response (`BatchGetInvoiceProfileResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Profiles` | list<[InvoiceProfile](shapes-1.md#invoiceprofile)> |  | A list of invoice profiles corresponding to the requested accounts. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `BatchGetInvoiceProfile`, lines 128-152 of the model file, verbatim): BatchGetInvoiceProfile

```json
          {
            "title": "BatchGetInvoiceProfile",
            "input": {
              "AccountIds": [
                "111111111111"
              ]
            },
            "output": {
              "Profiles": [
                {
                  "AccountId": "111111111111",
                  "Issuer": "Test",
                  "ReceiverAddress": {
                    "AddressLine1": "Test",
                    "City": "Test",
                    "CountryCode": "LU",
                    "PostalCode": "Test",
                    "StateOrRegion": "Test"
                  },
                  "ReceiverEmail": "test@amazon.com",
                  "ReceiverName": "TestAccount"
                }
              ]
            }
          }
```

### `CreateInvoiceUnit`

- This creates a new invoice unit with the provided definition.
- HTTP: `POST /` with `X-Amz-Target: Invoicing.CreateInvoiceUnit`
- CLI: `aws invoicing create-invoice-unit`
- boto3: `create_invoice_unit` (client `invoicing`)
- IAM actions: `invoicing:CreateInvoiceUnit`, `invoicing:TagResource`
- Idempotent

Request (`CreateInvoiceUnitRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..50; pattern `^(?! )[\p{L}\p{N}\p{Z}-_]*(?<! )$` | The unique name of the invoice unit that is shown on the generated invoice. This can't be changed once it is set. To change this name, you must delete the invoice unit recreate. |
| `InvoiceReceiver` | string | yes | pattern `^\d{12}$` | The Amazon Web Services account ID chosen to be the receiver of an invoice unit. All invoices generated for that invoice unit will be sent to this account ID. |
| `Description` | string | no | length 0..500; pattern `^[\S\s]*$` | The invoice unit's description. This can be changed at a later time. |
| `TaxInheritanceDisabled` | boolean | no | model default `false` | Whether the invoice unit based tax inheritance is/ should be enabled or disabled. |
| `Rule` | [InvoiceUnitRule](shapes-1.md#invoiceunitrule) | yes |  | The `InvoiceUnitRule` object used to create invoice units. |
| `ResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | no | length 0..200 | The tag structure that contains a tag key and value. |
| `ClientToken` | string | no | length 0..1024; pattern `^\S+$` | A unique, case-sensitive identifier that you provide to ensure idempotency of the request. |

Response (`CreateInvoiceUnitResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InvoiceUnitArn` | string | length 1..256; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The ARN to identify an invoice unit. This information can't be modified or deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateProcurementPortalPreference`

- This feature API is subject to changing at any time. For more information, see the [Amazon Web Services Service Terms](https://aws.amazon.com/service-terms/) (Betas and Previews).<br>Creates a procurement portal preference configuration for e-invoice delivery and purchase order retrieval. This preference defines how invoices are delivered to a procurement portal and how purchase orders are retrieved.<br>A `CUSTOM` preference doesn't connect to a procurement portal. When Amazon Web Services issues an e-invoice that matches the preference, Amazon Web Services sends an `Einvoice Issued` event to the default Amazon EventBridge event bus in your account in the US East (N. Virginia) Region. A `CUSTOM` preference supports e-invoice delivery only. Some required members don't apply to `CUSTOM` and take placeholder values, as described for each member. A `CUSTOM` preference doesn't support Marketplace PunchOut. If you set `MarketplacePunchOutEnabled` to `true` or specify `MarketplacePunchOutPreference`, the request fails with a `ValidationException`.
- HTTP: `POST /` with `X-Amz-Target: Invoicing.CreateProcurementPortalPreference`
- CLI: `aws invoicing create-procurement-portal-preference`
- boto3: `create_procurement_portal_preference` (client `invoicing`)
- IAM actions: `invoicing:CreateProcurementPortalPreference`, `invoicing:TagResource`
- Idempotent

Request (`CreateProcurementPortalPreferenceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProcurementPortalName` | [ProcurementPortalName](shapes-1.md#procurementportalname) | yes |  | The name of the procurement portal. Valid values:<br>- `SAP_BUSINESS_NETWORK`: Deliver e-invoices to SAP Business Network.<br>- `COUPA`: Deliver e-invoices to Coupa.<br>- `CUSTOM`: Receive an Amazon EventBridge event for each matching e-invoice instead of delivering e-invoices to a procurement portal. After you create the preference, Amazon Web Services sends one test event with the e-invoice ID `TEST-EINVOICE`. |
| `BuyerDomain` | [BuyerDomain](shapes-1.md#buyerdomain) | yes |  | The domain identifier for the buyer in the procurement portal. For a `CUSTOM` preference, this is a placeholder. Set it to `NetworkID`. |
| `BuyerIdentifier` | string | yes | length 0..1024; pattern `^\S+$` | The unique identifier for the buyer in the procurement portal. For a `CUSTOM` preference, specify a label of your choice, without spaces. |
| `EinvoiceDeliveryEmail` | string | no | length 1..1024; pattern `^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$`; sensitive | The production email address that receives customer invoices for Zip. |
| `SupplierDomain` | [SupplierDomain](shapes-1.md#supplierdomain) | yes |  | The domain identifier for the supplier in the procurement portal. For a `CUSTOM` preference, this is a placeholder. Set it to `NetworkID`. |
| `SupplierIdentifier` | string | yes | length 0..1024; pattern `^\S+$` | Specifies the supplier identifier in the procurement portal. The value depends on the portal:<br>- For Coupa, specify a free-form value.<br>- For `CUSTOM`, this is a placeholder. Set it to `AWS`.<br>- For all other portals, call `ListProcurementPortals` to get the portal identifier, and then call `ListProcurementPortalSuppliers`. Use the exact `SupplierIdentifier` that the operation returns for the appropriate environment. |
| `Selector` | [ProcurementPortalPreferenceSelector](shapes-1.md#procurementportalpreferenceselector) | no |  |  |
| `ProcurementPortalSharedSecret` | string | no | length 0..1024; pattern `^\S+$`; sensitive | The shared secret or authentication credential used to establish secure communication with the procurement portal. This value must be encrypted at rest. Not supported for a `CUSTOM` preference. |
| `ProcurementPortalInstanceEndpoint` | string | no | length 0..1024; pattern `^\S+$` | The endpoint URL where e-invoices will be delivered to the procurement portal. Must be a valid HTTPS URL. Not supported for a `CUSTOM` preference. |
| `TestEnvPreference` | [TestEnvPreferenceInput](shapes-1.md#testenvpreferenceinput) | no |  | Configuration settings for the test environment of the procurement portal. Includes test credentials and endpoints that are used for validation before production deployment. Not supported for a `CUSTOM` preference. |
| `EinvoiceDeliveryEnabled` | boolean | yes |  | Indicates whether e-invoice delivery is enabled for this procurement portal preference. Set to true to enable e-invoice delivery, false to disable. A `CUSTOM` preference sends events only when this is `true`. |
| `EinvoiceDeliveryPreference` | [EinvoiceDeliveryPreference](shapes-1.md#einvoicedeliverypreference) | no |  | Specifies the e-invoice delivery configuration including document types, attachment types, and customization settings for the portal. |
| `PurchaseOrderRetrievalEnabled` | boolean | yes |  | Indicates whether purchase order retrieval is enabled for this procurement portal preference. Set to true to enable PO retrieval, false to disable. Must be `false` for a `CUSTOM` preference. |
| `MarketplacePunchOutEnabled` | boolean | no |  | Specifies whether Amazon Web Services Marketplace PunchOut is enabled for this procurement portal connection. The default value is false. |
| `MarketplacePunchOutPreference` | [MarketplacePunchOutPreference](shapes-1.md#marketplacepunchoutpreference) | no |  | The configuration for Amazon Web Services Marketplace PunchOut. This member is required for Coupa when `MarketplacePunchOutEnabled` is `true`. |
| `Contacts` | list<[Contact](shapes-1.md#contact)> | no | length 0..1 | List of contact information for portal administrators and technical contacts responsible for the e-invoice integration. Specify exactly one contact when `EinvoiceDeliveryEnabled` or `PurchaseOrderRetrievalEnabled` is `true`, for every procurement portal except `CUSTOM`. For a `CUSTOM` preference, omit this member. |
| `ResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | no | length 0..200 | The tags to apply to this procurement portal preference resource. Each tag consists of a key and an optional value. |
| `ClientToken` | string | no | length 0..1024; pattern `^\S+$` | A unique, case-sensitive identifier that you provide to ensure idempotency of the request. |

Response (`CreateProcurementPortalPreferenceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProcurementPortalPreferenceArn` | string | length 1..256; pattern `^arn:aws:invoicing::[0-9]{12}:procurement-portal-preference/[-a-zA-Z0-9]+$` | The Amazon Resource Name (ARN) of the created procurement portal preference. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteInvoiceUnit`

- This deletes an invoice unit with the provided invoice unit ARN.
- HTTP: `POST /` with `X-Amz-Target: Invoicing.DeleteInvoiceUnit`
- CLI: `aws invoicing delete-invoice-unit`
- boto3: `delete_invoice_unit` (client `invoicing`)
- IAM actions: `invoicing:DeleteInvoiceUnit`
- Idempotent

Request (`DeleteInvoiceUnitRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvoiceUnitArn` | string | yes | length 1..256; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The ARN to identify an invoice unit. This information can't be modified or deleted. |
| `ClientToken` | string | no | length 0..1024; pattern `^\S+$` | A unique, case-sensitive identifier that you provide to ensure idempotency of the request. |

Response (`DeleteInvoiceUnitResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InvoiceUnitArn` | string | length 1..256; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The ARN to identify an invoice unit. This information can't be modified or deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteProcurementPortalPreference`

- This feature API is subject to changing at any time. For more information, see the [Amazon Web Services Service Terms](https://aws.amazon.com/service-terms/) (Betas and Previews).<br>Deletes an existing procurement portal preference. This action cannot be undone. Active e-invoice delivery and PO retrieval configurations will be terminated.
- HTTP: `POST /` with `X-Amz-Target: Invoicing.DeleteProcurementPortalPreference`
- CLI: `aws invoicing delete-procurement-portal-preference`
- boto3: `delete_procurement_portal_preference` (client `invoicing`)
- IAM actions: `invoicing:DeleteProcurementPortalPreference`
- Idempotent

Request (`DeleteProcurementPortalPreferenceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProcurementPortalPreferenceArn` | string | yes | length 1..256; pattern `^arn:aws:invoicing::[0-9]{12}:procurement-portal-preference/[-a-zA-Z0-9]+$` | The Amazon Resource Name (ARN) of the procurement portal preference to delete. |
| `ClientToken` | string | no | length 0..1024; pattern `^\S+$` | A unique, case-sensitive identifier that you provide to ensure idempotency of the request. |

Response (`DeleteProcurementPortalPreferenceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProcurementPortalPreferenceArn` | string | length 1..256; pattern `^arn:aws:invoicing::[0-9]{12}:procurement-portal-preference/[-a-zA-Z0-9]+$` | The Amazon Resource Name (ARN) of the deleted procurement portal preference. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetEinvoiceDocument`

- This feature API is subject to changing at any time. For more information, see the [Amazon Web Services Service Terms](https://aws.amazon.com/service-terms/) (Betas and Previews).<br>Returns one of your e-invoices as a document in a standard e-invoicing format. You can import the document into procurement or accounts payable systems that accept Universal Business Language (UBL) 2.1 or Commerce eXtensible Markup Language (cXML) 1.2. These systems can then process your Amazon Web Services invoices without manual data entry.<br>You can get only the e-invoices that belong to the Amazon Web Services account that makes the request. If the e-invoice doesn't exist or belongs to another account, you receive a `ResourceNotFoundException`. E-invoices for billing periods that start before January 1, 2024 (UTC) aren't supported, and you receive a `ValidationException`.
- HTTP: `POST /` with `X-Amz-Target: Invoicing.GetEinvoiceDocument`
- CLI: `aws invoicing get-einvoice-document`
- boto3: `get_einvoice_document` (client `invoicing`)
- IAM actions: `invoicing:GetEinvoiceDocument`
- Read-only

Request (`GetEinvoiceDocumentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EinvoiceId` | string | yes | length 1..255; pattern `^\S+$` | The ID of the e-invoice to get the document for. |
| `DocumentFormat` | [DocumentFormat](shapes-1.md#documentformat) | yes |  | The standard format to return the e-invoice document in. |

Response (`GetEinvoiceDocumentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EinvoiceId` | string | length 1..255; pattern `^\S+$` | The ID of the e-invoice that the document was generated for. |
| `DocumentFormat` | [DocumentFormat](shapes-1.md#documentformat) |  | The standard format that the document was generated in. |
| `Document` | string | length 1..10485760; sensitive | The e-invoice document, as an XML string in the requested format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetEinvoiceDocument`, lines 1333-1344 of the model file, verbatim): GetEinvoiceDocument in UBL 2.1 format

```json
          {
            "title": "GetEinvoiceDocument in UBL 2.1 format",
            "input": {
              "EinvoiceId": "1111111111",
              "DocumentFormat": "UBL_2_1"
            },
            "output": {
              "EinvoiceId": "1111111111",
              "DocumentFormat": "UBL_2_1",
              "Document": "<?xml version=\"1.0\" encoding=\"UTF-8\"?><Invoice xmlns=\"urn:oasis:names:specification:ubl:schema:xsd:Invoice-2\"><cbc:ID xmlns:cbc=\"urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2\">1111111111</cbc:ID></Invoice>"
            }
          },
```

Example from the model (`smithy.api#examples` of `GetEinvoiceDocument`, lines 1345-1357 of the model file, verbatim): GetEinvoiceDocument for an e-invoice that does not belong to the caller

```json
          {
            "title": "GetEinvoiceDocument for an e-invoice that does not belong to the caller",
            "input": {
              "EinvoiceId": "2222222222",
              "DocumentFormat": "UBL_2_1"
            },
            "error": {
              "shapeId": "com.amazonaws.invoicing#ResourceNotFoundException",
              "content": {
                "message": "The requested e-invoice was not found."
              }
            }
          }
```

### `GetInvoicePDF`

- Returns a URL to download the invoice document and supplemental documents associated with an invoice. The URLs are pre-signed and have expiration time. For special cases like Brazil, where Amazon Web Services generated invoice identifiers and government provided identifiers do not match, use the Amazon Web Services generated invoice identifier when making API requests. To grant IAM permission to use this operation, the caller needs the `invoicing:GetInvoicePDF` policy action.
- HTTP: `POST /` with `X-Amz-Target: Invoicing.GetInvoicePDF`
- CLI: `aws invoicing get-invoice-pdf`
- boto3: `get_invoice_pdf` (client `invoicing`)
- IAM actions: `invoicing:GetInvoicePDF`, `aws-portal:ViewBilling`
- Read-only

Request (`GetInvoicePDFRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvoiceId` | string | yes | length 0..1024; pattern `^.*$` | Your unique invoice ID. |

Response (`GetInvoicePDFResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InvoicePDF` | [InvoicePDF](shapes-1.md#invoicepdf) |  | The invoice document and supplemental documents associated with the invoice. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetInvoicePDF`, lines 1441-1454 of the model file, verbatim): GetInvoicePDF without supplemental documents

```json
          {
            "title": "GetInvoicePDF without supplemental documents",
            "input": {
              "InvoiceId": "abc123"
            },
            "output": {
              "InvoicePDF": {
                "InvoiceId": "abc123",
                "DocumentUrl": "https://abcd123.com?securityTokenForDoc",
                "DocumentUrlExpirationDate": "2025-04-01T01:00:00.000Z",
                "SupplementalDocuments": []
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `GetInvoicePDF`, lines 1455-1475 of the model file, verbatim): GetInvoicePDF with supplemental documents

```json
          {
            "title": "GetInvoicePDF with supplemental documents",
            "input": {
              "InvoiceId": "abc123"
            },
            "output": {
              "InvoicePDF": {
                "InvoiceId": "abc123",
                "DocumentUrl": "https://abcd123.com?securityTokenForDoc",
                "DocumentUrlExpirationDate": "2025-04-01T01:00:00.000Z",
                "SupplementalDocuments": [
                  {
                    "DocumentType": "TAX_E_INVOICE",
                    "DocumentId": "supp-doc-1",
                    "DocumentUrl": "https://abcd123.com?securityTokenForSupplementalDoc",
                    "DocumentUrlExpirationDate": "2025-04-01T01:00:00.000Z"
                  }
                ]
              }
            }
          }
```

### `GetInvoiceUnit`

- This retrieves the invoice unit definition.
- HTTP: `POST /` with `X-Amz-Target: Invoicing.GetInvoiceUnit`
- CLI: `aws invoicing get-invoice-unit`
- boto3: `get_invoice_unit` (client `invoicing`)
- IAM actions: `invoicing:GetInvoiceUnit`
- Read-only

Request (`GetInvoiceUnitRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvoiceUnitArn` | string | yes | length 1..256; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The ARN to identify an invoice unit. This information can't be modified or deleted. |
| `AsOf` | timestamp | no |  | The state of an invoice unit at a specified time. You can see legacy invoice units that are currently deleted if the `AsOf` time is set to before it was deleted. If an `AsOf` is not provided, the default value is the current time. |

Response (`GetInvoiceUnitResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InvoiceUnitArn` | string | length 1..256; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The ARN to identify an invoice unit. This information can't be modified or deleted. |
| `InvoiceReceiver` | string | pattern `^\d{12}$` | The Amazon Web Services account ID chosen to be the receiver of an invoice unit. All invoices generated for that invoice unit will be sent to this account ID. |
| `Name` | string | length 1..50; pattern `^(?! )[\p{L}\p{N}\p{Z}-_]*(?<! )$` | The unique name of the invoice unit that is shown on the generated invoice. |
| `Description` | string | length 0..500; pattern `^[\S\s]*$` | The assigned description for an invoice unit. |
| `TaxInheritanceDisabled` | boolean |  | Whether the invoice unit based tax inheritance is/ should be enabled or disabled. |
| `Rule` | [InvoiceUnitRule](shapes-1.md#invoiceunitrule) |  |  |
| `LastModified` | timestamp |  | The most recent date the invoice unit response was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetInvoiceUnit`, lines 1537-1555 of the model file, verbatim): GetInvoiceUnit as of current time

```json
          {
            "title": "GetInvoiceUnit as of current time",
            "input": {
              "InvoiceUnitArn": "arn:aws:invoicing::000000000000:invoice-unit/12345678"
            },
            "output": {
              "InvoiceReceiver": "111111111111",
              "InvoiceUnitArn": "arn:aws:invoicing::000000000000:invoice-unit/12345678",
              "LastModified": 1733788800,
              "Name": "Example Invoice Unit A",
              "Description": "Description changed on 1733788800",
              "Rule": {
                "LinkedAccounts": [
                  "222222222222"
                ]
              },
              "TaxInheritanceDisabled": false
            }
          },
```

Example from the model (`smithy.api#examples` of `GetInvoiceUnit`, lines 1556-1575 of the model file, verbatim): GetInvoiceUnit as of specified time

```json
          {
            "title": "GetInvoiceUnit as of specified time",
            "input": {
              "InvoiceUnitArn": "arn:aws:invoicing::000000000000:invoice-unit/87654321",
              "AsOf": 1733097600
            },
            "output": {
              "InvoiceReceiver": "333333333333",
              "InvoiceUnitArn": "arn:aws:invoicing::000000000000:invoice-unit/87654321",
              "LastModified": 1733011200,
              "Name": "Example Invoice Unit B",
              "Description": "Description changed on 1733011200",
              "Rule": {
                "LinkedAccounts": [
                  "333333333333"
                ]
              },
              "TaxInheritanceDisabled": false
            }
          }
```

### `GetProcurementPortalPreference`

- This feature API is subject to changing at any time. For more information, see the [Amazon Web Services Service Terms](https://aws.amazon.com/service-terms/) (Betas and Previews).<br>Retrieves the details of a specific procurement portal preference configuration.
- HTTP: `POST /` with `X-Amz-Target: Invoicing.GetProcurementPortalPreference`
- CLI: `aws invoicing get-procurement-portal-preference`
- boto3: `get_procurement_portal_preference` (client `invoicing`)
- IAM actions: `invoicing:GetProcurementPortalPreference`

Request (`GetProcurementPortalPreferenceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProcurementPortalPreferenceArn` | string | yes | length 1..256; pattern `^arn:aws:invoicing::[0-9]{12}:procurement-portal-preference/[-a-zA-Z0-9]+$` | The Amazon Resource Name (ARN) of the procurement portal preference to retrieve. |

Response (`GetProcurementPortalPreferenceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProcurementPortalPreference` | [ProcurementPortalPreference](shapes-1.md#procurementportalpreference) |  | The detailed configuration of the requested procurement portal preference. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListInvoiceSummaries`

- Retrieves your invoice details programmatically, without line item details.
- HTTP: `POST /` with `X-Amz-Target: Invoicing.ListInvoiceSummaries`
- CLI: `aws invoicing list-invoice-summaries`
- boto3: `list_invoice_summaries` (client `invoicing`)
- IAM actions: `invoicing:ListInvoiceSummaries`, `aws-portal:ViewBilling`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `InvoiceSummaries`

Request (`ListInvoiceSummariesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Selector` | [InvoiceSummariesSelector](shapes-1.md#invoicesummariesselector) | yes |  | The option to retrieve details for a specific invoice by providing its unique ID. Alternatively, access information for all invoices linked to the account by providing an account ID. |
| `Filter` | [InvoiceSummariesFilter](shapes-1.md#invoicesummariesfilter) | no |  | Filters you can use to customize your invoice summary. |
| `NextToken` | string | no | length 1..; pattern `^[\S\s]*$` | The token for the next set of results. (You received this token from a previous call.) |
| `MaxResults` | integer | no | range 1..100 | The maximum number of invoice summaries a paginated response can contain. |

Response (`ListInvoiceSummariesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InvoiceSummaries` | list<[InvoiceSummary](shapes-1.md#invoicesummary)> |  | List of key (summary level) invoice details without line item details. |
| `NextToken` | string | length 1..; pattern `^[\S\s]*$` | The token to use to retrieve the next set of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListInvoiceSummaries`, lines 2855-2960 of the model file, verbatim): ListInvoiceSummaries with InvoiceId as selector

```json
          {
            "title": "ListInvoiceSummaries with InvoiceId as selector",
            "input": {
              "Selector": {
                "ResourceType": "INVOICE_ID",
                "Value": "1111111111"
              }
            },
            "output": {
              "InvoiceSummaries": [
                {
                  "AccountId": "111111111111",
                  "InvoiceId": "1111111111",
                  "IssuedDate": "2025-04-01T01:00:00.000Z",
                  "DueDate": "2025-04-01T01:00:00.000Z",
                  "BillSourceAccounts": [
                    "111111111111"
                  ],
                  "BillSourceAccountsTotalCount": 1,
                  "ReceiverRole": "BUYER",
                  "Entity": {
                    "InvoicingEntity": "Amazon Web Services, Inc.",
                    "BillingEntity": "AWS"
                  },
                  "BillingPeriod": {
                    "Month": 1,
                    "Year": 2025
                  },
                  "InvoiceFrequency": "RECURRING",
                  "BillType": "ANNIVERSARY",
                  "InvoiceType": "INVOICE",
                  "CommercialInvoiceId": "2222222222",
                  "OriginalInvoiceId": "1111111111",
                  "PurchaseOrderNumber": "PO-12345",
                  "EinvoiceDeliveryStatus": "DELIVERED",
                  "TaxAuthorityStatus": "ISSUED",
                  "BaseCurrencyAmount": {
                    "AmountBreakdown": {
                      "Discounts": {
                        "TotalAmount": "1.00"
                      },
                      "SubTotalAmount": "1.00",
                      "Taxes": {
                        "TotalAmount": "1.00"
                      }
                    },
                    "TotalAmount": "1.00",
                    "TotalAmountBeforeTax": "1.00",
                    "CurrencyCode": "USD"
                  },
                  "PaymentCurrencyAmount": {
                    "TotalAmount": "1.00",
                    "TotalAmountBeforeTax": "1.00",
                    "CurrencyCode": "USD",
                    "AmountBreakdown": {
                      "Discounts": {
                        "TotalAmount": "1.00"
                      },
                      "SubTotalAmount": "1.00",
                      "Taxes": {
                        "TotalAmount": "1.00",
                        "Breakdown": [
                          {
                            "Amount": "1",
                            "Description": "VAT",
                            "Rate": "1.0"
                          }
                        ]
                      }
                    },
                    "CurrencyExchangeDetails": {
                      "SourceCurrencyCode": "USD",
                      "TargetCurrencyCode": "USD",
                      "Rate": "1.0"
                    }
                  },
                  "TaxCurrencyAmount": {
                    "TotalAmount": "1.00",
                    "TotalAmountBeforeTax": "1.00",
                    "CurrencyCode": "USD",
                    "AmountBreakdown": {
                      "Discounts": {
                        "TotalAmount": "1.00"
                      },
                      "SubTotalAmount": "1.00",
                      "Taxes": {
                        "TotalAmount": "1.00",
                        "Breakdown": [
                          {
                            "Amount": "1",
                            "Description": "VAT",
                            "Rate": "1.0"
                          }
                        ]
                      }
                    },
                    "CurrencyExchangeDetails": {
                      "SourceCurrencyCode": "USD",
                      "TargetCurrencyCode": "USD",
                      "Rate": "1.0"
                    }
                  }
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `ListInvoiceSummaries`, lines 2961-3069 of the model file, verbatim): ListInvoiceSummaries with AccountId as selector and billing period

```json
          {
            "title": "ListInvoiceSummaries with AccountId as selector and billing period",
            "input": {
              "Selector": {
                "ResourceType": "ACCOUNT_ID",
                "Value": "111111111111"
              },
              "Filter": {
                "BillingPeriod": {
                  "Month": 1,
                  "Year": 2025
                }
              }
            },
            "output": {
              "InvoiceSummaries": [
                {
                  "AccountId": "111111111111",
                  "InvoiceId": "1111111111",
                  "IssuedDate": "2025-04-01T01:00:00.000Z",
                  "DueDate": "2025-04-01T01:00:00.000Z",
                  "BillSourceAccounts": [
                    "111111111111"
                  ],
                  "BillSourceAccountsTotalCount": 1,
                  "ReceiverRole": "BUYER",
                  "Entity": {
                    "InvoicingEntity": "Amazon Web Services, Inc.",
                    "BillingEntity": "AWS"
                  },
                  "BillingPeriod": {
                    "Month": 1,
                    "Year": 2025
                  },
                  "InvoiceFrequency": "RECURRING",
                  "BillType": "ANNIVERSARY",
                  "InvoiceType": "INVOICE",
                  "EinvoiceDeliveryStatus": "DELIVERED",
                  "TaxAuthorityStatus": "ISSUED",
                  "BaseCurrencyAmount": {
                    "AmountBreakdown": {
                      "Discounts": {
                        "TotalAmount": "1.00"
                      },
                      "SubTotalAmount": "1.00",
                      "Taxes": {
                        "TotalAmount": "1.00"
                      }
                    },
                    "TotalAmount": "1.00",
                    "TotalAmountBeforeTax": "1.00",
                    "CurrencyCode": "USD"
                  },
                  "PaymentCurrencyAmount": {
                    "TotalAmount": "1.00",
                    "TotalAmountBeforeTax": "1.00",
                    "CurrencyCode": "USD",
                    "AmountBreakdown": {
                      "Discounts": {
                        "TotalAmount": "1.00"
                      },
                      "SubTotalAmount": "1.00",
                      "Taxes": {
                        "TotalAmount": "1.00",
                        "Breakdown": [
                          {
                            "Amount": "1",
                            "Description": "VAT",
                            "Rate": "1.0"
                          }
                        ]
                      }
                    },
                    "CurrencyExchangeDetails": {
                      "SourceCurrencyCode": "USD",
                      "TargetCurrencyCode": "USD",
                      "Rate": "1.0"
                    }
                  },
                  "TaxCurrencyAmount": {
                    "TotalAmount": "1.00",
                    "TotalAmountBeforeTax": "1.00",
                    "CurrencyCode": "USD",
                    "AmountBreakdown": {
                      "Discounts": {
                        "TotalAmount": "1.00"
                      },
                      "SubTotalAmount": "1.00",
                      "Taxes": {
                        "TotalAmount": "1.00",
                        "Breakdown": [
                          {
                            "Amount": "1",
                            "Description": "VAT",
                            "Rate": "1.0"
                          }
                        ]
                      }
                    },
                    "CurrencyExchangeDetails": {
                      "SourceCurrencyCode": "USD",
                      "TargetCurrencyCode": "USD",
                      "Rate": "1.0"
                    }
                  }
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `ListInvoiceSummaries`, lines 3070-3178 of the model file, verbatim): ListInvoiceSummaries with AccountId as selector and time interval

```json
          {
            "title": "ListInvoiceSummaries with AccountId as selector and time interval",
            "input": {
              "Selector": {
                "ResourceType": "ACCOUNT_ID",
                "Value": "111111111111"
              },
              "Filter": {
                "TimeInterval": {
                  "StartDate": 1590997407,
                  "EndDate": 1592639007
                }
              }
            },
            "output": {
              "InvoiceSummaries": [
                {
                  "AccountId": "111111111111",
                  "InvoiceId": "1111111111",
                  "IssuedDate": "2025-04-01T01:00:00.000Z",
                  "DueDate": "2025-04-01T01:00:00.000Z",
                  "BillSourceAccounts": [
                    "111111111111"
                  ],
                  "BillSourceAccountsTotalCount": 1,
                  "ReceiverRole": "BUYER",
                  "Entity": {
                    "InvoicingEntity": "Amazon Web Services, Inc.",
                    "BillingEntity": "AWS"
                  },
                  "BillingPeriod": {
                    "Month": 1,
                    "Year": 2025
                  },
                  "InvoiceFrequency": "RECURRING",
                  "BillType": "ANNIVERSARY",
                  "InvoiceType": "INVOICE",
                  "EinvoiceDeliveryStatus": "DELIVERED",
                  "TaxAuthorityStatus": "ISSUED",
                  "BaseCurrencyAmount": {
                    "AmountBreakdown": {
                      "Discounts": {
                        "TotalAmount": "1.00"
                      },
                      "SubTotalAmount": "1.00",
                      "Taxes": {
                        "TotalAmount": "1.00"
                      }
                    },
                    "TotalAmount": "1.00",
                    "TotalAmountBeforeTax": "1.00",
                    "CurrencyCode": "USD"
                  },
                  "PaymentCurrencyAmount": {
                    "TotalAmount": "1.00",
                    "TotalAmountBeforeTax": "1.00",
                    "CurrencyCode": "USD",
                    "AmountBreakdown": {
                      "Discounts": {
                        "TotalAmount": "1.00"
                      },
                      "SubTotalAmount": "1.00",
                      "Taxes": {
                        "TotalAmount": "1.00",
                        "Breakdown": [
                          {
                            "Amount": "1",
                            "Description": "VAT",
                            "Rate": "1.0"
                          }
                        ]
                      }
                    },
                    "CurrencyExchangeDetails": {
                      "SourceCurrencyCode": "USD",
                      "TargetCurrencyCode": "USD",
                      "Rate": "1.0"
                    }
                  },
                  "TaxCurrencyAmount": {
                    "TotalAmount": "1.00",
                    "TotalAmountBeforeTax": "1.00",
                    "CurrencyCode": "USD",
                    "AmountBreakdown": {
                      "Discounts": {
                        "TotalAmount": "1.00"
                      },
                      "SubTotalAmount": "1.00",
                      "Taxes": {
                        "TotalAmount": "1.00",
                        "Breakdown": [
                          {
                            "Amount": "1",
                            "Description": "VAT",
                            "Rate": "1.0"
                          }
                        ]
                      }
                    },
                    "CurrencyExchangeDetails": {
                      "SourceCurrencyCode": "USD",
                      "TargetCurrencyCode": "USD",
                      "Rate": "1.0"
                    }
                  }
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `ListInvoiceSummaries`, lines 3179-3288 of the model file, verbatim): ListInvoiceSummaries filtered by ReceiverRole

```json
          {
            "title": "ListInvoiceSummaries filtered by ReceiverRole",
            "input": {
              "Selector": {
                "ResourceType": "ACCOUNT_ID",
                "Value": "111111111111"
              },
              "Filter": {
                "TimeInterval": {
                  "StartDate": 1748736000,
                  "EndDate": 1751328000
                },
                "ReceiverRole": "SELLER"
              }
            },
            "output": {
              "InvoiceSummaries": [
                {
                  "AccountId": "111111111111",
                  "InvoiceId": "1111111111",
                  "IssuedDate": "2025-06-15T01:00:00.000Z",
                  "DueDate": "2025-07-15T01:00:00.000Z",
                  "BillSourceAccounts": [
                    "222222222222"
                  ],
                  "BillSourceAccountsTotalCount": 1,
                  "ReceiverRole": "SELLER",
                  "Entity": {
                    "InvoicingEntity": "Amazon Web Services, Inc.",
                    "BillingEntity": "AWS_MARKETPLACE"
                  },
                  "BillingPeriod": {
                    "Month": 6,
                    "Year": 2025
                  },
                  "InvoiceFrequency": "RECURRING",
                  "BillType": "ANNIVERSARY",
                  "InvoiceType": "INVOICE",
                  "EinvoiceDeliveryStatus": "DELIVERED",
                  "TaxAuthorityStatus": "ISSUED",
                  "BaseCurrencyAmount": {
                    "AmountBreakdown": {
                      "Discounts": {
                        "TotalAmount": "1.00"
                      },
                      "SubTotalAmount": "1.00",
                      "Taxes": {
                        "TotalAmount": "1.00"
                      }
                    },
                    "TotalAmount": "1.00",
                    "TotalAmountBeforeTax": "1.00",
                    "CurrencyCode": "USD"
                  },
                  "PaymentCurrencyAmount": {
                    "TotalAmount": "1.00",
                    "TotalAmountBeforeTax": "1.00",
                    "CurrencyCode": "USD",
                    "AmountBreakdown": {
                      "Discounts": {
                        "TotalAmount": "1.00"
                      },
                      "SubTotalAmount": "1.00",
                      "Taxes": {
                        "TotalAmount": "1.00",
                        "Breakdown": [
                          {
                            "Amount": "1",
                            "Description": "VAT",
                            "Rate": "1.0"
                          }
                        ]
                      }
                    },
                    "CurrencyExchangeDetails": {
                      "SourceCurrencyCode": "USD",
                      "TargetCurrencyCode": "USD",
                      "Rate": "1.0"
                    }
                  },
                  "TaxCurrencyAmount": {
                    "TotalAmount": "1.00",
                    "TotalAmountBeforeTax": "1.00",
                    "CurrencyCode": "USD",
                    "AmountBreakdown": {
                      "Discounts": {
                        "TotalAmount": "1.00"
                      },
                      "SubTotalAmount": "1.00",
                      "Taxes": {
                        "TotalAmount": "1.00",
                        "Breakdown": [
                          {
                            "Amount": "1",
                            "Description": "VAT",
                            "Rate": "1.0"
                          }
                        ]
                      }
                    },
                    "CurrencyExchangeDetails": {
                      "SourceCurrencyCode": "USD",
                      "TargetCurrencyCode": "USD",
                      "Rate": "1.0"
                    }
                  }
                }
              ]
            }
          },
```

### `ListInvoiceUnits`

- This fetches a list of all invoice unit definitions for a given account, as of the provided `AsOf` date.
- HTTP: `POST /` with `X-Amz-Target: Invoicing.ListInvoiceUnits`
- CLI: `aws invoicing list-invoice-units`
- boto3: `list_invoice_units` (client `invoicing`)
- IAM actions: `invoicing:ListInvoiceUnits`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `InvoiceUnits`
- Read-only

Request (`ListInvoiceUnitsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filters` | [Filters](shapes-1.md#filters) | no |  | An optional input to the list API. If multiple filters are specified, the returned list will be a configuration that match all of the provided filters. Supported filter types are `InvoiceReceivers`, `Names`, and `Accounts`. |
| `NextToken` | string | no | length 1..; pattern `^[\S\s]*$` | The next token used to indicate where the returned list should start from. |
| `MaxResults` | integer | no | range 1..500; model default `500` | The maximum number of invoice units that can be returned. |
| `AsOf` | timestamp | no |  | The state of an invoice unit at a specified time. You can see legacy invoice units that are currently deleted if the `AsOf` time is set to before it was deleted. If an `AsOf` is not provided, the default value is the current time. |

Response (`ListInvoiceUnitsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InvoiceUnits` | list<[InvoiceUnit](shapes-1.md#invoiceunit)> |  | An invoice unit is a set of mutually exclusive accounts that correspond to your business entity. |
| `NextToken` | string | length 1..; pattern `^[\S\s]*$` | The next token used to indicate where the returned list should start from. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListInvoiceUnits`, lines 3615-3648 of the model file, verbatim): ListInvoiceUnits without filters as of current time

```json
          {
            "title": "ListInvoiceUnits without filters as of current time",
            "input": {},
            "output": {
              "InvoiceUnits": [
                {
                  "InvoiceReceiver": "111111111111",
                  "InvoiceUnitArn": "arn:aws:invoicing::000000000000:invoice-unit/12345678",
                  "LastModified": 1733788800,
                  "Name": "Example Invoice Unit A",
                  "Description": "Description changed on 1733788800",
                  "Rule": {
                    "LinkedAccounts": [
                      "222222222222"
                    ]
                  },
                  "TaxInheritanceDisabled": false
                },
                {
                  "InvoiceReceiver": "333333333333",
                  "InvoiceUnitArn": "arn:aws:invoicing::000000000000:invoice-unit/87654321",
                  "LastModified": 1733788800,
                  "Name": "Example Invoice Unit B",
                  "Description": "Description changed on 1733788800",
                  "Rule": {
                    "LinkedAccounts": [
                      "333333333333"
                    ]
                  },
                  "TaxInheritanceDisabled": true
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `ListInvoiceUnits`, lines 3649-3676 of the model file, verbatim): ListInvoiceUnits with filters as of specified time

```json
          {
            "title": "ListInvoiceUnits with filters as of specified time",
            "input": {
              "AsOf": 1733097600,
              "Filters": {
                "InvoiceReceivers": [
                  "333333333333"
                ]
              }
            },
            "output": {
              "InvoiceUnits": [
                {
                  "InvoiceReceiver": "333333333333",
                  "InvoiceUnitArn": "arn:aws:invoicing::000000000000:invoice-unit/87654321",
                  "LastModified": 1733011200,
                  "Name": "Example Invoice Unit B",
                  "Description": "Description changed on 1733011200",
                  "Rule": {
                    "LinkedAccounts": [
                      "333333333333"
                    ]
                  },
                  "TaxInheritanceDisabled": false
                }
              ]
            }
          },
```

### `ListProcurementPortalPreferences`

- This feature API is subject to changing at any time. For more information, see the [Amazon Web Services Service Terms](https://aws.amazon.com/service-terms/) (Betas and Previews).<br>Retrieves a list of procurement portal preferences associated with the Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: Invoicing.ListProcurementPortalPreferences`
- CLI: `aws invoicing list-procurement-portal-preferences`
- boto3: `list_procurement_portal_preferences` (client `invoicing`)
- IAM actions: `invoicing:ListProcurementPortalPreferences`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `ProcurementPortalPreferences`

Request (`ListProcurementPortalPreferencesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..1024; pattern `^\S+$` | The token for the next set of results. (You received this token from a previous call.) |
| `MaxResults` | integer | no | range 1..100; model default `100` | The maximum number of results to return in a single call. To retrieve the remaining results, make another call with the returned NextToken value. |

Response (`ListProcurementPortalPreferencesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProcurementPortalPreferences` | list<[ProcurementPortalPreferenceSummary](shapes-1.md#procurementportalpreferencesummary)> |  | The list of procurement portal preferences associated with the Amazon Web Services account. |
| `NextToken` | string | length 0..1024; pattern `^\S+$` | The token to use to retrieve the next set of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListProcurementPortalSuppliers`

- Returns the allowlisted suppliers for a specified procurement portal, including supplier identifiers and associated metadata. Use this operation to select a supplier identifier for every portal except Coupa. For faster, more reliable responses, use pagination.
- HTTP: `POST /` with `X-Amz-Target: Invoicing.ListProcurementPortalSuppliers`
- CLI: `aws invoicing list-procurement-portal-suppliers`
- boto3: `list_procurement_portal_suppliers` (client `invoicing`)
- IAM actions: `invoicing:ListProcurementPortalSuppliers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `ProcurementPortalSuppliers`
- Read-only

Request (`ListProcurementPortalSuppliersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PortalIdentifier` | string | yes | length 1.. | The unique identifier of the procurement portal for which to list suppliers. Use the `PortalIdentifier` value returned by `ListProcurementPortals`. |
| `NextToken` | string | no | length 0..1024; pattern `^\S+$` | The token for the next set of results. You received this token from a previous call. |
| `MaxResults` | integer | no | range 1..100; model default `100` | The maximum number of results to return in a single call. To retrieve the remaining results, make another call with the returned NextToken value. Default is 100. |

Response (`ListProcurementPortalSuppliersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProcurementPortalSuppliers` | list<[ProcurementPortalSupplier](shapes-1.md#procurementportalsupplier)> |  | The list of suppliers configured for the specified procurement portal. |
| `NextToken` | string | length 0..1024; pattern `^\S+$` | The token to use to retrieve the next set of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListProcurementPortalSuppliers`, lines 4009-4034 of the model file, verbatim): ListProcurementPortalSuppliers

```json
          {
            "title": "ListProcurementPortalSuppliers",
            "input": {
              "PortalIdentifier": "KXMJQWBRNP"
            },
            "output": {
              "ProcurementPortalSuppliers": [
                {
                  "SupplierIdentifier": "AN01010639538",
                  "SellerOfRecord": "AWS_INC",
                  "Environment": "PROD"
                },
                {
                  "SupplierIdentifier": "AN01401912735",
                  "SellerOfRecord": "AWS_EUROPE",
                  "CountryCode": "DE",
                  "Environment": "PROD"
                },
                {
                  "SupplierIdentifier": "AN01010639538-T",
                  "SellerOfRecord": "AWS_INC",
                  "Environment": "TEST"
                }
              ]
            }
          }
```

### `ListProcurementPortals`

- Returns the Amazon Web Services-supported procurement portals for e-invoice delivery and purchase order retrieval. Each entry includes the portal identifier, name, and default feature configurations, which define the supported document and attachment types. For faster, more reliable responses, use pagination.
- HTTP: `POST /` with `X-Amz-Target: Invoicing.ListProcurementPortals`
- CLI: `aws invoicing list-procurement-portals`
- boto3: `list_procurement_portals` (client `invoicing`)
- IAM actions: `invoicing:ListProcurementPortals`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `ProcurementPortals`
- Read-only

Request (`ListProcurementPortalsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..1024; pattern `^\S+$` | The token for the next set of results. You received this token from a previous call. |
| `MaxResults` | integer | no | range 1..100; model default `100` | The maximum number of results to return in a single call. To retrieve the remaining results, make another call with the returned NextToken value. Default is 100. |

Response (`ListProcurementPortalsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProcurementPortals` | list<[ProcurementPortal](shapes-1.md#procurementportal)> |  | The list of procurement portals available for configuration. |
| `NextToken` | string | length 0..1024; pattern `^\S+$` | The token to use to retrieve the next set of results, or null if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListProcurementPortals`, lines 4119-4166 of the model file, verbatim): ListProcurementPortals

```json
          {
            "title": "ListProcurementPortals",
            "input": {},
            "output": {
              "ProcurementPortals": [
                {
                  "PortalIdentifier": "KXMJQWBRNP",
                  "PortalName": "SAP_BUSINESS_NETWORK",
                  "PortalDisplayName": "SAP Business Network",
                  "DefaultFeatureConfigurations": {
                    "InvoiceConfiguration": {
                      "DocumentTypes": [
                        "AWS_CLOUD_INVOICE",
                        "AWS_CLOUD_CREDIT_MEMO",
                        "AWS_MARKETPLACE_INVOICE",
                        "AWS_MARKETPLACE_CREDIT_MEMO",
                        "AWS_REQUEST_FOR_PAYMENT"
                      ],
                      "AttachmentTypes": [
                        "INVOICE_PDF",
                        "RFP_PDF"
                      ]
                    }
                  }
                },
                {
                  "PortalIdentifier": "THZVCGFLDY",
                  "PortalName": "COUPA",
                  "PortalDisplayName": "Coupa",
                  "DefaultFeatureConfigurations": {
                    "InvoiceConfiguration": {
                      "DocumentTypes": [
                        "AWS_CLOUD_INVOICE",
                        "AWS_CLOUD_CREDIT_MEMO",
                        "AWS_MARKETPLACE_INVOICE",
                        "AWS_MARKETPLACE_CREDIT_MEMO",
                        "AWS_REQUEST_FOR_PAYMENT"
                      ],
                      "AttachmentTypes": [
                        "INVOICE_PDF",
                        "RFP_PDF"
                      ]
                    }
                  }
                }
              ]
            }
          }
```

### `ListTagsForResource`

- Lists the tags for a resource.
- HTTP: `POST /` with `X-Amz-Target: Invoicing.ListTagsForResource`
- CLI: `aws invoicing list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `invoicing`)
- IAM actions: `invoicing:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:(invoicing)::[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The Amazon Resource Name (ARN) of tags to list. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | length 0..200 | Adds a tag to a resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListTagsForResource`, lines 4247-4260 of the model file, verbatim): ListTagsForResource

```json
          {
            "title": "ListTagsForResource",
            "input": {
              "ResourceArn": "arn:aws:invoicing::000000000000:invoice-unit/12345678"
            },
            "output": {
              "ResourceTags": [
                {
                  "Key": "TagKey",
                  "Value": "TagValue"
                }
              ]
            }
          }
```

### `PutProcurementPortalPreference`

- This feature API is subject to changing at any time. For more information, see the [Amazon Web Services Service Terms](https://aws.amazon.com/service-terms/) (Betas and Previews).<br>Updates an existing procurement portal preference configuration. This operation can modify settings for e-invoice delivery and purchase order retrieval.
- HTTP: `POST /` with `X-Amz-Target: Invoicing.PutProcurementPortalPreference`
- CLI: `aws invoicing put-procurement-portal-preference`
- boto3: `put_procurement_portal_preference` (client `invoicing`)
- IAM actions: `invoicing:PutProcurementPortalPreference`
- Idempotent

Request (`PutProcurementPortalPreferenceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProcurementPortalPreferenceArn` | string | yes | length 1..256; pattern `^arn:aws:invoicing::[0-9]{12}:procurement-portal-preference/[-a-zA-Z0-9]+$` | The Amazon Resource Name (ARN) of the procurement portal preference to update. |
| `Selector` | [ProcurementPortalPreferenceSelector](shapes-1.md#procurementportalpreferenceselector) | no |  |  |
| `ProcurementPortalSharedSecret` | string | no | length 0..1024; pattern `^\S+$`; sensitive | The updated shared secret or authentication credential for the procurement portal. This value must be encrypted at rest. Not supported for a `CUSTOM` preference. |
| `ProcurementPortalInstanceEndpoint` | string | no | length 0..1024; pattern `^\S+$` | The updated endpoint URL where e-invoices will be delivered to the procurement portal. Must be a valid HTTPS URL. Not supported for a `CUSTOM` preference. |
| `TestEnvPreference` | [TestEnvPreferenceInput](shapes-1.md#testenvpreferenceinput) | no |  | Updated configuration settings for the test environment of the procurement portal. Not supported for a `CUSTOM` preference. |
| `EinvoiceDeliveryEnabled` | boolean | yes |  | Updated flag indicating whether e-invoice delivery is enabled for this procurement portal preference. |
| `EinvoiceDeliveryPreference` | [EinvoiceDeliveryPreference](shapes-1.md#einvoicedeliverypreference) | no |  | Updated e-invoice delivery configuration including document types, attachment types, and customization settings for the portal. |
| `PurchaseOrderRetrievalEnabled` | boolean | yes |  | Updated flag indicating whether purchase order retrieval is enabled for this procurement portal preference. Must be `false` for a `CUSTOM` preference. |
| `MarketplacePunchOutEnabled` | boolean | no |  | Specifies whether Amazon Web Services Marketplace PunchOut is enabled for this connection. The default value is false. |
| `MarketplacePunchOutPreference` | [MarketplacePunchOutPreference](shapes-1.md#marketplacepunchoutpreference) | no |  | The configuration for Amazon Web Services Marketplace PunchOut. This member is required for Coupa when `MarketplacePunchOutEnabled` is `true`. |
| `Contacts` | list<[Contact](shapes-1.md#contact)> | no | length 0..1 | Updated list of contact information for portal administrators and technical contacts. Specify exactly one contact when `EinvoiceDeliveryEnabled` or `PurchaseOrderRetrievalEnabled` is `true`, for every procurement portal except `CUSTOM`. For a `CUSTOM` preference, omit this member. |
| `ClientToken` | string | no | length 0..1024; pattern `^\S+$` | A unique, case-sensitive identifier that you provide to ensure idempotency of the request. |

Response (`PutProcurementPortalPreferenceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProcurementPortalPreferenceArn` | string | length 1..256; pattern `^arn:aws:invoicing::[0-9]{12}:procurement-portal-preference/[-a-zA-Z0-9]+$` | The Amazon Resource Name (ARN) of the updated procurement portal preference. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `SendProcurementPortalValidation`

- This feature API is subject to changing at any time. For more information, see the [Amazon Web Services Service Terms](https://aws.amazon.com/service-terms/) (Betas and Previews).<br>Sends a validation request for a procurement portal preference. This operation initiates the validation process by issuing a validation code that confirms ownership and connectivity of the configured procurement portal endpoint. Use `VerifyProcurementPortalValidation` to submit the received code and complete validation.
- HTTP: `POST /` with `X-Amz-Target: Invoicing.SendProcurementPortalValidation`
- CLI: `aws invoicing send-procurement-portal-validation`
- boto3: `send_procurement_portal_validation` (client `invoicing`)
- IAM actions: `invoicing:SendProcurementPortalValidation`
- Idempotent

Request (`SendProcurementPortalValidationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProcurementPortalPreferenceArn` | string | yes | length 1..256; pattern `^arn:aws:invoicing::[0-9]{12}:procurement-portal-preference/[-a-zA-Z0-9]+$` | The Amazon Resource Name (ARN) of the procurement portal preference to validate. |
| `ClientToken` | string | no | length 0..1024; pattern `^\S+$` | A unique, case-sensitive identifier that you provide to ensure idempotency of the request. |

Response (`SendProcurementPortalValidationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProcurementPortalPreferenceArn` | string | length 1..256; pattern `^arn:aws:invoicing::[0-9]{12}:procurement-portal-preference/[-a-zA-Z0-9]+$` | The Amazon Resource Name (ARN) of the procurement portal preference for which the validation request was sent. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `SendProcurementPortalValidation`, lines 5352-5360 of the model file, verbatim): SendProcurementPortalValidation call

```json
          {
            "title": "SendProcurementPortalValidation call",
            "input": {
              "ProcurementPortalPreferenceArn": "arn:aws:invoicing::111111111111:procurement-portal-preference/f71dd02e-f855-4b13-b793-0fd25c0b3ecd"
            },
            "output": {
              "ProcurementPortalPreferenceArn": "arn:aws:invoicing::111111111111:procurement-portal-preference/f71dd02e-f855-4b13-b793-0fd25c0b3ecd"
            }
          }
```

### `TagResource`

- Adds a tag to a resource.
- HTTP: `POST /` with `X-Amz-Target: Invoicing.TagResource`
- CLI: `aws invoicing tag-resource`
- boto3: `tag_resource` (client `invoicing`)
- IAM actions: `invoicing:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:(invoicing)::[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The Amazon Resource Name (ARN) of the tags. |
| `ResourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | yes | length 0..200 | Adds a tag to a resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `TagResource`, lines 5560-5572 of the model file, verbatim): TagResource

```json
          {
            "title": "TagResource",
            "input": {
              "ResourceArn": "arn:aws:invoicing::000000000000:invoice-unit/12345678",
              "ResourceTags": [
                {
                  "Key": "TagKey",
                  "Value": "TagValue"
                }
              ]
            },
            "output": {}
          }
```

### `UntagResource`

- Removes a tag from a resource.
- HTTP: `POST /` with `X-Amz-Target: Invoicing.UntagResource`
- CLI: `aws invoicing untag-resource`
- boto3: `untag_resource` (client `invoicing`)
- IAM actions: `invoicing:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:(invoicing)::[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The Amazon Resource Name (ARN) to untag. |
| `ResourceTagKeys` | list<string> | yes | length 0..200 | Keys for the tags to be removed. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UntagResource`, lines 5849-5858 of the model file, verbatim): UntagResource

```json
          {
            "title": "UntagResource",
            "input": {
              "ResourceArn": "arn:aws:invoicing::000000000000:invoice-unit/12345678",
              "ResourceTagKeys": [
                "TagKey"
              ]
            },
            "output": {}
          }
```

### `UpdateInvoiceUnit`

- You can update the invoice unit configuration at any time, and Amazon Web Services will use the latest configuration at the end of the month.
- HTTP: `POST /` with `X-Amz-Target: Invoicing.UpdateInvoiceUnit`
- CLI: `aws invoicing update-invoice-unit`
- boto3: `update_invoice_unit` (client `invoicing`)
- IAM actions: `invoicing:UpdateInvoiceUnit`
- Idempotent

Request (`UpdateInvoiceUnitRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvoiceUnitArn` | string | yes | length 1..256; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The ARN to identify an invoice unit. This information can't be modified or deleted. |
| `Description` | string | no | length 0..500; pattern `^[\S\s]*$` | The assigned description for an invoice unit. This information can't be modified or deleted. |
| `TaxInheritanceDisabled` | boolean | no |  | Whether the invoice unit based tax inheritance is/ should be enabled or disabled. |
| `Rule` | [InvoiceUnitRule](shapes-1.md#invoiceunitrule) | no |  | The `InvoiceUnitRule` object used to update invoice units. |
| `ClientToken` | string | no | length 0..1024; pattern `^\S+$` | A unique, case-sensitive identifier that you provide to ensure idempotency of the request. |

Response (`UpdateInvoiceUnitResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InvoiceUnitArn` | string | length 1..256; pattern `^arn:aws[-a-z0-9]*:[a-z0-9]+:[-a-z0-9]*:[0-9]{12}:[-a-zA-Z0-9/:_]+$` | The ARN to identify an invoice unit. This information can't be modified or deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateProcurementPortalPreferenceStatus`

- This feature API is subject to changing at any time. For more information, see the [Amazon Web Services Service Terms](https://aws.amazon.com/service-terms/) (Betas and Previews).<br>Updates the status of a procurement portal preference, including the activation state of e-invoice delivery and purchase order retrieval features.
- HTTP: `POST /` with `X-Amz-Target: Invoicing.UpdateProcurementPortalPreferenceStatus`
- CLI: `aws invoicing update-procurement-portal-preference-status`
- boto3: `update_procurement_portal_preference_status` (client `invoicing`)
- IAM actions: `invoicing:UpdateProcurementPortalPreferenceStatus`
- Idempotent

Request (`UpdateProcurementPortalPreferenceStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProcurementPortalPreferenceArn` | string | yes | length 1..256; pattern `^arn:aws:invoicing::[0-9]{12}:procurement-portal-preference/[-a-zA-Z0-9]+$` | The Amazon Resource Name (ARN) of the procurement portal preference to update. |
| `EinvoiceDeliveryPreferenceStatus` | [ProcurementPortalPreferenceStatus](shapes-1.md#procurementportalpreferencestatus) | no |  | The updated status of the e-invoice delivery preference. |
| `EinvoiceDeliveryPreferenceStatusReason` | string | no | length 0..1024; pattern `^[\s\S]*$` | The reason for the e-invoice delivery preference status update, providing context for the change. |
| `PurchaseOrderRetrievalPreferenceStatus` | [ProcurementPortalPreferenceStatus](shapes-1.md#procurementportalpreferencestatus) | no |  | The updated status of the purchase order retrieval preference. |
| `PurchaseOrderRetrievalPreferenceStatusReason` | string | no | length 0..1024; pattern `^[\s\S]*$` | The reason for the purchase order retrieval preference status update, providing context for the change. |
| `ClientToken` | string | no | length 0..1024; pattern `^\S+$` | A unique, case-sensitive identifier that you provide to ensure idempotency of the request. |

Response (`UpdateProcurementPortalPreferenceStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProcurementPortalPreferenceArn` | string | length 1..256; pattern `^arn:aws:invoicing::[0-9]{12}:procurement-portal-preference/[-a-zA-Z0-9]+$` | The Amazon Resource Name (ARN) of the procurement portal preference with updated status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `VerifyProcurementPortalValidation`

- This feature API is subject to changing at any time. For more information, see the [Amazon Web Services Service Terms](https://aws.amazon.com/service-terms/) (Betas and Previews).<br>Submits a validation code to complete the validation of a procurement portal preference. Use this operation after calling `SendProcurementPortalValidation` to confirm ownership and connectivity of the configured procurement portal endpoint.
- HTTP: `POST /` with `X-Amz-Target: Invoicing.VerifyProcurementPortalValidation`
- CLI: `aws invoicing verify-procurement-portal-validation`
- boto3: `verify_procurement_portal_validation` (client `invoicing`)
- IAM actions: `invoicing:VerifyProcurementPortalValidation`
- Idempotent

Request (`VerifyProcurementPortalValidationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProcurementPortalPreferenceArn` | string | yes | length 1..256; pattern `^arn:aws:invoicing::[0-9]{12}:procurement-portal-preference/[-a-zA-Z0-9]+$` | The Amazon Resource Name (ARN) of the procurement portal preference to validate. |
| `Code` | string | yes | length 0..1024; pattern `^\S+$` | The validation code received from the procurement portal in response to a previous `SendProcurementPortalValidation` request. |
| `ClientToken` | string | no | length 0..1024; pattern `^\S+$` | A unique, case-sensitive identifier that you provide to ensure idempotency of the request. |

Response (`VerifyProcurementPortalValidationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ProcurementPortalPreferenceArn` | string | length 1..256; pattern `^arn:aws:invoicing::[0-9]{12}:procurement-portal-preference/[-a-zA-Z0-9]+$` | The Amazon Resource Name (ARN) of the procurement portal preference for which validation was completed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `VerifyProcurementPortalValidation`, lines 6300-6309 of the model file, verbatim): VerifyProcurementPortalValidation call

```json
          {
            "title": "VerifyProcurementPortalValidation call",
            "input": {
              "ProcurementPortalPreferenceArn": "arn:aws:invoicing::111111111111:procurement-portal-preference/f71dd02e-f855-4b13-b793-0fd25c0b3ecd",
              "Code": "validation-code-123"
            },
            "output": {
              "ProcurementPortalPreferenceArn": "arn:aws:invoicing::111111111111:procurement-portal-preference/f71dd02e-f855-4b13-b793-0fd25c0b3ecd"
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/invoicing/service/2024-12-01/invoicing-2024-12-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_invoicing.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/invoicing/2024-12-01/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 15 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/invoicing/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
