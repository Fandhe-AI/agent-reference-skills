---
source: https://docs.slack.dev/reference/audit-logs-api/anomalous-events-reference
---

# Anomalous events

Audit log entries with `action: "anomaly"` that flag unexpected user or app behaviour, with a `reason` in `details`.

## Signature / Usage

```json
{
    "action": "anomaly",
    "details": {
        "action_timestamp": 1644428253989994,
        "location": "Reno, Nevada",
        "previous_ip_address": "9.87.65.432",
        "previous_ua": "Mozilla/5.0 (X11; Linux i686; rv:10.0) Gecko/20100101 Firefox/10.0",
        "reason": [
            "ip_address"
        ],
        "ip_address_details": [
            "cloud-asn"
        ]
    }
}
```

Replace the allow-list of trusted ASNs and CIDR ranges with `admin.audit.anomaly.allow.updateItem`:

Adapted (not in the official docs): the `xoxb-` token placeholder is replaced with an `xoxp-` one.

```json
{
    "token":"xoxp-...",
    "trusted_cidr":["8.8.8.8/24","8.8.4.4/22"],
    "trusted_asn":[34245,8530]

}
```

## Options / Props

| `reason` | Trigger | Entities |
| --- | --- | --- |
| `asn` | Suspicious ASN; always with `ip_address` | app, user |
| `excessive_downloads` | Unusual volume of file downloads | app, user |
| `excessive_file_shares` | Unusual volume of file shares | app, user |
| `excessive_malware_uploads` | Many malware files shared | app, user |
| `ip_address` | Odd IP for the token; see `ip_address_details` | app, user |
| `potential_spam` | Heavy `chat.postMessage` or `functions.workflows.publish` calls (`details.api_call_method`) | user |
| `search_volume` | Suspicious searching; deprecated as of 5-02-2025 | user |
| `session_fingerprint` | Stale cookie timestamp or unexpected client fingerprint | user |
| `spoofed_user_agent` | User agent looks forged; comes with `unexpected_client` | user |
| `tor` | Tor exit node | app, user |
| `unexpected_admin_action` | Unusual administrator behaviour | user |
| `unexpected_api_call_volume` | Far more calls than an official client makes | user |
| `unexpected_client` | Anomalous client; see `detected_client`, `detected_os` (not always set) | user |
| `unexpected_credential_testing` | Credential validity probing | app |
| `unexpected_message_deletion` | Mass message deletion | user |
| `unexpected_scraping` | Scraping tool detected | user |
| `unexpected_user_agent` | Unexpected agent change; comes with `user_agent` | user |
| `user_agent` | Agent change such as a downgrade; see `user_agent_change_details` | user |

`ip_address_details` values: `new-asn` (ASN new for this token), `cloud-asn`, `in-ioc-list` (IOC watchlist). If absent, check for `asn`.

Allow-list endpoints:

| Method | Parameters |
| --- | --- |
| `admin.audit.anomaly.allow.updateItem` | `token` (required, org admin user token), `trusted_asn` (array), `trusted_cidr` (array) |
| `admin.audit.anomaly.allow.getItem` | `token` (required); returns `ok`, `trusted_cidr`, `trusted_asn` |

## Notes

- `updateItem` overwrites the list: send all existing entries together with new ones.
- Allow-listed traffic is not marked anomalous.
- `previous_ua` / `previous_ip_address` are blank if unchanged since the session began.
- Automated responses can be [configured](https://slack.com/help/articles/37193054707603-Configure-audit-log-anomaly-event-responses-in-Slack).
- Corrected from the official docs: the sample shows an `xoxb-` (bot) placeholder, but the [method page](https://docs.slack.dev/reference/methods/admin.audit.anomaly.allow.updateitem) requires a user token with the `admin` scope from an org-level install.

## Related

- [Audit Logs API](./audit-logs-api.md)
