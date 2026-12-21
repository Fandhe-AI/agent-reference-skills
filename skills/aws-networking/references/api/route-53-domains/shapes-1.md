---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route-53-domains/service/2014-05-15/route-53-domains-2014-05-15.json
---

# Amazon Route 53 Domains data types (route-53-domains)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `route-53-domains`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route-53-domains/service/2014-05-15/route-53-domains-2014-05-15.json#L2772-L2782 (shape `DomainTransferability`, lines 2772-2782 of the model file, verbatim):

```json
    "com.amazonaws.route53domains#DomainTransferability": {
      "type": "structure",
      "members": {
        "Transferable": {
          "target": "com.amazonaws.route53domains#Transferable"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>A complex type that contains information about whether the specified domain can be\n\t\t\ttransferred to Route 53.</p>"
      }
    },
```

## Options / Props

### BillingRecord

- Kind: structure
- Information for one billing record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | no | length 0..255 | The name of the domain that the billing record applies to. If the domain name contains characters other than a-z, 0-9, and - (hyphen), such as an internationalized domain name, then this value is in Punycode. For more information, see [DNS Domain Name Format](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/DomainNameFormat.html) in the Amazon Route 53 Developer Guide. |
| `Operation` | [OperationType](shapes-1.md#operationtype) | no |  | The operation that you were charged for. |
| `InvoiceId` | string | no |  | Deprecated property. This field is retained in report structure for backwards compatibility, but will appear blank. |
| `BillDate` | timestamp | no |  | The date that the operation was billed, in Unix format. |
| `Price` | double | no | range 0.0..; model default `0` | The price that you were charged for the operation, in US dollars.<br>Example value: 12.0 |

### Consent

- Kind: structure
- The maximum amount that you agree to pay for an operation, and the currency for that amount.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxPrice` | double | yes | range 0.0..2000000000.0; model default `0` | The maximum amount that you agree to accept. |
| `Currency` | string | yes | length 3..3 | The currency for the `MaxPrice`. |

### ContactDetail

- Kind: structure
- ContactDetail includes the following elements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FirstName` | string | no | length 0..255; sensitive | First name of contact. |
| `LastName` | string | no | length 0..255; sensitive | Last name of contact. |
| `ContactType` | [ContactType](shapes-1.md#contacttype) | no |  | Indicates whether the contact is a person, company, association, or public organization. Note the following:<br>- If you specify a value other than `PERSON`, you must also specify a value for `OrganizationName`.<br>- For some TLDs, the privacy protection available depends on the value that you specify for `Contact Type`. For the privacy protection settings for your TLD, see [Domains that You Can Register with Amazon Route 53](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/registrar-tld-list.html) in the Amazon Route 53 Developer Guide<br>- For .es domains, the value of `ContactType` must be `PERSON` for all three contacts. |
| `OrganizationName` | string | no | length 0..255; sensitive | Name of the organization for contact types other than `PERSON`. |
| `AddressLine1` | string | no | length 0..255; sensitive | First line of the contact's address. |
| `AddressLine2` | string | no | length 0..255; sensitive | Second line of contact's address, if any. |
| `City` | string | no | length 0..255; sensitive | The city of the contact's address. |
| `State` | string | no | length 0..255; sensitive | The state or province of the contact's city. |
| `CountryCode` | [CountryCode](shapes-1.md#countrycode) | no | sensitive | Code for the country of the contact's address. |
| `ZipCode` | string | no | length 0..255; sensitive | The zip or postal code of the contact's address. |
| `PhoneNumber` | string | no | length 0..30; sensitive | The phone number of the contact.<br>Constraints: Phone number must be specified in the format "+[country dialing code].[number including any area code>]". For example, a US phone number might appear as `"+1.1234567890"`. |
| `Email` | string | no | length 0..254; sensitive | Email address of the contact. |
| `Fax` | string | no | length 0..30; sensitive | Fax number of the contact.<br>Constraints: Phone number must be specified in the format "+[country dialing code].[number including any area code]". For example, a US phone number might appear as `"+1.1234567890"`. |
| `ExtraParams` | list<[ExtraParam](shapes-1.md#extraparam)> | no |  | A list of name-value pairs for parameters required by certain top-level domains. |

### ContactType

- Kind: enum

| Value | Description |
|---|---|
| `PERSON` |  |
| `COMPANY` |  |
| `ASSOCIATION` |  |
| `PUBLIC_BODY` |  |
| `RESELLER` |  |

### CountryCode

- Kind: enum

| Value | Description |
|---|---|
| `AC` |  |
| `AD` |  |
| `AE` |  |
| `AF` |  |
| `AG` |  |
| `AI` |  |
| `AL` |  |
| `AM` |  |
| `AN` |  |
| `AO` |  |
| `AQ` |  |
| `AR` |  |
| `AS` |  |
| `AT` |  |
| `AU` |  |
| `AW` |  |
| `AX` |  |
| `AZ` |  |
| `BA` |  |
| `BB` |  |
| `BD` |  |
| `BE` |  |
| `BF` |  |
| `BG` |  |
| `BH` |  |
| `BI` |  |
| `BJ` |  |
| `BL` |  |
| `BM` |  |
| `BN` |  |
| `BO` |  |
| `BQ` |  |
| `BR` |  |
| `BS` |  |
| `BT` |  |
| `BV` |  |
| `BW` |  |
| `BY` |  |
| `BZ` |  |
| `CA` |  |
| `CC` |  |
| `CD` |  |
| `CF` |  |
| `CG` |  |
| `CH` |  |
| `CI` |  |
| `CK` |  |
| `CL` |  |
| `CM` |  |
| `CN` |  |
| `CO` |  |
| `CR` |  |
| `CU` |  |
| `CV` |  |
| `CW` |  |
| `CX` |  |
| `CY` |  |
| `CZ` |  |
| `DE` |  |
| `DJ` |  |
| `DK` |  |
| `DM` |  |
| `DO` |  |
| `DZ` |  |
| `EC` |  |
| `EE` |  |
| `EG` |  |
| `EH` |  |
| `ER` |  |
| `ES` |  |
| `ET` |  |
| `FI` |  |
| `FJ` |  |
| `FK` |  |
| `FM` |  |
| `FO` |  |
| `FR` |  |
| `GA` |  |
| `GB` |  |
| `GD` |  |
| `GE` |  |
| `GF` |  |
| `GG` |  |
| `GH` |  |
| `GI` |  |
| `GL` |  |
| `GM` |  |
| `GN` |  |
| `GP` |  |
| `GQ` |  |
| `GR` |  |
| `GS` |  |
| `GT` |  |
| `GU` |  |
| `GW` |  |
| `GY` |  |
| `HK` |  |
| `HM` |  |
| `HN` |  |
| `HR` |  |
| `HT` |  |
| `HU` |  |
| `ID` |  |
| `IE` |  |
| `IL` |  |
| `IM` |  |
| `IN` |  |
| `IO` |  |
| `IQ` |  |
| `IR` |  |
| `IS` |  |
| `IT` |  |
| `JE` |  |
| `JM` |  |
| `JO` |  |
| `JP` |  |
| `KE` |  |
| `KG` |  |
| `KH` |  |
| `KI` |  |
| `KM` |  |
| `KN` |  |
| `KP` |  |
| `KR` |  |
| `KW` |  |
| `KY` |  |
| `KZ` |  |
| `LA` |  |
| `LB` |  |
| `LC` |  |
| `LI` |  |
| `LK` |  |
| `LR` |  |
| `LS` |  |
| `LT` |  |
| `LU` |  |
| `LV` |  |
| `LY` |  |
| `MA` |  |
| `MC` |  |
| `MD` |  |
| `ME` |  |
| `MF` |  |
| `MG` |  |
| `MH` |  |
| `MK` |  |
| `ML` |  |
| `MM` |  |
| `MN` |  |
| `MO` |  |
| `MP` |  |
| `MQ` |  |
| `MR` |  |
| `MS` |  |
| `MT` |  |
| `MU` |  |
| `MV` |  |
| `MW` |  |
| `MX` |  |
| `MY` |  |
| `MZ` |  |
| `NA` |  |
| `NC` |  |
| `NE` |  |
| `NF` |  |
| `NG` |  |
| `NI` |  |
| `NL` |  |
| `NO` |  |
| `NP` |  |
| `NR` |  |
| `NU` |  |
| `NZ` |  |
| `OM` |  |
| `PA` |  |
| `PE` |  |
| `PF` |  |
| `PG` |  |
| `PH` |  |
| `PK` |  |
| `PL` |  |
| `PM` |  |
| `PN` |  |
| `PR` |  |
| `PS` |  |
| `PT` |  |
| `PW` |  |
| `PY` |  |
| `QA` |  |
| `RE` |  |
| `RO` |  |
| `RS` |  |
| `RU` |  |
| `RW` |  |
| `SA` |  |
| `SB` |  |
| `SC` |  |
| `SD` |  |
| `SE` |  |
| `SG` |  |
| `SH` |  |
| `SI` |  |
| `SJ` |  |
| `SK` |  |
| `SL` |  |
| `SM` |  |
| `SN` |  |
| `SO` |  |
| `SR` |  |
| `SS` |  |
| `ST` |  |
| `SV` |  |
| `SX` |  |
| `SY` |  |
| `SZ` |  |
| `TC` |  |
| `TD` |  |
| `TF` |  |
| `TG` |  |
| `TH` |  |
| `TJ` |  |
| `TK` |  |
| `TL` |  |
| `TM` |  |
| `TN` |  |
| `TO` |  |
| `TP` |  |
| `TR` |  |
| `TT` |  |
| `TV` |  |
| `TW` |  |
| `TZ` |  |
| `UA` |  |
| `UG` |  |
| `US` |  |
| `UY` |  |
| `UZ` |  |
| `VA` |  |
| `VC` |  |
| `VE` |  |
| `VG` |  |
| `VI` |  |
| `VN` |  |
| `VU` |  |
| `WF` |  |
| `WS` |  |
| `YE` |  |
| `YT` |  |
| `ZA` |  |
| `ZM` |  |
| `ZW` |  |

### DnssecKey

- Kind: structure
- Information about the DNSSEC key.<br>You get this from your DNS provider and then give it to Route 53 (by using [AssociateDelegationSignerToDomain](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_AssociateDelegationSignerToDomain.html)) to pass it to the registry to establish the chain of trust.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Algorithm` | integer | no |  | The number of the public key’s cryptographic algorithm according to an [IANA](https://www.iana.org/assignments/dns-sec-alg-numbers/dns-sec-alg-numbers.xml) assignment.<br>If Route 53 is your DNS service, set this to 13.<br>For more information about enabling DNSSEC signing, see [Enabling DNSSEC signing and establishing a chain of trust](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-configuring-dnssec-enable-signing.html). |
| `Flags` | integer | no | deprecated: The DnssecKey response no longer returns the flags. | The DNSKEY flags that indicate the key type. This field is deprecated; the `DnssecKey` response no longer returns the flags. |
| `PublicKey` | string | no | length 0..32768; deprecated: The DnssecKey response no longer returns the public key. | The base64-encoded public key of the key pair. This field is deprecated; the `DnssecKey` response no longer returns the public key. |
| `DigestType` | integer | no |  | The number of the DS digest algorithm according to an IANA assignment.<br>For more information, see [IANA](https://www.iana.org/assignments/ds-rr-types/ds-rr-types.xhtml) for DNSSEC Delegation Signer (DS) Resource Record (RR) Type Digest Algorithms. |
| `Digest` | string | no |  | The delegation signer digest.<br>Digest is calculated from the public key provided using specified digest algorithm and this digest is the actual value returned from the registry nameservers as the value of DS records. |
| `KeyTag` | integer | no |  | A numeric identification of the DNSKEY record referred to by this DS record. |
| `Id` | string | no |  | An ID assigned to each DS record created by [AssociateDelegationSignerToDomain](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_AssociateDelegationSignerToDomain.html). |

### DnssecLimitExceeded

- Kind: structure (error, client, HTTP 400)
- This error is returned if you call `AssociateDelegationSignerToDomain` when the specified domain has reached the maximum number of DS records. You can't add any additional DS records unless you delete an existing one first.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DnssecSigningAttributes

- Kind: structure
- Information about a delegation signer (DS) record that was created in the registry by [AssociateDelegationSignerToDomain](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_AssociateDelegationSignerToDomain.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Algorithm` | integer | no |  | Algorithm which was used to generate the digest from the public key. |
| `Flags` | integer | no |  | Defines the type of key. It can be either a KSK (key-signing-key, value 257) or ZSK (zone-signing-key, value 256). Using KSK is always encouraged. Only use ZSK if your DNS provider isn't Route 53 and you don’t have KSK available.<br>If you have KSK and ZSK keys, always use KSK to create a delegations signer (DS) record. If you have ZSK keys only – use ZSK to create a DS record. |
| `PublicKey` | string | no | length 0..32768 | The base64-encoded public key part of the key pair that is passed to the registry. |

### DomainAvailability

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `AVAILABLE_RESERVED` |  |
| `AVAILABLE_PREORDER` |  |
| `UNAVAILABLE` |  |
| `UNAVAILABLE_PREMIUM` |  |
| `UNAVAILABLE_RESTRICTED` |  |
| `RESERVED` |  |
| `DONT_KNOW` |  |
| `INVALID_NAME_FOR_TLD` |  |
| `PENDING` |  |

### DomainLimitExceeded

- Kind: structure (error, client, HTTP 400)
- The number of domains has exceeded the allowed threshold for the account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The number of domains has exceeded the allowed threshold for the account. |

### DomainPrice

- Kind: structure
- Information about the prices associated with a TLD or a domain name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..255 | The TLD or domain name that the prices apply to. |
| `RegistrationPrice` | [PriceWithCurrency](shapes-1.md#pricewithcurrency) | no |  | The price for domain registration with Route 53. |
| `TransferPrice` | [PriceWithCurrency](shapes-1.md#pricewithcurrency) | no |  | The price for transferring the domain registration to Route 53. |
| `RenewalPrice` | [PriceWithCurrency](shapes-1.md#pricewithcurrency) | no |  | The price for renewing domain registration with Route 53. |
| `ChangeOwnershipPrice` | [PriceWithCurrency](shapes-1.md#pricewithcurrency) | no |  | The price for changing domain ownership. |
| `RestorationPrice` | [PriceWithCurrency](shapes-1.md#pricewithcurrency) | no |  | The price for restoring the domain with Route 53. |

### DomainSuggestion

- Kind: structure
- Information about one suggested domain name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | no | length 0..255 | A suggested domain name. |
| `Availability` | string | no |  | Specifies whether the domain name is available for registering. This element is populated only if you specified `true` for `OnlyAvailable` in the request.<br>Note:<br>You can register only the domains that are designated as `AVAILABLE`.<br>Valid values:<br>AVAILABLE<br>The domain name is available.<br>AVAILABLE_RESERVED<br>The domain name is reserved under specific conditions.<br>AVAILABLE_PREORDER<br>The domain name is available and can be preordered.<br>DONT_KNOW<br>The TLD registry didn't reply with a definitive answer about whether the domain name is available. Route 53 can return this response for a variety of reasons, for example, the registry is performing maintenance. Try again later.<br>PENDING<br>The TLD registry didn't return a response in the expected amount of time. When the response is delayed, it usually takes just a few extra seconds. You can resubmit the request immediately.<br>RESERVED<br>The domain name has been reserved for another person or organization.<br>UNAVAILABLE<br>The domain name is not available.<br>UNAVAILABLE_PREMIUM<br>The domain name is not available.<br>UNAVAILABLE_RESTRICTED<br>The domain name is forbidden. |
| `Price` | [PriceWithCurrency](shapes-1.md#pricewithcurrency) | no |  | The price to register the suggested domain name, in the currency that `Currency` specifies. This element is populated only if you specified `true` for `OnlyAvailable` in the request. |

### DomainSummary

- Kind: structure
- Summary information about one domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | no | length 0..255 | The name of the domain that the summary information applies to. |
| `AutoRenew` | boolean | no |  | Indicates whether the domain is automatically renewed upon expiration. |
| `TransferLock` | boolean | no |  | Indicates whether a domain is locked from unauthorized transfer to another party. |
| `Expiry` | timestamp | no |  | Expiration date of the domain in Unix time format and Coordinated Universal Time (UTC). |

### DomainTransferability

- Kind: structure
- A complex type that contains information about whether the specified domain can be transferred to Route 53.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Transferable` | [Transferable](shapes-1.md#transferable) | no |  |  |

### DuplicateRequest

- Kind: structure (error, client, HTTP 400)
- The request is already in progress for the domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `requestId` | string | no |  | ID of the request operation. |
| `message` | string | no |  | The request is already in progress for the domain. |

### ExtraParam

- Kind: structure
- ExtraParam includes the following elements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [ExtraParamName](shapes-1.md#extraparamname) | yes |  | The name of an additional parameter that is required by a top-level domain. Here are the top-level domains that require additional parameters and the names of the parameters that they require:<br>.au, .com.au, and .net.au<br>- `AU_REGISTRANT_NAME`<br>- `AU_ID_NUMBER`<br>- `AU_ID_TYPE`<br>Valid values include the following:<br>- `ABN` (Australian business number)<br>- `ACN` (Australian company number)<br>- `TM` (Trademark number)<br>- `AU_ELIGIBILITY_TYPE`<br>Valid values include the following:<br>- CHARITABLE_TRUST (Charitable trust)<br>- CHARITY (Charity)<br>- CHILD_CARE_CENTRE (Child care centre)<br>- CLUB (Club)<br>- COMMERCIAL_STATUTORY_BODY (Commercial statutory body)<br>- COMMONWEALTH_ENTITY (Commonwealth entity)<br>- COMPANY (Company)<br>- COMPANY_LIMITED_BY_GUARANTEE (Company limited by guarantee)<br>- EDUCATIONAL_INSTITUTION (Educational institution)<br>- GOVERNMENT_SCHOOL (Government school)<br>- HIGHER_EDUCATION_INSTITUTION (Higher education institution)<br>- INCORPORATED_ASSOCIATION (Incorporated association)<br>- INDIGENOUS_CORPORATION (Indigenous corporation)<br>- INDUSTRY_BODY (Industry body)<br>- INDUSTRY_ORGANISATION (Industry association)<br>- NATIONAL_BODY (National body)<br>- NON_DISTRIBUTING_COOPERATIVE (Non-distributing cooperative)<br>- NON_GOVERNMENT_SCHOOL (Non-government school)<br>- NON_PROFIT_ORGANISATION (Non-profit organisation)<br>- NON_TRADING_COOPERATIVE (Non-trading cooperative)<br>- NOT_FOR_PROFIT_COMMUNITY_GROUP (Not-for-profit community group)<br>- PARTNERSHIP (Partnership)<br>- PEAK_STATE_TERRITORY_BODY (Peak state/territory body)<br>- PENDING_TM_OWNER (Pending TM owner)<br>- POLITICAL_PARTY (Political party)<br>- PRESCHOOL (Pre-school)<br>- PUBLIC_PRIVATE_ANCILLARY_FUND (Public/private ancillary fund)<br>- REGISTERED_BUSINESS (Registered business)<br>- REGISTERED_ORGANISATION (Registered organisation)<br>- REGISTRABLE_BODY (Registrable body)<br>- RESEARCH_ORGANISATION (Research organisation)<br>- STATUTORY_BODY (Statutory body)<br>- TRADE_UNION (Trade union)<br>- TRADEMARK_OWNER (Trademark owner)<br>- TRADING_COOPERATIVE (Trading cooperative)<br>- TRAINING_ORGANISATION (Training organisation)<br>- TRUST (Trust)<br>- UNINCORPORATED_ASSOCIATION (Unincorporated association)<br>- EDUCATION_AND_CARE_SERVICES_CHILDCARE (Education and care services (child care))<br>- GOVERNMENT_BODY (Government body)<br>- PROVIDER_OF_NON_ACCREDITED_TRAINING (Provider of non-accredited training)<br>- RELIGIOUS_CHURCH_GROUP (Religious/church group)<br>- SOLE_TRADER (Sole trader)<br>- `AU_POLICY_REASON`<br>Valid values include the following:<br>- `POLICY_REASON_1`<br>`POLICY_REASON_2`<br>.ca<br>- `BRAND_NUMBER`<br>- `CA_BUSINESS_ENTITY_TYPE`<br>Valid values include the following:<br>- `BANK` (Bank)<br>- `COMMERCIAL_COMPANY` (Commercial company)<br>- `COMPANY` (Company)<br>- `COOPERATION` (Cooperation)<br>- `COOPERATIVE` (Cooperative)<br>- `COOPRIX` (Cooprix)<br>- `CORP` (Corporation)<br>- `CREDIT_UNION` (Credit union)<br>- `FOMIA` (Federation of mutual insurance associations)<br>- `INC` (Incorporated)<br>- `LTD` (Limited)<br>- `LTEE` (Limitée)<br>- `LLC` (Limited liability corporation)<br>- `LLP` (Limited liability partnership)<br>- `LTE` (Lte.)<br>- `MBA` (Mutual benefit association)<br>- `MIC` (Mutual insurance company)<br>- `NFP` (Not-for-profit corporation)<br>- `SA` (S.A.)<br>- `SAVINGS_COMPANY` (Savings company)<br>- `SAVINGS_UNION` (Savings union)<br>- `SARL` (Société à responsabilité limitée)<br>- `TRUST` (Trust)<br>- `ULC` (Unlimited liability corporation)<br>- `CA_LEGAL_TYPE`<br>When `ContactType` is `PERSON`, valid values include the following:<br>- `ABO` (Aboriginal Peoples indigenous to Canada)<br>- `CCT` (Canadian citizen)<br>- `LGR` (Legal Representative of a Canadian Citizen or Permanent Resident)<br>- `RES` (Permanent resident of Canada)<br>When `ContactType` is a value other than `PERSON`, valid values include the following:<br>- `ASS` (Canadian unincorporated association)<br>- `CCO` (Canadian corporation)<br>- `EDU` (Canadian educational institution)<br>- `GOV` (Government or government entity in Canada)<br>- `HOP` (Canadian Hospital)<br>- `INB` (Indian Band recognized by the Indian Act of Canada)<br>- `LAM` (Canadian Library, Archive, or Museum)<br>- `MAJ` (Her/His Majesty the Queen/King)<br>- `OMK` (Official mark registered in Canada)<br>- `PLT` (Canadian Political Party)<br>- `PRT` (Partnership Registered in Canada)<br>- `TDM` (Trademark registered in Canada)<br>- `TRD` (Canadian Trade Union)<br>- `TRS` (Trust established in Canada)<br>.es<br>- `ES_IDENTIFICATION`<br>The value of `ES_IDENTIFICATION` depends on the following values:<br>- The value of `ES_LEGAL_FORM`<br>- The value of `ES_IDENTIFICATION_TYPE`<br>If `ES_LEGAL_FORM` is any value other than `INDIVIDUAL`:<br>- Specify 1 letter + 8 numbers (CIF [Certificado de Identificación Fiscal])<br>- Example: B12345678<br>If `ES_LEGAL_FORM` is `INDIVIDUAL`, the value that you specify for `ES_IDENTIFICATION` depends on the value of `ES_IDENTIFICATION_TYPE`:<br>- If `ES_IDENTIFICATION_TYPE` is `DNI_AND_NIF` (for Spanish contacts):<br>- Specify 8 numbers + 1 letter (DNI [Documento Nacional de Identidad], NIF [Número de Identificación Fiscal])<br>- Example: 12345678M<br>- If `ES_IDENTIFICATION_TYPE` is `NIE` (for foreigners with legal residence):<br>- Specify 1 letter + 7 numbers + 1 letter ( NIE [Número de Identidad de Extranjero])<br>- Example: Y1234567X<br>- If `ES_IDENTIFICATION_TYPE` is `OTHER` (for contacts outside of Spain):<br>- Specify a passport number, drivers license number, or national identity card number<br>- `ES_IDENTIFICATION_TYPE`<br>Valid values include the following:<br>- `DNI_AND_NIF` (For Spanish contacts)<br>- `NIE` (For foreigners with legal residence)<br>- `OTHER` (For contacts outside of Spain)<br>- `ES_LEGAL_FORM`<br>Valid values include the following:<br>- `ASSOCIATION`<br>- `CENTRAL_GOVERNMENT_BODY`<br>- `CIVIL_SOCIETY`<br>- `COMMUNITY_OF_OWNERS`<br>- `COMMUNITY_PROPERTY`<br>- `CONSULATE`<br>- `COOPERATIVE`<br>- `DESIGNATION_OF_ORIGIN_SUPERVISORY_COUNCIL`<br>- `ECONOMIC_INTEREST_GROUP`<br>- `EMBASSY`<br>- `ENTITY_MANAGING_NATURAL_AREAS`<br>- `FARM_PARTNERSHIP`<br>- `FOUNDATION`<br>- `GENERAL_AND_LIMITED_PARTNERSHIP`<br>- `GENERAL_PARTNERSHIP`<br>- `INDIVIDUAL`<br>- `LIMITED_COMPANY`<br>- `LOCAL_AUTHORITY`<br>- `LOCAL_PUBLIC_ENTITY`<br>- `MUTUAL_INSURANCE_COMPANY`<br>- `NATIONAL_PUBLIC_ENTITY`<br>- `ORDER_OR_RELIGIOUS_INSTITUTION`<br>- `OTHERS (Only for contacts outside of Spain)`<br>- `POLITICAL_PARTY`<br>- `PROFESSIONAL_ASSOCIATION`<br>- `PUBLIC_LAW_ASSOCIATION`<br>- `PUBLIC_LIMITED_COMPANY`<br>- `REGIONAL_GOVERNMENT_BODY`<br>- `REGIONAL_PUBLIC_ENTITY`<br>- `SAVINGS_BANK`<br>- `SPANISH_OFFICE`<br>- `SPORTS_ASSOCIATION`<br>- `SPORTS_FEDERATION`<br>- `SPORTS_LIMITED_COMPANY`<br>- `TEMPORARY_ALLIANCE_OF_ENTERPRISES`<br>- `TRADE_UNION`<br>- `WORKER_OWNED_COMPANY`<br>- `WORKER_OWNED_LIMITED_COMPANY`<br>.eu<br>- `EU_COUNTRY_OF_CITIZENSHIP`<br>.fi<br>- `BIRTH_DATE_IN_YYYY_MM_DD`<br>- `FI_BUSINESS_NUMBER`<br>- `FI_ID_NUMBER`<br>- `FI_NATIONALITY`<br>Valid values include the following:<br>- `FINNISH`<br>- `NOT_FINNISH`<br>- `FI_ORGANIZATION_TYPE`<br>Valid values include the following:<br>- `COMPANY`<br>- `CORPORATION`<br>- `GOVERNMENT`<br>- `INSTITUTION`<br>- `POLITICAL_PARTY`<br>- `PUBLIC_COMMUNITY`<br>- `TOWNSHIP`<br>.it<br>- `IT_NATIONALITY`<br>- `IT_PIN`<br>- `IT_REGISTRANT_ENTITY_TYPE`<br>Valid values include the following:<br>- `FOREIGNERS`<br>- `FREELANCE_WORKERS` (Freelance workers and professionals)<br>- `ITALIAN_COMPANIES` (Italian companies and one-person companies)<br>- `NON_PROFIT_ORGANIZATIONS`<br>- `OTHER_SUBJECTS`<br>- `PUBLIC_ORGANIZATIONS`<br>.ru<br>- `BIRTH_DATE_IN_YYYY_MM_DD`<br>- `RU_PASSPORT_DATA`<br>.se<br>- `BIRTH_COUNTRY`<br>- `SE_ID_NUMBER`<br>.sg<br>- `SG_ID_NUMBER`<br>.uk, .co.uk, .me.uk, and .org.uk<br>- `UK_CONTACT_TYPE`<br>Valid values include the following:<br>- `CRC` (UK Corporation by Royal Charter)<br>- `FCORP` (Non-UK Corporation)<br>- `FIND` (Non-UK Individual, representing self)<br>- `FOTHER` (Non-UK Entity that does not fit into any other category)<br>- `GOV` (UK Government Body)<br>- `IND` (UK Individual (representing self))<br>- `IP` (UK Industrial/Provident Registered Company)<br>- `LLP` (UK Limited Liability Partnership)<br>- `LTD` (UK Limited Company)<br>- `OTHER` (UK Entity that does not fit into any other category)<br>- `PLC` (UK Public Limited Company)<br>- `PTNR` (UK Partnership)<br>- `RCHAR` (UK Registered Charity)<br>- `SCH` (UK School)<br>- `STAT` (UK Statutory Body)<br>- `STRA` (UK Sole Trader)<br>- `UK_COMPANY_NUMBER`<br>In addition, many TLDs require a `VAT_NUMBER`. |
| `Value` | string | yes | length 0..2048; sensitive | The value that corresponds with the name of an extra parameter. |

### ExtraParamName

- Kind: enum

| Value | Description |
|---|---|
| `DUNS_NUMBER` |  |
| `BRAND_NUMBER` |  |
| `BIRTH_DEPARTMENT` |  |
| `BIRTH_DATE_IN_YYYY_MM_DD` |  |
| `BIRTH_COUNTRY` |  |
| `BIRTH_CITY` |  |
| `DOCUMENT_NUMBER` |  |
| `AU_ID_NUMBER` |  |
| `AU_ID_TYPE` |  |
| `CA_LEGAL_TYPE` |  |
| `CA_BUSINESS_ENTITY_TYPE` |  |
| `CA_LEGAL_REPRESENTATIVE` |  |
| `CA_LEGAL_REPRESENTATIVE_CAPACITY` |  |
| `ES_IDENTIFICATION` |  |
| `ES_IDENTIFICATION_TYPE` |  |
| `ES_LEGAL_FORM` |  |
| `FI_BUSINESS_NUMBER` |  |
| `FI_ID_NUMBER` |  |
| `FI_NATIONALITY` |  |
| `FI_ORGANIZATION_TYPE` |  |
| `IT_NATIONALITY` |  |
| `IT_PIN` |  |
| `IT_REGISTRANT_ENTITY_TYPE` |  |
| `RU_PASSPORT_DATA` |  |
| `SE_ID_NUMBER` |  |
| `SG_ID_NUMBER` |  |
| `VAT_NUMBER` |  |
| `UK_CONTACT_TYPE` |  |
| `UK_COMPANY_NUMBER` |  |
| `EU_COUNTRY_OF_CITIZENSHIP` |  |
| `AU_PRIORITY_TOKEN` |  |
| `AU_ELIGIBILITY_TYPE` |  |
| `AU_POLICY_REASON` |  |
| `AU_REGISTRANT_NAME` |  |

### FilterCondition

- Kind: structure
- Information for the filtering of a list of domains returned by [ListDomains](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains\_\_ListDomains.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [ListDomainsAttributeName](shapes-1.md#listdomainsattributename) | yes |  | Name of the field which should be used for filtering the list of domains. |
| `Operator` | [Operator](shapes-1.md#operator) | yes |  | The operator values for filtering domain names. The values can be:<br>- `LE`: Less than, or equal to<br>- `GE`: Greater than, or equal to<br>- `BEGINS_WITH`: Begins with |
| `Values` | list<string> | yes | length 1..1 | An array of strings presenting values to compare. Only 1 item in the list is currently supported. |

### InvalidInput

- Kind: structure (error, client, HTTP 400)
- The requested item is not acceptable. For example, for APIs that accept a domain name, the request might specify a domain name that doesn't belong to the account that submitted the request. For `AcceptDomainTransferFromAnotherAwsAccount`, the password might be invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The requested item is not acceptable. For example, for an OperationId it might refer to the ID of an operation that is already completed. For a domain name, it might not be a valid domain name or belong to the requester account. |

### ListDomainsAttributeName

- Kind: enum

| Value | Description |
|---|---|
| `DomainName` |  |
| `Expiry` |  |

### ListOperationsSortAttributeName

- Kind: enum

| Value | Description |
|---|---|
| `SubmittedDate` |  |

### Nameserver

- Kind: structure
- Name server includes the following elements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..255; pattern `^[a-zA-Z0-9_\-.]*$` | The fully qualified host name of the name server.<br>Constraint: Maximum 255 characters |
| `GlueIps` | list<string> | no |  | Glue IP address of a name server entry. Glue IP addresses are required only when the name of the name server is a subdomain of the domain. For example, if your domain is example.com and the name server for the domain is ns.example.com, you need to specify the IP address for ns.example.com.<br>Constraints: The list can contain only one IPv4 and one IPv6 address. |

### OperationLimitExceeded

- Kind: structure (error, client, HTTP 400)
- The number of operations or jobs running exceeded the allowed threshold for the account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The number of operations or jobs running exceeded the allowed threshold for the account. |

### OperationStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUBMITTED` |  |
| `IN_PROGRESS` |  |
| `ERROR` |  |
| `SUCCESSFUL` |  |
| `FAILED` |  |

### OperationSummary

- Kind: structure
- OperationSummary includes the following elements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OperationId` | string | no | length 0..255 | Identifier returned to track the requested action. |
| `Status` | [OperationStatus](shapes-1.md#operationstatus) | no |  | The current status of the requested operation in the system. |
| `Type` | [OperationType](shapes-1.md#operationtype) | no |  | Type of the action requested. |
| `SubmittedDate` | timestamp | no |  | The date when the request was submitted. |
| `DomainName` | string | no | length 0..255 | Name of the domain. |
| `Message` | string | no |  | Message about the operation. |
| `StatusFlag` | [StatusFlag](shapes-1.md#statusflag) | no |  | Automatically checks whether there are no outstanding operations on domains that need customer attention.<br>Valid values are:<br>- `PENDING_ACCEPTANCE`: The operation is waiting for acceptance from the account that is receiving the domain.<br>- `PENDING_CUSTOMER_ACTION`: The operation is waiting for customer action, for example, returning an email.<br>- `PENDING_AUTHORIZATION`: The operation is waiting for the form of authorization. For more information, see [ResendOperationAuthorization](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_ResendOperationAuthorization.html).<br>- `PENDING_PAYMENT_VERIFICATION`: The operation is waiting for the payment method to validate.<br>- `PENDING_SUPPORT_CASE`: The operation includes a support case and is waiting for its resolution. |
| `LastUpdatedDate` | timestamp | no |  | The date when the last change was made in Unix time format and Coordinated Universal Time (UTC). |

### OperationType

- Kind: enum

| Value | Description |
|---|---|
| `REGISTER_DOMAIN` |  |
| `DELETE_DOMAIN` |  |
| `TRANSFER_IN_DOMAIN` |  |
| `UPDATE_DOMAIN_CONTACT` |  |
| `UPDATE_NAMESERVER` |  |
| `CHANGE_PRIVACY_PROTECTION` |  |
| `DOMAIN_LOCK` |  |
| `ENABLE_AUTORENEW` |  |
| `DISABLE_AUTORENEW` |  |
| `ADD_DNSSEC` |  |
| `REMOVE_DNSSEC` |  |
| `EXPIRE_DOMAIN` |  |
| `TRANSFER_OUT_DOMAIN` |  |
| `CHANGE_DOMAIN_OWNER` |  |
| `RENEW_DOMAIN` |  |
| `PUSH_DOMAIN` |  |
| `INTERNAL_TRANSFER_OUT_DOMAIN` |  |
| `INTERNAL_TRANSFER_IN_DOMAIN` |  |
| `RELEASE_TO_GANDI` |  |
| `TRANSFER_ON_RENEW` |  |
| `RESTORE_DOMAIN` |  |

### Operator

- Kind: enum

| Value | Description |
|---|---|
| `LE` |  |
| `GE` |  |
| `BEGINS_WITH` |  |

### PriceType

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD` |  |
| `REGISTRY_PREMIUM` |  |

### PriceWithCurrency

- Kind: structure
- Currency-specific price information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Price` | double | yes | range 0.0..; model default `0` | The price of a domain, in a specific currency. |
| `Currency` | string | yes | length 3..3 | The currency specifier. |
| `PriceType` | [PriceType](shapes-1.md#pricetype) | no |  | Indicates whether the domain has standard or premium pricing. A value of `STANDARD` means the domain is priced at the regular rate for its TLD. A value of `REGISTRY_PREMIUM` means the domain has registry premium pricing, which may be different than the standard rate. |

### ReachabilityStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `DONE` |  |
| `EXPIRED` |  |

### SortCondition

- Kind: structure
- Information for sorting a list of domains.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [ListDomainsAttributeName](shapes-1.md#listdomainsattributename) | yes |  | Field to be used for sorting the list of domains. It can be either the name or the expiration for a domain. Note that if `filterCondition` is used in the same [ListDomains](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains\_\_ListDomains.html) call, the field used for sorting has to be the same as the field used for filtering. |
| `SortOrder` | [SortOrder](shapes-1.md#sortorder) | yes |  | The sort order for a list of domains. Either ascending (ASC) or descending (DES). |

### SortOrder

- Kind: enum

| Value | Description |
|---|---|
| `ASC` |  |
| `DESC` |  |

### StatusFlag

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_ACCEPTANCE` |  |
| `PENDING_CUSTOMER_ACTION` |  |
| `PENDING_AUTHORIZATION` |  |
| `PENDING_PAYMENT_VERIFICATION` |  |
| `PENDING_SUPPORT_CASE` |  |

### TLDInMaintenance

- Kind: structure (error, client, HTTP 400)
- The top-level domain is currently undergoing maintenance and the request cannot be processed. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The top-level domain is currently undergoing maintenance and the request cannot be processed. Try again later. |
| `tld` | string | no | length 2..255 | The top-level domain that is currently undergoing maintenance. |

### TLDRulesViolation

- Kind: structure (error, client, HTTP 400)
- The top-level domain does not support this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The top-level domain does not support this operation. |

### Tag

- Kind: structure
- Each tag includes the following elements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..128 | The key (name) of a tag.<br>Valid values: A-Z, a-z, 0-9, space, ".:/=+\-@"<br>Constraints: Each key can be 1-128 characters long. |
| `Value` | string | no | length 0..256 | The value of a tag.<br>Valid values: A-Z, a-z, 0-9, space, ".:/=+\-@"<br>Constraints: Each value can be 0-256 characters long. |

### Transferable

- Kind: enum
- Whether the domain name can be transferred to Route 53.<br>Note:<br>You can transfer only domains that have a value of `TRANSFERABLE` or `Transferable`.<br>Valid values:<br>TRANSFERABLE<br>The domain name can be transferred to Route 53.<br>UNTRANSFERRABLE<br>The domain name can't be transferred to Route 53.<br>DONT_KNOW<br>The TLD registry didn't reply with a definitive answer about whether the domain name can be transferred. Route 53 can return this response for a variety of reasons, for example, the registry is performing maintenance. Try again later.<br>PENDING<br>The TLD registry didn't return a response in the expected amount of time. When the response is delayed, it usually takes just a few extra seconds. You can resubmit the request immediately.<br>DOMAIN_IN_OWN_ACCOUNT<br>The domain already exists in the current Amazon Web Services account.<br>DOMAIN_IN_ANOTHER_ACCOUNT<br>The domain exists in another Amazon Web Services account.<br>PREMIUM_DOMAIN<br>Premium domain transfer is not supported.

| Value | Description |
|---|---|
| `TRANSFERABLE` |  |
| `UNTRANSFERABLE` |  |
| `DONT_KNOW` |  |
| `DOMAIN_IN_OWN_ACCOUNT` |  |
| `DOMAIN_IN_ANOTHER_ACCOUNT` |  |
| `PREMIUM_DOMAIN` |  |
| `PENDING` |  |

### UnsupportedTLD

- Kind: structure (error, client, HTTP 400)
- Amazon Route 53 does not support this top-level domain (TLD).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Amazon Route 53 does not support this top-level domain (TLD). |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route-53-domains/service/2014-05-15/route-53-domains-2014-05-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Mentions deprecation: members of the data type `BillingRecord`: the model description of `InvoiceId` says "Deprecated property. This field is retained in report structure for backwards compatibility, but will appear blank." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Deprecated: members of the data type `DnssecKey`: `Flags` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "The DnssecKey response no longer returns the flags.", since "2026-10-01"); `PublicKey` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "The DnssecKey response no longer returns the public key.", since "2026-10-01").

## Related

- [README](README.md)
