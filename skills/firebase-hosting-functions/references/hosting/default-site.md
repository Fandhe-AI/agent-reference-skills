---
source: https://firebase.google.com/docs/hosting/default-site
---

# Default Hosting site

A project's default Hosting site is its primary site, with the subdomains `DEFAULT_SITE_ID.web.app` and `DEFAULT_SITE_ID.firebaseapp.com`. It is the default CLI deploy target (unless you use deploy targets), and its `firebaseapp.com` domain is the default `authDomain` for Firebase Authentication.

## Signature / Usage

Projects created (or Google Cloud projects with Firebase added) before October 15, 2026 got the default site automatically. Since then it is created on demand, and **the first Hosting site created in a project always becomes the default site**.

- Explicitly: `firebase hosting:sites:create SITE_ID`, or REST [`projects.sites.create`](https://firebase.google.com/docs/reference/hosting/rest/v1beta1/projects.sites/create).
- Implicitly, asking for a preferred site ID or asking you to create it: creating a Web App in the console, `firebase init hosting`, `firebase init` with hosting or authentication selected, `firebase init auth`, `firebase deploy --only hosting`, `firebase deploy` with `hosting` in `firebase.json`, `firebase apps:create web`.
- Implicitly and automatically, without asking: enabling Firebase Authentication in the console, or enabling `identitytoolkit.googleapis.com`.

Find the domain in the `authDomain` field of the Web App config (console: Project settings > General > Your apps > Config), with the CLI, or through [`projects.sites.list`](https://firebase.google.com/docs/reference/hosting/rest/v1beta1/projects.sites/list), where the default site has `"type": "DEFAULT_SITE"` and its domain is in `defaultUrl`.

```bash
firebase apps:sdkconfig web --project PROJECT_ID
```

## Notes

- Create the default site **before** the Web App when possible, so that the configuration includes `authDomain`. The `projects.webApps.create` endpoint neither creates the site nor prompts for it.
- You cannot change or delete the default site. For another site ID, create an [additional site](./multisites.md).
- The default site ID may differ from the project ID. When Firebase creates the site automatically it tries the project ID, and appends 5 random characters if that ID is taken.
- If your project ID has not been used as a site ID, any project can take it, including one you do not control. If you choose another default site ID, consider creating an additional site that uses your project ID.
- The `authDomain` in your codebase may have been edited by hand, so it is not the most reliable source.
- "Not having a default Hosting site" errors are fixed by creating the default site.
- Adapted: the official text describes the change as taking effect "starting October 15, 2026" and splits projects into before and after that date. The date had passed at retrieval, so this page states the change as already in effect.
- Source: https://firebase.google.com/docs/hosting/default-site (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [FAQ and troubleshooting](./faq-and-troubleshooting.md)
- [Share project resources across multiple sites](./multisites.md)
