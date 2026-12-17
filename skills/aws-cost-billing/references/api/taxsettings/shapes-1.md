---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/taxsettings/service/2018-05-10/taxsettings-2018-05-10.json
---

# Tax Settings data types (taxsettings)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `taxsettings`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/taxsettings/service/2018-05-10/taxsettings-2018-05-10.json#L3499-L3509 (shape `SupplementalTaxRegistrationType`, lines 3499-3509 of the model file, verbatim):

```json
    "com.amazonaws.taxsettings#SupplementalTaxRegistrationType": {
      "type": "enum",
      "members": {
        "VAT": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "VAT"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 401)
- The access is denied for the Amazon Web Services Support API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..1024; pattern `^[\s\S]*$`; sensitive |  |

### AccountDetails

- Kind: structure
- An object with your `accountId` and TRN information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no | length 12..12; pattern `^\d+$` | List of unique account identifiers. |
| `taxRegistration` | [TaxRegistrationWithJurisdiction](shapes-1.md#taxregistrationwithjurisdiction) | no | sensitive | Your TRN information. Instead of having full legal address, here TRN information will have jurisdiction details (for example, country code and state/region/province if applicable). |
| `taxInheritanceDetails` | [TaxInheritanceDetails](shapes-1.md#taxinheritancedetails) | no |  | Tax inheritance information associated with the account. |
| `accountMetaData` | [AccountMetaData](shapes-1.md#accountmetadata) | no | sensitive | The meta data information associated with the account. |

### AccountMetaData

- Kind: structure
- The meta data information associated with the account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountName` | string | no | pattern `^[\s\S]*$` | The Amazon Web Services accounts name. |
| `seller` | string | no | pattern `^[\s\S]*$` | Seller information associated with the account. |
| `address` | [Address](shapes-1.md#address) | no |  |  |
| `addressType` | [AddressRoleType](shapes-1.md#addressroletype) | no |  | The type of address associated with the legal profile. |
| `addressRoleMap` | map<[AddressRoleType](shapes-1.md#addressroletype), [Jurisdiction](shapes-1.md#jurisdiction)> | no |  | Address roles associated with the account containing country code information. |

### AdditionalInfoRequest

- Kind: structure
- Additional tax information associated with your tax registration number (TRN). Depending on the TRN for a specific country, you might need to specify this information when you set your TRN.<br>You can only specify one of the following parameters and the value can't be empty.<br>Note:<br>The parameter that you specify must match the country for the TRN, if available. For example, if you set a TRN in Canada for specific provinces, you must also specify the `canadaAdditionalInfo` parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `malaysiaAdditionalInfo` | [MalaysiaAdditionalInfo](shapes-1.md#malaysiaadditionalinfo) | no |  | Additional tax information to specify for a TRN in Malaysia. |
| `israelAdditionalInfo` | [IsraelAdditionalInfo](shapes-1.md#israeladditionalinfo) | no |  | Additional tax information to specify for a TRN in Israel. |
| `estoniaAdditionalInfo` | [EstoniaAdditionalInfo](shapes-1.md#estoniaadditionalinfo) | no |  | Additional tax information to specify for a TRN in Estonia. |
| `canadaAdditionalInfo` | [CanadaAdditionalInfo](shapes-1.md#canadaadditionalinfo) | no |  | Additional tax information associated with your TRN in Canada. |
| `spainAdditionalInfo` | [SpainAdditionalInfo](shapes-1.md#spainadditionalinfo) | no |  | Additional tax information to specify for a TRN in Spain. |
| `kenyaAdditionalInfo` | [KenyaAdditionalInfo](shapes-1.md#kenyaadditionalinfo) | no |  | Additional tax information to specify for a TRN in Kenya. |
| `southKoreaAdditionalInfo` | [SouthKoreaAdditionalInfo](shapes-1.md#southkoreaadditionalinfo) | no |  | Additional tax information to specify for a TRN in South Korea. |
| `turkeyAdditionalInfo` | [TurkeyAdditionalInfo](shapes-1.md#turkeyadditionalinfo) | no |  | Additional tax information to specify for a TRN in Turkey. |
| `georgiaAdditionalInfo` | [GeorgiaAdditionalInfo](shapes-1.md#georgiaadditionalinfo) | no |  | Additional tax information to specify for a TRN in Georgia. |
| `italyAdditionalInfo` | [ItalyAdditionalInfo](shapes-1.md#italyadditionalinfo) | no |  | Additional tax information to specify for a TRN in Italy. |
| `romaniaAdditionalInfo` | [RomaniaAdditionalInfo](shapes-1.md#romaniaadditionalinfo) | no |  | Additional tax information to specify for a TRN in Romania. |
| `ukraineAdditionalInfo` | [UkraineAdditionalInfo](shapes-1.md#ukraineadditionalinfo) | no |  | Additional tax information associated with your TRN in Ukraine. |
| `polandAdditionalInfo` | [PolandAdditionalInfo](shapes-1.md#polandadditionalinfo) | no |  | Additional tax information associated with your TRN in Poland. |
| `saudiArabiaAdditionalInfo` | [SaudiArabiaAdditionalInfo](shapes-1.md#saudiarabiaadditionalinfo) | no |  | Additional tax information associated with your TRN in Saudi Arabia. |
| `indonesiaAdditionalInfo` | [IndonesiaAdditionalInfo](shapes-1.md#indonesiaadditionalinfo) | no |  |  |
| `vietnamAdditionalInfo` | [VietnamAdditionalInfo](shapes-1.md#vietnamadditionalinfo) | no |  | Additional tax information to specify for a TRN in Vietnam. |
| `egyptAdditionalInfo` | [EgyptAdditionalInfo](shapes-1.md#egyptadditionalinfo) | no |  | Additional tax information to specify for a TRN in Egypt. |
| `greeceAdditionalInfo` | [GreeceAdditionalInfo](shapes-1.md#greeceadditionalinfo) | no |  | Additional tax information to specify for a TRN in Greece. |
| `uzbekistanAdditionalInfo` | [UzbekistanAdditionalInfo](shapes-1.md#uzbekistanadditionalinfo) | no |  | Additional tax information to specify for a TRN in Uzbekistan. |
| `philippinesAdditionalInfo` | [PhilippinesAdditionalInfo](shapes-1.md#philippinesadditionalinfo) | no |  | Additional tax information to specify for a TRN in the Philippines. |
| `belgiumAdditionalInfo` | [BelgiumAdditionalInfo](shapes-1.md#belgiumadditionalinfo) | no |  | Additional tax information to specify for a TRN in Belgium. |
| `chileAdditionalInfo` | [ChileAdditionalInfo](shapes-1.md#chileadditionalinfo) | no |  | Additional tax information to specify for a TRN in Chile. |
| `franceAdditionalInfo` | [FranceAdditionalInfo](shapes-1.md#franceadditionalinfo) | no |  | Additional tax information to specify for a TRN in France. |
| `monacoAdditionalInfo` | [MonacoAdditionalInfo](shapes-1.md#monacoadditionalinfo) | no |  | Additional tax information to specify for a TRN in Monaco. |
| `germanyAdditionalInfo` | [GermanyAdditionalInfo](shapes-1.md#germanyadditionalinfo) | no |  | Additional tax information to specify for a Tax Registration Number (TRN) in Germany. |
| `mexicoAdditionalInfo` | [MexicoAdditionalInfo](shapes-1.md#mexicoadditionalinfo) | no |  | Additional tax information to specify for a Tax Registration Number (TRN) in Mexico. |
| `unitedArabEmiratesAdditionalInfo` | [UnitedArabEmiratesAdditionalInfo](shapes-1.md#unitedarabemiratesadditionalinfo) | no |  | Additional tax information to specify for a Tax Registration Number (TRN) in the United Arab Emirates. |
| `norwayAdditionalInfo` | [NorwayAdditionalInfo](shapes-1.md#norwayadditionalinfo) | no |  | Additional tax information to specify for a Tax Registration Number (TRN) in Norway. |
| `newZealandAdditionalInfo` | [NewZealandAdditionalInfo](shapes-1.md#newzealandadditionalinfo) | no |  | Additional tax information to specify for a Tax Registration Number (TRN) in New Zealand. |

### AdditionalInfoResponse

- Kind: structure
- Additional tax information associated with your TRN. The Tax Settings API returns country-specific information in the response when any additional information is present with your TRN for the following countries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `malaysiaAdditionalInfo` | [MalaysiaAdditionalInfo](shapes-1.md#malaysiaadditionalinfo) | no |  | Additional tax information associated with your TRN in Malaysia. |
| `israelAdditionalInfo` | [IsraelAdditionalInfo](shapes-1.md#israeladditionalinfo) | no |  | Additional tax information associated with your TRN in Israel. |
| `estoniaAdditionalInfo` | [EstoniaAdditionalInfo](shapes-1.md#estoniaadditionalinfo) | no |  | Additional tax information associated with your TRN in Estonia. |
| `canadaAdditionalInfo` | [CanadaAdditionalInfo](shapes-1.md#canadaadditionalinfo) | no |  | Additional tax information associated with your TRN in Canada. |
| `brazilAdditionalInfo` | [BrazilAdditionalInfo](shapes-1.md#braziladditionalinfo) | no |  | Additional tax information associated with your TRN in Brazil. The Tax Settings API returns this information in your response when any additional information is present with your TRN in Brazil. |
| `spainAdditionalInfo` | [SpainAdditionalInfo](shapes-1.md#spainadditionalinfo) | no |  | Additional tax information associated with your TRN in Spain. |
| `kenyaAdditionalInfo` | [KenyaAdditionalInfo](shapes-1.md#kenyaadditionalinfo) | no |  | Additional tax information associated with your TRN in Kenya. |
| `southKoreaAdditionalInfo` | [SouthKoreaAdditionalInfo](shapes-1.md#southkoreaadditionalinfo) | no |  | Additional tax information associated with your TRN in South Korea. |
| `turkeyAdditionalInfo` | [TurkeyAdditionalInfo](shapes-1.md#turkeyadditionalinfo) | no |  | Additional tax information associated with your TRN in Turkey. |
| `georgiaAdditionalInfo` | [GeorgiaAdditionalInfo](shapes-1.md#georgiaadditionalinfo) | no |  | Additional tax information associated with your TRN in Georgia. |
| `italyAdditionalInfo` | [ItalyAdditionalInfo](shapes-1.md#italyadditionalinfo) | no |  | Additional tax information associated with your TRN in Italy. |
| `romaniaAdditionalInfo` | [RomaniaAdditionalInfo](shapes-1.md#romaniaadditionalinfo) | no |  | Additional tax information to specify for a TRN in Romania. |
| `ukraineAdditionalInfo` | [UkraineAdditionalInfo](shapes-1.md#ukraineadditionalinfo) | no |  | Additional tax information associated with your TRN in Ukraine. |
| `polandAdditionalInfo` | [PolandAdditionalInfo](shapes-1.md#polandadditionalinfo) | no |  | Additional tax information associated with your TRN in Poland. |
| `saudiArabiaAdditionalInfo` | [SaudiArabiaAdditionalInfo](shapes-1.md#saudiarabiaadditionalinfo) | no |  | Additional tax information associated with your TRN in Saudi Arabia. |
| `indiaAdditionalInfo` | [IndiaAdditionalInfo](shapes-1.md#indiaadditionalinfo) | no |  | Additional tax information in India. |
| `indonesiaAdditionalInfo` | [IndonesiaAdditionalInfo](shapes-1.md#indonesiaadditionalinfo) | no |  | Additional tax information associated with your TRN in Indonesia. |
| `vietnamAdditionalInfo` | [VietnamAdditionalInfo](shapes-1.md#vietnamadditionalinfo) | no |  | Additional tax information to specify for a TRN in Vietnam. |
| `egyptAdditionalInfo` | [EgyptAdditionalInfo](shapes-1.md#egyptadditionalinfo) | no |  | Additional tax information to specify for a TRN in Egypt. |
| `greeceAdditionalInfo` | [GreeceAdditionalInfo](shapes-1.md#greeceadditionalinfo) | no |  | Additional tax information to specify for a TRN in Greece. |
| `uzbekistanAdditionalInfo` | [UzbekistanAdditionalInfo](shapes-1.md#uzbekistanadditionalinfo) | no |  | Additional tax information associated with your TRN in Uzbekistan. |
| `philippinesAdditionalInfo` | [PhilippinesAdditionalInfo](shapes-1.md#philippinesadditionalinfo) | no |  | Additional tax information associated with your TRN in the Philippines. |
| `belgiumAdditionalInfo` | [BelgiumAdditionalInfo](shapes-1.md#belgiumadditionalinfo) | no |  | Additional tax information associated with your TRN in Belgium. |
| `chileAdditionalInfo` | [ChileAdditionalInfo](shapes-1.md#chileadditionalinfo) | no |  | Additional tax information associated with your TRN in Chile. |
| `franceAdditionalInfo` | [FranceAdditionalInfo](shapes-1.md#franceadditionalinfo) | no |  | Additional tax information associated with your TRN in France. |
| `monacoAdditionalInfo` | [MonacoAdditionalInfo](shapes-1.md#monacoadditionalinfo) | no |  | Additional tax information associated with your TRN in Monaco. |
| `germanyAdditionalInfo` | [GermanyAdditionalInfo](shapes-1.md#germanyadditionalinfo) | no |  | Additional tax information associated with your Tax Registration Number (TRN) in Germany. |
| `mexicoAdditionalInfo` | [MexicoAdditionalInfo](shapes-1.md#mexicoadditionalinfo) | no |  | Additional tax information associated with your Tax Registration Number (TRN) in Mexico. |
| `colombiaAdditionalInfo` | [ColombiaAdditionalInfo](shapes-1.md#colombiaadditionalinfo) | no |  | Additional tax information associated with your Tax Registration Number (TRN) in Colombia. |
| `unitedArabEmiratesAdditionalInfo` | [UnitedArabEmiratesAdditionalInfo](shapes-1.md#unitedarabemiratesadditionalinfo) | no |  | Additional tax information associated with your Tax Registration Number (TRN) in the United Arab Emirates. |
| `norwayAdditionalInfo` | [NorwayAdditionalInfo](shapes-1.md#norwayadditionalinfo) | no |  | Additional tax information associated with your Tax Registration Number (TRN) in Norway. |
| `newZealandAdditionalInfo` | [NewZealandAdditionalInfo](shapes-1.md#newzealandadditionalinfo) | no |  | Additional tax information associated with your Tax Registration Number (TRN) in New Zealand. |

### Address

- Kind: structure
- The details of the address associated with the TRN information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `addressLine1` | string | no | length 1..180; pattern `^(?!\s*$)[\s\S]+$`; model default `"Unknown"` | The first line of the address. |
| `addressLine2` | string | no | length 1..60; pattern `^(?!\s*$)[\s\S]+$` | The second line of the address, if applicable. |
| `addressLine3` | string | no | length 1..60; pattern `^(?!\s*$)[\s\S]+$` | The third line of the address, if applicable. Currently, the Tax Settings API accepts the `addressLine3` parameter only for Saudi Arabia. When you specify a TRN in Saudi Arabia, you must enter the `addressLine3` and specify the building number for the address. For example, you might enter `1234`. |
| `districtOrCounty` | string | no | length 1..50; pattern `^(?!\s*$)[\s\S]+$` | The district or county the address is located.<br>Note:<br>For addresses in Brazil, this parameter uses the name of the neighborhood. When you set a TRN in Brazil, use `districtOrCounty` for the neighborhood name. |
| `city` | string | no | length 1..50; pattern `^(?!\s*$)[\s\S]+$`; model default `"Unknown"` | The city that the address is in. |
| `stateOrRegion` | string | no | length 1..50; pattern `^(?!\s*$)[\s\S]+$` | The state, region, or province that the address is located. This field is only required for Canada, India, United Arab Emirates, Romania, and Brazil (CPF). It is optional for all other countries.<br>If this is required for tax settings, use the same name as shown on the Tax Settings page. |
| `postalCode` | string | yes | length 1..20; pattern `^(?!\s*$)[\s\S]+$` | The postal code associated with the address. |
| `countryCode` | string | yes | length 2..2; pattern `^[a-zA-Z]+$` | The country code for the country that the address is in. |

### AddressRoleType

- Kind: enum

| Value | Description |
|---|---|
| `TaxAddress` |  |
| `BillingAddress` |  |
| `ContactAddress` |  |

### AttachmentUploadException

- Kind: structure (error, client, HTTP 400)
- Failed to upload the tax exemption document to Amazon Web Services Support case.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..1024; pattern `^[\s\S]*$`; sensitive |  |

### Authority

- Kind: structure
- The address domain associate with the tax information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `country` | string | yes | length 2..2; pattern `^[a-zA-Z]+$` | The country code for the country that the address is in. |
| `state` | string | no | length 1..50; pattern `^(?!\s*$)[\s\S]+$` | The state that the address is located. |

### BatchDeleteTaxRegistrationError

- Kind: structure
- The error object for representing failures in the `BatchDeleteTaxRegistration` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | length 12..12; pattern `^\d+$` | The unique account identifier for the account whose tax registration couldn't be deleted during the `BatchDeleteTaxRegistration` operation. |
| `message` | string | yes | length 0..1024; pattern `^[\s\S]*$`; sensitive | The error message for an individual failure in the `BatchDeleteTaxRegistration` operation. |
| `code` | string | no | length 0..50; pattern `^[\s\S]*$` | The error code for an individual failure in BatchDeleteTaxRegistration operation. |

### BatchPutTaxRegistrationError

- Kind: structure
- The error object for representing failures in the `BatchPutTaxRegistration` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | length 12..12; pattern `^\d+$` | The unique account identifier for the account that the tax registration couldn't be added, or updated during the `BatchPutTaxRegistration` operation. |
| `message` | string | yes | length 0..1024; pattern `^[\s\S]*$`; sensitive | The error message for an individual failure in the `BatchPutTaxRegistration` operation. |
| `code` | string | no | length 0..50; pattern `^[\s\S]*$` | The error code for an individual failure in the `BatchPutTaxRegistration` operation. |

### BelgiumAdditionalInfo

- Kind: structure
- Additional tax information associated with your TRN in Belgium.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `peppolId` | string | no | pattern `^[0-9]{10}$` | The Peppol ID for electronic invoicing in Belgium. |
| `isMercuriusBoxEnabled` | boolean | no |  | Indicates whether the Mercurius e-invoicing box is enabled for business-to-government (B2G) invoicing in Belgium. |

### BrazilAdditionalInfo

- Kind: structure
- Additional tax information associated with your TRN in Brazil.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ccmCode` | string | no | length ..1024; pattern `^\d+$` | The Cadastro de Contribuintes Mobiliários (CCM) code for your TRN in Brazil. This only applies for a CNPJ tax type for the São Paulo municipality. |
| `legalNatureCode` | string | no | length ..1024; pattern `^\d+$` | Legal nature of business, based on your TRN in Brazil. This only applies for a CNPJ tax type. |

### CanadaAdditionalInfo

- Kind: structure
- Additional tax information associated with your TRN in Canada .

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `provincialSalesTaxId` | string | no | length 7..16; pattern `^([0-9A-Z/-]+)$` | The provincial sales tax ID for your TRN in Canada. This parameter can represent the following:<br>- Provincial sales tax ID number for British Columbia and Saskatchewan provinces<br>- Manitoba retail sales tax ID number for Manitoba province<br>- Quebec sales tax ID number for Quebec province<br>The Tax Setting API only accepts this parameter if the TRN is specified for the previous provinces. For other provinces, the Tax Settings API doesn't accept this parameter. |
| `canadaQuebecSalesTaxNumber` | string | no | pattern `^([0-9]{10})(TQ[0-9]{4})?$` | The Quebec Sales Tax ID number. Leave blank if you do not have a Quebec Sales Tax ID number. |
| `canadaRetailSalesTaxNumber` | string | no | pattern `^([0-9]{6}-[0-9]{1})$` | Manitoba Retail Sales Tax ID number. Customers purchasing Amazon Web Services services for resale in Manitoba must provide a valid Retail Sales Tax ID number for Manitoba. Leave this blank if you do not have a Retail Sales Tax ID number in Manitoba or are not purchasing Amazon Web Services services for resale. |
| `isResellerAccount` | boolean | no |  | The value for this parameter must be `true` if the `provincialSalesTaxId` value is provided for a TRN in British Columbia, Saskatchewan, or Manitoba provinces.<br>To claim a provincial sales tax (PST) and retail sales tax (RST) reseller exemption, you must confirm that purchases from this account were made for resale. Otherwise, remove the PST or RST number from the `provincialSalesTaxId` parameter from your request. |

### CaseCreationLimitExceededException

- Kind: structure (error, client, HTTP 413)
- You've exceeded the Amazon Web Services Support case creation limit for your account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..1024; pattern `^[\s\S]*$`; sensitive |  |

### ChileAdditionalInfo

- Kind: structure
- Additional tax information associated with your TRN in Chile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `documentType` | [ChileDocumentType](shapes-1.md#chiledocumenttype) | no |  | The type of tax document. For Chile, this can be `Invoice` or `Receipt`. |
| `businessActivity` | string | no | length 1..200; pattern `^[\s\S]*$` | The business activity code of the taxpayer in Chile. This must be the activity code shown on your SII (Servicio de Impuestos Internos) tax profile. For the list of valid activity codes, see [SII activity codes](https://www.sii.cl/ayudas/ayudas_por_servicios/1956-codigos-1959.html). |

### ChileDocumentType

- Kind: enum
- The type of tax document for Chile.

| Value | Description |
|---|---|
| `Invoice` |  |
| `Receipt` |  |

### ColombiaAdditionalInfo

- Kind: structure
- Contains additional tax information associated with your Tax Registration Number (TRN) in Colombia, derived from your Registro Único Tributario (RUT) document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `responsibilityCodes` | list<string> | no | length ..26 | The DIAN fiscal responsibility codes from Box 53 of the RUT document (for example, `48` for value-added tax (VAT) responsibility). |
| `taxpayerTypeCode` | string | no | pattern `^\d{1}$` | The taxpayer category from Box 24 of the RUT document (`1` for a legal entity, `2` for a natural person). |
| `issueDate` | string | no | pattern `^(\d{4}-(0[0-9]\|1[0-2])-([0-2][0-9]\|3[0-1]))$` | The issue date of the RUT document from Box 61, in `YYYY-MM-DD` format. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The exception when the input is creating conflict with the given state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..1024; pattern `^[\s\S]*$`; sensitive |  |
| `errorCode` | string | yes | length 0..50; pattern `^[\s\S]*$` | 409 |

### CustomerType

- Kind: enum

| Value | Description |
|---|---|
| `Business` |  |
| `Individual` |  |

### DestinationS3Location

- Kind: structure
- The location of the Amazon S3 bucket that you specify to download your tax documents to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | yes | length 3..63; pattern `^(?=^.{3,63}$)(?!^(\d+\.)+\d+$)(^(([a-z0-9]\|[a-z0-9][a-z0-9\-]*[a-z0-9])\.)*([a-z0-9]\|[a-z0-9][a-z0-9\-]*[a-z0-9])$)$` | The name of your Amazon S3 bucket that you specify to download your tax documents to. |
| `prefix` | string | no | length 0..512; pattern `^.*\S.*$` | The Amazon S3 object prefix that you specify for your tax document file. |

### EgyptAdditionalInfo

- Kind: structure
- Additional tax information to specify for a TRN in Egypt.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uniqueIdentificationNumber` | string | no | pattern `^[a-zA-Z0-9]{39}$` | The unique identification number provided by the Egypt Tax Authority. |
| `uniqueIdentificationNumberExpirationDate` | string | no | pattern `^(\d{4}-(0[0-9]\|1[0-2])-([0-2][0-9]\|3[0-1]))$` | The expiration date of the unique identification number provided by the Egypt Tax Authority. |

### EntityExemptionAccountStatus

- Kind: enum

| Value | Description |
|---|---|
| `None` |  |
| `Valid` |  |
| `Expired` |  |
| `Pending` |  |

### EstoniaAdditionalInfo

- Kind: structure
- Additional tax information associated with your TRN in Estonia.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registryCommercialCode` | string | yes | length 8..8; pattern `^\d+$` | Registry commercial code (RCC) for your TRN in Estonia. This value is an eight-numeric string, such as `12345678`. |

### ExemptionCertificate

- Kind: structure
- The exemption certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `documentName` | string | yes | length 0..128; pattern `^([A-Za-z0-9_.-]+)\.([pP][dD][fF]\|[jJ][pP][gG]\|[pP][nN][gG])$` | The exemption certificate file name. |
| `documentFile` | blob | yes | length 1..4194304 | The exemption certificate file content. |

### FranceAdditionalInfo

- Kind: structure
- Additional tax information associated with your TRN in France.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sirenNumber` | string | yes | pattern `^[0-9]{9}$` | The SIREN number for the company in France. Must be a 9-digit number. |
| `eInvoiceRoutingCode` | string | no |  | The routing code used for electronic invoicing (e-invoicing) for the company in France. |

### GeorgiaAdditionalInfo

- Kind: structure
- Additional tax information associated with your TRN in Georgia.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `personType` | [PersonType](shapes-1.md#persontype) | yes |  | The legal person or physical person assigned to this TRN in Georgia. |

### GermanyAdditionalInfo

- Kind: structure
- Contains additional tax information associated with your Tax Registration Number (TRN) in Germany, such as the economic identification number and Steuernummer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `economicIdentificationNumber` | string | no | pattern `^DE[0-9]{9}$` | The economic identification number (Wirtschafts-Identifikationsnummer, or W-IdNr) in Germany. |
| `steuernummer` | string | no | pattern `^((10\|11\|21\|22\|23\|24\|26\|27\|28\|30\|31\|32\|40\|41)[0-9]{11}\|[59][0-9]{12})$` | The Steuernummer (tax number issued by the local tax office) in Germany. |

### GreeceAdditionalInfo

- Kind: structure
- Additional tax information to specify for a TRN in Greece.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `contractingAuthorityCode` | string | no | pattern `^\d{4}\.[A-Z]\d{5}\.\d{4}$` | The code of contracting authority for e-invoicing. |

### HeritageStatus

- Kind: enum

| Value | Description |
|---|---|
| `OptIn` |  |
| `OptOut` |  |

### IndiaAdditionalInfo

- Kind: structure
- Additional tax information in India.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pan` | string | no | pattern `^[A-Z]{5}[0-9]{4}[A-Z]{1}$` | India pan information associated with the account. |

### IndonesiaAdditionalInfo

- Kind: structure
- Additional tax information associated with your TRN in Indonesia.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taxRegistrationNumberType` | [IndonesiaTaxRegistrationNumberType](shapes-1.md#indonesiataxregistrationnumbertype) | no |  | The tax registration number type. |
| `ppnExceptionDesignationCode` | string | no | pattern `^(01\|02\|03\|07\|08)$` | Exception code if you are designated by Directorate General of Taxation (DGT) as a VAT collector, non-collected VAT, or VAT-exempt customer. |
| `decisionNumber` | string | no | pattern `^([a-zA-Z0-9/.\-]{0,200})$` | VAT-exempt customers have a Directorate General of Taxation (DGT) exemption letter or certificate (Surat Keterangan Bebas) decision number. Non-collected VAT have a DGT letter or certificate (Surat Keterangan Tidak Dipungut). |

### IndonesiaTaxRegistrationNumberType

- Kind: enum

| Value | Description |
|---|---|
| `NIK` |  |
| `PassportNumber` |  |
| `NPWP` |  |
| `NITKU` |  |

### Industries

- Kind: enum

| Value | Description |
|---|---|
| `CirculatingOrg` |  |
| `ProfessionalOrg` |  |
| `Banks` |  |
| `Insurance` |  |
| `PensionAndBenefitFunds` |  |
| `DevelopmentAgencies` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The exception thrown when an unexpected error occurs when processing a request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..1024; pattern `^[\s\S]*$`; sensitive |  |
| `errorCode` | string | yes | length 0..50; pattern `^[\s\S]*$` | 500 |

### IsraelAdditionalInfo

- Kind: structure
- Additional tax information associated with your TRN in Israel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dealerType` | [IsraelDealerType](shapes-1.md#israeldealertype) | yes |  | Dealer type for your TRN in Israel. If you're not a local authorized dealer with an Israeli VAT ID, specify your tax identification number so that Amazon Web Services can send you a compliant tax invoice. |
| `customerType` | [IsraelCustomerType](shapes-1.md#israelcustomertype) | yes |  | Customer type for your TRN in Israel. The value can be `Business` or `Individual`. Use `Business`for entities such as not-for-profit and financial institutions. |

### IsraelCustomerType

- Kind: enum

| Value | Description |
|---|---|
| `Business` |  |
| `Individual` |  |

### IsraelDealerType

- Kind: enum

| Value | Description |
|---|---|
| `Authorized` |  |
| `Non-authorized` |  |

### ItalyAdditionalInfo

- Kind: structure
- Additional tax information associated with your TRN in Italy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sdiAccountId` | string | no | pattern `^[0-9A-Z]{6,7}$` | Additional tax information to specify for a TRN in Italy. Use CodiceDestinatario to receive your invoices via web service (API) or FTP. |
| `cigNumber` | string | no | pattern `^([0-9A-Z]{1,15})$` | The tender procedure identification code. |
| `cupNumber` | string | no | pattern `^([0-9A-Z]{1,15})$` | Additional tax information to specify for a TRN in Italy. This is managed by the Interministerial Committee for Economic Planning (CIPE) which characterizes every public investment project (Individual Project Code). |
| `taxCode` | string | no | pattern `^([0-9]{11}\|[A-Z]{6}[0-9]{2}[A-Z][0-9]{2}[A-Z][0-9]{3}[A-Z])$` | List of service tax codes for your TRN in Italy. You can use your customer tax code as part of a VAT Group. |
| `customerType` | [CustomerType](shapes-1.md#customertype) | no |  | The customer type for tax registration in Italy. Valid values are `Business` or `Individual`. |

### Jurisdiction

- Kind: structure
- The jurisdiction details of the TRN information of the customers. This doesn't contain full legal address, and contains only country code and state/region/province.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `stateOrRegion` | string | no | length 1..50; pattern `^(?!\s*$)[\s\S]+$` | The state, region, or province associated with the country of the jurisdiction, if applicable. |
| `countryCode` | string | yes | length 2..2; pattern `^[a-zA-Z]+$` | The country code of the jurisdiction. |

### KenyaAdditionalInfo

- Kind: structure
- Additional tax information associated with your TRN in Kenya.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `personType` | [PersonType](shapes-1.md#persontype) | yes |  | The legal person or physical person assigned to this TRN in Kenya. |

### MalaysiaAdditionalInfo

- Kind: structure
- Additional tax information associated with your TRN in Malaysia.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceTaxCodes` | list<[MalaysiaServiceTaxCode](shapes-1.md#malaysiaservicetaxcode)> | no | length ..4; model default `[]` | List of service tax codes for your TRN in Malaysia. |
| `taxInformationNumber` | string | no | pattern `^(IG\|C\|CS\|P\|D\|F\|FA\|PT\|TA\|TC\|TN\|TR\|TP\|J\|LE)[0-9]{10,13}$` | The tax information number in Malaysia.<br>For individual, you can specify the `taxInformationNumber` in `MalaysiaAdditionalInfo` with NRIC type, and a valid MyKad or NRIC number. For business resellers, you must specify a `businessRegistrationNumber` and `taxInformationNumber` in `MalaysiaAdditionalInfo` with a sales and service tax (SST) type and a valid SST number.<br>For business resellers with service codes, you must specify `businessRegistrationNumber`, `taxInformationNumber`, and distinct `serviceTaxCodes` in `MalaysiaAdditionalInfo` with a SST type and valid sales and service tax (SST) number. By using this API operation, Amazon Web Services registers your self-declaration that you’re an authorized business reseller registered with the Royal Malaysia Customs Department (RMCD), and have a valid SST number. |
| `businessRegistrationNumber` | string | no | pattern `^([0-9]{12}\|LL[0-9]{5})$` | The tax registration number (TRN) in Malaysia.<br>For individual, you can specify the `taxInformationNumber` in `MalaysiaAdditionalInfo` with NRIC type, and a valid MyKad or NRIC number. For business, you must specify a `businessRegistrationNumber` in `MalaysiaAdditionalInfo` with a TIN type and tax identification number. For business resellers, you must specify a `businessRegistrationNumber` and `taxInformationNumber` in `MalaysiaAdditionalInfo` with a sales and service tax (SST) type and a valid SST number.<br>For business resellers with service codes, you must specify `businessRegistrationNumber`, `taxInformationNumber`, and distinct `serviceTaxCodes` in `MalaysiaAdditionalInfo` with a SST type and valid sales and service tax (SST) number. By using this API operation, Amazon Web Services registers your self-declaration that you’re an authorized business reseller registered with the Royal Malaysia Customs Department (RMCD), and have a valid SST number. |

### MalaysiaServiceTaxCode

- Kind: enum

| Value | Description |
|---|---|
| `Consultancy` |  |
| `Digital Service And Electronic Medium` |  |
| `IT Services` |  |
| `Training Or Coaching` |  |

### MexicoAdditionalInfo

- Kind: structure
- Contains additional tax information associated with your Tax Registration Number (TRN) in Mexico, such as the SAT tax regime and CFDI usage code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taxRegime` | string | no | pattern `^\d{3}$` | The SAT-assigned tax regime code for your business in Mexico. Must be a 3-digit number (for example, `601` for General de Ley Personas Morales). |
| `taxRegimeFullName` | string | no | length 1..150 | The full name of the SAT tax regime associated with your business in Mexico. |
| `cfdiUsageCode` | string | no | pattern `^[A-Z]{1,2}\d{2}$` | The SAT CFDI usage code that identifies the purpose of the invoice in Mexico (for example, `G01` for goods acquisition, `S01` for no tax effects). |

### MonacoAdditionalInfo

- Kind: structure
- Additional tax information associated with your TRN in Monaco.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `businessNumber` | string | yes | pattern `^[a-zA-Z0-9]{1,12}$` | The business number for the company in Monaco. Can be up to 12 alphanumeric characters. |

### NewZealandAdditionalInfo

- Kind: structure
- Contains additional tax information associated with your Tax Registration Number (TRN) in New Zealand, such as the Peppol ID used for electronic invoicing (e-invoicing).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `peppolId` | string | no | pattern `^[0-9]{13}$` | The Peppol ID used for electronic invoicing (e-invoicing) in New Zealand. Must be your 13-digit New Zealand Business Number (NZBN), without the `0088` scheme prefix. Only accepted when the `sector` is `Government`. |

### NorwayAdditionalInfo

- Kind: structure
- Contains additional tax information associated with your Tax Registration Number (TRN) in Norway, such as the tax registration number type and the Peppol ID used for electronic invoicing (e-invoicing).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taxRegistrationNumberType` | [NorwayTaxRegistrationNumberType](shapes-1.md#norwaytaxregistrationnumbertype) | no |  | Treated as TaxRegistrationNumber when absent. |
| `peppolId` | string | no | pattern `^[0-9]{9}$` | The Peppol ID used for electronic invoicing (e-invoicing) in Norway. Must be a valid 9-digit Norwegian Organisation Number, without the `0192` scheme prefix. |

### NorwayTaxRegistrationNumberType

- Kind: enum
- The tax registration number type in Norway.

| Value | Description |
|---|---|
| `TaxRegistrationNumber` | VAT registration number (MVA). |
| `LocalRegistrationNumber` | Norwegian Organisation Number of a non-VAT registered business. |

### PersonType

- Kind: enum

| Value | Description |
|---|---|
| `Legal Person` |  |
| `Physical Person` |  |
| `Business` |  |

### PhilippinesAdditionalInfo

- Kind: structure
- Additional tax information associated with your TRN in the Philippines.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isVatRegistered` | boolean | no |  | Indicates whether the account is VAT-registered with the Philippines Bureau of Internal Revenue (BIR). |

### PolandAdditionalInfo

- Kind: structure
- Additional tax information associated with your TRN in Poland.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `individualRegistrationNumber` | string | no | pattern `^([0-9]{10})$` | The individual tax registration number (NIP). Individual NIP is valid for other taxes excluding VAT purposes. |
| `isGroupVatEnabled` | boolean | no |  | True if your business is a member of a VAT group with a NIP active for VAT purposes. Otherwise, this is false. |
| `taxRegistrationNumberType` | [PolandTaxRegistrationNumberType](shapes-1.md#polandtaxregistrationnumbertype) | no |  | The tax registration number type. Valid values are `EUTaxRegistrationNumber`, `LocalTaxRegistrationNumber`, or `LocalRegistrationNumber`. |

### PolandTaxRegistrationNumberType

- Kind: enum

| Value | Description |
|---|---|
| `EUTaxRegistrationNumber` |  |
| `LocalTaxRegistrationNumber` |  |
| `LocalRegistrationNumber` |  |

### RegistrationType

- Kind: enum

| Value | Description |
|---|---|
| `Intra-EU` |  |
| `Local` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The exception thrown when the input doesn't have a resource associated to it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..1024; pattern `^[\s\S]*$`; sensitive |  |
| `errorCode` | string | yes | length 0..50; pattern `^[\s\S]*$` | 404 |

### RomaniaAdditionalInfo

- Kind: structure
- Additional tax information to specify for a TRN in Romania.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taxRegistrationNumberType` | [TaxRegistrationNumberType](shapes-1.md#taxregistrationnumbertype) | yes |  | The tax registration number type. The value can be `TaxRegistrationNumber` or `LocalRegistrationNumber`. |

### SaudiArabiaAdditionalInfo

- Kind: structure
- Additional tax information associated with your TRN in Saudi Arabia.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taxRegistrationNumberType` | [SaudiArabiaTaxRegistrationNumberType](shapes-1.md#saudiarabiataxregistrationnumbertype) | no |  | The tax registration number type. |

### SaudiArabiaTaxRegistrationNumberType

- Kind: enum

| Value | Description |
|---|---|
| `TaxRegistrationNumber` |  |
| `TaxIdentificationNumber` |  |
| `CommercialRegistrationNumber` |  |

### Sector

- Kind: enum

| Value | Description |
|---|---|
| `Business` |  |
| `Individual` |  |
| `Government` |  |

### SourceS3Location

- Kind: structure
- The Amazon S3 bucket in your account where your tax document is located.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucket` | string | yes | length 3..63; pattern `^(?=^.{3,63}$)(?!^(\d+\.)+\d+$)(^(([a-z0-9]\|[a-z0-9][a-z0-9\-]*[a-z0-9])\.)*([a-z0-9]\|[a-z0-9][a-z0-9\-]*[a-z0-9])$)$` | The name of your Amazon S3 bucket that your tax document is located. |
| `key` | string | yes | length 1..1024; pattern `^.*\S.*$` | The object key of your tax document object in Amazon S3. |

### SouthKoreaAdditionalInfo

- Kind: structure
- Additional tax information associated with your TRN in South Korea.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `businessRepresentativeName` | string | yes | length 1..200; pattern `^[0-9\u3130-\u318F\uAC00-\uD7AF,.( )-\\s]*$` | The business legal name based on the most recently uploaded tax registration certificate. |
| `lineOfBusiness` | string | yes | length 1..100; pattern `^[0-9\u3130-\u318F\uAC00-\uD7AF,.( )-\\s]*$` | Line of business based on the most recently uploaded tax registration certificate. |
| `itemOfBusiness` | string | yes | length 1..100; pattern `^[0-9\u3130-\u318F\uAC00-\uD7AF,.( )-\\s]*$` | Item of business based on the most recently uploaded tax registration certificate. |

### SpainAdditionalInfo

- Kind: structure
- Additional tax information associated with your TRN in Spain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registrationType` | [RegistrationType](shapes-1.md#registrationtype) | yes |  | The registration type in Spain. |

### SupplementalTaxRegistration

- Kind: structure
- Supplemental TRN details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registrationId` | string | yes | length 1..200; pattern `^(?!\s*$)[\s\S]+$` | The supplemental TRN unique identifier. |
| `registrationType` | [SupplementalTaxRegistrationType](shapes-1.md#supplementaltaxregistrationtype) | yes |  | Type of supplemental TRN. Currently, this can only be VAT. |
| `legalName` | string | yes | length 1..200; pattern `^(?!\s*$)[\s\S]+$` | The legal name associated with your TRN registration. |
| `address` | [Address](shapes-1.md#address) | yes |  |  |
| `authorityId` | string | yes | length 1..200; pattern `^[\s\S]*$` | Unique authority ID for the supplemental TRN. |
| `status` | [TaxRegistrationStatus](shapes-1.md#taxregistrationstatus) | yes |  | The status of your TRN. |

### SupplementalTaxRegistrationEntry

- Kind: structure
- The supplemental TRN information to provide when adding or updating a supplemental TRN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registrationId` | string | yes | length 1..200; pattern `^(?!\s*$)[\s\S]+$` | The supplemental TRN unique identifier. |
| `registrationType` | [SupplementalTaxRegistrationType](shapes-1.md#supplementaltaxregistrationtype) | yes |  | Type of supplemental TRN. Currently, this can only be VAT. |
| `legalName` | string | yes | length 1..200; pattern `^(?!\s*$)[\s\S]+$` | The legal name associated with your TRN registration. |
| `address` | [Address](shapes-1.md#address) | yes |  |  |

### SupplementalTaxRegistrationType

- Kind: enum

| Value | Description |
|---|---|
| `VAT` |  |

### TaxDocumentMetadata

- Kind: structure
- The metadata for your tax document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taxDocumentAccessToken` | string | yes | pattern `^[\s\S]*$` | The tax document access token, which contains information that the Tax Settings API uses to locate the tax document.<br>Note:<br>If you update your tax registration, the existing `taxDocumentAccessToken` won't be valid. To get the latest token, call the `GetTaxRegistration` or `ListTaxRegistrations` API operation. This token is valid for 24 hours. |
| `taxDocumentName` | string | yes | pattern `^[\s\S]*$` | The name of your tax document. |

### TaxExemption

- Kind: structure
- The tax exemption.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `authority` | [Authority](shapes-1.md#authority) | yes |  | The address domain associate with tax exemption. |
| `taxExemptionType` | [TaxExemptionType](shapes-1.md#taxexemptiontype) | yes |  | The tax exemption type. |
| `effectiveDate` | timestamp | no |  | The tax exemption effective date. |
| `expirationDate` | timestamp | no |  | The tax exemption expiration date. |
| `systemEffectiveDate` | timestamp | no |  | The tax exemption recording time in the `TaxSettings` system. |
| `status` | [EntityExemptionAccountStatus](shapes-1.md#entityexemptionaccountstatus) | no |  | The tax exemption status. |

### TaxExemptionDetails

- Kind: structure
- The tax exemption details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taxExemptions` | list<[TaxExemption](shapes-1.md#taxexemption)> | no |  | Tax exemptions. |
| `heritageObtainedDetails` | boolean | no |  | The indicator if the tax exemption is inherited from the consolidated billing family management account. |
| `heritageObtainedParentEntity` | string | no | length 1..200; pattern `^[\s\S]*$` | The consolidated billing family management account the tax exemption inherited from. |
| `heritageObtainedReason` | string | no | length 1..200; pattern `^[\s\S]*$` | The reason of the heritage inheritance. |

### TaxExemptionType

- Kind: structure
- The tax exemption type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `displayName` | string | no | length 0..50; pattern `^[\s\S]*$` | The tax exemption's type display name. |
| `description` | string | no | length 1..200; pattern `^[\s\S]*$` | The tax exemption's type description. |
| `applicableJurisdictions` | list<[Authority](shapes-1.md#authority)> | no |  | The tax exemption's applicable jurisdictions. |

### TaxInheritanceDetails

- Kind: structure
- Tax inheritance information associated with the account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `parentEntityId` | string | no | length 12..12; pattern `^\d+$` | Tax inheritance parent account information associated with the account. |
| `inheritanceObtainedReason` | string | no | pattern `^[\s\S]*$` | Tax inheritance reason information associated with the account. |

### TaxRegistration

- Kind: structure
- Your TRN information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registrationId` | string | yes | length 1..200; pattern `^(?!\s*$)[\s\S]+$` | Your tax registration unique identifier. |
| `registrationType` | [TaxRegistrationType](shapes-1.md#taxregistrationtype) | yes |  | Type of your tax registration. |
| `legalName` | string | yes | length 1..200; pattern `^(?!\s*$)[\s\S]+$` | The legal name associated with your TRN registration. |
| `status` | [TaxRegistrationStatus](shapes-1.md#taxregistrationstatus) | yes |  | The status of your TRN. This can be either `Verified`, `Pending`, `Deleted`, or `Rejected`. If the status is `Rejected`, see `statusReason` for the reason. |
| `sector` | [Sector](shapes-1.md#sector) | no |  | The industry that describes your business. For business-to-business (B2B) customers, specify Business. For business-to-consumer (B2C) customers, specify Individual. For business-to-government (B2G), specify Government. Note that certain values may not applicable for the request country. Please refer to country specific information in API document. |
| `taxDocumentMetadatas` | list<[TaxDocumentMetadata](shapes-1.md#taxdocumentmetadata)> | no | length 1..5 | The metadata for your tax document. |
| `certifiedEmailId` | string | no | pattern `^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,20}$` | The email address to receive VAT invoices. |
| `additionalTaxInformation` | [AdditionalInfoResponse](shapes-1.md#additionalinforesponse) | no |  | Additional tax information associated with your TRN. |
| `statusReason` | [TaxRegistrationStatusReason](shapes-1.md#taxregistrationstatusreason) | no |  | The reason that your TRN was rejected. This is returned only when `status` is `Rejected`. |
| `legalAddress` | [Address](shapes-1.md#address) | yes |  | The legal address associated with your TRN registration. |

### TaxRegistrationDocFile

- Kind: structure
- The tax registration document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fileName` | string | yes | pattern `^[\s\S]*$` | The tax registration document name. |
| `fileContent` | blob | yes | length 1..5242880 | The tax registration document content. |

### TaxRegistrationDocument

- Kind: structure
- Tax registration document information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Location` | [SourceS3Location](shapes-1.md#sources3location) | no |  | The Amazon S3 location where your tax registration document is stored. |
| `file` | [TaxRegistrationDocFile](shapes-1.md#taxregistrationdocfile) | no |  | The tax registration document. |

### TaxRegistrationEntry

- Kind: structure
- The TRN information you provide when you add a new TRN, or update.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registrationId` | string | yes | length 1..200; pattern `^(?!\s*$)[\s\S]+$` | Your tax registration unique identifier. |
| `registrationType` | [TaxRegistrationType](shapes-1.md#taxregistrationtype) | yes |  | Your tax registration type. This can be either `VAT` or `GST`. |
| `legalName` | string | no | length 1..200; pattern `^(?!\s*$)[\s\S]+$` | The legal name associated with your TRN.<br>Note:<br>If you're setting a TRN in Brazil, you don't need to specify the legal name. For TRNs in other countries, you must specify the legal name. |
| `legalAddress` | [Address](shapes-1.md#address) | no |  | The legal address associated with your TRN.<br>Note:<br>If you're setting a TRN in Brazil for the CNPJ tax type, you don't need to specify the legal address.<br>For TRNs in other countries and for CPF tax types Brazil, you must specify the legal address. |
| `sector` | [Sector](shapes-1.md#sector) | no |  | The industry that describes your business. For business-to-business (B2B) customers, specify Business. For business-to-consumer (B2C) customers, specify Individual. For business-to-government (B2G), specify Government.Note that certain values may not applicable for the request country. Please refer to country specific information in API document. |
| `additionalTaxInformation` | [AdditionalInfoRequest](shapes-1.md#additionalinforequest) | no |  | Additional tax information associated with your TRN. You only need to specify this parameter if Amazon Web Services collects any additional information for your country within AdditionalInfoRequest. |
| `verificationDetails` | [VerificationDetails](shapes-1.md#verificationdetails) | no |  | Additional details needed to verify your TRN information in Brazil. You only need to specify this parameter when you set a TRN in Brazil that is the CPF tax type.<br>Note:<br>Don't specify this parameter to set a TRN in Brazil of the CNPJ tax type or to set a TRN for another country. |
| `certifiedEmailId` | string | no | pattern `^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,20}$` | The email address to receive VAT invoices. |

### TaxRegistrationNumberType

- Kind: enum

| Value | Description |
|---|---|
| `TaxRegistrationNumber` |  |
| `LocalRegistrationNumber` |  |

### TaxRegistrationStatus

- Kind: enum

| Value | Description |
|---|---|
| `Verified` |  |
| `Pending` |  |
| `Deleted` |  |
| `Rejected` |  |

### TaxRegistrationStatusReason

- Kind: structure
- The reason that a tax registration was rejected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no | pattern `^[\s\S]*$` | A code that identifies the rejection reason (for example, `NIT_MISMATCH` or `ENCRYPTED_PDF`). If the reason isn't recognized, the value is `OTHER`. New codes might be added in the future. |
| `message` | string | no | pattern `^[\s\S]*$` | A description of the rejection reason in English. |

### TaxRegistrationType

- Kind: enum

| Value | Description |
|---|---|
| `VAT` |  |
| `GST` |  |
| `CPF` |  |
| `CNPJ` |  |
| `SST` |  |
| `TIN` |  |
| `NRIC` |  |
| `PAN` |  |
| `NIP` |  |
| `CUIT` |  |
| `CDI` |  |
| `RUT` |  |
| `NIE` |  |
| `CI` |  |

### TaxRegistrationWithJurisdiction

- Kind: structure
- Your TRN information with jurisdiction details. This doesn't contain the full legal address associated with the TRN information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `registrationId` | string | yes | length 1..200; pattern `^(?!\s*$)[\s\S]+$` | Your tax registration unique identifier. |
| `registrationType` | [TaxRegistrationType](shapes-1.md#taxregistrationtype) | yes |  | The type of your tax registration. This can be either `VAT` or `GST`. |
| `legalName` | string | yes | length 1..200; pattern `^(?!\s*$)[\s\S]+$` | The legal name associated with your TRN information. |
| `status` | [TaxRegistrationStatus](shapes-1.md#taxregistrationstatus) | yes |  | The status of your TRN. This can be either `Verified`, `Pending`, `Deleted`, or `Rejected`. If the status is `Rejected`, see `statusReason` for the reason. |
| `sector` | [Sector](shapes-1.md#sector) | no |  | The industry that describes your business. For business-to-business (B2B) customers, specify Business. For business-to-consumer (B2C) customers, specify Individual. For business-to-government (B2G), specify Government.Note that certain values may not applicable for the request country. Please refer to country specific information in API document. |
| `taxDocumentMetadatas` | list<[TaxDocumentMetadata](shapes-1.md#taxdocumentmetadata)> | no | length 1..5 | The metadata for your tax document. |
| `certifiedEmailId` | string | no | pattern `^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,20}$` | The email address to receive VAT invoices. |
| `additionalTaxInformation` | [AdditionalInfoResponse](shapes-1.md#additionalinforesponse) | no |  | Additional tax information associated with your TRN. |
| `statusReason` | [TaxRegistrationStatusReason](shapes-1.md#taxregistrationstatusreason) | no |  | The reason that your TRN was rejected. This is returned only when `status` is `Rejected`. |
| `jurisdiction` | [Jurisdiction](shapes-1.md#jurisdiction) | yes |  | The jurisdiction associated with your TRN information. |

### TurkeyAdditionalInfo

- Kind: structure
- Additional tax information associated with your TRN in Turkey.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taxOffice` | string | no | pattern `^[\s\S]*$` | The tax office where you're registered. You can enter this information as a string. The Tax Settings API will add this information to your invoice. This parameter is required for business-to-business (B2B) and business-to-government customers. It's not required for business-to-consumer (B2C) customers. |
| `kepEmailId` | string | no | pattern `^[\s\S]*$` | The Registered Electronic Mail (REM) that is used to send notarized communication. This parameter is optional for business-to-business (B2B) and business-to-government (B2G) customers. It's not required for business-to-consumer (B2C) customers. |
| `secondaryTaxId` | string | no | pattern `^([0-9]{10})$` | Secondary tax ID (“harcama birimi VKN”si”). If one isn't provided, we will use your VKN as the secondary ID. |
| `industries` | [Industries](shapes-1.md#industries) | no |  | The industry information that tells the Tax Settings API if you're subject to additional withholding taxes. This information required for business-to-business (B2B) customers. This information is conditionally mandatory for B2B customers who are subject to KDV tax. |

### UaeTaxRegistrationNumberType

- Kind: enum

| Value | Description |
|---|---|
| `VATTaxRegistrationNumber` |  |
| `LocalTaxRegistrationNumber` | Corporate Income Tax (CIT). |

### UkraineAdditionalInfo

- Kind: structure
- Additional tax information associated with your TRN in Ukraine.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ukraineTrnType` | [UkraineTrnType](shapes-1.md#ukrainetrntype) | yes |  | The tax registration type. |

### UkraineTrnType

- Kind: enum

| Value | Description |
|---|---|
| `Business` |  |
| `Individual` |  |

### UnitedArabEmiratesAdditionalInfo

- Kind: structure
- Contains additional tax information associated with your Tax Registration Number (TRN) in the United Arab Emirates, such as the TRN type and the Peppol ID used for electronic invoicing (e-invoicing).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taxRegistrationNumberType` | [UaeTaxRegistrationNumberType](shapes-1.md#uaetaxregistrationnumbertype) | no |  | The type of your TRN in the United Arab Emirates. Valid values are `VATTaxRegistrationNumber` and `LocalTaxRegistrationNumber` (Corporate Tax). This field must be provided. |
| `peppolId` | string | no | pattern `^[0-9]{10}$` | The Peppol ID used for electronic invoicing (e-invoicing) in the United Arab Emirates. Optional. Must be a 10-digit number. |
| `tradeLicenseNumber` | string | no | pattern `^[0-9]{10}$` | Your trade license number in the United Arab Emirates. Optional. Must be a 10-digit number. |
| `emiratesId` | string | no | pattern `^784-[0-9]{4}-[0-9]{7}-[0-9]$` | Your Emirates ID. Optional. Must be in the format `784-YYYY-NNNNNNN-N`. |

### UzbekistanAdditionalInfo

- Kind: structure
- Additional tax information to specify for a TRN in Uzbekistan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taxRegistrationNumberType` | [UzbekistanTaxRegistrationNumberType](shapes-1.md#uzbekistantaxregistrationnumbertype) | no |  | The tax registration number type. The tax registration number type valid values are `Business` and `Individual`. |
| `vatRegistrationNumber` | string | no | pattern `^[0-9]{12}$` | The unique 12-digit number issued to identify VAT-registered identities in Uzbekistan. |

### UzbekistanTaxRegistrationNumberType

- Kind: enum

| Value | Description |
|---|---|
| `Business` |  |
| `Individual` |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The exception when the input doesn't pass validation for at least one of the input parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..1024; pattern `^[\s\S]*$`; sensitive |  |
| `errorCode` | [ValidationExceptionErrorCode](shapes-1.md#validationexceptionerrorcode) | yes |  | 400 |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | 400 |

### ValidationExceptionErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `MalformedToken` |  |
| `ExpiredToken` |  |
| `InvalidToken` |  |
| `FieldValidationFailed` |  |
| `MissingInput` |  |
| `NonIndiaCustomerCanNotSetPAN` |  |
| `GSTExistenceBlockSetPAN` |  |

### ValidationExceptionField

- Kind: structure
- The information about the specified parameter in the request that caused an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | pattern `^(?!\s*$)[\s\S]+$` | The name of the parameter that caused a `ValidationException` error. |

### VerificationDetails

- Kind: structure
- Required information to verify your TRN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dateOfBirth` | string | no | length 10..10; pattern `^(\d{4}-(0[0-9]\|1[0-2])-([0-2][0-9]\|3[0-1]))$` | Date of birth to verify your submitted TRN. Use the `YYYY-MM-DD` format. |
| `taxRegistrationDocuments` | list<[TaxRegistrationDocument](shapes-1.md#taxregistrationdocument)> | no | length 1..5 | The tax registration document, which is required for specific countries such as Bangladesh, Kenya, South Korea and Spain. |

### VietnamAdditionalInfo

- Kind: structure
- Additional tax information to specify for a TRN in Vietnam.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enterpriseIdentificationNumber` | string | no | pattern `^(\d{10}\|(\d{10}-\d{3}))$` | The enterprise identification number for tax registration. Required when `vatCreditMethod` is `true`; must not be specified when it is `false`. |
| `electronicTransactionCodeNumber` | string | no | pattern `^\d{17}$` | The electronic transaction code number on the tax return document. Required when `vatCreditMethod` is `true`; must not be specified when it is `false`. |
| `paymentVoucherNumber` | string | no | pattern `^(\d{17}\|\d{20}\|[A-Za-z]{3}\d{13}\|(?=[^A-Za-z]*[A-Za-z][^A-Za-z]*$)[0-9A-Za-z]{17})$` | The payment voucher number on the tax return payment document. Required when `vatCreditMethod` is `true`; must not be specified when it is `false`. |
| `paymentVoucherNumberDate` | string | no | pattern `^(\d{4}-(0[0-9]\|1[0-2])-([0-2][0-9]\|3[0-1]))$` | The date on the tax return payment document. Required when `vatCreditMethod` is `true`; must not be specified when it is `false`. |
| `vatCreditMethod` | boolean | no |  | Whether your business applies the VAT credit method in Vietnam. Specify `true` for a business (sector `Business`) or `false` for an individual (sector `Individual`). |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/taxsettings/service/2018-05-10/taxsettings-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
