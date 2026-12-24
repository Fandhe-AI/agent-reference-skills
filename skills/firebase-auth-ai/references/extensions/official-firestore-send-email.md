---
source: https://firebase.google.com/docs/extensions/official/firestore-send-email
---

# Trigger Email extension

`firestore-send-email` sends an email for each document added to a Cloud Firestore collection: top-level fields give sender and recipients, the `message` field the content.

**Warning:** the Firebase Extensions service is deprecated and will shut down on **March 31, 2027**. Installed extensions keep running, but you can no longer update, reconfigure, or uninstall them with the console or the CLI, or download their configuration, after that date. Users: see [migrate from extensions](./users-migrate.md).

## Signature / Usage

A document write that triggers it (server-side code):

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

Before installing:

1. Set up an outgoing SMTP service (for example Sendgrid, Mailgun, Mailchimp Transactional Email, or your own server); you supply its connection and authentication details.
2. Choose the email documents collection (the official page says its examples use `email`, but its first snippet writes to `mail`).
3. **Write security rules for that collection.** Clients can trigger sending, so unrestricted access lets users send arbitrary mail from your address. Ensure mail goes only to intended recipients and keep free-form content to a minimum; templates let rules verify the data.
4. Optional: a users collection keyed by Authentication UID, each document with an `email` field, to address recipients by UID.
5. Optional: a [templates collection](./official-firestore-send-email-templates.md).

Install from the [console](https://console.firebase.google.com/project/_/extensions/install?ref=firebase/firestore-send-email) or the CLI. The command records the instance in the local [manifest](./manifest.md) without deploying it; confirm the project first, then deploy. You are prompted for SMTP details and the collections.

```
firebase ext:install firebase/firestore-send-email --project=projectId-or-alias
```

Message document content:

```javascript
to: ['someone@example.com'],
message: {
  subject: 'Hello from Firebase!',
  text: 'This is the plaintext section of the email body.',
  html: 'This is the <code>HTML</code> section of the email body.',
}
```

## Options / Props

| Top-level field | Value |
| --- | --- |
| `from` | Sender; defaults to the "Default FROM address" parameter |
| `replyTo` | Reply-to; defaults to the "Default REPLY-TO address" parameter |
| `to`, `cc`, `bcc` | One address or an array |
| `toUids`, `ccUids`, `bccUids` | Array of UIDs; requires the "Users collection" parameter |
| `headers` | Extra header fields, for example `{"X-Custom-Header": "value"}` |

| `message` property | Value |
| --- | --- |
| `messageId` | Message ID header, if any |
| `subject` | Subject |
| `text` | Plaintext content |
| `html` | HTML content |
| `amp` | [AMP4EMAIL](https://amp.dev/documentation/guides-and-tutorials/learn/email-spec/amp-email-format/) content |
| `attachments` | [Nodemailer attachment options](https://nodemailer.com/message/attachments/): utf-8 string, custom content type, URL, encoded string, data URI, pregenerated MIME node. No access to the cloud server's file system |

## Notes

- Source: https://firebase.google.com/docs/extensions/official/firestore-send-email (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/extensions/faq-and-troubleshooting (retrieved 2026-12-23; the shutdown date and its effects)
- `message` should generally be written only by trusted code on your servers or in Cloud Functions.
- Adapted: the official snippet calls `admin.firestore()`, which `firebase-admin` 14.7.0 does not export, and does not wait for `add()`. The snippet here uses `getFirestore()` and awaits the write.
- The CLI behavior (manifest only) is from firebase-tools 16.0.1.
- Delivery results and retries: [delivery status](./official-firestore-send-email-delivery-status.md).

## Related

- [Templates](./official-firestore-send-email-templates.md)
- [Delivery status](./official-firestore-send-email-delivery-status.md)
- [Install extensions](./install-extensions.md)
