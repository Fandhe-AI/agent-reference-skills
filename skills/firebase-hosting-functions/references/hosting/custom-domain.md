---
source: https://firebase.google.com/docs/hosting/custom-domain
---

# Connect a custom domain

Serve a Hosting site on your own apex domain or subdomain. Hosting provisions an SSL certificate and serves content over its CDN.

## Signature / Usage

> [!NOTE]
> Each custom domain can only be connected to one Hosting site, and is limited to 20 subdomains per apex domain because of SSL certificate minting limits.

In the Firebase console, open the [Hosting page](https://console.firebase.google.com/project/_/hosting/sites) and click **Add custom domain** (with [multiple sites](./multisites.md), **View** the site first). Enter the domain, optionally redirect it to a second domain (such as `example.com` to `www.example.com`), and continue to the DNS records.

### Verify the domain

If the wizard requests it, add a `TXT` record at your apex domain with the unique verification value. Keep this record permanently: Hosting uses it to prove ownership and to assign and renew certificates. Allow up to 24 hours for propagation, then click **Verify**.

### Quick Setup or Advanced Setup

- **Quick Setup**: for domains that are not receiving traffic, or transfers from another Hosting site. Add the records that the wizard shows, pointing the domain to the listed IP addresses. Remove A and CNAME records that point to other providers, and any AAAA records, or the certificate cannot be provisioned.
- **Advanced Setup**: zero-downtime migration from another provider. First add the ownership `TXT` record (`hosting-site=SITE_ID`), optional `CAA` records, and an ACME challenge (DNS `TXT` on `_acme-challenge`, or an uploaded file for HTTP). After the certificate is provisioned, add the A/AAAA records that point to Hosting.

ACME challenges expire after 7 days and each is valid for only one verification attempt. If the wizard shows new values, replace the old record or file.

Snippet taken from https://firebase.google.com/docs/hosting/quickstart
```
firebase deploy --only hosting
```

### Wait for SSL certificate provisioning

A certificate is provisioned and deployed across the CDN within 24 hours after you point your DNS A records to Hosting. Your domain appears as a Subject Alternative Name of the FirebaseApp certificate. While provisioning, the browser might show an invalid certificate. With Advanced Setup, the previous provider keeps serving until the status is **Connected**. Hosting renews certificates automatically while the `TXT` and A records remain.

### Host field by DNS provider

Many providers expect a short value in the **Host** field, not the full domain name that the console shows. Entering the full name can create `example.com.example.com` and leave the domain in **Needs setup**.

| Host shown in console | Cloudflare, NameCheap, Squarespace | Google Cloud DNS |
|---|---|---|
| `example.com` | `@` | Leave **DNS name** blank |
| `www.example.com` | `www` | `www` |
| `_acme-challenge.example.com` | `_acme-challenge` | `_acme-challenge` |

Check propagation with the Google Admin Toolbox [Dig service](https://toolbox.googleapps.com/apps/dig/#A/).

## Options / Props

| Record type | Purpose |
|---|---|
| `A` | IPv4 addresses shown in the wizard. Remove A records that point to other providers. |
| `AAAA` | IPv6 addresses. Remove existing records unless the wizard asks you to add them. |
| `CNAME` | Points to another domain name. Remove CNAMEs to other providers on the connected domain. |
| `TXT` | Ownership (`hosting-site=SITE_ID`, keep permanently) and the Advanced Setup SSL challenge. |
| `CAA` | Certificate authority allowlist; only needed if existing records would block minting. |

| Setup status | Meaning |
|---|---|
| **Needs setup** | DNS records not propagated or wrong (check the Host value), or in Advanced Setup the challenge failed or expired. |
| **Pending** | No certificate yet: CAA records too restrictive (allow `letsencrypt.org` and `pki.goog`), invalid or expired challenge, or too many subdomains. |
| **Minting Certificate** | The certificate is being produced. |
| **Connected** | DNS records and certificate are in place. |

## Notes

- The DNS step assumes that the project already has a Hosting site.
- Remove DNS records that point to services you no longer control, and remove the records for domains that you disconnect.
- Omitted: the footnote about "Exclusive" record types, which the official page does not tie to a column heading: A, AAAA, and CNAME are marked "Yes" in the unlabeled third column of its record type table. For an exclusive type, only Hosting records of that type may be on the domain, so delete any others.
- Source: https://firebase.google.com/docs/hosting/custom-domain (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Set up multiple sites](./multisites.md)
- [Manage channels, releases, and versions](./manage-hosting-resources.md)
