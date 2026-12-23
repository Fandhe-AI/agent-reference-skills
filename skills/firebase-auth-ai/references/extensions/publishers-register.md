---
source: https://firebase.google.com/docs/extensions/publishers/register
---

# Register as an extensions publisher

A publisher ID identifies the author of shared extensions; users install them as `publisher-id/extension-id`. **New publisher registrations are temporarily paused** while the publishing ecosystem is reviewed.

**Warning:** the Firebase Extensions service is deprecated and will shut down on **March 31, 2027**. Installed extensions keep running, but users can no longer update, reconfigure, or uninstall them with the console or the CLI, or download their configuration, after that date. Extension authors: see [migrate for publishers](./publishers-migrate.md).

## Signature / Usage

The install name has this form:

```
your-publisher-id/your-extension-id
```

The official page offers [console registration](https://console.firebase.google.com/?createPublisherProfile) and, for organizations whose [policy constraints](https://cloud.google.com/resource-manager/docs/organization-policy/overview) block it, the command below. **In firebase-tools 16.0.1 `ext:dev:register` is disabled**: it exits with an error saying new publisher profile IDs are no longer supported.

```bash
firebase ext:dev:register --project=PROJECT_ID
```

## Notes

- Source: https://firebase.google.com/docs/extensions/publishers/register (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/extensions/faq-and-troubleshooting (retrieved 2026-12-23; the shutdown date and its effects)

### Publisher ID and project (existing publishers)

- The ID is usually a company or brand name. It can't be changed without registering a new one and republishing the extensions.
- It is permanently linked to a Firebase project dedicated to IAM, publishing, and metrics. Use that project only for this: add no apps and enable no other Firebase services.
- The project has a [project lien](https://cloud.google.com/resource-manager/docs/project-liens) against accidental deletion. To delete the publisher profile and project, contact `firebase-extensions-publisher-projects@google.com`.
- **Important:** Firebase uses the publisher project **only** to manage who can publish under the ID (IAM) and to show extension metrics. It doesn't host extension code and has no access to data your extension collects or creates.
- The registration creates a new publisher project and profile, viewable on the same console page. The CLI route expected an existing Firebase project (convert a Google Cloud project first) not used for other Firebase services, since publisher projects are treated differently and those services aren't easily accessible in the console.
- To unregister an ID, for example to link it to another project, contact [support](https://firebase.google.com/support/troubleshooter/contact).

## Related

- [Upload and publish](./publishers-upload-and-publish.md)
- [Access and IAM roles for extensions](./publishers-access.md)
- [Migrate for publishers](./publishers-migrate.md)
