# OkHttp

An HTTP client for Java/Kotlin from Square, providing connection pooling, HTTP/2, transparent GZIP, response caching, and automatic recovery from common connection failures. Powers Retrofit's default transport.

## Signature / Usage

Adapted (not in the official docs): Kotlin form of the GET example in the OkHttp README.

```kotlin
val client = OkHttpClient()

val request = Request.Builder()
    .url(url)
    .build()

client.newCall(request).execute().use { response ->
    println(response.body.string())
}
```

```kotlin
// POST with a body
val body = json.toRequestBody("application/json".toMediaType())
val request = Request.Builder().url(url).post(body).build()
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `OkHttpClient()` / `OkHttpClient.Builder()` | class | — | Configures timeouts, interceptors, and connection pooling. |
| `Request.Builder().url(url)` | builder | — | Sets the target URL; defaults to a GET request. |
| `.newCall(request).execute()` | method | — | Executes the call synchronously; must not be called on the main thread. |
| `.newCall(request).enqueue(callback)` | method | — | Executes the call asynchronously with a `Callback`. |
| `Interceptor` | interface | — | Application or network interceptor for observing/modifying requests and responses (e.g. logging, auth headers, [CronetInterceptor](./cronet-okhttp-interceptor.md)). |

## Notes

- Third-party library (Square), not part of the Android SDK or Jetpack.
- `execute()` is blocking; call it from a background thread/coroutine (see [permissions-and-threading](./permissions-and-threading.md)).
- Application interceptors run once per call; network interceptors run once per physical network request (including retries/redirects).
- Retrofit uses `OkHttpClient` as its default networking layer; supply a custom client via `Retrofit.Builder().client(...)`.
- Current release: `com.squareup.okhttp3:okhttp:5.5.1` (Android 5.0+ / API 21+, Java 8+). `Response.body` is non-null since OkHttp 5.
- Adapted: the first snippet is a Kotlin rendering of the README's Java GET example, not an official Kotlin sample.
- On Android, OkHttp uses AndroidX Startup. If the initializer is disabled in the manifest, call `OkHttp.initialize(applicationContext)` in `Application.onCreate`.
- Since 5.5.0, Encrypted Client Hello is opt-in, through `DnsOverHttps` or `AndroidDns` (needs Android 17 / API 37). `AndroidDns` queries are not encrypted by default, which weakens the privacy benefit.
- 5.5.1 blocks 8 compromised eMudhra intermediate certificates (relevant to JVMs and AOSP devices without Google Play services).
- Source: https://raw.githubusercontent.com/square/okhttp/parent-5.5.1/README.md (retrieved 2026-12-23)
- Source: https://raw.githubusercontent.com/square/okhttp/parent-5.5.1/CHANGELOG.md (retrieved 2026-12-23)

## Related

- [Retrofit](./retrofit.md)
- [cronet-okhttp-interceptor](./cronet-okhttp-interceptor.md)
