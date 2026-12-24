# extensions

Firebase Extensions is deprecated and will shut down on March 31, 2027 ([official FAQ](./faq-and-troubleshooting.md)).

| Name | Description | Path |
| --- | --- | --- |
| overview | What Firebase Extensions are and how an instance works (beta) | [overview.md](./overview.md) |
| install-extensions | Requirements, install steps, post-install setup, several instances | [install-extensions.md](./install-extensions.md) |
| manage-installed-extensions | List, monitor, update, reconfigure, uninstall | [manage-installed-extensions.md](./manage-installed-extensions.md) |
| manifest | `firebase.json` extensions section, `.env` files, `--local`, `ext:export`, deploy | [manifest.md](./manifest.md) |
| overview-use-extensions | What an instance creates, actions by tool, billing, what stays after uninstall | [overview-use-extensions.md](./overview-use-extensions.md) |
| permissions-granted-to-extension | Service account and roles of each instance | [permissions-granted-to-extension.md](./permissions-granted-to-extension.md) |
| faq-and-troubleshooting | Shutdown on March 31, 2027: effects, migration paths, billing, lifecycle errors, Docker repository and KMS key workaround | [faq-and-troubleshooting.md](./faq-and-troubleshooting.md) |
| migration-best-practices | Safe cutover, undoing a migration, saving the configuration for later | [migration-best-practices.md](./migration-best-practices.md) |
| users-migrate | Replace an installed extension with a function kit: `ext:migrate`, `functions:kits:install`, `ext:export` | [users-migrate.md](./users-migrate.md) |
| users-migrate-self-created | Fork an extension and turn it into your own function kit | [users-migrate-self-created.md](./users-migrate-self-created.md) |
| publishers-migrate | Turn a published extension into an npm function kit (2nd gen functions, params, secrets, roles, lifecycle hooks) | [publishers-migrate.md](./publishers-migrate.md) |
| official-delete-user-data | Delete User Data extension: paths, auto discovery, prefix deletion warning | [official-delete-user-data.md](./official-delete-user-data.md) |
| official-firestore-bundle-builder | Firestore Bundle Builder extension: Hosting rewrite, `loadBundle`, `namedQuery` | [official-firestore-bundle-builder.md](./official-firestore-bundle-builder.md) |
| official-firestore-send-email | Trigger Email extension: setup, security rules, message fields | [official-firestore-send-email.md](./official-firestore-send-email.md) |
| official-firestore-send-email-delivery-status | Trigger Email: `delivery` field, states, retries | [official-firestore-send-email-delivery-status.md](./official-firestore-send-email-delivery-status.md) |
| official-firestore-send-email-templates | Trigger Email: Handlebars templates, partials, attachments | [official-firestore-send-email-templates.md](./official-firestore-send-email-templates.md) |
| publishers | Structure of an extension and what a publisher builds | [publishers.md](./publishers.md) |
| publishers-get-started | Build an extension end to end (tutorial) | [publishers-get-started.md](./publishers-get-started.md) |
| publishers-functions | Functions and triggers in an extension: HTTP, scheduled, event, Eventarc | [publishers-functions.md](./publishers-functions.md) |
| publishers-parameters | User-configured, auto-populated and system parameters | [publishers-parameters.md](./publishers-parameters.md) |
| publishers-access | Google APIs, IAM roles and secrets an extension declares | [publishers-access.md](./publishers-access.md) |
| publishers-lifecycle-events | `onInstall`, `onUpdate`, `onConfigure`, task queues, processing state | [publishers-lifecycle-events.md](./publishers-lifecycle-events.md) |
| publishers-user-hooks | Eventarc events and synchronous hooks for installers | [publishers-user-hooks.md](./publishers-user-hooks.md) |
| publishers-user-documentation | `PREINSTALL`, `POSTINSTALL`, `README`, `CHANGELOG` | [publishers-user-documentation.md](./publishers-user-documentation.md) |
| publishers-register | Publisher ID and project (new registrations are closed) | [publishers-register.md](./publishers-register.md) |
| publishers-upload-and-publish | Upload, publish, deprecate versions, build errors | [publishers-upload-and-publish.md](./publishers-upload-and-publish.md) |
