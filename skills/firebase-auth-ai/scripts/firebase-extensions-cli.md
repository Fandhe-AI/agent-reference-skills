---
source: https://firebase.google.com/docs/extensions/users/migrate
---

# Firebase CLI: Extensions and function kits

Commands to list, export and migrate installed extensions. **Firebase Extensions will shut down on March 31, 2027**; after that date the configuration can no longer be exported.

## List installed extensions

The output shows whether a replacement kit exists.

```bash
firebase ext:list --project my-project
```

## Save the configuration

Run it in the directory that contains `firebase.json`. It writes the `extensions` section and the `.env` files.

```bash
firebase ext:export
```

## Migrate with one command

This can update the extension, deploys the kit, and uninstalls the extension after you confirm. Confirm the project first, and verify the kit before you accept the uninstall prompt.

```bash
firebase ext:migrate --project <project-id>
```

## Migrate step by step

Follow [the migration guide](../references/extensions/users-migrate.md): update, install the kit, export into it, deploy, and verify. Export before you deploy the kit, and uninstall only after you verify the kit.

Install the kit:

```bash
firebase functions:kits:install --template migration --no-configure --package <npm-package-name> --project <project-id>
```

Export the configuration into the kit. If you accept the prompt and the transfer succeeds, this also stops Extensions from managing the secrets; check the output for secret errors before you uninstall:

```bash
firebase ext:export --mode functions --instance <extension-instance-id> --kit-instance <kit-instance-id> --project <project-id>
```

Deploy the kit. This creates functions, triggers and IAM grants in the project:

```bash
firebase deploy --only functions:firestore-bigquery-export --project my-project
```

Rerun a failed setup task in the deployed project:

```bash
firebase functions:lifecycle:run afterFirstDeploy <kit-instance-id>
```

Uninstall the extension, only after you have verified the kit. This immediately destroys its resources and service account:

```bash
firebase ext:uninstall <extension-instance-id> --project <project-id> --immediate
```

## Notes

- Source: https://firebase.google.com/docs/extensions/users/migrate (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/extensions/manifest (retrieved 2026-12-23; `ext:export`)
- Source: https://firebase.google.com/docs/extensions/faq-and-troubleshooting (retrieved 2026-12-23; the shutdown date)
- The kit commands need `firebase-tools` 15.32.0 or later.

## Related

- [Migrate installed extensions](../references/extensions/users-migrate.md)
- [Migration best practices](../references/extensions/migration-best-practices.md)
- [Deprecation FAQ](../references/extensions/faq-and-troubleshooting.md)
