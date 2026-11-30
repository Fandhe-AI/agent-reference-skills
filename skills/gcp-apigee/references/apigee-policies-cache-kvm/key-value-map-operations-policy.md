---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/key-value-map-operations-policy
---

# KeyValueMapOperations policy

The KeyValueMapOperations policy provides policy-based access to a key value map (KVM) store: key/value pairs are stored, retrieved and deleted from named existing maps with `PUT`, `GET` or `DELETE` operations (at least one operation is required). It applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately). It is an *Extensible policy*; use might have cost or utilization implications depending on your Apigee license.

## Signature / Usage

### Syntax

```xml
<KeyValueMapOperations async="false" continueOnError="false"
    enabled="true" name="Key-Value-Map-Operations-1"
    mapIdentifier="urlMapper" >
  <DisplayName>Key Value Map Operations 1</DisplayName>
  <Scope>environment</Scope>
  <ExpiryTimeInSecs>300</ExpiryTimeInSecs>
  <InitialEntries>
    <Entry>
      <Key>
        <Parameter>KEY_NAME_LITERAL</Parameter>
      </Key>
      <Value>VALUE_LITERAL</Value>
    </Entry>
    <Entry>
      <Key>
         <Parameter>KEY_NAME_LITERAL</Parameter>
      </Key>
      <Value>VALUE_LITERAL</Value>
      <Value>VALUE_LITERAL</Value>
    </Entry>
  </InitialEntries>
  <Put override="BOOLEAN">
    <Key>
       <Parameter>KEY_NAME_LITERAL</Parameter>
    </Key>
  </Put>
  <Get assignTo="VARIABLE_NAME" index="INDEX_NUMBER">
    <Key>
       <Parameter>KEY_NAME_LITERAL</Parameter>
    </Key>
  </Get>
  <Delete>
    <Key>
       <Parameter>KEY_NAME_LITERAL</Parameter>
    </Key>
  </Delete>
</KeyValueMapOperations>
```

### PUT KVM with a literal

Creates an encrypted KVM `FooKVM` and a key `FooKey_1` with two values; a later `GET` selects one by index.

```xml
<KeyValueMapOperations async="false" continueOnError="false" enabled="true" name="FooKVM" mapIdentifier="FooKVM">
  <DisplayName>FooKVM</DisplayName>
  <ExpiryTimeInSecs>86400</ExpiryTimeInSecs>
  <Scope>environment</Scope>
  <Put>
    <Key>
      <Parameter>FooKey_1</Parameter>
    </Key>
    <Value>foo</Value>
    <Value>bar</Value>
  </Put>
</KeyValueMapOperations>
```

### GET KVM from a literal

Gets the second value (`index="2"`) of `FooKey_1` into `foo_variable`.

```xml
<KeyValueMapOperations mapIdentifier="FooKVM" async="false" continueOnError="false" enabled="true" name="GetKVM">
  <DisplayName>GetKVM</DisplayName>
  <ExpiryTimeInSecs>86400</ExpiryTimeInSecs>
  <Scope>environment</Scope>
  <Get assignTo="foo_variable" index="2">
    <Key>
      <Parameter>FooKey_1</Parameter>
    </Key>
  </Get>
</KeyValueMapOperations>
```

### Access a KVM dynamically

`<MapName>` takes the KVM identifier from a flow variable; omit `mapIdentifier`.

```xml
<KeyValueMapOperations async="false" continueOnError="false" enabled="true" name="GetKVM">
  <DisplayName>GetKVM</DisplayName>
  <MapName ref="flow.variable"/>
  <ExpiryTimeInSecs>86400</ExpiryTimeInSecs>
  <Scope>environment</Scope>
  <Get assignTo="foo_variable" index="2">
    <Key>
      <Parameter>FooKey_1</Parameter>
    </Key>
  </Get>
</KeyValueMapOperations>
```

### PUT KVM with a variable (URL shortener)

```xml
<KeyValueMapOperations name="putUrl" mapIdentifier="urlMapper">
  <Scope>apiproxy</Scope>
  <Put override="true">
    <Key>
      <Parameter ref="urlencoding.requesturl.hashed"/>
    </Key>
    <Value ref="urlencoding.longurl.encoded"/>
    <Value ref="request.queryparam.url"/>
  </Put>
</KeyValueMapOperations>
```

The resulting entry (API proxy scope):

```json
{
    "entry" :[
        {
            "name" : "ed24e12820f2f900ae383b7cc4f2b31c402db1be",
            "value" : "http://tinyurl.com/38lwmlr,http://apigee.com"
        }
    ],
    "name" : "urlMapper"
}
```

### GET value from KVM (hidden from Debug)

`private.encryptedVar` holds the decrypted value of key `foo`.

```xml
<KeyValueMapOperations name="getEncrypted" mapIdentifier="encrypted_map">
  <Scope>apiproxy</Scope>
  <Get assignTo="private.encryptedVar" index='1'>
    <Key>
      <Parameter>foo</Parameter>
    </Key>
  </Get>
</KeyValueMapOperations>
```

### Get multiple items

Given a KVM with `top_movies` = `Princess Bride,The Godfather,Citizen Kane` and `Princess Bride` = `Rob Reiner`, the variables become `top.movie.pick=Princess Bride` and `movie.director=Rob Reiner`.

```text
<Get assignTo="top.movie.pick" index="1">
  <Key>
    <Parameter>top_movies</Parameter>
  </Key>
</Get>
<Get assignTo="movie.director">
  <Key>
    <Parameter ref="top.movie.pick"/>
  </Key>
</Get>
```

### Dynamic map name forms

```text
<!-- use one of the following forms -->

<MapName>literal_string</MapName>

<MapName ref="flow.variable"></MapName>

<MapName ref="flow.variable">literal_string</MapName>
```

## Options / Props

### Policy attributes

| Attribute | Description | Default | Presence |
|---|---|---|---|
| `mapIdentifier` | Which KVM the policy accesses. If both this and `<MapName>` are missing, a KVM named `kvmap` is used. Cannot be used with `<MapName>`. | N/A | Optional |
| `name` | Internal policy name: letters, numbers, spaces, hyphens, underscores, periods; max 255 characters. | N/A | Required |
| `continueOnError` | `false` returns an error when the policy fails; `true` continues flow execution. | false | Optional |
| `enabled` | `true` enforces the policy; `false` turns it off. | true | Optional |
| `async` | This attribute is deprecated. | false | Deprecated |

### Elements

| Element | Description | Default | Presence | Type |
|---|---|---|---|---|
| `<DisplayName>` | Natural-language label in the proxy editor. | Value of `name` | Optional | String |
| `<Delete>` | Deletes the key/value pair. At least one of `<Get>`, `<Put>`, `<Delete>` is required. | N/A | Required if `<Get>` or `<Put>` absent | N/A |
| `<Get>` | Retrieves the value of the key into the `assignTo` variable; several `<Get>` blocks allowed. | N/A | Required if `<Put>` or `<Delete>` absent | N/A |
| `<Put>` | Writes a key/value pair; auto-creates the map named by `mapIdentifier` if it does not exist and `<MapName>` is not used. | N/A | Required if `<Get>` or `<Delete>` absent | N/A |
| `<InitialEntries>` | Seed `<Entry>` elements (key `<Parameter>` plus `<Value>`) created in the KVM on deploy. Not allowed with `<MapName>`; keys and values must be literals; key size limited to 2 KB. | N/A | Optional | N/A |
| `<Key>` | Key of an entry, child of `<Get>`, `<Put>`, `<Delete>` or `<Entry>`; composite keys use several `<Parameter>` elements. Limited to 2 KB. | N/A | Optional | N/A |
| `<Parameter>` | One component of a key: literal or `ref` variable; multiple parameters are joined with a double underscore (`targeturl__abc1__weight`). | N/A | Required | String |
| `<Value>` | Value of a key: literal or `ref`; multiple `<Value>` elements make a multi-part value. | N/A | Required | String |
| `<MapName>` | Chooses the KVM at runtime: literal, `ref` variable, or `ref` with a literal fallback if the variable resolves to empty. | N/A | Optional | String |
| `<ExpiryTimeInSecs>` | Seconds after which the cached KVM value is refreshed. 0, -1 or omitted means the default 300 seconds. | `300` (5 minutes) | Optional | Integer |
| `<Scope>` | Boundary of KVM accessibility: `organization`, `environment`, `apiproxy`, `policy` (API proxy revision). | `environment` | Optional | String |
| `<ExclusiveCache>` | Deprecated. Use `<Scope>` instead. | N/A | Deprecated | N/A |

### Child element attributes

| Element / Attribute | Description | Default | Presence |
|---|---|---|---|
| `<Get>` / `assignTo` | Variable receiving the retrieved value. | N/A | Required |
| `<Get>` / `index` | 1-based index of the item in a multi-valued key. Without it, all values are assigned as a `java.util.List`. Zero or negative fails deployment. | N/A | Optional |
| `<Put>` / `override` | `true` overrides the value for a key; `false` writes only if no entry exists for that key. | `true` | Optional |
| `<Parameter>` / `ref` | Variable whose value holds the exact key name. | N/A | Required if no literal value |
| `<Value>` / `ref` | Variable whose value holds the key value(s). | N/A | Required if no literal value; prohibited with a literal |

### Runtime errors

| Fault code | HTTP status | Cause |
|---|---|---|
| `steps.keyvaluemapoperations.UnsupportedOperationException` | `500` | `mapIdentifier` is set to an empty string. |

### Deployment errors

| Error name | Cause |
|---|---|
| `InvalidIndex` | The `index` attribute of `<Get>` is zero or negative (the index starts from `1`). |
| `KeyIsMissing` | `<Key>` is missing, or `<Parameter>` is missing within `<Key>` under `<Entry>` of `<InitialEntries>`. |
| `ValueIsMissing` | `<Value>` is missing under `<Entry>` of `<InitialEntries>`. |

## Notes

- Apigee hybrid 1.4.0 and later encrypt all KVMs by default. Use the `private.` prefix on the `assignTo` variable of a `GET`; without it the KVM is still encrypted, but the retrieved data appears decrypted in cleartext in any Debug session and no exception is thrown.
- Deprecated: the Apigee hybrid supported-platforms page (https://docs.cloud.google.com/apigee/docs/hybrid/supported-platforms, retrieved 2026-11-30) says "The official EOL dates for Apigee hybrid versions 1.13 and older have been reached." The hybrid 1.4.0 minimum version above is kept as in the source.
- Scope: when accessing a map you must use the same scope value used when it was created. To share one KVM across proxies, consider putting the KVM policy in a SharedFlow.
- Caching: `GET` always reads from an in-memory L1 cache per runtime node; a `PUT` refreshes the cache only on the node that handled it. There is no policy-level way to flush the cache or invalidate an entry across nodes; updating a KVM through the Apigee UI or API does not reset the cache. With several operations in one policy they run in order and a `PUT` followed by a `GET` on the same key implicitly resets cache expiration.
- Caution (source): do not "expire" a KVM value by issuing a `PUT` of a placeholder with a short `<ExpiryTimeInSecs>`; the placeholder is written permanently (KVM values have no server-side TTL) and overwrites the previous value.
- Example from the source: a `GET` with `<ExpiryTimeInSecs>` 60 caches `rating`=10; a later `PUT` of 8 with `<ExpiryTimeInSecs>` 20 refreshes the cache immediately to 8 for 20 seconds.
- `<InitialEntries>`: on deploy (or saving the policy on a deployed revision) keys are created; if policy values differ from the KVM, the KVM values are overwritten; new keys are added alongside existing ones.
- Warning (source): a `PUT` with a null key auto-creates the key `__$$_EDGE_KVM_EMPTY_KEY_$$__` and each such `PUT` potentially overwrites its value.
- The key size limit is 2 KB. The name `ratelimit` is reserved. If `<MapName>` is used and the map does not exist at deploy time, it is not created and a runtime error occurs when the policy executes; if the flow variable is provided, `<InitialEntries>` gives a validation error during deployment.
- Source inconsistency: the Usage notes say you need to create a KVM with the API before accessing it with the policy, while the `<Put>` element says the map named by `mapIdentifier` is created automatically if it does not exist (and `<MapName>` is not used); both kept as written.
- The Apigee UI defines KVMs only at environment scope; the Apigee API supports organization, environment and API proxy scope.
- The source also shows a few more samples, an `<Entry>` / `<InitialEntries>` restatement, the multi-form `<Parameter>` blocks, the `<Value literal>` blocks (one has the unclosed tag `<Value>literal<Value>`), Console click-paths and a video; these are omitted. A likely typo in the twin's prose (`mny_key` for `my_key`) is not reproduced.
- The `<Delete>` operation removes data permanently; try policies that delete or overwrite KVM entries in a disposable project first.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/key-value-map-operations-policy (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [populate-cache-policy.md](./populate-cache-policy.md)
- Using key value maps: https://docs.cloud.google.com/apigee/docs/api-platform/cache/key-value-maps
- Organization-scoped key value maps API: https://docs.cloud.google.com/apigee/docs/reference/apis/apigee/rest/v1/organizations.keyvaluemaps
- Environment-scoped key value maps API: https://docs.cloud.google.com/apigee/docs/reference/apis/apigee/rest/v1/organizations.environments.keyvaluemaps
- API proxy-scoped key value maps API: https://docs.cloud.google.com/apigee/docs/reference/apis/apigee/rest/v1/organizations.apis.keyvaluemaps
