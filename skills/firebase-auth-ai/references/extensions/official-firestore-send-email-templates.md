---
source: https://firebase.google.com/docs/extensions/official/firestore-send-email/templates
---

# Trigger Email: Handlebars templates

With the "Templates collection" parameter set, emails are rendered from [Handlebars](https://handlebarsjs.com/) template documents. The document ID is the template name.

**Warning:** the Firebase Extensions service is deprecated and will shut down on **March 31, 2027**. Installed extensions keep running, but you can no longer update, reconfigure, or uninstall them with the console or the CLI, or download their configuration, after that date. Users: see [migrate from extensions](./users-migrate.md).

## Signature / Usage

A template document with ID `following`:

```javascript
{
  subject: "@{{username}} is now following you!",
  html: "Just writing to let you know that <code>@{{username}}</code> ({{name}}) is now following you.",
  attachments: [
    {
     filename: "{{username}}.jpg",
     path: "{{imagePath}}"
    }
  ]
}
```

Send with it by adding `template.name` and `template.data` to a mail document:

Adapted (not in the official docs): `getFirestore()` replaces the namespaced `admin.firestore()`, and the write is awaited.

```javascript
import { getFirestore } from "firebase-admin/firestore";

// In an async function, after initializeApp():
await getFirestore()
  .collection("MAIL_COLLECTION")
  .add({
    toUids: ["abc123"],
    template: {
      name: "following",
      data: {
        username: "ada",
        name: "Ada Lovelace",
        imagePath: "https://example.com/path/to/file/image-name.jpg"
      },
    },
  });
```

A partial has `partial: true`:

```javascript
{
  partial: true,
  html: "<p>This mail was sent by ExampleApp, Inc. <a href='https://example.com/unsubscribe'>Unsubscribe</a></p>",
  text: "This mail was sent by ExampleApp, Inc. Unsubscribe here: https://example.com/unsubscribe"
}
```

Include it by its document ID:

```html
<p>This is my main template content, but it will use a common footer.</p>

{{> footer }}
```

## Options / Props

| Template field | Value |
| --- | --- |
| `subject` | Subject template string |
| `text` | Plaintext template string |
| `html` | HTML template string |
| `amp` | [AMP4EMAIL](https://amp.dev/documentation/guides-and-tutorials/learn/email-spec/amp-email-format/) template string |
| `attachments` | Array of attachments with template strings as values ([Nodemailer options](https://nodemailer.com/message/attachments/): utf-8 string, custom content type, URL, encoded string, data URI, pre-generated MIME node; no access to the cloud server's file system) |
| `partial` | `true` makes the document a [partial](https://handlebarsjs.com/guide/partials.html) |

## Notes

- Source: https://firebase.google.com/docs/extensions/official/firestore-send-email/templates (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/extensions/faq-and-troubleshooting (retrieved 2026-12-23; the shutdown date and its effects)
- Each of a partial's `subject`, `html`, `text`, and `amp` is a partial used only in its own environment.
- `toUids` requires the "Users collection" parameter; see [Trigger Email](./official-firestore-send-email.md).
- Adapted: the official snippet calls `admin.firestore()`, which `firebase-admin` 14.7.0 does not export, and does not wait for `add()`. The snippet here uses `getFirestore()` and awaits the write.

## Related

- [Trigger Email](./official-firestore-send-email.md)
- [Delivery status](./official-firestore-send-email-delivery-status.md)
