---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/infotypes-reference
---

# InfoType Descriptions

The "InfoType descriptions" table of the Sensitive Data Protection infoType detector reference (Sensitive Data Protection was formerly Cloud DLP; API `dlp.googleapis.com`): 265 infoTypes with their descriptions, in the order of the official page. Companion tables: [infotypes-reference-categories.md](./infotypes-reference-categories.md) and [infotypes-reference-sensitivity.md](./infotypes-reference-sensitivity.md).

## Signature / Usage

### Name infoTypes in an inspection request (REST)

Built-in infoTypes are specified by name in `inspectConfig.infoTypes`. The `content.inspect` request body below (`POST https://dlp.googleapis.com/v2/projects/PROJECT_ID/content:inspect`) is borrowed from another page of the same documentation (see the Snippet line in Notes).

```json
{
  "item": {
    "value": "My phone number is (800) 555-0123."
  },
  "inspectConfig": {
    "infoTypes": [
      {
        "name": "PHONE_NUMBER"
      },
      {
        "name": "US_TOLLFREE_PHONE_NUMBER"
      }
    ],
    "minLikelihood": "POSSIBLE",
    "limits": {
      "maxFindingsPerItem": 0
    },
    "includeQuote": true
  }
}
```

## Options / Props

### InfoType descriptions

| Name | Description |
|---|---|
| `FINANCIAL_ID` | A general infoType that represents private financial ID numbers for an individual. |
| `DOCUMENT_TYPE/LEGAL/BRIEF` | A legal brief is a document advocating a particular outcome of the case, presenting supporting points, law interpretations, and recommendations. |
| `FRANCE_DRIVERS_LICENSE_NUMBER` | A French driver's license number. |
| `DOCUMENT_TYPE/R&D/SOURCE_CODE/YAML` | YAML source. |
| `MEXICO_CURP_NUMBER` | The Mexico Clave Única de Registro de Población (CURP) number, or Unique Population Registry Code or Personal Identification Code number. This is an 18-character state-issued identification number assigned by the Mexican government to citizens or residents of Mexico and used for taxpayer identification. |
| `ORGANIZATION_NAME` | A name of a chain store, business or organization. Note: Not recommended for use during latency sensitive operations. |
| `DOD_ID_NUMBER` | A Department of Defense ID number uniquely identifies a person associated with the US Department of Defense. |
| `STORAGE_SIGNED_POLICY_DOCUMENT` | A storage signed policy document is an HTML form used to upload objects. These uploads can overwrite existing objects and may contain many form fields (some of which may be optional) for further customization. All forms will use the \*.googleapis.com and will be used for individual file uploads within a POST request form. The form must be UTF-8 encoded. |
| `KOREA_PASSPORT` | A Korean passport number. |
| `OBJECT_TYPE/PERSON/FACE` | Image of a person's face. This infoType detector is in [Preview](https://cloud.google.com/products#product-launch-stages). |
| `HONG_KONG_ID_NUMBER` | The 香港身份證, or Hong Kong identity card (HKIC), is used as the main identity document for citizens of Hong Kong. |
| `EMAIL_ADDRESS` | An email address identifies the mailbox that emails are sent to or from. The maximum length of the domain name is 255 characters, and the maximum length of the local-part is 64 characters. |
| `IRELAND_EIRCODE` | Eircode is an Irish postal code that uniquely identifies an address. |
| `CZECHIA_PASSPORT` | A Czech passport number. |
| `DOCUMENT_TYPE/R&D/SOURCE_CODE/SHELL` | Shell script source code. |
| `AUSTRIA_SOCIAL_SECURITY_NUMBER` | An Austria social security number is assigned to individuals for social security and healthcare purposes. It's used for various interactions with the tax office and public employment services in Austria. |
| `TAIWAN_ID_NUMBER` | A Taiwanese ID number. |
| `ICD9_CODE` | The International Classification of Diseases, Ninth Revision, Clinical Modification (ICD-9-CM) lexicon is used to assign diagnostic and procedure codes associated with inpatient, outpatient, and physician office use in the United States. It was created by the US National Center for Health Statistics (NCHS). The ICD-9-CM is based on the ICD-9 but provides for additional morbidity detail. It's updated annually on October 1. |
| `COUNTRY_DEMOGRAPHIC` | A country when used to reference someone's place of birth, residence or citizenship. |
| `SPAIN_CIF_NUMBER` | The Spanish Código de Identificación Fiscal (CIF) was the tax identification system used in Spain for legal entities until 2008. It was then replaced by the Número de Identificación Fiscal (NIF) for natural and juridical persons. |
| `US_ADOPTION_TAXPAYER_IDENTIFICATION_NUMBER` | A United States Adoption Taxpayer Identification Number (ATIN) is a type of Tax Identification Number (TIN), issued by the Internal Revenue Service (IRS) to individuals who are in the process of legally adopting a US citizen or resident child. |
| `DOCUMENT_TYPE/R&D/SOURCE_CODE/C` | C source code. |
| `RELIGIOUS_TERM` | Terms that commonly refer to religious beliefs, religious leaders, religious organizations, and religious practices. |
| `SSL_CERTIFICATE` | SSL certificates are cryptographic certificates used to verify identity and establish secured connections using the Secured Sockets Layer protocol. |
| `INDONESIA_NIK_NUMBER` | An Indonesian Single Identity Number (Nomor Induk Kependudukan, or NIK) is the national identification number of Indonesia. The NIK is used as the basis for issuing Indonesian resident identity cards (Kartu Tanda Penduduk, or KTP), passports, driver's licenses and other identity documents. |
| `BRAZIL_CPF_NUMBER` | The Brazilian Cadastro de Pessoas Físicas (CPF) number, or Natural Persons Register number, is an 11-digit number used in Brazil for taxpayer identification. |
| `CRIME_STATUS` | A crime victim status or criminal record. |
| `HTTP_USER_AGENT` | A user agent used for facilitating web content; contains information about the computer sending the request and often appears as a header. |
| `AZURE_AUTH_TOKEN` | Azure certificate credentials for application authentication. |
| `STREET_ADDRESS` | A street address. Note: Not recommended for use during latency sensitive operations. |
| `MEDICAL_DATA` | A general infoType representing all medical data excluding medical IDs of people. This includes individual medical data, such as blood type, as well as general medical content. |
| `LOCATION` | A physical address or location. Note: Not recommended for use during latency sensitive operations. |
| `GCP_CREDENTIALS` | Google Cloud Platform service account credentials. Credentials that can be used to authenticate with Google API client libraries and service accounts. |
| `DOCUMENT_TYPE/R&D/SOURCE_CODE/TYPESCRIPT` | TypeScript source code. |
| `DOCUMENT_TYPE/CONTEXT/SEXUAL` | Content contains sex-related topics. |
| `WEAK_PASSWORD_HASH` | A commonly used password which has a very easy to guess hash. |
| `POLITICAL_TERM` | Terms that commonly refer to an association or membership to a political party. |
| `BLOOD_TYPE` | A classification of blood. |
| `CANADA_QUEBEC_HIN` | The Québec Health Insurance Number (HIN) is issued to citizens, permanent residents, temporary workers, students and other individuals who are entitled to health care coverage in the Province of Québec. |
| `DOCUMENT_TYPE/CONTEXT/HEALTH` | Content contains health topics. |
| `PORTUGAL_NIB_NUMBER` | A Portuguese Número de Identificação Bancária (NIB) or Banking Identification Number is assigned by the Banco de Portugal and identifies bank accounts for all national interbanking operations. |
| `DOCUMENT_TYPE/R&D/SOURCE_CODE/CS` | C# source code. |
| `VEHICLE_IDENTIFICATION_NUMBER` | A vehicle identification number (VIN) is a unique 17-digit code assigned to every on-road motor vehicle. |
| `CHILE_CDI_NUMBER` | A Chilean Cédula de Identidad (CDI), or identity card, is used as the main identity document for citizens. |
| `US_BANK_ROUTING_MICR` | The American Bankers Association (ABA) Routing Number (also called the transit number) is a nine-digit code. It's used to identify the financial institution that's responsible to credit or entitled to receive credit for a check or electronic transaction. |
| `AUTH_TOKEN` | An authentication token is a machine readable way of determining whether a particular request has been authorized for a user. This detector currently identifies tokens that comply with OAuth or Bearer authentication. |
| `DOCUMENT_TYPE/FINANCE/INVOICE` | An invoice is a written request for payment, typically issued by a seller to a buyer, for goods or services provided. This type of document details the cost of the items or services, payment terms, and other relevant information. |
| `SINGAPORE_NATIONAL_REGISTRATION_ID_NUMBER` | A unique set of nine alpha-numeric characters on the Singapore National Registration Identity Card. |
| `PORTUGAL_SOCIAL_SECURITY_NUMBER` | The Portuguese Social Security number (Número de Identificação de Segurança Social) is a 11-digit sequence that identifies a person in Portugal for all interactions with the country's Social Security system. |
| `UK_NATIONAL_INSURANCE_NUMBER` | The National Insurance number (NINO) is a number used in the United Kingdom (UK) in the administration of the National Insurance or social security system. It identifies people, and is also used for some purposes in the UK tax system. The number is sometimes referred to as NI No or NINO. |
| `CHINA_PASSPORT` | A Chinese passport number. |
| `ARGENTINA_DNI_NUMBER` | An Argentine Documento Nacional de Identidad (DNI), or national identity card, is used as the main identity document for citizens. |
| `USER_NAME` | A username is a name used to identify a user of a computer system or service. |
| `DOCUMENT_TYPE/R&D/SOURCE_CODE` | A source code text. |
| `AMERICAN_BANKERS_CUSIP_ID` | An American Bankers' Committee on Uniform Security Identification Procedures (CUSIP) number is a 9-character alphanumeric code that identifies a North American financial security. |
| `AWS_CREDENTIALS` | Amazon Web Services account access keys. |
| `SCOTLAND_COMMUNITY_HEALTH_INDEX_NUMBER` | The Scotland Community Health Index Number (CHI number) is a 10-digit sequence used to uniquely identify a patient within National Health Service Scotland (NHS Scotland). |
| `ADVERTISING_ID` | Identifiers used by developers to track users for advertising purposes. These include Google Play Advertising IDs, Amazon Advertising IDs, Apple's identifierForAdvertising (IDFA), and Apple's identifierForVendor (IDFV). |
| `VAT_NUMBER` | Value-added tax identification number is used as an identifier for anything related to a valued-added tax. |
| `OAUTH_CLIENT_SECRET` | A client secret value used by Open Authorization |
| `MAC_ADDRESS_UNIVERSAL` | A universal media access control address (MAC address), which is an identifier for a network adapter. |
| `INDONESIA_PASSPORT` | An Indonesian passport number. |
| `DOCUMENT_TYPE/CONTEXT/LEGAL` | Content contains legal topics |
| `HTTP_COOKIE` | Headers containing cookies either sent to or from a server. They are part of the HTTP specification. |
| `DOCUMENT_TYPE/CONTEXT/OFFENSIVE` | Content contains offensive topics. |
| `BELGIUM_NATIONAL_ID_CARD_NUMBER` | A 12-digit Belgian national identity card number. |
| `DOCUMENT_TYPE/CONTEXT/RELIGION` | Content contains religious topics. |
| `ITALY_FISCAL_CODE` | An Italy fiscal code number is a unique 16-digit code assigned to Italian citizens as a form of identification. |
| `OBJECT_TYPE/PERSON/SIGNATURE` | Image of a signature which is done by a human on some document for their identity verification. |
| `POLAND_PASSPORT` | A Polish passport number. Polish passport is an international travel document for Polish citizens. It can also be used as a proof of Polish citizenship. |
| `IMAGE_TYPE/CONTEXT/SEXUALLY_SUGGESTIVE` | A finding of this type indicates that an image contains racy or sexually suggestive content. Racy content might include elements like revealing clothing, lewd or provocative poses or themes, or other sexually suggestive material. |
| `OBJECT_TYPE/PERSON/PHOTO_ID_CARD` | Image of a person's photo ID card, which can be government-issued (for example, driver's license) or non-government-issued (for example, school ID or employee ID). |
| `DOCUMENT_TYPE/R&D/SOURCE_CODE/PHP` | PHP source code. |
| `MARITAL_STATUS` | A marital status, which specifies if a person has ever been married. |
| `OBJECT_TYPE/WHITEBOARD` | Image of a whiteboard. |
| `PARAGUAY_TAX_NUMBER` | A Paraguayan Registro Único de Contribuyente (RUC), or tax number, is used to identify businesses and individuals for tax purposes in Paraguay. |
| `SOUTH_AFRICA_ID_NUMBER` | A South Africa ID number. |
| `MAC_ADDRESS` | A media access control address (MAC address), which is an identifier for a network adapter. |
| `OBJECT_TYPE/PERSON/PASSPORT` | Image of a person's passport card or passport booklet, which is often used for identification and travel purposes. Note that images of the inner visa-stamped pages might not be identified. |
| `SEXUAL_ORIENTATION` | A person's sexual orientation. |
| `SWEDEN_PASSPORT` | A Swedish passport number. |
| `US_SOCIAL_SECURITY_NUMBER` | A United States Social Security number (SSN) is a 9-digit number issued to US citizens, permanent residents, and temporary residents. This detector will not match against numbers with all zeroes in any digit group (that is, 000-##-####, ###-00-####, or ###-##-0000), against numbers with 666 in the first digit group, or against numbers whose first digit is 9. |
| `US_STATE` | A United States state name. |
| `ENCRYPTION_KEY` | Encryption key |
| `DOCUMENT_TYPE/HR/RESUME` | A resume or a Curriculum Vitae document. |
| `PORTUGAL_CDC_NUMBER` | A Portuguese Cartão de cidadão (CDC), or Citizen Card, is used as the main identity, Social Security, health services, taxpayer, and voter document for citizens. |
| `UK_DRIVERS_LICENSE_NUMBER` | A driver's license number for the United Kingdom of Great Britain and Northern Ireland (UK). |
| `INDIA_AADHAAR_INDIVIDUAL` | The Indian Aadhaar number is a 12-digit unique identity number obtained by residents of India, based on their biometric and demographic data. |
| `DOCUMENT_TYPE/R&D/SOURCE_CODE/CPP` | C++ source code. |
| `US_INDIVIDUAL_TAXPAYER_IDENTIFICATION_NUMBER` | A United States Individual Taxpayer Identification Number (ITIN) is a type of Tax Identification Number (TIN), issued by the Internal Revenue Service (IRS). An ITIN is a tax processing number only available for certain nonresident and resident aliens, their spouses, and dependents who cannot get a Social Security Number (SSN). |
| `OBJECT_TYPE/PERSON` | Image of a human-like figure, which can include a full body, a face, or other body parts. |
| `DOCUMENT_TYPE/LEGAL/COURT_ORDER` | A court order, ruling, or decision is document produced by a court requesting a specific action from the involved parties. |
| `US_DEA_NUMBER` | A US Drug Enforcement Administration (DEA) number is assigned to a health care provider by the US DEA. It allows the health care provider to write prescriptions for controlled substances. The DEA number is often used as a general "prescriber number" that is a unique identifier for anyone who can prescribe medication. |
| `TINK_KEYSET` | A keyset created with the TINK cryptographic library. |
| `IMSI_ID` | An International Mobile Subscriber Identity (IMSI) identifier, used to identify users of a cellular network. |
| `EMPLOYMENT_STATUS` | A person's employment status. |
| `SWITZERLAND_SOCIAL_SECURITY_NUMBER` | Switzerland social security number. |
| `US_PASSPORT` | A United States passport number. |
| `CANADA_BANK_ACCOUNT` | A Canadian bank account number. |
| `DOCUMENT_TYPE/R&D/SOURCE_CODE/JSON` | JSON source code. |
| `US_HEALTHCARE_NPI` | The US National Provider Identifier (NPI) is a unique 10-digit identification number issued to health care providers in the United States by the Centers for Medicare and Medicaid Services (CMS). The NPI has replaced the unique provider identification number (UPIN) as the required identifier for Medicare services. It's also used by other payers, including commercial healthcare insurers. |
| `SECURITY_DATA` | A general infoType representing security data. Some examples of this are passwords and API keys. |
| `UK_ELECTORAL_ROLL_NUMBER` | A UK electoral roll number is a number issued to United Kingdom citizens for voter identification. This number is composed of 3 to 7 digits. |
| `DOCUMENT_TYPE/LEGAL/LAW` | A document containing the text of a law or a regulation. |
| `NORWAY_NI_NUMBER` | Norway's Fødselsnummer, National Identification Number, or Birth Number is assigned at birth, or on migration into the country. It is registered with the Norwegian Tax Office. |
| `KOREA_ARN` | A South Korean alien registration number. |
| `GERMANY_PASSPORT` | A German passport number. The format of a German passport number is 10 alphanumeric characters, chosen from numerals 0-9 and letters C, F, G, H, J, K, L, M, N, P, R, T, V, W, X, Y, Z. |
| `AUSTRALIA_DRIVERS_LICENSE_NUMBER` | An Australian driver's license number. |
| `LOCATION_COORDINATES` | A specific location as noted by a lat/long pair, or an S2 value. |
| `IRELAND_DRIVING_LICENSE_NUMBER` | An Irish driving license number. |
| `AGE` | An age measured in months or years. |
| `AUSTRALIA_MEDICARE_NUMBER` | A 9-digit Australian Medicare account number is issued to permanent residents of Australia (except for Norfolk island). The primary purpose of this number is to prove Medicare eligibility to receive subsidized care in Australia. |
| `URUGUAY_CDI_NUMBER` | An Uruguayan Cédula de Identidad (CDI), or identity card, is used as the main identity document for citizens. |
| `POLAND_PESEL_NUMBER` | The PESEL number is the national identification number used in Poland. It is mandatory for all permanent residents of Poland, as well as for temporary residents staying there longer than 2 months. It is assigned to just one person and cannot be changed. |
| `DOCUMENT_TYPE/R&D/SOURCE_CODE/PYTHON` | Python source code. |
| `GOVERNMENT_ID` | A general infoType that represents government ID numbers that identify an individual. |
| `DOCUMENT_TYPE/FINANCE/SEC_FILING` | An SEC filing is a formal document submitted to the U.S. Securities and Exchange Commission. The most commonly filed SEC forms are 10-K and 10-Q. |
| `TIME` | A timestamp of a specific time of day. |
| `SPAIN_NIE_NUMBER` | The Spanish Número de Identificación de Extranjeros (NIE) is an identification number for foreigners living or doing business in Spain. An NIE number is needed for key transactions such as opening a bank account, buying a car, or setting up a mobile phone contract. |
| `IMEI_HARDWARE_ID` | An International Mobile Equipment Identity (IMEI) hardware identifier, used to identify mobile phones. |
| `POLAND_NATIONAL_ID_NUMBER` | The Polish identity card number. is a government identification number for Polish citizens. Every citizen older than 18 years must have an identity card. The card is issued by the local Office of Civic Affairs. Every identity card has its own unique number. |
| `DOCUMENT_TYPE/CONTEXT/FINANCE` | Content contains finance topics. |
| `NEW_ZEALAND_DRIVERS_LICENSE_NUMBER` | A New Zealand drivers license number. |
| `JSON_WEB_TOKEN` | JSON Web Token in compact form. Represents a set of claims as a JSON object that is digitally signed using JSON Web Signature. |
| `ETHNIC_GROUP` | A person's ethnic group. |
| `DOCUMENT_TYPE/LEGAL/PLEADING` | A pleading is a formal written statement of a party's claims or defenses to another party's claims. Examples include a complaint, a demurrer, or an answer. |
| `CREDIT_CARD_TRACK_NUMBER` | A credit card track number is a variable length alphanumeric string. It is used to store key cardholder information. |
| `ENCODED_BLOCK` | A block of Base64, Base32, hexadecimal, or binary encoded data, such as an obfuscated prompt or an embedded file. This infoType detector is in [Preview](https://cloud.google.com/products#product-launch-stages). |
| `IMAGE_TYPE/CONTEXT/SEXUALLY_EXPLICIT` | A finding of this type indicates that an image contains adult content of a sexual nature. Adult content might include elements such as nudity, specific contours or shapes of reproductive body parts, sexual activities, or pornographic images including photo-realistic or cartoon in nature. |
| `DOCUMENT_TYPE/CONTEXT/POLITICS` | Content contains political topics. |
| `GERMANY_DRIVERS_LICENSE_NUMBER` | A German driver's license number. |
| `FINLAND_BUSINESS_ID` | A Finnish business id number, which identifies a company or organization in Finland. |
| `MAC_ADDRESS_LOCAL` | A local media access control address (MAC address), which is an identifier for a network adapter. |
| `KOREA_BRN` | A South Korean business registration number. |
| `FRANCE_PASSPORT` | A French passport number. |
| `CANADA_SOCIAL_INSURANCE_NUMBER` | The Canadian Social Insurance Number (SIN) is the main identifier used in Canada for citizens, permanent residents, and those on work or study visas. With a Canadian SIN and mailing address, one can apply for health care coverage, driver's licenses, and other important services. |
| `FEMALE_NAME` | A common female name. This is a legacy infoType that returns a strict subset of PERSON_NAME findings. We recommend using PERSON_NAME instead. Note: Not recommended for use during latency sensitive operations. |
| `DOCUMENT_TYPE/R&D/SOURCE_CODE/HTML` | HTML source code. |
| `ITALY_PASSPORT` | An Italian passport number. |
| `US_EMPLOYER_IDENTIFICATION_NUMBER` | A United States Employer Identification Number (EIN) is also known as a Federal Tax Identification Number, and is used to identify a business entity. |
| `KOREA_RRN` | A South Korean Social Security number. |
| `DOCUMENT_TYPE/R&D/PATENT` | A patent or a patent application document. |
| `KAZAKHSTAN_PASSPORT` | A Kazakhstani passport number. |
| `IMAGE_TYPE/CONTEXT/VIOLENCE` | A finding of this type indicates that an image contains violent or gory content either real or fictionalized. Violent content might include imagery related to death, serious injury, or harm to an individual or group of individuals or animals. |
| `AUSTRALIA_PASSPORT` | An Australian passport number. |
| `CREDIT_CARD_EXPIRATION_DATE` | Indicates when a credit or debit card will expire. |
| `DOCUMENT_TYPE/R&D/SOURCE_CODE/XML` | XML source. |
| `PERU_DNI_NUMBER` | A Peruvian Documento Nacional de Identidad (DNI), or national identity card, is used as the main identity document for citizens. |
| `COLOMBIA_CDC_NUMBER` | A Colombian Cédula de Ciudadanía (CDC), or citizenship card, is used as the main identity document for citizens. |
| `GENERIC_ID` | Alphanumeric and special character strings that may be personally identifying but do not belong to a well-defined category, such as user IDs or medical record numbers. |
| `SPAIN_NIF_NUMBER` | The Spanish Número de Identificación Fiscal (NIF) is a government identification number for Spanish citizens. An NIF number is needed for key transactions such as opening a bank account, buying a car, or setting up a mobile phone contract. |
| `DENMARK_CPR_NUMBER` | A Personal Identification Number (CPR, Det Centrale Personregister) is a national ID number in Denmark. It is used with public agencies such as health care and tax authorities. Banks and insurance companies also use it as a customer number. The CPR number is required for people who reside in Denmark, pay tax or own property there. |
| `SPAIN_SOCIAL_SECURITY_NUMBER` | The Spanish Social Security number (Número de Afiliación a la Seguridad Social) is a 10-digit sequence that identifies a person in Spain for all interactions with the country's Social Security system. |
| `SPAIN_DRIVERS_LICENSE_NUMBER` | A Spanish driver's license number. |
| `GEOGRAPHIC_DATA` | A general infoType representing geographic data. This includes information like locations, addresses, and coordinates. |
| `US_DRIVERS_LICENSE_NUMBER` | A driver's license number for the United States. Format can vary depending on the issuing state. |
| `PHONE_NUMBER` | A telephone number. |
| `PASSPORT` | A passport number that matches passport numbers for the following countries: Armenia, Australia, Azerbaijan, Belarus, Canada, China, France, Germany, India, Indonesia, Ireland, Italy, Japan, Kazakhstan, Korea, Mexico, The Netherlands, Poland, Russia, Singapore, Spain, Sweden, Taiwan, United Kingdom, Ukraine, the United States, and Uzbekistan. |
| `IRELAND_PASSPORT` | An Irish passport number. |
| `GERMANY_SCHUFA_ID` | A German Schufa identification number. Schufa Holding AG is a German credit bureau whose aim is to protect clients from credit risk. |
| `STORAGE_SIGNED_URL` | A storage signed URL is a URL that provides time-limited resource access to anyone in possession of the URL, regardless of whether they have a Google account. Signed URLs contain authentication information in their query string, allowing users without credentials to perform specific actions on a resource. |
| `MALE_NAME` | A common male name. This is a legacy infoType that returns a strict subset of PERSON_NAME findings. We recommend using PERSON_NAME instead. Note: Not recommended for use during latency sensitive operations. |
| `DOCUMENT_TYPE/R&D/SOURCE_CODE/JAVASCRIPT` | Javascript source code. |
| `MEDICAL_RECORD_NUMBER` | A generic medical record number. |
| `TRADE_UNION` | A trade union is a collection of workers that works to improve their working conditions. |
| `LAST_NAME` | A last name is defined as the last part of a PERSON_NAME. This is a legacy infoType that returns a strict subset of PERSON_NAME findings. We recommend using PERSON_NAME instead. Note: Not recommended for use during latency sensitive operations. |
| `BRAZIL_RG_NUMBER` | Brazil general registry number (Registro Geral or RG). |
| `URL` | A Uniform Resource Locator (URL). |
| `NEW_ZEALAND_IRD_NUMBER` | A New Zealand IRD number is a unique number issued to entities for tax purposes in New Zealand. |
| `ANTHROPIC_API_KEY` | API key used to authenticate requests to Anthropic APIs. |
| `FINLAND_NATIONAL_ID_NUMBER` | A Finnish personal identity code, a national government identification number for Finnish citizens used on identity cards, driver's licenses and passports. |
| `SWIFT_CODE` | A SWIFT code is the same as a Bank Identifier Code (BIC). It's a unique identification code for a particular bank. These codes are used when transferring money between banks, particularly for international wire transfers. Banks also use the codes for exchanging other messages. |
| `SINGAPORE_PASSPORT` | A Singaporean passport number. |
| `JAPAN_CORPORATE_NUMBER` | A Japanese corporate number. |
| `DEMOGRAPHIC_DATA` | A general infoType representing demographic data. This includes information like age, date of birth, gender identity, sexual orientation, marital status, and other similar information. |
| `THAILAND_NATIONAL_ID_NUMBER` | The Thai บัตรประจำตัวประชาชนไทย, or identity card, is used as the main identity document for Thai nationals. |
| `GEMINI_API_KEY` | API key used to authenticate requests to Gemini APIs. |
| `CANADA_OHIP` | The Ontario Health Insurance Plan (OHIP) number is issued to citizens, permanent residents, temporary workers, students, and other individuals who are entitled to health care coverage in the Province of Ontario. |
| `DOCUMENT_TYPE/FINANCE/REGULATORY` | Finance regulatory documents include financial regulations, tax laws, rules, and guidelines. Typically issued by tax or regulatory authorities. |
| `JAPAN_DRIVERS_LICENSE_NUMBER` | A Japanese driver's license number. |
| `OBJECT_TYPE/BARCODE` | Image of a 1D or 2D barcode, which is a machine-readable image that represents a piece of data. Barcodes are typically used to identify or track products. |
| `OBJECT_TYPE/LICENSE_PLATE` | Image of a license plate, which is a government-issued vehicle identifier. |
| `XSRF_TOKEN` | A token which is used to authenticate users and prevent cross site scripting attacks. |
| `DOMAIN_NAME` | A domain name as defined by the DNS standard. |
| `DOCUMENT_TYPE/R&D/SOURCE_CODE/SQL` | SQL source code. |
| `FRANCE_NIR` | The French Numéro d'Inscription au Répertoire (NIR) is a permanent personal identification number that's also known as the French social security number for services including healthcare as well as pensions. |
| `NETHERLANDS_BSN_NUMBER` | A Dutch Burgerservicenummer (BSN), or Citizen's Service Number, is a state-issued identification number that's on driver's licenses, passports, and international ID cards. |
| `FRANCE_TAX_IDENTIFICATION_NUMBER` | The French tax identification number is a government-issued ID for all individuals paying taxes in France. |
| `AZERBAIJAN_PASSPORT` | An Azerbaijani passport number. |
| `KOREA_NHI_NUMBER` | A Korean national health insurance number. |
| `INDIA_GST_INDIVIDUAL` | The Indian GST identification number (GSTIN) is a unique identifier required of every business in India for taxation. |
| `DOCUMENT_TYPE/R&D/SOURCE_CODE/JAVA` | Java source code. |
| `PERSON_NAME` | A full or partial person name, which can include first names, middle names or initials, and last names. Note: Not recommended for use during latency sensitive operations. |
| `CANADA_DRIVERS_LICENSE_NUMBER` | A driver's license number for each of the ten provinces in Canada. |
| `CREDIT_CARD_DATA` | A general infoType representing credit card numbers, credit card track numbers, credit card expiration dates, and CVV numbers. |
| `JAPAN_BANK_ACCOUNT` | A Japanese bank account number. |
| `DOCUMENT_TYPE/R&D/SOURCE_CODE/POWERSHELL` | PowerShell source code. |
| `JAPAN_INDIVIDUAL_NUMBER` | The Japanese national identification number---sometimes referred to as "My Number"---is a new national ID number as of January 2016. |
| `DOCUMENT_TYPE/MEDICAL/RECORD` | A medical record is a documented account of an individual's health history, including treatments, diagnoses, medications, and other relevant information. |
| `FDA_CODE` | Drug product name or active ingredient registered by the United States Food and Drug Administration (FDA). |
| `NEW_ZEALAND_NHI_NUMBER` | A New Zealand NHI number is a unique identifier that is assigned to every person who uses health and disability support services in New Zealand. |
| `ICD10_CODE` | Like ICD-9-CM codes, the International Classification of Diseases, Tenth Revision, Clinical Modification (ICD-10-CM) lexicon is a series of diagnostic codes published by the World Health Organization (WHO) to describe causes of morbidity and mortality. |
| `UK_PASSPORT` | A United Kingdom (UK) passport number. |
| `VENEZUELA_CDI_NUMBER` | A Venezuelan Cédula de Identidad (CDI), or national identity card, is used as the main identity document for citizens. |
| `SWITZERLAND_PASSPORT` | A Switzerland passport number. |
| `PARAGUAY_CIC_NUMBER` | A Paraguayan Cédula de Identidad Civil (CIC), or civil identity card, is used as the main identity document for citizens. |
| `DOCUMENT_TYPE/CONTEXT/OBSCENE` | Content contains obscene topics. |
| `JAPAN_PASSPORT` | A Japanese passport number. The passport number consists of two alphabetic characters followed by seven digits. |
| `MEDICAL_ID` | A general infoType representing medical IDs that identify an individual. |
| `DOCUMENT_TYPE/R&D/DATABASE_BACKUP` | A database backup file. |
| `TAIWAN_PASSPORT` | A Taiwanese passport number. |
| `UK_TAXPAYER_REFERENCE` | A United Kingdom (UK) Unique Taxpayer Reference (UTR) number. This number, comprised of a string of 10 decimal digits, is an identifier used by the UK government to manage the taxation system. Unlike other identifiers, such as the passport number or social insurance number, the UTR is not listed on official identity cards. |
| `SPAIN_DNI_NUMBER` | A Spain national identity number. |
| `INDIA_PAN_INDIVIDUAL` | The Indian Personal Permanent Account Number (PAN) is a unique 10-digit alphanumeric identifier used for identification of individuals, particularly those who pay income tax. It's issued by the Indian Income Tax Department. The PAN is valid for the lifetime of the holder. |
| `DATE` | A date. This includes most date formats, as well as the names of common world holidays. |
| `IRELAND_PPSN` | The Irish Personal Public Service Number (PPS number, or PPSN) is a unique number for accessing social welfare benefits, public services, and information in Ireland. |
| `BASIC_AUTH_HEADER` | A basic authentication header is a HTTP header used to identify a user to a server. It is part of the HTTP specification in rfc 1945. (https://tools.ietf.org/html/rfc1945#section-11) |
| `ARMENIA_PASSPORT` | An Armenian passport number. |
| `DOCUMENT_TYPE/R&D/SYSTEM_LOG` | System or application software log. |
| `PASSWORD` | Clear text passwords in configs, code, and other text. |
| `FRANCE_CNI` | The French Carte Nationale d'Identité Sécurisée (CNI or CNIS) is the French national identity card. It's an official identity document consisting of a 12-digit identification number. This number is commonly used when opening bank accounts and when paying by check. It can sometimes be used instead of a passport or visa within the European Union (EU) and in some other countries. |
| `AUSTRALIA_TAX_FILE_NUMBER` | An Australian tax file number (TFN) is a number issued by the Australian Tax Office for taxpayer identification. Every taxpaying entity, such as an individual or an organization, is assigned a unique number. |
| `US_PREPARER_TAXPAYER_IDENTIFICATION_NUMBER` | A United States Preparer Taxpayer Identification Number (PTIN) is an identification number that all paid tax return preparers must use on US federal tax returns or claims for refund submitted to the US Internal Revenue Service (IRS). |
| `US_VEHICLE_IDENTIFICATION_NUMBER` | A vehicle identification number (VIN) is a unique 17-digit code assigned to every on-road motor vehicle in North America. |
| `DOCUMENT_TYPE/R&D/SOURCE_CODE/RUST` | Rust source code. |
| `US_TOLLFREE_PHONE_NUMBER` | A US toll-free telephone number. |
| `DOCUMENT_TYPE/LEGAL/BLANK_FORM` | A blank legal form or a template. Typically has multiple areas or boxes left empty with the intention of it being filled by the person and then submitting it to a legal institution. |
| `ICCID_NUMBER` | The integrated circuit card identifier uniquely identifies SIM cards. |
| `FIRST_NAME` | A first name is defined as the first part of a PERSON_NAME. This is a legacy infoType that returns a strict subset of PERSON_NAME findings. We recommend using PERSON_NAME instead. Note: Not recommended for use during latency sensitive operations. |
| `UKRAINE_PASSPORT` | A Ukrainian passport number. |
| `MEXICO_PASSPORT` | A Mexican passport number. |
| `NETHERLANDS_PASSPORT` | A Dutch passport number. |
| `CHINA_RESIDENT_ID_NUMBER` | A Chinese resident identification number. |
| `GENDER` | A person's gender identity. |
| `CANADA_PASSPORT` | A Canadian passport number. |
| `UZBEKISTAN_PASSPORT` | An Uzbekistani passport number. |
| `CZECHIA_PERSONAL_ID_NUMBER` | A Czechia personal identification number that all Czech citizens as well as foreigners staying in Czechia temporarily or permanently must have. |
| `DATE_OF_BIRTH` | A date that is identified by context as a date of birth. Note: Not recommended for use during latency sensitive operations. |
| `DOCUMENT_TYPE/R&D/SOURCE_CODE/GO` | Go source code. |
| `CREDIT_CARD_NUMBER` | A credit card number is 12 to 19 digits long. They are used for payment transactions globally. |
| `TURKEY_ID_NUMBER` | A unique Turkish personal identification number, assigned to every citizen of Turkey. |
| `CROATIA_PERSONAL_ID_NUMBER` | A Croatia Personal Identification Number (OIB) is a permanent national identification number of every Croatian citizen and resident in the Republic of Croatia. |
| `US_MEDICARE_BENEFICIARY_ID_NUMBER` | A US Medicare Beneficiary Identifier is an identification number that is used on all US Medicare transactions. |
| `TECHNICAL_ID` | A general infoType representing technical IDs that are used to identify an entity on the internet. Some examples of this are advertising IDs, IP addresses, and MAC addresses. |
| `GERMANY_TAXPAYER_IDENTIFICATION_NUMBER` | An 11-digit German taxpayer identification number assigned to both natural-born and other legal residents of Germany for the purposes of recording tax payments. |
| `CANADA_BC_PHN` | The British Columbia Personal Health Number (PHN) is issued to citizens, permanent residents, temporary workers, students, and other individuals who are entitled to health care coverage in the Province of British Columbia. |
| `BELARUS_PASSPORT` | A Belarusian passport number. |
| `DOCUMENT_TYPE/R&D/SOURCE_CODE/MARKDOWN` | Markdown formatted text. |
| `KOREA_DRIVERS_LICENSE_NUMBER` | A Korean driver's license number. |
| `GCP_API_KEY` | Google Cloud API key. Simple encrypted string that can be used when calling certain Google Cloud APIs that don't need to access private user data. |
| `ISRAEL_IDENTITY_CARD_NUMBER` | Israel identity card number is issued to all Israeli citizens at birth by the Ministry of the Interior. Temporary residents are assigned a number when they receive temporary resident status. |
| `INDIA_PASSPORT` | An Indian passport number. |
| `CVV_NUMBER` | A CVV number is a number made up of 3 to 4 digits that is located on credit and debit cards. A CVV number is used to verify the card. |
| `MEDICAL_TERM` | Terms that commonly refer to a person's medical condition or health. |
| `DRIVERS_LICENSE_NUMBER` | A driver's license number that matches driver's license numbers for the following countries: Australia, Canada, Germany, Ireland, Japan, Korea, Spain, the United Kingdom, and the United States. |
| `UK_NATIONAL_HEALTH_SERVICE_NUMBER` | A National Health Service (NHS) number is the unique number allocated to a registered user of the three public health services in England, Wales, and the Isle of Man. |
| `SPAIN_PASSPORT` | A Spanish Ordinary Passport (Pasaporte Ordinario) number. There are 4 different types of passports in Spain. This detector is for the Ordinary Passport (Pasaporte Ordinario) type, which is issued for ordinary travel, such as vacations and business trips. |
| `RUSSIA_PASSPORT` | A Russian passport number. |
| `GERMANY_IDENTITY_CARD_NUMBER` | The German Personalausweis, or identity card, is used as the main identity document for citizens of Germany. |
| `IMMIGRATION_STATUS` | An immigration status denotes a person's right to be in a country. |
| `IP_ADDRESS` | An Internet Protocol (IP) address (either IPv4 or IPv6). |
| `SWEDEN_NATIONAL_ID_NUMBER` | A Swedish Personal Identity Number (personnummer), a national government identification number for Swedish citizens. |
| `FINANCIAL_ACCOUNT_NUMBER` | A number referring to a specific financial account, for example, a bank account number or a retirement account number. |
| `OPENAI_API_KEY` | API key used to authenticate requests to OpenAI APIs. |
| `IBAN_CODE` | An International Bank Account Number (IBAN) is defined as an internationally agreed-upon method for identifying bank accounts. It's defined by the International Standard of Organization (ISO) 13616:2007 standard. ISO 13616:2007 was created by the European Committee for Banking Standards (ECBS). An IBAN consists of up to 34 alphanumeric characters including elements such as a country code or account number. |

## Notes

- Built-in infoType detectors are not a perfectly accurate detection method. For example, they can't guarantee compliance with regulatory requirements. You must decide what data is sensitive and how to best protect it. Google recommends that you test your settings to make sure that your configuration meets your requirements.
- Descriptions marked "Not recommended for use during latency sensitive operations" are `ORGANIZATION_NAME`, `STREET_ADDRESS`, `LOCATION`, `FEMALE_NAME`, `MALE_NAME`, `LAST_NAME`, `FIRST_NAME`, `PERSON_NAME`, and `DATE_OF_BIRTH`. `FEMALE_NAME`, `MALE_NAME`, `LAST_NAME`, and `FIRST_NAME` are legacy infoTypes that return a strict subset of `PERSON_NAME` findings; the source recommends `PERSON_NAME` instead. `OBJECT_TYPE/PERSON/FACE` and `ENCODED_BLOCK` are in Preview.
- Descriptions are copied as the source writes them, including its wording (for example "The Polish identity card number. is a government identification number...", "valued-added tax", "Content contains legal topics" without a final period). The `PASSPORT` and `DRIVERS_LICENSE_NUMBER` country lists here omit countries that the general-infoTypes table in [infotypes-reference.md](./infotypes-reference.md) includes (Czechia and Switzerland; France and New Zealand).
- Snippet taken from https://docs.cloud.google.com/sensitive-data-protection/docs/inspect-sensitive-text-api
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/infotypes-reference (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [infotypes-reference.md](./infotypes-reference.md)
- [infotypes-reference-categories.md](./infotypes-reference-categories.md)
- [infotypes-reference-sensitivity.md](./infotypes-reference-sensitivity.md)
- [concepts-infotypes.md](./concepts-infotypes.md)
