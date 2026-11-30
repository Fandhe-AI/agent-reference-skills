---
source: https://docs.cloud.google.com/migrate/containers/docs/m2c-cli/wordpress/wordpress-customizing-a-migration-plan
---

# Customize migration plan for WordPress sites

Review and edit the `m2c` CLI migration plan (`ANALYSIS_OUTPUT_PATH/config.yaml`) of a WordPress migration before you execute it. The plan has a `sites` structure (image name, parent image, root directory, database values) and a data migration plan with a persistent volume claim for `wp-content`.

## Signature / Usage

### Migration plan structure

```yaml
sites:
- # Image name. Edit this to change the artifacts naming.
  imageName: wordpress
  # Parent WordPress image for the generated container image.
  fromImage: wordpress:6.1-php7.4-apache
  # WordPress root directory.
  rootDirectory: /var/www/html/
  # Database connection values.
  databaseValues:
  - name: DB_NAME
    value: database_name_here
  - name: DB_USER
    value: username_here
  - name: DB_PASSWORD
    value: password_here
  - name: DB_HOST
    value: host_here
```

### Specify the Docker image

The plan generates a Docker community image tag from the WordPress version. To change it or provide your own image, edit `fromImage`:

```yaml
# Parent WordPress image for the generated container image.
  fromImage: wordpress:6.1-php7.4-apache
```

### Data migration plan

The uploaded content, plugins and themes in `wp-content` are exported to a PVC that is attached and mounted to the migrated pod.

```yaml
volumes:
- deploymentPvcName: wordpress-pvc
  folders:
  - /var/www/html/wp-content
  newPvc:
    spec:
      accessModes:
      - ReadWriteOnce
      resources:
        requests:
          storage: 10G
```

## Options / Props

| Field | Description |
|-------|-------------|
| `imageName` | Image name; edit to change artifact naming |
| `fromImage` | Parent WordPress image |
| `rootDirectory` | WordPress root directory |
| `databaseValues` | `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST` extracted from the VM; passed to the migrated pod |
| `volumes[].folders` | Folders exported to the PVC (`/var/www/html/wp-content`) |

## Notes

- Source: https://docs.cloud.google.com/migrate/containers/docs/m2c-cli/wordpress/wordpress-customizing-a-migration-plan (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Applies to WordPress sites migrated with the `m2c` CLI. Migrate to Containers does not migrate the database: if the site uses one, make sure it is accessible from the target cluster.
- To change the site's URL as part of the migration, the database contents must be updated (see https://wordpress.org/documentation/article/changing-the-site-url/).
- Credentials: `DB_PASSWORD` is carried in the plan as a plain value (the sample is the placeholder `password_here`); the source does not describe how to protect it.
- The `fromImage` sample is copied as written, including its indentation.

## Related

- [linux-customizing-a-migration-plan.md](./linux-customizing-a-migration-plan.md)
- [tomcat-customizing-a-migration-plan.md](./tomcat-customizing-a-migration-plan.md)
