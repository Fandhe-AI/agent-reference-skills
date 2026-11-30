---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/managed-services
---

# Using managed services from the marketplace (Kf 2.11)

Find a service class and plan with `kf marketplace`, provision an instance with `kf create-service`, bind it to an App with `kf bind-service`, and read the credentials from `VCAP_SERVICES`. A service class is a specific type of service (for example a MySQL database); a service plan generally corresponds to a version or pricing tier.

## Signature / Usage

### Find a service

```text
$ kf marketplace
5 services can be used in Space "test", use the --service flag to list the plans for a service

Broker      Name        Space      Status  Description
minibroker  mariadb                Active  Helm Chart for mariadb
minibroker  mongodb                Active  Helm Chart for mongodb
minibroker  mysql                  Active  Helm Chart for mysql
minibroker  postgresql             Active  Helm Chart for postgresql
minibroker  redis                  Active  Helm Chart for redis
```

```text
$ kf marketplace --service mysql
Name    Free  Status  Description
5-7-14  true  Active  Fast, reliable, scalable, and easy to use open-source relational database system.
5-7-27  true  Active  Fast, reliable, scalable, and easy to use open-source relational database system.
5-7-28  true  Active  Fast, reliable, scalable, and easy to use open-source relational database system.
```

### Provision a service

Services are provisioned into a single Space.

```text
$ kf create-service mysql 5-7-28 my-db
Creating service instance "my-db" in Space "test"
Waiting for service instance to become ready...
Success
```

```text
$ kf services
Listing services in Space: "test"
Name   ClassName  PlanName  Age   Ready  Reason
my-db  mysql      5-7-28    111s  True   <nil>
```

Adapted (not in the official docs): The `$ ` shell-prompt prefixes are removed so the commands can be pasted as they are.

```bash
kf delete-service my-db
```

### Bind a service

Binding injects credentials into the App.

```text
$ kf bind-service my-app my-db
Creating service instance binding "binding-my-app-my-db" in Space "test"
Waiting for service instance binding to become ready...
Success
```

```text
$ kf bindings
Listing bindings in Space: "test"
Name                  App     Service  Age  Ready
binding-my-app-my-db  my-app  my-db    82s  True
```

After binding, this page's source says to restart the App with `kf restart`; the credentials are then in the `VCAP_SERVICES` environment variable. Other Kf pages say otherwise: the NFS page says the App restarts automatically when the NFS binding changes ([nfs-getting-started.md](./nfs-getting-started.md)), and the user-provided services page says no restart or restage is required after unbinding and rebinding ([user-provided-services.md](./user-provided-services.md)). If the credentials are not in `VCAP_SERVICES`, run `kf restart`.

Adapted (not in the official docs): The `$ ` shell-prompt prefixes are removed so the commands can be pasted as they are.

```bash
kf unbind-service my-app my-db
```

## Notes

- Source inconsistency: this page says "Once a service is bound, restart the App using `kf restart`", while the NFS page (https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/nfs-getting-started) says "Your App automatically restarts when the NFS binding changes." and the user-provided services page (https://docs.cloud.google.com/migrate/kf/docs/2.11/concepts/user-provided-services) says "No restart or restage of the App is required." after unbinding and rebinding. The text states both.
- The marketplace output above (`minibroker` brokers) is the source's example; the brokers listed depend on what is installed in your cluster. For Google Cloud services see the Kf Cloud Service Broker pages.
- Deleting a service instance (`kf delete-service`) and unbinding are shown by the source without extra warnings; try them in a disposable Space first.
- Adapted from the official docs: the source writes these commands with a leading `$ ` shell prompt; the prompt is removed.
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/managed-services (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [user-provided-services.md](./user-provided-services.md)
- [cloud-sb-overview.md](./cloud-sb-overview.md)
- [deploying-cloud-sb.md](./deploying-cloud-sb.md)
- [app-runtime.md](./app-runtime.md)
