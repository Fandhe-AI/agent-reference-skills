---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/concepts/user-provided-services
---

# User-provided services (Kf 2.11)

Users can use services that aren't available in the marketplace by creating user-provided service instances. Once created, they behave like service instances created through the marketplace; creating, listing, updating, deleting, binding and unbinding are all supported. The name of a user-provided service must be unique across all service instances in a Space, including services created through a service broker.

## Signature / Usage

### Create a user-provided service

The alias for `kf create-user-provided-service` is `kf cups`. A service can be created with credentials and/or a list of tags; the credentials passed to `-p` must be valid JSON (inline or loaded from a file path).

```bash
kf cups my-db -p '{"username":"admin", "password":"test123", "some-int-val": 1, "some-bool": true}' -t "comma, separated, tags"
```

The credentials here are the source's sample values. For real credentials, put the JSON in a file and pass its path to `-p` (the source says `-p` also loads the JSON from a file path), so the password does not stay in your shell history or on the command line; the same applies to `kf uups` below.

Deliver the credentials to one or more Apps with `kf bind-service`. For an App with the bound service `my-db`, `VCAP_SERVICES` contains:

```json
{
  "user-provided": [
    {
      "name": "my-db",
      "instance_name": "my-db",
      "label": "user-provided",
      "tags": [
        "comma",
        "separated",
        "tags"
      ],
      "credentials": {
        "username": "admin",
        "password": "test123",
        "some-int-val": 1,
        "some-bool": true
      }
    }
  ]
}
```

### Update a user-provided service

The alias for `kf update-user-provided-service` is `kf uups`.

```bash
kf uups my-db -p '{"username":"admin", "password":"new-pw", "new-key": "new-val"}'
```

The updated `VCAP_SERVICES` is:

```json
{
  "user-provided": [
    {
      "name": "my-db",
      "instance_name": "my-db",
      "label": "user-provided",
      "tags": [
        "comma",
        "separated",
        "tags"
      ],
      "credentials": {
        "username": "admin",
        "password": "new-pw",
        "new-key": "new-val"
      }
    }
  ]
}
```

## Notes

- Use case from the source: a database admin holds credentials (URL, port, username, password) for a database managed outside Kf, creates a user-provided service with them, and developers bind the instance to Apps so the credentials are shared without leaving the platform. The `my-db` credentials above are the source's sample values.
- Binding has the same effect for user-provided and marketplace services; the Apps' `VCAP_SERVICES` is populated with all bound services.
- New credentials and/or tags passed to `uups` completely overwrite the existing ones. Tags not specified in the update stay unchanged.
- Updated credentials are reflected on the App only after the service is unbound and rebound. No restart or restage is required.
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/concepts/user-provided-services (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [managed-services.md](./managed-services.md)
- [app-runtime.md](./app-runtime.md)
