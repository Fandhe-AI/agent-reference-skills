---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/infotypes-reference
---

# InfoType Detector Reference

Sensitive Data Protection (formerly Cloud Data Loss Prevention / Cloud DLP; API `dlp.googleapis.com`) defines what it scans for with information types (infoTypes); every infoType has a detector. This page is the hub of the official reference: general infoTypes and the document, secret, image-based, and limited-availability groups. The long per-infoType tables live in [infotypes-reference-descriptions.md](./infotypes-reference-descriptions.md), [infotypes-reference-categories.md](./infotypes-reference-categories.md), and [infotypes-reference-sensitivity.md](./infotypes-reference-sensitivity.md).

## Signature / Usage

### Name an infoType in an inspection request (Python)

Built-in infoTypes are specified by name in `inspectConfig`. To get the latest list of built-in infoTypes, call the `infoTypes.list` method (https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/infoTypes/list).

```python
import google.cloud.dlp


def inspect_phone_number(
    project: str,
    content_string: str,
) -> None:
    """Uses the Data Loss Prevention API to analyze strings for protected data.
    Args:
        project: The Google Cloud project id to use as a parent resource.
        content_string: The string to inspect phone number from.
    """

    # Instantiate a client.
    dlp = google.cloud.dlp_v2.DlpServiceClient()

    # Prepare info_types by converting the list of strings into a list of
    # dictionaries (protos are also accepted).
    info_types = [{"name": "PHONE_NUMBER"}]

    # Construct the configuration dictionary.
    inspect_config = {
        "info_types": info_types,
        "include_quote": True,
    }

    # Construct the `item`.
    item = {"value": content_string}

    # Convert the project id into a full resource id.
    parent = f"projects/{project}"

    # Call the API.
    response = dlp.inspect_content(
        request={"parent": parent, "inspect_config": inspect_config, "item": item}
    )

    # Print out the results.
    if response.result.findings:
        for finding in response.result.findings:
            print(f"Quote: {finding.quote}")
            print(f"Info type: {finding.info_type.name}")
            print(f"Likelihood: {finding.likelihood}")
    else:
        print("No findings.")

```

## Options / Props

### General infoTypes

| General infoType | Specific infoTypes included |
|---|---|
| `FINANCIAL_ID` | `CANADA_BANK_ACCOUNT` `CREDIT_CARD_NUMBER` `CREDIT_CARD_TRACK_NUMBER` `CVV_NUMBER` `FINANCIAL_ACCOUNT_NUMBER` `IBAN_CODE` `JAPAN_BANK_ACCOUNT` `PORTUGAL_NIB_NUMBER` |
| `MEDICAL_DATA` | `BLOOD_TYPE` `FDA_CODE` `ICD10_CODE` `ICD9_CODE` `MEDICAL_TERM` `US_HEALTHCARE_NPI` |
| `VEHICLE_IDENTIFICATION_NUMBER` | `US_VEHICLE_IDENTIFICATION_NUMBER` |
| `MAC_ADDRESS` | `MAC_ADDRESS_LOCAL` `MAC_ADDRESS_UNIVERSAL` |
| `SECURITY_DATA` | `ANTHROPIC_API_KEY` `AUTH_TOKEN` `AWS_CREDENTIALS` `AZURE_AUTH_TOKEN` `BASIC_AUTH_HEADER` `ENCRYPTION_KEY` `GCP_API_KEY` `GCP_CREDENTIALS` `GEMINI_API_KEY` `HTTP_COOKIE` `JSON_WEB_TOKEN` `OAUTH_CLIENT_SECRET` `OPENAI_API_KEY` `PASSWORD` `SSL_CERTIFICATE` `STORAGE_SIGNED_POLICY_DOCUMENT` `STORAGE_SIGNED_URL` `TINK_KEYSET` `WEAK_PASSWORD_HASH` `XSRF_TOKEN` |
| `GOVERNMENT_ID` | `ARGENTINA_DNI_NUMBER` `ARMENIA_PASSPORT` `AUSTRALIA_DRIVERS_LICENSE_NUMBER` `AUSTRALIA_MEDICARE_NUMBER` `AUSTRALIA_PASSPORT` `AUSTRALIA_TAX_FILE_NUMBER` `AUSTRIA_SOCIAL_SECURITY_NUMBER` `AZERBAIJAN_PASSPORT` `BELARUS_PASSPORT` `BELGIUM_NATIONAL_ID_CARD_NUMBER` `BRAZIL_CPF_NUMBER` `BRAZIL_RG_NUMBER` `CANADA_BC_PHN` `CANADA_DRIVERS_LICENSE_NUMBER` `CANADA_OHIP` `CANADA_PASSPORT` `CANADA_QUEBEC_HIN` `CANADA_SOCIAL_INSURANCE_NUMBER` `CHILE_CDI_NUMBER` `CHINA_PASSPORT` `CHINA_RESIDENT_ID_NUMBER` `COLOMBIA_CDC_NUMBER` `CROATIA_PERSONAL_ID_NUMBER` `CZECHIA_PASSPORT` `CZECHIA_PERSONAL_ID_NUMBER` `DENMARK_CPR_NUMBER` `DOD_ID_NUMBER` `FINLAND_NATIONAL_ID_NUMBER` `FRANCE_CNI` `FRANCE_DRIVERS_LICENSE_NUMBER` `FRANCE_NIR` `FRANCE_PASSPORT` `FRANCE_TAX_IDENTIFICATION_NUMBER` `GERMANY_DRIVERS_LICENSE_NUMBER` `GERMANY_IDENTITY_CARD_NUMBER` `GERMANY_PASSPORT` `GERMANY_SCHUFA_ID` `GERMANY_TAXPAYER_IDENTIFICATION_NUMBER` `HONG_KONG_ID_NUMBER` `INDIA_AADHAAR_INDIVIDUAL` `INDIA_GST_INDIVIDUAL` `INDIA_PAN_INDIVIDUAL` `INDIA_PASSPORT` `INDONESIA_NIK_NUMBER` `INDONESIA_PASSPORT` `IRELAND_DRIVING_LICENSE_NUMBER` `IRELAND_PASSPORT` `IRELAND_PPSN` `ISRAEL_IDENTITY_CARD_NUMBER` `ITALY_FISCAL_CODE` `ITALY_PASSPORT` `JAPAN_DRIVERS_LICENSE_NUMBER` `JAPAN_INDIVIDUAL_NUMBER` `JAPAN_PASSPORT` `KAZAKHSTAN_PASSPORT` `KOREA_ARN` `KOREA_DRIVERS_LICENSE_NUMBER` `KOREA_NHI_NUMBER` `KOREA_PASSPORT` `KOREA_RRN` `MEXICO_CURP_NUMBER` `MEXICO_PASSPORT` `NETHERLANDS_BSN_NUMBER` `NETHERLANDS_PASSPORT` `NEW_ZEALAND_DRIVERS_LICENSE_NUMBER` `NEW_ZEALAND_IRD_NUMBER` `NEW_ZEALAND_NHI_NUMBER` `NORWAY_NI_NUMBER` `PARAGUAY_CIC_NUMBER` `PARAGUAY_TAX_NUMBER` `PASSPORT` `PERU_DNI_NUMBER` `POLAND_NATIONAL_ID_NUMBER` `POLAND_PASSPORT` `POLAND_PESEL_NUMBER` `PORTUGAL_CDC_NUMBER` `PORTUGAL_SOCIAL_SECURITY_NUMBER` `RUSSIA_PASSPORT` `SCOTLAND_COMMUNITY_HEALTH_INDEX_NUMBER` `SINGAPORE_NATIONAL_REGISTRATION_ID_NUMBER` `SINGAPORE_PASSPORT` `SOUTH_AFRICA_ID_NUMBER` `SPAIN_DNI_NUMBER` `SPAIN_DRIVERS_LICENSE_NUMBER` `SPAIN_NIE_NUMBER` `SPAIN_NIF_NUMBER` `SPAIN_PASSPORT` `SPAIN_SOCIAL_SECURITY_NUMBER` `SWEDEN_NATIONAL_ID_NUMBER` `SWEDEN_PASSPORT` `SWITZERLAND_PASSPORT` `SWITZERLAND_SOCIAL_SECURITY_NUMBER` `TAIWAN_ID_NUMBER` `TAIWAN_PASSPORT` `THAILAND_NATIONAL_ID_NUMBER` `TURKEY_ID_NUMBER` `UK_DRIVERS_LICENSE_NUMBER` `UK_ELECTORAL_ROLL_NUMBER` `UK_NATIONAL_HEALTH_SERVICE_NUMBER` `UK_NATIONAL_INSURANCE_NUMBER` `UK_PASSPORT` `UK_TAXPAYER_REFERENCE` `UKRAINE_PASSPORT` `URUGUAY_CDI_NUMBER` `US_ADOPTION_TAXPAYER_IDENTIFICATION_NUMBER` `US_DEA_NUMBER` `US_DRIVERS_LICENSE_NUMBER` `US_INDIVIDUAL_TAXPAYER_IDENTIFICATION_NUMBER` `US_MEDICARE_BENEFICIARY_ID_NUMBER` `US_PASSPORT` `US_PREPARER_TAXPAYER_IDENTIFICATION_NUMBER` `US_SOCIAL_SECURITY_NUMBER` `UZBEKISTAN_PASSPORT` `VENEZUELA_CDI_NUMBER` |
| `GEOGRAPHIC_DATA` | `IRELAND_EIRCODE` `LOCATION` `LOCATION_COORDINATES` `STREET_ADDRESS` |
| `PHONE_NUMBER` | `US_TOLLFREE_PHONE_NUMBER` |
| `PASSPORT` | `ARMENIA_PASSPORT` `AUSTRALIA_PASSPORT` `AZERBAIJAN_PASSPORT` `BELARUS_PASSPORT` `CANADA_PASSPORT` `CHINA_PASSPORT` `CZECHIA_PASSPORT` `FRANCE_PASSPORT` `GERMANY_PASSPORT` `INDONESIA_PASSPORT` `INDIA_PASSPORT` `IRELAND_PASSPORT` `ITALY_PASSPORT` `JAPAN_PASSPORT` `KAZAKHSTAN_PASSPORT` `KOREA_PASSPORT` `MEXICO_PASSPORT` `NETHERLANDS_PASSPORT` `POLAND_PASSPORT` `RUSSIA_PASSPORT` `SINGAPORE_PASSPORT` `SPAIN_PASSPORT` `SWEDEN_PASSPORT` `SWITZERLAND_PASSPORT` `TAIWAN_PASSPORT` `UK_PASSPORT` `US_PASSPORT` `UKRAINE_PASSPORT` `UZBEKISTAN_PASSPORT` |
| `DEMOGRAPHIC_DATA` | `AGE` `COUNTRY_DEMOGRAPHIC` `DATE_OF_BIRTH` `EMPLOYMENT_STATUS` `ETHNIC_GROUP` `GENDER` `IMMIGRATION_STATUS` `MARITAL_STATUS` `POLITICAL_TERM` `RELIGIOUS_TERM` `SEXUAL_ORIENTATION` `TRADE_UNION` |
| `CREDIT_CARD_DATA` | `CREDIT_CARD_EXPIRATION_DATE` `CREDIT_CARD_NUMBER` `CREDIT_CARD_TRACK_NUMBER` `CVV_NUMBER` |
| `MEDICAL_ID` | `AUSTRALIA_MEDICARE_NUMBER` `CANADA_BC_PHN` `CANADA_OHIP` `CANADA_QUEBEC_HIN` `KOREA_NHI_NUMBER` `NEW_ZEALAND_NHI_NUMBER` `SCOTLAND_COMMUNITY_HEALTH_INDEX_NUMBER` `UK_NATIONAL_HEALTH_SERVICE_NUMBER` `US_MEDICARE_BENEFICIARY_ID_NUMBER` |
| `TECHNICAL_ID` | `ADVERTISING_ID` `ICCID_NUMBER` `IMEI_HARDWARE_ID` `IMSI_ID` `IP_ADDRESS` `MAC_ADDRESS_LOCAL` `MAC_ADDRESS_UNIVERSAL` |
| `DRIVERS_LICENSE_NUMBER` | `AUSTRALIA_DRIVERS_LICENSE_NUMBER` `CANADA_DRIVERS_LICENSE_NUMBER` `FRANCE_DRIVERS_LICENSE_NUMBER` `GERMANY_DRIVERS_LICENSE_NUMBER` `IRELAND_DRIVING_LICENSE_NUMBER` `JAPAN_DRIVERS_LICENSE_NUMBER` `KOREA_DRIVERS_LICENSE_NUMBER` `NEW_ZEALAND_DRIVERS_LICENSE_NUMBER` `SPAIN_DRIVERS_LICENSE_NUMBER` `UK_DRIVERS_LICENSE_NUMBER` `US_DRIVERS_LICENSE_NUMBER` |

## Notes

- General infoTypes: the table lists the available general infoTypes and the specific infoTypes that they detect (see "General and specific infotype detectors" in [concepts-infotypes.md](./concepts-infotypes.md)).
- Document infoTypes: to help with document risk assessment and policy enforcement, Sensitive Data Protection can classify documents into enterprise, sensitive, and regulated content categories; this is particularly useful combined with personally identifiable information (PII) inspection scan results. The document infoTypes: `DOCUMENT_TYPE/CONTEXT/FINANCE`, `DOCUMENT_TYPE/CONTEXT/HEALTH`, `DOCUMENT_TYPE/CONTEXT/LEGAL`, `DOCUMENT_TYPE/CONTEXT/OBSCENE`, `DOCUMENT_TYPE/CONTEXT/OFFENSIVE`, `DOCUMENT_TYPE/CONTEXT/POLITICS`, `DOCUMENT_TYPE/CONTEXT/RELIGION`, `DOCUMENT_TYPE/CONTEXT/SEXUAL`, `DOCUMENT_TYPE/FINANCE/INVOICE`, `DOCUMENT_TYPE/FINANCE/REGULATORY`, `DOCUMENT_TYPE/FINANCE/SEC_FILING`, `DOCUMENT_TYPE/HR/RESUME`, `DOCUMENT_TYPE/LEGAL/BLANK_FORM`, `DOCUMENT_TYPE/LEGAL/BRIEF`, `DOCUMENT_TYPE/LEGAL/COURT_ORDER`, `DOCUMENT_TYPE/LEGAL/LAW`, `DOCUMENT_TYPE/LEGAL/PLEADING`, `DOCUMENT_TYPE/MEDICAL/RECORD`, `DOCUMENT_TYPE/R&D/DATABASE_BACKUP`, `DOCUMENT_TYPE/R&D/PATENT`, `DOCUMENT_TYPE/R&D/SOURCE_CODE`, `DOCUMENT_TYPE/R&D/SOURCE_CODE/C`, `DOCUMENT_TYPE/R&D/SOURCE_CODE/CPP`, `DOCUMENT_TYPE/R&D/SOURCE_CODE/CS`, `DOCUMENT_TYPE/R&D/SOURCE_CODE/GO`, `DOCUMENT_TYPE/R&D/SOURCE_CODE/HTML`, `DOCUMENT_TYPE/R&D/SOURCE_CODE/JAVA`, `DOCUMENT_TYPE/R&D/SOURCE_CODE/JAVASCRIPT`, `DOCUMENT_TYPE/R&D/SOURCE_CODE/JSON`, `DOCUMENT_TYPE/R&D/SOURCE_CODE/MARKDOWN`, `DOCUMENT_TYPE/R&D/SOURCE_CODE/PHP`, `DOCUMENT_TYPE/R&D/SOURCE_CODE/POWERSHELL`, `DOCUMENT_TYPE/R&D/SOURCE_CODE/PYTHON`, `DOCUMENT_TYPE/R&D/SOURCE_CODE/RUST`, `DOCUMENT_TYPE/R&D/SOURCE_CODE/SHELL`, `DOCUMENT_TYPE/R&D/SOURCE_CODE/SQL`, `DOCUMENT_TYPE/R&D/SOURCE_CODE/TYPESCRIPT`, `DOCUMENT_TYPE/R&D/SOURCE_CODE/XML`, `DOCUMENT_TYPE/R&D/SOURCE_CODE/YAML`, `DOCUMENT_TYPE/R&D/SYSTEM_LOG`.
- Secrets: these infoType detectors detect credentials and other secret data: `ANTHROPIC_API_KEY`, `AUTH_TOKEN`, `AWS_CREDENTIALS`, `AZURE_AUTH_TOKEN`, `BASIC_AUTH_HEADER`, `ENCRYPTION_KEY`, `GCP_API_KEY`, `GCP_CREDENTIALS`, `GEMINI_API_KEY`, `HTTP_COOKIE`, `JSON_WEB_TOKEN`, `OAUTH_CLIENT_SECRET`, `OPENAI_API_KEY`, `PASSWORD`, `SECURITY_DATA`, `SSL_CERTIFICATE`, `STORAGE_SIGNED_POLICY_DOCUMENT`, `STORAGE_SIGNED_URL`, `TINK_KEYSET`, `WEAK_PASSWORD_HASH`, `XSRF_TOKEN`.
- Image-based infoTypes analyze image pixels and features directly; all other infoType detectors are text-based and, when analyzing images, first extract text from images and then analyze the text. Object infoTypes (detect objects in images; see https://docs.cloud.google.com/sensitive-data-protection/docs/inspecting-images#inspect_an_image_for_sensitive_objects): `OBJECT_TYPE/BARCODE`, `OBJECT_TYPE/LICENSE_PLATE`, `OBJECT_TYPE/PERSON`, `OBJECT_TYPE/PERSON/FACE`, `OBJECT_TYPE/PERSON/PASSPORT`, `OBJECT_TYPE/PERSON/PHOTO_ID_CARD`, `OBJECT_TYPE/PERSON/SIGNATURE`, `OBJECT_TYPE/WHITEBOARD`. Image context infoTypes (analyze an entire image for sensitive or harmful subject matter; see https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-image-redaction#image-safety): `IMAGE_TYPE/CONTEXT/SEXUALLY_EXPLICIT`, `IMAGE_TYPE/CONTEXT/SEXUALLY_SUGGESTIVE`, `IMAGE_TYPE/CONTEXT/VIOLENCE`.
- Limited-availability infoTypes can cause scanning issues if you use them to scan data in unsupported regions; the Availability column in [infotypes-reference-categories.md](./infotypes-reference-categories.md) shows the supported regions: `DOCUMENT_TYPE/CONTEXT/FINANCE`, `DOCUMENT_TYPE/CONTEXT/HEALTH`, `DOCUMENT_TYPE/CONTEXT/LEGAL`, `DOCUMENT_TYPE/CONTEXT/OBSCENE`, `DOCUMENT_TYPE/CONTEXT/OFFENSIVE`, `DOCUMENT_TYPE/CONTEXT/POLITICS`, `DOCUMENT_TYPE/CONTEXT/RELIGION`, `DOCUMENT_TYPE/CONTEXT/SEXUAL`, `DOCUMENT_TYPE/FINANCE/INVOICE`, `DOCUMENT_TYPE/MEDICAL/RECORD`.
- The Sensitive Data Protection team releases new infoType detectors and groups periodically; call `infoTypes.list` for the latest built-in list.
- Built-in infoType detectors are not a perfectly accurate detection method. For example, they can't guarantee compliance with regulatory requirements. You must decide what data is sensitive and how to best protect it. Google recommends that you test your settings to make sure that your configuration meets your requirements.
- Preview: `OBJECT_TYPE/PERSON/FACE` and `ENCODED_BLOCK` are marked as in Preview in their descriptions (https://cloud.google.com/products#product-launch-stages).
- Source inconsistency: the `PASSPORT` description lists the supported countries without Czechia and Switzerland, while the general-infoTypes row for `PASSPORT` includes `CZECHIA_PASSPORT` and `SWITZERLAND_PASSPORT`. Likewise, the `DRIVERS_LICENSE_NUMBER` description lists Australia, Canada, Germany, Ireland, Japan, Korea, Spain, the United Kingdom, and the United States, while its general-infoTypes row also includes `FRANCE_DRIVERS_LICENSE_NUMBER` and `NEW_ZEALAND_DRIVERS_LICENSE_NUMBER`. Both are kept as the source writes them.
- Snippet taken from https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-infotypes
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/infotypes-reference (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [infotypes-reference-descriptions.md](./infotypes-reference-descriptions.md)
- [infotypes-reference-categories.md](./infotypes-reference-categories.md)
- [infotypes-reference-sensitivity.md](./infotypes-reference-sensitivity.md)
- [concepts-infotypes.md](./concepts-infotypes.md)
- [likelihood.md](./likelihood.md)
