---
source: https://firebase.google.com/docs/database/rest/save-data
---

# Save data (REST)

Write with `PUT`, `PATCH`, `POST` and `DELETE`, and use ETags for conditional writes.

## Signature / Usage

`docs-examples.firebaseio.com` is a read-only sample. Replace it with your database URL and add [credentials](./rest-auth.md).

### PUT

```bash
curl -X PUT -d '{
  "alanisawesome": {
    "name": "Alan Turing",
    "birthday": "June 23, 1912"
  }
}' 'https://docs-examples.firebaseio.com/fireblog/users.json'
```

This replaces all of `users`. Writing to a child keeps its siblings:

```bash
curl -X PUT -d '"Alan Turing"' \
  'https://docs-examples.firebaseio.com/fireblog/users/alanisawesome/name.json'
```

### PATCH

```bash
curl -X PATCH -d '{
  "nickname": "Alan The Machine"
}' \
  'https://docs-examples.firebaseio.com/fireblog/users/alanisawesome.json'
```

Paths as keys update several locations at once:

```bash
curl -X PATCH -d '{
  "alanisawesome/nickname": "Alan The Machine",
  "gracehopper/nickname": "Amazing Grace"
}' \
  'https://docs-examples.firebaseio.com/fireblog/users.json'
```

Objects as values replace each named child, so this deletes the other fields of both users:

```bash
curl -X PATCH -d '{
  "alanisawesome": {"nickname": "Alan The Machine"},
  "gracehopper": {"nickname": "Amazing Grace"}
}' \
  'https://docs-examples.firebaseio.com/fireblog/users.json'
```

### POST

```bash
curl -X POST -d '{
  "author": "alanisawesome",
  "title": "The Turing Machine"
}' 'https://docs-examples.firebaseio.com/fireblog/posts.json'
```

The response holds the generated key:

```json
{"name":"-JSOpn9ZC54A4P4RoqVa"}
```

### DELETE

```bash
curl -X DELETE \
  'https://docs-examples.firebaseio.com/fireblog/users/alanisawesome.json'
```

### Conditional request

Read the value and its ETag:

```bash
curl -i 'https://test.example.com/posts/12345/upvotes.json' -H 'X-Firebase-ETag: true'
```

Write only if the value has not changed:

```bash
curl -iX PUT -d '11' 'https://[PROJECT_ID].firebaseio.com/posts/12345/upvotes.json' -H 'if-match:[ETAG_VALUE]'
```

If another client changed the value, the response is `412 Precondition Failed` with the new value and ETag. The database does not retry; build a new request from that response.

### Server values

```bash
curl -X PUT -d '{".sv": "timestamp"}' \
  'https://docs-examples.firebaseio.com/alanisawesome/createdAt.json'
```

## Options / Props

| Method | Effect | Success response |
| --- | --- | --- |
| `PUT` | Writes or replaces the data at the path, including children | `200 OK` with the written data |
| `PATCH` | Updates only the given keys | `200 OK` with the updated data |
| `POST` | Adds a child with a generated, time-based key | `200 OK` with the key |
| `DELETE` | Removes the data | `200 OK` with `null` |

| Parameter or header | Meaning |
| --- | --- |
| `auth` / `access_token` | Credentials, see [Authenticate requests](./rest-auth.md) |
| `print=pretty` | Human-readable response |
| `print=silent` | `204 No Content` and no body, for `GET`, `PUT`, `POST`, `PATCH`; reduces bandwidth on large writes |
| `X-Firebase-ETag: true` | Return the ETag; any method except `PATCH` |
| `if-match` | One ETag, on `PUT` or `DELETE` |
| `X-HTTP-Method-Override` | For browsers that cannot send a method |

| Server value | Meaning |
| --- | --- |
| `{".sv": "timestamp"}` | Milliseconds since the UNIX epoch |
| `{".sv": {"increment": <delta_value>}}` | Atomic increment; sets the delta if there is no data |

| Status | Cause |
| --- | --- |
| `400` | Unparsable, missing or too large data; invalid child name or path; unknown server value or unsupported parameter; missing index; query parameters mixed with `shallow` |
| `401` | Expired or invalid token, or a Security Rules violation |
| `404` | Database not found |
| `500` / `503` | Server error / temporarily unavailable, the request was not attempted |

## Notes

- Reuse the HTTPS connection for many requests. Conditional requests can be slower than plain ones.
- Corrected: the official page says that an object-valued `PATCH` overwrites the entire `/fireblog/users` node. `PATCH` replaces only the named children and keeps the omitted ones.
- Corrected: the official page says `timestamp` is the only server value. The REST reference also lists `increment`.
- Omitted: the official `auth` example sends `{"Authenticated POST request"}`, which is not valid JSON.
- The result listings of the official page use other field names (`full_name`, `date_of_birth`) and another key (`gracehop`) than its requests, so they are not shown.
- Source: https://firebase.google.com/docs/reference/rest/database (`PATCH`, server values, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/rest/save-data (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Retrieve data](./rest-retrieve-data.md)
- [Authenticate requests](./rest-auth.md)
- [Limits](./usage-limits.md)
