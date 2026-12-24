---
source: https://firebase.google.com/docs/admin/migrate-go-v4
---

# Migrate to the Admin SDK for Go v4

Version 4.0.0 uses Go modules, so the major version is part of the import path. The error handling also changed.

## Signature / Usage

Install the versioned module:

Corrected: the official page uses `go install`, which only installs programs. The [Admin SDK setup](https://firebase.google.com/docs/admin/setup) of the same documentation uses `go get` for this module.

```bash
# Install the latest version:
go get firebase.google.com/go/v4@latest

# Or install a specific version:
go get firebase.google.com/go/v4@v4.23.0
```

Change all imports to the versioned path:

```go
package helloworld

import (
        "firebase.google.com/go/v4"
        "firebase.google.com/go/v4/auth"
        "firebase.google.com/go/v4/messaging"
)
```

To stay on version 3:

```bash
# Notice the @v3 suffix.
# This instructs Go tools to fetch the latest v3.x release of the SDK.
go get firebase.google.com/go@v3
```

## Options / Props

### Import paths

| Version 3 | Version 4 |
| --- | --- |
| `firebase.google.com/go` | `firebase.google.com/go/v4` |
| `firebase.google.com/go/auth` | `firebase.google.com/go/v4/auth` |
| `firebase.google.com/go/db` | `firebase.google.com/go/v4/db` |
| `firebase.google.com/go/iid` | `firebase.google.com/go/v4/iid` |
| `firebase.google.com/go/messaging` | `firebase.google.com/go/v4/messaging` |

### Error functions

| Package | New | Deprecated |
| --- | --- | --- |
| `auth` | `IsIDTokenInvalid`, `IsIDTokenExpired`, `IsSessionCookieInvalid`, `IsSessionCookieExpired`, `IsCertificateFetchFailed` | `IsProjectNotFound`, `IsUnknown`, `IsInsufficientPermission`, `IsInvalidEmail` |
| `messaging` | `IsThirdPartyAuthError`, `IsQuotaExceeded`, `IsSenderIDMismatch`, `IsUnregistered`, `IsUnavailable` | `IsInvalidAPNSCredentials`, `IsMessageRateExceeded`, `IsMismatchedCredential`, `IsRegistrationTokenNotRegistered`, `IsServerUnavailable`, `IsTooManyTopics`, `IsUnknown` |
| `iid` | None; use `errorutils` | All error functions |

## Notes

- The new package `errorutils` handles platform errors of every API. `errorutils.HTTPResponse` returns the original response of the backend.
- `messaging.WebpushFCMOptions` is now `messaging.WebpushFcmOptions`.
- The Realtime Database API for Go has no realtime listeners. Read the data explicitly.
- Source: https://firebase.google.com/docs/admin/migrate-go-v4 (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Admin SDK setup](./setup.md)
- [Migrate to the Admin SDK for Java v7](./migrate-java-v7.md)
