---
source: https://docs.slack.dev/authentication/verifying-requests-from-slack
---

# Verifying requests from Slack

Check every incoming Slack request by recomputing its HMAC SHA-256 signature with your app's signing secret, or by using mutual TLS.

## Signature / Usage

1. Get the **Signing Secret** (**Basic Information**). Use it as a plain UTF-8 string, no binary conversion.
2. Take the raw request body before any deserialization (Flask: `request.get_data()` before touching anything else).
3. Read `X-Slack-Request-Timestamp` and reject requests more than five minutes from local time (replay protection):

```python
timestamp = request.headers['X-Slack-Request-Timestamp']
if absolute_value(time.time() - timestamp) > 60 * 5:
    return
```

4. Build the base string: version `v0`, timestamp and raw body joined with `:`.

```
sig_basestring = 'v0:' + timestamp + ':' + request_body
```

5. HMAC SHA-256 it with the signing secret, hex digest, prefix `v0=`:

```
my_signature = 'v0=' + hmac.compute_hash_sha256(
slack_signing_secret,
sig_basestring
).hexdigest()
```

6. Compare with the `X-Slack-Signature` header using a constant-time HMAC compare rather than `==`:

```
slack_signature = request.headers['x-slack-signature']
if hmac.compare(my_signature, slack_signature):
    # hooray, the request came from Slack!
    deal_with_request(request)
```

These blocks are the source's pseudocode, not a runnable library API.

## Options / Props

| Item | Value |
| --- | --- |
| Signature header | `X-Slack-Signature` (header names are case-insensitive) |
| Timestamp header | `X-Slack-Request-Timestamp` |
| Version prefix | `v0` |
| Signed request types | Events API, interactivity (block actions, view submissions/closures, block suggestions, shortcuts), slash commands, Slackbot MCP Client |
| Also signed (legacy) | Interactive messages, message buttons, message menus, outgoing webhooks |

## Notes

- Signing secrets replace the deprecated verification tokens; use only the signing secret.
- Bolt for JavaScript, Python and Java verify signatures for you. Provide the secret through an environment variable, e.g. `SLACK_SIGNING_SECRET`. The `createMessageAdapter` snippet is the source's Node interactive-messages adapter example, not Bolt code.

```node
// Create the adapter using the app's signing secret, read from env
const interactions = createMessageAdapter(process.env.SLACK_SIGNING_SECRET);
```

- Regenerate the signing secret or client secret with **Regenerate** in app settings. After a client secret regeneration the old one stays valid for 24 hours unless revoked; redeploy within that window.

### Mutual TLS (alternative)

Verification happens at your TLS-terminating server instead of in application code.

1. Configure it to request client certificates and accept any DigiCert root CA (requests include needed intermediates).
2. Extract `Subject Alternative Name` `DNS:platform-tls-client.slack.com` (recommended per RFC 6125) or `Subject Common Name` `platform-tls-client.slack.com`.
3. Forward it in a header (e.g. `X-Client-Certificate-SAN: platform-tls-client.slack.com`). Make sure the header was not already present, and that the app server knows the TLS terminator added it.
4. Accept only the exact value `platform-tls-client.slack.com`; reject all other domains, including other slack.com subdomains.

## Related

- [Security best practices](./security-best-practices.md)
- [Events API](https://docs.slack.dev/apis/events-api)
