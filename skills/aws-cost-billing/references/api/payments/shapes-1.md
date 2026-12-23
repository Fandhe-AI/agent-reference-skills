---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/payments/service/2026-09-23/payments-2026-09-23.json
---

# AWS Payments data types (payments)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `payments`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/payments/service/2026-09-23/payments-2026-09-23.json#L1324-L1334 (shape `FinancialRecordSortField`, lines 1324-1334 of the model file, verbatim):

```json
    "com.amazonaws.payments#FinancialRecordSortField": {
      "type": "enum",
      "members": {
        "ISSUED_AT": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "ISSUED_AT"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- The request is denied because you don't have sufficient access to perform this operation. Verify that you have the required permissions and try again. This error is also returned, instead of `ResourceNotFoundException`, when you aren't authorized for the resource, so the response doesn't reveal whether the resource exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `reason` | [AccessDeniedExceptionReason](shapes-1.md#accessdeniedexceptionreason) | no |  | The reason that access was denied. The following values are valid:<br>- `NOT_AUTHORIZED` – Your IAM policies don't allow this action.<br>- `INVALID_ACCOUNT_STATE` – Your Amazon Web Services account isn't in a state that allows this action, for example because registration isn't complete or the account is suspended.<br>- `OTHER` – Access was denied for another reason. |

### AccessDeniedExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `NOT_AUTHORIZED` |  |
| `INVALID_ACCOUNT_STATE` |  |
| `OTHER` |  |

### AccountBalance

- Kind: structure
- An amount of the balance that `GetAccountBalance` returns: the total for one merchant of record in one currency.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `amount` | [CurrencyAmount](shapes-1.md#currencyamount) | yes |  | The amount, in the currency that the records making up this balance were issued in. |
| `merchantOfRecord` | string | yes | length 1..256 | The merchant of record that issued the invoices or credit memos that make up this amount. |

### BalanceType

- Kind: enum

| Value | Description |
|---|---|
| `INVOICES_DUE` |  |
| `INVOICES_PAST_DUE` |  |
| `OUTSTANDING_CREDIT_MEMOS` |  |

### Balances

- Kind: structure
- How much of the record's `amount` is outstanding, processing, settled, and canceled. The four balances add up to `amount`. Each balance is in the currency of `amount`, and a balance with nothing in it is 0.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `outstanding` | [CurrencyAmount](shapes-1.md#currencyamount) | yes |  | The part of the amount that isn't settled and has no settlement in progress. For an invoice, this is what remains to pay. For a credit memo, this is the credit that isn't yet applied. This balance doesn't include `processing`. |
| `processing` | [CurrencyAmount](shapes-1.md#currencyamount) | yes |  | The part of the amount with a settlement in progress, for example a payment that's submitted but not yet confirmed. It moves to `settled` when the settlement completes, and back to `outstanding` when the settlement fails. This balance is more than 0 only when the `status` is `PROCESSING`. |
| `settled` | [CurrencyAmount](shapes-1.md#currencyamount) | yes |  | The part of the amount that is settled. For an invoice, this is the amount paid or covered by credit memos. For a credit memo, this is the amount applied to invoices. This balance is 0 when nothing is settled yet. |
| `canceled` | [CurrencyAmount](shapes-1.md#currencyamount) | yes |  | The part of the amount that was canceled and isn't settled, for example when an invoice is voided. When a partly settled record is canceled, it keeps its `settled` balance, and the rest of the amount moves to `canceled`. This balance is more than 0 only when the `status` is `CANCELED`. |

### BankAccountType

- Kind: enum

| Value | Description |
|---|---|
| `CHECKING` |  |
| `SAVINGS` |  |

### BatchErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `NOT_FOUND` |  |
| `INTERNAL_ERROR` |  |

### BillingPeriod

- Kind: structure
- A billing period, as a half-open date range: `startDate` is inclusive and `endDate` is exclusive. Both members are calendar dates, carried as the timestamp of 00:00:00 UTC on that day.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startDate` | timestamp | yes |  | The first day of the billing period, inclusive, as the timestamp of 00:00:00 UTC on that day. |
| `endDate` | timestamp | yes |  | The day after the last day of the billing period, exclusive, as the timestamp of 00:00:00 UTC on that day. A calendar month runs from the first of the month to the first of the next month. |

### BusinessUnit

- Kind: structure
- The Amazon Web Services business unit that issued a financial record. A business unit has two parts: the merchant of record, which is the Amazon Web Services entity that issued the record, and the line of business within that entity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `merchantOfRecord` | string | yes | length 1..256 | The Amazon Web Services entity that issued the invoice and collects payment for it, such as `Amazon Web Services, Inc.` or `Amazon Web Services EMEA SARL`. This is the invoicing entity shown in the Amazon Web Services Billing and Cost Management console. For Amazon Web Services Marketplace purchases, it can differ from the seller of record. |
| `lineOfBusiness` | [LineOfBusiness](shapes-1.md#lineofbusiness) | no |  | The line of business within the merchant of record that issued the record. This member is absent when the line of business isn't known for the record. The following values are valid:<br>- `AWS_CLOUD_SERVICES` – Your usage of Amazon Web Services services.<br>- `PROSERVE_MARKETING_AND_TRAINING` – Amazon Web Services Professional Services, marketing, and training: consulting, events, and training that Amazon Web Services sells.<br>- `AWS_MARKETPLACE` – Products that you bought from sellers in Amazon Web Services Marketplace. |

### Card

- Kind: structure
- The details of a card payment instrument.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `brand` | [CardBrand](shapes-1.md#cardbrand) | no |  | The network the card runs on. |
| `last4` | string | yes | length 4..4; pattern `^[0-9]{4}$`; sensitive | The last four digits of the card number. |
| `expirationMonth` | integer | no | range 1..12; sensitive | The calendar month that the card expires in. |
| `expirationYear` | integer | no | range 2000..2300; sensitive | The calendar year that the card expires in. |
| `cardType` | [CardType](shapes-1.md#cardtype) | no |  | Whether the card is a credit card or a debit card. |
| `issuingBank` | string | no | length 1..256 | The bank that issued the card. |
| `issuerCountry` | string | no | length 2..2; pattern `^[A-Z]{2}$` | The country of the bank that issued the card. |

### CardBrand

- Kind: enum

| Value | Description |
|---|---|
| `VISA` |  |
| `MASTERCARD` |  |
| `AMEX` |  |
| `DISCOVER` |  |
| `JCB` |  |
| `RUPAY` |  |
| `CHINA_UNIONPAY` |  |

### CardType

- Kind: enum

| Value | Description |
|---|---|
| `CREDIT` |  |
| `DEBIT` |  |

### CnBankRedirect

- Kind: structure
- The details of a China bank redirect instrument. A retail instrument is registered with one bank and carries that bank's code. A corporate instrument isn't registered with a bank.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bankCode` | string | no | length 1..64 | The code of the bank that the instrument is registered with. This member is present only for retail instruments. |

### CreditMemoDetails

- Kind: structure
- The details of a credit memo: the invoice ID that Amazon Web Services Invoicing issued for it and the billing period that it applies to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `invoiceId` | string | yes | length 1..1024; pattern `^\S(.*\S)?$` | The invoice ID that Amazon Web Services Invoicing issued for the credit memo: the document number printed on it, shown in the Amazon Web Services Billing and Cost Management console and returned by the Amazon Web Services Invoicing API as `InvoiceId`. `GetFinancialRecord` and `BatchGetFinancialRecord` also accept it, as `invoiceIdentifier`. |
| `billingPeriod` | [BillingPeriod](shapes-1.md#billingperiod) | yes |  | The billing period the credit memo applies to: the period of the usage it credits. |

### CurrencyAmount

- Kind: structure
- A monetary amount expressed as a decimal string in the currency's standard unit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | string | yes | length 1..30; pattern `^-?((0\|[1-9]\d*)(\.\d+)?)$` | The amount, as a decimal string, such as `10.99`. The number of decimal places can differ between amounts, for example `0.0` and `1000.24`. |
| `currency` | string | yes | length 3..3; pattern `^[A-Z]{3}$` | The ISO 4217 currency code for the amount (for example, `USD`). |

### DueStatus

- Kind: enum

| Value | Description |
|---|---|
| `DUE` |  |
| `PAST_DUE` |  |

### FinancialRecord

- Kind: structure
- An invoice or a credit memo on your account, with the details that are specific to its type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 17..23; pattern `^[A-Z]{2,3}-[0-9]{4}-[0-9]{4}-[0-9]{4}(-[0-9]{4})?$` | The ID that Amazon Web Services Payments issued for the record, such as `INV-5364-6253-7364-1342`. To retrieve the record again, pass this value to `GetFinancialRecord` or `BatchGetFinancialRecord` as `identifier`. |
| `type` | [FinancialRecordType](shapes-1.md#financialrecordtype) | yes |  | The type of the financial record. The populated member of `details` matches this type. The following values are valid:<br>- `INVOICE` – An invoice: a bill from Amazon Web Services. Payments and credit memos applied to the invoice settle it.<br>- `CREDIT_MEMO` – A credit memo: a credit issued to your account, for example for a billing correction or a service credit. Applying it to one or more invoices settles it. |
| `businessUnit` | [BusinessUnit](shapes-1.md#businessunit) | yes |  | The Amazon Web Services business unit that issued the record: its merchant of record and its line of business. |
| `amount` | [CurrencyAmount](shapes-1.md#currencyamount) | yes |  | The total amount of the financial record, in the currency that the record was issued in. The amount doesn't change as the record is settled. `balances` shows how much of it is in each settlement state. |
| `balances` | [Balances](shapes-1.md#balances) | yes |  | How much of `amount` is outstanding, processing, settled, and canceled. |
| `settlementStatus` | [SettlementStatus](shapes-1.md#settlementstatus) | yes |  | Whether the record is open or closed. If you receive a `status` value that you don't recognize, use this member to tell open records from closed ones. The following values are valid:<br>- `OPEN` – Part of the amount is outstanding or processing. The `status` is `OUTSTANDING` or `PROCESSING`.<br>- `CLOSED` – The whole amount is settled or canceled. The `status` is `SETTLED` or `CANCELED`.<br>A `CLOSED` record becomes `OPEN` again if a payment or credit applied to it is reversed. Its `closedAt` is then absent until the record closes again. |
| `status` | [FinancialRecordStatus](shapes-1.md#financialrecordstatus) | yes |  | The settlement stage of the record. The following values are valid:<br>- `OUTSTANDING` – Part of the amount isn't settled, and no settlement is in progress on the record. For an invoice, `dueStatus` shows whether it's due or past due. The `settlementStatus` is `OPEN`.<br>- `PROCESSING` – A settlement of part or all of the amount is in progress, for example a payment that's submitted but not yet confirmed. `PROCESSING` takes precedence over `OUTSTANDING`: while any part of the amount is processing, the status is `PROCESSING`, even if another part is still outstanding. The `settlementStatus` is `OPEN`.<br>- `SETTLED` – The whole amount is settled. The `settlementStatus` is `CLOSED`.<br>- `CANCELED` – The record is canceled. The part of the amount that wasn't settled isn't collected or applied. The `settlementStatus` is `CLOSED`. |
| `issuedAt` | timestamp | yes |  | The date and time, in UTC, when this record was issued. |
| `closedAt` | timestamp | no |  | The date and time, in UTC, when the record was last closed, that is, when its `status` last became `SETTLED` or `CANCELED`. This member is absent while the `settlementStatus` is `OPEN`, including after a closed record reopens. |
| `details` | [FinancialRecordDetails](shapes-1.md#financialrecorddetails) | yes |  | The attributes that exist only for the record's type. The populated member matches `type`: `invoiceDetails` for an `INVOICE`, `creditMemoDetails` for a `CREDIT_MEMO`. |

### FinancialRecordDetails

- Kind: union
- The attributes that exist only for one type of financial record. The populated member matches the record's `type`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `invoiceDetails` | [InvoiceDetails](shapes-1.md#invoicedetails) | no |  | The details of an invoice. Populated when `type` is `INVOICE`. |
| `creditMemoDetails` | [CreditMemoDetails](shapes-1.md#creditmemodetails) | no |  | The details of a credit memo. Populated when `type` is `CREDIT_MEMO`. |

### FinancialRecordError

- Kind: structure
- The reason that one of the records requested from `BatchGetFinancialRecord` couldn't be returned. The other records in the request are unaffected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | [FinancialRecordKey](shapes-1.md#financialrecordkey) | yes |  | The key of the record that couldn't be retrieved, as you requested it. |
| `code` | [BatchErrorCode](shapes-1.md#batcherrorcode) | yes |  | The error code that indicates why the retrieval failed. The following values are valid:<br>- `NOT_FOUND` – No financial record on your account matches the key.<br>- `INTERNAL_ERROR` – An internal error occurred while processing this record. The other records in the request are unaffected. You can retry this record. |
| `message` | string | yes |  | A description of why the operation couldn't retrieve this record. The wording can change at any time and isn't localized, so don't parse this value. To handle the error in your code, use `code` instead. |

### FinancialRecordKey

- Kind: union
- A way to identify a financial record. Specify exactly one member: the ID that Amazon Web Services Payments issued, in `identifier`, or the invoice ID that Amazon Web Services Invoicing issued, in `invoiceIdentifier`. If you specify both or neither, the request fails with `ValidationException`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | no | length 17..23; pattern `^[A-Z]{2,3}-[0-9]{4}-[0-9]{4}-[0-9]{4}(-[0-9]{4})?$` | The ID that Amazon Web Services Payments issued for the record. |
| `invoiceIdentifier` | string | no | length 1..1024; pattern `^\S(.*\S)?$` | The invoice ID that Amazon Web Services Invoicing issued for an invoice or a credit memo. |

### FinancialRecordSortField

- Kind: enum

| Value | Description |
|---|---|
| `ISSUED_AT` |  |

### FinancialRecordStatus

- Kind: enum

| Value | Description |
|---|---|
| `OUTSTANDING` |  |
| `PROCESSING` |  |
| `SETTLED` |  |
| `CANCELED` |  |

### FinancialRecordSummary

- Kind: structure
- A financial record as `ListFinancialRecords` returns it, without the details that are specific to its type. To get the full record, use `GetFinancialRecord` or `BatchGetFinancialRecord`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 17..23; pattern `^[A-Z]{2,3}-[0-9]{4}-[0-9]{4}-[0-9]{4}(-[0-9]{4})?$` | The ID that Amazon Web Services Payments issued for the record. To retrieve the full record, pass this value to `GetFinancialRecord` or `BatchGetFinancialRecord` as `identifier`. |
| `type` | [FinancialRecordType](shapes-1.md#financialrecordtype) | yes |  | The type of the financial record. On the full record, the populated member of `details` matches this type. The following values are valid:<br>- `INVOICE` – An invoice: a bill from Amazon Web Services. Payments and credit memos applied to the invoice settle it.<br>- `CREDIT_MEMO` – A credit memo: a credit issued to your account, for example for a billing correction or a service credit. Applying it to one or more invoices settles it. |
| `businessUnit` | [BusinessUnit](shapes-1.md#businessunit) | yes |  | The Amazon Web Services business unit that issued the record: its merchant of record and its line of business. |
| `amount` | [CurrencyAmount](shapes-1.md#currencyamount) | yes |  | The total amount of the financial record, in the currency that the record was issued in. The amount doesn't change as the record is settled. `balances` shows how much of it is in each settlement state. |
| `balances` | [Balances](shapes-1.md#balances) | yes |  | How much of `amount` is outstanding, processing, settled, and canceled. |
| `settlementStatus` | [SettlementStatus](shapes-1.md#settlementstatus) | yes |  | Whether the record is open or closed. If you receive a `status` value that you don't recognize, use this member to tell open records from closed ones. The following values are valid:<br>- `OPEN` – Part of the amount is outstanding or processing. The `status` is `OUTSTANDING` or `PROCESSING`.<br>- `CLOSED` – The whole amount is settled or canceled. The `status` is `SETTLED` or `CANCELED`.<br>A `CLOSED` record becomes `OPEN` again if a payment or credit applied to it is reversed. Its `closedAt` is then absent until the record closes again. |
| `status` | [FinancialRecordStatus](shapes-1.md#financialrecordstatus) | yes |  | The settlement stage of the record. The following values are valid:<br>- `OUTSTANDING` – Part of the amount isn't settled, and no settlement is in progress on the record. For an invoice, `dueStatus` shows whether it's due or past due. The `settlementStatus` is `OPEN`.<br>- `PROCESSING` – A settlement of part or all of the amount is in progress, for example a payment that's submitted but not yet confirmed. `PROCESSING` takes precedence over `OUTSTANDING`: while any part of the amount is processing, the status is `PROCESSING`, even if another part is still outstanding. The `settlementStatus` is `OPEN`.<br>- `SETTLED` – The whole amount is settled. The `settlementStatus` is `CLOSED`.<br>- `CANCELED` – The record is canceled. The part of the amount that wasn't settled isn't collected or applied. The `settlementStatus` is `CLOSED`. |
| `issuedAt` | timestamp | yes |  | The date and time, in UTC, when this record was issued. |
| `closedAt` | timestamp | no |  | The date and time, in UTC, when the record was last closed, that is, when its `status` last became `SETTLED` or `CANCELED`. This member is absent while the `settlementStatus` is `OPEN`, including after a closed record reopens. |

### FinancialRecordType

- Kind: enum

| Value | Description |
|---|---|
| `INVOICE` |  |
| `CREDIT_MEMO` |  |

### InNetBanking

- Kind: structure
- The details of an India net banking instrument. The instrument is registered with one bank.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bankCode` | string | yes | length 1..64 | The code of the bank that the instrument is registered with. |
| `bankName` | string | no | length 1..256 | The name of the bank that the instrument is registered with. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request processing failed because of an unknown error, exception, or failure. Retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `retryAfterSeconds` | integer | no |  | The suggested number of seconds to wait before retrying the request. |

### InvoiceDetails

- Kind: structure
- The details of an invoice: the invoice ID that Amazon Web Services Invoicing issued, the billing period that the invoice covers, its due date and due status, its payment terms, and its frequency.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `invoiceId` | string | yes | length 1..1024; pattern `^\S(.*\S)?$` | The invoice ID that Amazon Web Services Invoicing issued for the invoice: the document number printed on it, shown in the Amazon Web Services Billing and Cost Management console and returned by the Amazon Web Services Invoicing API as `InvoiceId`. `GetFinancialRecord` and `BatchGetFinancialRecord` also accept it, as `invoiceIdentifier`. |
| `dueStatus` | [DueStatus](shapes-1.md#duestatus) | no |  | Whether the invoice is due or past its due date. This member is present only while the invoice's `status` is `OUTSTANDING`. It's absent when the `status` is `PROCESSING`, `SETTLED`, or `CANCELED`. The following values are valid:<br>- `DUE` – The due date hasn't passed.<br>- `PAST_DUE` – The due date has passed, and the invoice is still outstanding. |
| `billingPeriod` | [BillingPeriod](shapes-1.md#billingperiod) | yes |  | The billing period the invoice covers: the period of the usage it bills. |
| `dueDate` | timestamp | yes |  | The calendar date by which the invoice must be paid, as the timestamp of 00:00:00 UTC on that day. The invoice is past due from the following day. |
| `paymentTerms` | string | no | length 1..20; pattern `^[-a-zA-Z0-9]+$` | The payment terms for the invoice, as Amazon Web Services Invoicing issued them, such as `Net30`. The due date follows from these terms. This member is absent when Amazon Web Services Invoicing didn't issue payment terms for the invoice. |
| `invoiceFrequency` | [InvoiceFrequency](shapes-1.md#invoicefrequency) | yes |  | Whether the invoice was issued once or as part of a billing cycle. The following values are valid:<br>- `ONE_TIME` – A single invoice that isn't part of a billing cycle.<br>- `RECURRING` – One invoice of a billing cycle, such as your monthly invoice. |

### InvoiceFrequency

- Kind: enum

| Value | Description |
|---|---|
| `ONE_TIME` |  |
| `RECURRING` |  |

### LineOfBusiness

- Kind: enum

| Value | Description |
|---|---|
| `AWS_CLOUD_SERVICES` |  |
| `PROSERVE_MARKETING_AND_TRAINING` |  |
| `AWS_MARKETPLACE` |  |

### PaymentInstrument

- Kind: structure
- A payment instrument on your account, such as a card or a bank account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 1..128; pattern `^arn:[a-z0-9-]+:payments::[0-9]{12}:payment-instrument:[a-z0-9-]+$` | The Amazon Resource Name (ARN) of the instrument. To allow or deny `GetPaymentInstrument` for this instrument, use the ARN in the `Resource` element of an Amazon Web Services Identity and Access Management (IAM) policy. |
| `paymentMethod` | [PaymentMethod](shapes-1.md#paymentmethod) | yes |  | The payment method of the instrument. The following values are valid:<br>- `CARD` – A credit or debit card.<br>- `US_ACH_BANK_ACCOUNT` – A US bank account debited over Automated Clearing House (ACH).<br>- `SEPA_BANK_ACCOUNT` – A bank account debited over Single Euro Payments Area (SEPA) Direct Debit.<br>- `UK_BACS_BANK_ACCOUNT` – A UK bank account debited over Bacs Direct Debit.<br>- `IN_NET_BANKING` – India net banking. You authorize each payment on your bank's website.<br>- `CN_BANK_REDIRECT` – China bank redirect. You authorize each payment on your bank's website.<br>- `UPI` – Unified Payments Interface, the India real-time payment system.<br>- `PIX` – Pix, the Brazilian Central Bank instant payment system.<br>- `PAY_BY_INVOICE` – Pay by invoice. You pay each invoice yourself, for example by bank transfer, instead of Amazon Web Services collecting payment from a card or a bank account. |
| `status` | [PaymentInstrumentStatus](shapes-1.md#paymentinstrumentstatus) | yes |  | The current status of the instrument. The following values are valid:<br>- `ACTIVE` – The instrument is set up, and Amazon Web Services can use it for payments. `ACTIVE` doesn't confirm that the instrument is verified or that a payment with it will succeed. You don't need to take action.<br>- `INVALID` – Amazon Web Services can't use the instrument for payments, for example because its Direct Debit or UPI mandate is no longer valid. This status is permanent. The instrument doesn't return to `ACTIVE`. To pay with this payment method again, add a new payment instrument.<br>- `PENDING_SETUP` – The instrument needs an action from you before Amazon Web Services can use it, such as resuming a paused UPI mandate in your UPI app. Amazon Web Services doesn't use the instrument for payments until you complete that action.<br>- `SETUP_IN_PROGRESS` – You completed the setup steps, and setup of the instrument is in progress, for example while a Direct Debit or UPI mandate waits for confirmation. Amazon Web Services doesn't use the instrument for payments until setup is complete. You don't need to take action. |
| `details` | [PaymentInstrumentDetails](shapes-1.md#paymentinstrumentdetails) | no |  | The details that are specific to the instrument's payment method. This member is absent for a payment method that has no additional details. |
| `createdAt` | timestamp | no |  | The date and time, in UTC, when the instrument was registered. |
| `updatedAt` | timestamp | no |  | The date and time, in UTC, when the instrument was last changed. |

### PaymentInstrumentDetails

- Kind: union
- The details that are specific to a payment instrument's payment method.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `card` | [Card](shapes-1.md#card) | no |  | The details of a card payment instrument. |
| `usAchBankAccount` | [UsAchBankAccount](shapes-1.md#usachbankaccount) | no |  | The details of a bank account that is debited over Automated Clearing House (ACH). |
| `sepaBankAccount` | [SepaBankAccount](shapes-1.md#sepabankaccount) | no |  | The details of a bank account that is debited over Single Euro Payments Area (SEPA) Direct Debit. |
| `ukBacsBankAccount` | [UkBacsBankAccount](shapes-1.md#ukbacsbankaccount) | no |  | The details of a bank account that is debited over Bacs Direct Debit. |
| `inNetBanking` | [InNetBanking](shapes-1.md#innetbanking) | no |  | The details of an India net banking instrument. |
| `cnBankRedirect` | [CnBankRedirect](shapes-1.md#cnbankredirect) | no |  | The details of a China bank redirect instrument. |
| `upi` | [Upi](shapes-1.md#upi) | no |  | The details of a Unified Payments Interface (UPI) instrument. |

### PaymentInstrumentStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `PENDING_SETUP` |  |
| `SETUP_IN_PROGRESS` |  |
| `INVALID` |  |

### PaymentInstrumentSummary

- Kind: structure
- A payment instrument as it appears in `ListPaymentInstruments`. Call `GetPaymentInstrument` for the full instrument, including the details specific to its payment method such as a card's last four digits and expiration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..64; pattern `^[a-z0-9-]+$` | The ID of the instrument, unique within your account. It's the last segment of the instrument's ARN. |
| `arn` | string | yes | length 1..128; pattern `^arn:[a-z0-9-]+:payments::[0-9]{12}:payment-instrument:[a-z0-9-]+$` | The Amazon Resource Name (ARN) of the instrument. To allow or deny `GetPaymentInstrument` for this instrument, use the ARN in the `Resource` element of an Amazon Web Services Identity and Access Management (IAM) policy. |
| `paymentMethod` | [PaymentMethod](shapes-1.md#paymentmethod) | yes |  | The payment method of the instrument. The following values are valid:<br>- `CARD` – A credit or debit card.<br>- `US_ACH_BANK_ACCOUNT` – A US bank account debited over Automated Clearing House (ACH).<br>- `SEPA_BANK_ACCOUNT` – A bank account debited over Single Euro Payments Area (SEPA) Direct Debit.<br>- `UK_BACS_BANK_ACCOUNT` – A UK bank account debited over Bacs Direct Debit.<br>- `IN_NET_BANKING` – India net banking. You authorize each payment on your bank's website.<br>- `CN_BANK_REDIRECT` – China bank redirect. You authorize each payment on your bank's website.<br>- `UPI` – Unified Payments Interface, the India real-time payment system.<br>- `PIX` – Pix, the Brazilian Central Bank instant payment system.<br>- `PAY_BY_INVOICE` – Pay by invoice. You pay each invoice yourself, for example by bank transfer, instead of Amazon Web Services collecting payment from a card or a bank account. |
| `status` | [PaymentInstrumentStatus](shapes-1.md#paymentinstrumentstatus) | yes |  | The current status of the instrument. The following values are valid:<br>- `ACTIVE` – The instrument is set up, and Amazon Web Services can use it for payments. `ACTIVE` doesn't confirm that the instrument is verified or that a payment with it will succeed. You don't need to take action.<br>- `INVALID` – Amazon Web Services can't use the instrument for payments, for example because its Direct Debit or UPI mandate is no longer valid. This status is permanent. The instrument doesn't return to `ACTIVE`. To pay with this payment method again, add a new payment instrument.<br>- `PENDING_SETUP` – The instrument needs an action from you before Amazon Web Services can use it, such as resuming a paused UPI mandate in your UPI app. Amazon Web Services doesn't use the instrument for payments until you complete that action.<br>- `SETUP_IN_PROGRESS` – You completed the setup steps, and setup of the instrument is in progress, for example while a Direct Debit or UPI mandate waits for confirmation. Amazon Web Services doesn't use the instrument for payments until setup is complete. You don't need to take action. |
| `createdAt` | timestamp | no |  | The date and time, in UTC, when the instrument was registered. |
| `updatedAt` | timestamp | no |  | The date and time, in UTC, when the instrument was last changed. |

### PaymentMethod

- Kind: enum

| Value | Description |
|---|---|
| `CARD` |  |
| `US_ACH_BANK_ACCOUNT` |  |
| `SEPA_BANK_ACCOUNT` |  |
| `UK_BACS_BANK_ACCOUNT` |  |
| `IN_NET_BANKING` |  |
| `CN_BANK_REDIRECT` |  |
| `UPI` |  |
| `PIX` |  |
| `PAY_BY_INVOICE` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The requested resource couldn't be found. Verify that the resource ID is correct. This error is returned only when you're authorized for the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | no |  | The ID of the resource that wasn't found. |
| `resourceType` | string | no |  | The type of the resource that wasn't found. |

### SepaBankAccount

- Kind: structure
- The details of a bank account that is debited over Single Euro Payments Area (SEPA) Direct Debit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountNumberTail` | string | no | length 1..4; pattern `^[A-Za-z0-9]{1,4}$`; sensitive | The last one to four characters of the account number. This member is absent until your bank provides the account details, for example before you complete authentication with your bank. |
| `accountHolderName` | string | no | length 1..256; sensitive | The name on the account. |
| `bankName` | string | no | length 1..256 | The bank holding the account. |
| `accountType` | [BankAccountType](shapes-1.md#bankaccounttype) | no |  | Whether the account is a checking account or a savings account. |

### SettlementStatus

- Kind: enum

| Value | Description |
|---|---|
| `OPEN` |  |
| `CLOSED` |  |

### SortOrder

- Kind: enum

| Value | Description |
|---|---|
| `ASCENDING` |  |
| `DESCENDING` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling. Reduce the frequency of your requests and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `retryAfterSeconds` | integer | no |  | The suggested number of seconds to wait before retrying the request. |

### UkBacsBankAccount

- Kind: structure
- The details of a bank account that is debited over Bacs Direct Debit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountNumberTail` | string | no | length 1..4; pattern `^[A-Za-z0-9]{1,4}$`; sensitive | The last one to four characters of the account number. This member is absent until your bank provides the account details, for example before you complete authentication with your bank. |
| `accountHolderName` | string | no | length 1..256; sensitive | The name on the account. |
| `bankName` | string | no | length 1..256 | The bank holding the account. |
| `accountType` | [BankAccountType](shapes-1.md#bankaccounttype) | no |  | Whether the account is a checking account or a savings account. |

### Upi

- Kind: structure
- The details of a Unified Payments Interface (UPI) instrument.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appName` | string | no | length 1..256 | The name of the UPI app that the instrument is registered with. |

### UsAchBankAccount

- Kind: structure
- The details of a bank account that is debited over Automated Clearing House (ACH).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountNumberTail` | string | no | length 1..4; pattern `^[A-Za-z0-9]{1,4}$`; sensitive | The last one to four characters of the account number. This member is absent until your bank provides the account details, for example before you complete authentication with your bank. |
| `accountHolderName` | string | no | length 1..256; sensitive | The name on the account. |
| `bankName` | string | no | length 1..256 | The bank holding the account. |
| `accountType` | [BankAccountType](shapes-1.md#bankaccounttype) | no |  | Whether the account is a checking account or a savings account. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request isn't valid. Check `reason` and `fieldList` for the cause, correct the request, and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | yes |  | The reason that validation failed. The following values are valid:<br>- `CANNOT_PARSE` – The request body couldn't be parsed, or a value isn't of the expected type.<br>- `FIELD_VALIDATION_FAILED` – One or more members failed validation. `fieldList` names them.<br>- `INVALID_PAGINATION_TOKEN` – The `nextToken` is malformed or expired, or doesn't match the original request. Start again from the first page.<br>- `UNSUPPORTED_ACTION` – The request is well formed, but the action isn't supported for your account, Region, or resource.<br>- `OTHER` – The request isn't valid for another reason. |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no | length 1..100 | The request members that failed validation. This member is populated when `reason` is `FIELD_VALIDATION_FAILED`. |

### ValidationExceptionField

- Kind: structure
- A request member that failed validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128 | The name of the request member that failed validation. For a member nested inside another member, the name is a path from the request root, with the segments separated by periods. |
| `message` | string | yes |  | A description of why this member failed validation. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `CANNOT_PARSE` |  |
| `FIELD_VALIDATION_FAILED` |  |
| `INVALID_PAGINATION_TOKEN` |  |
| `UNSUPPORTED_ACTION` |  |
| `OTHER` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/payments/service/2026-09-23/payments-2026-09-23.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
