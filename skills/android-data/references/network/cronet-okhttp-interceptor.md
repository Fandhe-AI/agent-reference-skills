# CronetInterceptor (cronet-okhttp)

An OkHttp `Interceptor` that redirects OkHttp/Retrofit traffic to use Cronet as the transport layer instead of OkHttp's own network stack.

## Signature / Usage

```kotlin
val engine = CronetEngine.Builder(context).build()

val callFactory: Call.Factory = OkHttpClient.Builder()
    .addInterceptor(CronetInterceptor.newBuilder(engine).build()) // must be added last
    .build()
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `CronetInterceptor.newBuilder(engine)` | builder | — | Creates a builder for the interceptor from a `CronetEngine`. |
| `.build()` | method | — | Builds the `CronetInterceptor` (implements `Interceptor` and `AutoCloseable`). |
| Usage mode | interceptor or Call.Factory | — | Can be added as an OkHttp application interceptor, or used to build a `Call.Factory`. |

## Notes

- Third-party library (`google/cronet-transport-for-okhttp`, published by Google), layered on top of OkHttp/Retrofit — not part of the core Android SDK.
- Gradle coordinates: `com.google.net.cronet:cronet-okhttp:0.1.2` (latest on Google Maven), plus OkHttp and a Cronet dependency.
- Add the Cronet interceptor **last** in the interceptor chain; interceptors added after it are skipped.
- Gains Cronet features (HTTP/3-QUIC, connection migration) while keeping the existing OkHttp/Retrofit call-building code.
- Source: https://raw.githubusercontent.com/google/cronet-transport-for-okhttp/41d108fce0b05ddf052ae03de02ce2ce553aff88/README.md (retrieved 2026-12-23)

## Related

- [Cronet](./cronet.md)
- [OkHttp](./okhttp.md)
- [Retrofit](./retrofit.md)
