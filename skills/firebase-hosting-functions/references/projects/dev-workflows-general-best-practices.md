---
source: https://firebase.google.com/docs/projects/dev-workflows/general-best-practices
---

# General best practices for projects

How to divide apps and environments between Firebase projects.

## Signature / Usage

Register the web variant of an application in the project of its environment, and get its configuration:

Adapted (not in the official docs): `apps:create` and `apps:sdkconfig` of the [Firebase CLI](../cli/commands.md) with one project for each environment.

```bash
firebase apps:create WEB "My app (dev)" --project DEV_PROJECT_ID
firebase apps:create WEB "My app" --project PROD_PROJECT_ID
```

```bash
firebase apps:sdkconfig WEB APP_ID --project DEV_PROJECT_ID
```

## Options / Props

| Variants | Firebase projects |
| --- | --- |
| Web, iOS, and Android version of the same application | Same project |
| Variants that can share resources, such as a free and a paid version, or a blog and a web app | Same project |
| Variants by release status, such as debug and release | **Separate projects**; all platforms of one status together |
| Applications that do not share data and configuration | Separate projects |
| White-label application | One project for each label |

## Notes

- A Firebase project is a Google Cloud project with additional configuration and services. It contains apps and resources.
- All apps of a project share **all** its resources: Hosting, Authentication, databases, storage, functions, other Google Cloud resources, and one Analytics property, with a data stream for each app.
- If debug and release builds share a project, debug data can pollute or overwrite production data.
- Avoid *multi-tenancy* (independent apps in one project). It causes problems with privacy, aggregated analytics, shared authentication, complex database structures, and security rules.
- Source: https://firebase.google.com/docs/projects/dev-workflows/general-best-practices (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Environments](./dev-workflows-overview-environments.md)
- [General security guidelines](./dev-workflows-general-security-guidelines.md)
- [Use Firebase with an existing Google Cloud project](./use-firebase-with-existing-cloud-project.md)
