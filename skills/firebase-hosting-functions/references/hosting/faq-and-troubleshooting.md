---
source: https://firebase.google.com/docs/hosting/faq-and-troubleshooting
---

# FAQ and troubleshooting

Answers about deployed files, limits, and the deferred creation of the default Hosting site.

## Signature / Usage

### Deployed assets and storage

- **Release history shows more files than the local project**: Firebase adds files with metadata about the site, which are included in the count.
- **Maximum file size**: 2 GB per file. Store larger files in [Cloud Storage for Firebase](https://firebase.google.com/docs/storage).
- **Executable files on the Spark plan**: Spark projects cannot upload or host `.exe`, `.dll`, `.bat`, `.apk`, or `.ipa` files through Hosting or Cloud Storage for Firebase (projects created on or after September 28, 2023; older projects with such files uploaded before that date can still upload them). Upgrade to Blaze, or delete the files ([delete releases](./manage-hosting-resources.md)).

### Hosting sites

- A project supports a maximum of 36 sites ([multiple sites](./multisites.md)).

### Deferred creation of the default Hosting site

Since October 15, 2026, the default site is **not created** when a project is created or Firebase is added to a Google Cloud project. It is created **explicitly** (`firebase hosting:sites:create SITE_ID` or [`projects.sites.create`](https://firebase.google.com/docs/reference/hosting/rest/v1beta1/projects.sites/create)) or **implicitly**. **The first site created in a project always becomes the default site.**

Snippet taken from https://firebase.google.com/docs/hosting/quickstart
```
firebase init hosting
```

Firebase asks you to create the site (or for a preferred ID) when you create a Web App in the console, or run `firebase init hosting`, `firebase init` with Hosting or authentication, `firebase init auth`, `firebase deploy` with `hosting` configured, or `firebase apps:create web`. It creates the site *automatically*, without asking, when you enable Firebase Authentication (console or the `identitytoolkit.googleapis.com` API). `projects.webApps.create` neither creates nor prompts.

Create the default site **before** the Web App when possible, so that the Firebase configuration includes `authDomain`.

> [!WARNING]
> **Warning:** If your project ID has not been used to create a site ID, any project can create a site with that ID, including one you don't control ([learn more](https://firebase.google.com/docs/hosting/default-site#not-using-project-id)). If you don't use it for your default site, consider [creating an additional site](./multisites.md) with it.

### Site ID of the default site

If you choose the ID, any available ID works; the project ID is recommended. When Firebase creates the site automatically, it tries the project ID and appends 5 random characters if it is taken.

## Notes

- Other pages state that every project has a default site and that its `SITE_ID` is the project ID; this page is the authority for projects created since October 15, 2026.
- Corrected: the official text says the changes "take effect starting October 15, 2026"; that date has passed.
- Source: https://firebase.google.com/docs/hosting/faq-and-troubleshooting (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Set up multiple sites](./multisites.md)
- [Get started with Firebase Hosting](./quickstart.md)
