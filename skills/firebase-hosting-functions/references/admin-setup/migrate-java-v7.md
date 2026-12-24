---
source: https://firebase.google.com/docs/admin/migrate-java-v7
---

# Migrate to the Admin SDK for Java v7

Version 7.0.0 has typed error codes and removes deprecated methods.

## Signature / Usage

### Authentication errors

Before (6.15.0 and earlier):

```java
try {
  FirebaseAuth.getInstance().verifyIdToken(idToken, true);
} catch (FirebaseAuthException ex) {
  if (ex.getErrorCode().equals("id-token-revoked")) {
    System.err.println("ID token has been revoked");
  } else {
    System.err.println("ID token is invalid");
  }
}
```

Now:

```java
try {
  FirebaseAuth.getInstance().verifyIdToken(idToken, true);
} catch (FirebaseAuthException ex) {
  if (ex.getAuthErrorCode() == AuthErrorCode.REVOKED_ID_TOKEN) {
    System.err.println("ID token has been revoked");
  } else {
    System.err.println("ID token is invalid");
  }
}
```

### Cloud Messaging errors

```java
try {
  FirebaseMessaging.getInstance().send(message);
} catch (FirebaseMessagingException ex) {
  if (ex.getMessagingErrorCode() == MessagingErrorCode.UNREGISTERED) {
    System.err.println("Device token has been unregistered");
  } else {
    System.err.println("Failed to send the notification");
  }
}
```

### Custom claims

```java
FirebaseAuth.getInstance().setCustomUserClaims(uid, claims);
```

### Notifications

```java
Notification notification = Notification.builder()
  .setTitle(title)
  .setBody(body)
  .setImage(url)
  .build();
```

## Options / Props

### Replaced API

| Before | Now |
| --- | --- |
| `getErrorCode()` returns a string | `getErrorCode()` returns the enum `ErrorCode`, never null |
| `"id-token-revoked"` | `getAuthErrorCode() == AuthErrorCode.REVOKED_ID_TOKEN` |
| `"registration-token-not-registered"` | `getMessagingErrorCode() == MessagingErrorCode.UNREGISTERED` |
| `FirebaseAuth.setCustomClaims()` | `FirebaseAuth.setCustomUserClaims()` |
| `new Notification(title, body, url)` | `Notification.builder()` |

### `FirebaseException`

| Method | Returns |
| --- | --- |
| `getErrorCode()` | `ErrorCode`, the platform error |
| `getHttpResponse()` | `IncomingHttpResponse`, or null if there was no HTTP response |

## Notes

- **Search for `getErrorCode().equals("...")`.** It still compiles, but it is always false, because an enum value never equals a string.
- Methods that return an `ApiFuture` can fail with an `ExecutionException` that contains the Firebase exception.
- Setting custom claims replaces all earlier claims of the user.
- Source: https://firebase.google.com/docs/admin/migrate-java-v7 (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Admin SDK setup](./setup.md)
- [Migrate to the Admin SDK for Go v4](./migrate-go-v4.md)
