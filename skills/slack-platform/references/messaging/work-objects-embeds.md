---
source: https://docs.slack.dev/messaging/work-objects-embeds
---

# Work Objects embeds

Render your own HTTPS page in a sandboxed iframe inside the flexpane.

## Signature / Usage

Declare support at unfurl time, then send `preview_url` in `entity.presentDetails`:

```javascript
              full_size_preview: {
                is_supported: true,
                mime_type: 'application/vnd.slack-embed',
              },
```

```javascript
app.get('/embed/document/:docId', (req, res) => {
  // Allow Slack to iframe this page
  res.setHeader(
    'Content-Security-Policy',
    'frame-ancestors https://*.slack.com https://*.slack-gov.com https://*.slack-mcps.com https://slack-mcps-host.com'
  );

  // Verify the signed URL
  if (!verifySignedUrl(req)) {
    return res.status(403).send('Access denied: invalid or expired token.');
  }

  // Serve your embedded content
  const doc = getDocument(req.params.docId);
  res.send(renderEmbedPage(doc));
});
```

(excerpt) Signed URL generation; the `crypto` import is not shown:

```javascript
const SECRET = process.env.EMBED_SIGNING_SECRET;

function generateSignedUrl(baseUrl, params) {
  const url = new URL(baseUrl);
  const expiresAt = Math.floor(Date.now() / 1000) + (params.expiresIn || 600);

  url.searchParams.set('docId', params.docId);
  url.searchParams.set('exp', expiresAt.toString());

  const dataToSign = `${url.pathname}?${url.searchParams.toString()}`;
  const signature = crypto
    .createHmac('sha256', SECRET)
    .update(dataToSign)
    .digest('hex');

  url.searchParams.set('sig', signature);
  return url.toString();
}
```

The verification function is not shown here: it must reject expired or tampered signatures.

## Options / Props

| `attributes.full_size_preview` | Description |
| --- | --- |
| `is_supported` | Required, `true` |
| `mime_type` | Required, `application/vnd.slack-embed` |
| `preview_url` | HTTPS iframe URL; only in `entity.presentDetails` |

| Sandbox | `allow-same-origin` | Default `Origin: null` |
| --- | --- | --- |
| Cookies | Sent and set | Not sent; `Set-Cookie` ignored |
| `fetch` / XHR | Own origin allowed | Other origins need CORS |
| Resources | Cookie auth works | Public, pre-signed or with `Authorization` |

## Notes

- Availability: undistributed apps can use embeds in their own workspace; distributed Marketplace apps need an invitation (pilot).
- Entry points: `chat.unfurl` after `link_shared`, or `chat.postMessage` (needs `text`; no `app_unfurl_url`, `url` identifies the entity).
- Needs a supported entity type, a public HTTPS endpoint and the `entity_details_requested` subscription.
- `full_size_preview` belongs inside `attributes`, not at the root of `entity_payload`.
- The URL must be HTTPS and not on a Slack domain. A `frame-ancestors` directive must list the Slack origins; `slack-mcps-host.com` is needed only for mobile.
- Configure the domain allow list (app settings, Work Objects and rich previews) or embeds will not load. One wildcard covers exactly one label: `*.app.com` excludes `app.com` and `sub1.sub2.app.com`. Multi-level wildcards are unsupported.
- `allow-scripts` is set and there is no channel between Slack and the iframe. Enable `allow-same-origin` in app settings if you rely on cookies.
- Authenticate requests with signed short-lived URLs (TTL of 10 minutes at most recommended) or serve only public content. Exchange the token for cookies or sign subresource URLs.
- The app owner must validate inputs, prevent XSS and injection, and reject expired or tampered signatures; Slack may revoke embed access for malicious content.
- Source inconsistency: the property table marks `preview_url` Required while the same row says the initial unfurl does not need it.

## Related

- [Implementing Work Objects](./work-objects-implementation.md)
- [Entity schema](./work-objects-schema.md)
