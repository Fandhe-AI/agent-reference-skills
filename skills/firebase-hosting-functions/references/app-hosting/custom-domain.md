---
source: https://firebase.google.com/docs/app-hosting/custom-domain
---

# Connect a custom domain

Serve a backend from your own domain (apex or subdomain). App Hosting provisions an SSL certificate for each domain.

## Signature / Usage

Start from an existing backend (created, for example, with the command below), then **App Hosting > View Dashboard > Settings > Add custom domain**. You can optionally redirect the domain to a second one (for example, between `example.com` and `www.example.com`).

Snippet taken from https://firebase.google.com/docs/app-hosting/configure
```bash
firebase apphosting:backends:create --project PROJECT_ID
```

- **Migrate a domain** (no downtime): first **Prepare domain** (add the records that verify the domain and allow TLS), click **Verify records**, then apply the **Direct to App Hosting** records that move traffic, and verify again.
- **Connect a new domain** (downtime acceptable): apply all records shown by the wizard and click **Verify records**.

In the DNS provider, enter `@` or an empty host for an apex domain, and the full name or the subdomain label for a subdomain. Check propagation with the [Dig tool](https://toolbox.googleapps.com/apps/dig/#A/).

## Options / Props

| Record type | Use |
| --- | --- |
| A | IPv4 address |
| AAAA | Not used by App Hosting; remove existing ones |
| CNAME | Subdomains only: easy onboarding (`_custom-domain...`) and certificate validation (`_acme-challenge...`) |
| TXT | `fah-claim=[UUID]` selects which custom domain to serve |
| CAA | Requested only if otherwise certificates cannot be minted |

| Status | Meaning |
| --- | --- |
| Needs setup | DNS records have not propagated (check after 24 hours), or A/CNAME records point to other providers |
| Pending | Set up correctly but no certificate yet. Allow `letsencrypt.org` and `pki.goog` in restrictive CAA records |
| Minting Certificate | Certificate is being produced |
| Connected | DNS records and certificate are in place |

## Notes

- **Remove A and CNAME records that point to other providers**, or no certificate can be provisioned.
- **Do not remove the `_acme-challenge` CNAME record** after onboarding, or certificate renewal stops.
- DNS propagation can take up to 24 hours, and so can certificate provisioning; you may see certificate errors meanwhile.
- A custom domain connected in the console before Q3 2025 may not load in Android WebView; see [troubleshooting](./troubleshooting.md).
- Source: https://firebase.google.com/docs/app-hosting/custom-domain (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [FAQ and troubleshooting](./troubleshooting.md)
- [Get started with App Hosting](./get-started.md)
