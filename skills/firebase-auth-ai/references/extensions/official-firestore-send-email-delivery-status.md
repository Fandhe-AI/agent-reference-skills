---
source: https://firebase.google.com/docs/extensions/official/firestore-send-email/delivery-status
---

# Trigger Email: delivery status

The extension creates and updates a `delivery` field on each mail document while processing it.

**Warning:** the Firebase Extensions service is deprecated and will shut down on **March 31, 2027**. Installed extensions keep running, but you can no longer update, reconfigure, or uninstall them with the console or the CLI, or download their configuration, after that date. Users: see [migrate from extensions](./users-migrate.md).

## Signature / Usage

Adding a document like this starts processing. The state usually goes `PENDING` → `PROCESSING` → `SUCCESS` or `ERROR`.

Snippet taken from <https://firebase.google.com/docs/extensions/official/firestore-send-email>

Adapted (not in the official docs): `getFirestore()` replaces the namespaced `admin.firestore()`, and the write is awaited.

```javascript
import { getFirestore } from "firebase-admin/firestore";

// In an async function, after initializeApp():
await getFirestore().collection('mail').add({
  to: 'someone@example.com',
  message: {
    subject: 'Hello from Firebase!',
    html: 'This is an <code>HTML</code> email body.',
  },
})
```

## Options / Props

| `delivery` field | Value |
| --- | --- |
| `state` | `PENDING`, `PROCESSING`, `SUCCESS`, or `ERROR` |
| `startTime` | When processing began |
| `endTime` | When processing ended (`SUCCESS` or `ERROR`) |
| `error` | Delivery error message, if any |
| `attempts` | Number of delivery attempts |
| `leaseExpireTime` | Time at which a hung `PROCESSING` state counts as an error |
| `info` | Set after successful delivery to at least one address |

| `info` field | Value |
| --- | --- |
| `messageId` | Message ID of the delivered email |
| `accepted` | Addresses delivered successfully |
| `rejected` | Addresses that could not be delivered |
| `pending` | Addresses temporarily rejected by SMTP |
| `response` | Last SMTP server response |

## Notes

- Source: https://firebase.google.com/docs/extensions/official/firestore-send-email/delivery-status (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/extensions/faq-and-troubleshooting (retrieved 2026-12-23; the shutdown date and its effects)
- Source: https://firebase.google.com/docs/extensions/official/firestore-send-email (retrieved 2026-12-23; the snippet above)
- Adapted: the official snippet calls `admin.firestore()`, which `firebase-admin` 14.7.0 does not export, and does not wait for `add()`. The snippet here uses `getFirestore()` and awaits the write.
- In `SUCCESS` or `ERROR`, further changes to the document do not send another email. To resend with updates, set `state` to `PENDING` or `RETRY`.
- `RETRY` is a value that you set to request another attempt; the official list of states has only the four values in the table.
- Retries are not automatic. For recoverable failures or after fixing the document, set `delivery.state` to `RETRY`; delivery is attempted again and `attempts` increments.

## Related

- [Trigger Email](./official-firestore-send-email.md)
- [Templates](./official-firestore-send-email-templates.md)
