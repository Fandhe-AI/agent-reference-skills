---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/taxsettings/service/2018-05-10/taxsettings-2018-05-10.json
---

# Tax Settings operations (taxsettings)

## Signature / Usage

Operations of `taxsettings` (sdkId `TaxSettings`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `BatchDeleteTaxRegistration`, built from the `smithy.api#http` trait; no values or body.

```http
POST /BatchDeleteTaxRegistration HTTP/1.1
```

## Options / Props

### `BatchDeleteTaxRegistration`

- Deletes tax registration for multiple accounts in batch. This can be used to delete tax registrations for up to five accounts in one batch.<br>Note:<br>This API operation can't be used to delete your tax registration in Brazil. Use the [Payment preferences](https://console.aws.amazon.com/billing/home#/paymentpreferences/paymentmethods) page in the Billing and Cost Management console instead.
- HTTP: `POST /BatchDeleteTaxRegistration` (success 200)
- CLI: `aws taxsettings batch-delete-tax-registration`
- boto3: `batch_delete_tax_registration` (client `taxsettings`)
- IAM actions: `tax:BatchDeleteTaxRegistration`

Request (`BatchDeleteTaxRegistrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountIds` | list<string> | body | yes | length 1..5 | List of unique account identifiers. |

Response (`BatchDeleteTaxRegistrationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `errors` | list<[BatchDeleteTaxRegistrationError](shapes-1.md#batchdeletetaxregistrationerror)> | body |  | The list of errors for the accounts the TRN information could not be deleted for. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `BatchGetTaxExemptions`

- Get the active tax exemptions for a given list of accounts. The IAM action is `tax:GetExemptions`.
- HTTP: `POST /BatchGetTaxExemptions` (success 200)
- CLI: `aws taxsettings batch-get-tax-exemptions`
- boto3: `batch_get_tax_exemptions` (client `taxsettings`)
- IAM actions: `tax:GetExemptions`
- Read-only

Request (`BatchGetTaxExemptionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountIds` | list<string> | body | yes | length 1..5 | List of unique account identifiers. |

Response (`BatchGetTaxExemptionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `taxExemptionDetailsMap` | map<string, [TaxExemptionDetails](shapes-1.md#taxexemptiondetails)> | body |  | The tax exemption details map of accountId and tax exemption details. |
| `failedAccounts` | list<string> | body |  | The list of accounts that failed to get tax exemptions. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `BatchPutTaxRegistration`

- Adds or updates tax registration for multiple accounts in batch. This can be used to add or update tax registrations for up to five accounts in one batch. You can't set a TRN if there's a pending TRN. You'll need to delete the pending TRN first.<br>To call this API operation for specific countries, see the following country-specific requirements.<br>Argentina<br>- `RegistrationType` valid values are `CUIT` (Clave Única de Identificación Tributaria) and `CDI` (Clave de Identificación).<br>Bangladesh<br>- You must specify the tax registration certificate document in the `taxRegistrationDocuments` field of the `VerificationDetails` object.<br>Brazil<br>- You must complete the tax registration process in the [Payment preferences](https://console.aws.amazon.com/billing/home#/paymentpreferences/paymentmethods) page in the Billing and Cost Management console. After your TRN and billing address are verified, you can call this API operation.<br>- For Amazon Web Services accounts created through Organizations, you can call this API operation when you don't have a billing address.<br>Colombia<br>- You can provide a Registro Único Tributario (RUT) document in the verificationDetails field.<br>- If you provide the RUT document, you do not need to provide address and legal name. These will be populated based on your document.<br>Georgia<br>- The valid `personType` values are `Physical Person` and `Business`.<br>Indonesia<br>- `PutTaxRegistration`: The use of this operation to submit tax information is subject to the [Amazon Web Services service terms](http://aws.amazon.com/service-terms/). By submitting, you’re providing consent for Amazon Web Services to validate NIK, NPWP, and NITKU data, provided by you with the Directorate General of Taxes of Indonesia in accordance with the Minister of Finance Regulation (PMK) Number 112/PMK.03/2022.<br>- `BatchPutTaxRegistration`: The use of this operation to submit tax information is subject to the [Amazon Web Services service terms](http://aws.amazon.com/service-terms/). By submitting, you’re providing consent for Amazon Web Services to validate NIK, NPWP, and NITKU data, provided by you with the Directorate General of Taxes of Indonesia in accordance with the Minister of Finance Regulation (PMK) Number 112/PMK.03/2022, through our third-party partner PT Achilles Advanced Management (OnlinePajak).<br>- You must specify the `taxRegistrationNumberType` in the `indonesiaAdditionalInfo` field of the `additionalTaxInformation` object.<br>- If you specify `decisionNumber`, you must specify the `ppnExceptionDesignationCode` in the `indonesiaAdditionalInfo` field of the `additionalTaxInformation` object. If the `taxRegistrationNumberType` is set to NPWP or NITKU, valid values for `ppnExceptionDesignationCode` are either `01`, `02`, `03`, `07`, or `08`.<br>For other `taxRegistrationNumberType` values, `ppnExceptionDesignationCode` must be either `01`, `07`, or `08`.<br>- If `ppnExceptionDesignationCode` is `07` or `08`, you must specify the `decisionNumber` in the `indonesiaAdditionalInfo` field of the `additionalTaxInformation` object.<br>Kenya<br>- You must specify the `personType` in the `kenyaAdditionalInfo` field of the `additionalTaxInformation` object.<br>- If the `personType` is `Physical Person`, you must specify the tax registration certificate document in the `taxRegistrationDocuments` field of the `VerificationDetails` object.<br>Malaysia<br>- The sector valid values are `Business` and `Individual`.<br>- `RegistrationType` valid values are `NRIC` for individual, and TIN and sales and service tax (SST) for Business.<br>- For individual, you can specify the `taxInformationNumber` in `MalaysiaAdditionalInfo` with NRIC type, and a valid `MyKad` or NRIC number.<br>- For business, you must specify a `businessRegistrationNumber` in `MalaysiaAdditionalInfo` with a TIN type and tax identification number.<br>- For business resellers, you must specify a `businessRegistrationNumber` and `taxInformationNumber` in `MalaysiaAdditionalInfo` with a sales and service tax (SST) type and a valid SST number.<br>- For business resellers with service codes, you must specify `businessRegistrationNumber`, `taxInformationNumber`, and distinct `serviceTaxCodes` in `MalaysiaAdditionalInfo` with a SST type and valid sales and service tax (SST) number. By using this API operation, Amazon Web Services registers your self-declaration that you’re an authorized business reseller registered with the Royal Malaysia Customs Department (RMCD), and have a valid SST number.<br>- Amazon Web Services reserves the right to seek additional information and/or take other actions to support your self-declaration as appropriate.<br>- Amazon Web Services is currently registered under the following service tax codes. You must include at least one of the service tax codes in the service tax code strings to declare yourself as an authorized registered business reseller.<br>Taxable service and service tax codes:<br>Consultancy - 9907061674<br>Training or coaching service - 9907071685<br>IT service - 9907101676<br>Digital services and electronic medium - 9907121690<br>Mexico<br>- You must provide a Constancia de Situación fiscal (CSF) document in the verificationDetails field.<br>- You do not need to provide address and legal name. These will be populated based on your tax registration number.<br>Nepal<br>- The sector valid values are `Business` and `Individual`.<br>New Zealand<br>- You can optionally specify the `sector`. Valid values are `Government` and `Business`. Non-government customers use `Business`.<br>- If your `sector` is `Government`, you can optionally specify the `peppolId` in the `newZealandAdditionalInfo` field of the `additionalTaxInformation` object.<br>Norway<br>- You can optionally specify the `taxRegistrationNumberType` in the `norwayAdditionalInfo` field of the `additionalTaxInformation` object. Valid values are `TaxRegistrationNumber` and `LocalRegistrationNumber`. Use `LocalRegistrationNumber` to register a Norwegian Organisation Number for a business that isn't VAT registered. In that case, the `registrationId` must be the 9-digit Organisation Number.<br>- You can optionally specify the `peppolId` in the `norwayAdditionalInfo` field of the `additionalTaxInformation` object.<br>Saudi Arabia<br>- For `address`, you must specify `addressLine3`.<br>South Korea<br>- You must specify the `certifiedEmailId` and `legalName` in the `TaxRegistrationEntry` object. Use Korean characters for `legalName`.<br>- You must specify the `businessRepresentativeName`, `itemOfBusiness`, and `lineOfBusiness` in the `southKoreaAdditionalInfo` field of the `additionalTaxInformation` object. Use Korean characters for these fields.<br>- You must specify the tax registration certificate document in the `taxRegistrationDocuments` field of the `VerificationDetails` object.<br>- For the `address` object, use Korean characters for `addressLine1`, `addressLine2` `city`, `postalCode`, and `stateOrRegion`.<br>Spain<br>- You must specify the `registrationType` in the `spainAdditionalInfo` field of the `additionalTaxInformation` object.<br>- If the `registrationType` is `Local`, you must specify the tax registration certificate document in the `taxRegistrationDocuments` field of the `VerificationDetails` object.<br>Turkey<br>- You must specify the `sector` in the `taxRegistrationEntry` object.<br>- If your `sector` is `Business`, `Individual`, or `Government`:<br>- Specify the `taxOffice`. If your `sector` is `Individual`, don't enter this value.<br>- (Optional) Specify the `kepEmailId`. If your `sector` is `Individual`, don't enter this value.<br>- Note: In the Tax Settings page of the Billing console, `Government` appears as Public institutions<br>- If your `sector` is `Business` and you're subject to KDV tax, you must specify your industry in the `industries` field.<br>- For `address`, you must specify `districtOrCounty`.<br>Ukraine<br>- The sector valid values are `Business` and `Individual`.<br>United Arab Emirates<br>- You must specify the `taxRegistrationNumberType` in the `unitedArabEmiratesAdditionalInfo` field of the `additionalTaxInformation` object. Valid values are `VATTaxRegistrationNumber` and `LocalTaxRegistrationNumber` (Corporate Tax).<br>- You can optionally specify the `peppolId`, `tradeLicenseNumber`, and `emiratesId` in the `unitedArabEmiratesAdditionalInfo` field.<br>Uruguay<br>- `RegistrationType` valid values are `RUT` (Registro Único Tributario), `NIE` (Numero de Identificacion del Extranjero), and `CI` (Cedula Identidad).<br>Vietnam<br>- You must specify the `vatCreditMethod` in the `vietnamAdditionalInfo` field of the `additionalTaxInformation` object.<br>- If `vatCreditMethod` is `true`, the sector must be `Business`, and you must specify the `enterpriseIdentificationNumber`, `electronicTransactionCodeNumber`, `paymentVoucherNumber`, and `paymentVoucherNumberDate`.<br>- If `vatCreditMethod` is `false`, the sector must be `Individual`, and you must not specify those four fields. The tax registration number can also be 12 digits.<br>Philippines<br>- You can optionally specify the `isVatRegistered` in the `philippinesAdditionalInfo` field of the `additionalTaxInformation` object to indicate your VAT registration status with the Bureau of Internal Revenue (BIR).<br>Belgium<br>- You can optionally specify the `peppolId` in the `belgiumAdditionalInfo` field of the `additionalTaxInformation` object.<br>Chile<br>- You can optionally specify the `documentType` and `businessActivity` in the `chileAdditionalInfo` field of the `additionalTaxInformation` object.<br>France<br>- You must specify the `sirenNumber` in the `franceAdditionalInfo` field of the `additionalTaxInformation` object.<br>- You can optionally specify the `eInvoiceRoutingCode` in the `franceAdditionalInfo` field of the `additionalTaxInformation` object.<br>Monaco<br>- You must specify the `businessNumber` in the `monacoAdditionalInfo` field of the `additionalTaxInformation` object.<br>Germany<br>- You must provide at least one of the following: a Tax Registration Number (TRN) (`registrationId`), the `economicIdentificationNumber`, or the `steuernummer`.<br>- You can optionally specify the `economicIdentificationNumber` (Wirtschafts-Identifikationsnummer, or W-IdNr) and the `steuernummer` (tax number issued by the local tax office) in the `germanyAdditionalInfo` field of the `additionalTaxInformation` object.<br>Poland<br>- You can optionally specify the `taxRegistrationNumberType` in the `polandAdditionalInfo` field of the `additionalTaxInformation` object. Valid values are `EUTaxRegistrationNumber`, `LocalTaxRegistrationNumber`, or `LocalRegistrationNumber`.
- HTTP: `POST /BatchPutTaxRegistration` (success 200)
- CLI: `aws taxsettings batch-put-tax-registration`
- boto3: `batch_put_tax_registration` (client `taxsettings`)
- IAM actions: `tax:BatchPutTaxRegistration`

Request (`BatchPutTaxRegistrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountIds` | list<string> | body | yes | length 1..550 | List of unique account identifiers. |
| `taxRegistrationEntry` | [TaxRegistrationEntry](shapes-1.md#taxregistrationentry) | body | yes | sensitive | Your TRN information that will be stored to the accounts mentioned in `putEntries`. |

Response (`BatchPutTaxRegistrationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [TaxRegistrationStatus](shapes-1.md#taxregistrationstatus) | body |  | The status of your TRN stored in the system after processing. Based on the validation occurring on the TRN, the status can be `Verified`, `Pending` or `Rejected`. |
| `errors` | list<[BatchPutTaxRegistrationError](shapes-1.md#batchputtaxregistrationerror)> | body |  | List of errors for the accounts the TRN information could not be added or updated to. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteSupplementalTaxRegistration`

- Deletes a supplemental tax registration for a single account.
- HTTP: `POST /DeleteSupplementalTaxRegistration` (success 200)
- CLI: `aws taxsettings delete-supplemental-tax-registration`
- boto3: `delete_supplemental_tax_registration` (client `taxsettings`)
- IAM actions: `tax:DeleteSupplementalTaxRegistration`

Request (`DeleteSupplementalTaxRegistrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `authorityId` | string | body | yes | length 1..200; pattern `^[\s\S]*$` | The unique authority Id for the supplemental TRN information that needs to be deleted. |

Response (`DeleteSupplementalTaxRegistrationResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteTaxRegistration`

- Deletes tax registration for a single account.<br>Note:<br>This API operation can't be used to delete your tax registration in Brazil. Use the [Payment preferences](https://console.aws.amazon.com/billing/home#/paymentpreferences/paymentmethods) page in the Billing and Cost Management console instead.
- HTTP: `POST /DeleteTaxRegistration` (success 200)
- CLI: `aws taxsettings delete-tax-registration`
- boto3: `delete_tax_registration` (client `taxsettings`)
- IAM actions: `tax:DeleteTaxRegistration`

Request (`DeleteTaxRegistrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | body | no | length 12..12; pattern `^\d+$` | Unique account identifier for the TRN information that needs to be deleted. If this isn't passed, the account ID corresponding to the credentials of the API caller will be used for this parameter. |

Response (`DeleteTaxRegistrationResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetTaxExemptionTypes`

- Get supported tax exemption types. The IAM action is `tax:GetExemptions`.
- HTTP: `POST /GetTaxExemptionTypes` (success 200)
- CLI: `aws taxsettings get-tax-exemption-types`
- boto3: `get_tax_exemption_types` (client `taxsettings`)
- IAM actions: `tax:GetExemptions`
- Read-only

Request (`GetTaxExemptionTypesRequest`):

(no members)

Response (`GetTaxExemptionTypesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `taxExemptionTypes` | list<[TaxExemptionType](shapes-1.md#taxexemptiontype)> | body |  | The supported types of tax exemptions. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetTaxInheritance`

- The get account tax inheritance status.
- HTTP: `POST /GetTaxInheritance` (success 200)
- CLI: `aws taxsettings get-tax-inheritance`
- boto3: `get_tax_inheritance` (client `taxsettings`)
- IAM actions: `tax:GetTaxInheritance`
- Read-only

Request (`GetTaxInheritanceRequest`):

(no members)

Response (`GetTaxInheritanceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `heritageStatus` | [HeritageStatus](shapes-1.md#heritagestatus) | body |  | The tax inheritance status. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetTaxRegistration`

- Retrieves tax registration for a single account.
- HTTP: `POST /GetTaxRegistration` (success 200)
- CLI: `aws taxsettings get-tax-registration`
- boto3: `get_tax_registration` (client `taxsettings`)
- IAM actions: `tax:GetTaxRegistration`
- Read-only

Request (`GetTaxRegistrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | body | no | length 12..12; pattern `^\d+$` | Your unique account identifier. |

Response (`GetTaxRegistrationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `taxRegistration` | [TaxRegistration](shapes-1.md#taxregistration) | body | sensitive | TRN information of the account mentioned in the request. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetTaxRegistrationDocument`

- Downloads your tax documents to the Amazon S3 bucket that you specify in your request.
- HTTP: `POST /GetTaxRegistrationDocument` (success 200)
- CLI: `aws taxsettings get-tax-registration-document`
- boto3: `get_tax_registration_document` (client `taxsettings`)
- IAM actions: `tax:GetTaxRegistrationDocument`
- Read-only

Request (`GetTaxRegistrationDocumentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `destinationS3Location` | [DestinationS3Location](shapes-1.md#destinations3location) | body | no |  | The Amazon S3 bucket that you specify to download your tax documents to. |
| `taxDocumentMetadata` | [TaxDocumentMetadata](shapes-1.md#taxdocumentmetadata) | body | yes |  | The metadata for your tax document. |

Response (`GetTaxRegistrationDocumentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `destinationFilePath` | string | body | pattern `^[\s\S]*$` | The file path of the Amazon S3 bucket where you want to download your tax document to. |
| `presignedS3Url` | string | body | length 1..200; pattern `^https.*\S.*$` | The Amazon S3 presigned URL of the tax registration document. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListSupplementalTaxRegistrations`

- Retrieves supplemental tax registrations for a single account.
- HTTP: `POST /ListSupplementalTaxRegistrations` (success 200)
- CLI: `aws taxsettings list-supplemental-tax-registrations`
- boto3: `list_supplemental_tax_registrations` (client `taxsettings`)
- IAM actions: `tax:ListSupplementalTaxRegistrations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `taxRegistrations`, pageSize `maxResults`
- Read-only

Request (`ListSupplementalTaxRegistrationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no | range 1..1000 | The number of `taxRegistrations` results you want in one response. |
| `nextToken` | string | body | no | length 1..2000; pattern `^[-A-Za-z0-9_+\=\/]+$` | The token to retrieve the next set of results. |

Response (`ListSupplementalTaxRegistrationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `taxRegistrations` | list<[SupplementalTaxRegistration](shapes-1.md#supplementaltaxregistration)> | body |  | The list of supplemental tax registrations. |
| `nextToken` | string | body | length 1..2000; pattern `^[-A-Za-z0-9_+\=\/]+$` | The token to retrieve the next set of results. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTaxExemptions`

- Retrieves the tax exemption of accounts listed in a consolidated billing family. The IAM action is `tax:GetExemptions`.
- HTTP: `POST /ListTaxExemptions` (success 200)
- CLI: `aws taxsettings list-tax-exemptions`
- boto3: `list_tax_exemptions` (client `taxsettings`)
- IAM actions: `tax:GetExemptions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `taxExemptionDetailsMap`, pageSize `maxResults`
- Read-only

Request (`ListTaxExemptionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no | range 1..1000 | The number of results you want in one response. |
| `nextToken` | string | body | no | length 1..2000; pattern `^[-A-Za-z0-9_+\=\/]+$` | The token to retrieve the next set of results. |

Response (`ListTaxExemptionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1..2000; pattern `^[-A-Za-z0-9_+\=\/]+$` | The token to retrieve the next set of results. |
| `taxExemptionDetailsMap` | map<string, [TaxExemptionDetails](shapes-1.md#taxexemptiondetails)> | body |  | The tax exemption details map of `accountId` and tax exemption details. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTaxRegistrations`

- Retrieves the tax registration of accounts listed in a consolidated billing family. This can be used to retrieve up to 100 accounts' tax registrations in one call (default 50).
- HTTP: `POST /ListTaxRegistrations` (success 200)
- CLI: `aws taxsettings list-tax-registrations`
- boto3: `list_tax_registrations` (client `taxsettings`)
- IAM actions: `tax:ListTaxRegistrations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `accountDetails`, pageSize `maxResults`
- Read-only

Request (`ListTaxRegistrationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no | range 1..1000 | Number of `accountDetails` results you want in one response. |
| `nextToken` | string | body | no | length 1..2000; pattern `^[-A-Za-z0-9_+\=\/]+$` | The token to retrieve the next set of results. |

Response (`ListTaxRegistrationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accountDetails` | list<[AccountDetails](shapes-1.md#accountdetails)> | body |  | The list of account details. This contains account Ids and TRN Information for each of the linked accounts. |
| `nextToken` | string | body | length 1..2000; pattern `^[-A-Za-z0-9_+\=\/]+$` | The token to retrieve the next set of results. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutSupplementalTaxRegistration`

- Stores supplemental tax registration for a single account.
- HTTP: `POST /PutSupplementalTaxRegistration` (success 200)
- CLI: `aws taxsettings put-supplemental-tax-registration`
- boto3: `put_supplemental_tax_registration` (client `taxsettings`)
- IAM actions: `tax:PutSupplementalTaxRegistration`

Request (`PutSupplementalTaxRegistrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `taxRegistrationEntry` | [SupplementalTaxRegistrationEntry](shapes-1.md#supplementaltaxregistrationentry) | body | yes | sensitive | The supplemental TRN information that will be stored for the caller account ID. |

Response (`PutSupplementalTaxRegistrationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `authorityId` | string | body | length 1..200; pattern `^[\s\S]*$` | Unique authority ID for the supplemental TRN information that was stored. |
| `status` | [TaxRegistrationStatus](shapes-1.md#taxregistrationstatus) | body |  | The status of the supplemental TRN stored in the system after processing. Based on the validation occurring on the TRN, the status can be `Verified`, `Pending`, `Rejected`, or `Deleted`. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutTaxExemption`

- Adds the tax exemption for a single account or all accounts listed in a consolidated billing family. The IAM action is `tax:UpdateExemptions`.
- HTTP: `POST /PutTaxExemption` (success 200)
- CLI: `aws taxsettings put-tax-exemption`
- boto3: `put_tax_exemption` (client `taxsettings`)
- IAM actions: `tax:UpdateExemptions`

Request (`PutTaxExemptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountIds` | list<string> | body | yes | length 1..550 | The list of unique account identifiers. |
| `authority` | [Authority](shapes-1.md#authority) | body | yes |  |  |
| `exemptionType` | string | body | yes | length 1..200; pattern `^[\s\S]*$` | The exemption type. Use the supported tax exemption type description. |
| `exemptionCertificate` | [ExemptionCertificate](shapes-1.md#exemptioncertificate) | body | yes |  |  |

Response (`PutTaxExemptionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `caseId` | string | body | length 1..200; pattern `^[\s\S]*$` | The customer support case ID. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AttachmentUploadException`](shapes-1.md#attachmentuploadexception), [`CaseCreationLimitExceededException`](shapes-1.md#casecreationlimitexceededexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutTaxInheritance`

- The updated tax inheritance status.
- HTTP: `POST /PutTaxInheritance` (success 200)
- CLI: `aws taxsettings put-tax-inheritance`
- boto3: `put_tax_inheritance` (client `taxsettings`)
- IAM actions: `tax:PutTaxInheritance`

Request (`PutTaxInheritanceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `heritageStatus` | [HeritageStatus](shapes-1.md#heritagestatus) | body | no |  | The tax inheritance status. |

Response (`PutTaxInheritanceResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutTaxRegistration`

- Adds or updates tax registration for a single account. You can't set a TRN if there's a pending TRN. You'll need to delete the pending TRN first.<br>To call this API operation for specific countries, see the following country-specific requirements.<br>Argentina<br>- `RegistrationType` valid values are `CUIT` (Clave Única de Identificación Tributaria) and `CDI` (Clave de Identificación).<br>Bangladesh<br>- You must specify the tax registration certificate document in the `taxRegistrationDocuments` field of the `VerificationDetails` object.<br>Brazil<br>- You must complete the tax registration process in the [Payment preferences](https://console.aws.amazon.com/billing/home#/paymentpreferences/paymentmethods) page in the Billing and Cost Management console. After your TRN and billing address are verified, you can call this API operation.<br>- For Amazon Web Services accounts created through Organizations, you can call this API operation when you don't have a billing address.<br>Colombia<br>- You can provide a Registro Único Tributario (RUT) document in the verificationDetails field.<br>- If you provide the RUT document, you do not need to provide address and legal name. These will be populated based on your document.<br>Georgia<br>- The valid `personType` values are `Physical Person` and `Business`.<br>Indonesia<br>- `PutTaxRegistration`: The use of this operation to submit tax information is subject to the [Amazon Web Services service terms](http://aws.amazon.com/service-terms/). By submitting, you’re providing consent for Amazon Web Services to validate NIK, NPWP, and NITKU data, provided by you with the Directorate General of Taxes of Indonesia in accordance with the Minister of Finance Regulation (PMK) Number 112/PMK.03/2022.<br>- `BatchPutTaxRegistration`: The use of this operation to submit tax information is subject to the [Amazon Web Services service terms](http://aws.amazon.com/service-terms/). By submitting, you’re providing consent for Amazon Web Services to validate NIK, NPWP, and NITKU data, provided by you with the Directorate General of Taxes of Indonesia in accordance with the Minister of Finance Regulation (PMK) Number 112/PMK.03/2022, through our third-party partner PT Achilles Advanced Management (OnlinePajak).<br>- You must specify the `taxRegistrationNumberType` in the `indonesiaAdditionalInfo` field of the `additionalTaxInformation` object.<br>- If you specify `decisionNumber`, you must specify the `ppnExceptionDesignationCode` in the `indonesiaAdditionalInfo` field of the `additionalTaxInformation` object. If the `taxRegistrationNumberType` is set to NPWP or NITKU, valid values for `ppnExceptionDesignationCode` are either `01`, `02`, `03`, `07`, or `08`.<br>For other `taxRegistrationNumberType` values, `ppnExceptionDesignationCode` must be either `01`, `07`, or `08`.<br>- If `ppnExceptionDesignationCode` is `07` or `08`, you must specify the `decisionNumber` in the `indonesiaAdditionalInfo` field of the `additionalTaxInformation` object.<br>Kenya<br>- You must specify the `personType` in the `kenyaAdditionalInfo` field of the `additionalTaxInformation` object.<br>- If the `personType` is `Physical Person`, you must specify the tax registration certificate document in the `taxRegistrationDocuments` field of the `VerificationDetails` object.<br>Malaysia<br>- The sector valid values are `Business` and `Individual`.<br>- `RegistrationType` valid values are `NRIC` for individual, and TIN and sales and service tax (SST) for Business.<br>- For individual, you can specify the `taxInformationNumber` in `MalaysiaAdditionalInfo` with NRIC type, and a valid `MyKad` or NRIC number.<br>- For business, you must specify a `businessRegistrationNumber` in `MalaysiaAdditionalInfo` with a TIN type and tax identification number.<br>- For business resellers, you must specify a `businessRegistrationNumber` and `taxInformationNumber` in `MalaysiaAdditionalInfo` with a sales and service tax (SST) type and a valid SST number.<br>- For business resellers with service codes, you must specify `businessRegistrationNumber`, `taxInformationNumber`, and distinct `serviceTaxCodes` in `MalaysiaAdditionalInfo` with a SST type and valid sales and service tax (SST) number. By using this API operation, Amazon Web Services registers your self-declaration that you’re an authorized business reseller registered with the Royal Malaysia Customs Department (RMCD), and have a valid SST number.<br>- Amazon Web Services reserves the right to seek additional information and/or take other actions to support your self-declaration as appropriate.<br>- Amazon Web Services is currently registered under the following service tax codes. You must include at least one of the service tax codes in the service tax code strings to declare yourself as an authorized registered business reseller.<br>Taxable service and service tax codes:<br>Consultancy - 9907061674<br>Training or coaching service - 9907071685<br>IT service - 9907101676<br>Digital services and electronic medium - 9907121690<br>Mexico<br>- You must provide a Constancia de Situación fiscal (CSF) document in the verificationDetails field.<br>- You do not need to provide address and legal name. These will be populated based on your tax registration number.<br>Nepal<br>- The sector valid values are `Business` and `Individual`.<br>New Zealand<br>- You can optionally specify the `sector`. Valid values are `Government` and `Business`. Non-government customers use `Business`.<br>- If your `sector` is `Government`, you can optionally specify the `peppolId` in the `newZealandAdditionalInfo` field of the `additionalTaxInformation` object.<br>Norway<br>- You can optionally specify the `taxRegistrationNumberType` in the `norwayAdditionalInfo` field of the `additionalTaxInformation` object. Valid values are `TaxRegistrationNumber` and `LocalRegistrationNumber`. Use `LocalRegistrationNumber` to register a Norwegian Organisation Number for a business that isn't VAT registered. In that case, the `registrationId` must be the 9-digit Organisation Number.<br>- You can optionally specify the `peppolId` in the `norwayAdditionalInfo` field of the `additionalTaxInformation` object.<br>Saudi Arabia<br>- For `address`, you must specify `addressLine3`.<br>South Korea<br>- You must specify the `certifiedEmailId` and `legalName` in the `TaxRegistrationEntry` object. Use Korean characters for `legalName`.<br>- You must specify the `businessRepresentativeName`, `itemOfBusiness`, and `lineOfBusiness` in the `southKoreaAdditionalInfo` field of the `additionalTaxInformation` object. Use Korean characters for these fields.<br>- You must specify the tax registration certificate document in the `taxRegistrationDocuments` field of the `VerificationDetails` object.<br>- For the `address` object, use Korean characters for `addressLine1`, `addressLine2` `city`, `postalCode`, and `stateOrRegion`.<br>Spain<br>- You must specify the `registrationType` in the `spainAdditionalInfo` field of the `additionalTaxInformation` object.<br>- If the `registrationType` is `Local`, you must specify the tax registration certificate document in the `taxRegistrationDocuments` field of the `VerificationDetails` object.<br>Turkey<br>- You must specify the `sector` in the `taxRegistrationEntry` object.<br>- If your `sector` is `Business`, `Individual`, or `Government`:<br>- Specify the `taxOffice`. If your `sector` is `Individual`, don't enter this value.<br>- (Optional) Specify the `kepEmailId`. If your `sector` is `Individual`, don't enter this value.<br>- Note: In the Tax Settings page of the Billing console, `Government` appears as Public institutions<br>- If your `sector` is `Business` and you're subject to KDV tax, you must specify your industry in the `industries` field.<br>- For `address`, you must specify `districtOrCounty`.<br>Ukraine<br>- The sector valid values are `Business` and `Individual`.<br>United Arab Emirates<br>- You must specify the `taxRegistrationNumberType` in the `unitedArabEmiratesAdditionalInfo` field of the `additionalTaxInformation` object. Valid values are `VATTaxRegistrationNumber` and `LocalTaxRegistrationNumber` (Corporate Tax).<br>- You can optionally specify the `peppolId`, `tradeLicenseNumber`, and `emiratesId` in the `unitedArabEmiratesAdditionalInfo` field.<br>Uruguay<br>- `RegistrationType` valid values are `RUT` (Registro Único Tributario), `NIE` (Numero de Identificacion del Extranjero), and `CI` (Cedula Identidad).<br>Vietnam<br>- You must specify the `vatCreditMethod` in the `vietnamAdditionalInfo` field of the `additionalTaxInformation` object.<br>- If `vatCreditMethod` is `true`, the sector must be `Business`, and you must specify the `enterpriseIdentificationNumber`, `electronicTransactionCodeNumber`, `paymentVoucherNumber`, and `paymentVoucherNumberDate`.<br>- If `vatCreditMethod` is `false`, the sector must be `Individual`, and you must not specify those four fields. The tax registration number can also be 12 digits.<br>Philippines<br>- You can optionally specify the `isVatRegistered` in the `philippinesAdditionalInfo` field of the `additionalTaxInformation` object to indicate your VAT registration status with the Bureau of Internal Revenue (BIR).<br>Belgium<br>- You can optionally specify the `peppolId` in the `belgiumAdditionalInfo` field of the `additionalTaxInformation` object.<br>Chile<br>- You can optionally specify the `documentType` and `businessActivity` in the `chileAdditionalInfo` field of the `additionalTaxInformation` object.<br>France<br>- You must specify the `sirenNumber` in the `franceAdditionalInfo` field of the `additionalTaxInformation` object.<br>- You can optionally specify the `eInvoiceRoutingCode` in the `franceAdditionalInfo` field of the `additionalTaxInformation` object.<br>Monaco<br>- You must specify the `businessNumber` in the `monacoAdditionalInfo` field of the `additionalTaxInformation` object.<br>Germany<br>- You must provide at least one of the following: a Tax Registration Number (TRN) (`registrationId`), the `economicIdentificationNumber`, or the `steuernummer`.<br>- You can optionally specify the `economicIdentificationNumber` (Wirtschafts-Identifikationsnummer, or W-IdNr) and the `steuernummer` (tax number issued by the local tax office) in the `germanyAdditionalInfo` field of the `additionalTaxInformation` object.<br>Poland<br>- You can optionally specify the `taxRegistrationNumberType` in the `polandAdditionalInfo` field of the `additionalTaxInformation` object. Valid values are `EUTaxRegistrationNumber`, `LocalTaxRegistrationNumber`, or `LocalRegistrationNumber`.
- HTTP: `POST /PutTaxRegistration` (success 200)
- CLI: `aws taxsettings put-tax-registration`
- boto3: `put_tax_registration` (client `taxsettings`)
- IAM actions: `tax:PutTaxRegistration`

Request (`PutTaxRegistrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | body | no | length 12..12; pattern `^\d+$` | Your unique account identifier. |
| `taxRegistrationEntry` | [TaxRegistrationEntry](shapes-1.md#taxregistrationentry) | body | yes | sensitive | Your TRN information that will be stored to the account mentioned in `accountId`. |

Response (`PutTaxRegistrationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [TaxRegistrationStatus](shapes-1.md#taxregistrationstatus) | body |  | The status of your TRN stored in the system after processing. Based on the validation occurring on the TRN, the status can be `Verified`, `Pending` or `Rejected`. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/taxsettings/service/2018-05-10/taxsettings-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_taxsettings.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/taxsettings/2018-05-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/taxsettings/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
