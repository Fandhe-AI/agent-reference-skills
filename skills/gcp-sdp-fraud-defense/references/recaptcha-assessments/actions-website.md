---
source: https://docs.cloud.google.com/recaptcha/docs/actions-website
---

# Action Names for Websites

Action names describe user-initiated events when integrating Google Cloud Fraud Defense (formerly reCAPTCHA Enterprise) on websites. You pass one in the `action` parameter of `grecaptcha.enterprise.execute()`, then pass the same value as `expectedAction` when creating the assessment. Action names give better visibility in the Fraud Defense dashboards in the Google Cloud console.

## Signature / Usage

Snippet showing where the action name is checked on the backend (`expectedAction` in the assessment request body):

```json
{
  "event": {
    "token": "TOKEN",
    "siteKey": "KEY_ID",
    "userAgent": "USER_AGENT",
    "userIpAddress": "USER_IP_ADDRESS",
    "ja4": "JA4",
    "ja3": "JA3",
    "expectedAction": "USER_ACTION"
  }
}
```

## Options / Props

### Recommended action names

| Action name | User initiated event |
|---|---|
| `signup` | Sign up on the website. |
| `login` | Log in to the website. |
| `password_reset` | Request to reset the password. |
| `get_price` | Fetch price for an item. |
| `cart_add` | Add items to the cart. |
| `cart_view` | View the contents of the cart. |
| `payment_add` | Add or update payment information (e.g. card details or address). |
| `checkout` | Check out from the website. |
| `transaction_confirmed` | Confirmation that a transaction was processed. |
| `play_song` | Play a song from a list. |

## Notes

- Action names can only contain alphanumeric characters, slashes, and underscores, and are not case-sensitive. The source recommends names that are unique, meaningful, and not specific to users. For a page with multiple applicable actions, concatenate the action strings, for example `cart_view_payment`.
- Names do not need to be confined to the list, but using the recommended names lets Fraud Defense associate user actions with page types and improves monitoring for attacks such as falsified or duplicated actions.
- Actions are not supported for checkbox key integrations that render widgets explicitly (stated on https://docs.cloud.google.com/recaptcha/docs/create-assessment-website).
- Snippet taken from https://docs.cloud.google.com/recaptcha/docs/create-assessment-website
- Related install pages: https://docs.cloud.google.com/recaptcha/docs/instrument-web-pages (score-based keys), https://docs.cloud.google.com/recaptcha/docs/instrument-web-pages-with-checkbox (checkbox keys), https://docs.cloud.google.com/recaptcha/docs/instrument-web-pages-policy (policy-based challenge keys).
- Source: https://docs.cloud.google.com/recaptcha/docs/actions-website (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-assessment-website.md](./create-assessment-website.md)
- [interpret-assessment-website.md](./interpret-assessment-website.md)
