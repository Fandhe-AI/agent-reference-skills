---
source: https://firebase.google.com/docs/extensions
---

# Firebase Extensions

Pre-packaged solutions that add functionality to an app. An installed extension performs tasks in response to HTTPS requests, Cloud Scheduler events, or events from Firebase products such as Cloud Firestore or Firebase Cloud Messaging. **Beta release.**

**Warning:** the Firebase Extensions service is deprecated and will shut down on **March 31, 2027**. Installed extensions keep running, but you can no longer update, reconfigure, or uninstall them with the console or the CLI, or download their configuration, after that date. For new work, use Cloud Functions or a function kit. For installed extensions, see the [migration guide](./users-migrate.md).

## Signature / Usage

Find extensions in the [Extensions Hub](https://extensions.dev/extensions), then install and manage them with the Firebase console or the Firebase CLI. To list the extension instances installed in a project:

Snippet taken from <https://firebase.google.com/docs/extensions/manage-installed-extensions>

```bash
firebase ext:list --project=projectId-or-alias
```

Implementation path:

1. Find an extension in the Extensions Hub.
2. Evaluate it with the [Extensions emulator](https://firebase.google.com/docs/emulator-suite/use_extensions), then [install and configure](./install-extensions.md) it.
3. [View and manage](./manage-installed-extensions.md) the installed instance.

## Notes

- Source: https://firebase.google.com/docs/extensions (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/extensions/faq-and-troubleshooting (retrieved 2026-12-23; the shutdown date and its effects)
- Source: https://firebase.google.com/docs/extensions/manage-installed-extensions (retrieved 2026-12-23; the command above)
- Source: https://firebase.google.com/docs/extensions/samples (retrieved 2026-12-23; the sample app)
- Sample app: [Kara's Coffee](https://github.com/FirebaseExtended/karas-coffee), an e-commerce app built with Firebase.
- **Caution:** Firebase Extensions is a **beta release**. Functionality might change in backward-incompatible ways or have limited support, and a beta release is not subject to any SLA or deprecation policy.

### How it works

An extension is code, written with [Cloud Functions for Firebase](https://firebase.google.com/docs/functions), that runs when a defined event occurs. Unlike plain functions, it relies on an `extension.yaml` file that defines:

- The Google services (APIs) it uses
- The [access roles](./permissions-granted-to-extension.md) it requires
- The extension-specific [resources](./overview-use-extensions.md) it requires
- Its configurable parameters

Installing an instance does the following:

1. Prompts you for the required parameter values.
2. Enables the listed APIs for the project.
3. Creates a new service account for this instance and assigns it the listed roles. The instance runs with that access.
4. Provisions the listed resources (for example, a function).

The extension directory also holds instructional files such as the `README`.

### Key properties

- **Configurable and reusable:** you can use an extension in several projects and install several instances in one project, each with its own configuration, service account, and resources.
- **Limited access:** logic runs on the backend in Cloud Functions, isolated from the client. An instance gets access only to the resources and data listed before installation.
- **Managed scaling:** the backend scales computing resources automatically; you don't provision or decommission servers.
- **Lifecycle:** you can reconfigure, update, or uninstall an instance at any time. Uninstalling deletes resources; see [manage extensions](./manage-installed-extensions.md).

## Related

- [Install extensions](./install-extensions.md)
- [Manage installed extensions](./manage-installed-extensions.md)
- [Extensions manifest](./manifest.md)
- [Build your own extension](./publishers.md)
