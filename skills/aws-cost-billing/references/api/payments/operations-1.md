---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/payments/service/2026-09-23/payments-2026-09-23.json
---

# AWS Payments operations (payments)

## Signature / Usage

Operations of `payments` (sdkId `Payments`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `BatchGetFinancialRecord`

- Retrieves up to 100 financial records in one request, including the details that are specific to each record's type. Identify each record by its ID or by its invoice ID. Results can be partial: each key that you request appears once in the response, either as a record in `financialRecords` or as an error in `errors`. A key that matches no record on your account is returned in `errors` and doesn't fail the request. This operation provides strongly consistent reads.<br>To use this operation, you must have Amazon Web Services Identity and Access Management (IAM) permission for both `payments:BatchGetFinancialRecord` and `payments:GetPaymentStatus`.
- HTTP: `POST /` with `X-Amz-Target: AWSPayments.BatchGetFinancialRecord`
- CLI: `aws payments batch-get-financial-record`
- boto3: `batch_get_financial_record` (client `payments`)
- IAM actions: `payments:BatchGetFinancialRecord`, `payments:GetPaymentStatus`, `aws-portal:ViewBilling`
- Read-only

Request (`BatchGetFinancialRecordRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `keys` | list<[FinancialRecordKey](shapes-1.md#financialrecordkey)> | yes | length 1..100 | The keys of the financial records to retrieve. Each key is either the record's ID or its invoice ID. |

Response (`BatchGetFinancialRecordResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `financialRecords` | list<[FinancialRecord](shapes-1.md#financialrecord)> |  | The financial records that the operation retrieved, in no particular order. This list contains fewer records than you requested when `errors` names one or more keys. |
| `errors` | list<[FinancialRecordError](shapes-1.md#financialrecorderror)> |  | The errors for the records that the operation couldn't retrieve, one for each record, with the key as you requested it and the reason. This list is empty when the operation retrieved every record. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `BatchGetFinancialRecord`, lines 729-800 of the model file, verbatim): Invoke BatchGetFinancialRecord

```json
          {
            "title": "Invoke BatchGetFinancialRecord",
            "input": {
              "keys": [
                {
                  "identifier": "INV-1234-5678-9012-3456"
                },
                {
                  "invoiceIdentifier": "999999999999"
                }
              ]
            },
            "output": {
              "financialRecords": [
                {
                  "id": "INV-1234-5678-9012-3456",
                  "type": "INVOICE",
                  "businessUnit": {
                    "merchantOfRecord": "Amazon Web Services, Inc.",
                    "lineOfBusiness": "AWS_CLOUD_SERVICES"
                  },
                  "amount": {
                    "value": "1000.24",
                    "currency": "USD"
                  },
                  "balances": {
                    "outstanding": {
                      "value": "0.0",
                      "currency": "USD"
                    },
                    "processing": {
                      "value": "0.0",
                      "currency": "USD"
                    },
                    "settled": {
                      "value": "1000.24",
                      "currency": "USD"
                    },
                    "canceled": {
                      "value": "0.0",
                      "currency": "USD"
                    }
                  },
                  "settlementStatus": "CLOSED",
                  "status": "SETTLED",
                  "issuedAt": 1735689600,
                  "closedAt": 1736208000,
                  "details": {
                    "invoiceDetails": {
                      "invoiceId": "536462537364",
                      "billingPeriod": {
                        "startDate": 1733011200,
                        "endDate": 1735689600
                      },
                      "dueDate": 1738281600,
                      "paymentTerms": "Net30",
                      "invoiceFrequency": "RECURRING"
                    }
                  }
                }
              ],
              "errors": [
                {
                  "key": {
                    "invoiceIdentifier": "999999999999"
                  },
                  "code": "NOT_FOUND",
                  "message": "The requested resource was not found"
                }
              ]
            }
          }
```

### `GetAccountBalance`

- Retrieves one balance of your account, selected by balance type, as one amount for each merchant of record and currency. Each amount is the sum of the outstanding balances of your invoices or credit memos that have the status `OUTSTANDING`. Amounts are never added together across merchants of record or currencies. This operation is eventually consistent. Results are paginated. Use `nextToken` to retrieve more results.<br>To use this operation, you must have Amazon Web Services Identity and Access Management (IAM) permission for both `payments:GetAccountBalance` and `payments:GetPaymentStatus`.
- HTTP: `POST /` with `X-Amz-Target: AWSPayments.GetAccountBalance`
- CLI: `aws payments get-account-balance`
- boto3: `get_account_balance` (client `payments`)
- IAM actions: `payments:GetAccountBalance`, `payments:GetPaymentStatus`, `aws-portal:ViewBilling`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `accountBalances`, pageSize `maxResults`
- Read-only

Request (`GetAccountBalanceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `balanceType` | [BalanceType](shapes-1.md#balancetype) | yes |  | The balance to retrieve. You can specify only one balance type in a single request. Each balance adds up the `outstanding` balance of the records that have the status `OUTSTANDING`. A record that is `PROCESSING`, `SETTLED`, or `CANCELED` isn't included, even when part of its amount is outstanding. The following values are valid:<br>- `INVOICES_DUE` – The outstanding balance of your `OUTSTANDING` invoices that aren't past their due date, where `dueStatus` is `DUE`.<br>- `INVOICES_PAST_DUE` – The outstanding balance of your `OUTSTANDING` invoices that are past their due date, where `dueStatus` is `PAST_DUE`.<br>- `OUTSTANDING_CREDIT_MEMOS` – The outstanding balance of your `OUTSTANDING` credit memos: the credit that isn't yet applied to an invoice. |
| `nextToken` | string | no | length 1..2048 | The pagination token from the `nextToken` of the previous response. Omit it to get the first page. Tokens expire. If the token is malformed or expired, or doesn't match the original request, the request fails with `ValidationException` and the reason `INVALID_PAGINATION_TOKEN`. In that case, start again from the first page. |
| `maxResults` | integer | no | range 1..100; model default `100` | The maximum number of results to return in one page. The default is 100. A page can contain fewer results even when more remain. Use `nextToken` to find out whether more results are available. |

Response (`GetAccountBalanceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `accountBalances` | list<[AccountBalance](shapes-1.md#accountbalance)> |  | The balance, as one amount for each merchant of record and currency. This list is empty when your account has nothing in the requested balance. |
| `nextToken` | string | length 1..2048 | The pagination token that indicates the next set of results to retrieve. This value is absent when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetAccountBalance`, lines 1498-1521 of the model file, verbatim): Invoke GetAccountBalance

```json
          {
            "title": "Invoke GetAccountBalance",
            "input": {
              "balanceType": "INVOICES_PAST_DUE"
            },
            "output": {
              "accountBalances": [
                {
                  "amount": {
                    "value": "1250.00",
                    "currency": "USD"
                  },
                  "merchantOfRecord": "Amazon Web Services, Inc."
                },
                {
                  "amount": {
                    "value": "430.75",
                    "currency": "INR"
                  },
                  "merchantOfRecord": "Amazon Web Services India Private Limited"
                }
              ]
            }
          }
```

### `GetFinancialRecord`

- Retrieves a single financial record, including the details that are specific to its type. Specify exactly one of the following:<br>- The ID that Amazon Web Services Payments issued for the record, in `identifier`.<br>- The invoice ID that Amazon Web Services Invoicing issued for an invoice or a credit memo, in `invoiceIdentifier`.<br>If you specify both or neither, the request fails with `ValidationException`. If no record on your account matches, the request fails with `ResourceNotFoundException`.<br>This operation provides strongly consistent reads.<br>To use this operation, you must have Amazon Web Services Identity and Access Management (IAM) permission for both `payments:GetFinancialRecord` and `payments:GetPaymentStatus`.
- HTTP: `POST /` with `X-Amz-Target: AWSPayments.GetFinancialRecord`
- CLI: `aws payments get-financial-record`
- boto3: `get_financial_record` (client `payments`)
- IAM actions: `payments:GetFinancialRecord`, `payments:GetPaymentStatus`, `aws-portal:ViewBilling`
- Read-only

Request (`GetFinancialRecordRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | no | length 17..23; pattern `^[A-Z]{2,3}-[0-9]{4}-[0-9]{4}-[0-9]{4}(-[0-9]{4})?$` | The ID that Amazon Web Services Payments issued for the financial record, as returned in `id`. |
| `invoiceIdentifier` | string | no | length 1..1024; pattern `^\S(.*\S)?$` | The invoice ID that Amazon Web Services Invoicing issued for an invoice or a credit memo. The operation returns the record that has this invoice ID. |

Response (`GetFinancialRecordResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `financialRecord` | [FinancialRecord](shapes-1.md#financialrecord) |  | The requested financial record. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetFinancialRecord`, lines 1616-1669 of the model file, verbatim): Invoke GetFinancialRecord

```json
          {
            "title": "Invoke GetFinancialRecord",
            "input": {
              "identifier": "INV-1234-5678-9012-3456"
            },
            "output": {
              "financialRecord": {
                "id": "INV-1234-5678-9012-3456",
                "type": "INVOICE",
                "businessUnit": {
                  "merchantOfRecord": "Amazon Web Services, Inc.",
                  "lineOfBusiness": "AWS_CLOUD_SERVICES"
                },
                "amount": {
                  "value": "1000.24",
                  "currency": "USD"
                },
                "balances": {
                  "outstanding": {
                    "value": "0.0",
                    "currency": "USD"
                  },
                  "processing": {
                    "value": "0.0",
                    "currency": "USD"
                  },
                  "settled": {
                    "value": "1000.24",
                    "currency": "USD"
                  },
                  "canceled": {
                    "value": "0.0",
                    "currency": "USD"
                  }
                },
                "settlementStatus": "CLOSED",
                "status": "SETTLED",
                "issuedAt": 1735689600,
                "closedAt": 1736208000,
                "details": {
                  "invoiceDetails": {
                    "invoiceId": "536462537364",
                    "billingPeriod": {
                      "startDate": 1733011200,
                      "endDate": 1735689600
                    },
                    "dueDate": 1738281600,
                    "paymentTerms": "Net30",
                    "invoiceFrequency": "RECURRING"
                  }
                }
              }
            }
          }
```

### `GetPaymentInstrument`

- Retrieves a payment instrument on your account, including the details that are specific to its payment method, such as a card's last four digits. Identify the instrument by its Amazon Resource Name (ARN) or by its ID. `ListPaymentInstruments` returns both.<br>To use this operation, you must have Amazon Web Services Identity and Access Management (IAM) permission for `payments:GetPaymentInstrument`. You can scope this permission to the instrument's ARN.
- HTTP: `POST /` with `X-Amz-Target: AWSPayments.GetPaymentInstrument`
- CLI: `aws payments get-payment-instrument`
- boto3: `get_payment_instrument` (client `payments`)
- IAM actions: `payments:GetPaymentInstrument`, `aws-portal:ViewPaymentMethods`
- Read-only

Request (`GetPaymentInstrumentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | length 1..128; pattern `^(arn:[a-z0-9-]+:payments::[0-9]{12}:payment-instrument:[a-z0-9-]{1,64}\|[a-z0-9-]{1,64})$` | The instrument to retrieve. Specify one of the following:<br>- The Amazon Resource Name (ARN) of the instrument, as `ListPaymentInstruments` returns in `arn`. The ARN must be for an instrument on your account.<br>- The ID of the instrument, as `ListPaymentInstruments` returns in `id`. |

Response (`GetPaymentInstrumentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `paymentInstrument` | [PaymentInstrument](shapes-1.md#paymentinstrument) |  | The payment instrument, including the details that are specific to its payment method. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetPaymentInstrument`, lines 1745-1770 of the model file, verbatim): Invoke GetPaymentInstrument

```json
          {
            "title": "Invoke GetPaymentInstrument",
            "input": {
              "identifier": "arn:aws:payments::123456789012:payment-instrument:1a2b3c4d-5e6f-7a8b-9c0d-111122223333"
            },
            "output": {
              "paymentInstrument": {
                "arn": "arn:aws:payments::123456789012:payment-instrument:1a2b3c4d-5e6f-7a8b-9c0d-111122223333",
                "paymentMethod": "CARD",
                "status": "ACTIVE",
                "createdAt": 1735689600,
                "updatedAt": 1738368000,
                "details": {
                  "card": {
                    "brand": "VISA",
                    "last4": "1111",
                    "expirationMonth": 7,
                    "expirationYear": 2030,
                    "cardType": "CREDIT",
                    "issuingBank": "Example Bank",
                    "issuerCountry": "US"
                  }
                }
              }
            }
          }
```

### `ListFinancialRecords`

- Lists the financial records on your account, with the newest first by default. A financial record is an invoice or a credit memo. You must specify at least one record type in `types`. You can narrow the results further by settlement status and issue date. This operation returns summaries. To get the details that are specific to a record's type, use `GetFinancialRecord` or `BatchGetFinancialRecord`. Results are paginated. Use `nextToken` to retrieve more results.<br>To use this operation, you must have Amazon Web Services Identity and Access Management (IAM) permission for both `payments:ListFinancialRecords` and `payments:GetPaymentStatus`.
- HTTP: `POST /` with `X-Amz-Target: AWSPayments.ListFinancialRecords`
- CLI: `aws payments list-financial-records`
- boto3: `list_financial_records` (client `payments`)
- IAM actions: `payments:GetPaymentStatus`, `payments:ListFinancialRecords`, `aws-portal:ViewBilling`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `financialRecordSummaries`, pageSize `maxResults`
- Read-only

Request (`ListFinancialRecordsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `types` | list<[FinancialRecordType](shapes-1.md#financialrecordtype)> | yes | length 1..20 | The financial record types to return. The following values are valid:<br>- `INVOICE` – An invoice: a bill from Amazon Web Services. Payments and credit memos applied to the invoice settle it.<br>- `CREDIT_MEMO` – A credit memo: a credit issued to your account, for example for a billing correction or a service credit. Applying it to one or more invoices settles it. |
| `settlementStatuses` | list<[SettlementStatus](shapes-1.md#settlementstatus)> | no | length 1..2 | The settlement statuses to filter by. `OPEN` returns records whose `status` is `OUTSTANDING` or `PROCESSING`. `CLOSED` returns records whose `status` is `SETTLED` or `CANCELED`. When you omit this member, the operation returns records with both settlement statuses. |
| `issuedAfter` | timestamp | no |  | The earliest date and time to return records for, inclusive. The operation returns the records that were issued at or after this time. |
| `issuedBefore` | timestamp | no |  | The latest date and time to return records for, exclusive. The operation returns the records that were issued before this time. When you specify both `issuedAfter` and `issuedBefore`, `issuedBefore` must be later than `issuedAfter`. |
| `sortBy` | [FinancialRecordSortField](shapes-1.md#financialrecordsortfield) | no |  | The field to sort the results by. The default is `ISSUED_AT`, the date and time when the record was issued. |
| `sortOrder` | [SortOrder](shapes-1.md#sortorder) | no |  | The order to sort the results in. The default is `DESCENDING`, which returns the newest records first. `ASCENDING` returns the oldest records first. |
| `nextToken` | string | no | length 1..2048 | The pagination token from the `nextToken` of the previous response. Omit it to get the first page. Tokens expire. If the token is malformed or expired, or doesn't match the original request, the request fails with `ValidationException` and the reason `INVALID_PAGINATION_TOKEN`. In that case, start again from the first page. |
| `maxResults` | integer | no | range 1..100; model default `100` | The maximum number of results to return in one page. The default is 100. A page can contain fewer results even when more remain. Use `nextToken` to find out whether more results are available. |

Response (`ListFinancialRecordsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `financialRecordSummaries` | list<[FinancialRecordSummary](shapes-1.md#financialrecordsummary)> |  | The financial record summaries that match your filters, in the requested order. This list is empty when no record matches. |
| `nextToken` | string | length 1..2048 | The pagination token that indicates the next set of results to retrieve. This value is absent when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListFinancialRecords`, lines 1986-2037 of the model file, verbatim): Invoke ListFinancialRecords

```json
          {
            "title": "Invoke ListFinancialRecords",
            "input": {
              "types": [
                "INVOICE"
              ],
              "settlementStatuses": [
                "CLOSED"
              ],
              "sortBy": "ISSUED_AT",
              "sortOrder": "DESCENDING",
              "maxResults": 5
            },
            "output": {
              "financialRecordSummaries": [
                {
                  "id": "INV-1234-5678-9012-3456",
                  "type": "INVOICE",
                  "businessUnit": {
                    "merchantOfRecord": "Amazon Web Services, Inc.",
                    "lineOfBusiness": "AWS_CLOUD_SERVICES"
                  },
                  "amount": {
                    "value": "1000.24",
                    "currency": "USD"
                  },
                  "balances": {
                    "outstanding": {
                      "value": "0.0",
                      "currency": "USD"
                    },
                    "processing": {
                      "value": "0.0",
                      "currency": "USD"
                    },
                    "settled": {
                      "value": "1000.24",
                      "currency": "USD"
                    },
                    "canceled": {
                      "value": "0.0",
                      "currency": "USD"
                    }
                  },
                  "settlementStatus": "CLOSED",
                  "status": "SETTLED",
                  "issuedAt": 1735689600,
                  "closedAt": 1736208000
                }
              ]
            }
          }
```

### `ListPaymentInstruments`

- Lists the payment instruments on your account. This operation returns summaries. To get the details that are specific to an instrument's payment method, use `GetPaymentInstrument`. Results are paginated. Use `nextToken` to retrieve more results.<br>To use this operation, you must have Amazon Web Services Identity and Access Management (IAM) permission for `payments:ListPaymentInstruments`.
- HTTP: `POST /` with `X-Amz-Target: AWSPayments.ListPaymentInstruments`
- CLI: `aws payments list-payment-instruments`
- boto3: `list_payment_instruments` (client `payments`)
- IAM actions: `payments:ListPaymentInstruments`, `aws-portal:ViewPaymentMethods`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `paymentInstrumentSummaries`
- Read-only

Request (`ListPaymentInstrumentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 1..2048 | The pagination token from the `nextToken` of the previous response. Omit it to get the first page. Tokens expire. If the token is malformed or expired, or doesn't match the original request, the request fails with `ValidationException` and the reason `INVALID_PAGINATION_TOKEN`. In that case, start again from the first page. |
| `maxResults` | integer | no | range 1..25; model default `25` | The maximum number of payment instruments to return in one page. The default is 25. A page can contain fewer payment instruments even when more remain. Use `nextToken` to find out whether more payment instruments are available. |

Response (`ListPaymentInstrumentsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `paymentInstrumentSummaries` | list<[PaymentInstrumentSummary](shapes-1.md#paymentinstrumentsummary)> | length ..25 | The payment instruments on your account, one summary for each instrument. This list is empty when your account has no payment instruments. |
| `nextToken` | string | length 1..2048 | The pagination token that indicates the next set of results to retrieve. This value is absent when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListPaymentInstruments`, lines 2176-2201 of the model file, verbatim): Invoke ListPaymentInstruments

```json
          {
            "title": "Invoke ListPaymentInstruments",
            "input": {
              "maxResults": 5
            },
            "output": {
              "paymentInstrumentSummaries": [
                {
                  "id": "1a2b3c4d-5e6f-7a8b-9c0d-111122223333",
                  "arn": "arn:aws:payments::123456789012:payment-instrument:1a2b3c4d-5e6f-7a8b-9c0d-111122223333",
                  "paymentMethod": "CARD",
                  "status": "ACTIVE",
                  "createdAt": 1735689600,
                  "updatedAt": 1738368000
                },
                {
                  "id": "2b3c4d5e-6f7a-8b9c-0d1e-444455556666",
                  "arn": "arn:aws:payments::123456789012:payment-instrument:2b3c4d5e-6f7a-8b9c-0d1e-444455556666",
                  "paymentMethod": "US_ACH_BANK_ACCOUNT",
                  "status": "ACTIVE",
                  "createdAt": 1727740800,
                  "updatedAt": 1727740800
                }
              ]
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/payments/service/2026-09-23/payments-2026-09-23.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_payments.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/payments/2026-09-23/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/payments/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
