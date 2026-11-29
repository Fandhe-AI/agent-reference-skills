---
source: https://docs.cloud.google.com/document-ai/docs/processors-list
---

# Document AI Processors List

Detailed information on all processors offered by Document AI: API type IDs, release stage, processor versions, page limits, uptraining, supported languages and regions. All Document AI processors adhere to the Data Processing and Security Terms. Specific processor limits apply in addition to the overall product quotas and limits (https://docs.cloud.google.com/document-ai/quotas).

## Signature / Usage

Snippet taken from https://docs.cloud.google.com/document-ai/docs/enterprise-document-ocr (online request URL; the processor version can be `pretrained-TYPE-vX.X-YYYY-MM-DD`, `stable` or `rc`):

```text
POST https://LOCATION-documentai.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID/processorVersions/PROCESSOR_VERSION:process
```

## Options / Props

### Processor summary

| Processor | Type in API | Category | Functions | Max pages (online / batch / imageless) | Uptraining |
|-----------|-------------|----------|-----------|----------------------------------------|------------|
| Enterprise Document OCR | `OCR_PROCESSOR` | Digitize | OCR, Quality Analysis | 15 / 500 / 30 | No |
| Custom Extractor | `CUSTOM_EXTRACTION_PROCESSOR` | Extract | OCR, Entity Extraction | 15 / 200 / 30 | No |
| Form Parser | `FORM_PARSER_PROCESSOR` | Extract | OCR, Form Parsing, Entity Extraction | 15 / 100 / 30 | No |
| Layout Parser | `LAYOUT_PARSER_PROCESSOR` | Extract | Layout Parsing, Document Chunking | 15 / 500 / 30 | No |
| Bank Statement Parser | `BANK_STATEMENT_PROCESSOR` | Pretrained | OCR, Entity Extraction | 15 / 30 / 30 | No |
| W2 Parser | `FORM_W2_PROCESSOR` | Pretrained | OCR, Entity Extraction | 15 / 15 / 15 | Yes |
| Identity Document Proofing Parser | `ID_PROOFING_PROCESSOR` | Pretrained | OCR, Quality Analysis | 2 / 2 / 2 | No |
| Pay Slip Parser | `PAYSTUB_PROCESSOR` | Pretrained | OCR, Entity Extraction | 15 / 50 / 30 | Yes |
| US Driver License Parser | `US_DRIVER_LICENSE_PROCESSOR` | Pretrained | OCR, Entity Extraction | 2 / 2 / 2 | No |
| Expense Parser | `EXPENSE_PROCESSOR` | Pretrained | OCR, Entity Extraction | 10 / 10 / 10 | Yes |
| Invoice Parser | `INVOICE_PROCESSOR` | Pretrained | OCR, Entity Extraction | 15 / 200 / 30 | Yes |
| Custom Classifier | `CUSTOM_CLASSIFICATION_PROCESSOR` | Classify | OCR, Classification | 15 / 200 / 30 | No |
| Custom Splitter | `CUSTOM_SPLITTING_PROCESSOR` | Classify | OCR, Classification, Splitting | 15 / 1000 / 30 | No |

### Processor versions: Enterprise Document OCR (`OCR_PROCESSOR`)

| Version ID | Channel / Maturity | Description |
|------------|--------------------|-------------|
| `pretrained-ocr-v1.2-2022-11-10` | Stable / GA | Frozen model version of v1.0, frozen in a container image for up to 18 months. |
| `pretrained-ocr-v2.0-2023-06-02` | Stable / GA | Production-ready model specialized for document use cases. Includes access to all OCR add-ons. |
| `pretrained-ocr-v2.1-2024-08-07` | Stable / GA | Better printed text recognition, more precise checkbox detection, more accurate reading order. |
| `pretrained-ocr-v2.1.1-2025-01-31` | Release candidate / Public Preview | Similar to v2.1; available in all regions except `US`, `EU`, and `asia-southeast1`. |

### Processor versions: Custom Extractor (`CUSTOM_EXTRACTION_PROCESSOR`)

| Version ID | Channel / Maturity | Description |
|------------|--------------------|-------------|
| `pretrained-foundation-model-v1.5-2025-05-05` | Stable / GA | Production-ready candidate powered by Gemini 2.5 Flash LLM. |
| `pretrained-foundation-model-v1.5-pro-2025-06-20` | Stable / GA | Powered by Gemini 2.5 Pro LLM; quota of up to 30 pages per minute for online process requests; improved quality compared to v1.5, may have higher latency. |
| `pretrained-foundation-model-v1.5.1-2025-08-07` | Release candidate / Public Preview | Gemini 2.5 Flash LLM; same features as v1.5, improved adaptive few-shot learning. |
| `pretrained-foundation-model-v1.6-pro-2025-12-01` | Release candidate / Public Preview | Gemini 3 Pro LLM. Uses the Vertex AI Gemini global endpoint; not compliant with Data Residency (DMZ) standards (requests in US and EU endpoints might route anywhere globally). |
| `pretrained-foundation-model-v1.6-2026-01-13` | Release candidate / Public Preview | Gemini 3 Flash LLM. Same global-endpoint / Data Residency (DMZ) caveat. |
| `pretrained-foundation-model-v3.1-lite-2026-07-15` | Release candidate / Public Preview | Gemini 3.1 Lite LLM. Supports fine-tuning and Multi-Region Endpoints (mREPs) in the US and EU. CMEK is not fully supported in all regions and certain details are not encrypted; support requires being allowlisted (contact your Google Cloud account team). |
| `pretrained-foundation-model-v3.1-lite-2026-10-08` | Stable / GA | Gemini 3.1 Lite LLM. Doesn't support fine-tuning. Supports mREPs in the US and EU. |
| `pretrained-foundation-model-v3.5-2026-05-26` | Release candidate / Public Preview | Gemini 3.5 Flash LLM. |

### Processor versions: Form Parser (`FORM_PARSER_PROCESSOR`)

| Version ID | Channel / Maturity | Description |
|------------|--------------------|-------------|
| `pretrained-form-parser-v1.0-2020-09-23` | Stable / GA | Legacy version. For best quality and full feature set, use Form Parser v2.0. |
| `pretrained-form-parser-v2.0-2022-11-10` | Stable / GA | Recommended. Generic entities (`email`, `phone`, `url`, `date_time`, `address`, `person`, `organization`, `quantity`, `price`, `id`, `page_number`), upgraded table, KVP and checkbox model, more than 200 languages. |
| `pretrained-form-parser-v2.1-2023-06-26` | Release Candidate / Public Preview | Same model as v2.0 with native text extraction from digital PDF files enabled. |

### Processor versions: Layout Parser (`LAYOUT_PARSER_PROCESSOR`)

| Version ID | Channel / Maturity | Description |
|------------|--------------------|-------------|
| `pretrained-layout-parser-v1.0-2024-06-03` | Stable / GA | Default pre-trained processor version. |
| `pretrained-layout-parser-v1.5-2025-08-25` | Release Candidate / Public Preview | Gemini 2.5 Flash LLM for better layout analysis on PDF files; for non-PDF files same behavior as v1.0. |
| `pretrained-layout-parser-v1.5-pro-2025-08-25` | Release Candidate / Public Preview | Gemini 2.5 Pro LLM; higher latency than v1.5; non-PDF same as v1.0. |
| `pretrained-layout-parser-v1.6-pro-2025-12-01` | Release Candidate / Public Preview | Gemini 3.0 Pro LLM. Vertex AI Gemini global endpoint; not compliant with Data Residency (DMZ) standards. |
| `pretrained-layout-parser-v1.6-2026-01-13` | Release Candidate / Public Preview | Gemini 3.0 Flash LLM. Same global-endpoint caveat. |
| `pretrained-layout-parser-v3.1-lite-2026-08-11` | Release Candidate / Public Preview | Gemini 3.1 Flash Lite LLM. |
| `pretrained-layout-parser-v3.5-2026-07-09` | Stable / GA | Gemini 3.5 Flash LLM. |

### Processor versions: pretrained parsers

| Processor | Version ID | Channel / Maturity | Notes |
|-----------|------------|--------------------|-------|
| Bank Statement | `pretrained-bankstatement-v1.0-2021-08-08`, `pretrained-bankstatement-v1.1-2021-08-13`, `pretrained-bankstatement-v2.0-2021-12-10`, `pretrained-bankstatement-v5.0-2023-12-06` | Stable / GA | |
| Bank Statement | `pretrained-bankstatement-v3.0-2022-05-16` | Stable / GA | This version assumes that the input file contains a single bank statement. Unlike the default version, this version does not check the input file for bank statements and will not return an error if no bank statements are found. |
| Bank Statement | `pretrained-bankstatement-v4.0-2023-07-31` | Release Candidate / Public Preview | |
| W2 | `pretrained-w2-v1.0-2020-10-01`, `pretrained-w2-v1.1-2022-01-27` | Stable / GA | |
| W2 | `pretrained-w2-v1.2-2022-01-28` | Stable / GA | Additional fields detected: `AllocatedTips`, `ControlNumber`, `DependentCareBenefits`, `EIN`, `EmployeeAddress`, `EmployeeName`, `EmployerNameAndAddress`, `EmployerStateIdNumber_Line1`, `FederalIncomeTaxWithheld`, `FormYear`, `LocalIncomeTax_Line1`, `LocalityName_Line1`, `LocalWagesTipsEtc_Line1`, `MedicareTaxWithheld`, `MedicareWagesAndTips`, `NonqualifiedPlans`, `SocialSecurityTaxWithheld`, `SocialSecurityTips`, `SocialSecurityWages`, `SSN`, `State_Line1`, `StateIncomeTax_Line1`, `StateWagesTipsEtc_Line1`, `WagesTipsOtherCompensation`. Quality improvements and supporting new fields; does not include splitter. |
| W2 | `pretrained-w2-v2.0-2022-03-30` | Release Candidate / Public Preview | Additional fields detected: `AllocatedTips`, `ControlNumber`, `DependentCareBenefits`, `EIN`, `EmployeeAddress_AdditionalStreetAddressOrPostalBox`, `EmployeeAddress_City`, `EmployeeAddress_State`, `EmployeeAddress_StreetAddressOrPostalBox`, `EmployeeAddress_Zip`, `EmployeeName_FirstName`, `EmployeeName_LastName`, `EmployeeName_MiddleNameOrInitial`, `EmployerAddress_AdditionalStreetAddressOrPostalBox`, `EmployerAddress_City`, `EmployerAddress_State`, `EmployerAddress_StreetAddressOrPostalBox`, `EmployerAddress_Zip`, `EmployerName`, `EmployerStateIdNumber_Line1`, `FederalIncomeTaxWithheld`, `FormYear`, `LocalIncomeTax_Line1`, `LocalWagesTipsEtc_Line1`, `LocalityName_Line1`, `MedicareTaxWithheld`, `MedicareWagesAndTips`, `NonqualifiedPlans`, `SSN`, `SocialSecurityTaxWithheld`, `SocialSecurityTips`, `SocialSecurityWages`, `StateIncomeTax_Line1`, `StateWagesTipsEtc_Line1`, `State_Line1`, `WagesTipsOtherCompensation`, `a_Code`, `a_Value`, `b_Code`, `b_Value`, `c_Code`, `c_Value`, `d_Code`, `d_Value`. Quality improvements and support for box 12 fields and fine-grained predictions of `EmployeeName`, `EmployeeAddress`, and `EmployerNameAndAddress`, all of which are no longer part of the output and are replaced with additional fields. |
| W2 | `pretrained-w2-v2.1-2022-06-08` | Stable / GA | Similar to version `pretrained-w2-v2.0-2022-03-30` with further quality enhancements and introducing one more entity `EmployeeName_Suffix`. |
| Identity Document Proofing | `pretrained-id-proofing-v1.0-2022-10-03` | Stable / GA | |
| Identity Document Proofing | `pretrained-id-proofing-v1.1-2023-05-18` | Release Candidate / Public Preview | Additional field `fraud_signals_photocopy_detection`. Additional photocopy detection signal |
| Identity Document Proofing | `pretrained-id-proofing-v1.2-2023-10-04` | Release Candidate / Public Preview | Additional field `fraud_signals_photocopy_detection`. |
| Pay Slip | `pretrained-paystub-v1.0-2021-03-19`, `pretrained-paystub-v1.2-2021-12-10`, `pretrained-paystub-v3.0-2023-12-06` | Stable / GA | |
| Pay Slip | `pretrained-paystub-v1.1-2021-08-13` | Stable / GA | Additional fields `net_pay`, `net_pay_ytd`, `employee_account_number`. Quality improvement and new fields support; |
| Pay Slip | `pretrained-paystub-v2.0-2022-05-17` | Release Candidate / Public Preview | This version assumes that the input file contains a single pay slip. Unlike the default version, this version does not check the input file for pay slips and will not return an error if no pay slips are found. Quality improvement, new fields support and new schema: `earning_item` (`earning_item/earning_type`, `earning_item/earning_rate`, `earning_item/earning_hours`, `earning_item/earning_this_period`, `earning_item/earning_ytd`), `deduction_item` (`deduction_item/deduction_type`, `deduction_item/deduction_this_period`, `deduction_item/deduction_ytd`), `direct_deposit_item` (`direct_deposit_item/direct_deposit`, `direct_deposit_item/employee_account_number`), `tax_item` (`tax_item/tax_type`, `tax_item/tax_this_period`, `tax_item/tax_ytd`), `federal_additional_tax`, `federal_allowance`, `federal_marital_status`, `state_additional_tax`, `state_allowance`, `state_marital_status`; Bonus, Commissions, Holiday, Overtime, Regular Pay and Vacation are now part of `earning_item/earning_this_period` (YTD in `earning_item/earning_ytd`). Async page limit is 10. |
| Pay Slip | `pretrained-paystub-v2.0-2022-07-22` | Stable / GA | Quality improvement and uptraining enhancements. |
| US Driver License | `pretrained-us-driver-license-v1.0-2021-06-14` | Stable / GA | |
| Expense | `pretrained-expense-v1.1-2021-04-09` | Stable / GA | Fine-tuned version of the v1.0 processor. Launched in April 2021. |
| Expense | `pretrained-expense-v1.3.2-2024-09-11` | Release Candidate / Public Preview | Additional fields `credit_card_last_four_digits`, `line_item/quantity`, `payment_type`; additional language `ja`. A fine-tuned upgrade to v1.3 with an enhanced underlying vision model. |
| Expense | `pretrained-expense-v1.4-2022-11-18` | Stable / GA | Additional fields `traveler_name`, `reservation_id`, `line_item/transaction_date`; additional languages `ja`, `it`, `pt`. Performance improvements and support for uptraining. Maximum pages (online/synchronous requests) limit has been increased to 15. Discontinued in the United States (US) and European Union (EU) starting April 30, 2025. |
| Expense | `pretrained-expense-v1.4.2-2024-09-12` | Stable / GA | Additional fields `traveler_name`, `reservation_id`, `line_item/transaction_date`; additional languages `ja`, `it`, `pt`. An upgrade to v1.4 with an enhanced underlying vision model. |
| Invoice | `pretrained-invoice-v1.1-2021-04-09` | Stable / GA | |
| Invoice | `pretrained-invoice-v1.2-2022-02-18` | Stable / GA | Deprecation is planned soon. |
| Invoice | `pretrained-invoice-v1.3-2022-07-15` | Stable / GA | Additional languages `it`, `pt`, `ro`, `sv`, `et`, `lv`, `lt`. Uptrainable processor version. Maximum pages (online/synchronous requests) has been increased to 15. |
| Invoice | `pretrained-invoice-v1.4-2022-10-21` | Release Candidate / Public Preview | Uptrainable processor version. Maximum pages (online/synchronous requests) has been increased to 15. |
| Invoice | `pretrained-invoice-v1.5-2023-09-15` | Release Candidate / Public Preview | |
| Invoice | `pretrained-invoice-v2.0-2023-12-06` | Stable / GA | Not available in the `asia-south1` region. |
| Custom Classifier | `pretrained-classifier-v1.5-2025-08-05` | Stable / GA | Production-ready model powered by the Gemini 2.5 Flash LLM. Also includes advanced OCR features. This pre-trained model can be used without prior training. It supports zero-shot classification and provides better support for the catch-all class. |
| Custom Classifier | `pretrained-classifier-v1.6-2026-03-09` | Release Candidate / Public Preview | Gemini 3.1 Flash LLM. Does not support data residency. |
| Custom Classifier | `pretrained-classifier-v1.6-pro-2026-03-09` | Release Candidate / Public Preview | Gemini 3.1 Pro LLM. Does not support data residency. |
| Custom Splitter | `pretrained-splitter-v1.5-2025-07-14` | Stable / GA | GA model powered by the Gemini 2.5 Flash LLM. This pre-trained model can be used without prior training. It supports zero-shot splitting and classification. (Processor note: i18n can be supported through custom training options only.) |
| Custom Splitter | `pretrained-splitter-v1.6-2026-03-09`, `pretrained-splitter-v1.6-pro-2026-03-09` | Release Candidate / Public Preview | Gemini 3.1 Flash / Pro LLM. Do not support data residency. |

### Fields detected in the earliest version

Full lists of fields, enriched fields and normalized fields, as listed in the source (child fields of a parent are listed after it).

| Processor | Fields |
|-----------|--------|
| Bank Statement | `account_number`, `account_type`, `bank_address`, `bank_name`, `client_address`, `client_name`, `ending_balance`, `starting_balance`, `statement_date`, `statement_end_date`, `statement_start_date`, `table_item`, `table_item/transaction_deposit`, `table_item/transaction_deposit_date`, `table_item/transaction_deposit_description`, `table_item/transaction_withdrawal`, `table_item/transaction_withdrawal_date`, `table_item/transaction_withdrawal_description`. Enriched: `bank_address`, `bank_name`. Normalized: `ending_balance`, `starting_balance`, `statement_date`, `statement_end_date`, `statement_start_date`, `table_item/transaction_deposit`, `table_item/transaction_deposit_date`, `table_item/transaction_withdrawal`, `table_item/transaction_withdrawal_date`. |
| W2 | `ControlNumber`, `EIN`, `EmployeeAddress`, `EmployeeName`, `EmployerNameAndAddress`, `FederalIncomeTaxWithheld`, `MedicareTaxWithheld`, `MedicareWagesAndTips`, `SSN`, `SocialSecurityTaxWithheld`, `SocialSecurityWages`, `WagesTipsOtherCompensation`. Enriched: `EmployerNameAndAddress`, `EIN`. |
| Identity Document Proofing | `fraud_signals_is_identity_document`, `fraud_signals_suspicious_words`, `evidence_suspicious_word`, `evidence_inconclusive_suspicious_word`, `fraud_signals_image_manipulation`, `fraud_signals_online_duplicate (US only)`, `fraud_signals_photocopy_detection`, `evidence_hostname (US only)`, `evidence_thumbnail_url (US only)`. Normalized: `fraud_signals_image_manipulation`, `fraud_signals_online_duplicate (US only)`, `fraud_signals_is_identity_document`, `fraud_signals_suspicious_words`. |
| Pay Slip | `bonus`, `bonus_ytd`, `commissions`, `commissions_ytd`, `direct_deposit`, `employee_account_number (Added in "pretrained-paystub-v1.1-2021-08-13")`, `employee_address`, `employee_name`, `employer_address`, `employer_name`, `end_date`, `gross_earnings`, `gross_earnings_ytd`, `holiday`, `holiday_ytd`, `net_pay (Added in "pretrained-paystub-v1.1-2021-08-13")`, `net_pay_ytd (Added in "pretrained-paystub-v1.1-2021-08-13")`, `overtime`, `overtime_ytd`, `pay_date`, `regular_pay`, `regular_pay_ytd`, `ssn`, `start_date`, `vacation`, `vacation_ytd`. Enriched: `employer_address`, `employer_name`. Normalized: `bonus`, `bonus_ytd`, `commissions`, `commissions_ytd`, `direct_deposit`, `end_date`, `gross_earnings`, `gross_earnings_ytd`, `holiday`, `holiday_ytd`, `net_pay`, `net_pay_ytd`, `overtime`, `overtime_ytd`, `pay_date`, `regular_pay`, `regular_pay_ytd`, `start_date`, `vacation`, `vacation_ytd`. |
| US Driver License | `Family Name`, `Given Names`, `Document Id`, `Expiration Date`, `Date Of Birth`, `Issue Date`, `Address`, `Portrait`. Normalized: `Date Of Birth`, `Expiration Date`, `Issue Date`. |
| Expense | `credit_card_last_four_digits`, `currency`, `end_date`, `net_amount`, `payment_type`, `purchase_time`, `receipt_date`, `start_date`, `supplier_address`, `supplier_city`, `supplier_name`, `tip_amount`, `total_amount`, `total_tax_amount`, `line_item`, `line_item/amount`, `line_item/description`, `line_item/product_code`. Enriched: `supplier_address`, `supplier_name`, `supplier_phone`. Normalized: `currency`, `total_amount`, `total_tax_amount`, `net_amount`, `receipt_date`, `purchase_time`, `start_date`, `end_date`, `line_item/amount`, `line_item/payment_date`, `line_item/payment_amount`. |
| Invoice | `amount_paid_since_last_invoice`, `carrier`, `currency`, `currency_exchange_rate`, `delivery_date`, `due_date`, `freight_amount`, `invoice_date`, `invoice_id`, `line_item`, `line_item/amount`, `line_item/description`, `line_item/product_code`, `line_item/purchase_order`, `line_item/quantity`, `line_item/unit`, `line_item/unit_price`, `net_amount`, `payment_terms`, `purchase_order`, `receiver_address`, `receiver_email`, `receiver_name`, `receiver_phone`, `receiver_tax_id`, `receiver_website`, `remit_to_address`, `remit_to_name`, `ship_from_address`, `ship_from_name`, `ship_to_address`, `ship_to_name`, `supplier_address`, `supplier_email`, `supplier_iban`, `supplier_name`, `supplier_payment_ref`, `supplier_phone`, `supplier_registration`, `supplier_tax_id`, `supplier_website`, `total_amount`, `total_tax_amount`, `vat`, `vat/amount`, `vat/category_code`, `vat/tax_amount`, `vat/tax_rate`. Enriched: `supplier_address`, `supplier_name`, `supplier_phone`. Normalized: `amount_paid_since_last_invoice`, `currency`, `currency_exchange_rate`, `delivery_date`, `due_date`, `freight_amount`, `invoice_date`, `net_amount`, `total_amount`, `total_tax_amount`, `line_item/amount`, `line_item/quantity`, `line_item/unit_price`, `vat/amount`, `vat/tax_amount`, `vat/tax_rate`. |

## Notes

- Source: https://docs.cloud.google.com/document-ai/docs/processors-list (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Supported form/versions: W2 supports 2020, 2019 and 2018 (standard and customized versions); Identity Document Proofing has support for US passports, passcards and driver's licenses; US Driver License supports all 50 States and D.C.
- In the pretrained versions table, the source lists additional fields per version under "Show fields"; they are named in the last column.
- Supported regions for Enterprise Document OCR, Custom Extractor, Form Parser, Custom Classifier, Custom Splitter: `asia-south1`, `asia-southeast1`, `australia-southeast1`, `eu`, `europe-west2`, `europe-west3`, `northamerica-northeast1`, `us`.
- Supported regions for Layout Parser: `eu`, `us`.
- Source inconsistency: the Layout Parser table of the Document AI regions page lists per version `us` and `eu` for v1.0, `europe-west4` and `us-central1` for v1.5 and v1.5 Pro, and `Global` for v1.6 and v1.6 Pro (https://docs.cloud.google.com/document-ai/docs/regions, retrieved 2026-11-28); check the region of the processor version you use.
- Supported regions for Bank Statement, W2, Identity Document Proofing, Pay Slip, US Driver License: `eu`, `us`.
- Supported regions for Expense Parser: `asia-southeast1`, `australia-southeast1`, `eu`, `northamerica-northeast1`, `us`.
- Supported regions for Invoice Parser: `asia-south1`, `asia-southeast1`, `australia-southeast1`, `eu`, `northamerica-northeast1`, `us`.
- Supported languages (BCP 47 codes) for Enterprise Document OCR, Layout Parser: `af`, `sq`, `ar`, `hy`, `be`, `bn` (Bangla / Bengali), `bg`, `ca`, `zh`, `hr`, `cs`, `da`, `nl`, `en`, `et`, `fil`, `fi`, `fr`, `de`, `el`, `gu`, `iw`, `hi`, `hu`, `is`, `id`, `it`, `ja`, `kn`, `km`, `ko`, `lo`, `lv`, `lt`, `mk`, `ms`, `ml`, `mr`, `ne`, `no`, `fa`, `pl`, `pt` (Portugal and Brazil), `pa`, `ro`, `ru`, `sr`, `sk`, `sl`, `es`, `sv`, `tl`, `ta`, `te`, `th`, `tr`, `uk`, `vi`, `yi`. Handwriting not supported: `hy`, `gu`, `iw`, `kn`, `km`, `lo`, `ml`, `pa`, `ta`, `te`, `th`, `yi`..
- Supported languages (BCP 47 codes) for Form Parser: `af`, `sq`, `ar`, `be`, `ca`, `zh`, `hr`, `cs`, `da`, `nl`, `en`, `et`, `fil`, `fi`, `fr`, `de`, `iw`, `hi`, `hu`, `is`, `id`, `it`, `ja`, `ko`, `lv`, `lt`, `mk`, `ms`, `mr`, `ne`, `no`, `fa`, `pl`, `pt`, `ro`, `ru`, `sr`, `sk`, `sl`, `es`, `sv`, `tl`, `tr`, `uk`, `vi`, `yi`. Handwriting not supported: `iw`, `yi`..
- Supported languages (BCP 47 codes) for Custom Extractor: `af`, `ar`, `az`, `az-Cyrl`, `be`, `bg`, `bs`, `ca`, `ceb`, `cs`, `cy`, `da`, `de`, `el`, `en`, `eo`, `es`, `et`, `eu`, `fa`, `fi`, `fil`, `fr`, `ga`, `gl`, `hi`, `hr`, `ht`, `hu`, `id`, `is`, `it`, `iw`, `ja`, `jv`, `kk`, `ko`, `ky`, `la`, `lt`, `lv`, `mk`, `mn`, `mr`, `ms`, `mt`, `ne`, `nl`, `no`, `pl`, `ps`, `pt`, `ro`, `ru`, `ru-PETR1708`, `sa`, `sk`, `sl`, `sq`, `sr`, `sv`, `sw`, `tl`, `tr`, `uk`, `ur`, `uz`, `uz-Cyrl`, `vi`, `yi`, `zh-Hans`, `zh-Hant`, `zu`. Handwriting not supported: `iw`, `yi`..
- Supported languages (BCP 47 codes) for Expense Parser: `de`, `en`, `es`, `fr`, `ja`, `nl`.
- Supported languages (BCP 47 codes) for Invoice Parser: `de`, `en`, `es`, `et`, `fr`, `it`, `lv`, `lt`, `nl`, `pt`, `ro`, `sv`.
- Supported languages (BCP 47 codes) for Bank Statement, W2, Identity Document Proofing, Pay Slip, US Driver License, Custom Classifier, Custom Splitter: `en`.
- Processor summary: all processors listed are General availability and Access status Public. Page limits are online (synchronous) / batch (asynchronous) / imageless-mode online.
- Consult the supported regions page (https://docs.cloud.google.com/document-ai/docs/regions) for processor version availability by region.
- Supported languages: the source table also gives the script and handwriting support per language; only the BCP 47 codes are listed here.
- Custom Extractor: if using generative AI for extraction, only the English language is officially supported and region availability is `US`, `EU`, `northamerica-northeast1` and `asia-southeast1`. Normalized data types: `dateTime` as `STRING`, `currency` as `STRING`, `money` as `google.type.Money`, `number` as `FLOAT` or `INTEGER`.
- Layout Parser supports PDF, HTML, DOCX, PPTX, and XLSX/XLSM files.
- The twin has no code block; the request URL comes from the Enterprise Document OCR page. The `LOCATION` and processor version parts are replaced by you.
- To extend the online (synchronous) page limit up to 30, enable `imageless_mode` in `ProcessRequest` (the Discovery document names the REST field `imagelessMode`). The W2, Identity Document Proofing, US Driver License and Expense limits shown above are the same in imageless mode.
- Pretrained multi-page behavior: Bank Statement and W2 perform entity extraction on the first supported document and return an error if no applicable document is found; Pay Slip extracts from only the first valid pay slip and returns an error if none found.
- Identity Document Proofing: the Online Duplicate Detection feature is processed in US data centers only (no regional or multi-regional support outside the US). The processor is supported by algorithms updated more often than versions, so outputs might differ over time for the same version. Source footnotes: use caution and evaluate benefits and risks for decision-making without a human in the loop that can impact human rights and in sensitive domains (employment, access to public services, healthcare, safety-critical contexts); it is meant to assist human reviewers, not to be an automated decision tool for whether an ID is valid.
- Custom Extractor sample and Layout Parser sample inputs, labeling instructions and sample outputs are linked from the source page; the source notes "Refer to Sample datasets" (https://docs.cloud.google.com/document-ai/docs/create-dataset#sample-datasets) for labeled and unlabeled training datasets.
- Pretrained fields listed for later versions (for example the W2 v2.x and Pay Slip v2.0 expanded fields) are summarized in the version table, not enumerated in full; see the source page for the exact full lists.
- Several listed versions are deprecated; see the deprecation page. Vertex AI-based models (Gemini LLMs) are covered by `gcp-agent-platform`.

## Related

- [overview.md](./overview.md)
- [pretrained-overview.md](./pretrained-overview.md)
- [enterprise-document-ocr.md](./enterprise-document-ocr.md)
- [form-parser.md](./form-parser.md)
- [output.md](./output.md)
- [deprecation.md](./deprecation.md)
