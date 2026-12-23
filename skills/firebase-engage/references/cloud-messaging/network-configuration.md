---
source: https://firebase.google.com/docs/cloud-messaging/network-configuration
---

# Network configuration

Hosts and ports to allow for sending to FCM and for Android devices receiving FCM.

## Signature / Usage

Senders must reach `fcm.googleapis.com` over HTTPS. Snippet taken from https://firebase.google.com/docs/cloud-messaging/send/v1-api

```bash
curl -X POST -H "Authorization: Bearer ya29.ElqKBGN2Ri_Uz...HnS_uNreA" -H "Content-Type: application/json" -d '{
"message":{
   "notification":{
     "title":"FCM Message",
     "body":"This is an FCM Message"
   },
   "token":"bk3RNwTe3H0:CI2k_HHwgIpoDKCIZvvDMExUdFQ3P1..."
}}' https://fcm.googleapis.com/v1/projects/myproject-b5ae1/messages:send
```

## Options / Props

| Server side host | Purpose |
| --- | --- |
| `fcm.googleapis.com` | Sending and v1 topic subscription management |
| `accounts.google.com` | Authentication |
| `oauth2.googleapis.com` | Access tokens for service account credentials (not in the official list) |
| `iid.googleapis.com` | Legacy topic and device group management (deprecated) |

| Device firewall option | Rules |
| --- | --- |
| None (preferred) | — |
| Port filtering | TCP 5228, 5229, 5230, 443 |
| Hostname (TLS SNI) filtering | `mtalk.google.com`, `mtalk4.google.com`, `mtalk-staging.google.com`, `mtalk-dev.google.com`, `alt1-mtalk.google.com` to `alt8-mtalk.google.com`, `android.apis.google.com`, `device-provisioning.googleapis.com`, `firebaseinstallations.googleapis.com` |
| IP filtering (strongly not recommended) | All addresses of Google's `goog.json`, updated monthly |

## Notes

- No IP allowlist is provided for the server endpoints, and the host list can change.
- With NAT or SPI firewalls use a timeout of 30 minutes or more for ports 5228-5230.
- The device connection cannot go through a proxy. APNs delivery needs the ports Apple specifies.
- VPNs: FCM bypasses a bypassable VPN for the push connection (registration traffic still uses it); otherwise delivery may be delayed and use more battery.
- [Troubleshooting](./troubleshooting.md) lists only ports 5228 to 5230 and recommends allowing Google ASN 15169 blocks, while this page adds 443 and strongly discourages IP filtering.
- The page has no code; the request above is borrowed.
- `oauth2.googleapis.com` is added because the Google auth library used by the Admin SDK requests tokens from `https://oauth2.googleapis.com/token` (`google-auth-library` 11.4.1). Without it, an egress allowlist blocks authentication.
- Source: https://firebase.google.com/docs/cloud-messaging/network-configuration (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Server environment](./server-environment.md)
- [Troubleshooting](./troubleshooting.md)
