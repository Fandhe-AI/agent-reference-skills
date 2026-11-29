---
source: https://docs.cloud.google.com/recaptcha/docs/additional-signals
---

# Additional Signals (Transaction Data)

Additional fields you can send when creating assessments to improve the quality of scores. They are carried in `transaction_data` of the event; see the `TransactionData` reference at https://docs.cloud.google.com/recaptcha/docs/reference/rest/v1/projects.assessments#transactiondata. Applies to Google Cloud Fraud Defense (formerly reCAPTCHA Enterprise).

## Signature / Usage

Sample request body with transaction data fields (example values as in the source):

```json
{
    "event": {
        "token": "YOUR_TOKEN",
        "site_key": "KEY_ID",
        "expected_action": "YOUR_CHECKOUT_ACTION_NAME",
        "transaction_data": {
            "transaction_id": "txid-1234567890",
            "payment_method": "credit-card",
            "card_bin": "411111",
            "card_last_four": "1234",
            "currency_code": "USD",
            "value": 39.98,
            "shipping_value": 7.99,
            "shipping_address": {
                "recipient": "name1 name2",
                "address": [
                    "123 Street Name",
                    "Apt 1"
                ],
                "locality": "Sunnyvale",
                "administrative_area": "CA",
                "region_code": "USA",
                "postal_code": "123456"
            },
            "billing_address": {
                "recipient": "name1 name2",
                "address": [
                    "123 Street Name",
                    "Apt 1"
                ],
                "locality": "Sunnyvale",
                "administrative_area": "CA",
                "region_code": "USA",
                "postal_code": "123456"
            },
            "user": {
                "account_id": "abcde12345",
                "creation_ms": 1650000000000,
                "email": "user@example.com",
                "email_verified": true,
                "phone_number": "+18005550175",
                "phone_verified": false
            },
            "merchant": {
                "account_id": "abcde12345",
                "creation_ms": 1650000000000,
                "email": "user@example.com",
                "email_verified": true,
                "phone_number": "+1+18005550178",
                "phone_verified": false
            },
            "items": [
                {
                    "name": "first item",
                    "value": 19.99,
                    "quantity": 1,
                    "merchant_account_id": "abcde12345"
                },
                {
                    "name": "second item",
                    "value": 19.99,
                    "quantity": 1,
                    "merchant_account_id": "abcde12345"
                }
            ],
            "gateway_info": {
                "name": "google",
                "gateway_response_code": "SUCCESS",
                "avs_response_code": "Y",
                "cvv_response_code": "Y"
            }
        }
    }
}
```

## Notes

- The PII data for Fraud Prevention is not displayed in the platform logs.
- The sample values (card BIN, emails, phone numbers, addresses) are example data from the source, copied as written, including the `merchant.phone_number` value `+1+18005550178`.
- The sample uses snake_case field names (`site_key`, `expected_action`, `transaction_data`, ...) as the source writes them; for the field list see the `TransactionData` reference linked above.
- Create the assessment as described in https://docs.cloud.google.com/recaptcha/docs/create-assessment-website, and annotate with transaction events at https://docs.cloud.google.com/recaptcha/docs/annotate-assessment-fp.
- Source: https://docs.cloud.google.com/recaptcha/docs/additional-signals (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-assessment-website.md](./create-assessment-website.md)
- [annotate-assessment.md](./annotate-assessment.md)
